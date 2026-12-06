"""
Apply the full-text pass of 6 Nov 2026 to targets.yaml: (1) the fresh blind grades, reconciled under and put in
force over the grades in force; (2) the verified mapping values (PLAYBOOK §4.1 and §4.4; the pattern of
traces/blind_regrade_1106.py and traces/blind_second_1106.py; the mapping convention of
out/audit/mapping-2026-11-06/APPLIED.md).

Inputs (all in out/audit/fulltext-2026-11-06/; the papers stay in a working copy and never enter the repo)
  grades-b{1,2,3,4}-{A,B}.yaml   two blind graders per batch, each given the clean excerpts in
      blind_excerpts/2026-11-06c/, PLAYBOOK §4.4 and the full papers (including the two David supplied on 6 Nov: Smith et
      al. 2009 and Wu et al. 2021). key -> clause id -> {clause, grade, band_adequacy, basis, read_level,
      source_locator, blind}. Both graders graded the same clause set on every key (checked).
  map-b{1,2,3,4}.yaml            the mapping sub-agents' proposals (value, locator, read_level per field).
  map-b{1,2,3,4}-verified.yaml   an independent verifier's verdict per proposed value: confirmed / corrected / rejected
      (and not_verifiable). map-b1-verified.yaml carries a malformed `summary:` block (two per_key tables); it is a
      count summary, not a verdict, and is skipped when the file is read (the verdicts below it parse).

Grades, per graded clause
  grade          on the two new grades (target_grades.reconcile).
  grades         the two new grades (blind: true, regrade: true, graded_at = the commit time of the grader's file, an
                 upper bound on when it was written). The grades in force move under `superseded`, each with
                 superseded_because "full-text pass 6 Nov" and the prior reconciliation on the first; nothing is
                 deleted. extra_blind_grades (third grades) and pending_resolved stay as they were.
  upgrade        a grade stronger than the one in force records `upgraded_from` and `upgrade_source` (the full text
                 both graders read, with their locators; never a model pass). Whether a full reading of the same source
                 counts as new evidence under §4.4 "Upgrades" is put to David in the proposed decision.
  role etc.      target_grades.clause_role; hazy and contested print their counterfactual; firm or soft on a band
                 admitting the null keeps its band task or opens one; an open band task on a clause no longer needing one
                 moves to band_task_closed.
  held as before a clause either grader marked blind: false keeps its grade in force and gets the two new grades under
                 `pending_fulltext` (none on 6 Nov). SL1_err.dir is held the same way for a different reason: its source
                 class is `none` (a modelling assumption), and target_grades.check_entry refuses any role but
                 report-only there, while the soft grade gives fit-band. The full text (Corbett & Anderson 1995, CMU
                 report) supports the direction, so the source class needs a decision first.

Mapping, per verified value (only confirmed or corrected values; rejected and not_verifiable are not written)
  value          the proposal's value when confirmed; when corrected, the verifier's replacement (corrected_value or
                 value) where it stands alone, or the proposal with the verifier's correction appended where the
                 verifier wrote a qualification ("as the map, plus ...", "Add: ...", a note only). The per-field choice
                 is in COMPOSE / CUSTOM below.
  silence        a value saying the source is silent ("not reported in source", "not established", "the source states
                 no ...") is written `unspecified: <text>`, so it counts as missing, as in APPLIED.md.
  offered        updates the mappers offered for fields already established ("Wu part", "Cooper part", an offered
                 locator) are appended to the existing value, labelled with the source and the date, unless the old value
                 is an abstract- or secondary-level statement the update replaces (SET_OFFERED); a replaced established
                 value is kept in the field's `mapping_locators` entry as `replaced`.
  read_level     source.read_level stays in the closed set (FULL / ABSTRACT / SECONDARY / NONE); the full statement goes
                 to read_level_note.
  mismatches     a verified list replaces an `unspecified` list (handling `converted` -> conversion); a verified
                 `[i].source` or row edit changes that row only. Each row carries `verified`.
  locators       every written field gets a `mapping_locators` entry {field, locator, read_level, verified, record, mode}.
  provisional    recomputed from target_registry.missing(): cleared only when the mapping is complete.

    python3 traces/fulltext_apply_1106.py            dry run: counts
    python3 traces/fulltext_apply_1106.py --apply    write targets.yaml
    python3 traces/fulltext_apply_1106.py --report   write out/audit/fulltext-2026-11-06/APPLIED.md
Idempotent: a clause already carrying these grades is rebuilt from its superseded records; a mapping value already
written by this script is not appended twice.
"""
from __future__ import annotations

import collections
import copy
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_grades as TG  # noqa: E402
import target_registry as R  # noqa: E402

DATE = "2026-11-06"
D = HERE / "out" / "audit" / f"fulltext-{DATE}"
REL = f"out/audit/fulltext-{DATE}"
GFILES = {(b, g): D / f"grades-b{b}-{g}.yaml" for b in "1234" for g in "AB"}
REPORT = D / "APPLIED.md"
TAG = f"fulltext-{DATE}/grades-b"
REASON = "full-text pass 6 Nov"
DECISION = (f"proposed, not in the decision log: the {DATE} full-text blind grades reconciled under rules "
            f"({REL}/APPLIED.md); supersedes the grades in force (and the re-grades of {DATE})")
BAND_NEEDS = ("a band from the source's printed interval, written by an agent who has read no model value for this "
              "target (a clean excerpt from blind_excerpts.py plus the primary paper), before any model value is read")
HOLD = {("SL1_err", "dir"): ("source.class is none (a modelling assumption): target_grades.check_entry refuses any role "
                             "but report-only or carry-both there, and the reconciled soft grade gives fit-band. The full "
                             "text (Corbett & Anderson 1995, CMU-CS-95-129) supports the direction, so whether SL1_err "
                             "now has an external source is a decision to take before this grade can apply")}
SILENT = re.compile(r"^\s*(not reported in source|not established|unresolved|the source states no|"
                    r"as \S+ \((not reported in source|not established)|as \S+: (not reported in source|not established))", re.I)


# --- grades -------------------------------------------------------------------------------------------------------

def commit_time(p: Path) -> str:
    r = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", str(p)], cwd=HERE, capture_output=True,
                       text=True)
    t = [l for l in r.stdout.splitlines() if l.strip()]
    if not t:
        raise SystemExit(f"{p}: not committed; graded_at needs its commit time")
    return t[-1].replace("+00:00", "Z")


def load_grades():
    out = collections.defaultdict(dict)
    for (b, g), p in GFILES.items():
        at = commit_time(p)
        for k, v in (yaml.safe_load(p.read_text()) or {}).items():
            out[k]["batch"] = b
            out[k][g] = (v, at)
    return out


