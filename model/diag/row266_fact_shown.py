"""
Fix-queue row 266, part 5 (22 Nov 2026; decision): FACT_FIX_SHOWN, a default-off switch that needs FACT_FIX_GROWTH,
so that a fact failed and then shown the answer keeps at least one study's worth of stability and less than a success.
DEVELOPMENT EVIDENCE ON SPENT SEEDS (seeds 0-9 only). No default changes; adoption is David's. This docstring is
the pass rule; it was committed alone (with its one scratch variable under not_data in data/data-sources.json), before
the build and before any run of this script.

THE BASE. The release base of: release_base.REL (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32)
with FACT_FIX 1 and FACT_FIX_GROWTH 1, and release_base.HARNESS (evaluate.R58_DESIGN_FIX) on the evaluator and
known-answer readouts (the targets readout refuses a harness flag; the DV2, MAIN, WORLD and FACTS readouts read no
evaluator). Checked before writing this: release_base.REL as committed does NOT carry the two fact
switches, although adopted them. This script therefore takes REL and HARNESS from release_base and adds
FACT = {FACT_FIX 1, FACT_FIX_GROWTH 1} on top, asserting that any fact switch release_base does carry equals 1.
It does not edit release_base.py (a base change is the main session's, with its decision record).

THE DEFECT (out/row266-fact-growth/result.json, P2.khb; diag/README.md "Row 266, part 4"). world.fact_update_stability
with FACT_FIX 1: a failed retrieval with the answer shown is S x FAIL_FRAC (.5) then one study, capped at the success at
that p. Under FACT_FIX_GROWTH 1 a later study adds nothing (FACT_G_STUDY_FRAC 0), so
  - a STUDIED fact (one study, S = 6.75 d) failed and shown keeps 3.375 d, below one more study (6.75 d) and below a
    success (about 14.5 d on the ST arm);
  - a NEW fact (S 0) failed and shown gets min(first study 6.75, success S0 = 1.0) = 1.0 d, below one study of it (6.75).
    Part 4's amendment said this case equals one study; it overlooked the cap, where a success on a fact with S 0 gives
    S0 = 1 day, itself below a first study.

THE SOURCE (read here, pages of the journal; PDF supplied by David). Kornell, Hays & Bjork 2009, J Exp Psychol: Learning,
Memory, and Cognition 35(4) 989-998, doi:10.1037/a0015729. Final cued recall of items not retrieved at study, a failed
attempt then the answer ("test") against reading the pair ("read-only"):
  Exp 1 (answer shown 5 s in both, 5 min delay) .41 vs .31, d .58 (p. 991); Exp 2 (equal trial time) .32 vs .32,
  t(19) = 0.00 (p. 992); Exp 3 weak associates .71 vs .50, d 1.49 (p. 994); Exp 4 equal time .67 vs .55, d .38 (p. 994);
  Exp 5 as Exp 4 at 38 h .47 vs .35, d .94, "approximately 12 percentage points" at both delays (p. 995); Exp 6 between
  participants .69 vs .60, d .44 (p. 995).
  A success: nonfictional items answered correctly at study were recalled on the final test 100% of the time, against
  73% (Exp 1, p. 991) and 70% (Exp 2, p. 992) for nonfictional items not answered correctly; confounded by item
  selection (those items were known before the experiment), so an ORDER, not a size.
The order reproduced here: failure shown the answer >= one study, and < a success.
MISMATCH, stated: UCLA undergraduates (15-84 per experiment), fictional trivia (Exps 1-2) and weak associates (Exps 3-6),
final tests at 5 min and 38 h, and items NEVER STUDIED BEFORE the failed attempt. The engine's learners are pupils of
about 10, its facts isolated items, and its fact paradigms (ST arm, SP1f, LDf, evaluator fact designs) fail a fact that
was studied first. The studied-fact case is therefore an extrapolation of KHB's order, not a reading of it.

THE BUILD, chosen here (world.py; FACT_FIX_SHOWN default 0 = FACT_FIX_GROWTH as on main, bit-identical; 1 with
FACT_FIX_GROWTH 0 raises ValueError in fact_update_stability). Only fact_update_stability changes, and only its feedback
path and its success on a fact with S 0:
  (1) REMOVE THE HALVING BEFORE THE ANSWER: a failure with the answer shown is one study of the fact from its stability
      BEFORE the attempt, S x (1 + FACT_G_STUDY_FRAC x (grow(S, p 0) - 1)), or the first-study stability when S is 0;
      still capped at the success at that p (never above it). At FACT_G_STUDY_FRAC 0 that is exactly S for a studied
      fact (equal to one more study) and FACT_G_S_STUDY for a new one (equal to one study). This is the LOWER edge of KHB:
      Exp 2's equality (p. 992). Exps 1 and 3-6's advantage (9 to 21 points, pp. 991-995) is NOT reproduced, and that
      is disclosed now: no constant is fitted. Turning their points into stability would need a fitted constant on a
      population, material and history the engine does not share, and the order is what asks for.
  (2) A SUCCESS ON A NEW FACT (S 0) is a first study followed by that success, FACT_G_S_STUDY x grow(FACT_G_S_STUDY, p)
      with the engine's own success equation (FACT_G_STAB, S_EXP, R_EFF), in place of S0 (1 day). Without it (1) cannot
      leave a new fact's failure below its success. Source of the order: KHB pp. 991-992 above; the size is unsourced.
      Consequence, disclosed: a fresh fact's recall p is near guessing (about .003 at difficulty 2), and the
      desirable-difficulty term then gives about 96 days to a lucky success; such successes are rare (the PT arm below
      counts them). (2) applies with or without the answer shown; a failure without feedback is unchanged (S x FAIL_FRAC).
  Nothing else changes: update_stability, attempt(), restudy() and evaluator/workarounds.py (skill items) are untouched,
  as are a study, a success on a studied fact and a failure without feedback. PREDICTED, not criteria: P9_testing
  (whose retrieval arm passes no feedback) and part 4's RK arms (tests without feedback, every fact studied first) are
  bit-identical to the release base; SP1f, LDf, row 266's ST arm and the evaluator's fact designs (feedback on) move.

THE READOUTS (a clone lab, lab/clone_lab.py, Lab.freeze_applied: head/ = the commit before the build, edit/ = HEAD with
it; R266S_SCRATCH/lab; per-seed records kept in out/row266-fact-shown/records/). Harness modules (this script,
row266_fact_growth, row266_fact_fix, row250_elim_correct, checks, release_base) are imported from edit/diag and edit/ on
both trees (row 266's Amendment 3); simulator modules come from each job's tree. Specs: rel (REL + FACT), rels (rel +
FACT_FIX_SHOWN 1); relH, relsH the same plus HARNESS (known-answer readout).
  FACTS (readout_facts; row 266's C2 world warmed to school day 180, N 1500, 20 fresh TYPING facts, difficulty from
  stream 7701), each seed and spec:
    ST   row 266's ST arm with feedback (row266_fact_fix._arm, difficulty 2.0 and 3.0), its summary and verdict inputs,
         and per failed cell: its stability against the ONE-STUDY counterfactual S_pre x (1 + share x (grow(S_pre, 0) -
         1)) and the SUCCESS counterfactual S_pre x grow(S_pre, p), with the constants in force;
    PT   a NEW-fact arm: 20 fresh facts, one retrieval WITH the answer shown and no study before it; against S, the same
         cells given one study instead (one branch each): per failed cell stability and 7-day recall, PT against S;
         stability of any successful cell against the first-study stability;
    RULE fact_update_stability on a stub holding only stab (float32, as the world) and rev_day: S in {0, .25, .5, 1, 2,
         3.375, 6.75, 10, 14.5, 30, 60, 120} x p in {.01, .05, .1, .2, ..., .9, .95, .99}: failure shown vs one study
         (study=True from the same S) vs success at p. Also at FACT_FIX 0 (FACT_FIX, FACT_FIX_GROWTH and FACT_FIX_SHOWN
         set to 0 on the module, restored and asserted): the floor F2 below;
    RK   part 4's arms (row266_fact_growth._rk_all: S, SS, ST, SSST, STTT, SSSS, P9S; tests without feedback);
    NULL the ST arm twice on two branches; P9, SP1f, LDf (patterns.p9_testing, sp1f_spacing, ldf_practice).
    Specs rel and rels, seeds 0-3.
  DV2 (row266_fact_growth.readout_main_ov: patterns.main at discrimination_v2's BASE_OV plus the spec's constants, N 1500,
  every stat). rels seeds 0-9. The rel side: part 4's kept records out/row266-fact-growth/records/main-ov/edit/relg/
  (spec = REL + FACT exactly, checked with release_base.assert_settings), used if the simulator files they were made on
  (that lab.json's edit hashes for world.py, patterns.py, response.py, open_tasks.py, consolidate.py, iafm.py,
  targets.py) equal head/'s here AND rel seed 0 run here on edit/ equals the kept seed 0 exactly; else rel seeds 0-9
  are run here, and that is recorded.
  KA the known-answer battery (lab.known_answers, known_answers.SEEDS 0-5, N 400), edit/ relH and relsH.
  P1 readouts, seed 0, head/ against edit/: MAIN (row250_elim_correct.readout_main, C2, N 1500), TGT (the 33 C2
  targets), KA, WORLD (row266_fact_fix.readout_world, 60 days), EVAL a, b, d, e (Readout.design) and c
  (row266_fact_fix.readout_evalc): (a) at the empty spec; (b) WRAPPED with the release base merged into the spec (set:
  REL + FACT; harness: HARNESS on the design and known-answer readouts only), and FACTS and DV2 wrapped likewise. head/
  runs only the empty spec, so the wrapper merges the base inside the job, identically on both trees.

PASS RULE (fixed here, before any run). Tolerances: stabilities are float32 in the world, so ">=" is checked as
x >= y x (1 - 1e-6) and "<" strictly.
  P1 NULL, seed 0: every P1 readout's digest identical on head/ and edit/, (a) and (b). If not: "P1 FAIL"; nothing else
     is read.
  P2 THE ORDER (edit/, rels).
     P2.0 preconditions, every one before P2 is read:
          R0  FACTS rel on edit/ reproduces part 4's kept relg FACTS records (out/row266-fact-growth/records/
              facts-c2-d180/edit/relg/) exactly, seeds 0-3: every RK arm's ratio, ret0 and ret7; the ST d2.0 training and
              retention at 0, 1, 2, 7 days; P9, SP1f and LDf.
          NULL the ST arm run twice is identical, every seed and spec.
          F1  the instrument sees the defect: on rel (FACT_FIX_SHOWN off), every seed 0-3, (i) the ST arm's failed cells
              sit below their one-study counterfactual by more than 1 day at the mean, (ii) the PT arm's failed cells
              sit below the S arm's same cells, and (iii) RULE reports a ">= one study" violation at S 0.
          F2  the instrument sees an inversion: RULE at FACT_FIX 0 reports at least one failure shown the answer at or
              above the success (row 266's inversion), and the module is restored.
          If one fails: "P2 NOT READ" with the precondition.
     P2a NEW FACT, every seed 0-3: RULE at S 0, every p: failure shown >= one study and < success; PT: every failed
         cell's stability >= the S arm's same cell, and its 7-day recall >= the S arm's (to 1e-12); every successful PT
         cell (if any) above the first-study stability.
     P2b STUDIED FACT, every seed 0-3: RULE at every S > 0 and p: failure shown >= one study and < success; ST arm
         (difficulty 2.0 and 3.0): every failed cell's stability >= its one-study counterfactual and < its success
         counterfactual; mean stability and mean 7-day recall after a failure < after a success.
     P2c TESTING EFFECT: P9_testing d (DV2 rels, seeds 0-9, mean) > 0 and in its band [.20, .90], and
         P9_recall_tested > P9_recall_restudied (Roediger & Karpicke's direction).
     P2d PART 4's RATIOS (FACTS rels, seeds 0-3, mean): ST, SS, SSST, STTT and SSSS each inside part 4's band
         (row266_fact_growth.BANDS: RK 2006 +-.15 within [.40, .95]) and each of part 4's five directions
         (row266_fact_growth.DIRECTIONS) holding.
     P2e ROW 266 (its rule, unchanged; FACTS rels seeds 0-3): the ST-with-feedback difficulty-2.0 verdict
         (row266_fact_fix._verdict) is "IN BAND"; no failure above its success counterfactual; latent SD at 1 day in
         row 266's band [.0428, .1044].
  P3 NO HARM ON THE RELEASE BASE (paired seeds).
     P3a TARGETS: every targets.yaml entry with role tuned or held-out and a band, DV2 rel against rels, seeds 0-9,
         row 262's verdict code (row266_fact_fix._p3a): IN->OUT, or computable->NOT COMPUTABLE, is a harm (EDGE
         reported, still a harm); OUT->IN reported.
     P3b KNOWN ANSWERS: relH against relsH (clone_lab.ka_compare): any verdict change is a harm.
  REPORTED, NOT CRITERIA: the stabilities after a failure shown the answer, after one study and after a success, for a
     new fact (RULE at S 0 and p .9, and the PT/S arms) and a studied fact (the ST arm's means), rel and rels; P9 d with
     its SE and both levels; the five ratios; SP1f_best_gap, SP1f_means, LDf_low, LDf_high (rel and rels; their sources
     are not re-read here, so no direction is called right or wrong); every DV2 stat that moves by 3 rel SDs; B1-B9's
     g, sign and verdict; the count of PT successes.
  DECISION (strings fixed here):
     "VALID CANDIDATE (P1, P2, P3 pass)";
     "CANDIDATE WITH HARM: " + each P3 harm, when P1 and P2 pass and P3 has a harm;
     "NOT A CANDIDATE: " + each failed criterion, when P1 fails, P2 is not read or any P2 criterion fails.

Reads no corpus. Scratch: R266S_SCRATCH (the lab; delete it after collation). Aggregates: out/row266-fact-shown/.
    R266S_SCRATCH=<dir> python3 diag/row266_fact_shown.py run      # P1, P2, P3, report
    R266S_SCRATCH=<dir> python3 diag/row266_fact_shown.py report
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import types
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
for _p in (WM, HERE):  # parent side only: a job already has its trees on the path, and inserting here would put
    if str(_p) not in sys.path:  # edit/ ahead of head/ in a head/ job
        sys.path.append(str(_p))
import release_base  # noqa: E402

OUT = WM / "out" / "row266-fact-shown"
P4 = WM / "out" / "row266-fact-growth" / "records"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
FACT_SEEDS = (0, 1, 2, 3)
DV2_SEEDS = tuple(range(10))
SIM_MODULES = ("world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py")
DESIGNS = ("a-spaced-retrieval", "b-worked-examples-fading", "c-third-grade-leaderboard", "d-catalogue-adult-italian",
           "e-single-pack-retrieval")
FACT = {"FACT_FIX": 1, "FACT_FIX_GROWTH": 1}  # release_base.REL does not carry them
for _k, _v in FACT.items():
    assert release_base.REL.get(_k, _v) == _v, f"release_base.REL carries {_k}={release_base.REL[_k]}"
REL = {**release_base.REL, **FACT}
HARNESS = dict(release_base.HARNESS)
SHOWN = {"FACT_FIX_SHOWN": 1}
GRID_S = (0.0, 0.25, 0.5, 1.0, 2.0, 3.375, 6.75, 10.0, 14.5, 30.0, 60.0, 120.0)
GRID_P = (0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99)
TOL = 1e-6


def _ge(x, y):
    return np.asarray(x) >= np.asarray(y) * (1 - TOL)


# ------------------------------------------------------------------------------------------------ readouts (job side)
def readout_wrapped(root, spec, seed, params):
    """Another readout with the release base merged into the spec (P1b): params['set'] always, params['harness'] on
    the readout kinds that take a harness flag."""
    import __main__
    merged = {**spec, "set": {**spec.get("set", {}), **params["set"]}}
    if params.get("harness"):
        merged["harness"] = {**spec.get("harness", {}), **params["harness"]}
    return __main__.READOUTS[params["inner_kind"]](root, merged, seed, params["inner"])


def _eff(W):
    return (W.FACT_G_S_STUDY, W.FACT_G_STAB, W.FACT_G_STUDY_FRAC) if W.FACT_FIX_GROWTH else \
        (W.FACT_S_STUDY, W.G_STAB, W.STUDY_FRAC)


def _grow(W, S, p, G):
    return 1 + G * np.maximum(S, 1e-6) ** -W.S_EXP * (np.exp(W.R_EFF * (1 - p)) - 1)


def _rule(W):
    """RULE: fact_update_stability on a float32 stub over GRID_S x GRID_P: failure shown, one study, success."""
    S, p = (a.ravel() for a in np.meshgrid(np.array(GRID_S), np.array(GRID_P), indexing="ij"))
    n = len(S)

    def run(kind):
        w = types.SimpleNamespace(stab=S.astype(np.float32)[:, None].copy(), rev_day=np.zeros((n, 1), np.int32))
        idx, it = np.arange(n), np.zeros(n, int)
        if kind == "study":
            W.fact_update_stability(w, idx, it, None, np.zeros(n), 0, study=True)
        elif kind == "success":
            W.fact_update_stability(w, idx, it, np.ones(n, bool), p, 0)
        else:
            W.fact_update_stability(w, idx, it, np.zeros(n, bool), p, 0, feedback=True)
        return w.stab[:, 0].astype(float)
    f, st, su = run("fail"), run("study"), run("success")
    ge, lt, new = _ge(f, st), f < su, S == 0
    tab = {f"S{s:g}": {f"p{p[k]:g}": [float(f[k]), float(st[k]), float(su[k])] for k in range(n)
                       if S[k] == s and p[k] in (0.5, 0.9)} for s in (0.0, 6.75, 14.5)}
    return {"new_ge_study": bool(ge[new].all()), "new_lt_success": bool(lt[new].all()),
            "studied_ge_study": bool(ge[~new].all()), "studied_lt_success": bool(lt[~new].all()),
            "n_ge_violations": int((~ge).sum()), "n_lt_violations": int((~lt).sum()),
            "fail_study_success": tab}


def _rule_fact_fix0(W):
    names = [k for k in ("FACT_FIX", "FACT_FIX_GROWTH", "FACT_FIX_SHOWN") if hasattr(W, k)]
    old = {k: getattr(W, k) for k in names}
    try:
        for k in names:
            setattr(W, k, 0)
        return _rule(W)
    finally:
        for k, v in old.items():
            setattr(W, k, v)
        assert all(getattr(W, k) == v for k, v in old.items())


def _st_order(W, r):
    """Per failed cell of row 266's ST arm: stability against its one-study and success counterfactuals."""
    s1, G, sf = _eff(W)
    y, s_pre, p, stab = r["y"], r["s_pre"], r["p"], r["stab"]
    study_cf = np.where(s_pre > 0, s_pre * (1 + sf * (_grow(W, s_pre, 0.0, G) - 1)), s1)
    s0_win = s1 * _grow(W, s1, p, G) if getattr(W, "FACT_FIX_SHOWN", 0) else W.S0
    succ_cf = np.where(s_pre > 0, s_pre * _grow(W, s_pre, p, G), s0_win)
    f = ~y
    p7 = r["recall_p"](r["cal0"] + 7)
    return {"n_fail": int(f.sum()), "fail_ge_study_all": bool(_ge(stab[f], study_cf[f]).all()),
            "fail_lt_success_all": bool((stab[f] < succ_cf[f]).all()),
            "stab_fail": float(stab[f].mean()), "stab_study_cf": float(study_cf[f].mean()),
            "stab_success_cf_of_failed": float(succ_cf[f].mean()), "stab_success": float(stab[y].mean()),
            "ret7_fail": float(p7[f].mean()), "ret7_success": float(p7[y].mean()),
            "mean_fail_minus_study": float((stab[f] - study_cf[f]).mean()),
            "max_excess_over_success_cf": float((stab[f] - succ_cf[f]).max())}


