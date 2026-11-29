"""
Work queue row 418 (David, 24-25 Nov 2026; from row 400, re-read by row 425): a discriminating-design search for the
rival coupling/no-intrinsic-growth (R_INTRINSIC 0). On the release base this rival changes E3 (massed restudy against
massed practice at 30 days) by D -.065 (SE .013) on 16 seeds, -.081 on the other 15, -.073 on all 31, inside the same
label (REFERENCE AHEAD), and no registered target separates it (row 400: best separating power .57, pooled .69). Rows
425 and 426 leave it the only class (c) rival on the agreed base. The question: which experiment a platform course could
actually run on its own learners would produce an outcome that differs between the base and the rival by more than the
outcome's own noise at a sample a platform could get? DEVELOPMENT EVIDENCE ON SPENT SEEDS: a design search, not a
calibration, a registration or a flight. No default changes; world.py, patterns.py, the simulator statistics,
flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py, release_base.py and score.py are untouched.
This docstring is the pre-registration; the file is committed alone, before any run of it that computes a statistic.
Amendments are separate commits that say what had been seen before them.

WHAT THE RIVAL REMOVES (read from world.py, not run). school_day ends each school day with
    theta += R_INTRINSIC * theta * max(0, 1 - theta / L),   L = k_tilde + M theta   (R_INTRINSIC .002 in the base),
on every learner and every one of the 48 components, practised or not, taught or not (van der Maas et al. 2006's
mutualism form; the rate itself has no source, page/theory.md). It runs on school days only: W.decay_to, which the
evaluator uses for its delayed checks and which the summer runs through, applies forgetting and no growth. So under the
base a component nobody practises still grows a little on every school day, faster in relative terms where theta / L is
low, and faster in absolute terms where theta is high; a practised component's forgetting is partly offset on school
days. Under the rival (0) knowledge moves only through lessons, practice and forgetting. What a test reads is theta
(workarounds.test_score_items: ability(theta) and known(theta / L)), so the rival's signature is: no change in a
component's score across school days on which it is neither taught nor practised. A base-only probe of the term's size
(REL, seed 0, N 400; the only run before this registration that read a model quantity, and it read no rival): at school
day 46 the daily increment is about .18% of theta on the maths components ahead of the curriculum (theta / L about .11)
and on chess (untaught; .118), and about .06% on the just-taught component 0 (theta / L .72); over 40 school days the
40-item check on maths components 6 and 7 rose from .078 to .087 (learner SD about .07, near the constructed-response
floor). The E3 change itself has no obvious mechanistic sign (both arms get the same term, larger on the higher theta of
the practice arm); its sign is known only empirically (row 425), and that is why it is a size difference only.

THE CANDIDATE DESIGNS (each one a platform course could run on its own learners; ages 8-11, school maths, the evaluator's
design a population; the course starts its probes at school day 46 of year 1, design a's start). Every probe is a
40-item constructed-response check at the world's own item difficulties (workarounds.test_score_items, fixed form per
probe set), taken on a branch, so it changes nothing that follows.
  UNT  PROBE TIMING ON CONTENT NOT YET TAUGHT (a measurement added to an existing course, randomised timing). Learners
       are randomised 1:1 to take a short check on maths components 6 and 7 (taught from school day 270) either now
       (day 46) or T school days later (T 40: 56 calendar days; T 120: 168), the course running as usual in between.
       Outcome: late mean minus early mean. Base: positive (growth with no instruction); rival: none from the term.
       Rows UNT40, UNT120 (all learners), UNT40-t3, UNT120-t3 (the top tercile of general maths level at the start,
       evaluate.group_masks, a third of the enrolled learners: absolute growth is largest where theta is high).
  TAU  PROBE TIMING ON THE UNIT JUST TAUGHT (randomised timing of a retention check). As UNT on maths component 0,
       taught on school days 0-44. Outcome late minus early: forgetting net of growth and of the curriculum's review.
       Base: less negative than the rival. Rows TAU40, TAU120.
  DOM  PROBE TIMING ON AN UNTAUGHT DOMAIN (a check of a skill no course in the world teaches; chess components 0 and
       1). As UNT. Base: positive; rival: none. Rows DOM40, DOM120.
  E3AB DESIGN a AS A PLATFORM A/B: massed restudy against massed practice, 12 restudies or attempts per skill after one
       lesson, check at 30 days, the evaluator's own design and harness (delays by W.decay_to). Outcome: the
       standardised arm difference g on the delayed_30 check (row 108's g). Base minus rival positive (row 425: rival
       minus base -.073). Learners randomised 1:1 to the two arms. Row E3AB.
  E3C  THE SAME A/B WITH THE COURSE RUNNING THROUGH THE DELAY: the delayed checks are taken after W.school_day has run
       over the delay (the first school day at or after the check's calendar day, then W.decay_to to that day), as a
       real course would, instead of the harness's W.decay_to. Base minus rival registered positive, as E3AB. Row E3C.
  Beside, NOT ELIGIBLE for the verdict: UNT40-paired, UNT120-paired, the repeated probe on the same learners (within-
  learner gain). A real repeated probe carries a retest effect the model does not have and that would add an unknown
  amount of the same size or larger to both models' predictions, so the paired SP is reported and never counted.

MEASUREMENT (the observation side, model/grading.py; row 427). Two settings, both on every probe and on E3AB/E3C's
delayed_30 check: M0, the world's own item and response noise and an exact grader (numeric answers marked
automatically); M1, M0 plus a binary grader that flips each item's mark with probability EPS = 1 - 2,075,847 /
2,192,288 = .0531, the examiner's disagreement with the definitive mark on 2015 physics seed items (Ofqual 2016,
Marking consistency metrics, Table 1, p. 14; grading.SOURCES human_item_marking_physics; items of up to 6 marks, so an
upper bound on a binary item's error), applied through grading.grade's binary scheme with ASSESS_REL 1 and GRADER_REL
set to kappa_two(prevalence, EPS), which grade inverts back to EPS (floor FG). The grading draws its own stream
(numpy default_rng([seed, 418, probe tag])), never the world's. THE REGISTERED READ IS M1; M0 is printed beside. Each
probe's Cronbach alpha (grading.alpha) is printed beside against the published band for a course test (about .50 for a
teacher-made test, Frisbie 1988; .92-.94 for long machine-scored finals, Abdulghani et al. 2015; grading.SOURCES): the
world's own test noise is not a setting here (grading.py's rule), so alpha is reported, not fitted.

THE SEPARATING STATISTIC (per design X, measurement M, platform sample n = total learners enrolled).
  Per spent seed s and model m in {REL, NIG}: the design's outcome O_m(s) (late minus early mean for a probe design;
  g for E3AB, E3C; on the design's learners: all, or t3). D_X = mean_s (O_REL(s) - O_NIG(s)) over the 31 spent seeds,
  paired by seed (same seed, same build); SE_X its paired SE (the simulation's precision).
  The platform's sampling SD of the outcome at n:
    probe timing (between learners, 1:1): SE_n = sqrt(2 V / n_g), V = var_early + var_late (per-learner variances in
      one world, averaged over seeds; the larger of REL's and NIG's), n_g = n (all) or n / 3 (t3);
    paired (beside): SE_n = sqrt(Vp / n_g), Vp the per-learner variance of late minus early;
    E3AB, E3C (1:1): SE_n = sqrt(4 / n + gbar^2 / (2 n)), gbar REL's mean g (Hedges' g, two arms of n / 2).
  SP_X(n) = |D_X| / SE_n, at n in GRID = 200, 500, 1000, 2000, 5000; n_X* = the n at which SP = 1 (continuous);
  n80_X = the n at which SP = 2.8 (a two-sided .05 test with 80% power), beside. SP_world beside: SE_n combined in
  quadrature with the between-seed SD of O_REL (the spread of the model's own prediction across worlds).
  A design X SEPARATES THE RIVAL AT n when (i) the floors pass, (ii) SP_X(n) > 1 under M1, (iii) |D_X| >= 3 SE_X, and
  (iv) D_X has the registered sign (positive for every eligible design: the base above the rival; a design whose D
  has the other sign is printed "SIGN OPPOSITE TO REGISTERED: NOT COUNTED", whatever its size). The brief's bar is
  SP > 1 at n 500; the verdict names the cheapest separating design: the smallest n in GRID at which some eligible
  design separates; ties by fewest calendar days from first contact to last check (UNT40, TAU40, DOM40: 56; UNT120,
  TAU120, DOM120: 168; E3AB, E3C: 44, the unit of 14 days and the 30-day check), then by the order above.
  CEILING, stated: SP counts only the platform's sampling noise (and, beside, the model's between-world spread). It
  does not count the model's other parameter uncertainty, so a design that separates by a SIZE (E3AB, E3C: both
  models predict a negative g and differ by how much) is weaker than one that separates by PRESENCE (UNT, DOM: the
  base predicts growth with no instruction and the rival predicts none from this term); the report says which.

FLOOR (first; nothing is read unless all pass; a failure is NOT READ, fixed by a dated amendment):
  FN  NULL: DEFNULL (R_INTRINSIC set to its own default .002 through the same path) equals REL by digest at seed 0 on
      both readouts (TL and DA, N 1600).
  FT  TOOK: every record has base_kind "rel" and records R_INTRINSIC at its install equal to its spec's (REL and
      DEFNULL .002, NIG 0, PL .004); NIG's digest differs from REL's at every seed on both readouts (the switch reaches
      the outcome); every N 1600 record has n 1600.
  FI  IDENTITY: the DA readout at N 400 (REL, seed 0) gives E3AB's M0 g equal to the harness's own E3 g (row 403b's
      readout, design a's base world only, the HE3 readout below) to 1e-12, so E3AB is the advice test's E3 and the
      grading capture changes nothing in it.
  FG  GRADING: every M1 grading used a flip rate within 1e-9 of EPS (prevalence strictly inside (0, 1)).
  FD  DERANGED CONTROL (family-matched: REL against REL; no seed meets itself): REL on S16 (seeds 0-11, 13-16) against
      REL on A15 (17-31), unpaired, D = mean difference, SE the two-sample SE: no eligible design has |D| >= 3 SE.
  FP  SYNTHETIC PLANT: for every eligible design, REL's per-seed outcomes with a planted rival O_REL(s) - k SE_500 (k
      .5 and 1.5, SE_500 the design's M1 SE at n 500): SP(500) reads k to 1e-9 with the registered sign, and the design
      SEPARATES at n 500 exactly when k = 1.5.
  FM  MODEL PLANT (a rival of known direction run through the whole chain): PL (R_INTRINSIC .004, the term doubled)
      on S16, UNT120 under M1: O_PL - O_REL > 0 and >= 3 paired SE (more growth with no instruction, the opposite sign
      to the rival's registered direction, seen).
VERDICT STRINGS (fixed here):
  "ROW 418: FLOOR PASS" | "ROW 418: FLOOR FAIL: NOT READ (<floors>)"
  "ROW 418: <design> SEPARATES THE RIVAL AT n <n> (SP <x>)" | "ROW 418: NO CANDIDATE SEPARATES THE RIVAL AT n <= 5000"
  "ROW 418: AT n 500 (THE BRIEF'S BAR): <designs> SEPARATE" | "ROW 418: AT n 500 (THE BRIEF'S BAR): NO DESIGN SEPARATES"
  per design: "ROW 418 <design>: D <d> (SE <se>)[ SIGN OPPOSITE TO REGISTERED: NOT COUNTED]; SP (M1) at n 200 <x>,
    500 <x>, 1000 <x>, 2000 <x>, 5000 <x>; n for SP 1 <n*>; n for SP 2.8 <n80>; <days> calendar days; separates by
    <PRESENCE|SIZE>[; NOT ELIGIBLE (retest)]"
  Printed values are rounded once from unrounded ones; every test uses the unrounded value.
CAVEATS: development evidence on spent seeds; the release base before the three-constant re-score; the switch as
built (R_INTRINSIC 0 removes the term everywhere, including the pre-period, so the rival's worlds also differ in level
at the start, which the timing designs difference out and the A/Bs do not); the probes' items are the world's own, and
the world has no retest, practice-on-the-test or season effects; the course's learners are the world's (ages 8-11, a
school class); a real platform course's n and consent route are not established here.

THE READOUTS (per job one spent seed; release base REL from release_base, never retyped; specs through row 403b's
on_base_spec, so the harness's evaluate.R58_DESIGN_FIX rides with every spec):
  TL  the timeline: the spec's constants installed as quit_curve._set_world installs them (each asserted), the base
      asserted (row 403b's _check_module), N 1600, W.build(seed), school days to day 46, the group masks at day 46
      (evaluate.group_masks), probes UNT (maths 6, 7; form 41801), TAU (maths 0; 41802), DOM (chess 0, 1; 41803) at
      days 46, 86 and 166, the world running W.school_day in between. Records per probe, time, measurement and group:
      mean, variance, n; per later time the variance of the within-learner difference; alpha; the grading flip rate.
  DA  design a: the evaluator's run_component procedure inline (compile design a; build; school days to its start;
      group masks; each arm on its own W.branch through evaluate.run_arm), once as the harness runs it (E3AB) and once
      with the delays run as school days (E3C, through a proxy of the world module whose decay_to runs W.school_day);
      workarounds.test_score_items wrapped to keep each check's item matrix (raw=True, the same draws) for grading.
      Records per arm and check: mean, SD (ddof 1), n over the design's subset; g for restudy against practice at
      delayed_30 under M0 and M1 (row 108's g). params n 1600 (and 400 for FI).
  HE3 row 403b's readout procedure (row 115's adv_readout, row 108's eva_readout) narrowed to design a's base world and
      E3, at N 400 (FI only).
  CELLS: REL and NIG on TL and DA at all 31 spent seeds (0-31 less 12); PL on TL at S16; DEFNULL on TL and DA at seed
  0; DA at N 400 and HE3 for REL at seed 0. No other seed, no held-out target, no corpus, no sealed data.

COMPUTE AND PLACEMENT (the programme's rented-compute lessons, section 11; local only; this container: 4 cores, 15 GB,
cgroup memory limit unset, so the host's 15 GB binds; about 1.9 GB free disk; another agent's simulations use about
two cores, so 2 workers). Measured by one timed unit each on spent seed 0 before this commit (REL, run directly on this
tree, the two at once; only wall seconds and peak RSS were read, no statistic; outputs discarded):
  | job              | jobs                         | s/job | peak RSS | device                    | limit |
  | TL N 1600        | 31 x 2 + 16 + 1 = 79         | 33    | 344 MB   | local, 2 workers, nice 10 | 15 GB |
  | DA N 1600        | 31 x 2 + 1 = 63              | 69    | 551 MB   | same                      | same  |
  | DA N 400, HE3    | 2                            | < 60  | < 300 MB | same                      | same  |
PROJECTION: 144 jobs, about 7,000 core-seconds, 1.0 h wall at 2 workers (x1.3 for the other agent's load:
1.3 h); peak 2 x 551 MB = 1.1 GB. Records a few kB each. Launched detached (setsid nohup), resumable from the per-job records
(clone_lab), with a tracked watcher on its PID (timeout 2 h, restarted at its limit until the job ends). Per-seed
records stay in LDA_SCRATCH_DIR/row418/ (the session scratch); aggregates only in diag/out/row418/ (report.json,
report.md).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row418_discriminating_design.py setup | go [hours] | report

AMENDMENT 1 (25 Nov 2026; framing only, committed before any result is read). WHAT HAD BEEN SEEN: the run had been
launched from a clone at the registration commit and its log showed only the clone line; no job had finished, and no
record or statistic was opened. WHAT CHANGED, from David through the coordinator: no experiment can be run on any one
platform's learners yet, so the output is a PROPOSED STUDY that any researcher, school, online course or lab can pick
up. Every candidate design above is to be read as a generic study, not one platform's: UNT, TAU and DOM are a
randomised-timing check added to any maths course (classroom or online) for ages 8-11; E3AB and E3C are a two-arm
classroom or lab experiment (one lesson, restudy or retrieval practice, a check 30 days later); "platform n" reads as
the study's total enrolled learners. A new deliverable, diag/ROW418-PROPOSED-STUDY.md, is a draft issue body for an
outside researcher (the question, why it matters for the model, the design with its simulated separating power and n,
the pre-registration it needs, what to report back), written in the form of model/COMMUNITY-STUDIES.md (the repository
has no contributor kit, issue template or aggregate-return format; none is invented beyond what the draft states). NOT
CHANGED: the designs, the readouts, the statistic, the threshold, the grid, the measurement settings, the floors, the
verdict strings, the seeds and the cells.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
import row400_separability as R400  # noqa: E402
import release_base as RB  # noqa: E402  (on the path through row 400's import)
from clone_lab import Lab, Readout, SPENT  # noqa: E402
import paths as _paths  # noqa: E402

REL = dict(RB.REL)
ROOT = _paths.scratch_root() / "row418"
OUT = HERE / "out" / "row418"
PYPATH = [str(HERE), str(WM / "lab")]
SELF_FILES = [f"{R400.layout.MODEL_REL}/{f}" for f in
              ("diag/row418_discriminating_design.py", "diag/row400_separability.py", "grading.py")]
ALL = tuple(sorted(SPENT))
assert len(ALL) == 31 and 12 not in ALL and max(ALL) == 31
S16 = tuple(R400.S8) + tuple(R400.C8)
A15 = tuple(range(17, 32))
assert sorted(S16 + A15) == list(ALL)
N_BIG, N_OLD = 1600, 400
START = 46
TIMES = (0, 40, 120)
EPS = 1 - 2075847 / 2192288
GRID = (200, 500, 1000, 2000, 5000)
SP_POWER = 2.8
PROBES = {"UNT": ("MATHS", (6, 7), 41801), "TAU": ("MATHS", (0,), 41802), "DOM": ("CHESS", (0, 1), 41803)}
MS = ("M0", "M1")
GROUPS = ("all", "t3")
# design: kind, probe or arm source, T, group, registered sign of D (REL - NIG), calendar days, separates by, eligible
DESIGNS = {
    "UNT40": ("probe", "UNT", 40, "all", +1, 56, "PRESENCE", True),
    "UNT120": ("probe", "UNT", 120, "all", +1, 168, "PRESENCE", True),
    "UNT40-t3": ("probe", "UNT", 40, "t3", +1, 56, "PRESENCE", True),
    "UNT120-t3": ("probe", "UNT", 120, "t3", +1, 168, "PRESENCE", True),
    "TAU40": ("probe", "TAU", 40, "all", +1, 56, "SIZE", True),
    "TAU120": ("probe", "TAU", 120, "all", +1, 168, "SIZE", True),
    "DOM40": ("probe", "DOM", 40, "all", +1, 56, "PRESENCE", True),
    "DOM120": ("probe", "DOM", 120, "all", +1, 168, "PRESENCE", True),
    "E3AB": ("ab", "harness", None, "subset", +1, 44, "SIZE", True),
    "E3C": ("ab", "course", None, "subset", +1, 44, "SIZE", True),
    "UNT40-paired": ("paired", "UNT", 40, "all", +1, 56, "PRESENCE", False),
    "UNT120-paired": ("paired", "UNT", 120, "all", +1, 168, "PRESENCE", False),
}
DESIGN_A = "a-spaced-retrieval"
ARM, REF, CHECK = "massed_restudy", "massed_practice", "delayed_30"
TL = Readout.custom("row418_discriminating_design:tl_readout", {"n": N_BIG}, name="r418-tl-n1600")
DA = Readout.custom("row418_discriminating_design:da_readout", {"n": N_BIG}, name="r418-da-n1600")
DA400 = Readout.custom("row418_discriminating_design:da_readout", {"n": N_OLD}, name="r418-da-n400")
HE3 = Readout.custom("row418_discriminating_design:he3_readout", {}, name="r418-he3-n400")
CELLS = {"REL": {}, "NIG": {"R_INTRINSIC": 0.0}, "PL": {"R_INTRINSIC": 0.004}, "DEFNULL": {"R_INTRINSIC": 0.002}}


# ------------------------------------------------------------------------------------------------ job side
def _install(W, spec):
    """The spec's constants set as quit_curve._set_world sets them (each asserted), the base asserted."""
    import quit_curve as QC
    import row403b_open_cells as R403B
    sets = dict(spec.get("set", {}))
    QC._set_world(W, sets, {})
    kind = R403B.base_kind(sets)
    R403B._check_module(W, kind)
    return kind


