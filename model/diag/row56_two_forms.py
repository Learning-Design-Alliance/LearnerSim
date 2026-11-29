"""
Fix-queue row 56 (known answer B7, pretesting): two moderated forms of the potentiation, read together on the same
seeds (decision, David, 21 Nov 2026: "For pretesting lets register the scaled version"; the task-scoped form is
registered beside it). DEVELOPMENT EVIDENCE ON SPENT SEEDS. No default changes here; adoption is David's. This
docstring is the pass rule; it was committed alone (with its two scratch variables under not_data in
data/data-sources.json), before any run of this script. Before committing, only an import check and a compile of the
B7 and B8 plans (evaluator/compile.py, no world built, no simulation) were made.

WHERE ROW 56 STANDS (diag/row56_release_base.py, out/row56-release-base/). world.py's R56_POT (default 0.0 = off,
~l. 3741): a failed, unassisted retrieval attempt marks the learner's component for the day (the `if R56_POT:` branch of
attempt(), ~l. 2561, _r56_mark), and the next study of that component that day gains (1 + R56_POT) times its own gain
(_r56_apply, after world.lessons, case_lesson, restudy and the evaluator's lesson). On the release base as it was then
(without FACT_FIX), R56_POT .317 moved B7 g .124 -> .190 (toward Richland, Kornell & Kao 2009) and the held-out B8
-.036 -> +.042, PASS -> FAIL (Sinha & Kapur 2021: no benefit or a small cost at grades 2-5), with no target flip.

THE BASE (release_base.py; imported, not retyped): REL (now with FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2,
FACT_FIX_SHOWN 1) and HARNESS (evaluate.R58_DESIGN_FIX). Every job asserts release_base.assert_module on the world
module it ran (and, for the known answers, on the module the fact engine re-imported) after its readout. Row 56's
records were made on a different base (FACT_FIX 0), so none of them is reused here: every arm, the base included, is
run on this clone.

FORM 1, AGE-SCALED. The gain is R56_POT x .355 for grade-school learners: St. Hilaire, Chan & Ahn 2024
(doi:10.3758/s13423-023-02353-8), Table 2 p. 429, specific prequestion effect, grade-school children g .22 (k 20)
against adults g .62 (k 77); the multiplier is .22 / .62, computed in the code from those printed values, so
R56_POT .317 -> .317 x .22 / .62 = .11248 (AGE_POT; printed .112). The authors call the moderator not robust (p. 427,
p. 435) and the children's interval [-.11, .56] crosses 0; diag/SOURCE-CHECKS.md "Row 56: the two child studies"
notes that de Lima & Jaeger 2020 and Carneiro, Lapa & Finn 2018 found adult-sized prequestion benefits at ages 7-11,
against this form. It is run because David chose it, not because those studies support it.
  WHO COUNTS AS GRADE SCHOOL (decided here, before any run). The simulator represents age as one cohort clock,
  world.age(w) = 8.5 + 2 x cycle + school day / 180 (~l. 3122; "Age = 8.5 + grades completed", docstring ~l. 291);
  every learner in a world has the same age. A learner is grade-school when world.age(w) < 12 (through grade 6, the
  end of US grade school; St. Hilaire et al. have only two age groups, adults and grade-school children, so any cut
  between 11 and 18 sorts the simulator's learners the same way here). The known-answer battery builds a world at
  AGE_CYCLES 0 (cycle 0) and runs it to the designs' start (school day 181 of the 360-day two-grade year) plus the
  checks' days: ages ~9.5-9.6. patterns.main runs cycle 0 for SCHOOL_DAYS 360 days: ages 8.5-10.5. Neither starts
  adolescence or runs AGE_CYCLES. SO EVERY SIMULATED LEARNER IN THE KNOWN-ANSWER BATTERY AND IN patterns.main IS
  GRADE-SCHOOL AGE, and the age-scaled form is the same thing as a flat R56_POT of .11248 there. It is run as that flat
  constant (spec `age`), with no new switch. The equivalence is checked, not assumed: in every job of a spec with
  R56_POT on, the job wraps world._r56_mark (no draw, no state: it records world.age(w) and the number of components
  marked, then calls the original) and the record carries the count and the minimum and maximum age at a mark.
  AGE EQUIVALENCE (A): every mark in every `age` job (KA and DV2) happened at world.age < 12. If not:
  "NOT READ: AGE EQUIVALENCE FAIL (a mark at age <a>)" for form 1, and a per-learner switch is a new registration.

FORM 2, TASK-SCOPED. R56_POT would apply only after an item-level prequestion followed by the answer, not after problem
solving before instruction (de Lima & Jaeger 2020, doi:10.1016/j.jarmac.2020.08.005, grades 4-5; Carneiro, Lapa & Finn
2018, doi:10.1016/j.jecp.2017.09.010, grade 2; diag/SOURCE-CHECKS.md). IT IS NOT EXPRESSIBLE IN THE SIMULATOR, and that
is this form's registered output, decided by reading the code before any run:
  - B7's pretest arm is [Pretest: retrieval, 3 per skill, day 0; lesson] (diag/known_answers.py SPECS["B7"]); B8's
    PS-I arm is [Explore: problem_solving, 3 per skill, day 0; lesson; Practice: retrieval, 3 per skill]
    (SPECS["B8"]). evaluator/compile.py (~l. 755) maps problem_solving to the retrieval kind, so both pre-lesson phases
    compile to the same practice op: activity "retrieval", attempts_per_skill 3, assist 0, order blocked, hints on,
    feedback immediate_correct, format cr. The two ops differ only in the "phase" string ("Pretest", "Explore"), a
    label the designer typed. Checked by compiling the two plans (the `expressible` step below repeats it and records
    the result).
  - evaluate._practice_body calls world.attempt identically for both: the same component, item -1 (an item drawn from
    the component's pool, not a named item later tested), no assist, cued, the same format. The answer is shown the
    same way in both (the world's practice always gives the answer after an attempt; and the lesson follows in both).
    Both arms' checks are the same fixed test form on the same target components. So at the mark (_r56_mark, called
    from attempt) the world has nothing that separates a prequestion from a problem attempted before instruction:
    not item identity (the world marks a component, and the pretest item is not linked to the test items), not
    whether the answer follows, not the task's novelty or complexity.
  - A rule keyed on the phase name, the arm layout or the "activity" label before compile would key on the B8 harness
    and its spec's wording, not on a modelled property of the task, and is refused by the brief. What would make the
    form expressible is a build, not a switch: a task property the world itself carries (e.g. an item-level
    prequestion whose item reappears on the test, against a problem set above the component's current level), with a
    source for how it separates the two, registered before it is run.
  So form 2's string is "NOT EXPRESSIBLE: <reason>" and no world switch is added; constants.yaml is not touched. If the
  `expressible` step finds the two pre-lesson ops differ in anything but "phase", the string is "NOT EXPRESSIBLE
  (UNCHECKED): compiled ops differ in <fields>; re-read before building", and nothing is built here either.

SEEDS. Spent development seeds 0-9 (clone_lab asserts SPENT in every job), as row 56. Known answers (KA): clone_lab
Readout.ka's battery (diag/known_answers.SPECS, N 400) through readout_ka_checked below. Targets (DV2): patterns.main at
discrimination_v2.BASE_OV plus the spec's constants (row266_fact_growth.readout_main_ov, imported, through
readout_dv2_checked below), N 1500, every stat, seeds 0-9.

THE CLONE. lab/clone_lab.py frozen at HEAD (this commit or later; recorded) with NO edits; every spec runs on edit/ and
is paired by seed with the base spec on edit/. Specs (names bound once):
  rel     {"set": REL, "harness": HARNESS}                    the release base
  rel0    rel + R56_POT 0.0 set explicitly                   P1
  p317    rel + R56_POT .317                                 the unscaled reference on this base
  age     rel + R56_POT AGE_POT (.11248)                     form 1
  plant   rel + R56_POT 3.0                                  the detection floor (F1)
DV2 uses {"set": REL} and {"set": REL + R56_POT}: dv_rel (seeds 0-9), dv_rel0 (seed 0, P1), dv_p317, dv_age (0-9).
Form 2 has no spec (not expressible). Form 1 runs on R56_POT's own code path (a flat constant), so the plant on that
path is its floor; there is no other path to floor.

PASS RULE (fixed here, before any run). Each form is read against rel, paired by seed.
  F1 FLOOR: plant against rel, KA seeds 0-9: B7's paired change in D has sign "+" at 2 SE, AND B8's has sign "+" at
     2 SE (the instrument sees potentiation where B7 and B8 read it). If either fails: "NOT READ: FLOOR FAIL
     (<contrast>)" for every form, and nothing below is read.
  P1 OFF IS THE RELEASE BASE: rel0 equals rel by record digest on every KA seed 0-9 and on DV2 seed 0. Else every form
     is "NOT A CANDIDATE: P1 FAIL", and nothing else is read.
  A  AGE EQUIVALENCE (form 1 only), as above.
  P0 THE SWITCH EXPRESSES: B7's per-seed D differs from rel's on at least one seed. Else "NOT A CANDIDATE: P0 FAIL
     (inert)".
  P2 B7 MOVES TOWARD THE SOURCE, all three (row 56's P2):
     (a) B7's verdict is PASS (known_answers' rule: sign "+" at 2 seed SE);
     (b) B7's paired change in D (form minus rel) has sign "+" at 2 SE (clone_lab.ka_compare, k = 2);
     (c) |z| falls: z = (g - .45) / sqrt(.161^2 + .25^2 + se_g^2), |z(form)| < |z(rel)|. Richland, Kornell & Kao 2009
         Exp 4 (B7's design at B7's one-week delay, p. 249, Fig. 4: d .45, SE .161; widening .25), as row 56.
     Any one failing: "NOT A CANDIDATE: P2 FAIL (<part>)".
  P3 HARMS (form against rel), each listed:
     P3a TARGETS: every targets.yaml entry with role tuned or held-out and a band, DV2 seeds 0-9, row 262's verdict code
         (row266_fact_fix._p3a, imported): IN -> OUT, or computable -> NOT COMPUTABLE, is a target flip and a harm
         (EDGE labelled, still a harm); OUT -> IN reported.
     P3b KNOWN ANSWERS: every contrast whose verdict goes PASS -> not PASS (B6's composite included; B1_0d, reported
         only, is listed and is not a harm). B8 going PASS -> FAIL is this kind of harm.
     ONE CHANGE FROM ROW 56, FROM THE BRIEF: row 56 also counted "B8 moves away" (its paired change in D "+" at 2 SE with
     its verdict still PASS) as a harm. Here B8 must not be a FAIL; a B8 that moves away and stays PASS is not a harm, and
     it is disclosed in the verdict string (below). Every verdict change of any contrast is listed with its g before and
     after either way.
  DECISION per form (strings fixed here):
     "VALID CANDIDATE"                              F1, P1, (A), P0, P2 pass and P3 finds no harm; when B8's paired
                                                    change in D is "+" at 2 SE the string is "VALID CANDIDATE (disclosed:
                                                    B8 moves away, paired change in D <m> (SE <se>), g <a> -> <b>, still
                                                    PASS)";
     "CANDIDATE WITH HARM: <harm>; <harm>..."       F1, P1, (A), P0, P2 pass and P3 finds at least one harm;
     "NOT A CANDIDATE: <failed criterion>"          P0, P1 or P2 fails;
     "NOT READ: FLOOR FAIL (<contrast>)"            F1 fails;
     "NOT READ: AGE EQUIVALENCE FAIL (...)"         form 1 only, A fails;
     "NOT EXPRESSIBLE: <reason>"                    form 2 (above).
  The p317 reference is read by the same rule and given its own string; it is the unscaled form on this base and
  decides nothing about the two forms. Reported for every spec: every KA contrast's g, se_g, D, se and verdict (B1-B9),
  B7's z, B7 and B8 paired changes in D with SE; per form, target flips, OUT -> IN, the count of target keys
  bit-identical to the base, DV2 stats moving by 3 base SDs, and the mark counts and ages (A's record).

Reads no corpus and nothing unpublished. Scratch: R56T_SCRATCH (the lab; deleted after the report). Workers:
R56T_WORKERS (default 3; at most 4). Kept records (per-seed aggregates): diag/out/row56-two-forms/records/. Results:
diag/out/row56-two-forms/result.json. Rounded once, from unrounded values, where printed.

    R56T_SCRATCH=<dir> python3 diag/row56_two_forms.py expressible  # form 2's compile check (no simulation)
    R56T_SCRATCH=<dir> python3 diag/row56_two_forms.py run          # resumable: P1, then the rest, then report
    R56T_SCRATCH=<dir> python3 diag/row56_two_forms.py report
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row56-two-forms"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
SEEDS = tuple(range(10))
SH = {"children_g": 0.22, "adults_g": 0.62}  # St. Hilaire, Chan & Ahn 2024, Table 2 p. 429 (specific effect, by age)
AGE_MULT = SH["children_g"] / SH["adults_g"]
R56 = 0.317  # row 83: the mean of Richland, Kornell & Kao 2009 Exps 1-5 (SOURCE-CHECKS "Row 56 potentiation")
AGE_POT = R56 * AGE_MULT
GRADE_SCHOOL_BELOW = 12.0  # world.age(w) < 12: grade school (docstring)
POT = {"p317": R56, "age": AGE_POT, "plant": 3.0}
B7_PUB = (0.45, 0.161, 0.25)  # Richland, Kornell & Kao 2009 Exp 4, p. 249: d, SE of d; widening (SOURCE-CHECKS row 73)
K = 2.0
KA_SPECS = {"rel": {"set": dict(REL), "harness": dict(HARNESS)},
            "rel0": {"set": {**REL, "R56_POT": 0.0}, "harness": dict(HARNESS)},
            **{k: {"set": {**REL, "R56_POT": v}, "harness": dict(HARNESS)} for k, v in POT.items()}}
DV_SPECS = {"dv_rel": {"set": dict(REL)}, "dv_rel0": {"set": {**REL, "R56_POT": 0.0}},
            "dv_p317": {"set": {**REL, "R56_POT": POT["p317"]}}, "dv_age": {"set": {**REL, "R56_POT": POT["age"]}}}
FORMS = {"p317": "dv_p317", "age": "dv_age"}


# ------------------------------------------------------------------------------------------------ job side
def _instrument(W):
    """Wrap world._r56_mark: record world.age(w) at each call that marks a component, then call the original. No draw,
    no state change (attempt() looks the name up in the module at call time)."""
    rec = {"n_calls": 0, "n_components_marked": 0, "age_min": None, "age_max": None}
    orig = W._r56_mark

    def mark(w, i, k, cal):
        n = int(len(i))
        if n:
            a = float(W.age(w))
            rec["n_calls"] += 1
            rec["n_components_marked"] += n
            rec["age_min"] = a if rec["age_min"] is None else min(rec["age_min"], a)
            rec["age_max"] = a if rec["age_max"] is None else max(rec["age_max"], a)
        return orig(w, i, k, cal)

    W._r56_mark = mark
    return rec


def _assert_base(*mods):
    import release_base as RB  # the clone's copy (the job's tree is first on sys.path)
    for W in mods:
        RB.assert_module(W)


def readout_ka_checked(root, spec, seed, params):
    """clone_lab's known-answer readout with world._r56_mark instrumented, then the release-base assertion."""
    import __main__  # the job process runs lab/clone_lab.py as __main__
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))  # as readout_ka sets it before its own import
    import world as W
    marks = _instrument(W)
    r = __main__.READOUTS["ka"](root, spec, seed, params)
    _assert_base(W, sys.modules["world"])
    assert W.R56_POT == spec["set"].get("R56_POT", 0.0)
    return {**r, "r56_marks": marks}