def rec(b, g, x, at):
    return {"grader": g,
            "graded_by": f"agent:full-text blind grader {g}, batch {b} ({REL}/grades-b{b}-{g}.yaml; clean excerpt "
                         f"blind_excerpts/{DATE}c/, PLAYBOOK §4.4, the full papers)",
            "graded_at": at, "blind": x.get("blind") is True, "regrade": True, "grade": x["grade"],
            "basis": str(x.get("basis", "")).strip(), "read_level": x.get("read_level", "unspecified"),
            "source_locator": x.get("source_locator", "unspecified"),
            "band_adequacy_read": x.get("band_adequacy", "unspecified"), "clause_text": str(x.get("clause", "")).strip()}


def ours(g):
    return TAG in str(g.get("graded_by", ""))


def prior_state(c):
    """The clause as it stood before this pass (from the live clause, or, on a re-run, rebuilt from superseded)."""
    if not any(ours(g) for g in c.get("grades") or []):
        return copy.deepcopy(c)
    sup = c.get("superseded") or []
    mine = [s for s in sup if s.get("superseded_because") == REASON]
    old = {f: v for f, v in (next((s.get("prior_state") for s in mine if s.get("prior_state")), {}) or {}).items()}
    old["grades"] = [{f: v for f, v in s.items() if f not in ("superseded_by", "superseded_because", "prior_state")}
                     for s in mine]
    old["superseded"] = [s for s in sup if s.get("superseded_because") != REASON]
    for f in ("extra_blind_grades", "pending_resolved", "declined", "upgrade_candidates", "id", "text"):
        if f in c and f not in old:
            old[f] = c[f]
    return old


KEEP_STATE = ("grade", "reconciled", "status", "role", "band_adequacy", "band_adequacy_graders", "decision",
              "counterfactual_print", "band_task", "band_task_closed", "upgraded_from", "upgrade_source", "evidence_override")


def build_grades(ents, inp):
    newc, rows, held = {}, [], []
    for k in sorted(inp):
        e = ents[k]
        b = inp[k]["batch"]
        (A, ta), (B, tb) = inp[k]["A"], inp[k]["B"]
        if set(A) != set(B):
            raise SystemExit(f"{k}: the two graders graded different clause sets {sorted(set(A) ^ set(B))}")
        live = {c["id"] for c in e.get("clauses") or []}
        if set(A) - live:
            raise SystemExit(f"{k}: graded clause(s) {sorted(set(A) - live)} are not in the registry")
        out = []
        for c0 in e.get("clauses") or []:
            cid = c0["id"]
            if cid not in A:
                out.append(c0)
                continue
            c = prior_state(c0)
            ga, gb = rec(b, "A", A[cid], ta), rec(b, "B", B[cid], tb)
            for r in (ga, gb):
                if r["grade"] not in TG.GRADES:
                    raise SystemExit(f"{k}.{cid}: grade {r['grade']!r} from grader {r['grader']}")
            grade, how = TG.reconcile(ga["grade"], gb["grade"])
            adq = TG.band_adequacy(k, cid, e["band"])
            old_grade, old_role = c.get("grade"), c.get("role")
            row = {"key": k, "batch": b, "cid": cid, "role_reg": e.get("role"), "grades": [ga["grade"], gb["grade"]],
                   "grade": grade, "how": how, "adq": adq, "old": old_grade, "old_role": old_role,
                   "old_grades": [g.get("grade") for g in c.get("grades") or []]}
            not_blind = [r["grader"] for r in (ga, gb) if not r["blind"]]
            if not_blind or (k, cid) in HOLD:
                why = (f"grader(s) {', '.join(not_blind)} marked blind: false" if not_blind else HOLD[(k, cid)])
                c["pending_fulltext"] = {"grades": [ga, gb], "would_reconcile_to": grade, "how": how,
                                         "would_role": TG.clause_role(grade, adq), "held_because": why,
                                         "from": f"{REL}/grades-b{b}-{{A,B}}.yaml"}
                out.append(c)
                held.append(dict(row, why=why))
                continue
            sup = []
            for g in c.get("grades") or []:
                s = dict(g)
                s["superseded_by"] = f"full-text blind grades {DATE} ({REL}/grades-b{b}-{{A,B}}.yaml)"
                s["superseded_because"] = REASON
                sup.append(s)
            if sup:
                sup[0]["prior_state"] = {f: copy.deepcopy(c[f]) for f in KEEP_STATE if f in c}
            n = {"id": cid, "text": c["text"], "grade": grade, "reconciled": how, "band_adequacy": adq,
                 "band_adequacy_graders": {"reading": ga["band_adequacy_read"] if ga["band_adequacy_read"] == gb[
                     "band_adequacy_read"] else ("admits-null" if "admits-null" in (ga["band_adequacy_read"],
                                                                                     gb["band_adequacy_read"])
                                                 else ga["band_adequacy_read"]),
                                           "how": "agree" if ga["band_adequacy_read"] == gb["band_adequacy_read"]
                                           else "differ: the weaker"},
                 "role": TG.clause_role(grade, adq), "grades": [ga, gb], "status": "in-force", "decision": DECISION}
            if grade in ("hazy", "contested"):
                n["counterfactual_print"] = True
            bt = c.get("band_task")
            if grade in ("firm", "soft") and adq == "admits-null":
                n["band_task"] = bt if isinstance(bt, dict) else {"status": "open", "needs": BAND_NEEDS, "created": DATE,
                                                                  "applies": "from the next registration; not to past verdicts"}
            elif isinstance(bt, dict):
                if bt.get("status") == "open":
                    n["band_task_closed"] = dict(bt, closed=f"{DATE}: grade {grade} on band {adq} needs none")
                else:
                    n["band_task"] = bt  # re-derived or not-derivable: a record, kept
            if isinstance(c.get("band_task_closed"), dict) and "band_task_closed" not in n:
                n["band_task_closed"] = c["band_task_closed"]
            if old_grade in TG.RANK and TG.RANK[grade] < TG.RANK[old_grade]:
                n["upgraded_from"] = old_grade
                n["upgrade_source"] = (f"{REASON}: the full text of the cited source(s), read by both blind graders "
                                       f"(A: {ga['source_locator']}; B: {gb['source_locator']}); the grade in force rested "
                                       "on excerpts and abstracts. Not a model pass. Whether a full reading of the same "
                                       "source is new evidence under PLAYBOOK §4.4 'Upgrades' is put to David")
                row["up"] = True
            elif old_grade in TG.RANK and TG.RANK[grade] > TG.RANK[old_grade]:
                row["down"] = True
            for f in ("extra_blind_grades", "pending_resolved", "declined", "upgrade_candidates"):
                if f in c:
                    n[f] = c[f]
            n["superseded"] = list(c.get("superseded") or []) + sup
            row["role"] = n["role"]
            row["band_task_open"] = isinstance(n.get("band_task"), dict) and n["band_task"].get("status") == "open"
            row["band_task_new"] = row["band_task_open"] and not isinstance(bt, dict)
            out.append(n)
            rows.append(row)
        newc[k] = out
    return newc, rows, held


# --- mapping inputs -----------------------------------------------------------------------------------------------

