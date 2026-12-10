"""
Grading a target's evidence (PLAYBOOK §4.4; proposed 4-5 Nov 2026 answering David, 4 Nov: "we're going to have lots of
issues where the research target is hazy due to poor methods or low p values, etc. we'll want to have a good way of
handling that in the future"; reconciliation and the null-band split by, 5 Nov).

Each target in targets.yaml may carry `clauses:`, one per thing the source is taken to say: its direction (`dir`), its
size (`size`), a null (`no-effect`), an `interaction` ("more so after a delay") or an `ordering`. A clause has two
separate properties:

  grade          the EVIDENCE, graded from the source alone by two blind graders: firm | soft | hazy | contested
  band_adequacy  whether the band the code scores excludes the no-effect value (mechanical, from the band):
                 adequate | admits-null | null-clause (a no-effect clause: its band holds the null by construction) |
                 no-band (an interaction or ordering clause, judged by a pattern rule, not this key's band)

and its role follows from both (clause_role):

    firm  + adequate           acceptance    counted pass/fail; may pass or block readiness and flight
    firm  + any other band     fit-band      a band a fit may use; the band is re-derived from the source's printed
    soft                       fit-band      interval (band_task) before any model value for the target is read
    hazy                       report-only   always printed with its counterfactual; never counts, blocks or credits
    contested                  carry-both    both readings carried and flagged (PROCESS 27); report-only

A key's band tests its band clauses (dir, size, no-effect; all clauses when it has none of those), so the KEY's role
(key_role) is the weakest band clause's role: a key counts as a real test only when every band clause is firm and the band
is adequate. Interaction and ordering clauses never make a key count; they say what a pattern rule may decide.

Reconciliation: the two grades agree -> that grade; one step apart -> the weaker; contested against hazy ->
hazy (never credit); further apart, or contested against firm or soft -> contested. A grade written after the target's
first model read is in force only with two blind grades by different graders. `evidence_override` (with its reason) is
allowed only where both graders graded hazy on the band alone (NULL) and stated the evidence's own grade, which is the
conflation removed. A raised grade needs `upgrade_source` (new evidence; never a model pass).

    python3 target_grades.py                 grades in force, by clause and by key
    python3 target_grades.py --worklist      (also target_registry.py --grade-worklist; shows grades)
    python3 target_grades.py --worklist --blind   ids and clause text only: what a blind grader may be given
"""
from __future__ import annotations

import collections
import datetime as dt
import math
import re
import sys

GRADES = ("firm", "soft", "hazy", "contested")
RANK = {"firm": 0, "soft": 1, "hazy": 2, "contested": 3}  # weakest wins for a key
STEP = {"firm": 0, "soft": 1, "hazy": 2}
ADEQUACY = ("adequate", "admits-null", "null-clause", "no-band")
ROLES = ("acceptance", "fit-band", "report-only", "carry-both")
STATUSES = {"in-force", "pending-second-grade"}
BAND_CLAUSES = ("dir", "size", "no-effect")
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
NULL_VALUE = _SB.restore("model/target_grades.py:NULL_VALUE", {
              "M1_prevail_ratio": 1.0,  # mixed pairs settling right / settling wrong: parity is 1 (D0045)
              # N1_low claims the committed minority FAILS to overturn the convention: the null it rules out is the
              # source's 50% success line (Centola et al. 2018), not 0 (claim type from the blind re-derivation, 9 Nov)
              "N1_low": 0.5})
EDGE_EPS = 1e-6  # a one-sided band whose edge sits at the null (TK_trap's [sealed]) admits it: a null passes half the time
HAZE = ("NOINT", "CI0", "N", "ID", "AGE", "FORK", "QUAL", "NULL")


def reconcile(a: str, b: str) -> tuple:
    if a == b:
        return a, "agree"
    if {a, b} == {"contested", "hazy"}:
        return "hazy", "contested vs hazy: hazy (never credit)"
    if a in STEP and b in STEP and abs(STEP[a] - STEP[b]) == 1:
        return max(a, b, key=STEP.get), "one step apart: the weaker"
    return "contested", "two steps apart, or contested vs firm/soft: contested"


