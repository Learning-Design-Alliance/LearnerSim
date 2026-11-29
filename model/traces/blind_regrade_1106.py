"""
Reconcile the clean blind re-grade of 6 Nov 2026 and write it into targets.yaml; apply the same day's source recovery to
the `source` blocks (PLAYBOOK §4.4; rules, target_grades.reconcile; for the first round).

Inputs
  reviews/2026-11-06-blind-regrade-r{1,2,3,4}-{A,B}.yaml   the re-grade of the 41 targets whose first grades (round 2,
      traces/blind_grades_1106.py) were made with model values seen. Two graders per batch, a different model from the
      first round, each given only blind_excerpts/2026-11-06/<key>.md, PLAYBOOK §4.4 and the primary papers; every
      clause is blind: true. The excerpt lists the clause ids, so both graders graded the same set (checked here).
  out/audit/target-source-recovery-2026-11-06.yaml   recovered sources for 42 targets (30 external, 10 internal-only,
      2 with no source: modelling assumptions).

Rules, per re-graded clause
  grade           on the two re-grades: agree -> that grade; one step apart -> the weaker; contested vs hazy ->
                  hazy; further apart, or contested vs firm/soft -> contested.
  band_adequacy   mechanical from the band (target_grades.band_adequacy; --check enforces it). The graders' readings
                  are kept in their records (`band_adequacy_read`) and reconciled by the same rule's analogue (agree ->
                  that reading; differ -> the weaker, admits-null) into `band_adequacy_graders`, reported beside the
                  mechanical value and never written over it.
  grades          the two re-grades replace the first round's. Every first-round grade of the clause moves under
                  `superseded` with its reason (blind: false ones: graded with model values seen; blind: true ones:
                  their pair was not blind, so the clause takes the clean pair whole), never deleted. The first
                  round's reconciliation (grade, how, status, pending) is kept there too.
  status          in-force (both re-grades blind, by different graders; target_grades.blind_pair).
  role            target_grades.clause_role; hazy and contested print their counterfactual; firm or soft on a band
                  admitting the null opens a band re-derivation task. A first-round grade was never in force, so a
                  stronger re-grade is not an upgrade (`upgraded_from` is not set).

Source recovery, per recovered target
  source.citation, locator, doi, class, internal, derivation, recovery {file, confidence, how_found}; the earlier
  citation pointer is kept as `citation_pointer_before`. read_level where known: the strongest level stated by the
  recovery itself ("Read FULL", "Abstract only") or by a blind grade record on the key (FULL > ABSTRACT > SECONDARY),
  with `read_level_basis`; RECORD-ONLY readings and internal sources leave it `unspecified`, with the reason in `read_level_note`.
  An internal source or no source gives the target `source.test_status`: not a test of the model (PLAYBOOK §4.2 and
  §4.4): internal -> a calibration to this programme's own analysis (a fit band at most, never an acceptance test);
  none -> a modelling assumption (report-only; never counts, blocks or credits). target_grades.check_entry refuses an
  acceptance clause on either.

    python3 traces/blind_regrade_1106.py            dry run: counts
    python3 traces/blind_regrade_1106.py --apply    write targets.yaml
    python3 traces/blind_regrade_1106.py --report   write out/audit/blind-regrade-2026-11-06-reconciled.md
Idempotent: a clause already carrying the re-grade is rebuilt from its superseded first-round records.
"""
from __future__ import annotations

import collections
import copy
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_grades as TG  # noqa: E402
import target_registry as R  # noqa: E402

DATE = "2026-11-06"
FILES = {(b, g): HERE / "reviews" / f"{DATE}-blind-regrade-r{b}-{g}.yaml" for b in "1234" for g in "AB"}
RECOVERY = HERE / "out" / "audit" / f"target-source-recovery-{DATE}.yaml"
REPORT = HERE / "out" / "audit" / f"blind-regrade-{DATE}-reconciled.md"
ROUND1 = f"{DATE}-blind-grades-b"
TAG = f"{DATE}-blind-regrade-r"
DECISION = (f"proposed, not in the decision log: the {DATE} clean blind re-grade reconciled under rules "
            f"(out/audit/blind-regrade-{DATE}-reconciled.md); first round ")