def _harness(E, spec):
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        assert mod == "evaluate" and hasattr(E, att), k
        setattr(E, att, v)
        assert getattr(E, att) == v


def _grade(G, y, seed, tag):
    """M1: each item mark flipped with probability EPS through grading.grade's binary scheme, on its own stream."""
    import numpy as np
    prev = float(y.mean())
    if not 0 < prev < 1:
        return y.astype(float), None
    G.ASSESS_REL, G.GRADER_REL = 1.0, G.kappa_two(prev, EPS)
    x, info = G.grade(y.ravel(), np.random.default_rng([int(seed), 418, int(tag)]), scheme="binary")
    return x.reshape(y.shape), float(info["eps_grader"])


def _mv(v, m):
    import numpy as np
    v = np.asarray(v, float)[m]
    return {"mean": float(v.mean()), "var": float(v.var(ddof=1)), "n": int(len(v))}


def tl_readout(root, spec, seed, params):
    """The timeline readout TL (docstring)."""
    import numpy as np
    import clone_lab as CL
    import evaluate as E
    import grading as G
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    kind = _install(W, spec)
    W.N_LEARNERS = int(params["n"])
    w = W.build(seed)
    while w.day < START:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    grp = {"all": np.ones(W.N_LEARNERS, bool), "t3": np.asarray(masks["t3"], bool)}
    scores, out, raw, eps = {}, {}, {}, []
    for ti, t in enumerate(TIMES):
        while w.day < START + t:
            W.school_day(w)
        for pi, (p, (dom, qs, form)) in enumerate(PROBES.items()):
            d = getattr(W, dom)
            y, _k = WA.test_score_items(W, W.branch(w), d, [W.comp(d, q) for q in qs], n_items=40, form=form,
                                        fmt="cr", raw=True)
            x, e = _grade(G, y, seed, 10 * pi + ti)
            if e is not None:
                eps.append(e)
            raw[f"{p}|{t}"] = y
            for mname, mat in (("M0", y.astype(float)), ("M1", x)):
                s = mat.mean(1)
                scores[(p, t, mname)] = s
                for g, m in grp.items():
                    out[f"{p}|{t}|{mname}|{g}"] = _mv(s, m)
                out[f"{p}|{t}|{mname}|alpha"] = G.alpha(mat)
                if t:
                    for g, m in grp.items():
                        out[f"{p}|{t}|{mname}|{g}|pairvar"] = float(np.var((s - scores[(p, 0, mname)])[m], ddof=1))
    CL._assert_tree(root)
    return {"stats": {"probe": out, "eps": eps, "base_kind": kind, "took": {"R_INTRINSIC": W.R_INTRINSIC},
                      "n_learners": W.N_LEARNERS, "day_end": w.day}, "digest": CL.digest(raw)}


