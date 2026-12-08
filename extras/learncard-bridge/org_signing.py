#!/usr/bin/env python3
"""An organization's LearnCard signing settings, and the checks Lazuli runs on them.

This is the reference for ADMIN-SIGNING.md (the "LearnCard issuing" panel in Lazuli's organization
settings). It does what that panel's back end must do:

- `verify_signer`: resolve the university's did:web and check that Lazuli's signer is authorized,
  that is, its key is listed under `assertionMethod`. That listing is the university's
  authorization; LearnCard puts it there when the university registers the signer on its profile.
- `check_credential`: check a signed credential against the same DID document (issuer, and the
  proof's key is one the university authorizes). It does not recompute the signature itself:
  eddsa-rdfc-2022 needs RDF canonicalization, which is out of scope for a stdlib script.
- `policy_errors`: what the university's policy refuses for a given packet (course, claim kinds,
  evaluators, network, test mode).

Settings never hold a secret: the LearnCard token is named by reference (`tokenRef`) and read from
the environment or Lazuli's secret store.

Usage:
    python3 org_signing.py verify SETTINGS.json            # live check, prints the result
    python3 org_signing.py check-credential SETTINGS.json SIGNED.json
    python3 org_signing.py policy SETTINGS.json PACKET.json [--production]

Exit status: 0 ok, 1 check failed, 2 usage or network error.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Callable

SPEC = "hcp-demo/org-signing/0.1"
HOSTS = {"staging": "staging.network.learncard.com", "production": "network.learncard.com"}
CLAIM_KINDS = {"skill", "certificate", "pathway"}
EVALUATORS = {"key", "ai-rubric", "ai-with-human-review", "human"}

Resolver = Callable[[str], dict]


def issuer_did(network: str, profile_id: str) -> str:
    return f"did:web:{HOSTS[network]}:users:{profile_id}"


def did_web_url(did: str) -> str:
    """did:web:host:a:b -> https://host/a/b/did.json (host-only DIDs use /.well-known/did.json)."""
    if not did.startswith("did:web:"):
        raise ValueError(f"not a did:web: {did}")
    parts = [urllib.request.unquote(p) for p in did[len("did:web:"):].split(":")]
    path = "/".join(parts[1:]) + "/did.json" if len(parts) > 1 else ".well-known/did.json"
    return f"https://{parts[0]}/{path}"


def resolve(did: str) -> dict:
    with urllib.request.urlopen(did_web_url(did), timeout=20) as r:
        return json.load(r)


def settings_errors(s: dict) -> list[str]:
    errs = []
    if s.get("spec") != SPEC:
        errs.append(f"spec must be {SPEC!r}")
    lc, signer, pol = s.get("learncard") or {}, s.get("signer") or {}, s.get("policy") or {}
    if lc.get("network") not in HOSTS:
        errs.append("learncard.network must be staging or production")
    if not lc.get("profileId"):
        errs.append("learncard.profileId is required")
    if "token" in lc or any("token" in k.lower() and k != "tokenRef" for k in lc):
        errs.append("settings must not hold a token: name it with learncard.tokenRef")
    if not signer.get("name"):
        errs.append("signer.name is required (the name registered on the profile)")
    if signer.get("endpoint") and not str(signer["endpoint"]).startswith("https://"):
        errs.append("signer.endpoint must be https")
    if not set(pol.get("claimKinds") or []) <= CLAIM_KINDS:
        errs.append(f"policy.claimKinds must be among {sorted(CLAIM_KINDS)}")
    for kind, evs in (pol.get("evaluators") or {}).items():
        if not set(evs) <= EVALUATORS:
            errs.append(f"policy.evaluators.{kind} must be among {sorted(EVALUATORS)}")
    if not set(pol.get("networks") or []) <= set(HOSTS):
        errs.append("policy.networks must be among staging, production")
    return errs


def _ids(entries) -> list[str]:
    return [e if isinstance(e, str) else e.get("id") for e in entries or []]