def _new_arm(W, P, w, kind, diff_mean=2.0):
    """PT: 20 fresh facts, one retrieval with the answer shown and no study before it; S: one study instead."""
    import row266_fact_growth as G
    b = W.branch(w)
    every, items, diff, recall_p = P._facts(b, W.comp(W.TYPING, G.COMP_Q), diff_mean, G.DIFF_SEED)
    if not ((b.stab[every, items] == 0).all() and (b.last_seen[every, items] < 0).all()):
        raise SystemExit("NOT FRESH: NOT READ")
    cal0 = W.calendar(b.day)
    y = None
    if kind == "PT":
        p = recall_p(cal0)
        y = b.rng.random(len(p)) < p
        W.fact_update_stability(b, every, items, y, p, cal0, feedback=True)
    else:
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
    b.last_seen[every, items] = cal0
    return {"y": y, "stab": b.stab[every, items].astype(float), "ret7": recall_p(cal0 + 7)}


def _new_order(W, P, w):
    s1 = _eff(W)[0]
    pt, s = _new_arm(W, P, w, "PT"), _new_arm(W, P, w, "S")
    f = ~pt["y"]
    return {"n_fail": int(f.sum()), "n_success": int(pt["y"].sum()),
            "fail_ge_study_all": bool(_ge(pt["stab"][f], s["stab"][f]).all()),
            "ret7_fail_ge_study_all": bool((pt["ret7"][f] >= s["ret7"][f] - 1e-12).all()),
            "success_above_first_study_all": bool((pt["stab"][pt["y"]] > s1).all()),
            "stab_fail": float(pt["stab"][f].mean()), "stab_study": float(s["stab"][f].mean()),
            "stab_success": float(pt["stab"][pt["y"]].mean()) if pt["y"].any() else None,
            "ret7_fail": float(pt["ret7"][f].mean()), "ret7_study": float(s["ret7"][f].mean()),
            "mean_fail_minus_study": float((pt["stab"][f] - s["stab"][f]).mean())}