def readout_dv2_checked(root, spec, seed, params):
    """row266_fact_growth.readout_main_ov (patterns.main at BASE_OV + the spec) with world._r56_mark instrumented, then
    the release-base assertion."""
    import row266_fact_growth as G  # from the clone's diag (the job's pythonpath)
    os.environ["OVERRIDE"] = ",".join([G.BASE_OV] + G._ov(spec))  # what readout_main_ov sets before its import
    import world as W
    marks = _instrument(W)
    r = G.readout_main_ov(root, spec, seed, params)
    assert sys.modules["world"] is W
    _assert_base(W)
    assert W.R56_POT == spec["set"].get("R56_POT", 0.0)
    return {**r, "r56_marks": marks}


# ------------------------------------------------------------------------------------------------ parent side
def expressible():
    """Form 2: compile B7 and B8 (no world) and compare the op before each pretest arm's lesson."""
    sys.path[:0] = [str(WM / "evaluator"), str(HERE)]
    import compile as C
    import known_answers as KA
    lev = C.load_levers()
    pre = {}
    for key, arm in (("B7", "pretest"), ("B8", "PS_I")):
        plan = C.compile_design(KA.SPECS[key], lev)
        a = next(x for x in plan["arms"] if x["name"] == arm)
        ops = [op for s in a["sessions"] for op in s["ops"]]
        il = next(j for j, op in enumerate(ops) if op["op"] == "lesson")
        assert il == 1, (key, ops)
        pre[key] = {"op": ops[0], "targets": plan["start"]["targets"], "start": plan["start"]["day"]}
    diff = sorted(f for f in set(pre["B7"]["op"]) | set(pre["B8"]["op"])
                  if pre["B7"]["op"].get(f) != pre["B8"]["op"].get(f))
    same_targets = pre["B7"]["targets"] == pre["B8"]["targets"] and pre["B7"]["start"] == pre["B8"]["start"]
    reason = ("the world cannot tell an item-level prequestion from problem solving before instruction at the mark: "
              "B7's pretest and B8's PS-I explore phase compile to the same practice op (evaluator/compile.py maps "
              "problem_solving to retrieval) and reach world.attempt with the same arguments; they differ only in the "
              "phase label (" + ", ".join(f"{k} {pre[k]['op'].get('phase')!r}" for k in pre) + "), and a rule keyed on "
              "it would key on the harness, not the task")
    if diff == ["phase"] and same_targets:
        s = "NOT EXPRESSIBLE: " + reason
    else:
        s = (f"NOT EXPRESSIBLE (UNCHECKED): compiled ops differ in {diff}"
             f"{'' if same_targets else ' and targets/start'}; re-read before building")
    return {"pre_lesson_ops": pre, "fields_differing": diff, "same_targets_and_start": same_targets, "string": s}