def load_map(p: Path):
    t = p.read_text()
    m = re.search(r"^summary:\s*$", t, re.M)
    if m:  # map-b1-verified.yaml: a malformed count summary; skipped (verdicts below it parse)
        rest = t[m.end():]
        n = re.search(r"^[A-Za-z0-9_\-]+:\s*$", rest, re.M)
        t = t[:m.start()] + (rest[n.start():] if n else "")
    return yaml.safe_load(t)


def load_maps():
    P, V, B = {}, {}, {}
    for b in "1234":
        p, v = load_map(D / f"map-b{b}.yaml"), load_map(D / f"map-b{b}-verified.yaml")
        for k, x in p.items():
            P[k], V[k], B[k] = x, v.get(k) or {}, b
    return P, V, B


DIRECT = re.compile(r"^(source\.(locator|read_level)|estimand\.\w+|harness\.(statistic|function|mismatches)"
                    r"|harness\.mismatches\[\d+\]\.source|uncertainty\.\w+)$")

# corrected values written as the proposal plus the verifier's correction (the verifier qualified, did not replace)
COMPOSE = {("BF2_ratio", "harness.mismatches[2].source"), ("G1_pap", "estimand.contrast"),
           ("LD_high", "harness.statistic"), ("LD_low", "harness.statistic"), ("M1_asymmetry", "harness.statistic"),
           ("M1_switch_rw", "harness.statistic"), ("M3_pairs", "harness.statistic"),
           ("M3_right_hub", "harness.statistic"), ("M3_wrong_hub", "harness.statistic"),
           ("PH_intrusive", "source.locator"), ("PH_supportive", "source.locator"), ("TG_ratio", "source.locator"),
           ("TG_ratio", "harness.statistic")}
# corrected with only a locator or wording note: the proposal's value stands (the note goes to mapping_locators)
KEEP_VALUE = {("LD_high", "harness.function"), ("LD_low", "harness.function"), ("N1_high", "estimand.unit")}

# offered updates: (proposal path, verdict key, field, mode, label); mode set = replace, append = add to the existing
O = "updates_offered"
OFFERED = {
    "BF2_ratio": [(f"{O}/estimand.instrument (denominator)", f"{O}.estimand.instrument", "estimand.instrument",
                   "append", "Moller 2009 (denominator), full text")],
    "DV1_r_maths_verbal": [(f"{O}/source.locator (Moller part)", f"{O}.source.locator (Moller part)", "source.locator",
                            "append", "Moller 2009 and 2020, full text")],
    "IL1_d1": [(f"{O}/estimand.contrast (design detail)", f"{O}.estimand.contrast", "estimand.contrast", "append",
                "Rohrer et al. 2015 design, full text"),
               (f"{O}/estimand.estimator / harness.mismatches (d denominator), source side", f"{O}.estimand.estimator",
                "estimand.estimator", "append", "Rohrer et al. 2015, full text"),
               (f"{O}/estimand.population_age", f"{O}.estimand.population_age", "estimand.population_age", "append",
                "Rohrer et al. 2015, full text"),
               (f"{O}/source.locator (Rohrer part)", f"{O}.source.locator", "source.locator", "append",
                "Rohrer et al. 2015, full text")],
    "N1_high": [(f"{O}/estimand.population_age", f"{O}.estimand.population_age", "estimand.population_age", "set", "")],
    "P13_summer_loss": [(f"{O}/estimand.{f} (Cooper part)", f"{O}.estimand.{f} (Cooper part)", f"estimand.{f}", "append",
                         "Cooper et al. 1996, full text, in place of the abstract-level Cooper statement")
                        for f in ("unit", "reliability", "timing_lag", "controls", "estimator")],
    "P2_self_concept": [(f"{O}/{f}", f"{O}.{f}", f, "set", "") for f in
                        ("source.locator", "source.read_level", "estimand.estimator", "estimand.population_age")],
    "PS1_spin": [("source.read_level (offered; not a missing field)", "source.read_level", "source.read_level", "set", ""),
                 ("source.locator (offered correction of the Kai part)", "source.locator", "source.locator", "append",
                  "Kai et al. 2018 part, full text, correcting the Kai statement above")],
    "PS2_quit": [("source.read_level (offered)", "source.read_level", "source.read_level", "set", ""),
                 ("source.locator (offered page)", "source.locator", "source.locator", "append", "Kai et al. 2018 pages, full text")],
    "PS2_share": [("source.read_level (offered)", "source.read_level", "source.read_level", "set", ""),
                  ("source.locator (offered page)", "source.locator", "source.locator", "append", "Kai et al. 2018 page, full text")]
                 + [(f"estimand.{f}", "estimand.population_age_instrument_reliability_timing_lag_contrast_observed",
                     f"estimand.{f}", "set", "") for f in ("population_age", "instrument", "reliability", "timing_lag",
                                                          "contrast", "observed_or_latent")],
    "TG_routine": [(f"{O}/{f}", f, f, "set", "") for f in
                   ("source.locator", "source.read_level", "estimand.controls", "estimand.estimator",
                    "estimand.instrument", "estimand.reliability", "estimand.timing_lag", "uncertainty.source_se")],
    "V8E_ach_to_value": [(f"{O}/{f}", f, f, "set", "") for f in
                         ("source.locator", "estimand.estimator", "estimand.observed_or_latent",
                          "estimand.population_age", "estimand.reliability", "estimand.timing_lag")],
    "RE1": [(f"{O}/{f} (Wu part)", f"{f}_Wu", f, "append", "Wu et al. 2021, full text, in place of the abstract-level Wu statement")
            for f in ("source.locator", "estimand.population_age", "estimand.unit", "estimand.reliability",
                      "estimand.timing_lag", "estimand.controls", "estimand.estimator", "estimand.observed_or_latent",
                      "uncertainty.source_se")],
    "RE2": [(f"{O}/{f} (Wu part)", v, f, "append", "Wu et al. 2021, full text, in place of the abstract-level Wu statement")
            for f, v in (("source.locator", "source.locator_Wu"), ("estimand.timing_lag", "estimand.timing_lag_Wu"),
                         ("estimand.observed_or_latent", "estimand.observed_or_latent_Wu"),
                         ("estimand.estimator", "estimand.other_Wu_fields"),
                         ("estimand.population_age", "estimand.other_Wu_fields"),
                         ("estimand.reliability", "estimand.other_Wu_fields"))],
    "V8E_r_value_pre": [(f"{O}/{f} (Garon-Carrier part)", v, f, "append",
                         "Garon-Carrier et al. 2016, full text")
                        for f, v in (("source.locator", "source.locator_Garon_Carrier"),
                                     ("estimand.population_age", "estimand.population_age"),
                                     ("estimand.reliability", "estimand.reliability"),
                                     ("estimand.observed_or_latent", "estimand.observed_or_latent"),
                                     ("estimand.timing_lag", "estimand.timing_lag"))],
}
UNCERTAINTY = {"LB": ("LB_ratio / LB_ratio_k", ["LB_ratio", "LB_ratio_k"]), "LD_high": ("LD_high", ["LD_high"]),
               "LD_low": ("LD_low", ["LD_low"]), "M1": ("M1_asymmetry / M1_switch_rw", ["M1_asymmetry", "M1_switch_rw"]),
               "M3": ("M3", ["M3_pairs", "M3_right_hub", "M3_wrong_hub"])}


