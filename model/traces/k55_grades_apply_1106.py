"""
Apply the K55-a blind grades of 6 Nov 2026 to targets.yaml: the two draft rows K55a_near_d and
K55a_near_ratio_dm (targets.STAGED_DRAFT_1), following the conventions of traces/fulltext_apply_1106.py
(grades recorded with grader ids and the commit time of each grader's file; old values kept, never deleted).

Inputs (out/audit/k55-blind-inputs-2026-11-06/; the two papers stay in a working copy and never enter the repo)
  grades-grader-a.yaml   grader-a: key -> {source, clauses: [{id, grade, basis, band_adequacy, locator, reason}]}, plus
                         excerpt_vs_paper (the excerpt's statements against the paper).
  grades-grader-b.yaml   grader-b: key -> {dir|size: {grade, codes, locator, reason}, ...}, plus excerpt_vs_papers.
  grades-grader-b.yaml does not parse as committed (an unquoted locator holding ': '); its locator values are quoted
  at read time (quote_locators), the file is left as the grader wrote it.
  Both graders read PLAYBOOK §4.4, this folder's INDEX, CLAUSES and two excerpts, and the two primary papers (Fuchs et al.
  2009, PMC2768320; Fuchs et al. 2024, PMC12499653); both say blind: true and that no model value was seen. They graded
  the same clause set (CLAUSES.yaml: dir and size on each key; checked).

Grades, per clause
  grade          on the two grades (target_grades.reconcile): agree -> that grade; one step apart -> the weaker;
                 contested vs hazy -> hazy. Result: K55a_near_d dir hazy (a hazy, b soft), size hazy (agree);
                 K55a_near_ratio_dm dir hazy (a hazy, b soft), size hazy (agree).
  grades         the two grades (blind: true, post_read: true: both were written after the first K55-a model read of
                 3 Nov, which is why two blind graders are required; graded_at = the commit time of the grader's file,
                 an upper bound on when it was written). These are the first grades of these clauses: nothing is
                 superseded.
  role etc.      target_grades.clause_role: hazy -> report-only on either band; counterfactual_print: true, and the
                 graders' counterfactual notes kept (grader-a: near_d dir would read soft on the adjusted test alone;
                 near_ratio_dm dir would read firm without ID). No band task: a hazy clause needs none.
  The rows stay as they were otherwise: effective: draft, role diagnostic, provisional (recomputed from
  target_registry.missing(), and asserted still true). The decision that would put the grades in force for any use is
  proposed, not logged (DECISION below).

Factual corrections (the graders' excerpt-vs-paper findings, each with the locator they gave)
  Each corrected field gets a `mapping_locators` entry {field, locator, read_level FULL, verified (which grader(s)),
  record, mode, pass, replaced (the old value)}; a mismatch row's source is addressed by the row's `field`. Mode set
  replaces the value (old kept as `replaced`); mode append adds "Full-text correction (2026-11-06, ...): ...".
  K55a_near_d: N = 162 randomised, 133 evaluated at posttest (not "133 randomised"); the effect size is Cohen's d on
  unadjusted posttest means over the pooled SD (Table 5 note), not pretest-adjusted; the instrument is a factor score of
  Double-Digit Mixed Addition/Subtraction (alpha .93) and CBM-Computation (alpha .95); "procedural calculation was being
  taught in class to every arm" is not stated in the paper and is marked unsupported where it appeared (estimand.contrast
  and the contrast (classroom teaching of A) row); the pretest-adjusted ANCOVA p < .007 is recorded beside Table 5's CI.
  K55a_near_ratio_dm: the ratio depends on the estimator (abstract g: .30/.65/.78/.65; Table 2 pretest-adjusted mean
  differences, computed independently by both graders: .71/.67/.25/.64); no interval is printed for any g; not
  preregistered; outcomes researcher-developed; the transfer arms had explicit transfer instruction, to which the authors
  restrict the conclusion (Limitations); RC Retell g printed 0.83 in the abstract, 0.84 in the Discussion.

Band (K55a_near_ratio_dm only)
  [0.30, 0.78] -> [0.25, 0.78]: the union of the ratios from both estimators, every one computed by a grader blind to
  model values (the edges are the minimum and maximum of the eight ratios; no choice made). A band_derivations entry
  records it; the drafter's entry (blind: false) is kept. targets.STAGED_DRAFT_1 carries the same band (edited by hand
  with this script, which refuses to write if the two differ). Still no interval: a range of point ratios.

    python3 traces/k55_grades_apply_1106.py            dry run: what would change
    python3 traces/k55_grades_apply_1106.py --apply    write targets.yaml
Idempotent: clauses are rebuilt from the grader files (refused if a clause carries grades from anywhere else); a
correction already recorded by this pass (a mapping_locators entry with its `pass`) is not written again; the band
derivation is appended once.
"""
from __future__ import annotations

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
import targets as T  # noqa: E402