def readout_facts(root, spec, seed, params):
    """FACTS (docstring): ST with its order, PT/S, RULE (and at FACT_FIX 0), RK, NULL, P9, SP1f, LDf."""
    import row266_fact_fix as F
    import row266_fact_growth as G
    os.environ["OVERRIDE"] = ",".join(F._c2() + [f"{k}={v}" for k, v in spec.get("set", {}).items()])
    import world as W
    import patterns as P
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    assert W.N_LEARNERS == int(params["n"]) and not hasattr(W, "WD_CLOCK")
    w = W.build(seed)
    while w.day < int(params["day"]):
        W.school_day(w)
    rec = {"seed": seed, "fact_fix": int(W.FACT_FIX), "growth": int(W.FACT_FIX_GROWTH),
           "shown": int(getattr(W, "FACT_FIX_SHOWN", 0)), "eff": list(_eff(W)), "st": {}}
    rec["rule"] = _rule(W)
    rec["rule_fact_fix0"] = _rule_fact_fix0(W)
    a1, a2 = F._arm(W, P, w, 2.0, "ST"), F._arm(W, P, w, 2.0, "ST")
    rec["null_identical"] = bool(all(np.array_equal(a1["ret"][t], a2["ret"][t]) for t in F.TIMES)
                                 and np.array_equal(a1["train"], a2["train"]))
    del a2
    for dm in F.DIFFS:
        r = a1 if dm == 2.0 else F._arm(W, P, w, dm, "ST")
        sm = F._summ(r)
        sm["order"] = _st_order(W, r)
        rec["st"][f"d{dm}"] = sm
        del r
    del a1
    rec["new"] = _new_order(W, P, w)
    rec["rk"] = G._rk_all(W, P, w)
    rec["p9"] = {k: float(v) for k, v in P.p9_testing(w).items()}
    rec["sp1f"] = P.sp1f_spacing(w)
    rec["ldf"] = P.ldf_practice(w)
    return {"stats": rec, "digest": hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()}