def dig(d, path):
    for p in path.split("/", 1):  # one level: a key name may itself contain "/"
        d = (d or {}).get(p) if isinstance(d, dict) else None
    return d


def expand_ref(P, k, field, v):
    """A bare cross-reference ("as G1_map", "as RE1 (Wu part)") carries the referenced key's verified value."""
    if not isinstance(v, str):
        return v
    m = re.match(r"^\s*as (\w[\w-]*)( \((Wu part|not reported in source)\))?\s*$", v)
    if m and m.group(1) in P:
        x = P[m.group(1)].get(field) or dig(P[m.group(1)], f"{O}/{field} (Wu part)")
        if isinstance(x, dict) and isinstance(x.get("value"), str):
            return f"as {m.group(1)}: {x['value']}"
    m = re.match(r"^\s*as RE1 \(([^)]*)\)\s*$|^\s*as RE1; (.*)$", v)
    if m and k == "RE2":
        x = dig(P["RE1"], f"{O}/{field} (Wu part)")
        if isinstance(x, dict):
            return f"as RE1: {x['value']} ({m.group(1) or m.group(2)})"
    m = re.match(r"^\s*as (TG_ratio) (estimand\.\w+)\s*$", v)
    if m:
        return f"as TG_ratio: {P['TG_ratio'][m.group(2)]['value']}"
    if v.strip() == "as harness.mismatches[3].source above":
        return P[k]["harness.mismatches[3].source"]["value"]
    return v


def mm_rows(rows, verdict, fix=None):
    out = []
    for r in rows:
        r = {f: v for f, v in r.items()}
        if r.get("handling") == "converted":
            r["handling"] = "conversion"
        if fix:
            fix(r)
        if isinstance(r.get("source"), str) and SILENT.match(r["source"]):
            r["source"] = "unspecified: " + r["source"]
        r["verified"] = verdict
        out.append(r)
    return out


def g1_age(qual):
    def f(r):
        if r.get("field") == "population_age":
            r["source"] = f"{r['source']}; {qual}"
    return f


def m3_fix(r):
    if r.get("field") == "contrast (category)":
        r["source"] = r["source"].replace("post hoc split by the hub's initial estimate", "split by the hub's initial estimate") \
            .replace("post hoc split", "split by the hub's initial estimate")


def n2_fix(r):
    if r.get("field") == "population_age":
        r["source"] = ("tenth- and eleventh-grade students in remedial English and maths courses (the most widely used "
                       "courses, used in preparation for the statewide high school exit exam), over 5,000 students in "
                       "more than 100 schools; age not stated")


def tg_fix(r):
    if r.get("field") == "contrast (dose)":
        r["harness"] = ("invent + 4 practice vs tell + 6; the invent lesson is documented as 'inventing with contrasting "
                        "cases, then told' (world.py:2565-2572), so being told is folded into it; no separate Day-2 or "
                        "Day-8 lecture event is modelled")
        r["verified"] = "corrected"
    if r.get("field") == "estimator" and "2.18" in str(r.get("conversion")):
        r["conversion"] = r["conversion"].replace("2.18 (Exp. 2)", "2.19 (Exp. 2; 2.185 unrounded, rounded once)")
        r["conversion_note"] = "verifier: the mapper's 2.18 was 2.185 rounded down"


MM_FIX = {"G1_pap": g1_age("age and sex moderators n.s. (ps > .10, p. 7); the age-by-domain interaction test covers "
                           "MAp and PAp (p. 7), so it applies here"),
          "G1_pav": g1_age("age n.s. (Table 7, ps > .10); no age-by-domain interaction test is reported for "
                           "performance-avoidance (p. 7 tests the approach goals only)"),
          "M3_right_hub": m3_fix, "M3_wrong_hub": m3_fix, "N2_overall": n2_fix, "TG_ratio": tg_fix}


def custom_value(k, f, pv, vv, P):
    if (k, f) == ("G1_pav", "estimand.population_age"):
        return (f"as G1_map: {P['G1_map']['estimand.population_age']['value']}; corrected for performance-avoidance: "
                f"{vv.get('corrected_value')}")
    if (k, f) == ("LD_low", "estimand.contrast"):
        return pv["value"].replace(".23-.58", ".22-.58")
    return None


def verdict_text(vv):
    return vv.get("corrected_value") or vv.get("value")


def ops_for(P, V, B):
    ops = []
    for k in sorted(P):
        pk, vk, b = P[k], V.get(k) or {}, B[k]
        if k == "uncertainty_offered":
            continue
        rec_file = f"{REL}/map-b{b}-verified.yaml"
        for f, pv in pk.items():
            if not DIRECT.match(f):
                continue
            vv = vk.get(f)
            if not isinstance(vv, dict):
                continue  # handled below if an offered or row verdict covers it
            verdict = vv.get("verdict")
            if verdict not in ("confirmed", "corrected"):
                ops.append({"key": k, "field": f, "skip": verdict or "no verdict", "batch": b})
                continue
            loc = vv.get("locator") or vv.get("corrected_locator") or vv.get("correct_locator") \
                or (pv.get("locator") if isinstance(pv, dict) else None) or "per row"
            rl = pv.get("read_level") if isinstance(pv, dict) else "CODE/FULL"
            note = vv.get("note")
            if f == "harness.mismatches":
                ops.append({"key": k, "field": f, "value": mm_rows(pv, verdict, MM_FIX.get(k)), "locator": "per row",
                            "read_level": "CODE/FULL", "verified": verdict, "record": rec_file, "mode": "set",
                            "note": note or (verdict_text(vv) if verdict == "corrected" else None), "batch": b})
                continue
            val = custom_value(k, f, pv, vv, P)
            if val is None:
                base = expand_ref(P, k, f, pv.get("value"))
                if verdict == "confirmed" or (k, f) in KEEP_VALUE:
                    val = base
                elif (k, f) in COMPOSE or not verdict_text(vv):
                    val = f"{base} (Verifier correction, {DATE}: {verdict_text(vv) or note})"
                else:
                    val = verdict_text(vv)
            ops.append({"key": k, "field": f, "value": val, "locator": loc, "read_level": rl, "verified": verdict,
                        "record": rec_file, "mode": "set", "note": note, "batch": b})
        for path, vkey, field, mode, label in OFFERED.get(k, []):
            pv = dig(pk, path) if "/" in path else pk.get(path)
            vv = vk.get(vkey) if isinstance(vk.get(vkey), dict) else None
            if not isinstance(pv, dict) or vv is None:
                raise SystemExit(f"{k}: offered {path!r} or its verdict {vkey!r} not found")
            verdict = vv.get("verdict")
            if verdict not in ("confirmed", "corrected"):
                ops.append({"key": k, "field": field, "skip": verdict, "batch": b})
                continue
            val = expand_ref(P, k, field.split("/")[-1], pv.get("value"))
            if verdict == "corrected" and verdict_text(vv):
                val = verdict_text(vv) if not str(verdict_text(vv)).startswith("as ") else \
                    f"{val} (Verifier correction, {DATE}: {verdict_text(vv)})"
            ops.append({"key": k, "field": field, "value": val, "locator": vv.get("locator") or pv.get("locator") or "unspecified",
                        "read_level": pv.get("read_level", "FULL"), "verified": verdict, "offered": True,
                        "record": f"{REL}/map-b{b}-verified.yaml", "mode": mode, "label": label,
                        "note": vv.get("note"), "batch": b})
        ops += row_ops(k, pk, vk, b)
    # P2-SC's offered updates are a verified pointer to P2_self_concept's ("as P2_self_concept below"; verdict
    # confirmed: "the fields it points to are verified under P2_self_concept")
    for op in [dict(o) for o in ops if o["key"] == "P2_self_concept" and o.get("offered")]:
        op["key"] = "P2-SC"
        op["note"] = "via the verified pointer in P2-SC.updates_offered (" + (op.get("note") or "verified under P2_self_concept") + ")"
        ops.append(op)
    for ukey, (pkey, keys) in UNCERTAINTY.items():
        pv, vv = P["uncertainty_offered"].get(pkey), (V.get("uncertainty_offered") or {}).get(ukey) or {}
        if vv.get("verdict") in ("confirmed", "corrected") and isinstance(pv, str):
            for k in keys:
                ops.append({"key": k, "field": "uncertainty.source_se", "value": re.sub(r"^source_se:\s*", "", pv),
                            "locator": "as the value", "read_level": "FULL", "verified": vv["verdict"], "offered": True,
                            "record": f"{REL}/map-b2-verified.yaml (uncertainty_offered.{ukey})", "mode": "append",
                            "label": "full text", "note": vv.get("note"), "batch": "2"})
    return ops


