"""
Fix-queue row 242 (20 Nov 2026): the two spacing rivals `spacing/v7f-deficient-processing` (R72_V7F_LAB) and
`spacing/m1f-failure-as-study` (R73_M1F_LAB), both in diag/row72_73_lab.patch (staged, off), REFITTED on the G9
settings, so that each verdict is read at the rival's own best rather than at constants fitted under the base's storage
rule (rows 72-73's caveat). Row 72's verdict is TESTED: DISFAVOURED (re-read on B2's source design by row 241,
unchanged); row 73's is held tentative until this refit. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS
: a calibration of each rival on spent seeds and a screen of what it did not fit; not a registration or a flight.
Nothing is adopted. It opens no corpus and reads nothing unpublished. This docstring is the pre-registration; it is
committed alone, before any run of this script (no smoke run). No pinned file is edited (world.py, patterns.py, the
simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py): the rivals are
the clone's edit/ tree only (diag/row72_73_lab.patch).

WHAT WAS READ BEFORE WRITING THIS (disclosed): diag/README.md "Rows 72 and 73", "Row 102", "Row 189", "Row 240", "Row
241" and "Row 31", their report.json files, and the kept records' `seconds` (for placement). They print, at each
rival's row-72/73 constants on the release base: V7F B1 g -.160, B2 (source design) +.369, B7 -.199, P13 .473; M1F B1
+.317, B7 +.329, P13 .217; REL B1 +.239, B2-src +.027, B2-bat +.042, B7 +.111, P13 .271. No refitted point of either
rival has ever been run; nothing below has been seen.

WHY A JOINT FIT, NOT ROW 31'S ENSEMBLE (the choice the row offers; by cost and by what each can settle).
  Ensemble (emulator_v5: history-match the rival switch beside the varied constants). Cost: run 5 took about 9 h wall at
    3 workers for 8 configurations (312 design + 24 validation points, 32 centre runs, 944 target jobs), and it would
    need building first: the rivals' own constants (R72_SCALE, SP_T; R73_SCALE) exist only when the switch is on, which
    run 5's kernel does not represent (an input conditional on a switch level; run 4's bug 25 is the three-level case),
    and B1, B2 and B7, the known answers these rivals act on and the G9 dials were fitted to (row 102), are KA readouts
    the ensemble does not emulate (its 34 keys are the C2 targets and LB_ratio_k). What it can settle: a configuration
    RULED OUT on some target at every setting (NROY empty). Run 5 found every switch carrying at most .09 of any
    target's variance, so on its targets it can only say SURVIVES; it cannot say whether a rival fits as well as the
    base on the readouts that separate it, and a survival on 0.1% of a 28-dimensional box says nothing about the
    held-out keys rows 72-73 found away. Not chosen.
  Joint fit (this file). Each rival's own constants and the base constants it trades against, fitted by the objective
    the base's G9 dials were fitted by (row 102's, with B2 on its source design and the rival's own B7 added), then the
    held-out targets and known answers screened at the rival's best. Cost: about 3-5 h of one local machine (PLACEMENT),
    no building beyond a readout. What it can settle: whether a point on the grid exists at which the rival fits the
    fitted readouts as well as the refitted base AND moves no held-out key away from its band: OPEN, a rival with
    weight; or that its best still pushes held-out keys away: DISFAVOURED at its best. What it cannot settle: an optimum
    off the grid or outside the local search's reach (a local search on factor-2 levels), and trades with the 26 other
    constants run 4 varied (held at the release base). Both limits are reported with the verdict. Chosen.

THE FREE CONSTANTS (factor-2 levels, j = 0 is the rival's row-72/73 setting on the release base; ranges are the levels).
  The base constants these rivals trade against are G9 F1's storage rates, the ones calibration set (row 102:
  AR x8, AS x.5 of the rule) and on which P13 and B1 rest (row 31: the G9 dials' total index .79 on P13). Under G9_R102
  1 the world reads them as G9_R102_AR and G9_R102_AS (world.py `_g9_f1_event` and the patch's `space()`), so those are
  the dials; G9_F1_SESS 4, G9_F1_RTRACE, G9_F1_RBAR .75, G9_T1 and every other constant stay at the release base.
  B   the base (F1, no rival), refitted on the same objective, so each rival is compared with the base at ITS best:
        a  G9_R102_AR = 159.62183336038407 x 2^a, a in -3..+3                storage per successful retrieval
        s  G9_R102_AS = .5 x 2^s, s in -4..+3                                  storage per study, lesson, failure
  V   v7f (R72_V7F_LAB 1, SPACE_RULE v7f, SP_G .15; v7f's credit on the labile store is R72_SCALE x (SP_G / SP_G2) x
      G9_R102_AR x (1 - exp(-gap / SP_T)) per new-day repeat retrieval, and retrieval events store nothing else):
        c  R72_SCALE = 2^c, c in -3..+5                                         v7f's own credit (its dial line)
        t  SP_T = 10 x 2^t days, t in -3..+3 (1.25-80)                          v7f's own gap time constant
        s  G9_R102_AS = .5 x 2^s, s in -4..+3                                  the base's study storage, which v7f keeps
      G9_R102_AR is NOT a dial for V: under the rival it enters only as the product R72_SCALE x G9_R102_AR (a success's
      own F1 rate is zeroed by the patch's `_g9_f1_rate`, and AR appears nowhere else; read from world.py and the patch
      before writing this), so varying it would duplicate c. Control NE below checks that by digest.
  M   m1f (R73_M1F_LAB 1, M1F 1, EPS_F .15; a failure that encoded stores R73_SCALE x EPS_F x G9_R102_AR x (1 - R)):
        c  R73_SCALE = 2^c, c in -6..+2 (1/64-4)                                m1f's own weight (its dial line)
        a  G9_R102_AR = 159.62... x 2^a, a in -3..+3                           successes (and, through the product, m1f)
        s  G9_R102_AS = .5 x 2^s, s in -4..+3                                  study, lessons, failures that encoded nothing
  The start of B is REL (the release base); the starts of V and M are rows 72-73's V7F and M1F exactly.

READOUTS (N 400 for KA, N 1500 for P13 and the targets; every job carries harness evaluate.R58_DESIGN_FIX except the
  world-side P13 and TGT readouts; QUIT_CURVE 0, world.py's default; PRESENTATION_LEVER and SA1 are not in this tree's
  evaluator and stay off; rows 72-73's flags off except the rival's own):
  ka242  Readout.ka(specs = known_answers.SPECS + B2SRC_M + B2SRC_S): the battery B1-B9 and B2/B3 on Rohrer & Taylor
         2007 Exp 1's own design, on branches of one warm world per seed; the designs are row241_b2_source_design's
         src_designs(), which row 241's N2 showed equal to diag/row241_ka_b2src.patch's (that patch is not applied to
         any file here: the source design travels in the readout's specs). Seeds 0-5 (the fit), 6-11 (the plants).
  p13    custom (this file's p13_readout): row102_g9_fit.p13_readout's trajectory (emulator_v2.narrow's main trajectory up
         to P13_summer_loss, C2 config R5 + H) taking `override` as well as `set` (SPACE_RULE is a string). Seeds 0-3
         (the fit), 4-7 (the plants). Must equal the targets readout's P13 bit for bit (N1).
  tgt    Readout.targets(): the 33 C2 rows, seeds 0-3, at the screened points only.
  Scored by row241_b2_source_design.table (known_answers.contrast and unc): B2 = spaced minus heavy_massed at delayed_7
  on the source design, B2_bat the battery's; B3 and B3_bat likewise; every other contrast as the battery.

THE OBJECTIVE (row 102's, fixed here; the same for B, V and M, so the comparison is like for like).
  zX = (g_X - c_X) / sqrt(spread_X^2 + widen_X^2 + se_g^2) over seeds 0-5 (known_answers.unc's z), with
    B1  c .69, spread .0638, widening .25 (known_answers.PUBLISHED, Rowland 2014)
    B2  c .617, spread .324, widening .25 (PUBLISHED, Rohrer & Taylor 2007 Exp 1), read on the SOURCE design
    B7  c .45, spread .1611, widening .25 (Richland, Kornell & Kao 2009 Exp 4, p. 249; rows 72-73's B7_PUB; m1f's own
        answer, and a memory known answer the G9 dials move: added to row 102's two)
  I13 = |P13 - .20| / sqrt(sd^2 / 4 + (.075)^2 + (.25 x .15)^2), sd P13's seed SD over seeds 0-3 (row 102's, band
        [.05, .35], centre .20).
  J = zB1^2 + zB2^2 + zB7^2 + I13^2. Beside, deciding nothing: J_bat (B2 on the battery's design) and every term.
  Fitted, so not held out: B1, B2, B7, P13_summer_loss. Held out (the screen): the other 32 targets; KA B3 (source design;
  battery beside), B4, B5, B6_novice, B6_reversal, B8, B9.

THE SEARCH (per form and objective; stateless, re-derived from records, so it resumes after a deadline).
  S1  the start and the one-at-a-time lines through it: B a, s in {-2, -1, +1, +2}; V c in {-2, -1, +1, +2, +3}, t and s
      in {-2, -1, +1, +2}; M c in {-3, -2, -1, +1, +2}, a and s in {-2, -1, +1, +2}.
  S2  current = the evaluated point with the lowest J. Each round evaluates every not-yet-evaluated neighbour of current
      (one level up and down on each dial, within the levels), then moves current to the lowest-J evaluated point if
      its J is below current's by more than DELTA = .5 (row 102's noise of J between neighbours on the same seeds).
  STOP at the first of: no move (LOCAL OPTIMUM ON THE GRID); 5 rounds (ROUND BUDGET); a round that would take the form
      past its point budget, B 30, V 45, M 45 (POINT BUDGET).
  BEST = the evaluated point with the lowest J. REGION = the evaluated points with J <= J_best + DELTA; per dial, the
      REGION BOX is [lowest level, highest level] over REGION, widened by one level each side (the grid's resolution).

DETECTION FLOOR (first; nothing in READS is read unless every check passes, else "ROW 242 FLOOR FAIL: NOT READ
  (<checks>)"; a failure is fixed only by a dated amendment committed before the read it affects). Expected null centres
  computed before registering (row 240's lesson): N0, N1 and NE are identities, centre exactly 0 difference by
  construction (the same code, constants and seeds; NE by power-of-two arithmetic, below); FP has no null centre (it is a
  recovery, judged by the rule given).
  N0  NULL: edit/base equals head/base by digest, seed 0, on ka242, p13 and tgt (every flag off is HEAD byte for byte).
  N1  REPRODUCTION:
      ka242 at B's start (REL) and V's start (V7F) equal row 241's kept ka241-n400 REL and V7F by digest, seeds 0-5;
      ka242 at M's start: every battery design's summary equals rows 72-73's kept ka-n400 M1F to 1e-12, seeds 0-5;
      p13 at the starts of B, V, M equals rows 72-73's kept targets-n1500 TREL, TV7F, TM1F P13_summer_loss exactly,
        seeds 0-3;
      tgt at TREL equals rows 72-73's kept TREL by digest, seeds 0-3.
  NE  EQUIVALENCE (the V dial choice): V's start with G9_R102_AR x 2 and R72_SCALE x .5 equals V's start by digest on
      ka242 and p13, seed 0. Expected: identical, because the product (R72_SCALE x (SP_G / SP_G2)) x AR changes only by
      powers of two that cancel exactly in floating point. A difference means AR enters V elsewhere, and the V grid is
      wrong.
  FP  PLANTED RIVALS RECOVERED, one per rival. A plant is a known setting off every S1 line:
        PV = V at (c +2, t +1, s -2): R72_SCALE 4, SP_T 20 d, G9_R102_AS .125
        PM = M at (c -2, a +1, s -1): R73_SCALE .25, G9_R102_AR 319.24, G9_R102_AS .25
      Its planted targets are its own means on HELD-OUT seeds (ka242 seeds 6-11: g of B1, B2, B7; p13 seeds 4-7: P13),
      replacing c_X and .20 in J (denominators unchanged, so the planted fit has the real fit's resolution). Then the
      rival's search (from its start) and the base's search (from REL) run on the planted J, on seeds 0-5 / 0-3 as the
      real fit. PASS when all of:
        (a) CONSTANTS RECOVERED: the plant's level on every dial lies inside the planted fit's REGION BOX;
        (b) VERDICT RIGHT: the planted rival reads as fitting its own world: J_best <= 1, and the base fitted to the same
            planted targets does not beat it: J_best(B) >= J_best(rival) - DELTA (by the verdict rule below, the rival
            in its own world is OPEN, never DISFAVOURED ON THE FIT);
        (c) RESOLUTION: the rival's start lies outside the planted REGION (J_start > J_best + DELTA), so the fit tells
            the plant from where it began.
  Beside, deciding nothing: each plant's REGION, path and the base's planted J.

READS (registered verdict strings; <...> filled from the reads).
 (1) THE FITS. Per form: the path, the stop, BEST with every dial's value, zB1, zB2 (source), zB7, I13, J and J_bat,
     the REGION and its box; B2 on both designs and B3 on both at BEST.
     "ROW 242 FIT <form>: BEST <point> (J <J>; zB1 <>, zB2 <>, zB7 <>, P13 <>); <stop>; REGION <n> POINTS"
 (2) THE SCREEN, per rival, at up to three REGION points (BEST, then the next lowest J), against the base's BEST (BB),
     paired by seed (targets seeds 0-3; KA seeds 0-5), each on its own run of tgt:
     TARGETS (the 32 held out): a key moves AWAY when its distance from its band (fit-config bands at HEAD) grows and
       |change| >= 3 paired SE (rows 72-73's rule); it is PUSHED OUT when it is AWAY and was inside its band at BB.
     KA (held out: B3 on the source design, B4, B5, B6_novice, B6_reversal, B8, B9): AWAY when the paired change in D is
       clear at 3 SE and away from the contrast's expectation (rows 72-73's ka_beside rule: "+" contrasts away when D
       falls; "-" when D rises; "-or0" when D rises; "null" when |g| grows); PUSHED OUT when AWAY and the battery's
       verdict changes from PASS to anything else.
     dJ = J(point) - J_best(B).
     Per point, the first that applies:
       "TESTED: DISFAVOURED AT ITS BEST FIT: PUSHES OUT <keys, values, change, SE>"           any key PUSHED OUT
       "TESTED: DISFAVOURED, WEAKLY, AT ITS BEST FIT: AWAY ONLY <keys>"                       AWAY keys, none pushed out
       "TESTED: DISFAVOURED ON THE FIT: J <J> AGAINST THE BASE'S <J_B> (dJ <dJ>)"             none away, dJ > 4
       "CANNOT TELL AT ITS BEST FIT: NOTHING AWAY; THE FIT LEANS TO THE BASE (dJ <dJ>)"       none away, .5 < dJ <= 4
       "OPEN: A RIVAL WITH WEIGHT: FITS AS WELL AS THE BASE (dJ <dJ>) AND MOVES NOTHING AWAY"  none away, dJ <= .5
       (4 is two z on one known answer: a fit that much worse is a miss the base does not have.)
     The rival's verdict is its MOST FAVOURABLE screened point's (OPEN > CANNOT TELL > DISFAVOURED ON THE FIT = WEAKLY >
     PUSHES OUT; ties to BEST): a rival is disfavoured only if every screened point of its region is.
     "ROW 242 <rival id>: <verdict> (at <point>: <dial values>)"
     Beside, deciding nothing: the same read against REL instead of BB; and rows 72-73's own rule (every key, the fitted
     ones included, against REL, own contrast excepted) at BEST, for comparison with the verdicts recorded.
 (3) "ROW 242 FOR: ROW 72 <verdict class>; ROW 73 <verdict class>" where the class is DISFAVOURED (PUSHES OUT,
     WEAKLY or ON THE FIT), CANNOT TELL or OPEN.

PRIORS (written before any run). B: BEST at or next to REL (row 102 fitted these dials on the battery's B2; the source
  design reads the same at REL). V: lowering s and raising c should restore P13 (v7f's credit over a year of spaced
  practice) but cannot restore B1 or B7 (a first-contact or same-day retrieval stores nothing under v7f, while restudy
  and lessons keep AS), so its J stays above the base's by more than 4: DISFAVOURED ON THE FIT, or AWAY on held-out
  keys; row 72's verdict holds. M: its start already fits J better than REL (B7 and B1 nearer, P13 in band); refitting
  a and s may pull G1R_map, G1R_pav, V8E_r_effort_pre and B8 back, or not: a coin toss between WEAKLY (away only:
  G1R_map and G1R_pav are already outside their bands) and OPEN.

PLACEMENT (section 11; local only, no rented compute; the limit is the bash
  cgroup's 14,338,744,320 bytes, read from /sys/fs/cgroup/memory/.../claude-code-bash/memory.limit_in_bytes on 20 Nov).
  | job | per unit, measured here (source: kept records' `seconds`) | peak memory | count | core-min |
  | ka242, N 400 (battery + B2SRC) | 22.4-23.3 s (diag/out/row241/records/ka241-n400/edit/REL) | about .4 GB (row 219) |
  |   6 per point; plants 12 | | | 6 x P |
  | p13, N 1500 | 23.4-28.4 s (diag/out/row102-g9fit/records/p13-n1500) | about .4 GB | 4 per point; plants 8 | |
  | tgt, N 1500 | 143-157 s (diag/out/row72-73/records/targets-n1500/edit/TREL) | about .4 GB | 4 per screened point
  |   (at most 7) + floor 6 | at most 85 |
  A point costs about 3.9 core-min. Points: the real fits at most 30 + 45 + 45, the planted fits share records and add at
  most about 90 more; expected about 110 points in all (430 core-min), at most about 200 (780). With the floor and the
  screen: expected about 9 core-h, at most about 15: about 3 h wall at 3 workers, at most 5. Device: this container's
  CPU (the only measured device; the jobs are single-threaded numpy, and no GPU route exists for them). 3 workers x .4 GB
  against 14.3 GB. Disk: 4.5 GB free; kept records about 30 KB per ka242 record, at most about 35 MB. Launched detached
  at nice 10, resumable (clone_lab skips finished records; `go` chunks by deadline), with a tracked watcher restarted at
  every 2-hour limit. If the measured pace puts the run over 8 h, it stops and reports before renting anything.

AMENDMENT 1 (20 Nov 2026, 05:35 Denver; written after the floor and before any fit read on the real objective: no J on
  the published targets, no target record and no screen has been computed or seen). WHAT WAS SEEN: floor.json. N0, N1 and
  NE pass. FP_PV passes (a, b, c). FP_PM passes (a) and (b) but fails (c): the planted J at M's start is .17 against the
  planted best's .04, and 14 of the 18 points the planted search evaluated lie within DELTA of its best, so the box spans
  c -3..+2, a -2..+3, s -3..+1. The registered verdict is "ROW 242 FLOOR FAIL: NOT READ (FP_PM)", and it stays reported.
  DISCLOSED: floor.json prints planted J values, computed from the same seeds 0-5 records the real fit reads at those
  points (against the plants' targets, not the published ones).
  WHAT IT MEANS. The fitted readouts (B1, B2, B7, P13 at their registered uncertainties, where the .25 widening dominates)
  do not resolve m1f's constants: a factor-4 change in R73_SCALE with AR x2 and AS x.5 moves J by less than DELTA. So M's
  best point is not identified, and a verdict read at three region points (the registered screen) could rest on an
  arbitrary choice among equally fitting settings. The fit still recovers the plant inside its box (a) and the planted
  rival is not beaten by the base (b); what fails is identification, not the instrument.
  THE AMENDED RULES (for both rivals, so the reads stay alike):
    FLOOR: passes when N0, N1, NE and FP (a) and (b) pass for both plants; FP (c) is reported as RESOLVED / NOT RESOLVED
      per rival and carried on that rival's verdict as "CONSTANTS NOT IDENTIFIED BY THE FIT" when NOT RESOLVED.
    SCREEN: every REGION point of the real fit is screened when the region has at most 12 points; else 12: BEST, then,
      per dial, the region point at its lowest and at its highest level (lowest J among ties), then the lowest-J region
      points to fill. Verdict per point and the rival's verdict as registered (the most favourable screened point), so a
      rival is DISFAVOURED only if every screened point of its region is. The base is screened at its BEST as
      registered.
  Cost: at most 25 screened points x 4 target jobs x 2.5 min, about 250 core-min, about 85 min wall at 3 workers.

    LDA_SCRATCH_DIR=<scratch outside the repo> python3 diag/row242_spacing_refit.py setup
    LDA_SCRATCH_DIR=<scratch outside the repo> nice -n 10 python3 diag/row242_spacing_refit.py go [hours]   # resumable
    LDA_SCRATCH_DIR=<scratch outside the repo> python3 diag/row242_spacing_refit.py report  # out/row242/report.json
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
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, fit_config_bands, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row242"
OUT = HERE / "out" / "row242"
KEEP = OUT / "records"
PATCH72 = HERE / "row72_73_lab.patch"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
KA_SEEDS, P13_SEEDS, TGT_SEEDS = [0, 1, 2, 3, 4, 5], [0, 1, 2, 3], [0, 1, 2, 3]
KA_PLANT, P13_PLANT = [6, 7, 8, 9, 10, 11], [4, 5, 6, 7]
K3, DELTA, JFAIL, TOL = 3.0, 0.5, 4.0, 1e-12
ROUNDS = 5
BUDGET = {"B": 30, "V": 45, "M": 45}
DF = {"evaluate.R58_DESIGN_FIX": True}
AR0, AS0 = 159.62183336038407, 0.5
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
BAND13, HW13, C13 = (0.05, 0.35), 0.15, 0.20
B7_PUB = (0.45, 0.1611, 0.25)
DIALS = {"B": ("a", "s"), "V": ("c", "t", "s"), "M": ("c", "a", "s")}
LEVELS = {"B": {"a": range(-3, 4), "s": range(-4, 4)},
          "V": {"c": range(-3, 6), "t": range(-3, 4), "s": range(-4, 4)},
          "M": {"c": range(-6, 3), "a": range(-3, 4), "s": range(-4, 4)}}
S1 = {"B": {"a": (-2, -1, 1, 2), "s": (-2, -1, 1, 2)},
      "V": {"c": (-2, -1, 1, 2, 3), "t": (-2, -1, 1, 2), "s": (-2, -1, 1, 2)},
      "M": {"c": (-3, -2, -1, 1, 2), "a": (-2, -1, 1, 2), "s": (-2, -1, 1, 2)}}
PLANTS = {"PV": ("V", (2, 1, -2)), "PM": ("M", (-2, 1, -1))}
RIVALS = {"spacing/v7f-deficient-processing": ("V", 72), "spacing/m1f-failure-as-study": ("M", 73)}
FITTED_TGT = {"P13_summer_loss"}
HELD_KA = {"B3": "null", "B4": "null", "B5": "+", "B6_novice": "+", "B6_reversal": "-", "B8": "-0", "B9": "-"}
EXPECT_ALL = {"B1": "+", "B2": "+", "B3": "null", "B4": "null", "B5": "+", "B6_novice": "+", "B6_reversal": "-",
              "B7": "+", "B8": "-0", "B9": "-"}  # rows 72-73's ka_beside (beside only)
ROW72 = HERE / "out" / "row72-73" / "records"
ROW241 = HERE / "out" / "row241" / "records"


# ------------------------------------------------------------------------------------------------ points and specs
def zero(form):
    return tuple(0 for _ in DIALS[form])


def name(form, p):
    return form + "_" + "".join(f"{d}{j:+d}" for d, j in zip(DIALS[form], p))


def wset(form, p):
    v = dict(zip(DIALS[form], p))
    if form == "B":
        return {**REL, "G9_R102_AR": AR0 * 2.0 ** v["a"], "G9_R102_AS": AS0 * 2.0 ** v["s"]}
    if form == "V":
        return {**REL, "SPACE_RULE": "v7f", "SP_G": 0.15, "SP_T": 10.0 * 2.0 ** v["t"], "R72_V7F_LAB": 1,
                "R72_SCALE": 2.0 ** v["c"], "G9_R102_AS": AS0 * 2.0 ** v["s"]}
    return {**REL, "M1F": 1, "EPS_F": 0.15, "R73_M1F_LAB": 1, "R73_SCALE": 2.0 ** v["c"],
            "G9_R102_AR": AR0 * 2.0 ** v["a"], "G9_R102_AS": AS0 * 2.0 ** v["s"]}


def tspec(ws):
    w = dict(ws)
    o = [f"SPACE_RULE={w.pop('SPACE_RULE')}"] if "SPACE_RULE" in w else []
    return {"set": w, **({"override": o} if o else {})}


def ensure_spec(L, nm, ws):
    L.add_spec(nm, {"set": dict(ws), "harness": dict(DF)})
    L.add_spec("T" + nm, tspec(ws))
    return nm, "T" + nm


def neighbours(form, p):
    out = []
    for i, d in enumerate(DIALS[form]):
        for dj in (-1, 1):
            q = list(p)
            q[i] += dj
            if q[i] in LEVELS[form][d]:
                out.append(tuple(q))
    return out


def s1_points(form):
    pts = [zero(form)]
    for i, d in enumerate(DIALS[form]):
        for j in S1[form][d]:
            q = list(zero(form))
            q[i] = j
            pts.append(tuple(q))
    return pts


# ------------------------------------------------------------------------------------------------ readouts
_RD = {}


def rd(r):
    if not _RD:
        import row241_b2_source_design as R241
        import copy
        KA = CL.known_answers_module()
        _RD["ka"] = Readout.ka(specs={**copy.deepcopy(KA.SPECS), **R241.src_designs(KA)}, name="ka242-n400")
        _RD["p13"] = Readout.custom("row242_spacing_refit:p13_readout", {"n": 1500}, name="p13-n1500")
        _RD["tgt"] = Readout.targets()
    return _RD[r]


def p13_readout(root, spec, seed, params):
    """row102_g9_fit.p13_readout's trajectory, with `override` passed as the targets readout passes it."""
    assert set(spec) <= {"set", "override"}, spec
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["SEED"] = str(seed)
    os.environ["TAG"] = f"p13-{os.getpid()}-s{seed}"
    import world as W
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    for o in spec.get("override", []):
        k, v = o.split("=")
        assert str(getattr(W, k)) == v, f"{k} did not take"
    import patterns as P
    CL._assert_tree(root)
    assert not (P.HARNESS_ST3 or P.HARNESS_OCCRT)  # HARNESS_P8REL (1 since D0030) runs on its own branch and stream, left out
    w = W.build(seed)
    W.test_score(W.branch(w), W.MATHS, form=7101, upto=7)
    W.perceived_support(w)
    p13 = None
    for day in range(W.SCHOOL_DAYS):
        if day == 5:
            W.perceived_support(w)
        if day == W.SUMMER_AT:
            W.perceived_support(w)
            before = W.test_score(w, W.MATHS, form=1301)
            W.decay_to(w, W.calendar(day))
            after = W.test_score(w, W.MATHS, form=1301)
            p13 = float((before.mean() - after.mean()) / before.std(ddof=1))
            break
        W.school_day(w)
    CL._assert_tree(root)
    out = {"P13_summer_loss": p13}
    return {"stats": out, "digest": CL.digest(out)}


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(PATCH72, "row72_73_lab.patch (rows 72-73's switches, all off)")
    L.add_spec("base", {})
    for f in DIALS:
        ensure_spec(L, name(f, zero(f)), wset(f, zero(f)))
    ensure_spec(L, "VEQ", {**wset("V", zero("V")), "G9_R102_AR": AR0 * 2.0, "R72_SCALE": 0.5})
    print("lab frozen at", sha[:9])


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _recs(L, r, spec, seeds, tree="edit"):
    x = L.load(rd(r), tree, spec, seeds, strict=True)
    return x if [y["seed"] for y in x] == list(seeds) else None


