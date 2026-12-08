#!/usr/bin/env python3
"""Claim packet -> validated claims -> Open Badges 3.0 credential -> LearnCard inbox.

First pass of the HCP learner-continuity demo (OLI grant). A Lazuli course (the identity and access
management check) gives the learner a claim packet, spec `hcp-demo/claim-packet/0.1`; the v2 course
(three skills, an AI-graded written proof, a certificate) gives spec 0.2, handled by packet_v2.py.
This script:

1. validates the packet against the rules below (claim validation, in the manner of
   model/certainty/certainty.py: every number a claim prints must be one of its own cited values);
2. builds an unsigned Open Badges 3.0 credential from the issuer-attested claim only (a
   model-inferred estimate is never turned into a credential);
3. sends it to the LearnCard Network's Universal Inbox (POST {base}/inbox/issue), staging by
   default, and only when --send is given. Without --send it prints what it would send.

Who signs. The credential's issuer is the university's LearnCard profile (--issuer-profile, a
did:web on the network). It is sent unsigned; at claim time the signing authority registered on
that profile signs it. The intended signer is Lazuli, acting for the university: a VC-API /issue
endpoint registered on the university's profile and named per request with --signer NAME=URL.
Until Lazuli's endpoint exists, the profile's LearnCard-hosted signing authority stands in
(no --signer). See SIGNING.md.

Standard library only. Usage:

    python3 bridge.py validate PACKET.json
    python3 bridge.py build PACKET.json [--issuer-did DID] [--issuer-name NAME]
    python3 bridge.py send PACKET.json --recipient you@example.org --org-settings orgs/X.json
    python3 bridge.py send PACKET.json --recipient you@example.org --issuer-profile ID
        [--signer NAME=URL] [--send] [--production] [--no-suppress] [--webhook-url URL]
        (token from env LEARNCARD_API_TOKEN, scope inbox:write)

Exit status: 0 ok, 1 packet invalid or nothing issuable, 2 network or usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import packet_v2  # noqa: E402  spec 0.2: several skills, AI-graded evidence, a certificate
import org_signing  # noqa: E402  the university's signing settings (ADMIN-SIGNING.md)

RESOLVER = org_signing.resolve  # tests replace this to avoid the network

SPEC = "hcp-demo/claim-packet/0.1"
DECLARATION_TYPES = {"issuer-attested", "model-inferred"}
EVIDENCE_KEYS = {"itemId", "goalId", "correct", "answeredAt"}
NETWORK_HOSTS = {"staging": "staging.network.learncard.com", "production": "network.learncard.com"}
BASE_URLS = {k: f"https://{h}/api" for k, h in NETWORK_HOSTS.items()}
OB3_CONTEXT = [
    "https://www.w3.org/ns/credentials/v2",
    "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json",
]
# Placeholder for build/validate; send derives the issuer from --issuer-profile.
DEFAULT_ISSUER_DID = "did:example:hcp-demo-issuer"


def profile_did(profile_id: str, network: str = "staging") -> str:
    """The did:web LearnCard gives a network profile (bootstrap-an-issuer-org docs)."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", profile_id or ""):
        raise ValueError(f"profile id {profile_id!r}: lower-case letters, digits and hyphens only")
    return f"did:web:{NETWORK_HOSTS[network]}:users:{profile_id}"


def parse_signer(spec: str | None) -> dict | None:
    """--signer NAME=URL -> the inbox's configuration.signingAuthority; None for the profile's primary."""
    if not spec:
        return None
    name, sep, url = spec.partition("=")
    if not sep or not name or not url.startswith("https://"):
        raise ValueError("--signer must be NAME=https://host/path (the registered signer's name and endpoint)")
    return {"name": name, "endpoint": url}
DEFAULT_ISSUER_NAME = "HCP demo issuer (synthetic)"

NUM = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?![\w])")


# ------------------------------------------------------------------------------------ validation