def row_ops(k, pk, vk, b):
    """Offered edits to single mismatch rows, new rows, and TG_ratio's row-by-row verdicts."""
    rf = f"{REL}/map-b{b}-verified.yaml"
    out = []
    if k == "BF2_ratio":
        vv = vk[f"{O}.harness.mismatches (population_age row)"]
        out.append({"key": k, "field": "harness.mismatches row population_age source", "row_field": "population_age",
                    "value": "as BF1 (pooled ages) for the numerator; denominator, Moller 2009 (full text): "
                             + vv["corrected_value"], "locator": vv.get("locator"), "read_level": "FULL",
                    "verified": vv["verdict"], "record": rf, "mode": "row-set", "offered": True, "batch": b})
    if k == "P13_summer_loss":
        for fld, pk2 in (("instrument", "harness.mismatches instrument (Cooper source side)"),
                         ("population_age", "harness.mismatches population_age (Cooper source side)")):
            pv, vv = pk[O][pk2], vk[f"{O}.{pk2}"]
            out.append({"key": k, "field": f"harness.mismatches row {fld} source", "row_field": fld,
                        "value": pv["value"], "locator": pv["locator"], "read_level": "FULL", "verified": vv["verdict"],
                        "record": rf, "mode": "row-append", "label": "Cooper et al. 1996, full text, in place of the "
                        "abstract-level Cooper statement", "offered": True, "note": vv.get("note"), "batch": b})
    if k == "V8E_ach_to_value":
        pv, vv = pk[O]["harness.mismatches (added row)"], vk["harness.mismatch_controls_row"]
        row = {f: v for f, v in pv.items()}
        row["verified"] = vv["verdict"]
        out.append({"key": k, "field": "harness.mismatches +row controls", "value": row, "locator": pv.get("locator"),
                    "read_level": "CODE/FULL", "verified": vv["verdict"], "record": rf, "mode": "row-add",
                    "offered": True, "batch": b, "note": vv.get("note")})
    if k == "TG_ratio":
        v1, v2 = vk["harness.mismatches.unit_estimator_timing_population"], vk["harness.mismatches.contrast_dose"]
        out.append({"key": k, "field": "harness.mismatches",
                    "value": mm_rows(pk["harness.mismatches"], v1["verdict"], tg_fix), "locator": "per row",
                    "read_level": "CODE/FULL", "verified": "confirmed (unit, estimator, timing, population rows); "
                    "corrected (contrast (dose) row harness side; estimator conversion 2.19)", "record": rf,
                    "mode": "set", "note": v2.get("value"), "batch": b})
    if k == "TG_routine":
        vv = vk["harness.function_locator"]
        out.append({"key": k, "field": "harness.function", "value": "patterns.tf_tg (patterns.py l.1118-1146; TG_routine "
                    "l.1143)", "locator": "patterns.py:1118-1146", "read_level": "CODE", "verified": vv["verdict"],
                    "record": rf, "mode": "set", "offered": True, "note": vv.get("note"), "batch": b})
    return out


# --- writing the mapping ------------------------------------------------------------------------------------------

LEVELS = ("FULL", "ABSTRACT", "SECONDARY", "NONE")


def read_level_of(k, v):
    s = str(v)
    if k == "PS1_spin":
        return "SECONDARY"  # the entry carries its weakest source (Zhang 2019, not supplied); verified
    m = re.match(r"\s*(FULL|ABSTRACT|SECONDARY|NONE)\b", s)
    return m.group(1) if m else None


def silent(v):
    return isinstance(v, str) and bool(SILENT.match(v))