def band_adequacy(key: str, cid: str, band) -> str:
    if cid == "no-effect":
        return "null-clause"
    if cid not in BAND_CLAUSES:
        return "no-band"
    lo, hi = float(band[0]), float(band[1])
    z = NULL_VALUE.get(key, 0.0)
    near = lambda x: math.isfinite(x) and abs(x - z) <= EDGE_EPS
    return "admits-null" if (lo <= z <= hi or near(lo) or near(hi)) else "adequate"


def clause_role(grade: str, adequacy: str) -> str:
    if grade == "firm":
        return "acceptance" if adequacy == "adequate" else "fit-band"
    return {"soft": "fit-band", "hazy": "report-only", "contested": "carry-both"}[grade]


def _date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


def _set(v) -> bool:
    return v is not None and not (isinstance(v, str) and (not v.strip() or v.strip().lower().startswith("unspecified")))


def graded_after_first_read(e: dict, c: dict) -> bool:
    """True when the earliest grade was written on or after the target's first model read (or that date is unrecorded:
    every banded key had been scored before the registry existed)."""
    first = _date((e.get("first_model_read") or {}).get("at"))
    ds = [_date(g.get("graded_at")) for g in c.get("grades") or [] if isinstance(g, dict)]
    ds = [d for d in ds if d]
    return first is None or not ds or min(ds) >= first


CROSS_FAMILY_FROM = dt.date(2026, 11, 10)  # PROCESS §47 (David, 10 Nov 2026): grades from this date need two families


def model_family(g: dict) -> str:
    """The model family behind a grade: its `model_family` field, else 'claude' for an agent of this programme's
    sessions (graded_by 'agent:...' or 'claude/...'), else 'human' for 'human:...'. A cross-family grade written
    through shared/llm.py names its family (e.g. 'openai') and its served model."""
    if _set(g.get("model_family")):
        return str(g["model_family"]).lower()
    by = str(g.get("graded_by", "")).lower()
    return "human" if by.startswith("human") else "claude"


# PLAYBOOK 4.4 as written (David, 10 Nov 2026): evidence is hazy when any haze code holds; soft is only "sound but
# direction-only" (no interval on the subset; ages pooled with the model's inside). A soft grade that names a haze code
# contradicts its own record. Grades store their codes in prose, so the names are read from the basis; pooled-age AGE
# (the rule's own soft example) is not counted.
def named_codes(basis: str) -> set:
    """Haze codes a grader explicitly NAMED in a basis (not prose that merely describes a feature)."""
    b = str(basis or "")
    out = set()
    for m in re.finditer(r"[Cc]odes?\s*[:=]?\s*((?:\b(?:CI0|NOINT|N|ID|AGE|FORK|QUAL|NULL)\b[\s,/;&+and]*)+)", b):
        out |= set(re.findall(r"\b(CI0|NOINT|N|ID|AGE|FORK|QUAL)\b", m.group(1)))
    out |= set(re.findall(r"\b(CI0|NOINT|FORK|QUAL)\b", b))
    for c in ("N","ID","AGE"):
        if re.search(rf"(?:^|[\s(\[;,]){c}(?:[):,;/]|\s*[:(]|\s*,\s*(?:CI0|N|ID|AGE|FORK|QUAL))", b) or re.search(rf"\({c}\)|^{c}[\s:/.]", b):
            out.add(c)
    return out
def pooled_age_only(basis: str) -> bool:
    b = str(basis or "").lower()
    return (re.search(r"\bpool(s|ed|ing)?\b", b) is not None or "(part)" in b or "part)" in b) and not re.search(r"mismatch|\boff\b|outside the model|off-age|no on-age|university|undergrad|adult", b)


def soft_code_breach(g: dict) -> set:
    """Haze codes a soft blind grade names (its `codes` field or its basis); empty when the grade keeps the rule."""
    if not isinstance(g, dict) or g.get("grade") != "soft":
        return set()
    nc = set(g.get("codes") or []) & set(HAZE) | named_codes(g.get("basis"))
    if "AGE" in nc and pooled_age_only(g.get("basis")):
        nc.discard("AGE")
    return nc