DATE = "2026-11-06"
REL = f"out/audit/k55-blind-inputs-{DATE}"
D = HERE / REL
GFILES = {"a": D / "grades-grader-a.yaml", "b": D / "grades-grader-b.yaml"}
KEYS = ("K55a_near_d", "K55a_near_ratio_dm")
TAG = f"k55-blind-inputs-{DATE}/grades-grader-"
REASON = f"K55-a blind grades {DATE}"
DECISION = (f"proposed, not in the decision log: the {DATE} K55-a blind grades ({REL}/grades-grader-{{a,b}}.yaml) "
            "reconciled under; all four clauses hazy, report-only; rows stay draft, diagnostic, provisional")
NEW_BAND = {"K55a_near_ratio_dm": [0.25, 0.78]}
P09, P24 = "Fuchs et al. 2009 (PMC2768320)", "Fuchs et al. 2024 (PMC12499653)"


# --- grades -------------------------------------------------------------------------------------------------------

def commit_time(p: Path) -> str:
    r = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", str(p)], cwd=HERE, capture_output=True,
                       text=True)
    t = [x for x in r.stdout.splitlines() if x.strip()]
    if not t:
        raise SystemExit(f"{p}: not committed; graded_at needs its commit time")
    return t[-1].replace("+00:00", "Z")


def quote_locators(text: str) -> str:
    """grades-grader-b.yaml is not valid YAML as committed: an unquoted `locator:` value contains ': ' (K55a_near_ratio_dm
    dir, "Table 2 (RQ3 and RQ4 rows: RC Notes ..."). The file is the grader's record and is not edited; each unquoted
    locator value is quoted at read time, so it parses as the string the grader wrote."""
    out = []
    for ln in text.splitlines():
        m = re.match(r"^(\s*locator: )(.*)$", ln)
        if m and m.group(2) and m.group(2)[0] not in "'\"[{>|":
            ln = m.group(1) + "'" + m.group(2).replace("'", "''") + "'"
        out.append(ln)
    return "\n".join(out) + "\n"


def load_grades():
    """key -> clause id -> grader -> normalised record."""
    out = {k: {} for k in KEYS}
    A = yaml.safe_load(GFILES["a"].read_text())
    B = yaml.safe_load(quote_locators(GFILES["b"].read_text()))
    if A.get("blind") is not True:
        raise SystemExit("grader-a's file does not say blind: true")
    if "blind: true" not in GFILES["b"].read_text():
        raise SystemExit("grader-b's file does not say blind: true")
    ta, tb = commit_time(GFILES["a"]), commit_time(GFILES["b"])
    for k in KEYS:
        for c in A[k]["clauses"]:
            out[k].setdefault(c["id"], {})["a"] = {
                "grade": c["grade"], "basis": ", ".join(c.get("basis") or []), "reason": str(c.get("reason", "")).strip(),
                "source_locator": c.get("locator", "unspecified"), "band_adequacy_read": c.get("band_adequacy", "unspecified"),
                "at": ta}
        for cid in ("dir", "size"):
            x = B[k][cid]
            out[k].setdefault(cid, {})["b"] = {
                "grade": x["grade"], "basis": ", ".join(x.get("codes") or []), "reason": str(x.get("reason", "")).strip(),
                "source_locator": x.get("locator", "unspecified"), "band_adequacy_read": "unspecified: grader-b stated none",
                "at": tb}
        for cid, g in out[k].items():
            if set(g) != {"a", "b"}:
                raise SystemExit(f"{k}.{cid}: graded by {sorted(g)} only")
    return out