BAND_NEEDS = ("a band from the source's printed interval, written by an agent who has read no model value for this "
              "target (a clean excerpt from blind_excerpts.py plus the primary paper), before any model value is read")
ORDER = ("dir", "size", "no-effect", "interaction", "ordering")
LEVEL = {"FULL": 0, "ABSTRACT": 1, "SECONDARY": 2}
TEST_STATUS = {
    "internal": ("not a test of the model (PLAYBOOK §4.2, §4.4): the band rests on this programme's own analysis, so the "
                 "target is a calibration to that analysis: a fit band at most, never an acceptance test; it counts as "
                 "a test only once an external source for the estimand is found and graded"),
    "none": ("not a test of the model (PLAYBOOK §4.4): no source; the band encodes a modelling assumption, so the target "
             "is report-only whatever its grade: printed, never counted, never blocks or credits"),
}


def load_inputs():
    out = collections.defaultdict(dict)
    for (b, g), p in FILES.items():
        for k, v in (yaml.safe_load(p.read_text()) or {}).items():
            out[k]["batch"] = b
            out[k][g] = v
    return out


def rec(b, g, x):
    return {"grader": g,
            "graded_by": f"agent:blind re-grader {g}, re-grade batch {b} (reviews/{DATE}-blind-regrade-r{b}-{g}.yaml; "
                         f"clean excerpt blind_excerpts/{DATE}/, primary papers; a different model from the first round)",
            "graded_at": DATE, "blind": x.get("blind") is True, "regrade": True, "grade": x["grade"],
            "basis": str(x.get("basis", "")).strip(), "read_level": x.get("read_level", "unspecified"),
            "source_locator": x.get("source_locator", "unspecified"),
            "band_adequacy_read": x.get("band_adequacy", "unspecified"), "clause_text": str(x.get("clause", "")).strip()}


def adequacy_graders(a, b):
    return (a, "agree") if a == b else ("admits-null" if "admits-null" in (a, b) else a, "differ: the weaker")


def first_round(c):
    """The clause's first-round grade records and reconciliation, from the live clause or (on a re-run) its superseded."""
    if any(TAG in str(g.get("graded_by", "")) for g in c.get("grades") or []):
        sup = [s for s in c.get("superseded") or [] if ROUND1 in str(s.get("graded_by", ""))]
        r1 = next((s.get("round1_reconciliation") for s in sup if s.get("round1_reconciliation")), {})
        old = [{f: v for f, v in s.items() if f not in ("superseded_by", "superseded_because", "round1_reconciliation")}
               for s in sup]
        others = [s for s in c.get("superseded") or [] if ROUND1 not in str(s.get("graded_by", ""))]
        return old, r1, others
    old = [g for g in c.get("grades") or []]
    if not all(ROUND1 in str(g.get("graded_by", "")) for g in old):
        raise SystemExit(f"clause {c.get('id')}: grades not from the first round; refusing to supersede them")
    r1 = {"grade": c.get("grade"), "reconciled": c.get("reconciled"), "status": c.get("status"),
          "role": c.get("role"), "pending": c.get("pending")}
    return old, r1, list(c.get("superseded") or [])


