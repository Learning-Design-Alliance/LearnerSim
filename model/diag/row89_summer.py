"""
Fix-queue row 89 (20 Nov 2026): the rival `summer/use` (out/audit/summer-use.md; world.py SUMMER_USE, default off) is
"OPEN: NEEDS A DESIGN": the only advice it changes is E1 (spaced retrieval minus massed practice at 30 days), by x0.70
in the rival screen (raw change -.005, SE .002, on the screen's base of 16 Nov). It settles as SETTLED FOR ADVICE (no
design that matters for advice separates it) or with a target that separates it. This script does the simulator half:
(1) E1 re-read on the release base, (2) the simulator's SU2 statistic against the switch, (3) a discriminating-design
search over spacing designs that span the summer break, row 28's method (emulator/discriminate_v1.py, README
"Discriminating designs") cut to one base world. DEVELOPMENT EVIDENCE ON SPENT SEEDS: a reading and a search,
not a fit, a registration or a flight. It reads no corpus and nothing unpublished. This docstring is the
pre-registration; it is committed alone, before any run of this script that computes a statistic (a smoke run at N 40
on throwaway scratch, values not printed, checked only that the engine runs). No pinned file is edited (world.py,
patterns.py, simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py are
untouched); anything to adopt is staged as a patch. is not touched.

THE RIVAL AS SCREENED. diag/rival_screen.py: SUMMER_USE 1, US_RATE 4.0, US_G 0.05 (world.py defaults). summer-use.md
calls US_RATE and US_G calibration parameters, to be fitted to SU2 (.20) and P13; the screen used them uncalibrated
(its SU2 0 -> .016, SE .001). What the switch does (world.py summer_use, read before writing this): at the first
crossing of the break (decay_to, the world's only summer, school day 180 = SUMMER_AT), each learner draws
Poisson(US_RATE exp(US_SD u - US_SD^2 / 2)) uses on its own stream [seed, 9940]; each use picks a maths component the
learner has practised (last_prac >= 0) and a uniform day of the break, restarts that component's one-store decay there
and adds US_G max(0, 1 - theta / L) to theta. Under G9 (the release base) theta's labile part is G x ret on G9's own
clock: a use adds a permanent increment and refreshes only the slow one-store decay, not the labile level. Before the
break the switch draws nothing and changes nothing, so any design wholly inside a term is bit-identical under it.
E1's own design starts at year 2 day 181, after the break, on components 5-6 that the year never taught (last_prac < 0,
so no use can land on them): the rival reaches E1 only through the anchors' state. A design that spans the break, with
the targets practised before it, lets the uses land on the targets themselves.

BASE. The release base: REL = G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1 (evaluator jobs with harness
evaluate.R58_DESIGN_FIX, as rows 108 and 72-73); rows 72 and 73's flags are not in world.py (a patch, not applied) and
stay off. Specs (evaluator and design jobs carry DF = R58_DESIGN_FIX; the T-twins carry the world constants only):
  REL / TREL       the release base
  SU  / TSU        REL + SUMMER_USE 1, US_RATE 4.0, US_G 0.05 (the rival as screened)
  SUa..SUd / T...  REL + SUMMER_USE 1 at the dial points (US_RATE, US_G) = a (4, .2), b (16, .1), c (2, .4), d (16, .4)
                   (a-c: summer-use.md rule 8's calibrated region on theta; d a large point)
  SUx              the dial point chosen by the SIG rule below (a name bound to one of SUa..SUd after the SIG reads)

CLONE. lab/clone_lab.py Lab.freeze() at the commit of this file, DEFAULT_FILES plus diag/row108_advice.py,
diag/missing_switches.py and this file; no edit (edit/ = head/). Scratch shared.paths scratch_root()/row89; records kept
in diag/out/row89/records/. Spent seeds only (clone_lab asserts it). Three workers at nice 10, one BLAS thread each.

READOUTS.
  EVS  row108_advice:eva_readout (E1-E13 with learner SDs, N 400; name evs-n400), the 16 seeds 0-16 less 12.
  SIG  missing_switches:readout_sig (patterns.main at C2 + HARNESS_IAFM, N 500, every statistic; name sig-n500): SU2
       (`SU2_share_rising`, share of learners whose expected score on form 1301 rises over the break; mean of SU_R 10
       sittings with noise common to before and after), P13_summer_loss, SU1, SU3, SU5_true_r, SU_mean_uses. TREL and
       TSU seeds 0-3; the four dial points seeds 0-1.
  DES  this file's design_readout: spacing designs that span the break (below), N 400, one warm world per job.

THE DESIGN ENGINE (one job = spec, seed, a list of designs). A world W.build(seed) at the spec's constants, advanced
  with W.school_day to each design's lesson day in increasing order (designs share it; each runs on branches). Targets:
  maths components 5 and 6 (never taught in year 1; the curriculum's last component, 4, is taught up to the break).
  Arms, on two branches of the lesson-day world (same learners), from the evaluator's own design a (a-spaced-retrieval
  compiled; its retrieval op, hints on, feedback, quitting as the evaluator), run by evaluate.run_arm (the curriculum runs
  on school days between sessions; a session whose calendar day falls inside the break is held on the first school day
  after it, as run_arm does):
    massed:  the lesson and 12 retrieval attempts per target on day 0 (E1's reference arm);
    spaced:  the lesson on day 0 and 12 / S attempts per target at each of S sessions on calendar offsets `days`.
  Checks (the evaluator's 40-item check on the targets, form 9101, workarounds.test_score_items) on branches of each
  arm's end-of-unit world (end = the last session's day, as E1): `end` (immediate); if the unit ends before the break,
  `pre` at the break's first calendar day c0 and `post` at its last + 1, c1 (the first school day back); `delayed` at
  max(end, c1) + Lpost calendar days (no school between, as the evaluator's delayed checks). The hand control H0 is
  checked at a fixed lag before the break instead.
  DESIGN SPACE: b = school days from the lesson to the break, 1-60; S sessions in {2, 3, 4, 6} (12 attempts in all);
  g = equal calendar gap between sessions, 1-28 (days = 0, g, ..., (S - 1) g); Lpost = calendar days after the later
  of the unit's end and the break's end, 0-60. Hand designs (calendar: school day 172 is calendar 240, c0 250, c1 336):
    H0  control inside the term: b 50, days 0, 2, 7, 14 (E1's), delayed 30 days after the end, before the break;
    H1  E1's schedule ending before the break: b 12, days 0, 2, 7, 14, Lpost 0 (checked on the first day back);
    H2  straddle: b 8, days 0, 7, 96, 103 (two sessions before, two in the first week back), Lpost 30;
    H3  a pre-break unit checked a month into the next year: b 30, days 0, 7, 14, 21, Lpost 30.
STATISTICS (per design and spec; means over the N 400 learners):
  g1   (spaced - massed) / pooled learner SD at `delayed`  (the advice statistic: E1's analogue)
  g2   the same at `end`
  lvm, lvs   the massed and spaced arms' `delayed` level (raw score)
  sum, sus   the massed and spaced arms' summer change, post - pre (raw), designs ending before the break only
  For a rival r against REL, per seed: Delta = stat(r) - stat(REL) (same learners and world draws: the switch has its own
  stream). Advice is read only from g1; the levels and summer changes are where a MEASUREMENT could separate the two.

SEARCH (row 28's stages, one base world: run 4's surviving region is on another base and summer/use is not among its
  switches, so the world-spread term r_world is not used; the seed term is).
  Stage 1: a Latin hypercube of 24 designs (numpy rng 20261120, one draw per dimension, integer-rounded) plus H0-H3;
    specs REL, SU, SUx at seeds 0, 1, 2. Ranking: by mean |Delta g1| (advice), and separately by the largest |z| on lvm,
    lvs, sum, sus (measurement), z = mean / (SD / sqrt(n)) over the seeds.
  Stage 2: for each rival (SU, SUx), its two best designs by |Delta g1|, and every coordinate neighbour (b +-10, S one
    step, g +-6, Lpost +-15, clipped), deduplicated against stage 1, at most 24; same specs and seeds.
  Stage 3 (the only stage verdicts are read from): per rival the three best designs of stages 1-2 by |Delta g1| and the
    best by measurement |z|, plus H0-H3, on FRESH seeds 3-10 (8). Selection inflates stage 1-2 scores; stage 3
    re-estimates on independent draws. SE per design and statistic from its own paired seed SD (df 7).

DETECTION FLOOR (first; nothing real is read unless it passes; FLOOR FAIL means NOT READ, fixed by a dated amendment).
  FN  NULL: H0 (inside the term) is identical under SU and SUx to REL on every statistic, every stage-1 seed (the switch
      draws nothing before the break); and the edit tree's base equals head's by digest on EVS seed 0.
  F1  REPRODUCTION: EVS REL seeds 0 and 1 equal row 108's kept RB records by digest (as rows 72-73's F1).
  FP  PLANT on the design readout (params hook "plant", spec REL, stage-1 designs, seeds 0-2): at the break's first
      crossing, every maths component last practised >= 21 calendar days before c0 moves 10% of the way to its limit
      (theta += .10 (L - theta)). It favours the massed arm wherever the massed arm's last practice (the lesson day)
      is >= 21 days before the break and the spaced arm's last pre-break session is not, so its predicted sign on g1 is
      negative where it acts; where no arm's targets qualify it cannot act on g1. INERT (hook "inert"): one extra draw
      from each arm's stream at its start, no other change. Named = |z| >= 4 on g1 with the pooled SD of the paired
      seed differences over the stage-1 designs (row 28's pooled form, df 2 x designs).
      FP1 the plant is named through g1 on at least one design, with a negative sign;
      FP2 no design where the plant cannot act on g1 (computed per design from its calendar: no arm qualifies, or both
          arms' last practice coincide) names it;
      FP3 the inert hook is named by no design on g1, lvm or lvs.
  FS  THE STATISTIC (item 3): SU2 under TREL is 0 on every seed (pure decay cannot raise a level), and at least one dial
      point reaches SU2 >= .10 (the band's floor): otherwise "SU2 CANNOT REACH THE BAND" and SUx is chosen as below.
  FR  RESOLUTION, at stage 3, per design read for the verdict: 3 x SE(Delta g1) <= .05 (a change of the advice margin
      would be seen). A design failing it is re-run once on seeds 11, 13-19 (16 seeds in all); if it still fails it is
      NOT READ and cannot support SETTLED.

SIG RULE FOR SUx (fixed here): among SUa-SUd, the point whose mean SU2 (seeds 0-1) is nearest .20, among points with
  SU2 >= .10 and P13 in [.05, .35]; if none has SU2 >= .10, the largest-SU2 point with P13 in [.05, .35], labelled
  BELOW BAND; if no point has P13 in band, the largest-SU2 point, labelled P13 OUT. SUx is a sensitivity: the
  registered verdict is the rival as screened (SU); SUx's reading is reported beside and decides nothing alone.

E1 RE-READ (EVS, 16 seeds, paired by seed, against REL): per rival E1's raw change, its paired SE, the per-seed g
  change (g = D / pooled learner SD, row 108's form) and its SE, and the ratio g(rival) / g(REL). Read beside the
  verdict; the screen's x0.70 was measured on another base.

ADVICE THRESHOLD AND VERDICTS (pre-registered; m = .05 SD is row 108's advice margin, a judgement):
  A design SEPARATES FOR ADVICE when, at stage 3, |Delta g1| >= .05 AND |Delta g1| >= 3 SE; or when the base's and the
  rival's g1 each settle at 3 SE (g +- 3 SE inside one class) in different classes of row 108 (ARM AHEAD g >= .05, NO
  MATERIAL DIFFERENCE |g| < .05, REFERENCE AHEAD g <= -.05).
  "ROW 89: SEPARATED FOR ADVICE: <design>: Delta g1 <x> (SE <se>); REL g1 <g>, SU g1 <g>"  (then the design is the
      target that separates the rival: a study running it);
  "ROW 89: SETTLED FOR ADVICE: no design searched separates summer/use from the base by .05 SD on spaced minus massed
      (largest |Delta g1| <x> (SE <se>) at <design>)"  (FR passes for every design read);
  "ROW 89: NOT READ: <which floor>"  (a floor failed; next: the amendment that fixes it).
  The same three strings, prefixed "SENSITIVITY (SUx = <point>, <label>):", for the dial point.
  MEASUREMENT (beside, deciding nothing for advice): per rival the design and statistic among lvm, lvs, sum, sus with
  the largest stage-3 |z|, with its Delta and SE: "MEASURABLE AT <design> / <stat>" when |z| >= 3, else "NO
  MEASUREMENT IN THE SEARCH SEES IT".
  ITEM 3: "SU2 SEES THE SWITCH: TSU - TREL <x> (SE <se>), at <SU2> against the band .10-.30" (> 0 at 3 paired SE) or
  "SU2 DOES NOT SEE THE SWITCH"; with the dial line (SU2 and P13 per point).
  PRIORS (written before any run): SU's uses are few (mean 4 over about 7 practised components) and small (.05 of the
  remaining range), and under G9 they do not refresh the labile level, so Delta g1 is small everywhere, likely
  SETTLED FOR ADVICE for SU; a use adds more to a lower theta, so where it acts it shrinks spaced minus massed
  (Delta g1 < 0). SUx is larger by about 4-30x in gain mass and may separate. SU2 under SU stays near .02.

PLACEMENT (section 11; local only; the limit is the bash cgroup's 13,674 MB).
  | job | measured per unit | peak memory | source | device | count | core-min |
  | EVS  | about 57-58 s a job | about 370 MB | diag/out/h1-memory, row 72-73 placement | local CPU | 48 | 46 |
  | SIG  | 121.9 s a job; TSU smoke (N 500, seed 0, values not read) 178.5 s | under 500 MB (N 500) |
           diag/out/rate-drift-81/records/sig-n500 (seconds field); this session | local | 16 | 45 |
  | DES  | a stage-1 job (28 designs, N 400, spec SU, seed 0) 115.2 s, timed 20 Nov on a throwaway lab, values not
           read; a stage-3 job (at most 12 designs) under 60 s | about 400 MB | this session's timing check | local |
           15 + 9 + 24 (+ 24 widening) | about 45 |
  About 2.2 core-hours in all, about 50 minutes wall at three workers. Each phase is resumable from kept records;
  launched detached at nice 10 with a tracked watcher restarted until it ends.

SU2 AS A TARGET (step 2; the data-expert agent cannot be started from this session, so its one-pass check is done by
  hand from the maintainer's dataset index and data/data-sources.json, written here before any data byte is read).
  What answers it: the same learners assessed on the same scale just before and just after a summer, with the
  measurement error of each score (SU2 is a TRUE share: observed scores rise for many learners by noise alone) and the
  school calendar (a spring test weeks before the last day of school and a fall test weeks after the first day
  include school-time learning, which inflates the share rising; K15 1.5, 1.8 project to the first and last days).
  The one-pass list (state from holdout.yaml and data-sources.json):
    ecls-k2011-k5puf  ECLS-K:2011 K-5 PUF. Spring K (round 2) and fall G1 (round 3, a subsample) maths thetas on the
                      K-5 scale with their SEs (X2/X3MTHETK5, X2/X3MSETHK5), assessment dates (X*ASMTMM, X*ASMTDD
                      week band, X*ASMTYY) and school-year end (X2SCHE*) and G1 start (X4SCHB*) dates: everything the
                      estimator needs, at ages 6-7 (off the model's 8-11). STATE: split by child, half A development
                      ("floors, positivity counts, rehearsals; its outcomes may be read once a study says it reads
                      them"), NO OUTCOME READ; half B sealed. NOT SPENT, NOT RESERVED FOR FLIGHT 3. Contamination:
                      its K-G1 summer means and SDs are published and already used (P13, SU1).
    assist17          ASSISTments Longitudinal 2004-07, SPENT; two summers inside, but problem logs on whatever skill
                      the next grade teaches, no common form either side: a level change across a summer is not
                      separable from a content change. Does not answer SU2.
    eedi-neurips2020  SPENT; one UK summer (2019) inside; latest answer per question only, different questions either
                      side: as assist17. Does not answer.
    junyi2020         SPENT; Aug 2018 - Jul 2019 brackets no summer. Does not answer.
    edmcup2023        SPENT; logs only; 93 events span a summer at 90-120 d. Does not answer.
    kddcup bridge06 / algebra0607 (spent, half B spent by flight 2), ednet-kt1 (spent, adults, no school summer),
    oulad (adults): no school summer with a common assessment. Do not answer.
    assist2012        RESERVED for flight 3: logs, the same content problem as assist17; structure not
                      opened for this (nothing about it could answer SU2 that its structure would show).
    xes3g5m, slepemapy RESERVED (generalisation study): logs; not opened.
    Not held: NWEA MAP (partnership only; the source of K15 1.5-1.6's shares), Junyi 2015 ds1198 (login), TIMSS 2023
    Longitudinal (a one-year retest, not a summer).
  So NO SPENT CORPUS ANSWERS IT: the verdict on spent data is "SU2 AS A TARGET: UNANSWERABLE ON SPENT DATA". The data
  that would answer it is ECLS-K:2011 half A (K -> G1, off-age) now, or a same-form assessment either side of a summer
  at ages 8-11 with SEs and school dates (NWEA MAP Growth, by partnership). Reading half A's outcomes spends it and is
  David's call; this study does not read them.
  POSITIVITY ON STRUCTURE (allowed on half A by its split rule; no outcome read): ecls_k2011_loader.py --keep A with
  only X2MSETHK5, X3MSETHK5, X2ASMTMM, X3ASMTMM, X2SCHEMM, X4SCHBMM (SEs and dates; no theta, no score) after
  `--fetch ecls-k2011-k5puf`; count the half-A children with X2 and X3 SE > 0 and the four months in 1-12. The SE
  values are tested for validity only and never summarised. "POSITIVITY PASS ON STRUCTURE: <n> children (half A)" if
  n >= 500, else "POSITIVITY FAIL: <n>". If the download or the parse cannot finish in this session, the count is
  left as the next step and the verdict above stands.
  ESTIMATOR FLOOR (synthetic; no data): the estimator a read of half A would use: true change = observed change minus
  school-time learning (each child's school-year rate times the school days between the spring test and the last day
  and between the first day and the fall test); var(true) = var(adjusted) - mean(SE_2^2 + SE_3^2); share rising =
  Phi(mean / SD(true)) (normal), beside the share of adjusted changes > 0 (which noise inflates). Planted: 2,600
  children, true share .20 (mean -.84 SD of the change), reliability .92 (the manual's .91-.94), SE-shaped noise; PASS
  when the normal estimate recovers .20 within .03 over 200 synthetic draws (mean) and the naive share is visibly
  inflated (so the correction is needed). Run with `estimator_floor`; written to out/row89/estimator-floor.json.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row89_summer.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row89_summer.py go [hours]   # floors, then the stages; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row89_summer.py report                  # diag/out/row89/report.json
    python3 diag/row89_summer.py smoke <scratch dir>                               # N 40, three designs, no values printed
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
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
from clone_lab import Lab, Readout, DEFAULT_FILES, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row89"
OUT = HERE / "out" / "row89"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
EVS_SEEDS = [s for s in range(17) if s != 12]
SIG_SEEDS = [0, 1, 2, 3]
DIAL_SEEDS = [0, 1]
S12 = [0, 1, 2]
S3 = list(range(3, 11))
S3W = [11, 13, 14, 15, 16, 17, 18, 19]
K3, ZN, M = 3.0, 4.0, 0.05
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
DIAL = {"SUa": (4.0, 0.2), "SUb": (16.0, 0.1), "SUc": (2.0, 0.4), "SUd": (16.0, 0.4)}
WORLDS = {"REL": REL, "SU": {**REL, "SUMMER_USE": 1, "US_RATE": 4.0, "US_G": 0.05}}
WORLDS.update({k: {**REL, "SUMMER_USE": 1, "US_RATE": r, "US_G": g} for k, (r, g) in DIAL.items()})
SPECS = {k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()}
SPECS.update({"T" + k: {"set": dict(v)} for k, v in WORLDS.items()})
ROW108_RB = HERE / "out" / "row108-advice" / "records" / "evs-n400" / "edit" / "RB"
STATS = ["g1", "g2", "lvm", "lvs", "sum", "sus"]
MEAS = ["lvm", "lvs", "sum", "sus"]
S_SET = [2, 3, 4, 6]
PLANT_DAYS, PLANT_FRAC = 21, 0.10
BOUNDS = {"b": (1, 60), "S": (0, 3), "g": (1, 28), "Lpost": (0, 60)}
STEP = {"b": 10, "S": 1, "g": 6, "Lpost": 15}
HAND = {"H0": {"b": 50, "days": [0, 2, 7, 14], "lag": 30},
        "H1": {"b": 12, "days": [0, 2, 7, 14], "Lpost": 0},
        "H2": {"b": 8, "days": [0, 7, 96, 103], "Lpost": 30},
        "H3": {"b": 30, "days": [0, 7, 14, 21], "Lpost": 30}}


# ------------------------------------------------------------------------------------------------ designs
def cal(day: int, summer_at: int = 180, summer_days: int = 84) -> int:
    """world.calendar, restated for the parent side (checked equal to W.calendar in every job)."""
    return day + 2 * (day // 5) + (summer_days if day >= summer_at else 0)


def gen_design(p: dict) -> dict:
    s = S_SET[int(p["S"])]
    return {"b": int(p["b"]), "days": [int(p["g"]) * k for k in range(s)], "Lpost": int(p["Lpost"]), "par": dict(p)}


def dkey(d: dict) -> str:
    tail = f"lag{d['lag']}" if "lag" in d else f"P{d['Lpost']}"
    return f"b{d['b']}_d{'-'.join(map(str, d['days']))}_{tail}"


def lhs(n=24, seed=20261120) -> list:
    import numpy as np
    rng = np.random.default_rng(seed)
    cols = {}
    for k, (lo, hi) in BOUNDS.items():
        u = (rng.permutation(n) + rng.random(n)) / n
        cols[k] = [int(round(lo + x * (hi - lo))) for x in u]
    return [gen_design({k: cols[k][i] for k in BOUNDS}) for i in range(n)]


def stage1_designs() -> list:
    out = [{**v, "name": k} for k, v in HAND.items()]
    for d in lhs():
        out.append({**d, "name": dkey(d)})
    return out


def plant_can_act(d: dict) -> bool:
    """Can the floor's plant act on g1 in design d? Only if exactly one arm's targets were last practised >= 21 days
    before the break (if both, it acts on both and the difference is a second-order effect: counted as able to act)."""
    if "lag" in d:
        return False
    day0 = 180 - d["b"]
    c0 = cal(179) + 1
    lc = cal(day0)
    pre = [lc + x for x in d["days"] if lc + x < c0]
    massed_q = c0 - lc >= PLANT_DAYS
    spaced_q = bool(pre) and c0 - max(pre) >= PLANT_DAYS
    return massed_q or spaced_q


# ------------------------------------------------------------------------------------------------ job side
def design_readout(root, spec, seed, params):
    """Spacing designs that span the break, on one warm world (module docstring)."""
    import numpy as np
    import compile as C
    import evaluate as E
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    for d in range(0, 260, 7):
        assert W.calendar(d) == cal(d, W.SUMMER_AT, W.SUMMER_DAYS), d
    c0 = W.calendar(W.SUMMER_AT - 1) + 1
    c1 = W.calendar(W.SUMMER_AT)
    hook = params.get("hook")
    if hook == "plant":
        orig = W.decay_to

        def decay_plant(w, cal_):
            if cal_ > c0 and w.decay_cal < c0 and not getattr(w, "pl_done", False):
                orig(w, c0)
                w.pl_done = True
                k0 = W.comp(W.MATHS, 0)
                sl = slice(k0, k0 + W.PER_DOMAIN)
                L = w.limit()[:, sl]
                th = w.theta[:, sl]
                q = (w.last_prac[:, sl] >= 0) & (c0 - w.last_prac[:, sl] >= PLANT_DAYS) & (th < L)
                w.theta[:, sl] = np.where(q, th + PLANT_FRAC * (L - th), th)
                w.peak = np.maximum(w.peak, w.theta)
            return orig(w, cal_)
        W.decay_to = decay_plant
    else:
        assert hook in (None, "inert"), hook
    tmpl = C.compile_design(C.load_spec(root / "evaluator" / "designs" / "a-spaced-retrieval.yaml"), C.load_levers())
    massed_arm = copy.deepcopy([a for a in tmpl["arms"] if a["name"] == "massed_practice"][0])
    sp = [a for a in tmpl["arms"] if a["name"] == "spaced_retrieval"][0]
    pop = copy.deepcopy([o for o in sp["sessions"][0]["ops"] if o["op"] == "practice"][0])
    targets = [W.comp(W.MATHS, 5), W.comp(W.MATHS, 6)]
    designs = sorted(params["designs"], key=lambda d: (-d["b"], d["name"]))
    w = W.build(seed)
    out, raw = {}, {}
    for d in designs:
        day0 = W.SUMMER_AT - d["b"]
        assert day0 >= 0
        while w.day < day0:
            W.school_day(w)
        assert w.day == day0, (w.day, day0)
        lc = W.calendar(day0)
        ends = d["days"][-1]
        e = day0
        while W.calendar(e) < lc + ends:
            e += 1
        cal_end = W.calendar(e)
        chk = {}
        if "lag" in d:
            chk["delayed"] = cal_end + d["lag"]
            assert chk["delayed"] < c0, d
        else:
            if cal_end < c0:
                chk["pre"], chk["post"] = c0, c1
            chk["delayed"] = max(cal_end, c1) + d["Lpost"]
        lags = {k: v - cal_end for k, v in chk.items()}
        plan = {"checks": {"end_day": ends, "delayed_days": sorted(set(lags.values())), "format": "cr",
                           "mc_options": 4}}
        s = 12 // len(d["days"])
        assert s * len(d["days"]) == 12, d
        spaced = {"name": "spaced", "reference": False, "leaderboard": False, "sessions": []}
        for k, x in enumerate(d["days"]):
            op = dict(pop, attempts_per_skill=s)
            spaced["sessions"].append({"day": int(x), "ops": ([{"op": "lesson"}] if k == 0 else []) + [op]})
        arms = {"massed": massed_arm, "spaced": spaced}
        res = {}
        for an, arm in arms.items():
            b = W.branch(w)
            if hook == "inert":
                b.rng.random()
            r = E.run_arm(W, b, arm, plan, targets, seed)
            res[an] = {"end": np.asarray(r["immediate"], float)}
            for k, lag in lags.items():
                res[an][k] = np.asarray(r[f"delayed_{lag}"], float)
        raw[d["name"]] = {a: {k: v.round(6).tolist() for k, v in x.items()} for a, x in res.items()}

        def g(key):
            m, sv = res["massed"][key], res["spaced"][key]
            pooled = math.sqrt((m.var(ddof=1) + sv.var(ddof=1)) / 2)
            return float((sv.mean() - m.mean()) / pooled) if pooled > 0 else float("nan")
        st = {"g1": g("delayed"), "g2": g("end"), "lvm": float(res["massed"]["delayed"].mean()),
              "lvs": float(res["spaced"]["delayed"].mean()), "sum": None, "sus": None,
              "cal_end": int(cal_end), "lesson_cal": int(lc), "delayed_cal": int(chk["delayed"])}
        if "pre" in chk:
            st["sum"] = float((res["massed"]["post"] - res["massed"]["pre"]).mean())
            st["sus"] = float((res["spaced"]["post"] - res["spaced"]["pre"]).mean())
        out[d["name"]] = st
    CL._assert_tree(root)
    return {"stats": out, "digest": CL.digest(raw)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def rd(name, designs=None, hook=None):
    if name == "evs":
        return Readout.custom("row108_advice:eva_readout", {}, name="evs-n400")
    if name == "sig":
        return Readout.custom("missing_switches:readout_sig", {"n": 500}, name="sig-n500")
    p = {"designs": designs, "n": 400}
    if hook:
        p["hook"] = hook
    return Readout.custom("row89_summer:design_readout", p, name=name)


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/row108_advice.py", f"{WMREL}/diag/missing_switches.py",
                                f"{WMREL}/diag/row89_summer.py"])
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(r, tree, spec, s, pythonpath=PYPATH) for s in seeds]


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _recs(L, r, spec, seeds):
    return L.load(r, "edit", spec, seeds, strict=True)


def _ps(xs):
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else float("nan")
    se = sd / math.sqrt(n)
    return {"mean": m, "sd": sd, "se": se, "n": n, "z": m / se if se > 0 else (0.0 if m == 0 else float("inf"))}


def choose_sux(L):
    pts = {}
    for k in DIAL:
        rs = _recs(L, rd("sig"), "T" + k, DIAL_SEEDS)
        pts[k] = {"SU2": sum(r["stats"]["SU2_share_rising"] for r in rs) / len(rs),
                  "P13": sum(r["stats"]["P13_summer_loss"] for r in rs) / len(rs)}
    inb = {k: v for k, v in pts.items() if .05 <= v["P13"] <= .35}
    ok = {k: v for k, v in inb.items() if v["SU2"] >= .10}
    if ok:
        k = min(ok, key=lambda x: (abs(ok[x]["SU2"] - .20), x))
        lab_ = "IN BAND"
    elif inb:
        k = max(inb, key=lambda x: (inb[x]["SU2"], x))
        lab_ = "BELOW BAND"
    else:
        k = max(pts, key=lambda x: (pts[x]["SU2"], x))
        lab_ = "P13 OUT"
    return k, lab_, pts


def deltas(L, r, rival, seeds, designs, base="REL"):
    """Per design and statistic: the paired seed differences rival - base."""
    A = {x["seed"]: x["stats"] for x in _recs(L, r, base, seeds)}
    B = {x["seed"]: x["stats"] for x in _recs(L, r, rival, seeds)}
    out = {}
    for d in designs:
        n = d["name"]
        out[n] = {}
        for s_ in STATS:
            xs = [B[s][n][s_] - A[s][n][s_] for s in seeds if A[s][n][s_] is not None]
            out[n][s_] = xs
    return out, A, B


def score(dl):
    return {n: {s_: (_ps(xs) if len(xs) > 1 else None) for s_, xs in v.items()} for n, v in dl.items()}


def pooled_z(dl, stats):
    """Row 28's pooled form: the paired seed differences' SD pooled over designs per statistic (floor naming)."""
    out = {}
    for s_ in stats:
        ss, df = 0.0, 0
        for v in dl.values():
            xs = v[s_]
            if len(xs) > 1:
                m = sum(xs) / len(xs)
                ss += sum((x - m) ** 2 for x in xs)
                df += len(xs) - 1
        sd = math.sqrt(ss / df) if df else float("nan")
        for n, v in dl.items():
            xs = v[s_]
            if xs:
                m = sum(xs) / len(xs)
                se = sd / math.sqrt(len(xs))
                out.setdefault(n, {})[s_] = {"mean": m, "se": se, "z": m / se if se > 0 else 0.0, "pooled_sd": sd}
    return out


def floors(L, d1, sux):
    f = {}
    # FN: H0 identical, and head/edit base equal on EVS seed 0
    same = True
    for rv in ("SU", sux):
        dl, _, _ = deltas(L, rd("des-s1", d1), rv, S12, d1)
        same &= all(x == 0 for s_ in STATS for x in dl["H0"][s_])
    nb = [_recs(L, rd("evs"), "base", [0])[0]["digest"],
          L.load(rd("evs"), "head", "base", [0], strict=True)[0]["digest"]]
    f["FN"] = {"H0_identical_under_rivals": same, "edit_equals_head_evs": nb[0] == nb[1], "pass": same and nb[0] == nb[1]}
    f1 = {s: _recs(L, rd("evs"), "REL", [s])[0]["digest"] == json.loads((ROW108_RB / f"seed{s}.json").read_text())[
        "digest"] for s in (0, 1)}
    f["F1"] = {**{f"s{k}": v for k, v in f1.items()}, "pass": all(f1.values())}
    # FP: the plant and the inert hook against REL on the stage-1 designs
    A = {x["seed"]: x["stats"] for x in _recs(L, rd("des-s1", d1), "REL", S12)}
    res = {}
    for hk in ("plant", "inert"):
        B = {x["seed"]: x["stats"] for x in _recs(L, rd(f"des-s1-{hk}", d1, hk), "REL", S12)}
        dl = {d["name"]: {s_: [B[s][d["name"]][s_] - A[s][d["name"]][s_] for s in S12
                               if A[s][d["name"]][s_] is not None] for s_ in STATS} for d in d1}
        res[hk] = pooled_z(dl, ["g1", "lvm", "lvs"])
    act = {d["name"]: plant_can_act(d) for d in d1}
    named = [n for n, v in res["plant"].items() if abs(v["g1"]["z"]) >= ZN]
    fp1 = any(res["plant"][n]["g1"]["mean"] < 0 for n in named)
    fp2 = all(act[n] for n in named)
    inert_named = [(n, s_) for n, v in res["inert"].items() for s_, x in v.items() if abs(x["z"]) >= ZN]
    f["FP"] = {"plant_named_g1": {n: res["plant"][n]["g1"] for n in named}, "FP1": fp1, "FP2": fp2,
               "plant_named_where_cannot_act": [n for n in named if not act[n]],
               "inert_named": inert_named, "FP3": not inert_named,
               "plant_largest": max(res["plant"].items(), key=lambda kv: abs(kv[1]["g1"]["z"]))[0],
               "inert_largest_abs_z": max(abs(x["z"]) for v in res["inert"].values() for x in v.values()),
               "pass": fp1 and fp2 and not inert_named}
    # FS: the statistic
    t = [r["stats"]["SU2_share_rising"] for r in _recs(L, rd("sig"), "TREL", SIG_SEEDS)]
    _, lab_, pts = choose_sux(L)
    f["FS"] = {"TREL_SU2": t, "zero": all(x == 0 for x in t), "dial": pts,
               "reaches_band": any(v["SU2"] >= .10 for v in pts.values()), "pass": all(x == 0 for x in t)}
    f["pass"] = f["FN"]["pass"] and f["F1"]["pass"] and f["FP"]["pass"] and f["FS"]["pass"]
    return f


def neighbours(d):
    p = d["par"]
    out = []
    for k, st in STEP.items():
        for sg in (-1, 1):
            q = dict(p)
            lo, hi = BOUNDS[k]
            q[k] = min(hi, max(lo, p[k] + sg * st))
            if q != p:
                out.append(gen_design(q))
    return out


def stage2_designs(L, d1, sux):
    seen = {dkey(d) for d in d1 if "par" in d}
    cand = []
    for rv in ("SU", sux):
        sc = score(deltas(L, rd("des-s1", d1), rv, S12, d1)[0])
        top = sorted([d for d in d1 if "par" in d], key=lambda d: (-abs(sc[d["name"]]["g1"]["mean"]), d["name"]))[:2]
        for t in top:
            for nb in neighbours(t):
                k = dkey(nb)
                if k not in seen:
                    seen.add(k)
                    cand.append({**nb, "name": k})
    return cand[:24]


def stage3_designs(L, d1, d2, sux):
    pool = {d["name"]: d for d in d1 + d2}
    pick = []
    for rv in ("SU", sux):
        sc = {}
        for r, ds in ((rd("des-s1", d1), d1), (rd("des-s2", d2), d2)):
            if ds:
                sc.update(score(deltas(L, r, rv, S12, ds)[0]))
        gen = [n for n in sc if n not in HAND]
        pick += sorted(gen, key=lambda n: (-abs(sc[n]["g1"]["mean"]), n))[:3]
        meas = [(abs(sc[n][s_]["z"]), n) for n in gen for s_ in MEAS if sc[n][s_] is not None]
        if meas:
            pick.append(max(meas)[1])
    names = list(HAND) + [n for n in dict.fromkeys(pick) if n not in HAND]
    return [{k: v for k, v in pool[n].items()} for n in names]


def verdict(sc, dsn, A, B, label):
    rows = {}
    for n in dsn:
        x = sc[n]["g1"]
        gb = _ps([A[s][n]["g1"] for s in A])
        gr = _ps([B[s][n]["g1"] for s in B])

        def cls(p):
            lo, hi = p["mean"] - K3 * p["se"], p["mean"] + K3 * p["se"]
            if lo >= M:
                return "ARM AHEAD"
            if hi <= -M:
                return "REFERENCE AHEAD"
            if lo > -M and hi < M:
                return "NO MATERIAL DIFFERENCE"
            return "UNSETTLED"
        cb, cr = cls(gb), cls(gr)
        sep = (abs(x["mean"]) >= M and abs(x["mean"]) >= K3 * x["se"]) or (
            "UNSETTLED" not in (cb, cr) and cb != cr)
        rows[n] = {"delta_g1": x, "REL_g1": gb, "rival_g1": gr, "class_REL": cb, "class_rival": cr, "separates": sep,
                   "FR": K3 * x["se"] <= M}
    return rows


def go(hours=None):
    L = lab()
    deadline = time.time() + float(hours) * 3600 if hours else None
    L.check_hashes()
    d1 = stage1_designs()
    ph1 = (J(L, rd("evs"), "base", [0], "head") + J(L, rd("evs"), "base", [0]) + J(L, rd("evs"), "REL", EVS_SEEDS)
           + J(L, rd("sig"), "TREL", SIG_SEEDS) + J(L, rd("sig"), "TSU", SIG_SEEDS)
           + [j for k in DIAL for j in J(L, rd("sig"), "T" + k, DIAL_SEEDS)]
           + J(L, rd("des-s1", d1), "REL", S12) + J(L, rd("des-s1", d1), "SU", S12)
           + J(L, rd("des-s1-plant", d1, "plant"), "REL", S12) + J(L, rd("des-s1-inert", d1, "inert"), "REL", S12)
           + J(L, rd("evs"), "SU", EVS_SEEDS))
    if not _run(L, ph1, deadline):
        return print("phase 1 not finished")
    sux, lab_, _ = choose_sux(L)
    print("SUx =", sux, lab_, flush=True)
    if not _run(L, J(L, rd("des-s1", d1), sux, S12), deadline):
        return print("phase 1b not finished")
    f = floors(L, d1, sux)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print("FLOOR", "PASS" if f["pass"] else "FAIL", flush=True)
    if not f["pass"]:
        return
    d2 = stage2_designs(L, d1, sux)
    if not _run(L, [j for sp in ("REL", "SU", sux) for j in J(L, rd("des-s2", d2), sp, S12)]
                + J(L, rd("evs"), sux, EVS_SEEDS), deadline):
        return print("stage 2 not finished")
    d3 = stage3_designs(L, d1, d2, sux)
    if not _run(L, [j for sp in ("REL", "SU", sux) for j in J(L, rd("des-s3", d3), sp, S3)], deadline):
        return print("stage 3 not finished")
    wide = []
    for rv in ("SU", sux):
        dl, A, B = deltas(L, rd("des-s3", d3), rv, S3, d3)
        v = verdict(score(dl), [d["name"] for d in d3], A, B, rv)
        wide += [n for n, x in v.items() if not x["FR"]]
    dw = [d for d in d3 if d["name"] in set(wide)]
    if dw and not _run(L, [j for sp in ("REL", "SU", sux) for j in J(L, rd("des-s3w", dw), sp, S3W)], deadline):
        return print("stage 3 widening not finished")
    report()


def report():
    L = lab()
    d1 = stage1_designs()
    sux, lab_, pts = choose_sux(L)
    rep = {"commit": L.meta["commit"], "SUx": [sux, lab_], "dial": pts,
           "floor": json.loads((OUT / "floor.json").read_text())}
    # E1 re-read
    e1 = {}
    base = {r["seed"]: r["stats"] for r in _recs(L, rd("evs"), "REL", EVS_SEEDS)}
    for rv in ("SU", sux):
        rs = {r["seed"]: r["stats"] for r in _recs(L, rd("evs"), rv, EVS_SEEDS)}
        dr = _ps([rs[s]["E"]["E1"] - base[s]["E"]["E1"] for s in EVS_SEEDS])
        dg = _ps([rs[s]["comp"]["E1"]["g"] - base[s]["comp"]["E1"]["g"] for s in EVS_SEEDS])
        gb = _ps([base[s]["comp"]["E1"]["g"] for s in EVS_SEEDS])
        gr = _ps([rs[s]["comp"]["E1"]["g"] for s in EVS_SEEDS])
        others = {e: _ps([rs[s]["E"][e] - base[s]["E"][e] for s in EVS_SEEDS]) for e in base[0]["E"]}
        e1[rv] = {"E1_raw_change": dr, "E1_g_change": dg, "REL_g": gb, "rival_g": gr, "ratio": gr["mean"] / gb["mean"],
                  "E_changes_clear_3SE": {e: v for e, v in others.items() if v["se"] > 0 and abs(v["z"]) >= K3}}
    rep["E1"] = e1
    # item 3
    t0 = {r["seed"]: r["stats"] for r in _recs(L, rd("sig"), "TREL", SIG_SEEDS)}
    t1 = {r["seed"]: r["stats"] for r in _recs(L, rd("sig"), "TSU", SIG_SEEDS)}
    keys = ["SU2_share_rising", "P13_summer_loss", "SU1_sd_change_ratio", "SU3_monthly_sd_ratio", "SU5_true_r",
            "SU2_share_rising_theta", "SU_mean_uses", "SU_share_no_use"]
    rep["SIG"] = {k: {"TREL": [t0[s].get(k) for s in SIG_SEEDS], "TSU": [t1[s].get(k) for s in SIG_SEEDS],
                      "change": _ps([t1[s][k] - t0[s][k] for s in SIG_SEEDS]) if all(
                          t0[s].get(k) is not None and t1[s].get(k) is not None for s in SIG_SEEDS) else None}
                  for k in keys}
    for k in DIAL:
        rs = _recs(L, rd("sig"), "T" + k, DIAL_SEEDS)
        rep["SIG"].setdefault("dial_full", {})[k] = {q: [r["stats"].get(q) for r in rs] for q in keys}
    c = rep["SIG"]["SU2_share_rising"]["change"]
    rep["item3"] = (f"SU2 SEES THE SWITCH: TSU - TREL {c['mean']:+.4f} (SE {c['se']:.4f}), at "
                    f"{sum(rep['SIG']['SU2_share_rising']['TSU']) / 4:.3f} against the band .10-.30"
                    if c["mean"] > 0 and c["mean"] >= K3 * c["se"] else "SU2 DOES NOT SEE THE SWITCH")
    if not rep["floor"]["pass"]:
        bad = [k for k in ("FN", "F1", "FP", "FS") if not rep["floor"][k]["pass"]]
        rep["verdict"] = {"SU": f"ROW 89: NOT READ: {', '.join(bad)}"}
        return _write(rep)
    d2 = stage2_designs(L, d1, sux)
    d3 = stage3_designs(L, d1, d2, sux)
    rep["stage3_designs"] = d3
    rep["stage12"] = {}
    for rv in ("SU", sux):
        s1 = score(deltas(L, rd("des-s1", d1), rv, S12, d1)[0])
        s2 = score(deltas(L, rd("des-s2", d2), rv, S12, d2)[0]) if d2 else {}
        rep["stage12"][rv] = {**s1, **s2}
    rep["verdict"], rep["stage3"], rep["measurement"] = {}, {}, {}
    for rv in ("SU", sux):
        dl, A, B = deltas(L, rd("des-s3", d3), rv, S3, d3)
        names = [d["name"] for d in d3]
        dw = [d for d in d3 if d["name"] in {n for n, x in verdict(score(dl), names, A, B, rv).items() if not x["FR"]}]
        if dw:
            dlw, Aw, Bw = deltas(L, rd("des-s3w", dw), rv, S3W, dw)
            for d in dw:
                for s_ in STATS:
                    dl[d["name"]][s_] = dl[d["name"]][s_] + dlw[d["name"]][s_]
            for s in S3W:
                for d in dw:
                    A.setdefault(s, {})[d["name"]] = Aw[s][d["name"]]
                    B.setdefault(s, {})[d["name"]] = Bw[s][d["name"]]
        sc = score(dl)

        def sub(D, n):
            return {s: D[s] for s in D if n in D[s]}
        rows = {}
        for n in names:
            rows.update(verdict(sc, [n], sub(A, n), sub(B, n), rv))
        span = [n for n in names if n != "H0"]
        rep["stage3"][rv] = {"rows": rows, "scores": sc}
        pre = "" if rv == "SU" else f"SENSITIVITY (SUx = {rv}, {lab_}): "
        seps = [n for n in span if rows[n]["separates"]]
        notfr = [n for n in span if not rows[n]["FR"]]
        if seps:
            n = max(seps, key=lambda n: abs(rows[n]["delta_g1"]["mean"]))
            x = rows[n]
            v = (f"{pre}ROW 89: SEPARATED FOR ADVICE: {n}: Delta g1 {x['delta_g1']['mean']:+.3f} (SE "
                 f"{x['delta_g1']['se']:.3f}); REL g1 {x['REL_g1']['mean']:+.3f}, {rv} g1 {x['rival_g1']['mean']:+.3f}")
        elif notfr:
            v = f"{pre}ROW 89: NOT READ: FR (resolution) fails at {', '.join(notfr)}"
        else:
            n = max(span, key=lambda n: abs(rows[n]["delta_g1"]["mean"]))
            x = rows[n]["delta_g1"]
            v = (f"{pre}ROW 89: SETTLED FOR ADVICE: no design searched separates summer/use from the base by .05 SD on "
                 f"spaced minus massed (largest |Delta g1| {abs(x['mean']):.3f} (SE {x['se']:.3f}) at {n})")
        rep["verdict"][rv] = v
        meas = [(abs(sc[n][s_]["z"]), n, s_) for n in span for s_ in MEAS if sc[n][s_] is not None]
        if meas:
            z, n, s_ = max(meas)
            x = sc[n][s_]
            rep["measurement"][rv] = (f"MEASURABLE AT {n} / {s_}: Delta {x['mean']:+.4f} (SE {x['se']:.4f})" if z >= K3
                                      else "NO MEASUREMENT IN THE SEARCH SEES IT")
    _write(rep)


def _write(rep):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for k, v in rep.get("verdict", {}).items():
        print(v)
    print(rep.get("item3"))


def estimator_floor(draws=200, n=2600, seed=8920):
    """Synthetic floor of the SU2 estimator (docstring, SU2 AS A TARGET). No data."""
    import numpy as np
    from math import erf, sqrt
    rng = np.random.default_rng(seed)
    phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))  # noqa: E731
    true_share, rel = 0.20, 0.92
    mu = -0.8416  # Phi(mu / 1) = .20 with the true change's SD 1
    sd_level = 1.0 / 0.66  # summer change SD about .66 of the level SD (SU1, von Hippel et al. 2018 as recorded)
    se = sd_level * sqrt((1 - rel) / rel)
    est, naive = [], []
    for _ in range(draws):
        t = rng.normal(mu, 1.0, n)
        rate = rng.normal(0.25, 0.08, n)  # school-time gain per week in change-SD units (shape only)
        wk = rng.uniform(2, 8, n)  # school weeks inside the test interval
        se2, se3 = se * rng.uniform(.8, 1.2, n), se * rng.uniform(.8, 1.2, n)
        obs = t + rate * wk + rng.normal(0, se2) - rng.normal(0, se3)
        adj = obs - rate * wk
        v = adj.var(ddof=1) - np.mean(se2 ** 2 + se3 ** 2)
        est.append(phi(adj.mean() / sqrt(max(v, 1e-9))))
        naive.append(float((obs > 0).mean()))
    e, nv = float(np.mean(est)), float(np.mean(naive))
    out = {"planted": true_share, "normal_estimate_mean": e, "normal_estimate_sd": float(np.std(est)),
           "naive_share_mean": nv, "se_of_score": se, "draws": draws, "n": n,
           "pass": abs(e - true_share) <= .03 and nv > true_share + .05}
    out["verdict"] = "ESTIMATOR FLOOR PASS" if out["pass"] else "ESTIMATOR FLOOR FAIL"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "estimator-floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out["verdict"], json.dumps(out))


def positivity(ecls_dir):
    """Half-A positivity on structure (SEs and dates only; no theta, no score): docstring, SU2 AS A TARGET."""
    import subprocess
    vs = "X2MSETHK5,X3MSETHK5,X2ASMTMM,X3ASMTMM,X2SCHEMM,X4SCHBMM"
    tmp = SCR / "positivity"
    tmp.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, ECLSK2011_DIR=str(ecls_dir))
    subprocess.run([sys.executable, str(WM / "ecls_k2011_loader.py"), "--keep", "A", "--vars", vs, "--out", str(tmp),
                    "--purpose", "row 89: positivity on structure for SU2 (SEs and dates only; no theta or score)"],
                   check=True, env=env)
    import pandas as pd
    df = pd.read_pickle(tmp / "half-A.pkl")
    ok_se = (df["X2MSETHK5"] > 0) & (df["X3MSETHK5"] > 0)
    ok_dt = df[["X2ASMTMM", "X3ASMTMM", "X2SCHEMM", "X4SCHBMM"]].apply(lambda c: c.between(1, 12)).all(axis=1)
    out = {"half": "A", "children_in_half": int(len(df)), "valid_se_both": int(ok_se.sum()),
           "valid_se_and_dates": int((ok_se & ok_dt).sum()), "variables": vs.split(",")}
    n = out["valid_se_and_dates"]
    out["verdict"] = (f"POSITIVITY PASS ON STRUCTURE: {n} children (half A)" if n >= 500 else f"POSITIVITY FAIL: {n}")
    (OUT / "positivity-ecls.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out["verdict"])


def smoke(scratch):
    """N 40, three designs, REL and SU and both hooks, on a throwaway lab: checks the engine runs; prints no value."""
    L = Lab(Path(scratch) / "row89-smoke", keep=False)
    if not L.meta_path.exists():
        L.freeze(extra_files=[f"{WMREL}/diag/row108_advice.py", f"{WMREL}/diag/missing_switches.py"])
        for k in ("REL", "SU"):
            L.add_spec(k, SPECS[k])
    ds = [{**HAND["H0"], "name": "H0"}, {**HAND["H2"], "name": "H2"}, {**lhs()[0], "name": "x"}]
    js = []
    for hk in (None, "plant", "inert"):
        r = Readout.custom("row89_summer:design_readout", {"designs": ds, "n": 40, **({"hook": hk} if hk else {})},
                           name=f"smoke-{hk}")
        js += [L.job(r, "edit", "REL", 0, pythonpath=PYPATH)]
        if hk is None:
            js += [L.job(r, "edit", "SU", 0, pythonpath=PYPATH)]
    r = L.run(js, workers=2)
    print("failed:", r.get("failed"), "left:", r.get("left"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        report()
    elif cmd == "smoke":
        smoke(sys.argv[2])
    elif cmd == "estimator_floor":
        estimator_floor()
    elif cmd == "positivity":
        positivity(sys.argv[2])
    else:
        print(__doc__)