def rec(g, x, key):
    return {"grader": f"grader-{g}",
            "graded_by": f"agent:K55 blind grader {g} ({REL}/grades-grader-{g}.yaml; clean excerpt {REL}/{key}.md, "
                         "PLAYBOOK §4.4, the two primary papers)",
            "graded_at": x["at"], "blind": True, "post_read": True, "grade": x["grade"], "basis": x["basis"],
            "reason": x["reason"], "read_level": "FULL", "source_locator": x["source_locator"],
            "band_adequacy_read": x["band_adequacy_read"]}


COUNTERFACTUAL = {
    ("K55a_near_d", "dir"): "grader-a: on the pretest-adjusted ANCOVA alone (p < .007) the direction would read soft "
                            "(single study, own instruments), not hazy; grader-b graded soft on that test",
    ("K55a_near_d", "size"): "both graders hazy: the printed interval includes 0, one study of 91 children, an "
                             "unadjusted d on the authors' own measures",
    ("K55a_near_ratio_dm", "dir"): "grader-a: without ID (researcher-developed tasks taught to, testers demonstrating "
                                   "the strategy) the direction would read firm; grader-b graded soft (N, ID)",
    ("K55a_near_ratio_dm", "size"): "both graders hazy: a derived ratio with no printed interval, estimator-dependent "
                                    "(.25-.71 from Table 2 against .30-.78 from the abstract's g)",
}


def build_clauses(e, grades, texts, band):
    k = e["key"]
    old = e.get("clauses") or []
    foreign = [c.get("id") for c in old if any(TAG not in str(g.get("graded_by", "")) for g in c.get("grades") or [])]
    if foreign:
        raise SystemExit(f"{k}: clause(s) {foreign} carry grades from elsewhere; this script writes first grades only")
    out, rows = [], []
    for c in texts[k]:
        cid = c["id"]
        ga, gb = rec("a", grades[k][cid]["a"], k), rec("b", grades[k][cid]["b"], k)
        for r in (ga, gb):
            if r["grade"] not in TG.GRADES:
                raise SystemExit(f"{k}.{cid}: grade {r['grade']!r} from {r['grader']}")
        grade, how = TG.reconcile(ga["grade"], gb["grade"])
        adq = TG.band_adequacy(k, cid, band)
        n = {"id": cid, "text": c["text"], "grade": grade, "reconciled": how, "band_adequacy": adq,
             "role": TG.clause_role(grade, adq), "grades": [ga, gb], "status": "in-force", "decision": DECISION}
        if grade in ("hazy", "contested"):
            n["counterfactual_print"] = True
            n["counterfactual_note"] = COUNTERFACTUAL[(k, cid)]
        out.append(n)
        rows.append((k, cid, ga["grade"], gb["grade"], grade, how, adq, n["role"]))
    return out, rows


# --- corrections --------------------------------------------------------------------------------------------------
# (key, field, mode, value, locator, verified). field: "block.name" or "harness.mismatches[<row field>].source".

ADJ = ("the authors' inferential test is a pretest-adjusted ANCOVA with multiple-comparison-corrected follow-ups: "
       "NC tutoring > control, p < .007 (Results, Procedural Calculations paragraph)")