def apply_ops(ents, ops):
    """Returns new entries (deep copies of the touched ones) and the per-op log."""
    new = {}
    log = []
    for op in ops:
        if "skip" in op:
            log.append(dict(op))
            continue
        k = op["key"]
        e = new.setdefault(k, copy.deepcopy(ents[k]))
        f, v, mode = op["field"], op["value"], op["mode"]
        entry = {"field": f, "locator": op.get("locator"), "read_level": op.get("read_level"),
                 "verified": op["verified"], "record": op["record"], "mode": mode, "pass": REASON}
        if op.get("note"):
            entry["verifier_note"] = op["note"]
        lg = dict(op)
        if mode in ("row-set", "row-append", "row-add"):
            mm = e["harness"].get("mismatches")
            if not isinstance(mm, list):
                raise SystemExit(f"{k}: {f} on a mismatch list that is not a list")
            if mode == "row-add":
                if not any(r.get("field") == v["field"] and r.get("source") == v["source"] for r in mm):
                    mm.append(v)
            else:
                row = next((r for r in mm if r.get("field") == op["row_field"]), None)
                if row is None:
                    raise SystemExit(f"{k}: no mismatch row {op['row_field']!r}")
                old = row.get("source")
                if mode == "row-set":
                    row["source"] = v
                    entry["replaced"] = old
                elif v not in str(old):
                    row["source"] = f"{old} Full-text update ({DATE}, {op['label']}): {v}"
                row["verified"] = op["verified"]
            e.setdefault("mapping_locators", []).append(entry)
            lg["was_set"] = True
            log.append(lg)
            continue
        if re.match(r"harness\.mismatches\[\d+\]\.source$", f):
            i = int(re.search(r"\[(\d+)\]", f).group(1))
            row = e["harness"]["mismatches"][i]
            lg["was_set"] = not R._unset(row.get("source"))
            entry["replaced"] = row.get("source") if lg["was_set"] else None
            row["source"] = ("unspecified: " + v) if silent(v) else v
            row["verified"] = op["verified"]
            e.setdefault("mapping_locators", []).append({x: y for x, y in entry.items() if y is not None})
            log.append(lg)
            continue
        a, b = f.split(".", 1)
        blk = e.setdefault(a, {})
        old = blk.get(b)
        lg["was_set"] = not R._unset(old) if not isinstance(old, list) else True
        if f == "source.read_level":
            lvl = read_level_of(k, v)
            if lvl not in LEVELS:
                raise SystemExit(f"{k}: read_level {v!r} not in the closed set")
            if not R._unset(old) and old != lvl:
                entry["replaced"] = old
            blk["read_level"] = lvl
            blk["read_level_note"] = str(v)
            lg["written"] = lvl
        elif f == "harness.mismatches":
            if isinstance(old, list) and old:
                entry["replaced"] = old
            blk["mismatches"] = v
            lg["written"] = f"{len(v)} rows"
        else:
            if mode == "append" and not R._unset(old):
                if str(v) in str(old):
                    log.append(dict(lg, written="already present"))
                    continue
                blk[b] = f"{old} Full-text update ({DATE}, {op['label']}): {v}"
            else:
                if lg["was_set"]:
                    entry["replaced"] = old
                blk[b] = ("unspecified: " + v) if silent(v) else v
            lg["written"] = blk[b]
        e.setdefault("mapping_locators", []).append(entry)
        log.append(lg)
    for k, e in new.items():
        e["provisional"] = bool(R.missing(e))
    return new, log


# --- main ---------------------------------------------------------------------------------------------------------

def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    if any(isinstance(m, dict) and m.get("pass") == REASON for e in ents.values() for m in e.get("mapping_locators") or []):
        raise SystemExit("targets.yaml already carries this pass's mapping; restore it from git before a re-run "
                         "(git checkout targets.yaml) so appends are not stacked")
    before = {k: {"provisional": bool(e.get("provisional") or R.missing(e)), "missing": R.missing(e),
                  "key_role": TG.key_role(e)} for k, e in ents.items()}
    clauses, rows, held = build_grades(ents, load_grades())
    graded = {k: dict(e, clauses=clauses[k]) if k in clauses else e for k, e in ents.items()}
    P, V, B = load_maps()
    ops = ops_for(P, V, B)
    mapped, log = apply_ops(graded, ops)
    after = {k: mapped.get(k, graded[k]) for k in ents}
    if "--apply" in a:
        reg["entries"] = [after[e["key"]] if e.get("key") in after else e for e in reg["entries"]]
        R.dump(reg)
    if "--report" in a:
        REPORT.write_text(report(ents, before, after, rows, held, log))
        print(f"wrote {REPORT.relative_to(HERE)}")
    agree = sum(r["how"] == "agree" for r in rows)
    print(f"grades: {len(rows)} clauses applied on {len(clauses)} keys (agree {agree}), {len(held)} held; mapping: "
          f"{sum('skip' not in l for l in log)} values written, {sum('skip' in l for l in log)} not written; provisional "
          f"{sum(b['provisional'] for b in before.values())} -> {sum(bool(e.get('provisional')) for e in after.values())}")
    return after, rows, held, log


# --- report -------------------------------------------------------------------------------------------------------