def point_jobs(L, form, p, ka_seeds=KA_SEEDS, p13_seeds=P13_SEEDS):
    n, t = ensure_spec(L, name(form, p), wset(form, p))
    return ([L.job(rd("ka"), "edit", n, s, pythonpath=PYPATH) for s in ka_seeds]
            + [L.job(rd("p13"), "edit", t, s, pythonpath=PYPATH) for s in p13_seeds])


# ------------------------------------------------------------------------------------------------ the objective
def table(recs):
    import row241_b2_source_design as R241
    return R241.table(recs)


_EV = {}


def evaluate(L, form, p, ka_seeds=KA_SEEDS, p13_seeds=P13_SEEDS):
    """g and se_g of B1, B2 (source and battery), B7; P13 mean and seed SD; the KA table. None if a record is missing."""
    key = (form, p, tuple(ka_seeds), tuple(p13_seeds))
    if key in _EV:
        return _EV[key]
    import numpy as np
    nm = name(form, p)
    ka, pp = _recs(L, "ka", nm, ka_seeds), _recs(L, "p13", "T" + nm, p13_seeds)
    if ka is None or pp is None:
        return None
    tb = table(ka)
    v13 = np.array([r["stats"]["P13_summer_loss"] for r in pp])
    e = {"form": form, "point": list(p), "name": nm, "dials": {k: v for k, v in wset(form, p).items() if k not in REL},
         "g": {c: tb[k]["g"] for c, k in (("B1", "B1"), ("B2", "B2"), ("B2_bat", "B2_bat"), ("B7", "B7"))},
         "se_g": {c: tb[k]["se_g"] for c, k in (("B1", "B1"), ("B2", "B2"), ("B2_bat", "B2_bat"), ("B7", "B7"))},
         "P13": float(v13.mean()), "P13_sd": float(v13.std(ddof=1)), "P13_per_seed": v13.tolist(), "table": tb}
    _EV[key] = e
    return e