CORR = [
    ("K55a_near_d", "estimand.population_age", "set",
     "third graders with mathematics difficulty at 2 sites; N = 162 randomised, of whom 29 left (18 before tutoring "
     "began, 11 during the year), leaving 133 evaluated at posttest: control 47, number-combination tutoring 44, "
     "word-problem tutoring 42 (counts of the 133 evaluated)",
     f"{P09}, Method, Participants", "grader-a (excerpt_vs_paper: contradiction; the record said 133 randomised)"),
    ("K55a_near_d", "estimand.unit", "set",
     "standardised mean difference (\"effect size\" in Table 5) of the procedural-calculations factor score, "
     "number-combination tutoring minus control: Cohen's d on unadjusted posttest means over the pooled SD of the two "
     "groups compared, with the Hedges & Olkin correction; not pretest-adjusted",
     f"{P09}, Table 5 note ('Effect sizes are based on unadjusted means at posttest and pooled standard deviation'); "
     "Method, Data analysis paragraph", "grader-a and grader-b"),
    ("K55a_near_d", "estimand.instrument", "set",
     "a factor score (M 0, SD 1) of two procedural-calculation measures, Double-Digit Mixed Addition and Subtraction "
     "(alpha .93) and CBM-Computation (25 second-grade-curriculum items, alpha .95); both are the authors' own measures "
     "(Grade 3 Math Battery, CBM-Computation; available from Lynn S. Fuchs)",
     f"{P09}, Method, measures (grader-b, excerpt_vs_papers); footnotes 3-4 (grader-a, dir locator); Table 2 and Table 4 "
     "procedural factor scores", "grader-b (instrument, alphas); grader-a (authors' own measures)"),
    ("K55a_near_d", "estimand.reliability", "set",
     "Cronbach's alpha .93 (Double-Digit Mixed Addition and Subtraction) and .95 (CBM-Computation), the two measures "
     "the factor score combines",
     f"{P09}, Method, measures (grader-b, excerpt_vs_papers)", "grader-b"),
    ("K55a_near_d", "estimand.contrast", "set",
     "number-combination tutoring (\"Math Flash\": every session on number combinations, no direct work on procedural "
     "calculation or word problems) vs no tutoring; tutoring was layered on the classroom mathematics program, in which "
     "number-combination instruction was minimal and whose Nashville version put 'greater emphasis on computational "
     "requirements'. Unsupported, kept only as a record: the earlier statement that procedural calculation was taught "
     "in class to every arm is not stated in the paper",
     f"{P09}, Method, Classroom Mathematics Program and Tutoring sections",
     "grader-a (excerpt_vs_paper: unsupported detail); grader-b did not verify it beyond the Classroom Mathematics "
     "Program section"),
    ("K55a_near_d", "estimand.estimator", "set",
     "Cohen's d on unadjusted posttest means, pooled SD of the two groups compared, Hedges & Olkin small-sample "
     "correction; the CI method is not stated. Not pretest-adjusted: the control group started 0.17 SD higher at "
     "pretest (procedural factor score NC -0.06, control 0.11), so a pretest-adjusted d would be larger (none printed). "
     f"Separately, {ADJ}",
     f"{P09}, Table 5 note; Method, Data analysis; Table 2 (pretest); Results, Procedural Calculations paragraph",
     "grader-a and grader-b"),
    ("K55a_near_d", "estimand.controls", "set",
     "randomisation (RCT); the effect size is unadjusted (Table 5 note), while the significance test is a "
     "pretest-adjusted ANCOVA (Results)",
     f"{P09}, Table 5 note; Results, Procedural Calculations paragraph; Table 3", "grader-a and grader-b"),
    ("K55a_near_d", "uncertainty.source_se", "set",
     "95% CI [-0.15, 0.68] on +0.27 (Table 5, printed, on the unadjusted d; CI method not stated); n = 44 vs 47. "
     f"Beside it, {ADJ}: the two disagree on whether the direction is established",
     f"{P09}, Table 5; Results, Procedural Calculations paragraph", "grader-a and grader-b"),
    ("K55a_near_d", "uncertainty.reference_reliability", "set",
     "alpha .93 and .95 for the two measures the factor score combines (estimand.reliability)",
     f"{P09}, Method, measures (grader-b)", "grader-b"),
    ("K55a_near_d", "harness.mismatches[instrument (item mapping)].source", "set",
     "a factor score of Double-Digit Mixed Addition and Subtraction and CBM-Computation (25 second-grade-curriculum "
     "items); that they use number combinations as a part is the authors' and the note's reading",
     f"{P09}, Method, measures (grader-b)", "grader-b"),
    ("K55a_near_d", "harness.mismatches[unit (SD)].source", "set",
     "the pooled SD of the two groups compared (NC tutoring and control) on unadjusted posttest means (Table 5 note); "
     "the sample is selected low achievers, so its SD is narrower than a cohort's",
     f"{P09}, Table 5 note; Method, Data analysis", "grader-a and grader-b"),
    ("K55a_near_d", "harness.mismatches[contrast (classroom teaching of A)].source", "set",
     "the paper does not state that procedural calculation was taught in class to every arm (the earlier statement here "
     "is unsupported); tutoring was layered on the classroom program, whose Nashville version put greater emphasis on "
     "computational requirements, so classroom teaching of A may have been present, unquantified",
     f"{P09}, Method, Classroom Mathematics Program and Tutoring sections", "grader-a"),
    ("K55a_near_d", "harness.mismatches[reliability].source", "set",
     "alpha .93 and .95 (the two measures the factor score combines)", f"{P09}, Method, measures (grader-b)", "grader-b"),
    ("K55a_near_d", "source.read_note", "append",
     f"two blind graders read the full text (PMC2768320) on {DATE}; their factual corrections are applied, each with "
     "its locator (mapping_locators, pass "
     f"'{REASON}'). source.read_level stays SECONDARY: the other values are still the note's",
     f"{REL}/grades-grader-{{a,b}}.yaml", "grader-a and grader-b"),

    ("K55a_near_ratio_dm", "estimand.estimator", "set",
     "derived, and estimator-dependent. From the abstract's g values (each vs control; measure pairing confirmed by the "
     "Discussion), g(transfer) / g(direct) per measure: WP Solutions 0.41 / 1.36 = .30, WP Retell 0.68 / 1.05 = .65, "
     "RC Notes 0.91 / 1.16 = .78, RC Retell 0.54 / 0.83 = .65 (0.84 in the Discussion; .65 either way). From Table 2's "
     "pretest-adjusted mean differences on the same measures, computed independently by both blind graders: RC Notes "
     ".71, RC Retell .67, WP Solutions .25, WP Retell .64. No interval for any g or ratio; no covariance between "
     "numerator and denominator; the authors treat effect sizes as descriptive and do not test their differences",
     f"{P24}, Abstract; Discussion, acquisition and transfer subsections; Table 2; Study Analysis section",
     "grader-a and grader-b (both computed the Table 2 ratios)"),
    ("K55a_near_ratio_dm", "estimand.instrument", "set",
     "RC Notes and RC Retell (reading comprehension), WP Solutions and WP Retell (word problems): researcher-developed "
     "experimental tasks whose rubrics award points for text type and text-type vocabulary that both interventions "
     "teach; testers demonstrated the intervention solution strategy and retell before testing",
     f"{P24}, Method, Outcome Measures", "grader-a (and grader-b: researcher-developed outcome tasks)"),
    ("K55a_near_ratio_dm", "estimand.reliability", "set",
     "alpha .82 (RC) and .86 (WP Retell); interscorer agreement 96% and 98%",
     f"{P24}, Method, Outcome Measures (grader-a, excerpt_vs_paper)", "grader-a"),
    ("K55a_near_ratio_dm", "estimand.contrast", "append",
     "the transfer instruction was a 2-week unit teaching the concept of transfer, part of each intervention (not an "
     "extra), and the authors restrict the conclusion to instruction that includes it",
     f"{P24}, Limitations, first paragraph", "grader-a and grader-b"),
    ("K55a_near_ratio_dm", "uncertainty.source_se", "set",
     "unspecified: no interval is printed for any g or for any ratio (Figure 3 is an image); the authors treat effect "
     "sizes as descriptive (Study Analysis)",
     f"{P24}, Abstract; Figure 3; Study Analysis section", "grader-a and grader-b"),
    ("K55a_near_ratio_dm", "uncertainty.declared_mismatch", "append",
     "the study was not preregistered (Transparency statement); all four outcomes are researcher-developed; the ratio's "
     "range depends on the estimator (abstract g .30-.78, Table 2 adjusted differences .25-.71); RQ6 (not prespecified) "
     "finds transfer significantly below acquisition on three of four measures (RC Retell ns, p = .074)",
     f"{P24}, Transparency statement; Outcome Measures; Table 2; Discussion, Differences between the two text-structure "
     "conditions", "grader-a and grader-b"),
    ("K55a_near_ratio_dm", "source.locator", "append",
     "measure pairing confirmed by the Discussion (acquisition and transfer subsections); RC.INT on RC Retell g 0.83 in "
     "the abstract, 0.84 in the Discussion; Table 2 pretest-adjusted mean differences give the second estimator",
     f"{P24}, Discussion; Table 2", "grader-a and grader-b"),
    ("K55a_near_ratio_dm", "harness.mismatches[estimator (measure pairing)].source", "set",
     "the pairing is confirmed in the Discussion for 0.91/1.16, 0.54/0.83 and 0.68/1.05; 0.41/1.36 (WP Solutions) is "
     "consistent with Table 2 but not stated in words; the ratio depends on the estimator (abstract g .30-.78, Table 2 "
     "adjusted differences .25-.71)",
     f"{P24}, Discussion; Table 2", "grader-a and grader-b (grader-b on the WP Solutions pairing)"),
    ("K55a_near_ratio_dm", "harness.mismatches[reliability].source", "set",
     "alpha .82 (RC) and .86 (WP Retell); interscorer agreement 96% and 98%", f"{P24}, Method, Outcome Measures",
     "grader-a"),
    ("K55a_near_ratio_dm", "harness.mismatches[contrast (transfer instruction)].source", "append",
     "a 2-week unit teaching the concept of transfer in each arm; the authors restrict the conclusion to instruction "
     "that includes it", f"{P24}, Limitations, first paragraph", "grader-a and grader-b"),
    ("K55a_near_ratio_dm", "source.read_note", "append",
     f"two blind graders read the full text (PMC12499653) on {DATE}; the pairing is confirmed and their factual "
     f"corrections are applied, each with its locator (mapping_locators, pass '{REASON}'). source.read_level stays "
     "SECONDARY: the other values are still the note's",
     f"{REL}/grades-grader-{{a,b}}.yaml", "grader-a and grader-b"),
]

