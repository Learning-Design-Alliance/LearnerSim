"""
Fix-queue row 267 (22 Nov 2026; decision): does one practice session carry too little to a delayed check, and is
that one cause shared by SA1 (split attention) and B1 (the testing effect)? A SCREEN, NOT A FIX: no default changes,
nothing is adopted, nothing is fitted. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the read rule; it
is committed alone (with its two scratch variables under not_data in data/data-sources.json) before any build and
before any run of this script.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped; at this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1;
HARNESS = evaluate.R58_DESIGN_FIX True). Every job asserts the imported world carries REL after its spec is applied and
again after its warm-up (release_base.assert_module); a lever (below) then changes its own keys only, and the job's
last assertion is REL on every key the lever does not name.

WHY. Row 245 (diag/row245_split_attention.py, out/row245-split-attention/, diag/README.md "Row 245"): one
worked-example session turns a practice-accuracy gap of g .75-.90 into a 10-day gap of only g .23-.28 (Mwangi &
Sweller 1998 Exp 2: acquisition d .97, delayed d 1.35); SA1's ceiling, with the split arm keeping none of its practice
gain, is g +.119. B1 (row 52) reads g +.246 against Rowland 2014's .69 (row 102 holds that gap). The question:
is there one shared cause, that one session's gain carries too little to a check 7-10 days later, and where is it lost?

WHAT THE CODE SAYS (read 22 Nov at this commit; line numbers are this commit's). The path from one session to a delayed
check, and each place the gain can shrink:
  S1 GAIN PER EVENT. attempt(): gain = G_PRACTICE x rate x effort sigmoid x exp(-GAMMA_L x overload) x retrieval bonus
     (world.py:2516); an assisted (worked-example) short attempt's gain is halved, 0.5, a literal (world.py:2527; no
     constants.yaml entry; judgement); x headroom (1 - theta/L) (world.py:2530; structural). G_PRACTICE .04 is
     judgement (constants.yaml: "no source for the number"). Restudy: RESTUDY_LEARN (or FAIL_LEARN) x G_PRACTICE x
     ROLE_GAIN_FAIL x headroom (world.py:3480). The lesson both arms share: G_LESSON .35, judgement
     (workarounds.py:192). Gain size is not a carry loss, but it bounds what any carry can deliver.
  S2 THE LABILE STORE (G9 F1 with Vbc and row 102). Every gain enters G (labile; world.py:3702) and theta holds
     G x ret; ret = exp(-t / (G9_T1 (1 + ss))) (world.py:3788). Storage ss += wt x (AR on a recalled success, else AS)
     x (1 - R) (world.py:3795): G9_T1 3.487 days sourced (a rule from Roediger & Karpicke 2006 Exp 2); G9_R102_AR
     159.6 and G9_R102_AS .5 FITTED on spent seeds (row 102; constants.yaml: "none: a calibration"); only the first
     G9_F1_SESS 4 events per learner, component and day add storage (world.py:3817; structural); R is read on the
     trace, G9_F1_RBAR .75 x ret, 0 before a first event (world.py:3810; RBAR sourced). A fall stops at theta0
     (world.py:3685). So a gain stored by a recalled success (ss about 40 or more) keeps for months; one stored by
     study or failure (ss about 1) loses most of itself in a week.
  S3 ONE-STORE FORGETTING. decay_to() then decays theta above the floor max(theta0, FLOOR_FRAC .5 x peak) by
     (1 + t_prev/h) / (1 + t_now/h) (world.py:1909-1915), h = w.half, which the lesson sets to KC_HALF 195 x
     exp(BETA_LAMBDA (A - ENC_MID)) (workarounds.py:201; KC_HALF fitted, BETA_LAMBDA and FLOOR_FRAC judgement). It runs
     after G9's decay in the same call (world.py:1900-1901, then 1909), so a gain is forgotten under both rules (a
     structural double count; at h about 195 days it takes about 5% in 10 days).
  S4 BETWEEN THE SESSION AND THE CHECK. evaluate.run_arm reads the immediate check on a branch at the session's end
     (evaluate.py:181) and a delayed check after decay_to(c, cal_end + lag) on a branch (evaluate.py:184): no school
     day, no curriculum, no other event. S2 and S3 are the whole carry path; NO_DECAY 1 stops both (world.py:1895).
  S5 THE CHECK'S READING (workarounds.py:99-125): ability(theta) = 1.6 ln(theta / .6) (world.py:2087) minus the item's
     difficulty, + ZETA tau, IDIO_SD .35 noise per item, OCC_SD .32 per learner and day (sourced), 40 items. A
     translation, not a loss of gain; no switch. Read as the ratio of check g to ability g and as the check's split-half
     reliability (reported; decides nothing).
  S6 SPACING CREDIT (space(), world.py:1711): h grows only on a new day's first retrieval (gap >= 1), so a one-day
     session changes no half-life. No lever.
  Not on the path: the FACT_FIX switches act in the fact engine only (fact_recall_p, fact_update_stability; world.py
  :2212-2250); B1 and SA1 run on the component (skill) engine.

A DIRECTION THE SCREEN MUST RESPECT. B1 is made DURING the delay: both arms share the lesson, restudy's events store
little (AS) and retrieval's successes store much (AR), so B1 = how much more restudy forgets. Switching forgetting off
should therefore move B1 TOWARD 0 (the wrong way), while it can only raise SA1 if SA1's arms differ in storage. A
forgetting lever can move both in the published direction only if it acts unequally on the arms. This is stated before
any run so that a "carry" answer is not read off an unsigned change.

THE READOUT `carry` (this file; one design per job; the lever, if any, set after the warm-up). Levels as the battery:
  B1 job: N 400, known_answers.SPECS["B1"] compiled (lever compile.PRESENTATION_LEVER off, as the KA readout), one warm
     world W.build(seed) to the start, E.group_masks(W, w, "all") called as ka_component_battery does; arms retrieval,
     restudy and LESSON-ONLY (the retrieval arm with its practice op removed), each on a branch via evaluate.run_arm.
     Checks immediate, delayed_2, delayed_7. Targets maths 5 and 6.
  SA1 job: N 1000, row 245's SA1 design (row245_split_attention.sa1_spec, imported), compile.PRESENTATION_LEVER on, one
     warm world; arms integrated, split, LESSON-ONLY at SA_C 0 (rel), then world SA_C set to 6 and integrated and split
     again (SA1 at row 245's (b) selected point; that point is a development fit, NOT adopted; it is the primary SA1
     reading because at rel the split arm costs nothing to carry: SA1 g +.014). Checks immediate, delayed_7,
     delayed_10.
  During each arm the check function (workarounds.test_score_items, as evaluate calls it) is wrapped to capture, per
  learner, theta on the targets at every check and at the arm's start (pre), and the labile part G x ret; and the
  check's per-item responses, from an identical branch copy (the same draws; asserted equal to the score), for its
  split-half (odd/even items, Spearman-Brown) reliability. Stored per seed and arm: [mean, var] of each check score, of
  A = mean over targets of ability(theta) at pre, end and each delay, of practice accuracy; mean labile part; the
  reliabilities; the run_arm output's digest. Aggregates only.

THE QUANTITIES (per seed, then mean and seed SE; contrasts x minus y: B1 retrieval - restudy at delayed_7; SA1
integrated - split at delayed_10; g = D / sqrt((var_x + var_y) / 2), the battery's rule):
  g_check(end), g_check(del)      the contrast on the immediate and the registered delayed check;
  dA_end, dA_del, g_A             the contrast in ability units, and as g on A;
  C = dA_del / dA_end             the CONTRAST CARRY (per seed; also as the ratio of the seed means);
  c(arm) = (A_del(arm) - A_del(L)) / (A_end(arm) - A_end(L))   PRACTICE CARRY, L = lesson-only;
  s(arm) = g of (arm - lesson-only) on the delayed check       SESSION SIZE: what a whole practice session moves it;
  t = g_check(del) / g_A(del)     the check's translation; rel_split the delayed check's reliability (reported).

THE LEVERS (each alone, on top of REL; set after the warm-up and before the first arm, so each acts from the session
on and the warm worlds are REL's):
  NOFORGET  NO_DECAY 1 (existing switch): S2's and S3's decay both off (world.py:1895).
  G9HOLD    R267_G9_HOLD 1 (clone-only patch, default 0 = HEAD): decay_to skips _g9_decay (S2's decay off, S3 kept).
  OSHOLD    R267_OS_HOLD 1 (clone-only patch, default 0 = HEAD): decay_to skips the one-store step on theta (S3 off,
            S2 kept; familiarity still decays).
  NOCAP     G9_F1_SESS 0 (existing): every event adds storage (S2's per-day cap off).
  NORTRACE  G9_F1_RTRACE False (existing): R is the attempt's p, not the trace (S2's trace reading off).
  NOHALF    R55_WE 1 (existing): an assisted attempt's gain is halved only on an automated component (S1's halving
            off for SA1's novice targets; B1 has no assisted attempt, so B1 is unchanged by construction: checked).
  PROBE GAINx2  G_PRACTICE .08 (existing constant; a scale, NOT a shrink point; reported beside the verdict, never its
            lever): how far a larger per-event gain moves both.
  The patch (diag/row267_carry.patch, applied to the clone's edit/ tree after diag/row245_split_cost.patch, which SA_C
  needs; both default off) touches decay_to and two constants only, nowhere near R56_POT.

DETECTION FLOOR (nothing is read unless all pass: "ROW 267: FLOOR FAIL: NOT READ (<which>)"; fixed only by a dated
amendment committed before results are read):
  N0  NULL: both patches inert while off. The readout with no lever on the patched edit/ equals it on an unpatched
      clone of the same commit (a second lab, frozen only), spec rel, seed 0, both designs, by record digest.
  N1  THE BASE: (a) B1 rel, seeds 0-9: retrieval's and restudy's [mean, var] of immediate, delayed_2, delayed_7 and
      practice_accuracy equal row 52's kept KA records (out/row52-component-testing/records/ka-n400/edit/rel/) to
      1e-12. (b) SA1 rel, seeds 0-9: integrated's and split's run_arm digests equal row 245's kept rel records
      (out/row245-split-attention/records/sa-n1000/edit/rel/), and the SA_C 6 arms equal its B6p0 records. Those
      records predate FACT_FIX_SHOWN in REL; it acts in the fact engine only, so they must still match.
  N2  THE LEVERS TAKE: NOFORGET: in every arm every learner's theta on the targets at each delayed check equals theta
      at the end (largest difference 0). G9HOLD: the labile part G x ret at each delay equals it at the end (0).
      Every lever's record digest differs from rel's on seed 0 in each design it can reach (NOHALF: SA1 only; its B1
      digest must EQUAL rel's).
  FP  THE PLANT IS SEEN: PCARRY (a readout hook): at every delayed check of arm y (restudy; split, both SA_C points),
      theta on the targets is set to pre + .5 (theta - pre) before the check is scored: arm y keeps half its whole
      session's gain at the delay. PCARRY minus rel, paired by seed: B1 g "+" at 3 SE and SA1 (SA_C 6) g "+" at 3 SE;
      each change at least 2 x rel's seed SE of g (clone_lab.plant_visible); and c(y) falls ("-" at 3 SE) in both.
  FI  THE INERT IS NOT: PINERT, the same cut applied to the scored world after the score is taken: every arm's run_arm
      digest equals rel's, seeds 0-2.
  RES 3 x the seed SE of g at rel is at most .10 for B1 (delayed_7) and for SA1 (SA_C 6, delayed_10).

THE VERDICT (strings fixed here). Per lever V (the six shrink points; seeds 0-9), paired by seed against rel:
dB1 = g_B1(V) - g_B1(rel), dSA1 = g_SA1(V) - g_SA1(rel) at SA_C 6; sign at 3 SE (seven readings at once). The
published direction is "+" for both (retrieval ahead; integrated ahead), and both base readings are below their
published sizes, so "+" is toward. V CLOSES a design when its change is "+" at 3 SE and |z| <= 1 at V, z =
(g - size) / sqrt(spread^2 + widening^2 + se_g^2): B1 against known_answers.PUBLISHED["B1"] (.69, Rowland 2014 Table 1
p. 13, CI half-width / 1.96, .25), SA1 against row245_split_attention.sizes()["SA1"] (.78, .30, .25; Ginns 2006 via
ontology/claims.yaml, not re-read here).
  "ROW 267: SHARED CAUSE: <V>"                          some V closes both (every such V named);
  "ROW 267: SEPARATE CAUSES: B1 <V>; SA1 <V'>"          none closes both; some V closes B1 and another closes SA1;
  "ROW 267: ONE CLOSED: <B1|SA1> by <V>"                only one design is closed by any lever;
  "ROW 267: NO LEVER CLOSES EITHER"                     otherwise.
  Each is followed by "; MOVE BOTH TOWARD: <V (dB1, SE; dSA1, SE), ...>" or "none", and by "; OPPOSED: <V: dB1 sign,
  dSA1 sign>" for each V moving one "+" and the other "-" at 3 SE, or "none". Beside it, never in it: PROBE GAINx2's
  dB1, dSA1 and z's, and every lever's dSA1 at rel (SA_C 0).
THE CARRY STRING (from rel alone; decides only itself):
  per design, "<design>: C <C> (SE <se>)" and its class: "LOST IN CARRY" (C + 3 SE < .5), "NOT LOST IN CARRY"
  (C - 3 SE > .8), "PARTLY LOST IN CARRY" otherwise; for B1 when dA_end is not "+" at 3 SE: "B1: MADE DURING THE DELAY
  (dA_end <x> (SE <se>)); practice carry retrieval <c>, restudy <c>". Then "SESSION SIZE: <s(arm) per arm>" and
  "CHECK: t <t>, reliability <r>".
THE ANSWER to the row's question (from the two above):
  "ANSWER: CARRY IS THE SHARED CAUSE"  the SHARED CAUSE lever is a forgetting lever (NOFORGET, G9HOLD, OSHOLD, NOCAP,
                                       NORTRACE);
  "ANSWER: NOT CARRY"                  no forgetting lever moves both toward at 3 SE, and SA1 (SA_C 6) is NOT LOST IN
                                       CARRY;
  "ANSWER: UNDECIDED"                  otherwise (with the reason).
CAVEAT on every string: development evidence on spent seeds; SA1 at SA_C 6 is row 245's grid point, not an adopted
constant; Ginns 2006 and Mwangi & Sweller 1998 not re-read in this session; a lever set from the session on is a
probe of the path, not a proposed default.

PRIORS (written before any run). B1: dA_end near 0 or negative ("MADE DURING THE DELAY"); restudy's practice carry
about .3-.6, retrieval's about .9-1. SA1 (SA_C 6): C above 1 (row 245: delayed g above immediate) -> NOT LOST IN CARRY.
NOFORGET and G9HOLD move B1 "-" (OPPOSED) and SA1 down a little; OSHOLD moves neither at 3 SE; NOCAP moves B1 "-";
NORTRACE unclear; NOHALF moves SA1 "+" and B1 not at all; GAINx2 moves both "+" but closes neither. SESSION SIZE: a
whole session moves the delayed check by g about .1-.3. Verdict "ROW 267: NO LEVER CLOSES EITHER; MOVE BOTH TOWARD:
none" and "ANSWER: NOT CARRY": the shortfall is the size of one session's gain against the learners' spread, not its
loss on the way to the check.

PLACEMENT (section 11; local; no bash cgroup memory limit is set
(memory.max unlimited), 15 GB, 4 cores shared with another study's 3 workers):
  | job | per unit (source) | peak memory | count | core-min |
  | B1, N 400 | about 35 s: row 52's KA job, 46 s for the warm world and B1-B8 (out/row52-component-testing/records/
  |   ka-n400/edit/rel/seed0.json) | about .4 GB | 10 readouts x 10 seeds (PINERT 3) + 1 null = 94 | about 55 |
  | SA1, N 1000 | about 60 s: row 245's sa job, about 50 s for 6 arms + SA1-R (out/row245-split-attention/records/
  |   sa-n1000/edit/rel/seed0.json) | about .8 GB | 94 | about 95 |
  About 2.5 core-hours; 3 workers at nice 15 beside the other study: about 1.5-2.5 hours wall. Device: this container.
  Launched detached, a tracked watcher beside it (restarted at its 2-hour limit); resumable (clone_lab keeps records).

AMENDMENT 1 (22 Nov 2026, with the build, before any job ran). N0's unpatched clone has no world SA_C (it comes with
row 245's patch), so there the SA1 job runs integrated, split and lesson-only only. N0 for SA1 therefore compares those
three arms' stored statistics and run_arm digests (exactly equal), not the whole record's digest; for B1 it stays the
record digest. Nothing else changes.

Reads no corpus and nothing unpublished. Scratch: R267_SCRATCH (the labs; deleted after the report). Workers:
R267_WORKERS (default 3), nice 15. Kept records: diag/out/row267-session-carry/records/. Result:
diag/out/row267-session-carry/result.json. Rounded once, from unrounded values, where printed.

    R267_SCRATCH=<dir> python3 diag/row267_session_carry.py run      # resumable: floor, levers, report
    R267_SCRATCH=<dir> python3 diag/row267_session_carry.py report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row267-session-carry"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCHES = (HERE / "row245_split_cost.patch", HERE / "row267_carry.patch")
ROW52_KA = WM / "out" / "row52-component-testing" / "records" / "ka-n400" / "edit" / "rel"
ROW245_SA = WM / "out" / "row245-split-attention" / "records" / "sa-n1000" / "edit"
SEEDS = tuple(range(10))
INERT_SEEDS = (0, 1, 2)
N = {"B1": 400, "SA1": 1000}
SA_C_POINT = 6.0
LEVERS = {"none": {}, "NOFORGET": {"NO_DECAY": 1}, "G9HOLD": {"R267_G9_HOLD": 1}, "OSHOLD": {"R267_OS_HOLD": 1},
          "NOCAP": {"G9_F1_SESS": 0}, "NORTRACE": {"G9_F1_RTRACE": False}, "NOHALF": {"R55_WE": 1},
          "GAINx2": {"G_PRACTICE": 0.08}}
SHRINK = ("NOFORGET", "G9HOLD", "OSHOLD", "NOCAP", "NORTRACE", "NOHALF")
FORGETTING = ("NOFORGET", "G9HOLD", "OSHOLD", "NOCAP", "NORTRACE")
PROBE = "GAINx2"
PLANT_ARMS = ("restudy", "split", "split@6")
CONTRAST = {"B1": ("retrieval", "restudy", "delayed_7"), "SA1": ("integrated@6", "split@6", "delayed_10"),
            "SA1rel": ("integrated", "split", "delayed_10")}
RES_MAX = 0.10


# ------------------------------------------------------------------------------------------------ job side
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return [float(np.nanmean(v)), float(np.nanvar(v))]


def _lesson_only(arm):
    a = copy.deepcopy(arm)
    a["name"] = "lesson_only"
    a.pop("reference", None)
    for s in a["sessions"]:
        s["ops"] = [o for o in s["ops"] if o["op"] == "lesson"]
    assert sum(len(s["ops"]) for s in a["sessions"]) >= 1
    return a


def readout_carry(root, spec, seed, params):
    """One design (B1 or SA1) on one warm world, the lever set after the warm-up; theta captured at every check."""
    import numpy as np
    import __main__ as CLj  # the job process runs lab/clone_lab.py as __main__
    KA = CLj.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    import release_base as RB
    CLj._assert_tree(root)
    design, lever, plant = params["design"], params["lever"], params.get("plant")
    assert design in ("B1", "SA1") and lever in LEVERS and plant in (None, "PCARRY", "PINERT")
    levers_yaml = C.load_levers()
    CLj._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W, "compile": C}, spec)
    if spec.get("set"):
        RB.assert_module(W)
    n = int(params["n"])
    W.N_LEARNERS = n
    WA.install_hints_switch(W)
    assert not WA.R30_CHECK_MEM and E.WA is WA
    if design == "B1":
        plan = C.compile_design(KA.SPECS["B1"], levers_yaml)
        arms = [(a["name"], a) for a in plan["arms"]]
        arms.append(("lesson_only", _lesson_only(plan["arms"][0])))
    else:
        import row245_split_attention as R245  # the clone's copy (the job's pythonpath)
        C.PRESENTATION_LEVER = True
        plan = C.compile_design(R245.sa1_spec(KA), levers_yaml)
        by = {a["name"]: a for a in plan["arms"]}
        arms = [("integrated", by["integrated"]), ("split", by["split"]), ("lesson_only", _lesson_only(by["integrated"]))]
        if hasattr(W, "SA_C"):  # Amendment 1: an unpatched clone (N0's) has no SA_C and runs the rel arms only
            arms += [("integrated@6", by["integrated"]), ("split@6", by["split"])]
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    masks = E.group_masks(W, w, "all") if design == "B1" else None
    if spec.get("set"):
        RB.assert_module(W)
    for k, v in LEVERS[lever].items():  # the lever, from the session on
        assert hasattr(W, k), k
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v)
    tg = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    delays = list(plan["checks"]["delayed_days"])
    checks = ["immediate"] + [f"delayed_{x}" for x in delays]
    orig = WA.test_score_items
    st = {"arm": None, "pre": None, "calls": []}

    def wrapped(W_, c, d, comps, *a, **kw):
        i = len(st["calls"])
        planted = i > 0 and st["arm"] in PLANT_ARMS
        if plant == "PCARRY" and planted:
            c.theta[:, tg] = st["pre"] + 0.5 * (c.theta[:, tg] - st["pre"])
        th = c.theta[:, tg].copy()
        lab = (c.g9_G[:, tg] * c.g9_ret[:, tg]).copy() if getattr(c, "g9_G", None) is not None else np.zeros_like(th)
        y, _ = orig(W_, W_.branch(c), d, comps, *a, raw=True, **kw)
        s_ = orig(W_, c, d, comps, *a, **kw)
        assert np.array_equal(y.mean(1), s_), "the copy's responses are not the check's"
        h1, h2 = y[:, 0::2].mean(1), y[:, 1::2].mean(1)
        r = float(np.corrcoef(h1, h2)[0, 1])
        if plant == "PINERT" and planted:  # after the score: nothing reads it
            c.theta[:, tg] = st["pre"] + 0.5 * (c.theta[:, tg] - st["pre"])
        st["calls"].append({"theta": th, "labile": lab, "rel": 2 * r / (1 + r)})
        return s_

    outs, stats = {}, {}
    WA.test_score_items = wrapped
    try:
        for name, arm in arms:
            if name == "integrated@6":
                assert getattr(W, "SA_C", None) == 0.0
                W.SA_C = SA_C_POINT
            st.update(arm=name, calls=[])
            b = W.branch(w)
            st["pre"] = b.theta[:, tg].copy()
            o = E.run_arm(W, b, arm, plan, tg, seed)
            assert len(st["calls"]) == len(checks), (name, len(st["calls"]))
            outs[name] = o
            A = {"pre": W.ability(st["pre"]).mean(1)}
            for ck, cl in zip(checks, st["calls"]):
                A["end" if ck == "immediate" else ck] = W.ability(cl["theta"]).mean(1)
            e = st["calls"][0]
            m = masks["subset"] if masks is not None else np.ones(n, bool)
            stats[name] = {
                "score": {ck: _ms(np.asarray(o[ck])[m]) for ck in checks + ["practice_accuracy"]},
                "A": {k: _ms(v) for k, v in A.items()},
                "theta_mean": {ck: float(cl["theta"].mean()) for ck, cl in zip(checks, st["calls"])},
                "labile_mean": {ck: float(cl["labile"].mean()) for ck, cl in zip(checks, st["calls"])},
                "theta_max_change": {ck: float(np.abs(cl["theta"] - e["theta"]).max()) for ck, cl in
                                     zip(checks[1:], st["calls"][1:])},
                "labile_max_change": {ck: float(np.abs(cl["labile"] - e["labile"]).max()) for ck, cl in
                                      zip(checks[1:], st["calls"][1:])},
                "reliability": {ck: cl["rel"] for ck, cl in zip(checks, st["calls"])},
                "digest": CLj.digest(o)}
    finally:
        WA.test_score_items = orig
    CLj._assert_tree(root)
    if spec.get("set"):  # REL on every key the lever does not name
        bad = {k: (getattr(W, k), v) for k, v in REL.items() if k not in LEVERS[lever] and getattr(W, k) != v}
        assert not bad, f"not the release base after the run: {bad}"
    return {"stats": {"arms": stats, "checks": checks,
                      "meta": {"design": design, "lever": lever, "plant": plant, "targets": tg, "n": n,
                               "start": plan["start"]["day"]}},
            "digest": CLj.digest({"o": outs, "stats": stats})}


# ------------------------------------------------------------------------------------------------ parent side
def _readouts():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Readout
    rd = {}
    for d in ("B1", "SA1"):
        for lv in LEVERS:
            rd[(d, lv, None)] = Readout.custom("row267_session_carry:readout_carry",
                                               {"design": d, "n": N[d], "lever": lv, "plant": None},
                                               name=f"carry-{d}-{lv}")
        for p in ("PCARRY", "PINERT"):
            rd[(d, "none", p)] = Readout.custom("row267_session_carry:readout_carry",
                                                {"design": d, "n": N[d], "lever": "none", "plant": p},
                                                name=f"carry-{d}-{p}")
    return rd


def _labs():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab
    scr = os.environ.get("R267_SCRATCH")
    assert scr, "set R267_SCRATCH"
    extra = [f"{WMREL}/diag/row267_session_carry.py", f"{WMREL}/diag/row245_split_attention.py",
             f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/release_base.py"]
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
        lab.apply_patch(PATCHES[1], label="row 267: R267_G9_HOLD, R267_OS_HOLD (default off)")
    lab0 = Lab(Path(scr) / "lab0", keep=OUT / "records-null")
    if not lab0.meta_path.exists():
        lab0.freeze(commit=lab.meta["commit"], extra_files=extra)
    for L_ in (lab, lab0):
        L_.add_spec("rel", {"set": dict(REL), "harness": dict(HARNESS)})
    return lab, lab0


def _J(lab, r, seeds):
    return [lab.job(r, "edit", "rel", s, pythonpath=[lab.dir / "edit" / WMREL / "diag"]) for s in seeds]


def _run(lab, jobs):
    r = lab.run(jobs, workers=int(os.environ.get("R267_WORKERS", "3")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]
    return r


def _recs(lab, r, seeds):
    x = lab.load(r, "edit", "rel", seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {r.name}"
    return x


def _ps(v, k):
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import paired_sign
    return paired_sign(v, k=k)


def _g(st, x, y, key, part="score"):
    (mx, vx), (my, vy) = st[x][part][key], st[y][part][key]
    d = mx - my
    sd = math.sqrt((vx + vy) / 2)
    return d, (d / sd if sd > 0 else float("nan"))


def sizes():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import known_answers_module
    KA = known_answers_module()
    sys.path.insert(0, str(HERE))
    import row245_split_attention as R245
    b1 = tuple(float(x) for x in KA.PUBLISHED["B1"][:3])
    sa1 = R245.sizes()["SA1"]
    assert b1[0] == 0.69 and sa1 == (0.78, 0.30, 0.25), (b1, sa1)
    return {"B1": b1, "SA1": sa1, "SA1rel": sa1}


def _z(g, se, sz):
    return (g - sz[0]) / math.sqrt(sz[1] ** 2 + sz[2] ** 2 + se ** 2)


def _design_of(c):
    return "B1" if c == "B1" else "SA1"


def per_seed(recs, c):
    """Per seed: g and D on the registered check, the ability contrast at end and delay, carries, session sizes."""
    x, y, key = CONTRAST[c]
    rows = []
    for r in recs:
        st = r["stats"]["arms"]
        D, g = _g(st, x, y, key)
        Di, gi = _g(st, x, y, "immediate")
        dAe, gAe = _g(st, x, y, "end", "A")
        dAd, gAd = _g(st, x, y, key, "A")
        row = {"D": D, "g": g, "D_imm": Di, "g_imm": gi, "dA_end": dAe, "gA_end": gAe, "dA_del": dAd, "gA_del": gAd,
               "C": dAd / dAe if dAe != 0 else float("nan"),
               "t": g / gAd if gAd != 0 else float("nan"), "rel_x": st[x]["reliability"][key],
               "rel_y": st[y]["reliability"][key]}
        for a in (x, y):
            pe = st[a]["A"]["end"][0] - st["lesson_only"]["A"]["end"][0]
            pd = st[a]["A"][key][0] - st["lesson_only"]["A"][key][0]
            row[f"c_{a}"] = pd / pe if pe != 0 else float("nan")
            row[f"s_{a}"] = _g(st, a, "lesson_only", key)[1]
            row[f"s_imm_{a}"] = _g(st, a, "lesson_only", "immediate")[1]
            row[f"pa_{a}"] = st[a]["score"]["practice_accuracy"][0]
            row[f"labile_end_{a}"] = st[a]["labile_mean"]["immediate"]
            row[f"labile_del_{a}"] = st[a]["labile_mean"][key]
        row["g_pa"] = _g(st, x, y, "practice_accuracy")[1]
        rows.append(row)
    return rows


def summarise(rows):
    out = {}
    for k in rows[0]:
        p = _ps([r[k] for r in rows], 3.0)
        out[k] = {"mean": p["mean"], "se": p["se"], "sign3": p["sign"]}
    return out


# ------------------------------------------------------------------------------------------------ floor
def floor(lab, lab0, rd):
    res, ok = {}, {}
    n0 = {}
    for d in ("B1", "SA1"):  # N0: unpatched vs patched (flags off), rel, seed 0
        a = _recs(lab, rd[(d, "none", None)], (0,))[0]
        b = _recs(lab0, rd[(d, "none", None)], (0,))[0]
        if d == "B1":
            n0[d] = a["digest"] == b["digest"]
        else:  # Amendment 1: the arms both clones run
            sa, sb = a["stats"]["arms"], b["stats"]["arms"]
            n0[d] = set(sb) == {"integrated", "split", "lesson_only"} and all(
                json.dumps(sa[k], sort_keys=True) == json.dumps(sb[k], sort_keys=True) for k in sb)
    res["N0"], ok["N0"] = n0, all(n0.values())
    n1a, n1b = {}, {}
    for s in SEEDS:  # N1a: B1 against row 52's KA records
        mine = _recs(lab, rd[("B1", "none", None)], (s,))[0]["stats"]["arms"]
        r52 = json.loads((ROW52_KA / f"seed{s}.json").read_text())["stats"]["summary"]["B1"]
        worst = 0.0
        for arm in ("retrieval", "restudy"):
            for ck in ("immediate", "delayed_2", "delayed_7", "practice_accuracy"):
                for j in (0, 1):
                    worst = max(worst, abs(mine[arm]["score"][ck][j] - r52[arm][f"{ck}|all"][j]))
        n1a[s] = worst
    for s in SEEDS:  # N1b: SA1 against row 245's rel and B6p0 records
        mine = _recs(lab, rd[("SA1", "none", None)], (s,))[0]["stats"]["arms"]
        rr = json.loads((ROW245_SA / "rel" / f"seed{s}.json").read_text())["stats"]["SA1"]
        r6 = json.loads((ROW245_SA / "B6p0" / f"seed{s}.json").read_text())["stats"]["SA1"]
        n1b[s] = (mine["integrated"]["digest"] == rr["integrated"]["digest"]
                  and mine["split"]["digest"] == rr["split"]["digest"]
                  and mine["integrated@6"]["digest"] == r6["integrated"]["digest"]
                  and mine["split@6"]["digest"] == r6["split"]["digest"])
    res["N1a_max_abs_diff"], res["N1b_digests_equal"] = n1a, n1b
    ok["N1"] = max(n1a.values()) <= 1e-12 and all(n1b.values())
    n2 = {}
    for d in ("B1", "SA1"):  # N2: the levers take
        base = _recs(lab, rd[(d, "none", None)], (0,))[0]
        for lv in LEVERS:
            if lv == "none":
                continue
            same = _recs(lab, rd[(d, lv, None)], (0,))[0]["digest"] == base["digest"]
            n2[f"{d}:{lv}:" + ("equal" if (lv == "NOHALF" and d == "B1") else "differs")] = \
                same if (lv == "NOHALF" and d == "B1") else not same
        for s in SEEDS:
            arms = _recs(lab, rd[(d, "NOFORGET", None)], (s,))[0]["stats"]["arms"]
            n2[f"{d}:NOFORGET:theta_frozen:s{s}"] = max(
                v for a in arms.values() for v in a["theta_max_change"].values()) == 0.0
            arms = _recs(lab, rd[(d, "G9HOLD", None)], (s,))[0]["stats"]["arms"]
            n2[f"{d}:G9HOLD:labile_frozen:s{s}"] = max(
                v for a in arms.values() for v in a["labile_max_change"].values()) == 0.0
    res["N2"], ok["N2"] = n2, all(n2.values())
    fp = {}
    for c in ("B1", "SA1"):  # FP: the plant is seen
        d = _design_of(c)
        base = per_seed(_recs(lab, rd[(d, "none", None)], SEEDS), c)
        pl = per_seed(_recs(lab, rd[(d, "none", "PCARRY")], SEEDS), c)
        y = CONTRAST[c][1]
        ch = _ps([b["g"] - a["g"] for a, b in zip(base, pl)], 3.0)
        cc = _ps([b[f"c_{y}"] - a[f"c_{y}"] for a, b in zip(base, pl)], 3.0)
        se_rel = _ps([a["g"] for a in base], 3.0)["se"]
        fp[c] = {"change_g": ch, "change_c_y": cc, "rel_se_g": se_rel,
                 "pass": ch["sign"] == "+" and cc["sign"] == "-" and abs(ch["mean"]) >= 2 * se_rel}
    res["FP"], ok["FP"] = fp, all(v["pass"] for v in fp.values())
    fi = {}
    for d in ("B1", "SA1"):  # FI: the inert is not seen
        for s in INERT_SEEDS:
            a = _recs(lab, rd[(d, "none", None)], (s,))[0]["stats"]["arms"]
            b = _recs(lab, rd[(d, "none", "PINERT")], (s,))[0]["stats"]["arms"]
            fi[f"{d}:s{s}"] = all(a[k]["digest"] == b[k]["digest"] for k in a)
    res["FI"], ok["FI"] = fi, all(fi.values())
    rs = {c: 3 * _ps([a["g"] for a in per_seed(_recs(lab, rd[(_design_of(c), "none", None)], SEEDS), c)], 3.0)["se"]
          for c in ("B1", "SA1")}
    res["RES_3se"], ok["RES"] = rs, all(v <= RES_MAX for v in rs.values())
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 267: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def read(lab, rd):
    SZ = sizes()
    out = {"levers": {}, "base": {}}
    base = {c: per_seed(_recs(lab, rd[(_design_of(c), "none", None)], SEEDS), c) for c in CONTRAST}
    for c, rows in base.items():
        sm = summarise(rows)
        sm["z"] = _z(sm["g"]["mean"], sm["g"]["se"], SZ[c])
        out["base"][c] = sm
    for lv in LEVERS:
        if lv == "none":
            continue
        row = {}
        for c in CONTRAST:
            v = per_seed(_recs(lab, rd[(_design_of(c), lv, None)], SEEDS), c)
            ch = _ps([b["g"] - a["g"] for a, b in zip(base[c], v)], 3.0)
            gm = _ps([b["g"] for b in v], 3.0)
            z = _z(gm["mean"], gm["se"], SZ[c])
            row[c] = {"g": gm["mean"], "se_g": gm["se"], "z": z, "change": ch,
                      "closes": ch["sign"] == "+" and abs(z) <= 1, "summary": summarise(v)}
        out["levers"][lv] = row
    L = out["levers"]
    closes_both = [v for v in SHRINK if L[v]["B1"]["closes"] and L[v]["SA1"]["closes"]]
    cb1 = [v for v in SHRINK if L[v]["B1"]["closes"]]
    cs1 = [v for v in SHRINK if L[v]["SA1"]["closes"]]
    if closes_both:
        s = "ROW 267: SHARED CAUSE: " + ", ".join(closes_both)
    elif cb1 and cs1:
        s = f"ROW 267: SEPARATE CAUSES: B1 {', '.join(cb1)}; SA1 {', '.join(cs1)}"
    elif cb1 or cs1:
        s = "ROW 267: ONE CLOSED: " + (f"B1 by {', '.join(cb1)}" if cb1 else f"SA1 by {', '.join(cs1)}")
    else:
        s = "ROW 267: NO LEVER CLOSES EITHER"

    def _c(v, c):
        ch = L[v][c]["change"]
        return f"{ch['mean']:+.3f}, SE {ch['se']:.3f}"
    both = [v for v in SHRINK if L[v]["B1"]["change"]["sign"] == "+" and L[v]["SA1"]["change"]["sign"] == "+"]
    s += "; MOVE BOTH TOWARD: " + (", ".join(f"{v} (dB1 {_c(v, 'B1')}; dSA1 {_c(v, 'SA1')})" for v in both) or "none")
    opp = [v for v in SHRINK if {L[v]["B1"]["change"]["sign"], L[v]["SA1"]["change"]["sign"]} == {"+", "-"}]
    s += "; OPPOSED: " + (", ".join(f"{v}: dB1 {L[v]['B1']['change']['sign']}, dSA1 {L[v]['SA1']['change']['sign']}"
                                    for v in opp) or "none")
    out["verdict"] = s
    p = L[PROBE]
    out["probe"] = (f"PROBE {PROBE}: dB1 {_c(PROBE, 'B1')} (g {p['B1']['g']:+.3f}, z {p['B1']['z']:+.2f}); dSA1 "
                    f"{_c(PROBE, 'SA1')} (g {p['SA1']['g']:+.3f}, z {p['SA1']['z']:+.2f})")
    out["sa1_at_rel"] = {v: L[v]["SA1rel"]["change"] for v in L}
    cs, cls = [], {}
    for c in ("B1", "SA1"):  # the carry string
        b = out["base"][c]
        x, y, key = CONTRAST[c]
        C_ = b["C"]
        if c == "B1" and b["dA_end"]["sign3"] != "+":
            cls[c] = "MADE DURING THE DELAY"
            cs.append(f"B1: MADE DURING THE DELAY (dA_end {b['dA_end']['mean']:+.4f} (SE {b['dA_end']['se']:.4f})); "
                      f"practice carry retrieval {b['c_' + x]['mean']:.3f}, restudy {b['c_' + y]['mean']:.3f}")
        else:
            cls[c] = ("LOST IN CARRY" if C_["mean"] + 3 * C_["se"] < 0.5 else
                      "NOT LOST IN CARRY" if C_["mean"] - 3 * C_["se"] > 0.8 else "PARTLY LOST IN CARRY")
            cs.append(f"{c}: C {C_['mean']:.3f} (SE {C_['se']:.3f}) {cls[c]}; practice carry {x} "
                      f"{b['c_' + x]['mean']:.3f}, {y} {b['c_' + y]['mean']:.3f}")
    sz = []
    for c in ("B1", "SA1"):
        x, y, key = CONTRAST[c]
        b = out["base"][c]
        sz.append(f"{c} {x} {b['s_' + x]['mean']:+.3f}, {y} {b['s_' + y]['mean']:+.3f} ({key})")
    cs.append("SESSION SIZE: " + "; ".join(sz))
    cs.append("CHECK: " + "; ".join(f"{c} t {out['base'][c]['t']['mean']:.3f}, reliability "
                                     f"{(out['base'][c]['rel_x']['mean'] + out['base'][c]['rel_y']['mean']) / 2:.3f}"
                                     for c in ("B1", "SA1")))
    out["carry"] = " | ".join(cs)
    out["carry_class"] = cls
    fl = [v for v in FORGETTING if v in closes_both]
    mbf = [v for v in FORGETTING if v in both]
    if fl:
        a = "ANSWER: CARRY IS THE SHARED CAUSE (" + ", ".join(fl) + ")"
    elif not mbf and cls["SA1"] == "NOT LOST IN CARRY":
        a = "ANSWER: NOT CARRY"
    else:
        a = "ANSWER: UNDECIDED (" + (f"forgetting levers moving both toward: {', '.join(mbf)}" if mbf
                                     else f"SA1 is {cls['SA1']}") + ")"
    out["answer"] = a
    out["caveat"] = ("development evidence on spent seeds; SA1 at SA_C 6 is row 245's grid point, not an adopted "
                     "constant; Ginns 2006 and Mwangi & Sweller 1998 not re-read in this session; a lever set from the "
                     "session on is a probe of the path, not a proposed default")
    return out


def run():
    lab, lab0 = _labs()
    rd = _readouts()
    for d in ("B1", "SA1"):  # floor inputs first: the base and the null
        _run(lab, _J(lab, rd[(d, "none", None)], SEEDS))
        _run(lab0, _J(lab0, rd[(d, "none", None)], (0,)))
    jobs = []
    for d in ("B1", "SA1"):
        jobs += _J(lab, rd[(d, "none", "PCARRY")], SEEDS) + _J(lab, rd[(d, "none", "PINERT")], INERT_SEEDS)
    for lv in LEVERS:
        if lv != "none":
            for d in ("B1", "SA1"):
                jobs += _J(lab, rd[(d, lv, None)], SEEDS)
    _run(lab, jobs)
    return report()


def report():
    lab, lab0 = _labs()
    rd = _readouts()
    f = floor(lab, lab0, rd)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row267_session_carry.py docstring (read rule committed alone before any build or run)",
           "label": "development evidence on spent seeds; nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "n": N, "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        res.update(read(lab, rd))
        for k in ("verdict", "probe", "carry", "answer"):
            print(res[k])
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