def blind_pair(c: dict) -> bool:
    """Two blind grades by different graders. Grades dated on or after CROSS_FAMILY_FROM also need two model
    families among them (PROCESS §47): two Claude graders do not make the pair. Earlier grades keep the old rule."""
    gs = [g for g in c.get("grades") or [] if isinstance(g, dict) and g.get("blind") is True and g.get("grade") in GRADES]
    if len({g.get("graded_by") for g in gs}) < 2:
        return False
    new = [g for g in gs if (_date(g.get("graded_at")) or dt.date.min) >= CROSS_FAMILY_FROM]
    return not new or len({model_family(g) for g in gs}) >= 2


def check_entry(k: str, e: dict) -> list:
    P = []
    cl = e.get("clauses")
    if cl is None:
        return P  # ungraded: listed by the worklist, never a failure
    if not isinstance(cl, list) or not cl:
        return [f"{k}: clauses must be a non-empty list (omit the block for an ungraded target)"]
    ids = collections.Counter(c.get("id") for c in cl if isinstance(c, dict))
    P += [f"{k}: clause id {i!r} used {n} times" for i, n in ids.items() if n > 1]
    for c in cl:
        if not isinstance(c, dict) or not _set(c.get("id")) or not _set(c.get("text")):
            P.append(f"{k}: clause {c!r} needs an id and text")
            continue
        cid = f"{k}.{c['id']}"
        g = c.get("grade")
        if g not in GRADES:
            P.append(f"{cid}: grade {g!r} not in {GRADES}")
            continue
        gs = c.get("grades")
        if not isinstance(gs, list) or not gs:
            P.append(f"{cid}: grades (the graders' records) missing")
            continue
        for x in gs:
            if not isinstance(x, dict) or x.get("grade") not in GRADES or not _set(x.get("graded_by")) \
                    or x.get("blind") not in (True, False) or _date(x.get("graded_at")) is None or not _set(x.get("basis")):
                P.append(f"{cid}: each grade needs grade, basis, graded_by, graded_at and blind")
        # A held-out band is read from the private file (D0068). Without it the clause's band_adequacy and the role that
        # follows from it are checked only with LEARNERSIM_SEALED_BANDS set, never read off the missing band as [0, 0].
        sealed = "band" not in e and "band" in (e.get("sealed_fields") or [])
        adq = None if sealed else band_adequacy(k, c["id"], e.get("band", [0, 0]))
        if not sealed and c.get("band_adequacy") != adq:
            P.append(f"{cid}: band_adequacy {c.get('band_adequacy')!r} but the band {e.get('band')} gives {adq}")
        if not sealed and c.get("role") != clause_role(g, adq):
            P.append(f"{cid}: role {c.get('role')!r} does not follow from grade {g} and band {adq} "
                     f"(must be {clause_role(g, adq)})")
        if g in ("hazy", "contested") and c.get("counterfactual_print") is not True:
            P.append(f"{cid}: a {g} clause needs counterfactual_print: true")
        if g in ("firm", "soft") and adq == "admits-null" and not isinstance(c.get("band_task"), dict):
            P.append(f"{cid}: {g} evidence on a band that admits the null needs a band_task (re-derive from the printed interval)")
        bt = c.get("band_task")
        if isinstance(bt, dict) and bt.get("status") == "re-derived":
            if not (isinstance(bt.get("band"), list) and len(bt["band"]) == 2 and _set(bt.get("from"))
                    and bt.get("blind") is True and _date(bt.get("written_at"))):
                P.append(f"{cid}: a re-derived band needs band [lo, hi], from, written_at and blind: true")
            elif band_adequacy(k, c["id"], bt["band"]) != "adequate":
                P.append(f"{cid}: the re-derived band {bt['band']} still admits the null")
        for gr in gs:
            bad = soft_code_breach(gr) if isinstance(gr, dict) and gr.get("blind") is True else set()
            if bad:
                P.append(f"{cid}: a soft grade by {gr.get('grader') or gr.get('graded_by')} names {', '.join(sorted(bad))}: "
                         f"PLAYBOOK 4.4 makes it hazy (record the soft under corrected_from)")
        st = c.get("status")
        if st not in STATUSES:
            P.append(f"{cid}: status {st!r} not in {sorted(STATUSES)}")
        blind = [x for x in gs if isinstance(x, dict) and x.get("blind") is True and x.get("grade") in GRADES]
        ov = c.get("evidence_override")
        if ov is not None:
            if not (isinstance(ov, dict) and ov.get("grade") == g and _set(ov.get("reason"))):
                P.append(f"{cid}: evidence_override needs grade (= the clause's grade) and reason")
            elif not (len(blind) >= 2 and all(x["grade"] == "hazy" and "NULL" in str(x.get("basis", "")) for x in blind)):
                P.append(f"{cid}: evidence_override is allowed only where both blind grades are hazy on NULL")
        elif len(blind) >= 2 and st == "in-force":
            want = reconcile(blind[0]["grade"], blind[1]["grade"])[0]
            if g != want:
                P.append(f"{cid}: in-force grade {g} but the two blind grades reconcile to {want}")
        if st == "in-force" and graded_after_first_read(e, c) and not blind_pair(c):
            P.append(f"{cid}: in force, but graded after the target's first model read without two blind grades by "
                     f"different graders (PLAYBOOK §4.4); set status pending-second-grade")
        cls = (e.get("source") or {}).get("class") if isinstance(e.get("source"), dict) else None
        if (cls == "internal" and c.get("role") == "acceptance") or \
                (cls == "none" and c.get("role") not in ("report-only", "carry-both")):
            P.append(f"{cid}: role {c.get('role')} on a target whose only source is {cls} (PLAYBOOK §4.4: not a test of "
                     f"the model; a calibration at most when internal, report-only when none)")
        prev = c.get("upgraded_from")
        if prev in GRADES and RANK[g] < RANK[prev] and not _set(c.get("upgrade_source")):
            P.append(f"{cid}: raised from {prev} to {g} with no upgrade_source (new evidence only; never a model pass)")
    return P