# ------------------------------------------------------------------------------------------------ lab (parent side)
def _first_build_commit():
    log = subprocess.check_output(["git", "log", "--format=%H", "-S", "FACT_FIX_SHOWN", "--", "world.py"], cwd=WM,
                                  text=True).split()
    assert log, "the build is not committed"
    return log[-1] + "^"


def _lab():
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("R266S_SCRATCH")
    assert scr, "set R266S_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze_applied(base=_first_build_commit(), extra_files=[
            f"{WMREL}/diag/{f}" for f in ("row266_fact_shown.py", "row266_fact_growth.py", "row266_fact_fix.py",
                                          "row250_elim_correct.py")] + [f"{WMREL}/checks.py", f"{WMREL}/release_base.py"])
    for name, spec in (("rel", {"set": dict(REL)}), ("rels", {"set": {**REL, **SHOWN}}),
                       ("relH", {"set": dict(REL), "harness": dict(HARNESS)}),
                       ("relsH", {"set": {**REL, **SHOWN}, "harness": dict(HARNESS)})):
        lab.add_spec(name, spec)
    P1R = {"MAIN": Readout.custom("row250_elim_correct:readout_main", {"n": 1500}, name="main-c2-n1500"),
           "TGT": Readout.targets(1500), "KA": Readout.ka(),
           "WORLD": Readout.custom("row266_fact_fix:readout_world", {"days": 60}, name="world-c2-d60")}
    for d in DESIGNS:
        P1R[f"EVAL:{d}"] = Readout.design(d) if d != "c-third-grade-leaderboard" else Readout.custom(
            "row266_fact_fix:readout_evalc", {"design": d, "n": 400}, name=f"evalc-{d}-n400")
    R = {"FACTS": Readout.custom("row266_fact_shown:readout_facts", {"n": 1500, "day": 180}, name="facts-c2-d180"),
         "DV2": Readout.custom("row266_fact_growth:readout_main_ov", {}, name="main-ov")}
    WR = {}
    for k, r in {**P1R, **R}.items():
        WR[k] = Readout.custom("row266_fact_shown:readout_wrapped",
                               {"inner_kind": r.kind, "inner": r.params, "set": dict(REL),
                                "harness": dict(HARNESS) if r.kind in ("design", "ka") else {}}, name=f"rel-{r.name}")
    return lab, P1R, WR, R