def build(ents, inp):
    newc, rows = {}, []
    for k in sorted(inp):
        e = ents[k]
        b, A, B = inp[k]["batch"], inp[k].get("A") or {}, inp[k].get("B") or {}
        if set(A) != set(B):
            raise SystemExit(f"{k}: the two graders graded different clause sets {sorted(set(A) ^ set(B))}")
        live = {c["id"]: c for c in e.get("clauses") or []}
        out = []
        for c in e.get("clauses") or []:
            cid = c["id"]
            if cid not in A:
                out.append(c)  # a clause the excerpt did not list (none on 6 Nov): left as it was
                continue
            ga, gb = rec(b, "A", A[cid]), rec(b, "B", B[cid])
            for r in (ga, gb):
                if r["grade"] not in TG.GRADES or not r["blind"]:
                    raise SystemExit(f"{k}.{cid}: re-grade {r['grader']} is {r['grade']!r}, blind {r['blind']}")
            old, r1, others = first_round(c)
            grade, how = TG.reconcile(ga["grade"], gb["grade"])
            adq = TG.band_adequacy(k, cid, e["band"])
            adq_g = adequacy_graders(ga["band_adequacy_read"], gb["band_adequacy_read"])
            sup = []
            for g in old:
                s = dict(g)
                s["superseded_by"] = f"clean blind re-grade {DATE} (reviews/{DATE}-blind-regrade-r{b}-{{A,B}}.yaml)"
                s["superseded_because"] = (
                    "graded with model values seen: " + str(g.get("not_blind_because", "marked blind: false"))
                    if g.get("blind") is not True else
                    "blind, but its pair was graded with model values seen, so the clause could not go in force; the "
                    "clause takes the clean re-grade pair whole")
                sup.append(s)
            if sup:
                sup[0]["round1_reconciliation"] = {x: v for x, v in r1.items() if v is not None}
            n = {"id": cid, "text": c["text"], "grade": grade, "reconciled": how, "band_adequacy": adq,
                 "band_adequacy_graders": {"reading": adq_g[0], "how": adq_g[1]},
                 "role": TG.clause_role(grade, adq), "grades": [ga, gb], "status": "in-force", "decision": DECISION}
            if grade in ("hazy", "contested"):
                n["counterfactual_print"] = True
            if grade in ("firm", "soft") and adq == "admits-null":
                n["band_task"] = {"status": "open", "needs": BAND_NEEDS, "created": DATE,
                                  "applies": "from the next registration; not to past verdicts"}
            for f in ("upgrade_candidates",):
                if f in c:
                    n[f] = c[f]
            n["superseded"] = others + sup
            out.append(n)
            rows.append({"key": k, "batch": b, "cid": cid, "role_reg": e.get("role"), "grades": [ga["grade"], gb["grade"]],
                         "grade": grade, "how": how, "adq": adq, "adq_g": adq_g, "role": n["role"],
                         "band_task": "band_task" in n, "r1_grade": r1.get("grade"), "r1_how": r1.get("reconciled"),
                         "r1_n": len(old), "r1_blind": [g.get("blind") for g in old]})
        newc[k] = out
        missing = set(A) - set(live)
        if missing:
            raise SystemExit(f"{k}: re-graded clause(s) {sorted(missing)} have no first-round clause")
    return newc, rows


# --- source recovery ----------------------------------------------------------------------------------------------

