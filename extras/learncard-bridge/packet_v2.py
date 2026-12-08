"""Claim packet spec `hcp-demo/claim-packet/0.2`: several skills, AI-graded evidence, a certificate.

Made by the Lazuli course "HCP demo: Cloud Security Foundations" (lazuli-course-v2/). Compared
with 0.1 it adds:
- several competencies, each with its own proof (one-attempt items, or a written response graded
  against a rubric);
- `submission` evidence: a digest of the learner's answer (never the answer) and the evaluation
  (who or what judged, which rubric, which criteria were met, whether the grade was a replay);
- a certificate claim that rests on skill claims rather than on evidence directly.

The rules carry over from 0.1 (bridge.py): no learner text, every claim cites evidence present in
the packet, attested results are recomputed from that evidence, and every number in a statement is
one of the claim's own values. New rules: R8 a written proof's every required criterion is met and
its digest is present; R9 the evaluator kind is one this policy allows; R10 a certificate needs
every skill it requires, each one valid.
"""
from __future__ import annotations

import base64
import re
import uuid
from datetime import datetime, timezone

SPEC = "hcp-demo/claim-packet/0.2"
OB3_CONTEXT = [
    "https://www.w3.org/ns/credentials/v2",
    "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json",
]

# The university's policy: which evaluator kinds may back each kind of claim. In production this
# is the university's to set, and Lazuli applies it before signing (EVIDENCE.md).
POLICY = {
    "skill": {"key", "ai-rubric", "human", "ai-with-human-review"},
    "certificate": {"key", "ai-rubric", "human", "ai-with-human-review"},
}

ITEM_KEYS = {"kind", "itemId", "goalId", "assessmentId", "correct", "answeredAt", "evaluator"}
SUBMISSION_KEYS = {"kind", "evidenceId", "goalId", "assessmentId", "genre", "digest", "evaluation"}
EVALUATION_KEYS = {"evaluator", "rubric", "criteria", "passed", "replayed", "attempt", "gradedAt"}
DIGEST = re.compile(r"^sha256:[0-9a-f]{64}$")
NUM = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?![\w])")


def _shown(value, text: str) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    decimals = len(text.split(".")[1]) if "." in text else 0
    return f"{round(float(value), decimals):.{decimals}f}" == text


def _is_uri(x) -> bool:
    return isinstance(x, str) and x.startswith(("http://", "https://", "urn:"))


def _check_statement(cid: str, claim: dict, errs: list[str]) -> None:
    values = [v for v in (claim.get("result") or {}).values() if isinstance(v, (int, float))]
    for text in NUM.findall(claim.get("statement") or ""):
        if not any(_shown(v, text) for v in values):
            errs.append(f"{cid}: statement prints {text}, which is none of the claim's result values")