def _jobs(lab, rd, tree, spec, seeds):
    return [lab.job(rd, tree, spec, s, pythonpath=[lab.dir / "edit" / WMREL / "diag", lab.dir / "edit" / WMREL])
            for s in seeds]


def _p1(lab, P1R, WR):
    out = {}
    for tag, RR in (("a_empty", P1R), ("b_release_base", WR)):
        for name, rd in RR.items():
            h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
            out[f"{tag}:{name}"] = {"head": h[0]["digest"] if h else None, "edit": e[0]["digest"] if e else None,
                                    "identical": bool(h and e and h[0]["digest"] == e[0]["digest"])}
    return out


def _dv2_base_check(lab, R):
    """Part 4's kept relg DV2 records as the rel side: settings, simulator fingerprint, seed-0 equality."""
    m = json.loads((P4 / "lab.json").read_text())
    out = {"kept": str(P4.relative_to(WM)), "spec": m["specs"]["relg"]}
    release_base.assert_settings(m["specs"]["relg"]["set"], "part 4 relg")
    out["settings_equal_rel"] = m["specs"]["relg"]["set"] == REL
    head = {f: hashlib.sha256((lab.dir / "head" / WMREL / f).read_bytes()).hexdigest() for f in SIM_MODULES}
    kept = {f: m["hashes"]["edit"].get(f"{WMREL}/{f}") for f in SIM_MODULES}
    out["fingerprint_matches"] = all(head[f] == kept[f] for f in SIM_MODULES)
    e0 = lab.load(R["DV2"], "edit", "rel", [0], strict=True)
    k0 = json.loads((P4 / "main-ov" / "edit" / "relg" / "seed0.json").read_text())
    out["seed0_equal"] = bool(e0 and json.dumps(e0[0]["stats"], sort_keys=True) == json.dumps(k0["stats"], sort_keys=True))
    out["ok"] = bool(out["settings_equal_rel"] and out["fingerprint_matches"] and out["seed0_equal"])
    return out