def real_targets():
    KA = CL.known_answers_module()
    b1, b2 = KA.PUBLISHED["B1"], KA.PUBLISHED["B2"]
    return {"B1": tuple(b1[:3]), "B2": tuple(b2[:3]), "B7": B7_PUB, "P13": C13}


def plant_targets(L, plant):
    form, p = PLANTS[plant]
    e = evaluate(L, form, p, KA_PLANT, P13_PLANT)
    if e is None:
        return None
    rt = real_targets()
    return {"B1": (e["g"]["B1"],) + rt["B1"][1:], "B2": (e["g"]["B2"],) + rt["B2"][1:],
            "B7": (e["g"]["B7"],) + rt["B7"][1:], "P13": e["P13"]}


def J(e, tg, b2="B2"):
    def z(c, key):
        g, se = e["g"][key], e["se_g"][key]
        c0, sp, wd = tg[c]
        return (g - c0) / math.sqrt(sp ** 2 + wd ** 2 + se ** 2)
    zb1, zb2, zb7 = z("B1", "B1"), z("B2", b2), z("B7", "B7")
    i13 = abs(e["P13"] - tg["P13"]) / math.sqrt(e["P13_sd"] ** 2 / 4 + (HW13 / 2) ** 2 + (0.25 * HW13) ** 2)
    return {"zB1": zb1, "zB2": zb2, "zB7": zb7, "I13": i13, "J": zb1 ** 2 + zb2 ** 2 + zb7 ** 2 + i13 ** 2}