class _CourseRuns:
    """The world module with decay_to replaced: a delay runs the course's school days (E3C)."""

    def __init__(self, W):
        self.__dict__["_W"] = W

    def __getattr__(self, k):
        return getattr(self._W, k)

    def decay_to(self, c, cal):
        W = self._W
        while W.calendar(c.day) < cal:
            W.school_day(c)
        W.decay_to(c, cal)


def da_readout(root, spec, seed, params):
    """Design a, the harness's E3 (E3AB) and the same with the course running through the delays (E3C) (docstring)."""
    import numpy as np
    import clone_lab as CL
    import compile as C
    import evaluate as E
    import grading as G
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    _harness(E, spec)
    kind = _install(W, spec)
    levers = C.load_levers()
    plan = C.compile_design(C.load_spec(root / "evaluator" / "designs" / f"{DESIGN_A}.yaml"), levers)
    assert plan["engine"] == "component" and int(plan["run"]["n_learners"]) == N_OLD, plan["run"]
    assert not (levers["worlds"]["base"].get("set") or {}), "design a's base world sets constants"
    ps = plan["population_settings"]
    assert not ps.get("above_factor") and not ps.get("below_factor"), ps
    W.N_LEARNERS = int(params["n"])
    WA.install_hints_switch(W)
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    masks = E.group_masks(W, w, ps["subset"])
    sub = np.asarray(masks["subset"], bool)
    _ts = WA.test_score_items
    cap = []

    def ts(W_, w_, d, comps, **k):
        assert "raw" not in k
        y, _k = _ts(W_, w_, d, comps, raw=True, **k)
        cap.append(y)
        return y.mean(1)

    WA.test_score_items = ts
    res, raw, eps = {}, {}, []
    try:
        for vi, (version, Wv) in enumerate((("harness", W), ("course", _CourseRuns(W)))):
            res[version] = {}
            for ai, arm in enumerate(plan["arms"]):
                cap.clear()
                r = E.run_arm(Wv, W.branch(w), arm, plan, targets, seed)
                assert len(cap) == 1 + len(plan["checks"]["delayed_days"]), len(cap)
                y30 = cap[list(plan["checks"]["delayed_days"]).index(30) + 1]
                assert np.array_equal(y30.mean(1), np.asarray(r[CHECK])), "the captured check is not delayed_30"
                x, e = _grade(G, y30, seed, 500 + 10 * vi + ai)
                if e is not None:
                    eps.append(e)
                raw[f"{version}|{arm['name']}"] = {k: np.asarray(v) for k, v in r.items() if k in
                                                   ("immediate", "delayed_7", "delayed_30")}
                res[version][arm["name"]] = {"M0": y30.astype(float).mean(1), "M1": x.mean(1)}
    finally:
        WA.test_score_items = _ts
    comp = {}
    for version, arms in res.items():
        for mname in MS:
            a, b = arms[ARM][mname][sub], arms[REF][mname][sub]
            sa, sb = float(a.std(ddof=1)), float(b.std(ddof=1))
            pooled = math.sqrt((sa * sa + sb * sb) / 2)
            comp[f"{version}|{mname}"] = {"d": float(a.mean() - b.mean()), "sd_arm": sa, "sd_ref": sb, "n_arm": int(len(a)),
                                          "n_ref": int(len(b)), "g": float((a.mean() - b.mean()) / pooled)}
    CL._assert_tree(root)
    return {"stats": {"comp": comp, "eps": eps, "base_kind": kind, "took": {"R_INTRINSIC": W.R_INTRINSIC},
                      "n_learners": W.N_LEARNERS}, "digest": CL.digest(raw)}