BAND_DERIVATION = {
    "by": "grader-a and grader-b (K55 blind graders; the ratios) and the K55 grade-apply agent (the union, no choice)",
    "record": f"{REL}/grades-grader-a.yaml (K55a_near_ratio_dm.size, excerpt_vs_paper); {REL}/grades-grader-b.yaml "
              "(K55a_near_ratio_dm.size); traces/k55_grades_apply_1106.py",
    "blind": True,
    "blindness": "the ratios were computed by the two graders, each blind to model values (both files' headers: no "
                 "model value for either target seen). The union was taken by the apply agent, which had incidentally "
                 "seen K55-a model readouts quoted in out/ledger/discoveries.ndjson (out/ledger/prior-k55-grades-1106.json); "
                 "the edges are the minimum and maximum of the eight ratios, so no choice rests on that",
    "derivation": "union of the two estimators' ratios: the abstract's g (.30, .65, .78, .65) and Table 2's "
                  "pretest-adjusted mean differences (.71, .67, .25, .64); min .25 (WP Solutions, Table 2), max .78 "
                  "(RC Notes, abstract g). A range of point ratios, not an interval: no interval is printed for any g",
    "band": [0.25, 0.78],
    "at": DATE,
}


def row_of(e, name):
    mm = (e.get("harness") or {}).get("mismatches")
    row = next((r for r in mm or [] if isinstance(r, dict) and r.get("field") == name), None)
    if row is None:
        raise SystemExit(f"{e['key']}: no mismatch row {name!r}")
    return row