def in_force(e: dict) -> list:
    return [c for c in e.get("clauses") or [] if isinstance(c, dict) and c.get("status") == "in-force" and c.get("grade") in GRADES]


def key_role(e: dict):
    """The role of the key's band, from its in-force band clauses (weakest wins); None when ungraded or not in force
    (the key then keeps its registry role and the scorer and readiness treat it as before)."""
    cl = in_force(e)
    if not cl:
        return None
    band = [c for c in cl if c["id"] in BAND_CLAUSES] or cl
    if any(c["grade"] == "contested" for c in band):
        return "carry-both"
    if any(c["grade"] == "hazy" for c in band):
        return "report-only"
    return "acceptance" if all(c.get("role") == "acceptance" for c in band) else "fit-band"


def counts_as_test(e: dict) -> bool:
    """The key's band may pass or fail a verdict, readiness or a flight. Ungraded keys keep the old behaviour (True)."""
    r = key_role(e)
    return r is None or r == "acceptance"


def graded_not_test(ents: dict) -> dict:
    """key -> its role, for every graded key that is not an acceptance test (reported, never counted, never blocks)."""
    return {k: key_role(e) for k, e in ents.items() if key_role(e) not in (None, "acceptance")}


def pattern_role(keys, ents: dict):
    """: the role of a PATTERN from its deciding keys' grades. None when none of its deciding keys is graded (the
    pattern counts as before); "acceptance" when every graded deciding key is an acceptance test; "acceptance-reduced"
    when some are and others are not (the pattern is judged on its acceptance keys alone, and until a harm gate on those
    keys alone is built its harm is reported, not a veto); else the weakest role among its graded keys (carry-both,
    report-only, fit-band), and the pattern's verdict is printed, not counted."""
    roles = [key_role(ents[k]) for k in keys if k in ents and key_role(ents[k]) is not None]
    if not roles:
        return None
    if all(r == "acceptance" for r in roles):
        return "acceptance"
    if "acceptance" in roles:
        return "acceptance-reduced"  # judged on its acceptance keys alone (status.py); its harm does not veto yet
    for r in ("carry-both", "report-only", "fit-band"):
        if r in roles:
            return r


def patterns_not_counted(ents: dict, deciding) -> dict:
    """pid -> role, for every pattern that graded scoring prints but does not count. `deciding` maps pid to its
    deciding keys (score.deciding_keys)."""
    out = {}
    for pid, keys in deciding.items():
        r = pattern_role(keys, ents)
        if r not in (None, "acceptance"):
            out[pid] = r
    return out