def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout, known_answers_module
    scr = os.environ.get("R56T_SCRATCH")
    assert scr, "set R56T_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row56_two_forms.py", f"{WMREL}/diag/row266_fact_growth.py",
                                f"{WMREL}/release_base.py"])
    for name, spec in {**KA_SPECS, **DV_SPECS}.items():
        lab.add_spec(name, spec)
    rd = {"KA": Readout.custom("row56_two_forms:readout_ka_checked",
                               {"n": 400, "specs": known_answers_module().SPECS}, name="ka-n400"),
          "DV2": Readout.custom("row56_two_forms:readout_dv2_checked", {}, name="main-ov")}
    return lab, rd


def _jobs(lab, rd, spec, seeds):
    return [lab.job(rd, "edit", spec, s, pythonpath=[lab.dir / "edit" / WMREL / "diag"]) for s in seeds]


def _workers():
    w = int(os.environ.get("R56T_WORKERS", "3"))
    assert 1 <= w <= 4, "at most 4 workers"
    return dict(workers=w, nice=15)


def _p1(lab, rd):
    a, b = (lab.load(rd["KA"], "edit", s, SEEDS, strict=True) for s in ("rel", "rel0"))
    c, d = (lab.load(rd["DV2"], "edit", s, [0], strict=True) for s in ("dv_rel", "dv_rel0"))
    ka = len(a) == len(b) == len(SEEDS) and all(x["digest"] == y["digest"] for x, y in zip(a, b))
    dv = len(c) == len(d) == 1 and c[0]["digest"] == d[0]["digest"]
    return {"ka_identical_all_seeds": bool(ka), "dv2_seed0_identical": bool(dv), "pass": bool(ka and dv)}