def he3_readout(root, spec, seed, params):
    """Row 403b's readout procedure narrowed to design a's base world and E3, at the design's own N 400 (FI)."""
    import compile as C
    import quit_curve as QC
    import row403b_open_cells as R403B
    QC.RUNS_NEEDED = [(DESIGN_A, "base")]
    QC.EVAL_KEYS = {k: v for k, v in QC.EVAL_KEYS.items() if k == "E3"}
    assert list(QC.EVAL_KEYS) == ["E3"] and QC.EVAL_KEYS["E3"][:2] == (DESIGN_A, "base")
    _cd = C.compile_design

    def compile_design(spec_, *a, **k):
        plan = _cd(spec_, *a, **k)
        assert plan["design"] == DESIGN_A and int(plan["run"]["n_learners"]) == N_OLD, plan["run"]
        return plan

    C.compile_design = compile_design
    kind = R403B.base_kind(spec.get("set", {}))
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        R403B._check_module(W_, kind)

    QC._set_world = set_world
    r = R403B.R115.adv_readout(root, spec, seed, {})
    r["stats"]["base_kind"] = kind
    return r


# ------------------------------------------------------------------------------------------------ parent side
def specs() -> dict:
    import row403b_open_cells as R403B
    return {nm: R403B.on_base_spec({"set": dict(st)} if st else {}) for nm, st in CELLS.items()}