def apply_corrections(e):
    done = {m.get("field") for m in e.get("mapping_locators") or [] if isinstance(m, dict) and m.get("pass") == REASON}
    log = []
    for k, f, mode, v, loc, who in CORR:
        if k != e["key"]:
            continue
        if f in done:
            log.append((f, "already applied"))
            continue
        if f.startswith("harness.mismatches["):
            holder, name = row_of(e, f[len("harness.mismatches["):f.index("]")]), "source"
        else:
            a, name = f.split(".", 1)
            holder = e.setdefault(a, {})
        old = holder.get(name)
        if mode == "append" and not R._unset(old):
            holder[name] = f"{old} Full-text correction ({DATE}, blind graders): {v}"
        else:
            holder[name] = v
        if f.startswith("harness.mismatches["):
            holder["verified"] = f"blind graders {DATE}: {who}"
        ent = {"field": f, "locator": loc, "read_level": "FULL", "verified": who,
               "record": f"{REL}/grades-grader-{{a,b}}.yaml", "mode": mode, "pass": REASON}
        if old is not None and mode == "set":
            ent["replaced"] = old
        e.setdefault("mapping_locators", []).append(ent)
        log.append((f, mode))
    return log


def apply_band(e):
    k = e["key"]
    if k not in NEW_BAND:
        return None
    nb = NEW_BAND[k]
    code = [float(x) for x in T.STAGED_DRAFT_1[k]]
    if code != nb:
        raise SystemExit(f"{k}: targets.STAGED_DRAFT_1 holds {code}, not {nb}; edit it (with its comment) first")
    old = list(e["band"])
    e["band"] = list(nb)
    ds = e.setdefault("band_derivations", [])
    if not any(d.get("record") == BAND_DERIVATION["record"] for d in ds if isinstance(d, dict)):
        d = dict(BAND_DERIVATION)
        if old != nb:
            d["replaced_band"] = old
        ds.append(d)
    return old, nb


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    texts = yaml.safe_load((D / "CLAUSES.yaml").read_text())
    grades = load_grades()
    for k in KEYS:
        if set(grades[k]) != {c["id"] for c in texts[k]}:
            raise SystemExit(f"{k}: graded {sorted(grades[k])}, CLAUSES.yaml lists {[c['id'] for c in texts[k]]}")
    new = {}
    for k in KEYS:
        e = copy.deepcopy(ents[k])
        if e.get("effective") != "draft" or e.get("role") != "diagnostic":
            raise SystemExit(f"{k}: expected a draft diagnostic row (effective {e.get('effective')}, role {e.get('role')})")
        band = apply_band(e)
        e["clauses"], rows = build_clauses(e, grades, texts, e["band"])
        log = apply_corrections(e)
        e["provisional"] = bool(R.missing(e))
        if not e["provisional"]:
            raise SystemExit(f"{k}: the mapping reads complete; the brief says the rows stay provisional, so stop and look")
        new[k] = e
        print(f"{k}: band {band[0]} -> {band[1]}" if band else f"{k}: band {e['band']} (unchanged)")
        for r in rows:
            print(f"  {r[0]}.{r[1]}: a {r[2]}, b {r[3]} -> {r[4]} ({r[5]}); band {r[6]}; role {r[7]}")
        print(f"  key role {TG.key_role(e)}; corrections: " + ", ".join(f"{f} ({m})" for f, m in log))
        print(f"  still missing: {', '.join(R.missing(e))}")
    if "--apply" in a:
        reg["entries"] = [new.get(x.get("key"), x) for x in reg["entries"]]
        R.dump(reg)
        print("wrote targets.yaml")
    else:
        print("dry run (--apply writes targets.yaml)")


if __name__ == "__main__":
    main()