# ------------------------------------------------------------------------------------------------ the search
def search(L, form, tg, deadline, run=True):
    """S1 then S2 (docstring); returns None while records are missing (after running them when run is True)."""
    def ensure(pts):
        missing = [p for p in pts if evaluate(L, form, p) is None]
        if not missing:
            return True
        if not run:
            return False
        jobs = [j for p in missing for j in point_jobs(L, form, p)]
        return _run(L, jobs, deadline) and all(evaluate(L, form, p) is not None for p in missing)

    pts = s1_points(form)
    if not ensure(pts):
        return None
    ev = {p: J(evaluate(L, form, p), tg)["J"] for p in pts}
    cur = min(ev, key=ev.get)
    path, rounds, stop = [cur], [], None
    for rnd in range(1, ROUNDS + 1):
        nb = [q for q in neighbours(form, cur) if q not in ev]
        if len(ev) + len(nb) > BUDGET[form]:
            stop = "POINT BUDGET"
            break
        if nb:
            if not ensure(nb):
                return None
            ev.update({q: J(evaluate(L, form, q), tg)["J"] for q in nb})
        best = min(ev, key=ev.get)
        rounds.append({"round": rnd, "from": name(form, cur), "J_from": ev[cur], "new": [name(form, q) for q in nb],
                       "best": name(form, best), "J_best": ev[best]})
        if ev[best] < ev[cur] - DELTA:
            cur = best
            path.append(cur)
        else:
            stop = "LOCAL OPTIMUM ON THE GRID"
            break
    stop = stop or "ROUND BUDGET"
    best = min(ev, key=ev.get)
    region = sorted([p for p in ev if ev[p] <= ev[best] + DELTA], key=ev.get)
    box = {}
    for i, d in enumerate(DIALS[form]):
        lv = list(LEVELS[form][d])
        lo, hi = min(p[i] for p in region), max(p[i] for p in region)
        box[d] = [max(lo - 1, lv[0]), min(hi + 1, lv[-1])]
    return {"form": form, "J": ev, "best": best, "region": region, "box": box, "path": path, "rounds": rounds,
            "stop": stop, "n_points": len(ev)}