def run():
    lab, rd = _lab()
    W = _workers()
    print(lab.run(_jobs(lab, rd["KA"], "rel", SEEDS) + _jobs(lab, rd["KA"], "rel0", SEEDS)
                  + _jobs(lab, rd["DV2"], "dv_rel", [0]) + _jobs(lab, rd["DV2"], "dv_rel0", [0]), **W), flush=True)
    p1 = _p1(lab, rd)
    print("P1", p1, flush=True)
    if not p1["pass"]:
        return report()
    print(lab.run([j for sp in ("plant", "p317", "age") for j in _jobs(lab, rd["KA"], sp, SEEDS)], **W), flush=True)
    print(lab.run(_jobs(lab, rd["DV2"], "dv_rel", SEEDS[1:]) + _jobs(lab, rd["DV2"], "dv_age", SEEDS)
                  + _jobs(lab, rd["DV2"], "dv_p317", SEEDS), **W), flush=True)
    return report()


def _z7(c):
    g0, s0, w = B7_PUB
    return (c["g"] - g0) / math.sqrt(s0 ** 2 + w ** 2 + c["se_g"] ** 2)


def _ka_read(T, base, arm, KA):
    from clone_lab import ka_compare
    cmp_ = ka_compare(T[base], T[arm], k=K)
    hb, he = T[base]["contrasts"], T[arm]["contrasts"]
    changes, harms = [], []
    for cid in hb:
        vb, ve = hb[cid].get("verdict"), he.get(cid, {}).get("verdict")
        if vb != ve:
            changes.append({"contrast": cid, "base": vb, "arm": ve, "g_base": hb[cid].get("g"), "g_arm": he[cid].get("g"),
                            "reported_only": cid in KA.REPORTED_ONLY})
            if vb == "PASS" and cid not in KA.REPORTED_ONLY:
                gb, ga = hb[cid].get("g"), he.get(cid, {}).get("g")
                harms.append(f"{cid} PASS -> {ve} (g {gb:+.3f} -> {ga:+.3f})" if None not in (gb, ga)
                             else f"{cid} PASS -> {ve}")
    b8 = cmp_["rows"].get("B8", {}).get("change_D", {})
    b7 = cmp_["rows"]["B7"]
    z0, z1 = _z7(hb["B7"]), _z7(he["B7"])
    p2 = {"a_verdict": he["B7"]["verdict"], "b_change_D": b7["change_D"], "z_base": z0, "z_arm": z1,
          "a": he["B7"]["verdict"] == "PASS", "b": b7["change_D"]["sign"] == "+", "c": abs(z1) < abs(z0)}
    p2["pass"] = p2["a"] and p2["b"] and p2["c"]
    keys = ("g", "se_g", "D", "se", "verdict")
    return {"compare_rows": cmp_["rows"], "verdict_changes": changes, "ka_harms": harms,
            "B7": {"base": {k: hb["B7"][k] for k in keys}, "arm": {k: he["B7"][k] for k in keys},
                   "change_D": b7["change_D"]},
            "B8": {"base": {k: hb["B8"][k] for k in keys}, "arm": {k: he["B8"][k] for k in keys}, "change_D": b8},
            "P0_expresses": not b7.get("identical", True), "P2": p2}