def lab():
    return Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=SELF_FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    for k, v in specs().items():
        L.add_spec(k, v)


def all_jobs(L):
    js = [L.job(DA400, "edit", "REL", 0, pythonpath=PYPATH), L.job(HE3, "edit", "REL", 0, pythonpath=PYPATH),
          L.job(TL, "edit", "DEFNULL", 0, pythonpath=PYPATH), L.job(DA, "edit", "DEFNULL", 0, pythonpath=PYPATH)]
    for s in ALL:  # seed-major, so a partial run is balanced across cells
        js += [L.job(ro, "edit", c, s, pythonpath=PYPATH) for c in ("REL", "NIG") for ro in (TL, DA)]
        if s in S16:
            js.append(L.job(TL, "edit", "PL", s, pythonpath=PYPATH))
    return js


def go(hours=None):
    deadline = time.time() + float(hours) * 3600 if hours else None
    setup()
    L = lab()
    os.environ.pop("OVERRIDE", None)
    r = L.run(all_jobs(L), workers=int(os.environ.get("R418_WORKERS", "2")), deadline=deadline, nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    print("left:", r["left"], "failed:", len(r.get("failed", [])), flush=True)


# ------------------------------------------------------------------------------------------------ the statistic
def _by_seed(recs):
    return {r["seed"]: r for r in recs}


def _load(L, ro, cell, seeds):
    return _by_seed(L.load(ro, "edit", cell, seeds, strict=True))


def outcome(design, tl, da, m="M1"):
    """O(s) for one record pair (TL record, DA record) and the per-learner variance V the platform SE uses."""
    kind, src, T, g, *_ = DESIGNS[design]
    if kind == "ab":
        c = da["stats"]["comp"][f"{src}|{m}"]
        return c["g"], None
    pr = tl["stats"]["probe"]
    late, early = pr[f"{src}|{T}|{m}|{g}"], pr[f"{src}|0|{m}|{g}"]
    o = late["mean"] - early["mean"]
    if kind == "paired":
        return o, pr[f"{src}|{T}|{m}|{g}|pairvar"]
    return o, early["var"] + late["var"]


def platform_se(design, V, gbar, n):
    kind, _src, _T, g, *_ = DESIGNS[design]
    if kind == "ab":
        return math.sqrt(4 / n + gbar * gbar / (2 * n))
    ng = n / 3 if g == "t3" else n
    return math.sqrt((2 * V if kind == "probe" else V) / ng)


def n_for(design, D, V, gbar, sp):
    """The (continuous) n at which SP reaches sp."""
    if D == 0:
        return math.inf
    kind, _src, _T, g, *_ = DESIGNS[design]
    if kind == "ab":
        return (4 + gbar * gbar / 2) * (sp / D) ** 2
    c = (2 * V if kind == "probe" else V) * (3 if g == "t3" else 1)
    return c * (sp / D) ** 2


def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))