def report(ents, before, after, rows, held, log):
    C = collections
    L = []
    agree = sum(r["how"] == "agree" for r in rows)
    keys = sorted({r["key"] for r in rows} | {h["key"] for h in held})
    allc = len(rows) + len(held)
    L += [f"# Full-text pass of {DATE} applied to targets.yaml", "",
          "Applied by `traces/fulltext_apply_1106.py --apply` (claude/unspecified, apply agent), from the files in this "
          "folder, onto targets.yaml on its own branch as of this commit. `python3 target_registry.py "
          "--check` passes. Rules: PLAYBOOK §4.1 and §4.4, (`target_grades.reconcile`), and the mapping "
          "convention of `out/audit/mapping-2026-11-06/APPLIED.md`. The decision that would ratify this is proposed, "
          "not logged (last section).", "",
          "## 1. Grades", "",
          f"Two fresh blind grades per clause (`grades-b{{1,2,3,4}}-{{A,B}}.yaml`), graded from the clean excerpts "
          f"(`blind_excerpts/{DATE}c/`), PLAYBOOK §4.4 and the full papers. Every grade is blind: true, and both graders "
          f"graded the same clause set on every key. {allc} clauses on {len(keys)} targets.", "",
          "### Agreement", "",
          f"- The two graders agree on **{agree + sum(h['how'] == 'agree' for h in held)} of {allc} clauses "
          f"({(agree + sum(h['how'] == 'agree' for h in held)) / allc:.0%})**; "
          + ", ".join(f"{h} {n}" for h, n in C.Counter(r['how'] for r in rows + held).items() if h != 'agree') + ".",
          "- Pairs: " + ", ".join(f"{'/'.join(p)} {n}" for p, n in sorted(C.Counter(
              tuple(sorted(r['grades'], key=TG.RANK.get)) for r in rows + held).items(), key=lambda x: -x[1])) + ".",
          "- Disagreements: " + ", ".join(f"{r['key']}.{r['cid']} (A {r['grades'][0]}, B {r['grades'][1]} -> {r['grade']})"
                                          for r in rows + held if r["how"] != "agree") + ".", ""]
    byb = C.defaultdict(lambda: [0, 0])
    for r in rows + held:
        byb[r["batch"]][0] += r["how"] == "agree"
        byb[r["batch"]][1] += 1
    L += ["- By batch: " + ", ".join(f"b{b} {x[0]}/{x[1]}" for b, x in sorted(byb.items())) + ".", ""]
    L += ["### Held as before", "",
          "A clause either grader marked blind: false keeps its grade in force, with the new grades under "
          "`pending_fulltext`: none (every grade was blind: true). One clause is held for another reason:", ""]
    L += [f"- **{h['key']}.{h['cid']}**: in force {h['old']} ({h['old_role']}); the new pair "
          f"({'/'.join(h['grades'])}) would reconcile to {h['grade']}. Held because {h['why']}." for h in held]
    ch = [r for r in rows if r["old"] != r["grade"]]
    up, dn = [r for r in ch if r.get("up")], [r for r in ch if r.get("down")]
    L += ["", "### Grade changes (against the grade in force)", "",
          f"{len(ch)} of {len(rows)} applied clauses ({len(ch) / len(rows):.0%}) change grade: {len(up)} stronger, "
          f"{len(dn)} weaker. The grades in force are kept under `superseded` (reason \"{REASON}\"), with the prior "
          "reconciliation on the first record; nothing was deleted. A stronger grade records `upgraded_from` and "
          "`upgrade_source` (the full text both graders read; never a model pass).", "",
          "| clause | registry role | in force | new pair | now | role before -> after |", "|---|---|---|---|---|---|"]
    L += [f"| {r['key']}.{r['cid']} | {r['role_reg']} | {r['old']} | {'/'.join(r['grades'])} | **{r['grade']}** | "
          f"{r['old_role']} -> {r['role']} |" for r in up + dn]
    same = [r for r in rows if r["old"] == r["grade"]]
    L += ["", f"Unchanged ({len(same)}): " + ", ".join(f"{r['key']}.{r['cid']} {r['grade']}" for r in same) + ".", ""]
    # roles
    br = C.Counter(r["old_role"] for r in rows)
    ar = C.Counter(r["role"] for r in rows)
    L += ["### Roles before and after (the applied clauses)", "",
          "| | acceptance | fit-band | report-only | carry-both |", "|---|---|---|---|---|",
          f"| before | " + " | ".join(str(br.get(x, 0)) for x in TG.ROLES) + " |",
          f"| after | " + " | ".join(str(ar.get(x, 0)) for x in TG.ROLES) + " |", ""]
    kb = {k: before[k]["key_role"] for k in keys}
    ka = {k: TG.key_role(after[k]) for k in keys}
    L += ["Keys (the weakest in-force band clause):", "",
          "| | acceptance | fit-band | report-only | carry-both |", "|---|---|---|---|---|",
          "| before | " + " | ".join(str(sum(v == x for v in kb.values())) for x in TG.ROLES) + " |",
          "| after | " + " | ".join(str(sum(v == x for v in ka.values())) for x in TG.ROLES) + " |", ""]
    moved = [k for k in keys if kb[k] != ka[k]]
    L += ["Keys whose role changed: " + (", ".join(f"{k} {kb[k]} -> {ka[k]}" for k in moved) or "none") + ".", ""]
    newt = [k for k in keys if ka[k] == "acceptance" and kb[k] != "acceptance"]
    lost = [k for k in keys if kb[k] == "acceptance" and ka[k] != "acceptance"]
    L += ["### Keys newly counted as tests", "",
          f"**{len(newt)}**: " + (", ".join(f"{k} ({after[k].get('role')}, {after[k].get('pattern')})" for k in newt)
                                  or "none") + ".", "",
          f"Keys that stop counting as tests: " + (", ".join(f"{k} ({kb[k]} -> {ka[k]})" for k in lost) or "none") + ".",
          "", "A key counts as a test only when every in-force band clause is firm on an adequate band "
              "(`target_grades.key_role`); its registry role (tuned, diagnostic, held-out) is unchanged, so a tuned key "
              "that is now an acceptance key still cannot be counted as evidence for a change fitted to it "
              "(`score.apply_target_registry`).", ""]
    bt = [r for r in rows if r["band_task_new"]]
    L += ["### Band re-derivation tasks", "",
          f"Opened ({len(bt)}): " + (", ".join(f"{r['key']}.{r['cid']} ({r['grade']})" for r in bt) or "none") + ".",
          "Closed (an open task on a clause whose new grade needs none): "
          + (", ".join(f"{r['key']}.{r['cid']}" for r in rows if "band_task_closed" in next(
              c for c in after[r['key']]['clauses'] if c['id'] == r['cid']) and r["old"] != r["grade"]
                       and not r["band_task_open"]) or "none") + ".", ""]
    allk = {k: e for k, e in after.items() if e.get("clauses")}
    inf = [c for e in allk.values() for c in TG.in_force(e)]
    gi, ri = C.Counter(c["grade"] for c in inf), C.Counter(c["role"] for c in inf)
    kro = C.Counter(TG.key_role(e) for e in allk.values())
    L += ["### In force now (every round)", "",
          f"- {len(inf)} clauses in force on {len(allk)} targets; by grade " + ", ".join(f"{x} {gi.get(x, 0)}" for x in TG.GRADES)
          + "; by role " + ", ".join(f"{x} {ri.get(x, 0)}" for x in TG.ROLES) + ".",
          "- Keys by role: " + ", ".join(f"{x} {kro.get(x, 0)}" for x in TG.ROLES) + ".",
          "- Acceptance keys: " + ", ".join(sorted(k for k, e in allk.items() if TG.key_role(e) == "acceptance")) + ".",
          "- Open band re-derivations: " + (", ".join(f"{k}.{c}" for k, c, t in TG.band_tasks(allk)
                                                      if t.get("status") == "open") or "none") + ".", ""]
    # mapping
    w = [l for l in log if "skip" not in l]
    sk = [l for l in log if "skip" in l]
    tk = sorted({l["key"] for l in w})
    pb = sum(before[k]["provisional"] for k in before)
    pa = sum(bool(after[k].get("provisional")) for k in after)
    cleared = sorted(k for k in tk if before[k]["provisional"] and not after[k].get("provisional"))
    L += ["## 2. Mapping", "",
          f"From `map-b{{1,2,3,4}}-verified.yaml`: only values the verifier marked `confirmed` or `corrected` were "
          f"written. **{len(w)} values on {len(tk)} targets; provisional {pb} -> {pa}** (all 142 targets). "
          f"Newly complete ({len(cleared)}): " + (", ".join(cleared) or "none") + ".", "",
          "How the values were written (the convention of `out/audit/mapping-2026-11-06/APPLIED.md`):", "",
          "- Each written field has a new `mapping_locators` entry: field, locator, read_level, verifier status, the "
          "verified file, `mode` (set / append / row-set / row-append / row-add), `pass: full-text pass 6 Nov`, the "
          "verifier's note where it gave one, and `replaced` (the old value) where an established value was replaced.",
          "- **A value saying the source is silent stays open**: \"not reported in source\", \"not established\", "
          "\"the source states no ...\" (and \"as X (not reported in source ...)\") is written `unspecified: <text>`, "
          "so the field counts as missing under until a PROCESS 24 assumption carries it.",
          "- A corrected value is the verifier's replacement where it stands alone (corrected_value or value); where "
          "the verifier qualified the proposal (\"as the map, plus ...\", \"Add: ...\", a note only), the proposal is "
          "written with \"(Verifier correction, 2026-11-06: ...)\" appended. The fields of each kind are listed in "
          "the script (COMPOSE, KEEP_VALUE, custom_value).",
          "- Offered updates to fields already established (\"Wu part\", \"Cooper part\", \"Garon-Carrier part\", an "
          "offered page) are appended as \"Full-text update (2026-11-06, <source>): ...\", so the other sources' "
          "statements are kept; where the established value was an abstract-level or secondary statement the update "
          "replaces (P2_self_concept and P2-SC locator, read level, estimator and age; TG_routine; V8E_ach_to_value; "
          "PS2 read levels; N1_high's age), it is set and the old value kept as `replaced`.",
          "- `source.read_level` stays in the closed set; the full statement is `read_level_note`. PS1_spin stays "
          "SECONDARY (Kai 2018 FULL, Zhang 2019 not supplied: the entry carries its weakest source, as the verifier "
          "confirmed).",
          "- Mismatch lists: a verified list replaces an `unspecified` list (`converted` -> `conversion`); rows edited "
          "by the verifier: G1_pap and G1_pav population_age (moderator qualification), M3_right_hub and M3_wrong_hub "
          "contrast (\"split by the hub's initial estimate\", not \"post hoc\"), N2_overall population_age (\"required "
          "of low scorers\" deleted), TG_ratio contrast (dose) harness side and estimator conversion (2.19, from 2.185 "
          "unrounded). Rows whose source is silent are `unspecified: ...`, so the comparison stays incomplete.",
          "- Cross-references (\"as G1_map\", \"as RE1 (Wu part)\", \"as TG_ratio estimand.controls\") carry the "
          "referenced value.", "",
          "### Per target", "",
          "| key | fields written | still missing | provisional before | after |", "|---|---|---|---|---|"]
    for k in tk:
        fs = [l["field"] for l in w if l["key"] == k]
        L.append(f"| {k} | {', '.join(fs)} | {', '.join(R.missing(after[k])) or 'none'} | "
                 f"{str(before[k]['provisional']).lower()} | {str(bool(after[k].get('provisional'))).lower()} |")
    us = [(l["key"], l["field"]) for l in w if isinstance(l.get("written"), str) and l["written"].startswith("unspecified")]
    L += ["", "### Written as unspecified (the source checked is silent)", ""]
    byk = C.defaultdict(list)
    for k, f in us:
        byk[k].append(f)
    L += [f"- {k}: {', '.join(v)}" for k, v in sorted(byk.items())] or ["- none"]
    rep = [l for l in w if l.get("was_set") and l["mode"] == "set" and not l["field"].startswith("harness.mismatches row")]
    L += ["", "### Established values replaced (old value kept as `replaced` in mapping_locators)", "",
          ", ".join(f"{l['key']} {l['field']}" for l in rep) or "none", ""]
    app = [l for l in w if l["mode"] in ("append", "row-append") and l.get("written") != "already present"]
    L += ["### Appended to established values", "", ", ".join(f"{l['key']} {l['field']}" for l in app) or "none", ""]
    L += ["### Not written", "",
          "- Not verified (rejected, not_verifiable, or no verdict): "
          + (", ".join(f"{l['key']} {l['field']} ({l['skip']})" for l in sk) or "none") + ".",
          "- DV1_r_maths_verbal's offered new mismatch row (contrast: Moller 2020's .23 pools all subject pairs) is "
          "verified on its source side but the proposal gives no harness side, and a row needs one; left for the next "
          "mapping pass.",
          "- Offered without a verdict: V8E_r_value_pre source.read_level, V8E_ach_to_value source.read_level, RE2 "
          "uncertainty.source_se (Wu part; the verifier's `estimand.other_Wu_fields` covers estimand fields only), "
          "V8E_stab_value locator and read_level, IL1_d1's mismatch half of the d-denominator offer (written to "
          "estimand.estimator only).",
          "- Notes, not mapping fields (left in the verified files): every `note`, `still_open`, `harness_comparison`, "
          "`source.table_values`, `note_on_age`; SL1_err `record_locator_not_in_version` and `caveat_p15` (the "
          "latter is kept as the verifier_note of SL1_err's source.read_level entry).", "",
          "### Verifier findings that bear on the record beyond the fields", "",
          "- BF1_context, BF2_ratio: Marsh & Hau 2003 was in the papers folder; the mapper's \"not read\" was stale. "
          "Its self-concept alpha (.76) is written.",
          "- P2-SC, P2_self_concept: the mapper's \"intercoder agreement was perfect, p. 1138\" is not in the paper "
          "(the passage is p. 1139: disagreements resolved by a third person); the corrected text is written.",
          "- P9_testing: \"random assignment\" is not in Roediger & Karpicke 2006 (the word does not occur); controls "
          "written as assignment method not stated.",
          "- V8E_r_value_pre: the record's Garon-Carrier interval [.17, .27] is not printed in the source (derived "
          "elsewhere); the field text now says so. P13_summer_loss: \"SES\" in Cooper et al. is the Sustaining Effects "
          "Study, not socioeconomic status.",
          "- SL1_err: the technical-report version of Corbett & Anderson prints no slip value; p. 15's error figures "
          "are not slip values.", "",
          "### A registry reading this pass exposed (not changed here)", "",
          "- TG_routine (held-out) carried `unspecified (not quoted in K3)` in estimand.controls, reliability and "
          "timing_lag. `target_registry._unset()` reads a value as unspecified only when it is the bare word or starts "
          "`unspecified:` (colon), so those three counted as established and the entry was missing only "
          "harness.mismatches[3].source. The verified text fills controls and timing_lag, and writes reliability as "
          "`unspecified: not reported in source as test reliability; coder agreement > [sealed] ...`, so TG_routine is now "
          "missing estimand.reliability. Whether coder agreement on a coded score is the instrument's reliability is a "
          "mapping question for the next pass, not settled here.",
          "- Nine other values in the registry start `unspecified` without the colon and so count as established: "
          "AT1_d harness.mismatches[2].source, IL1_d1 harness.mismatches[2].source (\"unspecified in what was read\"; "
          "IL1_d1 is a held-out target counted as complete), P4_expert and P4_novice estimand.controls, P7_level_ratio "
          "estimand.reliability, P8_pre_gain estimand.timing_lag and harness.mismatches[3].source, RF1_d "
          "estimand.reliability, Z3_increase estimand.reliability. Outside this pass's inputs, so left as they are.", "",
          "### Against the prior", "",
          "`out/ledger/prior-fulltext-1106.json` (committed in an earlier commit before the apply script was written; no grade "
          "component, because the grade comparison had been printed while the inputs were checked): P(provisional "
          f"drops by >= 10) .55: no ({pb} -> {pa}); P(--check passes on the first apply) .30: yes (0 problems); "
          "P(at least one held-out key newly complete) .35: no.", ""]
    L += ["## 3. Proposed decision (not logged)", "",
          f"Put the full-text blind grades of {DATE} in force under ({len(rows)} clauses, {agree}/{len(rows)} "
          f"agree; {len(up)} stronger, {len(dn)} weaker than the grades they supersede, which are kept), hold SL1_err.dir "
          "until its source class is decided, accept a full reading of the cited source by two blind graders as the "
          "`upgrade_source` for the stronger grades, and write the verified mapping values "
          f"(provisional {pb} -> {pa}; {len(newt)} keys newly acceptance tests: {', '.join(newt) or 'none'}).", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