def claim_errors(packet: dict) -> tuple[list[str], dict[str, list[str]]]:
    """(packet-level errors, errors per claim id). Valid when both are empty."""
    perr: list[str] = []
    comps = {c.get("id"): c for c in packet.get("competencies") or []}
    goal_of = {c.get("goalId"): c.get("id") for c in comps.values()}
    for cid, c in comps.items():
        if not _is_uri(cid) or not c.get("goalId") or not c.get("name"):
            perr.append(f"competency {cid!r} needs a URI id, a name and a goalId")
    cert = packet.get("certificate") or {}
    if cert and (not _is_uri(cert.get("id")) or any(r not in comps for r in cert.get("requires") or [])):
        perr.append("certificate needs a URI id, and requires only competencies of this packet")

    asmts = {a.get("id"): a for a in packet.get("assessments") or []}
    for aid, a in asmts.items():
        if a.get("goalId") not in goal_of:
            perr.append(f"assessment {aid}: goalId {a.get('goalId')!r} is no competency's goal")
        if a.get("kind") == "items":
            ids = a.get("itemIds") or []
            cut = a.get("cutScore")
            if not ids or len(set(ids)) != len(ids):
                perr.append(f"assessment {aid}: itemIds must be a non-empty list without repeats")
            if not isinstance(cut, (int, float)) or not 0 < cut <= 1:
                perr.append(f"assessment {aid}: cutScore must be in (0, 1]")
        elif a.get("kind") == "written":
            crit = a.get("criteria") or []
            if not a.get("rubric") or not crit or not set(a.get("required") or []) <= set(crit):
                perr.append(f"assessment {aid}: a written assessment needs a rubric, criteria, and required criteria among them")
        else:
            perr.append(f"assessment {aid}: kind must be items or written")

    items: dict[str, dict] = {}
    subs: dict[str, dict] = {}
    for i, ev in enumerate(packet.get("evidence") or []):
        a = asmts.get(ev.get("assessmentId")) or {}
        if ev.get("goalId") != a.get("goalId"):
            perr.append(f"evidence[{i}]: goalId does not match its assessment's goal")
        if ev.get("kind") == "item":
            extra = set(ev) - ITEM_KEYS
            if extra:
                perr.append(f"evidence[{i}] has fields outside the allowed set: {sorted(extra)}")
            if a.get("kind") != "items" or ev.get("itemId") not in (a.get("itemIds") or []):
                perr.append(f"evidence[{i}]: item {ev.get('itemId')!r} is not in assessment {ev.get('assessmentId')!r}")
            if not isinstance(ev.get("correct"), bool):
                perr.append(f"evidence[{i}].correct must be true or false")
            if ev.get("evaluator") != "key":
                perr.append(f"evidence[{i}]: an item is judged by its key (evaluator 'key')")
            if ev.get("itemId") in items:
                perr.append(f"evidence for item {ev.get('itemId')!r} appears twice")
            items[ev.get("itemId")] = ev
        elif ev.get("kind") == "submission":
            extra = set(ev) - SUBMISSION_KEYS
            ev_eval = ev.get("evaluation") or {}
            extra |= {f"evaluation.{k}" for k in set(ev_eval) - EVALUATION_KEYS}
            if extra:
                perr.append(f"evidence[{i}] has fields outside the allowed set: {sorted(extra)}")
            if a.get("kind") != "written":
                perr.append(f"evidence[{i}]: a submission must belong to a written assessment")
            if ev_eval.get("rubric") != a.get("rubric"):
                perr.append(f"evidence[{i}]: graded against rubric {ev_eval.get('rubric')!r}, the assessment uses {a.get('rubric')!r}")
            got = [c.get("criterion") for c in ev_eval.get("criteria") or []]
            if sorted(got) != sorted(a.get("criteria") or []):
                perr.append(f"evidence[{i}]: criteria {got} are not the rubric's criteria")
            if any(not isinstance(c.get("met"), bool) or set(c) - {"criterion", "met"} for c in ev_eval.get("criteria") or []):
                perr.append(f"evidence[{i}]: each criterion is {{criterion, met}} with met true or false")
            if not isinstance(ev_eval.get("passed"), bool):
                perr.append(f"evidence[{i}]: evaluation.passed must be true or false")
            eid = ev.get("evidenceId")
            if not isinstance(eid, str) or eid in subs:
                perr.append(f"evidence[{i}]: evidenceId missing or repeated")
            subs[eid] = ev
        else:
            perr.append(f"evidence[{i}]: kind must be item or submission")

    cerr: dict[str, list[str]] = {}
    claims = packet.get("claims") or []
    by_id = {}
    for c in claims:
        cid = c.get("id", "?")
        e = cerr.setdefault(cid, [])
        if cid in by_id:
            e.append(f"{cid}: claim id appears twice")
        by_id[cid] = c
        kind, dt = c.get("kind"), c.get("declarationType")
        if kind == "skill":
            if dt != "issuer-attested":
                e.append(f"{cid}: a skill claim is issuer-attested")
            comp = comps.get(c.get("competency"))
            a = asmts.get(c.get("assessment")) or {}
            if not comp or a.get("goalId") != comp.get("goalId"):
                e.append(f"{cid}: its assessment is not for its competency")
            if c.get("evaluator") not in POLICY["skill"]:
                e.append(f"{cid}: evaluator {c.get('evaluator')!r} may not back a skill (policy)")
            r, cites = c.get("result") or {}, c.get("cites") or []
            if a.get("kind") == "items":
                if c.get("evaluator") != "key":
                    e.append(f"{cid}: an items proof is judged by its key")
                if sorted(cites) != sorted(a.get("itemIds") or []):
                    e.append(f"{cid}: must cite every item of {a.get('id')}")
                elif all(x in items for x in cites):
                    correct = sum(1 for x in cites if items[x]["correct"] is True)
                    total = len(cites)
                    score = round(correct / total, 2)
                    for k, want in (("correct", correct), ("total", total), ("score", score), ("cutScore", a.get("cutScore"))):
                        if r.get(k) != want:
                            e.append(f"{cid}: result.{k} is {r.get(k)!r}, the evidence gives {want!r}")
                    if score < (a.get("cutScore") or 1):
                        e.append(f"{cid}: score {score} is below the cut score {a.get('cutScore')}")
                else:
                    e.append(f"{cid}: cites items with no evidence")
            elif a.get("kind") == "written":
                sub = subs.get(cites[0]) if len(cites) == 1 else None
                if not sub or sub.get("assessmentId") != a.get("id"):
                    e.append(f"{cid}: must cite exactly one submission for {a.get('id')}")
                else:
                    ev_eval = sub.get("evaluation") or {}
                    if c.get("evaluator") != ev_eval.get("evaluator"):
                        e.append(f"{cid}: evaluator {c.get('evaluator')!r} is not the submission's {ev_eval.get('evaluator')!r}")
                    if ev_eval.get("evaluator") not in POLICY["skill"]:
                        e.append(f"{cid}: the submission's evaluator may not back a skill (policy)")
                    met = {x["criterion"]: x["met"] for x in ev_eval.get("criteria") or [] if "criterion" in x}
                    unmet = [x for x in a.get("required") or [] if met.get(x) is not True]
                    if unmet:  # R8
                        e.append(f"{cid}: required criteria not met: {unmet}")
                    if ev_eval.get("passed") is not True:
                        e.append(f"{cid}: the graded submission did not pass")
                    if not DIGEST.match(sub.get("digest") or ""):  # R8
                        e.append(f"{cid}: the submission has no valid digest of the answer")
                    n_met = sum(1 for v in met.values() if v is True)
                    for k, want in (("criteriaMet", n_met), ("criteriaTotal", len(a.get("criteria") or []))):
                        if r.get(k) != want:
                            e.append(f"{cid}: result.{k} is {r.get(k)!r}, the evidence gives {want!r}")
            else:
                e.append(f"{cid}: unknown assessment {c.get('assessment')!r}")
        elif kind == "estimate":
            if dt != "model-inferred":
                e.append(f"{cid}: an estimate is model-inferred")
            if c.get("competency") not in comps:
                e.append(f"{cid}: competency is not in the packet")
            if not c.get("model") or not c.get("validUntil"):
                e.append(f"{cid}: an estimate names its model and its expiry")
            pk = (c.get("result") or {}).get("pKnown")
            if not isinstance(pk, (int, float)) or not 0 <= pk <= 1:
                e.append(f"{cid}: result.pKnown must be a probability")
        elif kind == "certificate":
            pass  # checked below, once every skill claim has been checked
        else:
            e.append(f"{cid}: kind {kind!r} is not skill, estimate or certificate")
        _check_statement(cid, c, e)

    for c in claims:  # R10
        if c.get("kind") != "certificate":
            continue
        cid = c.get("id", "?")
        e = cerr[cid]
        if c.get("declarationType") != "issuer-attested" or c.get("certificate") != cert.get("id"):
            e.append(f"{cid}: must be issuer-attested and name the packet's certificate")
        want = [f"skill:{comps[r]['goalId']}" for r in cert.get("requires") or [] if r in comps]
        if sorted(c.get("requires") or []) != sorted(want):
            e.append(f"{cid}: requires {c.get('requires')}, the certificate needs {want}")
        for sid in want:
            if sid not in by_id:
                e.append(f"{cid}: required skill claim {sid} is not in the packet")
            elif cerr.get(sid):
                e.append(f"{cid}: required skill claim {sid} is not valid")
        if (c.get("result") or {}).get("skills") != len(want):
            e.append(f"{cid}: result.skills must be {len(want)}")
    return perr, {k: v for k, v in cerr.items() if v}