def read_design(design, rel, riv, m="M1", seeds=ALL):
    """D (REL - rival, paired by seed), its SE, V, gbar, SP on the grid, n*, n80, SP_world."""
    import numpy as np
    ob = {s: outcome(design, rel[0][s], rel[1].get(s), m) for s in seeds}
    orv = {s: outcome(design, riv[0][s], riv[1].get(s), m) for s in seeds}
    d = [ob[s][0] - orv[s][0] for s in seeds]
    D, se = _ms(d)
    V = None if DESIGNS[design][0] == "ab" else max(float(np.mean([ob[s][1] for s in seeds])),
                                                    float(np.mean([orv[s][1] for s in seeds])))
    gbar = float(np.mean([ob[s][0] for s in seeds]))
    sd_world = float(np.std([ob[s][0] for s in seeds], ddof=1))
    sp = {n: abs(D) / platform_se(design, V, gbar, n) for n in GRID}
    spw = {n: abs(D) / math.hypot(platform_se(design, V, gbar, n), sd_world) for n in GRID}
    return {"D": D, "se": se, "V": V, "gbar": gbar, "sd_world": sd_world, "sp": sp, "sp_world": spw,
            "n_star": n_for(design, D, V, gbar, 1.0), "n80": n_for(design, D, V, gbar, SP_POWER),
            "base_mean": gbar, "rival_mean": float(np.mean([orv[s][0] for s in seeds]))}