def counterfactual_keys(ents: dict) -> list:
    """Keys with a hazy or contested clause in force: every run prints what their verdict would be if counted."""
    return sorted(k for k, e in ents.items() if any(c.get("counterfactual_print") for c in in_force(e)))


def band_tasks(ents: dict) -> list:
    return [(k, c["id"], c["band_task"]) for k, e in sorted(ents.items()) for c in in_force(e)
            if isinstance(c.get("band_task"), dict)]


def worklist(reg_entries: dict, blind: bool = False) -> str:
    """Ungraded targets (held-out first, then tuned, then diagnostic), clauses awaiting a second blind grade, and open
    band re-derivations. blind=True prints ids and clause text only: no grade, role or basis."""
    order = {"held-out": 0, "tuned": 1, "diagnostic": 2}
    ung = sorted((k for k, e in reg_entries.items() if not e.get("clauses")),
                 key=lambda k: (order.get(reg_entries[k].get("role"), 3), k))
    out = [] if blind else ["WARNING: this list shows grades, roles and bases. Do not give it to a blind grader; use "
                            "--grade-worklist --blind.", ""]
    out.append(f"## ungraded ({len(ung)}): held-out first")
    out += [f"  {k}" if blind else f"  {k:<28} {reg_entries[k].get('role', '?'):<10} {reg_entries[k].get('pattern', '?')}"
            for k in ung]
    pend = [(k, c) for k, e in sorted(reg_entries.items()) for c in e.get("clauses") or []
            if isinstance(c, dict) and c.get("status") != "in-force"]
    out.append(f"## awaiting a second blind grade ({len(pend)} clauses)")
    for k, c in pend:
        out.append(f"  {k}.{c.get('id')}: {c.get('text', '')}" if blind
                   else f"  {k + '.' + str(c.get('id')):<34} {c.get('grade', '?'):<10}")
    open_t = [(k, cid, t) for k, cid, t in band_tasks(reg_entries) if t.get("status") == "open"]
    out.append(f"## band re-derivations open ({len(open_t)}): from the source's printed interval, by an agent who has "
               f"read no model value for the target")
    for k, cid, t in open_t:
        txt = next(c.get("text", "") for c in reg_entries[k]["clauses"] if c.get("id") == cid)
        out.append(f"  {k}.{cid}: {txt}" + ("" if blind else f"  ({t.get('needs', '')})"))
    return "\n".join(out)


def summary(reg_entries: dict) -> str:
    graded = {k: e for k, e in reg_entries.items() if e.get("clauses")}
    cl = [c for e in graded.values() for c in in_force(e)]
    g = collections.Counter(c["grade"] for c in cl)
    r = collections.Counter(c["role"] for c in cl)
    kr = collections.Counter(key_role(e) for e in graded.values())
    tests = sorted(k for k, e in graded.items() if key_role(e) == "acceptance")
    # a key restated under another (targets.RESTATED) is never scored: its successor is; list it apart (D0030)
    import targets as _T
    retired = sorted(k for k in tests if k in _T.RESTATED)
    tests = [k for k in tests if k not in retired]
    return "\n".join([
        f"graded {len(graded)} of {len(reg_entries)} targets; {len(cl)} clauses in force",
        "clauses by evidence grade: " + ", ".join(f"{x} {g.get(x, 0)}" for x in GRADES),
        "clauses by role: " + ", ".join(f"{x} {r.get(x, 0)}" for x in ROLES),
        "keys by role (weakest band clause): " + ", ".join(f"{x} {kr.get(x, 0)}" for x in ROLES),
        f"keys that count as tests: {', '.join(tests) or 'none'}"
        + (f" (retired, scored under their restatement: {', '.join(retired)})" if retired else ""),
        "band re-derivations: " + ", ".join(f"{k}.{c} {t.get('status')}" for k, c, t in band_tasks(graded))])


def main(argv=None) -> int:
    import target_registry as R
    a = sys.argv[1:] if argv is None else argv
    ents = R.entries(R.load())
    print(worklist(ents, blind="--blind" in a) if "--worklist" in a else summary(ents))
    return 0


if __name__ == "__main__":
    sys.exit(main())