def run():
    lab, P1R, WR, R = _lab()
    W3 = dict(workers=3, nice=15)
    print(lab.run([j for RR in (P1R, WR) for rd in RR.values() for t in ("head", "edit")
                   for j in _jobs(lab, rd, t, "base", [0])], **W3), flush=True)
    p1 = _p1(lab, P1R, WR)
    print("P1", {k: v["identical"] for k, v in p1.items()}, flush=True)
    if not all(v["identical"] for v in p1.values()):
        return report()
    print(lab.run([j for sp in ("rel", "rels") for j in _jobs(lab, R["FACTS"], "edit", sp, FACT_SEEDS)]
                  + _jobs(lab, R["DV2"], "edit", "rel", [0]) + _jobs(lab, R["DV2"], "edit", "rels", DV2_SEEDS), **W3),
          flush=True)
    if not _dv2_base_check(lab, R)["ok"]:
        print(lab.run(_jobs(lab, R["DV2"], "edit", "rel", DV2_SEEDS), **W3), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    from lab.clone_lab import ka_compare
    kh, ke = (lab.known_answers(sp, "edit", **W3) for sp in ("relH", "relsH"))
    ka = ka_compare(kh, ke)
    (OUT / "ka.json").write_text(json.dumps({"compare": ka}, indent=1, default=float) + "\n")
    return report()


# ------------------------------------------------------------------------------------------------ report
def _ms(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / np.sqrt(len(v))), "per_seed": v.tolist()}