def verify_signer(s: dict, resolver: Resolver = resolve) -> dict:
    """Is Lazuli's signer authorized by the university right now? Returns a status record.

    status: verified | not-authorized | key-mismatch | not-found | error
    A signer matches by its key (signer.publicKeyMultibase) when given, else by its fragment
    (#<signer.name>) on the university's DID. Authorized means: listed in assertionMethod.
    """
    lc, signer = s["learncard"], s["signer"]
    did = issuer_did(lc["network"], lc["profileId"])
    out = {"issuerDid": did, "signer": signer["name"], "checkedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        doc = resolver(did)
    except (urllib.error.URLError, OSError, ValueError, json.JSONDecodeError) as e:
        return {**out, "status": "error", "detail": f"could not resolve {did}: {e}"}
    if doc.get("id") != did:
        return {**out, "status": "error", "detail": f"DID document id is {doc.get('id')!r}, expected {did}"}
    vms = {vm.get("id"): vm for vm in doc.get("verificationMethod") or [] if isinstance(vm, dict)}
    assertion = set(_ids(doc.get("assertionMethod")))
    want_key = signer.get("publicKeyMultibase")
    by_name = f"{did}#{signer['name']}"
    if want_key:
        hits = [vid for vid, vm in vms.items() if vm.get("publicKeyMultibase") == want_key]
        if not hits:
            named = vms.get(by_name)
            if named:
                return {**out, "status": "key-mismatch", "verificationMethod": by_name,
                        "detail": f"{by_name} has key {named.get('publicKeyMultibase')}, Lazuli's key is {want_key}"}
            return {**out, "status": "not-found", "detail": "Lazuli's key is not in the university's DID document"}
        authorized = [h for h in hits if h in assertion]
        if not authorized:
            return {**out, "status": "not-authorized", "verificationMethod": hits[0],
                    "detail": "the key is listed but not under assertionMethod, so it may not sign credentials"}
        return {**out, "status": "verified", "verificationMethod": authorized[0], "publicKeyMultibase": want_key}
    if by_name not in vms:
        return {**out, "status": "not-found", "detail": f"no {by_name} in the university's DID document"}
    if by_name not in assertion:
        return {**out, "status": "not-authorized", "verificationMethod": by_name,
                "detail": "listed but not under assertionMethod"}
    return {**out, "status": "verified", "verificationMethod": by_name,
            "publicKeyMultibase": vms[by_name].get("publicKeyMultibase")}


def check_credential(s: dict, cred: dict, resolver: Resolver = resolve) -> list[str]:
    """Problems with a signed credential, read against the university's DID document."""
    lc = s["learncard"]
    did = issuer_did(lc["network"], lc["profileId"])
    issuer = cred.get("issuer")
    issuer_id = issuer.get("id") if isinstance(issuer, dict) else issuer
    errs = []
    if issuer_id != did:
        errs.append(f"issuer is {issuer_id!r}, expected the university's {did}")
    proofs = cred.get("proof")
    proofs = proofs if isinstance(proofs, list) else [proofs] if proofs else []
    if not proofs:
        return errs + ["no proof: the credential is unsigned"]
    try:
        doc = resolver(did)
    except (urllib.error.URLError, OSError, ValueError, json.JSONDecodeError) as e:
        return errs + [f"could not resolve {did}: {e}"]
    assertion = set(_ids(doc.get("assertionMethod")))
    for p in proofs:
        vm = p.get("verificationMethod")
        if p.get("proofPurpose") != "assertionMethod":
            errs.append(f"proof purpose is {p.get('proofPurpose')!r}, expected assertionMethod")
        if vm not in assertion:
            errs.append(f"proof key {vm} is not one the university authorizes (assertionMethod)")
    return errs


def policy_errors(s: dict, packet: dict, claims: list[dict], network: str) -> list[str]:
    """What the university's policy refuses: one sentence per refusal."""
    pol, errs = s.get("policy") or {}, []
    course = (packet.get("source") or {}).get("courseId")
    if pol.get("courses") and course not in pol["courses"]:
        errs.append(f"course {course} is not one the university lets Lazuli issue for")
    if network not in (pol.get("networks") or []):
        errs.append(f"the university has not allowed issuing on {network}")
    if packet.get("testMode") and not pol.get("allowTestMode"):
        errs.append("the university does not allow test-mode credentials")
    if packet.get("testMode") and network == "production":
        errs.append("test-mode credentials go to staging only")
    for c in claims:
        kind = {"demonstrated": "skill", None: "skill"}.get(c.get("kind"), c.get("kind"))  # 0.1 claims are skills
        if kind not in (pol.get("claimKinds") or []):
            errs.append(f"{c.get('id')}: the university does not issue {kind} credentials through Lazuli")
        ev = c.get("evaluator")
        allowed = (pol.get("evaluators") or {}).get(kind)
        if ev and allowed is not None and ev not in allowed:
            errs.append(f"{c.get('id')}: evaluator {ev!r} may not back a {kind} credential for this university")
    return errs


def signing_authority(s: dict) -> dict | None:
    """The inbox's configuration.signingAuthority for this signer, or None for the primary signer."""
    signer = s["signer"]
    return {"name": signer["name"], "endpoint": signer["endpoint"]} if signer.get("endpoint") else None


def load(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        s = json.load(f)
    errs = settings_errors(s)
    if errs:
        raise ValueError("invalid settings: " + "; ".join(errs))
    return s


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify")
    v.add_argument("settings")
    c = sub.add_parser("check-credential")
    c.add_argument("settings")
    c.add_argument("credential")
    p = sub.add_parser("policy")
    p.add_argument("settings")
    p.add_argument("packet")
    p.add_argument("--production", action="store_true")
    a = ap.parse_args(argv)
    try:
        s = load(a.settings)
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(e)
        return 2
    if a.cmd == "verify":
        r = verify_signer(s)
        print(json.dumps(r, indent=2))
        return 0 if r["status"] == "verified" else (2 if r["status"] == "error" else 1)
    if a.cmd == "check-credential":
        with open(a.credential, encoding="utf-8") as f:
            errs = check_credential(s, json.load(f))
        print("ok: issued by the university, signed with a key it authorizes" if not errs else "\n".join(errs))
        return 1 if errs else 0
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    import bridge  # noqa: E402
    with open(a.packet, encoding="utf-8") as f:
        packet = json.load(f)
    errs = policy_errors(s, packet, bridge.issuable(packet), "production" if a.production else "staging")
    print("allowed by the university's policy" if not errs else "\n".join(errs))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