def separates(design, r, n):
    sign = DESIGNS[design][4]
    return bool(r["sp"][n] > 1 and abs(r["D"]) >= 3 * r["se"] and r["D"] * sign > 0)


def report():
    import numpy as np
    L = lab()
    recs, missing = {}, {}
    for c, ro, seeds in (("REL", TL, ALL), ("NIG", TL, ALL), ("REL", DA, ALL), ("NIG", DA, ALL), ("PL", TL, S16),
                         ("DEFNULL", TL, (0,)), ("DEFNULL", DA, (0,)), ("REL", DA400, (0,)), ("REL", HE3, (0,))):
        r = _load(L, ro, c, seeds)
        if sorted(r) != sorted(seeds):
            missing[f"{c}:{ro.name}"] = sorted(set(seeds) - set(r))
        recs[(c, ro.name)] = r
    if missing:
        raise SystemExit(f"records missing: {missing}")
    rel = (recs[("REL", TL.name)], recs[("REL", DA.name)])
    nig = (recs[("NIG", TL.name)], recs[("NIG", DA.name)])
    ok, res = {}, {}
    # FN
    ok["FN"] = all(recs[("DEFNULL", ro.name)][0]["digest"] == recs[("REL", ro.name)][0]["digest"] for ro in (TL, DA))
    # FT
    bad = []
    want = {"REL": 0.002, "NIG": 0.0, "PL": 0.004, "DEFNULL": 0.002}
    for (c, ro), rr in recs.items():
        for s, r in rr.items():
            st = r["stats"]
            if st.get("base_kind") != "rel":
                bad.append(f"{c} {ro} s{s} base_kind {st.get('base_kind')}")
            if ro != HE3.name and st["took"]["R_INTRINSIC"] != want[c]:
                bad.append(f"{c} {ro} s{s} R_INTRINSIC {st['took']['R_INTRINSIC']}")
            if ro in (TL.name, DA.name) and st["n_learners"] != N_BIG:
                bad.append(f"{c} {ro} s{s} n {st['n_learners']}")
    for i, ro in enumerate((TL, DA)):
        same = [s for s in ALL if rel[i][s]["digest"] == nig[i][s]["digest"]]
        if same:
            bad.append(f"NIG equals REL by digest on {ro.name} at seeds {same}")
    ok["FT"] = not bad
    res["FT"] = {"bad": bad[:20], "n_bad": len(bad)}
    # FI
    g_da = recs[("REL", DA400.name)][0]["stats"]["comp"]["harness|M0"]["g"]
    g_he = recs[("REL", HE3.name)][0]["stats"]["comp"]["E3"]["g"]
    ok["FI"] = bool(abs(g_da - g_he) <= 1e-12)
    res["FI"] = {"g_da_n400": g_da, "g_harness_E3": g_he}
    # FG
    epss = [e for rr in recs.values() for r in rr.values() for e in r["stats"].get("eps", [])]
    ok["FG"] = bool(epss) and all(abs(e - EPS) <= 1e-9 for e in epss)
    res["FG"] = {"n": len(epss), "max_dev": max(abs(e - EPS) for e in epss) if epss else None, "EPS": EPS}
    eligible = [d for d, v in DESIGNS.items() if v[7]]
    # FD
    fd = {}
    for d in eligible:
        a = [outcome(d, rel[0][s], rel[1][s])[0] for s in S16]
        b = [outcome(d, rel[0][s], rel[1][s])[0] for s in A15]
        D = float(np.mean(a) - np.mean(b))
        se = math.sqrt(np.var(a, ddof=1) / len(a) + np.var(b, ddof=1) / len(b))
        fd[d] = {"D": D, "se": se, "flag": bool(abs(D) >= 3 * se)}
    ok["FD"] = not any(v["flag"] for v in fd.values())
    res["FD"] = fd
    # FP
    fp = {}
    for d in eligible:
        r0 = read_design(d, rel, rel)
        se500 = platform_se(d, r0["V"], r0["gbar"], 500)
        for k in (0.5, 1.5):
            sign = DESIGNS[d][4]
            D = sign * k * se500  # REL minus a plant O_REL - sign k SE_500, exactly
            r = dict(r0, D=D, se=0.0, sp={n: abs(D) / platform_se(d, r0["V"], r0["gbar"], n) for n in GRID})
            fp[f"{d}|{k}"] = {"sp500": r["sp"][500], "reads_k": bool(abs(r["sp"][500] - k) <= 1e-9),
                              "sign_ok": bool(D * sign > 0), "separates500": separates(d, r, 500)}
    ok["FP"] = all(v["reads_k"] and v["sign_ok"] and v["separates500"] == (key.split("|")[1] == "1.5")
                   for key, v in fp.items())
    res["FP"] = fp
    # FM
    pl = recs[("PL", TL.name)]
    dpl = [outcome("UNT120", pl[s], None)[0] - outcome("UNT120", rel[0][s], None)[0] for s in S16]
    Dp, sep = _ms(dpl)
    ok["FM"] = bool(Dp > 0 and Dp >= 3 * sep)
    res["FM"] = {"D_PL_minus_REL": Dp, "se": sep}
    floor_ok = all(ok.values())
    res["floor"] = ok
    lines = ["ROW 418: FLOOR PASS" if floor_ok else
             f"ROW 418: FLOOR FAIL: NOT READ ({', '.join(k for k, v in ok.items() if not v)})"]
    OUT.mkdir(parents=True, exist_ok=True)
    if not floor_ok:
        res["verdicts"] = lines
        (OUT / "report.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=float) + "\n")
        print("\n".join(lines))
        return
    per = {}
    for d, v in DESIGNS.items():
        r = read_design(d, rel, nig, "M1")
        r0 = read_design(d, rel, nig, "M0")
        alpha = None
        if v[0] != "ab":
            alpha = {m: float(np.mean([rel[0][s]["stats"]["probe"][f"{v[1]}|{t}|{m}|alpha"] for s in ALL for t in (0, v[2])]))
                     for m in MS}
        sep_n = [n for n in GRID if v[7] and separates(d, r, n)]
        per[d] = {"M1": r, "M0_beside": r0, "alpha_REL": alpha, "separates_at": sep_n, "days": v[5], "by": v[6],
                  "eligible": v[7]}
        opp = r["D"] * v[4] <= 0
        sp = ", ".join(f"{n} {r['sp'][n]:.2f}" for n in GRID)
        line = (f"ROW 418 {d}: D {r['D']:+.4f} (SE {r['se']:.4f})" + (" SIGN OPPOSITE TO REGISTERED: NOT COUNTED"
                if opp else "") + f"; SP (M1) at n {sp}; n for SP 1 {r['n_star']:.0f}; n for SP 2.8 {r['n80']:.0f}; "
                f"{v[5]} calendar days; separates by {v[6]}" + ("" if v[7] else "; NOT ELIGIBLE (retest)"))
        per[d]["line"] = line
    order = list(DESIGNS)
    best = None
    for n in GRID:
        cands = [d for d in order if n in per[d]["separates_at"]]
        if cands:
            cands.sort(key=lambda d: (per[d]["days"], order.index(d)))
            best = (cands[0], n)
            break
    if best:
        d, n = best
        lines.append(f"ROW 418: {d} SEPARATES THE RIVAL AT n {n} (SP {per[d]['M1']['sp'][n]:.2f})")
    else:
        lines.append(f"ROW 418: NO CANDIDATE SEPARATES THE RIVAL AT n <= {GRID[-1]}")
    at500 = [d for d in order if 500 in per[d]["separates_at"]]
    lines.append(f"ROW 418: AT n 500 (THE BRIEF'S BAR): {', '.join(at500)} SEPARATE" if at500 else
                 "ROW 418: AT n 500 (THE BRIEF'S BAR): NO DESIGN SEPARATES")
    lines += [per[d]["line"] for d in order]
    res.update({"verdicts": lines, "per_design": per, "clone_commit": L.meta["commit"], "EPS": EPS, "grid": GRID,
                "seeds": {"ALL": ALL, "S16": S16, "A15": A15}, "n_learners": N_BIG})
    (OUT / "report.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=float) + "\n")
    write_md(res)
    print("\n".join(lines))


def write_md(res):
    L = ["# Row 418 report (generated by diag/row418_discriminating_design.py report)", "", "```"] + res["verdicts"] + \
        ["```", "", "## Separating power by design and n (M1 registered; M0 and SP with the model's between-world spread "
         "beside)", "",
         "| design | D (REL - NIG) | SE | base O | rival O | SP 200 | SP 500 | SP 1000 | SP 2000 | SP 5000 | n for SP 1 | "
         "n for SP 2.8 | SP 2000 (M0) | SP_world 2000 | alpha (REL, M1) | days | by |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for d, v in res["per_design"].items():
        r, r0 = v["M1"], v["M0_beside"]
        a = f"{v['alpha_REL']['M1']:.2f}" if v["alpha_REL"] else "-"
        L.append(f"| {d}{'' if v['eligible'] else ' (beside)'} | {r['D']:+.4f} | {r['se']:.4f} | {r['base_mean']:+.4f} | "
                 f"{r['rival_mean']:+.4f} | " + " | ".join(f"{r['sp'][n]:.2f}" for n in GRID) +
                 f" | {r['n_star']:.0f} | {r['n80']:.0f} | {r0['sp'][2000]:.2f} | {r['sp_world'][2000]:.2f} | {a} | "
                 f"{v['days']} | {v['by']} |")
    L += ["", f"Floors: {res['floor']}. FM: PL minus REL on UNT120 {res['FM']['D_PL_minus_REL']:+.4f} (SE "
          f"{res['FM']['se']:.4f}). FI: {res['FI']}.", ""]
    (OUT / "report.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        {"setup": setup, "report": report}[cmd]()