def _shown(value, text: str) -> bool:
    """True if `text` (a number as printed) is `value` rounded once to the decimals it shows."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    decimals = len(text.split(".")[1]) if "." in text else 0
    return f"{round(float(value), decimals):.{decimals}f}" == text


def _validate_v1(packet: dict) -> list[str]:
    """Every rule broken, as plain sentences. An empty list means the packet is valid."""
    errs: list[str] = []
    if packet.get("spec") != SPEC:
        return [f"spec is {packet.get('spec')!r}, expected {SPEC!r}"]

    comp = packet.get("competency") or {}
    comp_id, goal_id = comp.get("id"), comp.get("goalId")
    if not (isinstance(comp_id, str) and comp_id.startswith(("http://", "https://", "urn:"))):
        errs.append("competency.id must be a URI")
    if not goal_id:
        errs.append("competency.goalId is missing")

    asmt = packet.get("assessment") or {}
    item_ids = asmt.get("itemIds") or []
    cut = asmt.get("cutScore")
    if not item_ids or len(set(item_ids)) != len(item_ids):
        errs.append("assessment.itemIds must be a non-empty list without repeats")
    if not isinstance(cut, (int, float)) or not 0 < cut <= 1:
        errs.append("assessment.cutScore must be a number in (0, 1]")

    # R2: evidence is ids, booleans and times only (no learner text), one row per known item.
    evidence: dict[str, dict] = {}
    for i, ev in enumerate(packet.get("evidence") or []):
        extra = set(ev) - EVIDENCE_KEYS
        if extra:
            errs.append(f"evidence[{i}] has fields outside the allowed set: {sorted(extra)}")
        if not isinstance(ev.get("correct"), bool):
            errs.append(f"evidence[{i}].correct must be true or false")
        iid = ev.get("itemId")
        if iid not in item_ids:
            errs.append(f"evidence[{i}].itemId {iid!r} is not an item of the assessment")
        if iid in evidence:
            errs.append(f"evidence for item {iid!r} appears twice")
        if ev.get("goalId") != goal_id:
            errs.append(f"evidence[{i}].goalId {ev.get('goalId')!r} is not the competency's goal {goal_id!r}")
        evidence[iid] = ev

    ids = set()
    for c in packet.get("claims") or []:
        cid = c.get("id", "?")
        if cid in ids:
            errs.append(f"claim id {cid!r} appears twice")
        ids.add(cid)
        dt = c.get("declarationType")
        if dt not in DECLARATION_TYPES:
            errs.append(f"{cid}: declarationType {dt!r} is not one of {sorted(DECLARATION_TYPES)}")
        if c.get("competency") != comp_id:
            errs.append(f"{cid}: competency is not the packet's competency")
        # R3: every claim cites evidence that is in the packet.
        cites = c.get("cites") or []
        if not cites:
            errs.append(f"{cid}: cites no evidence")
        missing = [x for x in cites if x not in evidence]
        if missing:
            errs.append(f"{cid}: cites items with no evidence: {missing}")
        result = c.get("result") or {}

        if dt == "issuer-attested":
            # R5: the whole assessment, recomputed, at or above the cut. No cherry-picked items.
            if sorted(cites) != sorted(item_ids):
                errs.append(f"{cid}: an attested claim must cite every item of the assessment")
            if not missing and cites:
                correct = sum(1 for x in cites if evidence[x]["correct"] is True)
                total = len(item_ids)
                score = round(correct / total, 2) if total else 0
                for k, want in (("correct", correct), ("total", total), ("score", score), ("cutScore", cut)):
                    if result.get(k) != want:
                        errs.append(f"{cid}: result.{k} is {result.get(k)!r}, the evidence gives {want!r}")
                if isinstance(cut, (int, float)) and score < cut:
                    errs.append(f"{cid}: score {score} is below the cut score {cut}; nothing is demonstrated")
        elif dt == "model-inferred":
            # R6: an estimate says what made it and when it goes stale.
            if not c.get("model"):
                errs.append(f"{cid}: a model-inferred claim must name its model")
            if not c.get("validUntil"):
                errs.append(f"{cid}: a model-inferred claim must say when it expires (validUntil)")
            pk = result.get("pKnown")
            if not isinstance(pk, (int, float)) or not 0 <= pk <= 1:
                errs.append(f"{cid}: result.pKnown must be a probability")

        # R7 (the certainty-board rule): every number in the statement is a cited value as printed.
        values = [v for v in result.values() if isinstance(v, (int, float))]
        for text in NUM.findall(c.get("statement") or ""):
            if not any(_shown(v, text) for v in values):
                errs.append(f"{cid}: statement prints {text}, which is none of the claim's result values")
    return errs


def validate(packet: dict) -> list[str]:
    """Every rule broken, as plain sentences. An empty list means the packet is valid."""
    if packet.get("spec") == packet_v2.SPEC:
        return packet_v2.validate(packet)
    return _validate_v1(packet)


def issuable(packet: dict) -> list[dict]:
    """The claims that may become credentials: issuer-attested ones, from a valid packet only."""
    if packet.get("spec") == packet_v2.SPEC:
        return packet_v2.issuable(packet)
    if validate(packet):
        return []
    return [c for c in packet.get("claims") or [] if c.get("declarationType") == "issuer-attested"]


# --------------------------------------------------------------------------------- credential

def to_ob3(packet: dict, claim: dict, issuer_did: str = DEFAULT_ISSUER_DID,
           issuer_name: str = DEFAULT_ISSUER_NAME, now: datetime | None = None) -> dict:
    """An unsigned Open Badges 3.0 credential for one issuer-attested claim.

    Refuses anything else: an estimate never becomes a credential, whatever the caller asks.
    credentialSubject has no id: the inbox binds the recipient when they claim it (to confirm
    with LearnCard). The signing authority registered on the issuer's profile signs it on claim.
    """
    if claim.get("declarationType") != "issuer-attested":
        raise ValueError(f"{claim.get('id')}: only issuer-attested claims become credentials")
    if packet.get("spec") == packet_v2.SPEC:
        return packet_v2.to_ob3(packet, claim, issuer_did, issuer_name, now)
    if claim not in issuable(packet):
        raise ValueError(f"{claim.get('id')}: the packet is invalid or the claim is not issuable")
    now = now or datetime.now(timezone.utc)
    comp, asmt, src, r = packet["competency"], packet["assessment"], packet.get("source", {}), claim["result"]
    return {
        "@context": OB3_CONTEXT,
        "id": f"urn:uuid:{uuid.uuid4()}",
        "type": ["VerifiableCredential", "OpenBadgeCredential"],
        "name": f"{comp['name']}: Demonstrated",
        "issuer": {"id": issuer_did, "type": ["Profile"], "name": issuer_name},
        "validFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "credentialSubject": {
            "type": ["AchievementSubject"],
            "achievement": {
                "id": comp["id"],
                "type": ["Achievement"],
                "achievementType": "Competency",
                "name": comp["name"],
                "description": f"Demonstrated on the assessment {asmt['id']}.",
                "criteria": {"narrative": f"Overall score at or above {asmt['cutScore']:.2f} across all {len(asmt['itemIds'])} items of {asmt['id']}, one attempt per item."},
            },
            "result": [{"type": ["Result"], "value": f"{r['score']:.2f}"}],
        },
        "evidence": [{
            "id": f"urn:hcp-demo:{src.get('platform', 'unknown')}:{src.get('courseId', '?')}:{asmt['id']}",
            "type": ["Evidence"],
            "name": f"Assessment {asmt['id']}",
            "description": claim["statement"],
        }],
    }


# ---------------------------------------------------------------------------------------- send

def inbox_request(credential: dict, recipient: str, suppress: bool, webhook_url: str | None,
                  signer: dict | None = None) -> dict:
    kind = "email" if "@" in recipient else ("did" if recipient.startswith("did:") else "phone")
    body = {"recipient": {"type": kind, "value": recipient}, "credential": credential,
            "configuration": {"delivery": {"suppress": suppress}}}
    if webhook_url:
        body["configuration"]["webhookUrl"] = webhook_url
    if signer:
        body["configuration"]["signingAuthority"] = signer
    return body


def post(base: str, token: str, body: dict) -> tuple[int, str]:
    req = urllib.request.Request(base + "/inbox/issue", data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")


# ----------------------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "build", "send"):
        p = sub.add_parser(name)
        p.add_argument("packet")
        if name != "validate":
            p.add_argument("--issuer-did", default=DEFAULT_ISSUER_DID)
            p.add_argument("--issuer-name", default=DEFAULT_ISSUER_NAME)
        if name == "send":
            p.add_argument("--recipient", required=True, help="email, phone or DID")
            p.add_argument("--org-settings", help="the university's signing settings (orgs/*.json, see ADMIN-SIGNING.md): "
                           "sets the profile, signer, network and policy, and checks the signer live before sending")
            p.add_argument("--issuer-profile",
                           help="the university's LearnCard profile id; the issuer becomes its did:web "
                           "(without --org-settings)")
            p.add_argument("--signer", help="NAME=URL of the signer registered on that profile (Lazuli); "
                           "omit to use the profile's primary signing authority")
            p.add_argument("--send", action="store_true", help="really send (default: print only)")
            p.add_argument("--production", action="store_true", help="production network (default: staging)")
            p.add_argument("--no-suppress", action="store_true", help="let LearnCard email the claim link")
            p.add_argument("--webhook-url")
    a = ap.parse_args(argv)

    with open(a.packet, encoding="utf-8") as f:
        packet = json.load(f)
    errs = validate(packet)
    claims = packet.get("claims") or []
    print(f"packet: {len(packet.get('evidence') or [])} evidence rows, {len(claims)} claims")
    for c in claims:
        route = "-> credential" if c.get("declarationType") == "issuer-attested" else "-> held back (never a credential)"
        print(f"  {c.get('id')}: {c.get('declarationType')} {route}")
    if errs:
        print("INVALID:")
        for e in errs:
            print("  - " + e)
        return 1
    print("valid")
    if a.cmd == "validate":
        return 0

    todo = issuable(packet)
    if not todo:
        print("nothing to issue: the packet has no issuer-attested claim (assessment not passed)")
        return 1
    network = "production" if getattr(a, "production", False) else "staging"
    if network == "production" and packet.get("testMode"):
        print("refused: this packet was made in test mode (testMode: true); send it to staging only")
        return 2
    issuer_did = a.issuer_did
    signer = None
    settings = None
    if a.cmd == "send" and a.org_settings:
        try:
            settings = org_signing.load(a.org_settings)
        except (ValueError, OSError, json.JSONDecodeError) as e:
            print(e)
            return 2
        if settings["learncard"]["network"] != network:
            print(f"refused: the settings are for {settings['learncard']['network']}, this send is for {network}")
            return 2
        refusals = org_signing.policy_errors(settings, packet, todo, network)
        if refusals:
            print("refused by the university's policy:")
            for r in refusals:
                print("  - " + r)
            return 1
        check = org_signing.verify_signer(settings, RESOLVER)
        print(f"signer check: {check['status']} ({check.get('verificationMethod') or check.get('detail')})")
        if check["status"] != "verified":
            print("refused: the university has not authorized this signer (see ADMIN-SIGNING.md)")
            return 2 if check["status"] == "error" else 1
        issuer_did = check["issuerDid"]
        a.issuer_name = settings.get("org", {}).get("name") or a.issuer_name
        signer = org_signing.signing_authority(settings)
    elif a.cmd == "send":
        if not a.issuer_profile:
            print("send needs --org-settings, or --issuer-profile")
            return 2
        try:
            issuer_did = profile_did(a.issuer_profile, network)
            signer = parse_signer(a.signer)
        except ValueError as e:
            print(e)
            return 2
    creds = [to_ob3(packet, c, issuer_did, a.issuer_name) for c in todo]
    if a.cmd == "build":
        print(json.dumps(creds if len(creds) > 1 else creds[0], indent=2))
        return 0

    base = BASE_URLS[network]
    who = f"registered signer {signer['name']} ({signer['endpoint']})" if signer else \
        "the profile's primary signing authority" + (f" ({settings['signer']['name']})" if settings else "")
    print(f"issuer: {issuer_did}\nsigned at claim time by: {who}")
    for cred in creds:
        body = inbox_request(cred, a.recipient, suppress=not a.no_suppress, webhook_url=a.webhook_url,
                             signer=signer)
        if not a.send:
            print(f"DRY RUN: would POST {base}/inbox/issue")
            print(json.dumps(body, indent=2))
            continue
        token = os.environ.get("LEARNCARD_API_TOKEN")
        if not token:
            print("LEARNCARD_API_TOKEN is not set (a token with scope inbox:write)")
            return 2
        status, text = post(base, token, body)
        print(f"POST {base}/inbox/issue -> {status}")
        print(text)
        if status >= 300:
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