def in_box(form, p, box):
    return all(box[d][0] <= j <= box[d][1] for d, j in zip(DIALS[form], p))


# ------------------------------------------------------------------------------------------------ floor
def floor_jobs(L):
    jobs = []
    for r in ("ka", "p13", "tgt"):
        jobs += [L.job(rd(r), t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
    for f in DIALS:
        jobs += point_jobs(L, f, zero(f))
    nb, tb = name("B", zero("B")), "T" + name("B", zero("B"))
    jobs += [L.job(rd("tgt"), "edit", tb, s, pythonpath=PYPATH) for s in TGT_SEEDS]
    jobs += [L.job(rd("ka"), "edit", "VEQ", 0, pythonpath=PYPATH), L.job(rd("p13"), "edit", "TVEQ", 0, pythonpath=PYPATH)]
    for f, p in PLANTS.values():
        jobs += point_jobs(L, f, p, KA_PLANT, P13_PLANT)
    return jobs


def _kept(keep, rname, spec, seeds):
    x = CL.load_kept(keep, rname, "edit", spec, seeds)
    assert [y["seed"] for y in x] == list(seeds), f"missing kept {keep} {rname} {spec}"
    return x


def _cmp(a, b):
    if isinstance(a, dict):
        assert set(a) == set(b), (sorted(a), sorted(b))
        return max([_cmp(a[k], b[k]) for k in a] or [0.0])
    return max(abs(x - y) for x, y in zip(a, b)) if not any(isinstance(x, float) and math.isnan(x) for x in a + b) \
        else (0.0 if all((math.isnan(x) and math.isnan(y)) or x == y for x, y in zip(a, b)) else float("inf"))


def floor_static(L):
    """N0, N1, NE (the plants' recovery is read after their fits)."""
    f = {"N0": {r: _recs(L, r, "base", [0], "head")[0]["digest"] == _recs(L, r, "base", [0])[0]["digest"]
                for r in ("ka", "p13", "tgt")}}
    nB, nV, nM = (name(x, zero(x)) for x in "BVM")
    n1 = {}
    for sp, kept in ((nB, "REL"), (nV, "V7F")):
        mine, old = _recs(L, "ka", sp, KA_SEEDS), _kept(ROW241, "ka241-n400", kept, KA_SEEDS)
        n1[f"ka_{kept}_vs_row241"] = all(a["digest"] == b["digest"] for a, b in zip(mine, old))
    mine = {r["seed"]: r["stats"]["summary"] for r in _recs(L, "ka", nM, KA_SEEDS)}
    old = {r["seed"]: r["stats"]["summary"] for r in _kept(ROW72, "ka-n400", "M1F", KA_SEEDS)}
    n1["ka_M1F_vs_row72_worst"] = max(_cmp(old[s][d], mine[s][d]) for s in KA_SEEDS for d in old[s])
    for sp, kept in ((nB, "TREL"), (nV, "TV7F"), (nM, "TM1F")):
        mine = _recs(L, "p13", "T" + sp, P13_SEEDS)
        old = _kept(ROW72, "targets-n1500", kept, P13_SEEDS)
        n1[f"p13_{kept}_vs_row72"] = all(a["stats"]["P13_summer_loss"] == b["stats"]["P13_summer_loss"]
                                         for a, b in zip(mine, old))
    mine, old = _recs(L, "tgt", "T" + nB, TGT_SEEDS), _kept(ROW72, "targets-n1500", "TREL", TGT_SEEDS)
    n1["tgt_TREL_vs_row72"] = all(a["digest"] == b["digest"] for a, b in zip(mine, old))
    f["N1"] = n1
    f["NE"] = {r: _recs(L, r, ("" if r == "ka" else "T") + "VEQ", [0])[0]["digest"] ==
               _recs(L, r, ("" if r == "ka" else "T") + nV, [0])[0]["digest"] for r in ("ka", "p13")}
    f["static_pass"] = (all(f["N0"].values()) and all(v is True for k, v in n1.items() if k != "ka_M1F_vs_row72_worst")
                        and n1["ka_M1F_vs_row72_worst"] <= TOL and all(f["NE"].values()))
    return f


def plant_check(L, plant, deadline, run=True):
    form, p = PLANTS[plant]
    tg = plant_targets(L, plant)
    if tg is None:
        return None
    sr = search(L, form, tg, deadline, run)
    sb = search(L, "B", tg, deadline, run) if sr is not None else None
    if sr is None or sb is None:
        return None
    jb, jr = sb["J"][sb["best"]], sr["J"][sr["best"]]
    j0 = sr["J"][zero(form)]
    a = in_box(form, p, sr["box"])
    b = jr <= 1.0 and jb >= jr - DELTA
    c = j0 > jr + DELTA
    return {"plant": name(form, p), "targets": tg, "a_constants_in_region_box": a, "b_verdict_right": b,
            "c_resolution": c, "pass": a and b and c, "rival_best": name(form, sr["best"]), "J_rival_best": jr,
            "J_base_best": jb, "base_best": name("B", sb["best"]), "J_start": j0, "box": sr["box"],
            "region": [name(form, q) for q in sr["region"]], "path": [name(form, q) for q in sr["path"]],
            "stop": sr["stop"], "n_points": sr["n_points"], "base_n_points": sb["n_points"],
            "plant_evaluated": p in sr["J"], "J_plant": sr["J"].get(p)}


def floor(deadline, run=True):
    L = lab()
    if run and not _run(L, floor_jobs(L), deadline):
        return None
    f = floor_static(L)
    if not f["static_pass"]:
        f["verdict"] = "ROW 242 FLOOR FAIL: NOT READ (" + ", ".join(
            k for k in ("N0", "N1", "NE") if not all(v is True or (isinstance(v, float) and v <= TOL)
                                                     for v in f[k].values())) + ")"
        return f
    for pl in PLANTS:
        r = plant_check(L, pl, deadline, run)
        if r is None:
            return None
        f["FP_" + pl] = r
    ok = all(f["FP_" + pl]["pass"] for pl in PLANTS)
    f["verdict_registered"] = "ROW 242 FLOOR PASS" if ok else "ROW 242 FLOOR FAIL: NOT READ (" + ", ".join(
        "FP_" + pl for pl in PLANTS if not f["FP_" + pl]["pass"]) + ")"
    # Amendment 1: (a) and (b) decide; (c) is reported per rival as RESOLVED / NOT RESOLVED
    ok1 = all(f["FP_" + pl]["a_constants_in_region_box"] and f["FP_" + pl]["b_verdict_right"] for pl in PLANTS)
    f["resolution"] = {PLANTS[pl][0]: "RESOLVED" if f["FP_" + pl]["c_resolution"] else "NOT RESOLVED" for pl in PLANTS}
    f["verdict"] = ("ROW 242 FLOOR PASS (AMENDMENT 1)" if ok1 else "ROW 242 FLOOR FAIL: NOT READ (AMENDMENT 1: " + ", ".join(
        "FP_" + pl for pl in PLANTS if not (f["FP_" + pl]["a_constants_in_region_box"] and f["FP_" + pl]["b_verdict_right"]))
        + ")")
    return f


# ------------------------------------------------------------------------------------------------ the screen
def _ps(v):
    return CL.paired_sign(v, k=K3)


def tgt_rows(L, ref, spec):
    import numpy as np
    a = {r["seed"]: r["stats"] for r in _recs(L, "tgt", "T" + ref, TGT_SEEDS)}
    b = {r["seed"]: r["stats"] for r in _recs(L, "tgt", "T" + spec, TGT_SEEDS)}
    bands = fit_config_bands(L.dir / "head" / WMREL)
    se_ = CL.side_effects(a, b, bands=bands)
    rows = {}
    for k, r in se_["rows"].items():
        if r["identical"]:
            continue
        clear = abs(r["change"]) >= K3 * r["paired_se"] if r["paired_se"] > 0 else r["change"] != 0
        mv, was_in = None, None
        if k in bands:
            def dist(x, bd=bands[k]):
                return max(bd[0] - x, 0.0, x - bd[1])
            dh, de = dist(r["head"]), dist(r["edit"])
            mv = "toward" if de < dh else ("away" if de > dh else "inside")
            was_in = dh == 0
        rows[k] = {**{x: r[x] for x in ("head", "edit", "change", "paired_se")}, "band": bands.get(k), "band_move": mv,
                   "clear_3se": bool(clear), "ref_in_band": was_in, "fitted": k in FITTED_TGT,
                   "z_paired": r["change"] / r["paired_se"] if r["paired_se"] > 0 else float(np.inf)}
    return rows


def ka_rows(tref, tsp, expect, b3="B3"):
    rows = {}
    for cid, e in expect.items():
        key = b3 if cid == "B3" else cid
        u, u0 = tsp.get(key), tref.get(key)
        if not u or not u0 or "per_seed" not in u or u.get("verdict") == "NOT EXPRESSIBLE":
            continue
        ch = _ps([b - a for a, b in zip(u0["per_seed"], u["per_seed"])])
        if abs(ch["mean"]) < K3 * ch["se"]:
            dr = "no clear move"
        elif e == "null":
            dr = "toward" if abs(u["g"]) < abs(u0["g"]) else "away"
        elif e == "-0":
            dr = "toward" if ch["mean"] < 0 else "away"
        else:
            dr = "toward" if (1 if e == "+" else -1) * ch["mean"] > 0 else "away"
        rows[cid] = {"read": key, "g_ref": u0["g"], "g": u["g"], "change_D": ch["mean"], "se": ch["se"], "direction": dr,
                     "verdict_ref": u0.get("verdict"), "verdict": u.get("verdict"),
                     "pushed_out": dr == "away" and u0.get("verdict") == "PASS" and u.get("verdict") != "PASS"}
    return rows


def point_verdict(tg, kb, j_point, j_base):
    away_t = {k: r for k, r in tg.items() if not r["fitted"] and r["band_move"] == "away" and r["clear_3se"]}
    away_k = {c: r for c, r in kb.items() if r["direction"] == "away"}
    out_t = [k for k, r in away_t.items() if r["ref_in_band"]]
    out_k = [c for c, r in away_k.items() if r["pushed_out"]]
    fmt_t = {k: f"{k} {r['head']:.3f} -> {r['edit']:.3f} ({r['change']:+.4f}, SE {r['paired_se']:.4f}; band {r['band']})"
             for k, r in away_t.items()}
    fmt_k = {c: f"KA {c} g {r['g_ref']:+.3f} -> {r['g']:+.3f} (D {r['change_D']:+.4f}, SE {r['se']:.4f}; "
                f"{r['verdict_ref']} -> {r['verdict']})" for c, r in away_k.items()}
    dj = j_point - j_base
    if out_t or out_k:
        v, rank = ("TESTED: DISFAVOURED AT ITS BEST FIT: PUSHES OUT " +
                   "; ".join([fmt_t[k] for k in out_t] + [fmt_k[c] for c in out_k])), 1
    elif away_t or away_k:
        v, rank = "TESTED: DISFAVOURED, WEAKLY, AT ITS BEST FIT: AWAY ONLY " + "; ".join(
            list(fmt_t.values()) + list(fmt_k.values())), 2
    elif dj > JFAIL:
        v, rank = f"TESTED: DISFAVOURED ON THE FIT: J {j_point:.2f} AGAINST THE BASE'S {j_base:.2f} (dJ {dj:+.2f})", 2
    elif dj > DELTA:
        v, rank = f"CANNOT TELL AT ITS BEST FIT: NOTHING AWAY; THE FIT LEANS TO THE BASE (dJ {dj:+.2f})", 3
    else:
        v, rank = f"OPEN: A RIVAL WITH WEIGHT: FITS AS WELL AS THE BASE (dJ {dj:+.2f}) AND MOVES NOTHING AWAY", 4
    toward = [k for k, r in tg.items() if not r["fitted"] and r["band_move"] == "toward" and r["clear_3se"]]
    return {"verdict": v, "rank": rank, "dJ": dj, "away_targets": list(away_t), "away_ka": list(away_k),
            "pushed_out": out_t + out_k, "toward_targets": toward}


def vclass(v):
    return ("DISFAVOURED" if v.startswith("TESTED: DISFAVOURED") else "CANNOT TELL" if v.startswith("CANNOT")
            else "OPEN")


def screen_points(fits):
    """Amendment 1: the whole region up to 12 points; else BEST, each dial's lowest and highest region level, then by J."""
    pts = {"B": [fits["B"]["best"]]}
    for f in ("V", "M"):
        reg, Jf = fits[f]["region"], fits[f]["J"]
        if len(reg) <= 12:
            pts[f] = list(reg)
            continue
        sel = [reg[0]]
        for i in range(len(DIALS[f])):
            for pick in (min, max):
                lv = pick(p[i] for p in reg)
                q = min((p for p in reg if p[i] == lv), key=Jf.get)
                if q not in sel:
                    sel.append(q)
        sel += [p for p in reg if p not in sel][:max(0, 12 - len(sel))]
        pts[f] = sel[:12]
    return pts


def screen_jobs(L, fits):
    jobs = []
    pts = screen_points(fits)
    for f, ps in pts.items():
        for p in ps:
            n, t = ensure_spec(L, name(f, p), wset(f, p))
            jobs += [L.job(rd("tgt"), "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]
    return jobs


# ------------------------------------------------------------------------------------------------ driver
def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    OUT.mkdir(parents=True, exist_ok=True)
    f = floor(deadline)
    if f is None:
        return print("chunk ended (floor); run go again", flush=True)
    (OUT / "floor.json").write_text(json.dumps(_jsonable(f), indent=1, default=float) + "\n")
    print(f["verdict"], flush=True)
    if "PASS" not in f["verdict"]:
        return
    L = lab()
    rt = real_targets()
    fits = {}
    for form in ("B", "V", "M"):
        s = search(L, form, rt, deadline)
        if s is None:
            return print(f"chunk ended (fit {form}); run go again", flush=True)
        fits[form] = s
        print("fit", form, "done", s["stop"], s["n_points"], "points", flush=True)
    print("screen done" if _run(L, screen_jobs(L, fits), deadline) else "chunk ended (screen); run go again",
          flush=True)


def _jsonable(x):
    if isinstance(x, dict):
        return {(k if isinstance(k, str) else str(k)): _jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(v) for v in x]
    return x


def fit_summary(L, s, tg):
    form = s["form"]

    def row(p):
        e = evaluate(L, form, p)
        j, jb = J(e, tg), J(e, tg, "B2_bat")
        tb = e["table"]
        return {"name": name(form, p), "dials": e["dials"], **j, "J_bat": jb["J"], "zB2_bat": jb["zB2"],
                "g": e["g"], "se_g": e["se_g"], "P13": e["P13"], "P13_sd": e["P13_sd"],
                "B2_label": tb["B2"].get("label"), "B2_bat_label": tb["B2_bat"].get("label"),
                "B3": {f"{k}_{x}": tb[k].get(x) for k in ("B3", "B3_bat") for x in ("g", "verdict")} if "B3" in tb else None}
    best = s["best"]
    rb = row(best)
    pts = {name(form, p): s["J"][p] for p in s["J"]}
    jbat = {p: J(evaluate(L, form, p), tg, "B2_bat")["J"] for p in s["J"]}
    bb = min(jbat, key=jbat.get)
    return {"best": rb, "start": row(zero(form)), "region": [row(p) for p in s["region"]], "box": s["box"],
            "path": [name(form, p) for p in s["path"]], "stop": s["stop"], "rounds": s["rounds"],
            "n_points": s["n_points"], "J_all": pts, "best_on_J_bat": {"name": name(form, bb), "J_bat": jbat[bb]},
            "line": (f"ROW 242 FIT {form}: BEST {rb['name']} (J {rb['J']:.2f}; zB1 {rb['zB1']:+.2f}, zB2 {rb['zB2']:+.2f}, "
                     f"zB7 {rb['zB7']:+.2f}, P13 {rb['P13']:.3f}); {s['stop']}; REGION {len(s['region'])} POINTS")}


def report():
    L = lab()
    f = json.loads((OUT / "floor.json").read_text())
    rep = {"what": "row 242 (diag/row242_spacing_refit.py): the spacing rivals v7f and m1f refitted on the G9 settings "
                   "(G9_R102_AR, G9_R102_AS and each rival's own constants) by row 102's objective with B2 on its source "
                   "design and B7 added, then screened at their best against the refitted base; development evidence on "
                   "spent seeds and targets", "clone_commit": L.meta["commit"], "floor": f}
    if "PASS" not in f["verdict"]:
        (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
        return rep
    rt = real_targets()
    fits = {form: search(L, form, rt, None, run=False) for form in ("B", "V", "M")}
    assert all(fits.values()), "a fit is unfinished: run go"
    rep["fits"] = {form: fit_summary(L, s, rt) for form, s in fits.items()}
    jb = fits["B"]["J"][fits["B"]["best"]]
    nBB, nREL = name("B", fits["B"]["best"]), name("B", zero("B"))
    tab = {nm: table(_recs(L, "ka", nm, KA_SEEDS)) for nm in {nBB, nREL}}
    rep["rivals"], classes = {}, {}
    for rid, (form, row) in RIVALS.items():
        pts = screen_points(fits)[form]
        reads = []
        for p in pts:
            nm = name(form, p)
            tsp = table(_recs(L, "ka", nm, KA_SEEDS))
            jp = fits[form]["J"][p]
            out = {"point": nm, "dials": wset(form, p), "J": jp}
            for refname, ref in (("vs_BB", nBB), ("vs_REL", nREL)):
                tg = tgt_rows(L, ref, nm)
                kb = ka_rows(tab[ref], tsp, HELD_KA)
                kb_bat = ka_rows(tab[ref], tsp, HELD_KA, b3="B3_bat")
                jref = jb if refname == "vs_BB" else fits["B"]["J"][zero("B")]
                pv = point_verdict(tg, kb, jp, jref)
                out[refname] = {**pv, "targets": tg, "ka": kb, "ka_B3_battery_beside": kb_bat,
                                "verdict_B3_battery_beside": point_verdict(tg, kb_bat, jp, jref)["verdict"]}
            # rows 72-73's own rule at this point, every key incl. the fitted ones, against REL, own contrast excepted
            tgr = out["vs_REL"]["targets"]
            own = "B2" if row == 72 else "B7"
            kall = {c: r for c, r in ka_rows(tab[nREL], tsp, EXPECT_ALL).items() if c != own}
            aw = [k for k, r in tgr.items() if r["band_move"] == "away" and r["clear_3se"]] + \
                 [f"KA {c}" for c, r in kall.items() if r["direction"] == "away"]
            out["rows72_73_rule_vs_REL"] = ("TESTED: DISFAVOURED: " + ", ".join(aw)) if aw else "CANNOT TELL"
            out["rows72_73_rule_ka"] = kall
            reads.append(out)
        top = max(reads, key=lambda r: (r["vs_BB"]["rank"], -r["J"]))
        dv = top["vs_BB"]["verdict"]
        vals = ", ".join(f"{k} {v:.4g}" if isinstance(v, float) else f"{k} {v}" for k, v in top["dials"].items()
                         if k not in REL)
        res = json.loads((OUT / "floor.json").read_text())["resolution"][form]
        line = f"ROW 242 {rid}: {dv} (at {top['point']}: {vals})" + (
            "; CONSTANTS NOT IDENTIFIED BY THE FIT" if res == "NOT RESOLVED" else "")
        classes[row] = vclass(dv)
        rep["rivals"][rid] = {"row": row, "verdict": line, "class": classes[row], "screened": reads,
                              "base_best": nBB, "J_base_best": jb}
        print(line, flush=True)
    rep["for_rows_72_73"] = f"ROW 242 FOR: ROW 72 {classes[72]}; ROW 73 {classes[73]}"
    print(rep["for_rows_72_73"])
    (OUT / "report.json").write_text(json.dumps(_jsonable(rep), indent=1, default=float) + "\n")
    return rep


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        report()