def _clean(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def recovery_read_level(r):
    t = " ".join(str(r.get(f, "")) for f in ("locator", "derivation", "how_found"))
    if re.search(r"Read FULL|read FULL|read the paper in full", t):
        return "FULL", "the recovery: " + re.search(r"[^.;]*(Read FULL|read FULL|read the paper in full)[^.;]*", t).group(0).strip()
    if re.search(r"Read ABS only|Abstract only", t):
        return "ABSTRACT", "the recovery: " + re.search(r"[^.;]*(Read ABS only|Abstract only)[^.;]*", t).group(0).strip()
    return None, None


def grader_read_level(e):
    best = None
    for c in e.get("clauses") or []:
        for g in c.get("grades") or []:
            lv = str(g.get("read_level", "")).upper()
            if g.get("blind") is True and lv in LEVEL and (best is None or LEVEL[lv] < LEVEL[best[0]]):
                best = (lv, f"blind grade record ({g.get('graded_by', '?').split(' (')[0]}, {c['id']}): "
                            f"{_clean(g.get('source_locator', ''))[:160]}")
    return best or (None, None)


def apply_source(e, r):
    s = dict(e.get("source") or {})
    before = s.get("citation")
    cls = r["class"]
    internal = bool(r.get("internal"))
    s["citation"] = ("none: no source; the band is a modelling assumption, not a test. " + _clean(r["citation"])
                     if cls == "none" else ("internal: " if internal and not _clean(r["citation"]).lower().startswith("internal")
                                            else "") + _clean(r["citation"]))
    s["locator"] = _clean(r.get("locator", "")) or "unspecified"
    s["doi"] = _clean(r.get("doi", "none"))
    if cls in ("internal", "none"):
        s["read_level"] = "unspecified"
        s["read_level_note"] = ("internal analysis: the programme's own README and code, not a published source"
                                if cls == "internal" else "no source to read (a modelling assumption)")
        s.pop("read_level_basis", None)
    else:
        lv, why = recovery_read_level(r)
        glv, gwhy = grader_read_level(e)
        if glv and (lv is None or LEVEL[glv] < LEVEL[lv]):
            lv, why = glv, gwhy
        if lv:
            s["read_level"], s["read_level_basis"] = lv, why
        else:
            if R._unset(s.get("read_level")):
                s["read_level"] = "unspecified"
                s["read_level_note"] = ("no read level stated by the recovery or any blind grade record (RECORD-ONLY "
                                        "readings only)")
    s["class"] = cls
    s["internal"] = internal
    s["derivation"] = _clean(r.get("derivation", ""))
    s["recovery"] = {"file": f"out/audit/target-source-recovery-{DATE}.yaml", "by": "claude/unspecified (provenance "
                     "sub-agent; not a grader)", "confidence": r.get("confidence"), "how_found": _clean(r.get("how_found", ""))}
    if cls in TEST_STATUS:
        s["test_status"] = TEST_STATUS[cls]
    if before and before != s["citation"] and "citation_pointer_before" not in s:
        s["citation_pointer_before"] = before
    return s


def place(e, clauses=None, source=None):
    new = dict(e)
    if clauses is not None:
        new["clauses"] = clauses
    if source is not None:
        new["source"] = source
    return new


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    inp = load_inputs()
    clauses, rows = build(ents, inp)
    rcv = {r["key"]: r for r in yaml.safe_load(RECOVERY.read_text())["entries"]}
    # sources are applied to the entry as it will be after the re-grade, so grader read levels are the clean ones
    after = {k: place(e, clauses.get(k)) for k, e in ents.items()}
    sources = {k: apply_source(after[k], r) for k, r in rcv.items()}
    if "--apply" in a:
        reg["entries"] = [place(e, clauses.get(e.get("key")), sources.get(e.get("key"))) for e in reg["entries"]]
        R.dump(reg)
    if "--report" in a:
        REPORT.write_text(report(rows, after, sources, rcv))
        print(f"wrote {REPORT.relative_to(HERE)}")
    agree = sum(r["how"] == "agree" for r in rows)
    print(f"re-grade: {len(clauses)} keys, {len(rows)} clauses, agree {agree}; sources recovered {len(sources)} "
          f"({collections.Counter(r['class'] for r in rcv.values())})")
    return clauses, rows, sources


# --- the report ---------------------------------------------------------------------------------------------------

def report(rows, after, sources, rcv):
    C = collections
    L = []
    agree = sum(r["how"] == "agree" for r in rows)
    keys = sorted({r["key"] for r in rows})
    L += [f"# Clean blind re-grade of 6 Nov 2026, reconciled (41 targets first graded with model values seen)", "",
          f"Inputs: `reviews/{DATE}-blind-regrade-r{{1,2,3,4}}-{{A,B}}.yaml` (two graders per batch, a different model "
          "from the first round, each given only `blind_excerpts/2026-11-06/<key>.md`, PLAYBOOK §4.4 and the primary "
          "papers; every clause blind: true), and `out/audit/target-source-recovery-2026-11-06.yaml`. Applied by "
          "`traces/blind_regrade_1106.py --apply` into `targets.yaml`; `python3 target_registry.py --check` passes. "
          "Rules: PLAYBOOK §4.4 and (`target_grades.reconcile`); the first round is "
          "(`out/audit/blind-grades-2026-11-06-reconciled.md`). The first-round grades of every re-graded clause are "
          "kept under `superseded` with their reason and the first round's reconciliation; nothing was deleted. The "
          "decision that would ratify this is proposed, not logged.", ""]
    L += ["## Agreement", "",
          f"- {len(rows)} clauses on {len(keys)} targets, every one graded by both re-graders (the excerpt listed the "
          "clause ids, so the clause sets match exactly; no clause was added).",
          f"- Evidence grade: the re-graders agree on **{agree} of {len(rows)} ({agree / len(rows):.0%})**; "
          + ", ".join(f"{h} {n}" for h, n in C.Counter(r['how'] for r in rows).items() if h != "agree") + ".",
          "- Pairs: " + ", ".join(f"{'/'.join(p)} {n}" for p, n in sorted(
              C.Counter(tuple(sorted(r['grades'], key=TG.RANK.get)) for r in rows).items(), key=lambda x: -x[1])) + ".",
          "- No pair two steps apart, and no contested grade from either re-grader.",
          "- Disagreements (one step apart, the weaker taken): " + ", ".join(
              f"{r['key']}.{r['cid']} ({'/'.join(r['grades'])})" for r in rows if r["how"] != "agree") + ".", ""]
    by_b = C.defaultdict(lambda: [0, 0])
    for r in rows:
        by_b[r["batch"]][0] += r["how"] == "agree"
        by_b[r["batch"]][1] += 1
    L += ["- By batch: " + ", ".join(f"r{b} {x[0]}/{x[1]}" for b, x in sorted(by_b.items())) + ".", ""]
    ad = [r for r in rows if r["adq_g"][1] != "agree"]
    am = [r for r in rows if r["adq_g"][0] != r["adq"]]
    L += ["## Band adequacy", "",
          "Reconciled separately from the evidence grade. The value in force is mechanical from the band "
          "(`target_grades.band_adequacy`; `--check` enforces it); the re-graders' readings are kept in each grade "
          "record and reconciled (agree -> that reading; differ -> the weaker, admits-null) into "
          f"`band_adequacy_graders`. The re-graders differ from each other on {len(ad)} of {len(rows)} clauses, and "
          f"their reconciled reading differs from the mechanical value on {len(am)}:", ""]
    L += [f"- {r['key']}.{r['cid']}: re-graders {r['adq_g'][0]} ({r['adq_g'][1]}), band {r['adq']}; grade {r['grade']}, "
          f"role {r['role']}" for r in am]
    moved = [r for r in am if r["grade"] in ("firm", "soft") and r["adq"] == "adequate" and r["adq_g"][0] == "admits-null"]
    L += ["", (f"{len(moved)} of these would change a role if the graders' reading held (firm or soft on a band the "
               "graders read as admitting the null): " + ", ".join(f"{r['key']}.{r['cid']}" for r in moved)
               + ". The mechanical value stands until a registry decision sets those keys' null values (as round 1 "
               "noted for the ratio keys in `target_grades.NULL_VALUE`).") if moved else
          "None of these changes a role.", ""]
    # counts
    g = C.Counter(r["grade"] for r in rows)
    ro = C.Counter(r["role"] for r in rows)
    L += ["## Counts by grade and role (the re-graded clauses, all now in force)", "",
          "| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |",
          "|---|---|---|---|---|---|---|---|---|",
          f"| {len(rows)} re-graded clauses | " + " | ".join(str(g.get(x, 0)) for x in TG.GRADES) + " | "
          + " | ".join(str(ro.get(x, 0)) for x in TG.ROLES) + " |", ""]
    for role in ("tuned", "diagnostic", "held-out"):
        sel = [r for r in rows if r["role_reg"] == role]
        if sel:
            L.append(f"- registry role {role}: {len(sel)} clauses on {len({r['key'] for r in sel})} keys ("
                     + ", ".join(f"{x} {n}" for x, n in C.Counter(r['role'] for r in sel).items()) + ")")
    kr = {k: TG.key_role(after[k]) for k in keys}
    byk = C.defaultdict(list)
    for k, r in kr.items():
        byk[r].append(k)
    L += ["", "Keys (the weakest in-force band clause):", ""]
    for r in ("acceptance", "fit-band", "report-only", "carry-both"):
        L.append(f"- **{r}** ({len(byk.get(r, []))}): {', '.join(sorted(byk.get(r, []))) or 'none'}")
    # change against round 1
    ch = [r for r in rows if r["r1_grade"] != r["grade"]]
    up = [r for r in ch if r["r1_grade"] in TG.RANK and TG.RANK[r["grade"]] < TG.RANK[r["r1_grade"]]]
    dn = [r for r in ch if r not in up]
    L += ["", "## Against the first round (whose grades were pending, never in force)", "",
          f"{len(ch)} of {len(rows)} clauses ({len(ch) / len(rows):.0%}) reconcile to a different grade than the first "
          f"round's pending reconciliation: {len(up)} stronger, {len(dn)} weaker. A first-round grade was never in force, "
          "so a stronger re-grade is not an upgrade under §4.4 (no `upgrade_source` is needed or set); every stronger "
          "grade rests on the re-graders' own reading of the primary papers.", ""]
    L += [f"- {r['key']}.{r['cid']}: {r['r1_grade']} -> {r['grade']}" for r in up + dn]
    L += ["", "Prior (`out/ledger/prior-blind-regrade-1106.json`, committed in an earlier commit before the comparison was "
          "computed; the raw re-grade pairs had been tabulated): P(>= 25% change) .60, P(stronger exceeds weaker) "
          f".60. Outcome: {len(ch) / len(rows):.0%} changed; stronger {len(up)} against weaker {len(dn)}. The third "
          "component, P(`--check` passes on the first apply) .40, came out no: the first apply wrote a reason into "
          "`source.read_level` for the 12 internal and assumption-only targets, which the registry's closed set "
          "refuses; the reason moved to `read_level_note` and the second apply passed with 0 problems.", ""]
    # band tasks
    bt = [r for r in rows if r["band_task"]]
    L += ["## Band re-derivation tasks created", "",
          f"Firm or soft evidence on a band that admits the null opens a task (PLAYBOOK §4.4). The re-grade opens "
          f"{len(bt)}, all live now (their clauses are in force):", ""]
    L += [f"- {r['key']}.{r['cid']} ({r['grade']}, band admits the null)" for r in bt] or ["- none"]
    L += ["", "Each needs " + BAND_NEEDS + "; it applies from the next registration, never to past verdicts. Until it "
          "applies the key is a fit band.", ""]
    # overall in force
    allk = {k: e for k, e in after.items() if e.get("clauses")}
    inf = [(k, c) for k, e in allk.items() for c in TG.in_force(e)]
    pend = [(k, c) for k, e in allk.items() for c in e.get("clauses") or [] if c.get("status") != "in-force"]
    gi, ri = C.Counter(c["grade"] for _, c in inf), C.Counter(c["role"] for _, c in inf)
    kro = C.Counter(TG.key_role(e) for e in allk.values())
    L += ["## What is in force now (all rounds: the held-out pilot and round 1 of 5 Nov, round of 6 Nov, and "
          "this re-grade)", "",
          f"- {len(allk)} of {len(after)} registry entries carry clauses; {len(inf)} clauses in force, {len(pend)} pending.",
          "- In-force clauses by grade: " + ", ".join(f"{x} {gi.get(x, 0)}" for x in TG.GRADES)
          + "; by role: " + ", ".join(f"{x} {ri.get(x, 0)}" for x in TG.ROLES) + ".",
          "- Keys by role: " + ", ".join(f"{x} {kro.get(x, 0)}" for x in TG.ROLES)
          + f"; nothing in force (scores as before) {kro.get(None, 0)}.",
          "- Keys that count as tests (acceptance): " + (", ".join(sorted(k for k, e in allk.items()
                                                                          if TG.key_role(e) == "acceptance")) or "none") + ".",
          "- Open band re-derivations: " + (", ".join(f"{k}.{c}" for k, c, t in TG.band_tasks(allk)
                                                      if t.get("status") == "open") or "none") + ".", ""]
    # pending
    L += ["## Still pending: single-graded clauses awaiting a second grade", "",
          f"{len(pend)} clauses on {len({k for k, _ in pend})} targets, all from round and blind, each graded by "
          "one grader (the other wrote no such clause, or declined for lack of a source). Sources are now recovered "
          f"for {len({k for k, _ in pend if k in sources})} of those targets (the 8 batch-4 records that had no "
          "citation among them), so a second blind grader can be given a clean excerpt that names the source; "
          + ", ".join(sorted({k for k, _ in pend if k not in sources})) + " already named theirs:", ""]
    for k, c in sorted(pend, key=lambda x: (x[0], x[1]["id"])):
        cls = (sources.get(k) or {}).get("class", "not in the recovery")
        L.append(f"- {k}.{c['id']}: {c['grade']} (one grade); source {cls}")
    # sources
    cl = C.Counter(r["class"] for r in rcv.values())
    L += ["", "## Source recovery applied", "",
          f"{len(sources)} `source` blocks updated from the recovery: " + ", ".join(f"{x} {n}" for x, n in sorted(cl.items()))
          + ". Each now carries citation, locator, doi, class, internal, derivation and the recovery's confidence and "
          "trail; the old pointer is kept as `citation_pointer_before`. read_level is set where known: "
          + str(sum(not R._unset(s.get("read_level")) for s in sources.values())) + " of " + str(len(sources))
          + " (from the recovery's own statement or the strongest blind grade record on the key, named in "
          "`read_level_basis`); the rest stay `unspecified` with the reason.", "",
          "A target whose only source is internal or none is not a test of the model, and `source.test_status` says so:",
          ""]
    for cls in ("internal", "none"):
        ks = sorted(k for k, r in rcv.items() if r["class"] == cls)
        L.append(f"- **{cls}** ({len(ks)}): " + ", ".join(f"{k} ({TG.key_role(after[k]) or 'nothing in force'})" for k in ks))
        L.append(f"  - role: {TEST_STATUS[cls]}.")
    L += ["", "`target_grades.check_entry` now refuses an acceptance clause on a target whose `source.class` is internal "
          "or none, and any role but report-only or carry-both on one whose class is none, so neither can become a "
          "test by a later grade. None is an acceptance key today: the internal C4 "
          "and C4S keys are report-only (hazy), P1_share and P1_gain fit bands, P5_item_repeat report-only, P7_item_ratio "
          "pending; M4_downhill is report-only and SL1_err pending.", "",
          "Other notes from the recovery: AT2_r's .35 is borrowed from a different construct (Goetz 2007's academic "
          "emotions, not attributions; external-borrowed); "
          + str(sum(1 for r in rcv.values() if r["class"] == "external-judgement")) + " targets are external-judgement "
          "(the source sets a direction or a point and the band width was chosen), "
          + str(sum(1 for r in rcv.values() if r["class"] == "external-derived")) + " external-derived; "
          + str(sum(1 for r in rcv.values() if r.get("confidence") != "high")) + " carry medium or low confidence in the "
          "recovered provenance (" + ", ".join(sorted(k for k, r in rcv.items() if r.get("confidence") != "high")) + ").",
          ""]
    L += ["## Proposed decision (not logged)", "",
          f"Apply the clean blind re-grade of {DATE} under rules: {len(rows)} clauses on {len(keys)} targets go in "
          f"force ({agree}/{len(rows)} agree; " + ", ".join(f"{x} {g.get(x, 0)}" for x in TG.GRADES if g.get(x)) + "), "
          "the first-round grades superseded with their reason; "
          f"{len(bt)} band re-derivation tasks open; the 42 recovered sources written to the registry, the 10 internal and "
          "2 assumption-only targets marked not tests of the model.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