def _marks(lab, rd, spec_ka, spec_dv):
    recs = lab.load(rd["KA"], "edit", spec_ka, SEEDS, strict=True) + lab.load(rd["DV2"], "edit", spec_dv, SEEDS,
                                                                                strict=True)
    m = [r["r56_marks"] for r in recs]
    ages = [x for r in m for x in (r["age_min"], r["age_max"]) if x is not None]
    per = {"ka": [r["r56_marks"] for r in recs[:len(SEEDS)]], "dv2": [r["r56_marks"] for r in recs[len(SEEDS):]]}
    out = {"n_components_marked_ka": sum(r["n_components_marked"] for r in per["ka"]),
           "n_components_marked_dv2": sum(r["n_components_marked"] for r in per["dv2"]),
           "age_min": min(ages) if ages else None, "age_max": max(ages) if ages else None}
    out["all_grade_school"] = all(a < GRADE_SCHOOL_BELOW for a in ages)
    return out


def report():
    lab, rd = _lab()
    sys.path.insert(0, str(WM / "lab"))
    sys.path.insert(0, str(HERE))
    from clone_lab import ka_table, known_answers_module
    KA = known_answers_module()
    res = {"design": "diag/row56_two_forms.py docstring (pass rule committed alone before any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "release_base": {"REL": REL, "HARNESS": HARNESS}, "settings": POT, "age_multiplier": AGE_MULT,
           "age_source": SH, "b7_published": B7_PUB}
    f2 = expressible()
    res["form2_task_scoped"] = f2
    res["P1"] = p1 = _p1(lab, rd)
    if not p1["pass"]:
        res["verdicts"] = {"age": {"string": "NOT A CANDIDATE: P1 FAIL"}, "p317": {"string": "NOT A CANDIDATE: P1 FAIL"},
                           "task": {"string": f2["string"]}}
        return _write(res)
    T = {sp: ka_table(lab.load(rd["KA"], "edit", sp, SEEDS, strict=True)) for sp in KA_SPECS}
    res["ka_tables"] = {sp: {c: {k: v.get(k) for k in ("g", "se_g", "D", "se", "sign", "verdict", "expected")}
                             for c, v in t["contrasts"].items()} for sp, t in T.items()}
    for sp in ("rel", "p317", "age", "plant"):
        res["ka_tables"][sp]["B7"]["z_published"] = _z7(T[sp]["contrasts"]["B7"])
    reads = {arm: _ka_read(T, "rel", arm, KA) for arm in ("plant", "p317", "age")}
    res["ka"] = reads
    fl = {c: reads["plant"]["compare_rows"][c]["change_D"]["sign"] == "+" for c in ("B7", "B8")}
    res["F1"] = {"plant_R56_POT": POT["plant"], "signs_plus": fl,
                 "change_D": {c: reads["plant"]["compare_rows"][c]["change_D"] for c in ("B7", "B8")},
                 "pass": all(fl.values())}
    import row266_fact_fix as F
    B = {r["seed"]: r["stats"] for r in lab.load(rd["DV2"], "edit", "dv_rel", SEEDS, strict=True)}
    assert set(B) == set(SEEDS), "DV2 base missing"
    p3a, marks = {}, {}
    for arm, dv in FORMS.items():
        A = {r["seed"]: r["stats"] for r in lab.load(rd["DV2"], "edit", dv, SEEDS, strict=True)}
        assert set(A) == set(SEEDS), f"DV2 {arm} missing"
        p3a[arm] = F._p3a(B, A)
        p3a[arm]["all_stats_identical"] = all(json.dumps(A[s], sort_keys=True) == json.dumps(B[s], sort_keys=True)
                                              for s in SEEDS)
        marks[arm] = _marks(lab, rd, arm, dv)
    res["P3a"], res["r56_marks"] = p3a, marks
    verdicts = {}
    for arm in FORMS:
        r = reads[arm]
        fails = []
        if not r["P0_expresses"]:
            fails.append("P0 FAIL (inert)")
        if not r["P2"]["pass"]:
            fails.append("P2 FAIL (" + ", ".join(p for p in "abc" if not r["P2"][p]) + ")")
        harms = [f"target {k} IN -> OUT" + (" (EDGE)" if k in p3a[arm]["edge_harms"] else "") for k in p3a[arm]["harms"]]
        harms += r["ka_harms"]
        b8 = r["B8"]
        if not res["F1"]["pass"]:
            s = "NOT READ: FLOOR FAIL (" + ", ".join(c for c, ok in fl.items() if not ok) + ")"
        elif arm == "age" and not marks[arm]["all_grade_school"]:
            s = f"NOT READ: AGE EQUIVALENCE FAIL (a mark at age {marks[arm]['age_max']:.2f})"
        elif fails:
            s = "NOT A CANDIDATE: " + "; ".join(fails)
        elif harms:
            s = "CANDIDATE WITH HARM: " + "; ".join(harms)
        elif b8["change_D"].get("sign") == "+":
            s = (f"VALID CANDIDATE (disclosed: B8 moves away, paired change in D {b8['change_D']['mean']:+.4f} "
                 f"(SE {b8['change_D']['se']:.4f}), g {b8['base']['g']:+.3f} -> {b8['arm']['g']:+.3f}, still PASS)")
        else:
            s = "VALID CANDIDATE"
        verdicts[arm] = {"string": s, "harms": harms, "fails": fails}
    verdicts["task"] = {"string": f2["string"]}
    res["verdicts"] = verdicts
    res["note"] = "p317 is the unscaled reference on this base and decides nothing about the forms"
    return _write(res)


def _write(res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for k, v in res.get("verdicts", {}).items():
        print(k, ":", v["string"])
    return res


if __name__ == "__main__":
    if sys.argv[1] == "expressible":
        print(json.dumps(expressible(), indent=1))
    else:
        {"run": run, "report": report}[sys.argv[1]]()