def _p2(lab, R):
    import row266_fact_fix as F
    import row266_fact_growth as G
    ld = {sp: [r["stats"] for r in lab.load(R["FACTS"], "edit", sp, FACT_SEEDS, strict=True)] for sp in ("rel", "rels")}
    assert all(len(v) == len(FACT_SEEDS) for v in ld.values()), "FACTS records missing"
    kept = [json.loads((P4 / "facts-c2-d180" / "edit" / "relg" / f"seed{s}.json").read_text())["stats"]
            for s in FACT_SEEDS]
    r0 = []
    for r, k in zip(ld["rel"], kept):
        ok = all(r["rk"][a][f] == k["rk"][a][f] for a in k["rk"] for f in ("ratio", "ret0", "ret7"))
        ok &= r["st"]["d2.0"]["train"] == k["st"]["d2.0"]["train"]
        ok &= all(r["st"]["d2.0"]["ret"][t] == k["st"]["d2.0"]["ret"][t] for t in ("0", "1", "2", "7"))
        ok &= r["p9"] == k["p9"] and r["sp1f"] == k["sp1f"] and r["ldf"] == k["ldf"]
        r0.append(bool(ok))
    nulls = [r["null_identical"] for v in ld.values() for r in v]
    f1 = [bool(r["st"]["d2.0"]["order"]["mean_fail_minus_study"] < -1.0 and not r["new"]["fail_ge_study_all"]
               and not r["rule"]["new_ge_study"]) for r in ld["rel"]]
    f2 = [bool(r["rule_fact_fix0"]["n_lt_violations"] > 0) for v in ld.values() for r in v]
    pre = {"R0_reproduces_part4_relg": r0, "null_identical": nulls, "F1_defect_seen_on_rel": f1,
           "F2_inversion_seen_at_fact_fix0": f2}
    pre["ok"] = all(all(v) for v in pre.values())
    S = ld["rels"]
    p2a = {"rule_new": [r["rule"]["new_ge_study"] and r["rule"]["new_lt_success"] for r in S],
           "pt": [r["new"]["fail_ge_study_all"] and r["new"]["ret7_fail_ge_study_all"]
                  and r["new"]["success_above_first_study_all"] for r in S]}
    p2a["pass"] = all(p2a["rule_new"]) and all(p2a["pt"])
    p2b = {"rule_studied": [r["rule"]["studied_ge_study"] and r["rule"]["studied_lt_success"] for r in S],
           "st": [all(o["fail_ge_study_all"] and o["fail_lt_success_all"] and o["stab_fail"] < o["stab_success"]
                      and o["ret7_fail"] < o["ret7_success"] for o in (r["st"][d]["order"] for d in r["st"]))
                  for r in S]}
    p2b["pass"] = all(p2b["rule_studied"]) and all(p2b["st"])
    rk = {sp: {k: _ms([r["rk"][k]["ratio"] for r in v]) for k in v[0]["rk"]} for sp, v in ld.items()}
    for sp in rk:
        rk[sp]["P9T"] = rk[sp]["STTT"]
    p2d = {"bands": {k: {"rels": rk["rels"][k]["mean"], "rel": rk["rel"][k]["mean"], "band": list(G.BANDS[k]),
                         "in": G.BANDS[k][0] <= rk["rels"][k]["mean"] <= G.BANDS[k][1]}
                     for k in ("ST", "SS", "SSST", "STTT", "SSSS")},
           "directions": {f"{a}>{b}": {"diff": rk["rels"][a]["mean"] - rk["rels"][b]["mean"],
                                       "holds": rk["rels"][a]["mean"] > rk["rels"][b]["mean"]}
                          for a, b in G.DIRECTIONS}}
    p2d["pass"] = all(v["in"] for v in p2d["bands"].values()) and all(v["holds"] for v in p2d["directions"].values())
    st = {}
    for sp, v in ld.items():
        for d in v[0]["st"]:
            tr = _ms([r["st"][d]["train"] for r in v])
            ra = {t: _ms([r["st"][d]["ratio"][t] for r in v]) for t in ("1", "2", "7")}
            st[f"{sp}:{d}"] = {"train": tr, "ratio": ra,
                               "verdict": F._verdict(tr["mean"], ra["1"]["mean"], ra["7"]["mean"]),
                               "latent_sd_1d": _ms([r["st"][d]["latent_sd"]["1"] for r in v]),
                               "order": [r["st"][d]["order"] for r in v]}
    s2 = st["rels:d2.0"]
    p2e = {"verdict": s2["verdict"], "train": s2["train"]["mean"], "r1": s2["ratio"]["1"]["mean"],
           "r7": s2["ratio"]["7"]["mean"],
           "not_inverted": all(o["max_excess_over_success_cf"] <= 1e-9 for o in s2["order"]),
           "latent_sd_1d": s2["latent_sd_1d"]["mean"], "sd_band": list(F.SD_BAND)}
    p2e["pass"] = bool(p2e["verdict"] == "IN BAND" and p2e["not_inverted"]
                       and F.SD_BAND[0] <= p2e["latent_sd_1d"] <= F.SD_BAND[1])
    stab = {}
    for sp, v in ld.items():
        nf = {k: _ms([r["new"][k] for r in v])["mean"] for k in ("stab_fail", "stab_study", "ret7_fail", "ret7_study")}
        nf.update({"n_success": [r["new"]["n_success"] for r in v],
                   "stab_success": [r["new"]["stab_success"] for r in v],
                   "rule_S0_p0.9_fail_study_success": v[0]["rule"]["fail_study_success"]["S0"]["p0.9"]})
        sf = {k: _ms([r["st"]["d2.0"]["order"][k] for r in v])["mean"]
              for k in ("stab_fail", "stab_study_cf", "stab_success", "stab_success_cf_of_failed", "ret7_fail",
                        "ret7_success")}
        sf["rule_S6.75_p0.9_fail_study_success"] = v[0]["rule"]["fail_study_success"]["S6.75"]["p0.9"]
        stab[sp] = {"new_fact": nf, "studied_fact_ST_d2.0": sf}
    other = {sp: {"p9": {k: _ms([r["p9"][k] for r in v]) for k in v[0]["p9"]},
                  "sp1f_best_gap": [r["sp1f"]["SP1f_best_gap"] for r in v],
                  "sp1f_means": [_ms([r["sp1f"]["SP1f_means"][i] for r in v])["mean"] for i in range(5)],
                  "ldf": {k: _ms([r["ldf"][k] for r in v]) for k in v[0]["ldf"]}} for sp, v in ld.items()}
    return {"pre": pre, "P2a": p2a, "P2b": p2b, "P2d": p2d, "P2e": p2e, "stabilities": stab, "rk": rk, "st": st,
            "facts_other": other, "rule": {sp: v[0]["rule"] for sp, v in ld.items()},
            "rule_fact_fix0": ld["rel"][0]["rule_fact_fix0"]}