TOP_KEYS = {"spec", "synthetic", "testMode", "generatedAt", "source", "competencies", "certificate", "assessments", "evidence", "claims"}


def validate(packet: dict) -> list[str]:
    if packet.get("spec") != SPEC:
        return [f"spec is {packet.get('spec')!r}, expected {SPEC!r}"]
    extra = set(packet) - TOP_KEYS
    if extra:
        return [f"packet has fields outside the allowed set: {sorted(extra)}"]
    if "testMode" in packet and packet["testMode"] is not True:
        return ["testMode, when present, must be true"]
    perr, cerr = claim_errors(packet)
    return perr + [m for msgs in cerr.values() for m in msgs]


def issuable(packet: dict) -> list[dict]:
    """Issuer-attested skill and certificate claims, from a fully valid packet only."""
    if validate(packet):
        return []
    return [c for c in packet.get("claims") or [] if c.get("declarationType") == "issuer-attested"]


def _sri(digest: str) -> str:
    return "sha256-" + base64.b64encode(bytes.fromhex(digest.split(":", 1)[1])).decode()


def to_ob3(packet: dict, claim: dict, issuer_did: str, issuer_name: str, now: datetime | None = None) -> dict:
    """An unsigned OBv3 credential for one issuable skill or certificate claim."""
    if claim not in issuable(packet):
        raise ValueError(f"{claim.get('id')}: the packet is invalid or the claim is not issuable")
    now = now or datetime.now(timezone.utc)
    base = {
        "@context": OB3_CONTEXT,
        "id": f"urn:uuid:{uuid.uuid4()}",
        "type": ["VerifiableCredential", "OpenBadgeCredential"],
        "issuer": {"id": issuer_did, "type": ["Profile"], "name": issuer_name},
        "validFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    src = packet.get("source", {})
    test = " (test)" if packet.get("testMode") else ""
    if claim["kind"] == "certificate":
        cert = packet["certificate"]
        comps = {c["id"]: c for c in packet["competencies"]}
        skills = {c["id"]: c for c in packet["claims"]}
        names = [comps[r]["name"] for r in cert["requires"]]
        return {**base, "name": cert["name"] + test, "credentialSubject": {
            "type": ["AchievementSubject"],
            "achievement": {
                "id": cert["id"], "type": ["Achievement"], "achievementType": "Certificate",
                "name": cert["name"], "description": cert.get("description", ""),
                "criteria": {"narrative": "Prove every one of these skills: " + "; ".join(names) + "."},
                "tag": ["lc:displayType:certificate"],
            },
        }, "evidence": [
            {"type": ["Evidence"], "name": comps[r]["name"], "description": skills[f"skill:{comps[r]['goalId']}"]["statement"]}
            for r in cert["requires"]
        ]}

    comp = next(c for c in packet["competencies"] if c["id"] == claim["competency"])
    a = next(x for x in packet["assessments"] if x["id"] == claim["assessment"])
    achievement = {"id": comp["id"], "type": ["Achievement"], "achievementType": "Competency",
                   "name": comp["name"], "description": f"Proven on {a['id']}, after practice."}
    subject = {"type": ["AchievementSubject"], "achievement": achievement}
    cred = {**base, "name": f"{comp['name']}: Proven{test}", "credentialSubject": subject}
    if a["kind"] == "items":
        r = claim["result"]
        achievement["criteria"] = {"narrative": f"Overall score at or above {a['cutScore']:.2f} across all {len(a['itemIds'])} proof items of {a['id']}, one attempt per item."}
        subject["result"] = [{"type": ["Result"], "value": f"{r['score']:.2f}"}]
        cred["evidence"] = [{"id": f"urn:hcp-demo:{src.get('platform', 'unknown')}:{src.get('courseId', '?')}:{a['id']}",
                             "type": ["Evidence"], "name": f"Proof {a['id']}", "description": claim["statement"]}]
        return cred

    sub = next(e for e in packet["evidence"] if e.get("evidenceId") == claim["cites"][0])
    ev_eval = sub["evaluation"]
    rid = lambda crit: f"urn:hcp-demo:rubric:{a['rubric']}:{crit}"  # noqa: E731
    achievement["criteria"] = {"narrative": f"Meet every criterion of rubric {a['rubric']} on a written response ({a['id']}): " + ", ".join(a["criteria"]) + "."}
    achievement["resultDescriptions"] = [{
        "id": rid(crit), "type": ["ResultDescription"], "name": crit, "resultType": "RubricCriterionLevel",
        "rubricCriterionLevel": [
            {"id": rid(crit) + ":met", "type": ["RubricCriterionLevel"], "name": "Met"},
            {"id": rid(crit) + ":not-met", "type": ["RubricCriterionLevel"], "name": "Not met"},
        ],
        "requiredLevel": rid(crit) + ":met",
    } for crit in a["criteria"]]
    subject["result"] = [{"type": ["Result"], "resultDescription": rid(x["criterion"]),
                          "achievedLevel": rid(x["criterion"]) + (":met" if x["met"] else ":not-met")}
                         for x in ev_eval["criteria"]]
    who = {"ai-rubric": "AI, against the rubric", "human": "a human grader", "ai-with-human-review": "AI, reviewed by a human"}
    cred["evidence"] = [{
        "id": sub["evidenceId"], "type": ["Evidence"], "name": "Written access review", "genre": sub.get("genre", ""),
        "narrative": f"Graded by {who.get(ev_eval['evaluator'], ev_eval['evaluator'])} ({a['rubric']}); "
                     f"{'a stored grade replayed' if ev_eval.get('replayed') else 'graded on submission'}. "
                     "The response stays with the course; its SHA-256 digest is in relatedResource.",
        "description": claim["statement"],
    }]
    cred["relatedResource"] = [{"id": sub["evidenceId"], "digestSRI": _sri(sub["digest"])}]
    return cred
