"""
Fix-queue row 195 (20 Nov 2026): the rival `attribution/error-run-quitting` (row 88; OPEN: NEEDS A DESIGN). Two parts.
(a) The amended discriminating-design search: row 88's search (diag/quit_design_search.py, out/quit-design-search/)
was NOT READ because its floor F1 failed as registered (the planted error-run term cut completion, which saturates
near .09 in long sessions). This amendment gives the plant a readout that does not saturate, 8 seeds per spec, the same
6 variants plus a mastery-stopping variant, and runs on the release base with row 12's measured quitting curve.
(b) The candidate target: split-half reliability across sittings of a learner's after-failure stop rate at a fixed
error run, computed on the simulator's own stopping log for the base and the rival (and a data plan).
DEVELOPMENT EVIDENCE ON SPENT SEEDS: a search and a reading, not a fit, a registration or a flight. It reads no
corpus (part (b)'s data read is conditional, below) and nothing unpublished. This docstring is the
pre-registration; the file is committed alone, before any run of it that computes a statistic. No pinned file is
edited (world.py, patterns.py, simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml,
target_registry.py untouched); rows 72 and 73's flags are not in world.py and stay off. untouched.

THE RIVAL AND THE BASE (read in world.py quit_chance before writing this). After each failed attempt a learner stops
the sitting with chance sigmoid(Q0 + RUN + Q_AB [last failure put down to ability] - Q_PI conscientiousness - Q_MAP
(scaled) mastery goal - Q_CLIM class error climate [+ QC_GAMMA log2(max(t, 6) / 6) under QUIT_CURVE]); RUN = Q_RUN x
error run at QUIT_CURVE 0, and Q_RUN min(k, 1) + QC_KSTEP [k >= 2] at QUIT_CURVE 2 (row 12, QC_KSTEP .181, QC_GAMMA
.433; dataset-derived, unpublished: research use in the simulator only). QUIT_CURVE stays 0 in world.py; it
is switched on per job by the spec (setattr through clone_lab._apply_spec, asserted to take, and asserted again in the
readout). The release base is row 89's REL: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, with the
evaluator harness evaluate.R58_DESIGN_FIX (as rows 89, 108). Vbc is that G9 setting (row 108: Vbc = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE). Specs:
  B      REL + QUIT_CURVE 2 (row 108's RBQ)                                   THE BASE
  R      B + Q_AB 0, Q_RUN .161 (rival_screen.RIVALS, exactly)                THE RIVAL (verdicts are read on it)
  RAB    B + Q_AB 0 only (sensitivity: on QC2 the rival also lowers the first-failure step .5 -> .161; RAB isolates
         the attribution term; reported beside, decides nothing)
  PK     B + QC_KSTEP 1.0 (the floor plant: the error-run step from the second failure raised .181 -> 1.0)
  PD     B + PLANT_DRAW 1 (the inert: one extra draw at the start of build(); rival_screen.EDITS' build() edit, applied
         to the clone's edit/ world.py with its flag line; the rival screen's PLANT_RESTUDY anchor no longer exists in
         world.py and is not applied)
  T*     the same world constants with no harness, for part (b)'s log readout (TB, TR, TRAB).
Prior (before any run): under QC2 the base's first-failure step is .5 and the rival's .161, and the rival drops Q_AB 1
on ability-attributed failures, so the rival's hazard per failure is lower everywhere and its completion higher; its
effect on advice is through who stays to practise. Row 88's unread leads (rival shrinks restudy minus practice most in
long sessions) are expected to persist but smaller, since the base's run term no longer grows without limit.

PART (a). CLONE: lab/clone_lab.py Lab.freeze() at the commit of this file (DEFAULT_FILES plus this file), then the
PLANT_DRAW edit on edit/. Scratch shared.paths scratch_root()/row195 (small: records are aggregates); records kept in
diag/out/row195/records/. Spent seeds only (clone_lab asserts it). Three workers at nice 10, one BLAS thread.
THE DESIGN SPACE: design a-spaced-retrieval (evaluator/designs), compiled by evaluator/compile.py from a modified spec,
population, content and checks as written; quitting is the world's rule after each failure (evaluate.practice).
  L in {8, 12, 24} attempts per skill: massed_practice and massed_restudy one session of L; spaced_retrieval four
     sessions (days 0, 2, 7, 14) of L/4 (2, 3, 6). L12 is design a as written.
  hints in {on, off} (the evaluator's hints switch, as row 88).
  M12-on (NEW, mastery stopping): L12, hints on, and massed_practice's retrieval phase stops each skill at mastery,
     {criterion .75, window 4, max_attempts 12} (3 of the last 4 correct; at most 12 attempts, as written); the other
     arms as design a.
  Variants: L8-on, L12-on, L24-on, L8-off, L12-off, L24-off, M12-on (7).
READOUT DES (custom, one job per spec and seed, N 400): one warm world W.build(seed) advanced to the design's start
(year 2, school day 181); every variant's three arms on branches of it (evaluate.run_arm unchanged). An in-memory
wrapper on W.quit_chance (it returns the same value and draws nothing: the run is bit-identical with it) records,
while evaluate.practice runs a retrieval block, every failure's hazard p, its error run k and the arm. Per variant
(whole cohort; design a's analysis subset is all learners):
  g_rs   (massed_restudy - massed_practice) at 30 days / pooled learner SD   (E3's comparison, in learner SD)
  g_sp   (spaced_retrieval - massed_practice) at 30 days / pooled learner SD (E1's)
  LH_mp  logit of the mean hazard per failure in massed_practice (sum p / failures): the model's own quit chance per
         failure, noise-free given the failures; it does not saturate (THE PLANT READOUT)
  LQ_mp  logit of massed_practice's completion (share of learner-sessions not ended by quitting)
  beside: C_rs, C_sp raw, Q_mp, H_mp, failures per learner, the hazard by k (1, 2, 3+).
SEEDS: search on spent 0-7 (8 per spec: B, R, RAB, PK, PD; 40 jobs, plus head/B seed 0 for the null); confirmation of
the advice candidates on fresh spent seeds 8, 9, 10, 11, 13, 14, 15, 16 (B, R; 16 jobs).
STATISTICS: per cell (variant v, statistic s), D = spec - B per seed (same seed, same learners), paired mean, SE = seed
SD / sqrt 8, z = D / SE. Advice classes (row 108, margin m .05 SD, a judgement): ARM AHEAD (g >= m), NO MATERIAL
DIFFERENCE (|g| < m), REFERENCE AHEAD (g <= -m); a g is settled in a class when g +- 3 SE lies inside it.
FLOOR (first; nothing real is read unless it passes; a failure is NOT READ, fixed by a dated amendment):
  F0  NULL: edit/ B equals head/ B by digest at seed 0 (the PLANT_DRAW edit is inert when off, and the recorder is
      inert). [Amendment 1, 20 Nov, before any record: clone_lab runs only the empty spec on head/, so F0 compares the
      empty spec `base` on head/ and edit/, seed 0; it tests the same thing (edit and recorder inert when off).]
  F1  PLANT: PK's D on LH_mp at L24-off is "+" at 3 SE, and exceeds its D at L8-on (the design dependence the search
      looks for is visible: hints off and long sessions hold more failures at error run 2 and above).
  F2  INERT: PD flags at most 1 of the 28 cells (7 variants x g_rs, g_sp, LH_mp, LQ_mp) at |z| >= 4.
  F3  SIZE (the control is the size of what it controls for): |D(PK, LH_mp)| at L12-on is between 1/3 and 3 times
      |D(R, LH_mp)| at L12-on.
  FQ  QUIT_CURVE is 2 in every B/R/RAB/PK/PD job (asserted in the readout and recorded).
  FR  RESOLUTION (per advice cell, R against B): 3 SE(D) <= .05 on g_rs and g_sp at 8 seeds. A cell failing it cannot
      support SETTLED.
SEARCH AND VERDICT (on R; RAB read beside with the same rules, labelled SENSITIVITY):
  An advice CANDIDATE is a cell s in {g_rs, g_sp} with |z| >= 4 (the multiplicity of 14 advice cells; row 88's
  threshold) and either |D| >= .05 or B's and R's g settled in different classes. Up to the two largest |D| candidates
  are run on the confirmation seeds; a candidate is CONFIRMED when there D has the same sign, |D| >= 3 SE, and either
  |D| >= .05 or the classes differ there.
  "ROW 195: SEPARATED FOR ADVICE: <v>, <s>: Delta g <x> (SE <se>); B g <g>, R g <g>[; CLASS CHANGE]"  confirmed.
      Rival state: OPEN: MATTERS FOR ADVICE; next: the design to the rival ensemble and its statistic to the data.
  "ROW 195: SETTLED FOR ADVICE ON THIS GRID: no variant separates attribution/error-run-quitting from the base by .05
      SD (largest |Delta g| <x> (SE <se>) at <v>, <s>)"  no candidate confirmed and FR passes on every advice cell.
      A grid of 7 is a candidate settlement for the main session and David, not a closure.
  "ROW 195: NOT SETTLED: resolution fails at <cells>"  no candidate confirmed and FR fails somewhere.
  "ROW 195: NOT READ: <floor>"  F0-F3 or FQ failed.
  MEASUREMENT beside (decides nothing for advice): the largest |z| among LH_mp and LQ_mp cells:
  "MEASURABLE AT <v> / <s>: D <x> (SE <se>)" when |z| >= 4, else "NO MEASUREMENT ON THE GRID SEES IT". Row 88's leads
  are re-read beside: R's D on C_rs at L24-on, and B's and R's sign of C_sp at L8-off.

PART (b). THE CANDIDATE TARGET. A learner's stop rate after a failure at a fixed error run, split across sittings:
attribution-driven quitting adds a stable learner term (how often the learner puts a failure down to ability: style
and mindset are drawn once); pure error-run quitting leaves none. In this simulator the base and the rival BOTH keep
the other stable terms (conscientiousness Q_PI, mastery goal Q_MAP, class climate Q_CLIM), so the rival removes only
Q_AB's share of the learner variance; that is what the statistic must see.
READOUT LOG (custom, N 1500, quit_curve.stoplog_readout's procedure: W.school_day to day 46, then 40 sittings, one per
school day with school_day between them, each 24 slots on the day's component, cued; a failure stops the sitting with
W.quit_chance(slot=slot); the error run carries across sittings, as in the logs). Per learner, per half (even and odd
sittings), counted in memory (no raw rows kept): failures and stops at error run k = 1 exactly with position t <= 6
(the position term is flat to QC_T0 6, so the stratum fixes both run and position), the same at k = 1 all t and
k = 2, t <= 6, and the count of k = 1 failures put down to ability (last_attr 1, read before the draw).
  SH  (THE STATISTIC) the split-half reliability: Pearson r across learners of the two halves' stop rates at k 1,
      t <= 6, among learners with >= 5 such failures in each half; Spearman-Brown 2r / (1 + r). Beside: n learners,
      the mean hazard, SH at k 1 all t and at k 2 t <= 6.
  s*  (the size of the thing) Q_AB x the learner SD of the share of k 1 failures put down to ability, binomial noise
      removed (var(share) - mean(share (1 - share) / n)), learners with >= 10 such failures, on TB.
  Hooks (params, on TB's constants): PURE replaces each failing learner's non-run, non-position logit part by its mean
  over the learners failing at that call (the pure error-run-and-position rule at the same mean hazard: no
  learner-specific term); PURE+U(s) adds u_i ~ N(0, s) per learner (own stream default_rng([seed, 1951])), s in
  {.15, .30}. Specs: TB, TR, TRAB; PURE, PURE+U.15, PURE+U.30 on TB. Seeds 0-7 (8).
  FLOOR (b): FB0 PURE's SH mean is within +-.03 of 0 (the noise null); FB1 PURE+U(s_f) is "+" at 3 SE, where s_f is
  .15 if s* <= .225, else .30 (the grid point nearest the measured term), and PURE+U.30's mean exceeds PURE+U.15's
  (direction and dose). Fail: "SPLIT-HALF: NOT READ: <floor>".
  VERDICT (b) on TR against TB, D = SH(TR) - SH(TB) per seed, paired SE (8 seeds; seeds are the unit). The data margin
  .06 is a judgement: three standard errors of a split-half r at about 2,000 informative learners ((1 - r^2) / sqrt n
  at r .3). Predicted direction: D < 0.
  "SPLIT-HALF SEPARATES: TB <x> (SE), TR <x> (SE), D <x> (SE)"      D <= -.06 and |D| >= 3 SE
  "SPLIT-HALF SEES THE RIVAL BELOW THE DATA'S RESOLUTION: D <x> (SE)"  D < 0 at 3 SE, |D| < .06
  "SPLIT-HALF MOVES THE WRONG WAY: D <x> (SE)"                        D > 0 at 3 SE
  "SPLIT-HALF DOES NOT SEPARATE: D <x> (SE)"                          otherwise
  The same for TRAB, labelled SENSITIVITY.
  DATA (the data-expert cannot be started from this session; its one-pass check is done by hand, written before any
  data byte is read): what answers SH is a log with learner ids, per-attempt correctness, an order and a timestamp (to
  cut sittings and to know the run and position), many sittings per learner. The stopping-hazard corpora:
    assist2012   RESERVED for flight 3. NOT OPENED; nothing read, not even structure.
    ednet-kt1    spent (read by the stopping-hazard study, 12 Nov, and row 28's T-REP, 20 Nov); adults (TOEIC); CC BY-NC
                 4.0 (data/data-sources.json); not on disk (1.2 GB zip, gdrive fetch; never extracted whole).
  Read only if part (b)'s verdict is SPLIT-HALF SEPARATES (a statistic that does not separate the rival is not a
  target for it, and the fetch would cost 1.2 GB of a tight disk): then, by a dated amendment committed before any
  data byte, positivity on structure first (learners with >= 10 sittings of >= 2 attempts, timestamps only; bar 500),
  a synthetic floor on its structure, and then the outcome. Otherwise the verdict on data is "SH AS A TARGET: NOT
  FETCHED (the simulator statistic does not separate the rival)" with what it would take.
  AT3_quit (r(mindset, quit rate)) needs a mindset measure beside stopping logs: the maintainer's dataset index lists pisa2022
  (GROSAGR, age 15; cross-section, no logs), PISA 2018 (candidate), the National Study of Learning Mindsets
  (restricted, not pursued) and ECLS-K:2011 grade 5 grit; none joins a mindset measure with per-attempt stopping.

AMENDMENT 2 (20 Nov 2026, after the first run's floors). WHAT WAS SEEN FIRST: the floor values (F0-F3, FQ, FB0, FB1,
s*) and the report's printed lines; the report also printed the MEASUREMENT line (R's D on LH_mp at L12-off), a hazard
reading, not advice. No advice cell (g_rs, g_sp), no base or rival SH and no RAB value was read before this was
written. Every registered verdict above stands as issued: "ROW 195: NOT READ: F1" and "SPLIT-HALF: NOT READ: FB1".
  Why F1 failed: the plant is seen on LH_mp on all 7 variants (D +.44 to +.55, z 25 to 62), with the sign planted; the
  failing clause is the registered PREDICTION of its design dependence, that it is larger at L24-off than at L8-on. It
  is larger with hints off (L8 +.550 against +.504) but falls with session length (L24-off +.445): the prediction was
  wrong about the plant, not the instrument. F1' (replaces F1's second clause; the first is unchanged and kept): PK's D
  on LH_mp is "+" at 3 SE on every variant (the readout does not saturate anywhere on the grid), and the paired
  difference of PK's D between some pair of variants has |z| >= 4 (21 pairs: the instrument resolves the plant's
  design dependence, in whichever direction). F2, F3, F0, FQ, FR and every verdict rule are unchanged; the (a) verdict
  is re-issued under F1' and labelled "UNDER AMENDMENT 2".
  Why FB1 failed: at a fixed run and position the after-failure stop rate is about .05, with about ten such failures
  per learner per half, so binomial noise swamps a learner term the size of Q_AB's (s* .185 logit): PURE+U.15 read
  +.031 (SE .030), PURE+U.30 +.058 (SE .022). The registered SH cannot see the thing it was meant to see; its verdict
  stays NOT READ, and that is itself the answer about SH as specified (a corpus with this many failures per learner
  could not see attribution-driven quitting through it). SH2 (the amended statistic, same question, more of each
  learner's failures): per learner and half, O/E = stops / expected stops, where a failure's expected stop is the pure
  rule's hazard at its run and position (the PURE hook's formula, computed and not applied, so the learner's own term
  is what O/E keeps; in data, E would come from the corpus's own fitted hazard by run and position); every failure,
  all runs and positions; 120 sittings (the same readout otherwise); learners with >= 3 expected stops in each half;
  SH2 = Spearman-Brown of Pearson r of the halves' O/E. Readout names r195-log2-n1500[-hook]; specs TB, TR, TRAB and
  hooks PURE, U15, U30 on TB, seeds 0-7. Floors FB0' and FB1' as FB0 and FB1 on SH2 (s_f from the same s*). Verdict
  strings as part (b)'s, prefixed "SH2:", with the same .06 data margin and predicted direction. Arithmetic written
  before the run: at about 20 expected stops per half the Poisson variance of log O/E is about .05, so a learner SD of
  .15 logit gives a reliability near .3, inside what 8 seeds of 1,500 learners resolve.

AMENDMENT 3 (20 Nov 2026, after reading Amendment 2's (a) cells). Under F1' every floor passes and the (a) verdict is
"ROW 195: NOT SETTLED: resolution fails at L12-on|g_rs, L24-on|g_sp, L12-off|g_rs, M12-on|g_rs (UNDER AMENDMENT 2)"
(RAB: L12-off|g_rs, L12-off|g_sp); no candidate at search; no cell changes class. The pre-registration names no
widening, so this adds row 89's: B, R and RAB are run on the 8 confirmation seeds (8-11, 13-16) as well, and FR, the
candidate rule and the SETTLED rule are re-applied to every advice cell on all 16 seeds (SE from 16 paired seeds); a
candidate there is confirmed on fresh spent seeds 17-24 by the registered rule. The verdict is re-issued labelled
"UNDER AMENDMENT 3"; Amendment 2's stays on record. Nothing else changes. Written knowing the 8-seed cells (largest
|Delta g| .036, SE .012); widening is the neutral step the resolution rule itself points to, and it can move a cell
either way.

PLACEMENT (section 11; local, the bash cgroup's limit). Row 88's DES job (6
variants, N 400, R5 config) took 24-26 s (diag/out/quit-design-search/records, seconds field); the 7-variant job on the
release base is expected under 60 s; row 12's stoplog job (20 sittings, N 1500) 7-8 s (diag/out/quit-curve/records),
40 sittings under 20 s; peak memory about 400 MB a job (row 89's placement). 57 DES jobs and 48 LOG jobs: about 1
core-hour, about 25 minutes at three workers; launched detached at nice 10 with a tracked watcher, resumable from
kept records.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row195_quit.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row195_quit.py go       # search, log, then confirmation
    LDA_SCRATCH_DIR=<scratch> python3 diag/row195_quit.py report              # diag/out/row195/report.json
    python3 diag/row195_quit.py smoke <scratch dir>                           # N 40, values not printed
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
from clone_lab import Lab, Readout, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row195"
OUT = HERE / "out" / "row195"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = list(range(8))
CONF = [8, 9, 10, 11, 13, 14, 15, 16]
SEEDS16 = SEEDS + CONF  # Amendment 3
CONF3 = list(range(17, 25))
K3, ZS, M, MDATA = 3.0, 4.0, 0.05, 0.06
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
BQ = {**REL, "QUIT_CURVE": 2}
WORLDS = {"B": BQ, "R": {**BQ, "Q_AB": 0.0, "Q_RUN": 0.161}, "RAB": {**BQ, "Q_AB": 0.0},
          "PK": {**BQ, "QC_KSTEP": 1.0}, "PD": {**BQ, "PLANT_DRAW": 1}}
SPECS = {k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()}
SPECS.update({"T" + k: {"set": dict(WORLDS[k])} for k in ("B", "R", "RAB")})
SPECS["base"] = {}
LENGTHS, HINTS = (8, 12, 24), ("on", "off")
VARIANTS = [f"L{L}-{h}" for h in HINTS for L in LENGTHS] + ["M12-on"]
ADV = ("g_rs", "g_sp")
SEARCH = ADV + ("LH_mp", "LQ_mp")
MASTERY = {"criterion": 0.75, "window": 4, "max_attempts": 12}
LOG = {"n": 1500, "start": 46, "sittings": 40, "slots": 24}
HOOKS = {"PURE": {"hook": "pure"}, "U15": {"hook": "pure", "u": 0.15}, "U30": {"hook": "pure", "u": 0.30}}
MIN_HALF = 5


def _drawedit():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.pop(0)
    e = [x for x in RS.EDITS if "PLANT_DRAW:" in x[2] or "PLANT_RESTUDY, PLANT_DRAW" in x[2]]
    assert len(e) == 2, e
    flag, build = e
    return [("world.py", flag[1], flag[1] + "# Rival-screen inert plant (diag/rival_screen.py; 0 = off = HEAD): one "
             "extra draw at the start of build().\nPLANT_DRAW = 0\n"), build]


# ------------------------------------------------------------------------------------------------ designs
def variant_spec(base_spec: dict, v: str) -> dict:
    s = copy.deepcopy(base_spec)
    L, hints = (12, "on") if v == "M12-on" else (int(v.split("-")[0][1:]), v.split("-")[1])
    s["name"] = f"{s['name']}-{v}"
    for arm in s["arms"]:
        for ph in arm["phases"]:
            if ph.get("activity") in ("retrieval", "restudy"):
                ph["attempts_per_skill"] = L // 4 if len(ph["sessions"]) == 4 else L
                if hints == "off":
                    ph["hints"] = "off"
            if v == "M12-on" and arm["name"] == "massed_practice" and ph.get("activity") == "retrieval":
                ph["mastery"] = dict(MASTERY)
    return s


def _logit(p):
    p = min(max(float(p), 1e-9), 1 - 1e-9)
    return math.log(p / (1 - p))


# ------------------------------------------------------------------------------------------------ job side (a)
def des_readout(root, spec, seed, params):
    import numpy as np
    import compile as C
    import evaluate as E
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params["n"])
    WA.install_hints_switch(W)
    qc = int(W.QUIT_CURVE)
    if "QUIT_CURVE" in spec.get("set", {}):
        assert qc == int(spec["set"]["QUIT_CURVE"]), qc
    rec = {"on": False, "arm": None, "F": {}, "P": {}}
    orig_q, orig_p = W.quit_chance, E.practice

    def quit_rec(w, idx, d, slot=None):
        p = orig_q(w, idx, d, slot=slot)
        if rec["on"]:
            k = np.minimum(w.err_run[idx, d], 3).astype(int)
            a = rec["arm"]
            for kk in (1, 2, 3):
                m = k == kk
                rec["F"][a][kk] += int(m.sum())
                rec["P"][a][kk] += float(np.asarray(p)[m].sum())
        return p

    def practice_rec(W_, b, op, *a, **k):
        rec["on"] = op["activity"] != "restudy"
        try:
            return orig_p(W_, b, op, *a, **k)
        finally:
            rec["on"] = False
    W.quit_chance = quit_rec
    E.practice = practice_rec
    levers = C.load_levers()
    base_spec = C.load_spec(Path(root) / "evaluator" / "designs" / "a-spaced-retrieval.yaml")
    plans = {v: C.compile_design(variant_spec(base_spec, v), levers) for v in params["variants"]}
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    st, raw = {}, {}
    n = W.N_LEARNERS
    for v, plan in plans.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res = {}
        for arm in plan["arms"]:
            rec["arm"] = arm["name"]
            rec["F"][arm["name"]] = {1: 0, 2: 0, 3: 0}
            rec["P"][arm["name"]] = {1: 0.0, 2: 0.0, 3: 0.0}
            res[arm["name"]] = E.run_arm(W, W.branch(w), arm, plan, targets, seed)
        raw[v] = res
        x = {a: {o: np.asarray(res[a][o], float) for o in ("delayed_30", "completion")} for a in res}

        def g(a, ref="massed_practice"):
            u, r = x[a]["delayed_30"], x[ref]["delayed_30"]
            u, r = u[~np.isnan(u)], r[~np.isnan(r)]
            sd = math.sqrt((u.var(ddof=1) + r.var(ddof=1)) / 2)
            return float((u.mean() - r.mean()) / sd), float(u.mean() - r.mean())
        F = rec["F"]["massed_practice"]
        P = rec["P"]["massed_practice"]
        fs, ps = sum(F.values()), sum(P.values())
        q = float(np.nanmean(x["massed_practice"]["completion"]))
        grs, crs = g("massed_restudy")
        gsp, csp = g("spaced_retrieval")
        st[v] = {"g_rs": grs, "g_sp": gsp, "C_rs": crs, "C_sp": csp, "Q_mp": q, "LQ_mp": _logit(q),
                 "H_mp": ps / fs if fs else None, "LH_mp": _logit(ps / fs) if fs else None,
                 "fail_per_learner": fs / n, "H_by_k": {kk: (P[kk] / F[kk] if F[kk] else None) for kk in (1, 2, 3)},
                 "F_by_k": dict(F), "arms_d30": {a: float(np.nanmean(x[a]["delayed_30"])) for a in x}}
    W.quit_chance, E.practice = orig_q, orig_p
    CL._assert_tree(root)
    return {"stats": st, "quit_curve": qc, "digest": CL.digest(raw)}


# ------------------------------------------------------------------------------------------------ job side (b)
def log_readout(root, spec, seed, params):
    import numpy as np
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    CL._apply_spec(W, {"world": W}, spec)
    assert int(W.QUIT_CURVE) == 2
    W.N_LEARNERS = n = int(params["n"])
    T = int(params["slots"])
    hook, u_sd = params.get("hook"), float(params.get("u", 0.0))
    u = np.random.default_rng([seed, 1951]).normal(0, u_sd, n) if u_sd else np.zeros(n)
    orig = W.quit_chance

    def pure_logit(w, idx, d, slot):
        p = np.asarray(orig(w, idx, d, slot=slot), float)
        lg = np.log(p / (1 - p))
        k = w.err_run[idx, d]
        run = W.Q_RUN * np.minimum(k, 1) + W.QC_KSTEP * (k >= 2)
        pos = W.QC_GAMMA * np.log2(np.maximum(np.asarray(slot) + 1, W.QC_T0) / W.QC_T0)
        trait = lg - W.Q0 - run - pos
        return p, W.Q0 + run + pos + trait.mean()

    def q_pure(w, idx, d, slot=None):
        return 1 / (1 + np.exp(-(pure_logit(w, idx, d, slot)[1] + u[idx])))
    qf = q_pure if hook == "pure" else orig
    oe = params.get("stat") == "oe"
    O, Ex = np.zeros((n, 2)), np.zeros((n, 2))
    assert hook in (None, "pure"), hook
    w = W.build(seed)
    while w.day < int(params["start"]):
        W.school_day(w)
    every = np.arange(n)
    # counters [learner, half]: stratum A (k 1, t <= 6), stratum B (k 1, all t), stratum C (k 2, t <= 6)
    cnt = {s: {"f": np.zeros((n, 2)), "s": np.zeros((n, 2)), "p": np.zeros((n, 2))} for s in "ABC"}
    ab = np.zeros(n)
    stops = fails = 0
    for sit in range(int(params["sittings"])):
        W.school_day(w)
        h = sit % 2
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
        kc = W.comp(W.MATHS, q)
        tau = W.effort(w, every, W.MATHS)
        stopped = np.zeros(n, bool)
        for slot in range(T):
            idx = np.flatnonzero(~stopped)
            if not len(idx):
                break
            y = W.attempt(w, idx, W.MATHS, np.full(len(idx), kc), np.full(len(idx), -1), tau=tau[idx] - 0.05 * slot,
                          cued=np.ones(len(idx), bool), log=False)
            failed = idx[~y]
            if not len(failed):
                continue
            kr = w.err_run[failed, W.MATHS].copy()
            isab = w.last_attr[failed] == 1
            if oe:  # Amendment 2: the pure rule's expected stop, computed and not applied
                p0, lgp = pure_logit(w, failed, W.MATHS, slot)
                p = 1 / (1 + np.exp(-(lgp + u[failed]))) if hook == "pure" else p0
                np.add.at(Ex[:, h], failed, 1 / (1 + np.exp(-lgp)))
            else:
                p = qf(w, failed, W.MATHS, slot=slot)
            st_ = w.rng.random(len(failed)) < p
            stopped[failed[st_]] = True
            stops += int(st_.sum())
            fails += len(failed)
            for s_, m in (("A", (kr == 1) & (slot < 6)), ("B", kr == 1), ("C", (kr == 2) & (slot < 6))):
                np.add.at(cnt[s_]["f"][:, h], failed[m], 1)
                np.add.at(cnt[s_]["s"][:, h], failed[m], st_[m])
                np.add.at(cnt[s_]["p"][:, h], failed[m], p[m])
            np.add.at(ab, failed[(kr == 1) & isab], 1)
            if oe:
                np.add.at(O[:, h], failed, st_)
    W.quit_chance = orig
    CL._assert_tree(root)

    def sh(s_):
        f, s = cnt[s_]["f"], cnt[s_]["s"]
        keep = (f >= MIN_HALF).all(1)
        if keep.sum() < 10:
            return {"n": int(keep.sum()), "r": None, "sb": None}
        a, b = s[keep, 0] / f[keep, 0], s[keep, 1] / f[keep, 1]
        r = float(np.corrcoef(a, b)[0, 1])
        pa, pb = cnt[s_]["p"][keep, 0] / f[keep, 0], cnt[s_]["p"][keep, 1] / f[keep, 1]
        rp = float(np.corrcoef(pa, pb)[0, 1])
        return {"n": int(keep.sum()), "r": r, "sb": 2 * r / (1 + r), "r_true_hazard": rp,
                "mean_rate": float(np.concatenate([a, b]).mean())}
    fA = cnt["B"]["f"].sum(1)
    k10 = fA >= 10
    share = ab[k10] / fA[k10]
    var_true = float(share.var(ddof=1) - (share * (1 - share) / fA[k10]).mean()) if k10.sum() > 1 else float("nan")
    out = {"SH": sh("A"), "SH_k1_all_t": sh("B"), "SH_k2": sh("C"), "stops_per_failure": stops / max(fails, 1),
           "ab_share_mean": float(share.mean()) if k10.any() else None,
           "ab_share_sd_true": math.sqrt(var_true) if var_true > 0 else 0.0, "n_ab": int(k10.sum()),
           "s_star": float(W.Q_AB) * (math.sqrt(var_true) if var_true > 0 else 0.0)}
    if oe:
        keep = (Ex >= 3).all(1)
        a, b = O[keep, 0] / Ex[keep, 0], O[keep, 1] / Ex[keep, 1]
        r = float(np.corrcoef(a, b)[0, 1]) if keep.sum() >= 10 else None
        out["SH2"] = {"n": int(keep.sum()), "r": r, "sb": (2 * r / (1 + r)) if r is not None else None,
                      "mean_E_half": float(Ex[keep].mean()) if keep.any() else None,
                      "mean_OE": float(np.concatenate([a, b]).mean()) if keep.any() else None}
        cnt["OE"] = {"O": O, "E": Ex}
    dig = CL.digest({s_: {k: v.round(6).tolist() for k, v in c.items()} for s_, c in cnt.items()})
    return {"stats": out, "digest": dig}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def rd(kind, hook=None):
    if kind == "des":
        return Readout.custom("row195_quit:des_readout", {"n": 400, "variants": VARIANTS}, name="r195-des-n400")
    p = dict(LOG)
    name = "r195-log-n1500"
    if kind == "log2":  # Amendment 2
        p.update({"sittings": 120, "stat": "oe"})
        name = "r195-log2-n1500"
    if hook:
        p.update(HOOKS[hook])
        name += "-" + hook.lower()
    return Readout.custom("row195_quit:log_readout", p, name=name)


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/row195_quit.py"])
    L.apply_edits(_drawedit(), label="inert plant PLANT_DRAW (rival_screen.EDITS' build() edit)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(r, tree, spec, s, pythonpath=PYPATH) for s in seeds]


def _run(L, jobs):
    r = L.run(jobs, workers=WORKERS)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"


def part_a3(L, ok, final):
    """Amendment 3: FR, candidates and SETTLED on 16 seeds; confirmation on 17-24."""
    out = {}
    for sp in ("R", "RAB"):
        c = cells(L, sp, SEEDS16, ADV)
        fr = [k for k in c if K3 * c[k]["se"] > .05]
        cand = sorted([k for k in c if abs(c[k]["z"]) >= ZS and (abs(c[k]["D"]) >= M or (
            c[k]["base_class"] and c[k]["spec_class"] and c[k]["base_class"] != c[k]["spec_class"]))],
            key=lambda k: -abs(c[k]["D"]))[:2]
        top = max(c, key=lambda k: abs(c[k]["D"]))
        conf = {}
        if cand and sp == "R" and final:
            cc = cells(L, "R", CONF3, ADV)
            for k in cand:
                x = cc[k]
                x["confirmed"] = (x["sign"] != "0" and (x["D"] > 0) == (c[k]["D"] > 0) and (abs(x["D"]) >= M or (
                    x["base_class"] and x["spec_class"] and x["base_class"] != x["spec_class"])))
                conf[k] = x
        cf = [k for k, x in conf.items() if x["confirmed"]]
        pre = "" if sp == "R" else "SENSITIVITY (RAB, Q_AB 0 only): "
        if not ok:
            v_ = "ROW 195: NOT READ (floors)"
        elif cf:
            x = conf[cf[0]]
            v_ = (f"ROW 195: SEPARATED FOR ADVICE: {cf[0].replace('|', ', ')}: Delta g {x['D']:+.3f} (SE {x['se']:.3f}); "
                  f"B g {x['base']:+.3f}, R g {x['spec']:+.3f}")
        elif cand and sp == "R" and not final:
            v_ = "PENDING CONFIRMATION"
        elif not fr:
            x = c[top]
            v_ = (f"ROW 195: SETTLED FOR ADVICE ON THIS GRID: no variant separates attribution/error-run-quitting from "
                  f"the base by .05 SD (largest |Delta g| {abs(x['D']):.3f} (SE {x['se']:.3f}) at {top.replace('|', ', ')})")
        else:
            v_ = f"ROW 195: NOT SETTLED: resolution fails at {', '.join(fr)}"
        if sp == "RAB" and cand:
            v_ += f" (candidates at 16 seeds, not confirmed for RAB: {', '.join(cand)})"
        out[sp] = {"cells": c, "FR_fail": fr, "candidates": cand, "largest_adv": top, "confirmation": conf,
                   "verdict": pre + v_ + " (UNDER AMENDMENT 3)"}
    out["candidates"] = out["R"]["candidates"]
    return out


def go3():
    L = lab()
    _run(L, [j for sp in ("B", "R", "RAB") for j in J(L, rd("des"), sp, CONF)])
    rep = report(final=False)
    if rep["a3"]["candidates"]:
        _run(L, J(L, rd("des"), "B", CONF3) + J(L, rd("des"), "R", CONF3))
    report(final=True)


def go2():
    """Amendment 2: the SH2 jobs (no new DES jobs; the confirmation runs only if the re-issued (a) has candidates)."""
    L = lab()
    jobs = []
    for sp in ("TB", "TR", "TRAB"):
        jobs += J(L, rd("log2"), sp, SEEDS)
    for h in HOOKS:
        jobs += J(L, rd("log2", h), "TB", SEEDS)
    _run(L, jobs)
    rep = report(final=False)
    if rep["a"].get("candidates"):
        _run(L, J(L, rd("des"), "B", CONF) + J(L, rd("des"), "R", CONF))
    report(final=True)


def go():
    L = lab()
    jobs = J(L, rd("des"), "base", [0], tree="head") + J(L, rd("des"), "base", [0])
    for sp in ("B", "R", "PK", "PD", "RAB"):
        jobs += J(L, rd("des"), sp, SEEDS)
    for sp in ("TB", "TR", "TRAB"):
        jobs += J(L, rd("log"), sp, SEEDS)
    for h in HOOKS:
        jobs += J(L, rd("log", h), "TB", SEEDS)
    _run(L, jobs)
    rep = report(final=False)
    cand = rep["a"].get("candidates", [])
    if cand:
        _run(L, J(L, rd("des"), "B", CONF) + J(L, rd("des"), "R", CONF))
    report(final=True)


def _ps(xs):
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else float("nan")
    se = sd / math.sqrt(n)
    return {"mean": m, "se": se, "n": n, "z": m / se if se > 0 else (0.0 if m == 0 else float("inf"))}


def _cls(p):
    lo, hi = p["mean"] - K3 * p["se"], p["mean"] + K3 * p["se"]
    if lo >= M:
        return "ARM AHEAD"
    if hi <= -M:
        return "REFERENCE AHEAD"
    if -M < lo and hi < M:
        return "NO MATERIAL DIFFERENCE"
    return None


def _sign(p):
    return "+" if p["mean"] > K3 * p["se"] else ("-" if p["mean"] < -K3 * p["se"] else "0")


def _load(L, r, spec, seeds, tree="edit"):
    recs = L.load(r, tree, spec, seeds, strict=True)
    assert [x["seed"] for x in recs] == list(seeds), (r.name, spec, [x["seed"] for x in recs])
    return recs


def cells(L, spec, seeds=SEEDS, stats=SEARCH, variants=VARIANTS):
    A = {x["seed"]: x["stats"] for x in _load(L, rd("des"), "B", seeds)}
    B = {x["seed"]: x["stats"] for x in _load(L, rd("des"), spec, seeds)}
    out = {}
    for v in variants:
        for s_ in stats:
            d = _ps([B[s][v][s_] - A[s][v][s_] for s in seeds])
            b, r = _ps([A[s][v][s_] for s in seeds]), _ps([B[s][v][s_] for s in seeds])
            out[f"{v}|{s_}"] = {"D": d["mean"], "se": d["se"], "z": d["z"], "sign": _sign(d), "base": b["mean"],
                                "base_se": b["se"], "spec": r["mean"], "spec_se": r["se"],
                                "base_class": _cls(b) if s_ in ADV else None,
                                "spec_class": _cls(r) if s_ in ADV else None}
    return out


def part_a(L, final):
    out = {"floors": {}}
    h, e = _load(L, rd("des"), "base", [0], tree="head"), _load(L, rd("des"), "base", [0])
    out["floors"]["F0"] = h[0]["digest"] == e[0]["digest"]
    qc = all(x["quit_curve"] == 2 for sp in ("B", "R", "RAB", "PK", "PD") for x in _load(L, rd("des"), sp, SEEDS))
    out["floors"]["FQ"] = qc
    pk = cells(L, "PK")
    f1 = pk["L24-off|LH_mp"]["sign"] == "+" and pk["L24-off|LH_mp"]["D"] > pk["L8-on|LH_mp"]["D"]
    out["floors"]["F1"] = {"L24-off": pk["L24-off|LH_mp"], "L8-on": pk["L8-on|LH_mp"], "pass": f1,
                           "PK_LH_by_variant": {v: pk[f"{v}|LH_mp"]["D"] for v in VARIANTS}}
    # Amendment 2, F1': + at 3 SE on every variant, and some pair of variants differs at |z| >= 4
    A0 = {x["seed"]: x["stats"] for x in _load(L, rd("des"), "B", SEEDS)}
    P0 = {x["seed"]: x["stats"] for x in _load(L, rd("des"), "PK", SEEDS)}
    dv = {v: [P0[s][v]["LH_mp"] - A0[s][v]["LH_mp"] for s in SEEDS] for v in VARIANTS}
    pairs = {f"{a}-{b}": _ps([x - y for x, y in zip(dv[a], dv[b])]) for i, a in enumerate(VARIANTS)
             for b in VARIANTS[i + 1:]}
    top_pair = max(pairs, key=lambda k: abs(pairs[k]["z"]))
    allp = all(pk[f"{v}|LH_mp"]["sign"] == "+" for v in VARIANTS)
    out["floors"]["F1_amended"] = {"all_plus": allp, "top_pair": top_pair, "top_pair_stat": pairs[top_pair],
                                   "pass": allp and abs(pairs[top_pair]["z"]) >= ZS}
    pd = cells(L, "PD")
    fl = [k for k, c in pd.items() if abs(c["z"]) >= ZS]
    out["floors"]["F2"] = {"flagged": fl, "max_abs_z": max(abs(c["z"]) for c in pd.values()), "pass": len(fl) <= 1}
    res = {sp: cells(L, sp) for sp in ("R", "RAB")}
    rk, pkk = abs(res["R"]["L12-on|LH_mp"]["D"]), abs(pk["L12-on|LH_mp"]["D"])
    out["floors"]["F3"] = {"PK": pkk, "R": rk, "ratio": pkk / rk if rk else None,
                           "pass": bool(rk) and 1 / 3 <= pkk / rk <= 3}
    ok_reg = out["floors"]["F0"] and qc and f1 and out["floors"]["F2"]["pass"] and out["floors"]["F3"]["pass"]
    out["floors"]["pass_registered"] = ok_reg
    ok = (out["floors"]["F0"] and qc and out["floors"]["F1_amended"]["pass"] and out["floors"]["F2"]["pass"]
          and out["floors"]["F3"]["pass"])
    out["floors"]["pass"] = ok
    out["registered_verdict"] = "ROW 195: NOT READ: F1" if not ok_reg else None
    for sp in ("R", "RAB"):
        c = res[sp]
        fr = [k for k in c if k.split("|")[1] in ADV and K3 * c[k]["se"] > .05]
        cand = sorted([k for k in c if k.split("|")[1] in ADV and abs(c[k]["z"]) >= ZS and
                       (abs(c[k]["D"]) >= M or (c[k]["base_class"] and c[k]["spec_class"]
                                                and c[k]["base_class"] != c[k]["spec_class"]))],
                      key=lambda k: -abs(c[k]["D"]))[:2]
        adv = [k for k in c if k.split("|")[1] in ADV]
        top = max(adv, key=lambda k: abs(c[k]["D"]))
        meas = max([k for k in c if k.split("|")[1] in ("LH_mp", "LQ_mp")], key=lambda k: abs(c[k]["z"]))
        r = {"cells": c, "FR_fail": fr, "candidates": cand, "largest_adv": top, "meas_top": meas}
        conf = {}
        if cand and sp == "R" and final:
            cc = cells(L, "R", CONF, ADV)
            for k in cand:
                x = cc[k]
                x["confirmed"] = (x["sign"] != "0" and (x["D"] > 0) == (c[k]["D"] > 0) and
                                  (abs(x["D"]) >= M or (x["base_class"] and x["spec_class"]
                                                        and x["base_class"] != x["spec_class"])))
                conf[k] = x
        r["confirmation"] = conf
        pre = "" if sp == "R" else "SENSITIVITY (RAB, Q_AB 0 only): "
        cf = [k for k, x in conf.items() if x["confirmed"]]
        if not ok:
            bad = [f for f in ("F0", "FQ", "F1_amended", "F2", "F3") if not (out["floors"][f] if isinstance(out["floors"][f], bool)
                                                                       else out["floors"][f]["pass"])]
            v_ = f"ROW 195: NOT READ: {', '.join(bad)}"
        elif cf:
            k = cf[0]
            x = conf[k]
            cl = "; CLASS CHANGE" if x["base_class"] and x["spec_class"] and x["base_class"] != x["spec_class"] else ""
            v_ = (f"ROW 195: SEPARATED FOR ADVICE: {k.replace('|', ', ')}: Delta g {x['D']:+.3f} (SE {x['se']:.3f}); "
                  f"B g {x['base']:+.3f}, R g {x['spec']:+.3f}{cl}")
        elif cand and sp == "R" and not final:
            v_ = "PENDING CONFIRMATION"
        elif not fr:
            x = c[top]
            v_ = (f"ROW 195: SETTLED FOR ADVICE ON THIS GRID: no variant separates attribution/error-run-quitting from "
                  f"the base by .05 SD (largest |Delta g| {abs(x['D']):.3f} (SE {x['se']:.3f}) at {top.replace('|', ', ')})")
        else:
            v_ = f"ROW 195: NOT SETTLED: resolution fails at {', '.join(fr)}"
        if sp == "RAB" and cand:
            v_ += f" (candidates at search, not confirmed for RAB: {', '.join(cand)})"
        x = c[meas]
        r["verdict"] = pre + v_ + (" (UNDER AMENDMENT 2)" if not ok_reg else "")
        r["measurement"] = pre + (f"MEASURABLE AT {meas.replace('|', ' / ')}: D {x['D']:+.4f} (SE {x['se']:.4f})"
                                  if abs(x["z"]) >= ZS else "NO MEASUREMENT ON THE GRID SEES IT")
        out[sp] = r
    raw = {sp: cells(L, sp, stats=("C_rs", "C_sp")) for sp in ("R",)}
    out["row88_leads"] = {"L24-on|C_rs": raw["R"]["L24-on|C_rs"], "L8-off|C_sp": raw["R"]["L8-off|C_sp"],
                          "L8-off|C_sp_signs": {"B": _sign({"mean": raw["R"]["L8-off|C_sp"]["base"],
                                                            "se": raw["R"]["L8-off|C_sp"]["base_se"]}),
                                                "R": _sign({"mean": raw["R"]["L8-off|C_sp"]["spec"],
                                                            "se": raw["R"]["L8-off|C_sp"]["spec_se"]})}}
    out["candidates"] = out["R"]["candidates"]
    out["verdict"] = out["R"]["verdict"]
    return out


def part_b(L):
    def stat(spec, hook=None, key="SH"):
        recs = _load(L, rd("log", hook), spec, SEEDS)
        return [x["stats"][key]["sb"] for x in recs], recs
    out = {"floors": {}}
    tb, rtb = stat("TB")
    s_star = _ps([x["stats"]["s_star"] for x in rtb])
    pure = _ps(stat("TB", "PURE")[0])
    u15, u30 = _ps(stat("TB", "U15")[0]), _ps(stat("TB", "U30")[0])
    sf = "U15" if s_star["mean"] <= .225 else "U30"
    pf = u15 if sf == "U15" else u30
    out["floors"] = {"s_star": s_star, "FB0": {"PURE": pure, "pass": abs(pure["mean"]) <= .03},
                     "FB1": {"s_f": sf, "U15": u15, "U30": u30,
                             "pass": _sign(pf) == "+" and u30["mean"] > u15["mean"]}}
    ok = out["floors"]["FB0"]["pass"] and out["floors"]["FB1"]["pass"]
    out["floors"]["pass"] = ok
    B = _ps(tb)
    out["TB"] = B
    out["TB_detail"] = {k: _ps([x["stats"][k]["sb"] for x in rtb]) for k in ("SH_k1_all_t", "SH_k2")}
    out["TB_n"] = [x["stats"]["SH"]["n"] for x in rtb]
    out["TB_true_hazard_r"] = _ps([x["stats"]["SH"]["r_true_hazard"] for x in rtb])
    for sp in ("TR", "TRAB"):
        v, recs = stat(sp)
        d = _ps([a - b for a, b in zip(v, tb)])
        R = _ps(v)
        pre = "" if sp == "TR" else "SENSITIVITY (TRAB, Q_AB 0 only): "
        if not ok:
            bad = [f for f in ("FB0", "FB1") if not out["floors"][f]["pass"]]
            vs = f"SPLIT-HALF: NOT READ: {', '.join(bad)}"
        elif d["mean"] <= -MDATA and abs(d["z"]) >= K3:
            vs = (f"SPLIT-HALF SEPARATES: TB {B['mean']:.3f} (SE {B['se']:.3f}), {sp} {R['mean']:.3f} (SE {R['se']:.3f}), "
                  f"D {d['mean']:+.3f} (SE {d['se']:.3f})")
        elif d["mean"] < 0 and abs(d["z"]) >= K3:
            vs = f"SPLIT-HALF SEES THE RIVAL BELOW THE DATA'S RESOLUTION: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        elif d["mean"] > 0 and abs(d["z"]) >= K3:
            vs = f"SPLIT-HALF MOVES THE WRONG WAY: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        else:
            vs = f"SPLIT-HALF DOES NOT SEPARATE: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        out[sp] = {"SH": R, "D": d, "detail": {k: _ps([x["stats"][k]["sb"] for x in recs]) for k in
                                               ("SH_k1_all_t", "SH_k2")},
                   "true_hazard_r": _ps([x["stats"]["SH"]["r_true_hazard"] for x in recs]),
                   "stops_per_failure": _ps([x["stats"]["stops_per_failure"] for x in recs]), "verdict": pre + vs}
    out["TB_stops_per_failure"] = _ps([x["stats"]["stops_per_failure"] for x in rtb])
    out["verdict"] = out["TR"]["verdict"]
    out["data"] = ("SH AS A TARGET: NOT FETCHED (the simulator statistic does not separate the rival)"
                   if not out["verdict"].startswith("SPLIT-HALF SEPARATES") else "READ BY AMENDMENT (see docstring)")
    return out


def part_b2(L):
    """Amendment 2: SH2 (O/E over all failures, 120 sittings)."""
    def stat(spec, hook=None):
        recs = _load(L, rd("log2", hook), spec, SEEDS)
        return [x["stats"]["SH2"]["sb"] for x in recs], recs
    tb, rtb = stat("TB")
    s_star = _ps([x["stats"]["s_star"] for x in rtb])
    pure = _ps(stat("TB", "PURE")[0])
    u15, u30 = _ps(stat("TB", "U15")[0]), _ps(stat("TB", "U30")[0])
    sf = "U15" if s_star["mean"] <= .225 else "U30"
    pf = u15 if sf == "U15" else u30
    out = {"floors": {"s_star": s_star, "FB0'": {"PURE": pure, "pass": abs(pure["mean"]) <= .03},
                      "FB1'": {"s_f": sf, "U15": u15, "U30": u30,
                               "pass": _sign(pf) == "+" and u30["mean"] > u15["mean"]}}}
    ok = out["floors"]["FB0'"]["pass"] and out["floors"]["FB1'"]["pass"]
    out["floors"]["pass"] = ok
    B = _ps(tb)
    out["TB"] = B
    out["TB_n"] = [x["stats"]["SH2"]["n"] for x in rtb]
    out["TB_mean_E_half"] = _ps([x["stats"]["SH2"]["mean_E_half"] for x in rtb])
    for sp in ("TR", "TRAB"):
        v, recs = stat(sp)
        d = _ps([a - b for a, b in zip(v, tb)])
        R = _ps(v)
        pre = "SH2: " if sp == "TR" else "SENSITIVITY (TRAB, Q_AB 0 only): SH2: "
        if not ok:
            vs = "SPLIT-HALF: NOT READ: " + ", ".join(f for f in ("FB0'", "FB1'") if not out["floors"][f]["pass"])
        elif d["mean"] <= -MDATA and abs(d["z"]) >= K3:
            vs = (f"SPLIT-HALF SEPARATES: TB {B['mean']:.3f} (SE {B['se']:.3f}), {sp} {R['mean']:.3f} (SE {R['se']:.3f}), "
                  f"D {d['mean']:+.3f} (SE {d['se']:.3f})")
        elif d["mean"] < 0 and abs(d["z"]) >= K3:
            vs = f"SPLIT-HALF SEES THE RIVAL BELOW THE DATA'S RESOLUTION: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        elif d["mean"] > 0 and abs(d["z"]) >= K3:
            vs = f"SPLIT-HALF MOVES THE WRONG WAY: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        else:
            vs = f"SPLIT-HALF DOES NOT SEPARATE: D {d['mean']:+.3f} (SE {d['se']:.3f})"
        out[sp] = {"SH2": R, "D": d, "n": [x["stats"]["SH2"]["n"] for x in recs], "verdict": pre + vs}
    out["verdict"] = out["TR"]["verdict"]
    out["data"] = ("SH AS A TARGET: NOT FETCHED (the simulator statistic does not separate the rival)"
                   if "SPLIT-HALF SEPARATES" not in out["verdict"] else "READ BY AMENDMENT (none written yet)")
    return out


def report(final=True):
    L = lab()
    rep = {"label": "fix-queue row 195; development evidence on spent seeds; diag/row195_quit.py docstring",
           "a": part_a(L, final), "b": part_b(L)}
    try:
        rep["b2"] = part_b2(L)
    except AssertionError:
        rep["b2"] = None
    try:
        rep["a3"] = part_a3(L, rep["a"]["floors"]["pass"], final)
    except AssertionError:
        rep["a3"] = None
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(rep["a"]["verdict"])
    print(rep["a"]["RAB"]["verdict"])
    print(rep["a"]["R"]["measurement"])
    print(rep["b"]["verdict"])
    print(rep["b"]["TRAB"]["verdict"])
    if rep["a3"]:
        print(rep["a3"]["R"]["verdict"])
        print(rep["a3"]["RAB"]["verdict"])
    if rep["b2"]:
        print(rep["b2"]["verdict"])
        print(rep["b2"]["TRAB"]["verdict"])
    return rep


def smoke(scr):
    """N 40, two variants and 4 sittings, on a throwaway lab: the engine runs; values are not printed."""
    L = Lab(Path(scr) / "lab", keep=False)
    L.freeze(extra_files=[f"{WMREL}/diag/row195_quit.py"])
    L.apply_edits(_drawedit(), label="inert")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    r1 = Readout.custom("row195_quit:des_readout", {"n": 40, "variants": ["L8-off", "M12-on"]}, name="smoke-des")
    r2 = Readout.custom("row195_quit:log_readout", {**LOG, "n": 60, "sittings": 4}, name="smoke-log")
    r3 = Readout.custom("row195_quit:log_readout", {**LOG, "n": 60, "sittings": 4, **HOOKS["U15"]}, name="smoke-log-u")
    t0 = time.time()
    res = L.run([L.job(r1, "edit", "PD", 0, PYPATH), L.job(r1, "head", "base", 0, PYPATH), L.job(r2, "edit", "TR", 0, PYPATH),
                 L.job(r3, "edit", "TB", 0, PYPATH)], workers=2, quiet=True)
    print("smoke:", {k: v for k, v in res.items() if k != "failed"}, "failed:", [f[:4] + (str(f[4])[:300],) for f in res["failed"]],
          f"{time.time() - t0:.0f} s")


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else "report"
    if cmd == "smoke":
        smoke(a[1])
    else:
        {"setup": setup, "go": go, "go2": go2, "go3": go3, "report": report}[cmd]()


if __name__ == "__main__":
    main()