def report():
    lab, P1R, WR, R = _lab()
    import row266_fact_fix as F
    res = {"design": "diag/row266_fact_shown.py docstring (pass rule committed alone before the build and any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "base_commit": lab.meta.get("base"),
           "release_base": {"REL_from_release_base": release_base.REL, "FACT_added": FACT, "HARNESS": HARNESS}}
    fails, harms = [], []
    res["P1"] = _p1(lab, P1R, WR)
    if not all(v["identical"] for v in res["P1"].values()):
        fails.append("P1 FAIL: " + ", ".join(k for k, v in res["P1"].items() if not v["identical"]))
    else:
        p2 = _p2(lab, R)
        res["P2"] = p2
        chk = _dv2_base_check(lab, R)
        if chk["ok"]:
            B = {s: json.loads((P4 / "main-ov" / "edit" / "relg" / f"seed{s}.json").read_text())["stats"]
                 for s in DV2_SEEDS}
            chk["source"] = "part 4's kept relg records"
        else:
            B = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "rel", DV2_SEEDS, strict=True)}
            chk["source"] = "rel run here on edit/"
        A = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "rels", DV2_SEEDS, strict=True)}
        assert set(B) == set(A) == set(DV2_SEEDS), "DV2 runs missing"
        keys = ("P9_testing", "P9_recall_tested", "P9_recall_restudied", "SP1f_best_gap", "LDf_low", "LDf_high")
        dv = {k: {"rel": _ms([B[s][k] for s in DV2_SEEDS]), "rels": _ms([A[s][k] for s in DV2_SEEDS])}
              for k in keys if k in A[0]}
        d = dv["P9_testing"]["rels"]["mean"]
        p2c = {"d": d, "se": dv["P9_testing"]["rels"]["se"], "band": [0.20, 0.90],
               "tested_gt_restudied": dv["P9_recall_tested"]["rels"]["mean"] > dv["P9_recall_restudied"]["rels"]["mean"]}
        p2c["pass"] = bool(d > 0 and 0.20 <= d <= 0.90 and p2c["tested_gt_restudied"])
        res["P2"]["P2c"] = p2c
        res["P2"]["dv2_fact_stats"] = dv
        if not p2["pre"]["ok"]:
            fails.append("P2 NOT READ (precondition: " + ", ".join(k for k, v in p2["pre"].items()
                                                                   if k != "ok" and not all(v)) + ")")
        else:
            for c in ("P2a", "P2b", "P2c", "P2d", "P2e"):
                if not res["P2"][c]["pass"]:
                    fails.append(f"{c} FAIL")
        p3a = F._p3a(B, A)
        res["P3"] = {"base_check": chk, "P3a": p3a}
        if p3a["harms"]:
            harms.append("P3a: " + ", ".join(p3a["harms"]))
        kaf = OUT / "ka.json"
        if kaf.exists():
            ka = json.loads(kaf.read_text())["compare"]
            res["P3"]["P3b"] = {"verdicts_changed": ka["verdicts_changed"], "identical": ka["identical"],
                                "rows": ka["rows"]}
            if ka["verdicts_changed"]:
                harms.append("P3b: known-answer verdict changed: " + ", ".join(ka["verdicts_changed"]))
        else:
            fails.append("P3b NOT RUN")
    if fails:
        res["decision"] = "NOT A CANDIDATE: " + "; ".join(fails + harms)
    elif harms:
        res["decision"] = "CANDIDATE WITH HARM: " + "; ".join(harms)
    else:
        res["decision"] = "VALID CANDIDATE (P1, P2, P3 pass)"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"])
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
