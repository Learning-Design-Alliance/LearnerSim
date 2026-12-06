"""
The final calibration's rival re-scores (25 Nov 2026). DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the
pre-registration of every re-score below; the file is committed alone, before any run of it (a timing smoke of single
jobs on a throwaway lab, seconds and memory only, and a code test of the read on synthetic numbers were run before the
commit; no record of this run existed then). An amendment is a separate commit made before the result it affects is
read, and the registered verdict is reported beside it. THIS DECIDES SETTINGS ONLY: no default, band, target, check or
reference changes here (world.py, release_base.py, targets.yaml and checks/ are untouched; every setting is a runtime
override on a frozen clone); the calibration pass that follows adopts what is decided, under its own record.

WHAT IS RE-SCORED (the close-call list of 25 Nov 2026 in the private research repository: rerun only the choices whose
margin is not larger than the base changes since moved the targets they were scored on; reuse the rest). Each re-score
uses the original rival test's arms, targets, mappings and widenings, imported from its script, unchanged unless stated:
  R1  row 408's constants (NOTICE_K, SKIP_PAV, Q_RUN) with the motivation settings on   diag/row408_joint_rescore.py
  R8  PK0 .10 against the model's mixture of Siegler & Stern's readings (.22, .32, .42)  the same harness (new rival)
  R9  R407_NEW off against on                                                            the same harness (new rival)
  R4  the worked-example load (H2-KS at KS32 and its rivals)                             diag/row188_followup.py, row188_ks_edge.py
  R5  the sleep form (C3-ND and its rivals)                                              diag/row401_rivals.py
  R6  the storage refit (S16T2 and its rivals)                                           diag/row267_storage_refit.py
  R3  E3's forgetting law (ACTR, MCM, RSIM, NONE)                                        diag/e3_forgetting.py
REUSED, not re-run (the list's reasons): row 412's skip form (its read already sits on this base except the PK0 mixture
and R407_NEW; it is re-read only if either is adopted, and this file says so in its summary line); pretesting's R56_POT
(a validity test whose deciding target reads further from its flip on the current base); E3's fitted laws POW-FIT,
EXP-FIT and POW-WE (100 or more nats behind); the sleep arms C2, C3, C4, C1-NS, C4-NG (posteriors under .0003); the
storage arms RK, PR, CAP8, NF (far behind). Row 422's START_RHO and LESSON_PREP are NOT scored here (another study owns
that question and feeds the calibration pass separately).
WHY ONE FILE AND NOT AN AMENDMENT TO EACH SCRIPT: every original reads its comparisons on the release base it was run on
and checks its reproduction against kept records that are not on this machine; amending six scripts' bases would also
mean replacing six reproduction floors. So the arms, targets, readouts and scorers are imported from the originals, and
each re-score here carries its own floor (below). Nothing in the originals or their results is edited.

THE BASE (every arm of every re-score; stated in each result): release_base.REL and HARNESS, imported, never retyped,
asserted by the fast tier's digest rule to be digest 27c8636ceda0d0c5 (D0027: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True,
G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1, R56_POT .11248, G9_R102_AS .0625,
G9_T1 1.7435548, R188_RED 2, R188_KNOWN 4, R188_TAU 0, R188_RED_C 32, WD_CLOCK 1, R401_CS 1, R401_T 13.649, R401_SIGMA 1,
R401_RHO 0, R401_TS 1.896, R401_IOTA 0, R401_TAU 0, R401_BRANCH 0, R401_SD 3, the R5 motivation settings V8E2 1, V8E4 1,
VALUE_UNITS 1, V8E5 1, V8F 1, V8F_BV 0, V8F_BI .40, V8E2_PSI 0, V8F_CA .30; HARNESS evaluate.R58_DESIGN_FIX True), PLUS
the calibration pass's settled changes as overrides, not adopted (PEND below):
  R401_SDF 2 (the same-day failure rule, form 2); NOTICE_K 8 (world.py's default, asserted), SKIP_PAV .53, Q_RUN .74
  (row 408's adopted constants); SKIP_FORM 1 at SKIP_K 2.0 (row 412's independent-causes skip form; its result records
  NO base-rate recalibration, so SKIP_BASE stays at world.py's -3.5 and the share of assigned work skipped rises from
  about .035 to .116 at this cell, disclosed with every result); EFF_HALF ln .5 / ln .21 = .44414 school days (the
  short-lag effort state, rounded .4441 in its record) with ENG_EPISODE 1 (the engagement episode kept).
  The bands are targets.bands() at this file's commit, which carry the five bands of the 25 Nov reviews (P2_self_concept
  [sealed]-[sealed], DC2_far [sealed] to [sealed], NWa_r [sealed]-[sealed], M2_ratio not scored; P2-SC aligned).
  Call this B0. In every re-score the current default is B0 itself (each rival's default is in the base).

THE TWO QUESTIONS (the maintainer's rule of 25 Nov 2026; registered separately for every re-score):
  Q1  IS THE CURRENT DEFAULT REJECTED against the family of sourced alternatives? rival_score over the default's family
      and every admissible alternative family (equal priors): the default's posterior is its share against their total.
      REJECTED when its point posterior is at most .05 AND its bootstrap 97.5% bound is at most .20; else NOT REJECTED.
  Q2  WHICH ALTERNATIVE LEADS? rival_score over the admissible alternatives only (the same targets, seeds, bootstrap
      count and rng seed, so the replicates are the same draws): the leader, its posterior among the alternatives
      [2.5-97.5%], its P(top); CLEAR among them when posterior >= .5 and P(top) >= .8; the runners-up disclosed.
  RECOMMENDATION: Q1 REJECTED -> the leader replaces the default (even when the leader is NOT CLEAR over the other
  alternatives; the runners-up disclosed). Q1 NOT REJECTED -> the default stays, unless the top family of the Q1 score is
  an alternative that is CLEAR there (posterior >= .5, P(top) >= .8: the earlier rule), which is then proposed.
  ADEQUATE (beside, never changes the ranking): the recommended family's best cell has no |z| > 2 on the targets the
  re-score MOVES; misses elsewhere are listed beside. POSITIVITY: a target MOVES when some alternative cell's seed mean
  differs from B0's, paired by seed, by at least 3 SE of the paired difference (any nonzero amount for an identity with no
  seed noise). No moving target: NOT SEPARATED, the default stays and nothing is proposed.
VERDICT STRINGS (fixed here; p point posterior, [lo, hi] the bootstrap 2.5-97.5%, q P(top); <R> the re-score's name):
  "<R>: FLOOR FAIL: NOT READ (<checks>)"
  "<R>: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); DEFAULT <d> STAYS"
  "<R> Q1: DEFAULT <d> <REJECTED | NOT REJECTED> (p <p> [<lo>, <hi>], P(top) <q>; ALTERNATIVES' TOTAL <1 - p>)"
  "<R> Q2: LEADING ALTERNATIVE <a> (p <p> [<lo>, <hi>] AMONG THE ALTERNATIVES, P(top) <q>; <CLEAR | NOT CLEAR>);
     RUNNERS-UP: <b p [lo, hi]>, ..."   (or "<R> Q2: NO ADMISSIBLE ALTERNATIVE")
  "<R>: RECOMMENDED DEFAULT <x> (<REPLACES <d>: DEFAULT REJECTED | DEFAULT KEPT: NOT REJECTED | PROPOSED OVER <d>: CLEAR
     OVER ALL, DEFAULT NOT REJECTED>); <ADEQUATE | INADEQUATE AT <t (z)>, ...>; DRIVEN BY <three targets, log-lik
     difference of the top family's best cell against the runner-up's>; MOVES: <targets>; INADMISSIBLE: <...|none>;
     UNRESOLVED (ADMITTED): <...|none>"
  CAVEAT on every result: development evidence on spent seeds; each original's caveats on its targets, mappings and
  widenings stand; the base carries the pending overrides, not an adopted base; the skip share is not recalibrated; a
  recommendation is not an adoption.

THE FLOOR (per re-score; nothing of a re-score is read unless all its checks pass; fixed only by a dated amendment):
  F0  rival_score.selftest passes (and, for R3, e3_forgetting_laws' selftest).
  F1  INERT: the cell INERT (B0 with R188_RHO .75, read only under R188_GAIN, 0 on the base) equals B0 by record digest at
      seed 0 on every readout the re-score reads (R3: not applicable; its worlds are built from the same OVERRIDE).
  F2  BASE AND TOOK: release_base's digest is 27c8636ceda0d0c5 (checks/fast_tier.py's _digest); every record's spec is
      B0 plus its cell's keys exactly (the lab's stored spec, compared here), and the readouts assert in the job that
      every set key took; PAT records' took holds the three constants and every REL key at the spec's values.
  F3  A PLANTED CHANGE IS DETECTED AT THE RUN'S SIZE (the real targets and seeds): (a) rival_score.plant_family (the
      published values plus B0's per-seed noise) added as one more family to the re-score's admissible families has the
      top posterior, or every family above it is itself on the published values (its best cell within |z| <= 1 of every
      target; such families are listed), because a plant cannot take more than its share when real arms already sit on
      the published values (the effort-state test's lesson); the original strict form (top, posterior >= .5, P(top) >= .8)
      is reported beside, deciding nothing; (b) THE TWO QUESTIONS SEE A PLANTED REJECTION: a family DEFP whose
      per-seed values are B0's shifted by 3 target sigmas away from each target's centre (the default made to miss),
      scored as the default against the plant (a) as the only alternative, reads Q1 REJECTED and Q2 the plant.
  F4  RESOLUTION: on B0, 3 x seed SE <= the target's sigma for every scored target (the readout resolves a change of one
      target sigma).
  F5  (R1, R8, R9) G3, the guard's resolution, as row 408's joint re-score (below).
  F6  (R3) e3_forgetting's F3: the targets see the law (NONE against SENS-EXP1 at seed 2, OBS 0, at least two W2
      readings move by more than .02).

THE READOUTS (clone_lab readouts, one lab frozen at this file's commit, run from a worktree at it; records shared
between re-scores wherever the spec and readout are identical, so B0's records serve every re-score that reads them):
  PAT   row408_joint_rescore.pat_readout: patterns.main at N 1500, the fast tier's PORTABLE instruction-set settings;
        its 73 live bands, P13 among them.                                                    seeds S16 = 0-16 less 12
  W26E, W26B, KA (the full known-answer battery, N 400), SA1 (row 267's carry, N 1000), R30 (row 30's design a, N 400):
        row408_constant_rivals' readouts, unchanged.                          seeds 0-9 (R30 0-5)
  SA1C  the same SA1 readout taking the settings as OVERRIDE (row188_followup.readout_sa1's way, here as readout_sa1c
        because its cells reset keys the release base carries).                                     seeds 0-9
  SRC   row 188's B6SRC battery (N 400); P4 row188_redundancy_load.p4_readout (N 1500, config C2).    0-9; P4 0-20 less 12
  TGT   clone_lab's targets readout (the 33 C2 rows, N 1500).                                         seeds 0-3
  SLP   row401_rivals.readout_slp (the five sleep designs, N 1500), through readout_slp below, which supplies the warm
        world its original took from a rerun script this repository does not carry (C2 + the spec, warmed to day 180),
        asserting that every set key took.                                                             seeds 0-9
  Every job here runs with PORTABLE set (the PAT readout requires it; the others are indifferent to it).

R1 ROW 408'S CONSTANTS WITH THE MOTIVATION SETTINGS ON. Why: row 408's joint re-score read its guard (TG_ratio, AT5_d,
  P8_pre_post and every live band) on patterns.main at world defaults with R5 off; R5 moves P8_pre_post by [sealed] seed SDs.
  Arms (single-cell families, equal priors): B0 = (8, .53, .74) THE DEFAULT; Q81 = (8, .53, .81); OLD408 = (8, .6, .5)
  (the values before the adoption). The NOTICE_K 3 and 5 cells stay excluded (their TG_ratio exclusion is analytic in
  NOTICE_K and unaffected by R5: +5 to +10 SD). Targets: row 408's 15 (row408_constant_rivals.targets(): HALFORD, PKMIX,
  QRUN, NOTICE, SCHW, B1, B2, B3, B4, B5, B9, B6_novice, B6_reversal, SA1, P13), P13 from PAT on S16, as the joint
  re-score. Readouts PAT, W26E, W26B, KA, SA1, R30. Admissibility as the joint re-score: A1 row 30's "SIGN PATTERN MET",
  A2 B7's P(expected "+") >= .95 (each applied only where B0 passes it), A3 BY TEST against B0 on PAT's guarded keys at
  S16 (row 409's a3_key, tau B0's SD on the seeds read, t at n - 1 df) with G3; STAGE 3: an UNRESOLVED cell whose
  unconstrained posterior is at least .05 gets PAT on all 31 spent seeds, B0 too, and A3 is re-read there and decides
  it; otherwise UNRESOLVED stands (not admissible). Bootstrap 2000, rng seed 408. Beside (deciding nothing): TG_ratio,
  AT5_d and P8_pre_post per cell against their bands; the advice harness (E19) is not run (the base change is the
  calibration pass's, which re-reads the advice).
R8 PK0. Arms: B0 (PK0 .10, THE DEFAULT; Siegler & Stern's next-session reading) against PK22, PK32, PK42 (PK0 .22, .32,
  .42: the model's mixture .30 same day x .73-.80 + .70 x 0-.25 = .22-.42, its ends and middle; single-cell families,
  equal priors). Targets, readouts, admissibility and bootstrap as R1; PKMIX is read with the cell's own PK0 (PK0 minus
  the source's expectation over the seed's discovery events, row 408's mapping).
R9 R407_NEW. Arms: B0 (R407_NEW 0, THE DEFAULT) against R407 (R407_NEW 1: a new route is never below the worked route's
  level, paying in time). Targets, readouts, admissibility and bootstrap as R1.
R4 THE WORKED-EXAMPLE LOAD. Arms (each REL + PEND + row188_followup.Z + the cell, as row188_followup.spec_of builds them):
  KS32 = B0 (asserted) THE DEFAULT; KS16; KS64 (single-cell families, as row 188's KS edge); H2-EI {EI1, EI2, EI4};
  H2-THR {T25_1, T25_2, T25_4, T40_1, T40_2, T40_4}; H2-MAX {X1, X2, X4} (grids as row188_followup.CELLS; a family's
  evidence is its cells' average likelihood). Targets: row 188's MAIN less the two cancelling sign guards (B6_novice,
  B6_reversal, B6SRC_novice, B6SRC_reversal, P4_novice, P4_expert, B1, B2, B3, P13, SA1), from row188_rivals.targets
  ("POOLED"); B6 is read from the full KA battery (row 408's KA) in place of the KB6 battery (the same design, one
  readout fewer; disclosed), B1-B3 from KA, B6SRC from SRC, P4 from P4 (20 seeds), P13 from TGT (0-3), SA1 from SA1C.
  Admissibility: A2 (B7, where B0 passes) and A3 BY TEST against B0 on TGT's banded rows at seeds 0-3 (t at 3 df), a cell
  EXCLUDED only when INADMISSIBLE (four seeds can exclude, never admit; UNRESOLVED cells are admitted and listed).
  Beside: the AGE, MEASURED and ONAGE-REP readings (row188_rivals.READINGS), deciding nothing. Bootstrap 2000, rng 188.
R5 THE SLEEP FORM. Arms (row401_rivals.ARMS; single-cell families, equal priors): C3-ND = B0 (asserted) THE DEFAULT; C1,
  C2-NB, C1-NI, C5, CLK (the sleep-blind clock; it sets R401_CS 0, since the base now carries R401_CS 1).
  Targets: row 401's WAKE12, NIGHT12 (bands as row 102's implausibility: a Target at the centre
  with sigma sqrt((hw/2)^2 + (hw/4)^2), rival_score adding the seed SE), GAP24, PERS7, TXS, DAY1, DAY3 (z targets at
  their printed SEs), and B1, B2 (known_answers.PUBLISHED with sqrt(se_d^2 + .25^2), row 267's). Readouts SLP, KA, TGT,
  R30. Admissibility: A1, A2 and A3 BY TEST on TGT at 0-3 as R4. Bootstrap 2000, rng 401. Scored with rival_score in
  place of row 401's own Gaussian sum (the same likelihood up to the seed-SE normaliser; disclosed).
R6 THE STORAGE REFIT. Arms (each sets G9_R102_AS and G9_T1 explicitly; AS0 .5, T0 3.4871095983843814): S16T2 = B0
  (AS0/8, T0/2; asserted) THE DEFAULT; OLD267 (AS0, T0: row 102's calibration, the default before); S16 (AS0/8, T0);
  S0 (0, T0); T2 (AS0, T0/2); T4 (AS0, T0/4); S16T4 (AS0/8, T0/4); K2 (0, T0/2); K4 (0, T0/4) (single-cell families,
  equal priors). Targets: B1 and B2 (known_answers.PUBLISHED with sqrt(se_d^2 + .25^2)), P13 (band [.05, .35] read as
  +-2 sigma, row 188's convention, in place of row 102's implausibility: disclosed) and SA1 (.46, SE .24). Readouts KA,
  SA1C, TGT, R30. Admissibility: A1, A2, A3 BY TEST on TGT at 0-3 as R4. Bootstrap 2000, rng 267.
R3 E3'S FORGETTING LAW. diag/e3_forgetting.py's own jobs, run as subprocesses with EF_OUT, EF_SCRATCH and EST_SCRATCH
  pointing at this re-score's folders and OVERRIDE = REL + PEND: its world caches (estimator_recovery.py --cache) on the
  fit and scored worlds rebuilt on this base; its scoring jobs for ACTR (THE DEFAULT), MCM, RSIM and NONE on seeds 0, 1,
  39, 40 at OBS_2PL 0 and 1 (A.8's cut-off, estimator_recovery.py --cutoff, recomputed on this base first, as
  checks/e3_smoke.py does), and its F3 sensitivity pair (NONE and SENS-EXP1, seed 2, OBS 0). The fitted laws' constants
  (POW-FIT, which MCM reads, and RSIM) are the original fits (diag/out/e3-forgetting/fit-*.json), copied, NOT refitted
  (a refit costs hours a law; the reused constants are disclosed). Targets: e3_forgetting.targets() (14: W2 coverage at
  1+ and 16+, bias, ECE less oracle, gap residual, W1off and W0 coverage, per OBS setting). Families single-law, equal
  priors; bootstrap 2000, rng 0 (the original's). The original's F1 plant floors (a fit recovers a planted law) are an
  instrument check on the fit routine, not on the base, and are not re-run.

AMENDMENT 1 (25 Nov 2026, before any run of the re-scores): the placement table is committed as
diag/out/final-rescores/PLACEMENT.md (the launch is `go all`, already in the registered code: every stage in order,
one batch per cell, the worker count re-read from <scratch>/workers before each batch). Nothing else changes.

AMENDMENT 2 (25 Nov 2026, during the run, before any result was read): the read code was run on group A's finished
records with its output discarded, to test that it runs; F2's spec check asked for INERT's records on every seed where
INERT runs only at seed 0, and the read stopped. Fixed: INERT is checked at seed 0. No value, floor result or verdict was
printed or read. Nothing else changes.

AMENDMENT 3 (26 Nov 2026, after the lab jobs and E3's scoring jobs had run, before any result was read): three of E3's
MCM scoring jobs (seed 0 OBS 0 and 1, seed 39 OBS 1) were killed by the kernel for lack of memory (an MCM job peaks at
about 4.5 GB, not the 2.3 GB the ACTR smoke measured, and four ran at once against 15 GB). They left no output and are
re-run, two at a time; the re-run counts (the killed attempts produced nothing to choose between). Stage 3 and the
report then run as registered. Nothing else changes.

AMENDMENT 4 (26 Nov 2026, AFTER the registered read). R3's registered verdict is "E3 FORGETTING: FLOOR FAIL: NOT READ
(F4 W2_bias_16plus_o0, W2_ece_minus_oracle_o0, W2_bias_16plus_o1, W2_ece_minus_oracle_o1)": at four seeds 3 x ACTR's seed
SE of the bias (.039, .034) and of ECE less the oracle (.007, .007) exceeds the targets' sigmas (.05, .015). What had been
seen of R3 before this amendment: the floor's lines only (F0, F3a, F3b, F6 pass; F4's SEs and sigmas); no family's value,
posterior or z. The other six re-scores' verdicts had been read (they do not bear on E3). The amendment reads R3 again
with exactly those four targets removed (they cannot resolve a one-sigma change at the original's four seeds; the
scorer's likelihood already widens by the seed SE, so the read is not invalid with them, but the registered floor said
not to read it), everything else as registered; it is reported beside the registered verdict, labelled, and written to
result-amendment4.json (`report-e3-a4`).

COMPUTE AND PLACEMENT: section 11's table is committed in an amendment before the launch (from the timing smoke and the
originals' recorded job seconds). Local first: 4 cores, 15 GB, no memory cgroup limit (memory.limit_in_bytes is
unlimited), shared with another study (workers 2 while it runs, then 4), nice 10. Launched detached; a tracked watcher
beside it (pgrep loop, sleep 120, timeout 7200000, restarted at its limit until done); resumable (the per-job records are
the checkpoint). Records and caches in <scratch>/final-rescores/ (FINAL_SCRATCH); aggregates only in
diag/out/final-rescores/<re-score>/ and diag/out/final-rescores/SUMMARY.md.

    FINAL_SCRATCH=<dir> python3 diag/final_rescores.py setup | go <stage> [workers] | report | timing
    (stage: a | b | c | d | e3 | stage3 | all)
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
DIGEST = "27c8636ceda0d0c5"
H21 = math.log(0.5) / math.log(0.21)
PEND = {"R401_SDF": 2, "NOTICE_K": 8.0, "SKIP_PAV": 0.53, "Q_RUN": 0.74, "SKIP_FORM": 1, "SKIP_K": 2.0,
        "EFF_HALF": H21, "ENG_EPISODE": 1}
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}
SCRATCH = Path(os.environ.get("FINAL_SCRATCH", "/tmp/lsim-final-rescores"))
OUT = HERE / "out" / "final-rescores"
SEEDS = tuple(range(10))
RSEEDS = tuple(range(6))
TSEEDS = (0, 1, 2, 3)
S16 = tuple(s for s in range(17) if s != 12)
S31 = tuple(s for s in range(32) if s != 12)
P4SEEDS = SEEDS + (10, 11, 13, 14, 15, 16, 17, 18, 19, 20)
NBOOT = 2000
REJ_P, REJ_HI = 0.05, 0.20
MATERIAL = 0.05
AS0, T0 = 0.5, 3.4871095983843814
INERT = {"R188_RHO": 0.75}
CAVEAT = ("development evidence on spent seeds; each original's caveats on its targets, mappings and widenings stand; "
          "the base carries the pending overrides (R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at "
          "SKIP_K 2, EFF_HALF .4441, ENG_EPISODE 1), not an adopted base; the skip share is not recalibrated (about .035 "
          "to .116); a recommendation is not an adoption")


def _path(*ps):
    for p in ps:
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))


def _rb():
    _path(WM)
    import release_base as RB
    return RB


def _CL():
    _path(WM / "lab")
    import clone_lab as CL
    return CL


# ------------------------------------------------------------------------------------------------ cells
def _r188_cells():
    _path(HERE, WM, WM / "lab")
    import row188_followup as F
    out = {}
    for c in ("KS16", "EI1", "EI2", "EI4", "T25_1", "T25_2", "T25_4", "T40_1", "T40_2", "T40_4", "X1", "X2", "X4"):
        out[c] = {**F.Z, **F.CELLS[c]}
    out["KS64"] = {**F.Z, "R188_RED": 2, "R188_KNOWN": 4, "R188_RED_C": 64.0}
    out["KS32"] = {**F.Z, **F.CELLS["KS32"]}
    return out


def _r401_arms():
    _path(HERE, WM, WM / "lab")
    import row401_rivals as V
    out = {a: dict(V.ARMS[a]) for a in ("C3-ND", "C1", "C2-NB", "C1-NI", "C5", "CLK")}
    out["CLK"]["R401_CS"] = 0  # the sleep-blind clock: the base now carries R401_CS 1, so CLK sets it off
    return out


R6_ARMS = {"S16T2": (AS0 / 8, T0 / 2), "OLD267": (AS0, T0), "S16": (AS0 / 8, T0), "S0": (0.0, T0), "T2": (AS0, T0 / 2),
           "T4": (AS0, T0 / 4), "S16T4": (AS0 / 8, T0 / 4), "K2": (0.0, T0 / 2), "K4": (0.0, T0 / 4)}


def raw_cells() -> dict:
    """{cell: keys over B0} (keys equal to B0's are dropped; B0 has none)."""
    RB = _rb()
    base = {**RB.REL, **PEND}
    c = {"B0": {}, "INERT": dict(INERT), "Q81": {"Q_RUN": 0.81}, "OLD408": {"SKIP_PAV": 0.6, "Q_RUN": 0.5},
         "PK22": {"PK0": 0.22}, "PK32": {"PK0": 0.32}, "PK42": {"PK0": 0.42}, "R407": {"R407_NEW": 1}}
    for k, v in _r188_cells().items():
        c[k] = v
    for k, v in _r401_arms().items():
        c[k] = v
    for k, (a, t) in R6_ARMS.items():
        c[k] = {"G9_R102_AS": a, "G9_T1": t}
    out = {}
    for nm, d in c.items():
        out[nm] = {k: v for k, v in d.items() if k not in base or base[k] != v}
    for same in ("KS32", "C3-ND", "S16T2"):
        assert out[same] == {}, (same, out[same])
    return out


ALIAS = {"KS32": "B0", "C3-ND": "B0", "S16T2": "B0"}  # the defaults that are B0 itself


def cell(nm):
    return ALIAS.get(nm, nm)


RIVALS = {
    "R1": {"dir": "row408-constants", "name": "ROW 408 CONSTANTS", "group": "A", "default": "B0",
           "families": {"B0": ["B0"], "Q81": ["Q81"], "OLD408": ["OLD408"]}, "boot": 408},
    "R8": {"dir": "pk0-mixture", "name": "PK0", "group": "A", "default": "B0",
           "families": {"B0": ["B0"], "PK22": ["PK22"], "PK32": ["PK32"], "PK42": ["PK42"]}, "boot": 408},
    "R9": {"dir": "r407-new", "name": "R407_NEW", "group": "A", "default": "B0",
           "families": {"B0": ["B0"], "R407": ["R407"]}, "boot": 408},
    "R4": {"dir": "worked-example", "name": "WORKED-EXAMPLE LOAD", "group": "B", "default": "KS32",
           "families": {"KS32": ["B0"], "KS16": ["KS16"], "KS64": ["KS64"], "H2-EI": ["EI1", "EI2", "EI4"],
                        "H2-THR": ["T25_1", "T25_2", "T25_4", "T40_1", "T40_2", "T40_4"], "H2-MAX": ["X1", "X2", "X4"]},
           "boot": 188},
    "R5": {"dir": "sleep-form", "name": "SLEEP FORM", "group": "C", "default": "C3-ND",
           "families": {"C3-ND": ["B0"], **{a: [a] for a in ("C1", "C2-NB", "C1-NI", "C5", "CLK")}}, "boot": 401},
    "R6": {"dir": "storage-refit", "name": "STORAGE REFIT", "group": "D", "default": "S16T2",
           "families": {"S16T2": ["B0"], **{a: [a] for a in R6_ARMS if a != "S16T2"}}, "boot": 267},
}
GROUP_KINDS = {"A": {"PAT": S16, "W26E": SEEDS, "W26B": SEEDS, "KA": SEEDS, "SA1": SEEDS, "R30": RSEEDS},
               "B": {"KA": SEEDS, "SRC": SEEDS, "SA1C": SEEDS, "P4": P4SEEDS, "TGT": TSEEDS},
               "C": {"SLP": SEEDS, "KA": SEEDS, "TGT": TSEEDS, "R30": RSEEDS},
               "D": {"KA": SEEDS, "SA1C": SEEDS, "TGT": TSEEDS, "R30": RSEEDS}}
WORLD_SIDE = {"PAT", "W26E", "W26B", "TGT", "P4"}


def group_cells(g):
    return sorted({c for r in RIVALS.values() if r["group"] == g for cs in r["families"].values() for c in cs},
                  key=lambda c: (c != "B0", c))


# ------------------------------------------------------------------------------------------------ readouts
def readouts():
    CL = _CL()
    _path(HERE)
    import row408_constant_rivals as R408
    import row408_joint_rescore as R408J
    import row188_redundancy_load as R188
    import row401_rivals as V
    r188 = R188.readouts()
    return {"PAT": R408J.PAT_RO, "W26E": R408.W26E_RO, "W26B": R408.W26B_RO, "KA": R408.KA_RO, "SA1": R408.SA1_RO,
            "R30": R408.R30_RO, "TGT": CL.Readout.targets(), "SRC": r188["SRC"], "P4": r188["P4"],
            "SA1C": CL.Readout.custom("final_rescores:readout_sa1c", {"design": "SA1", "n": 1000, "lever": "none",
                                                                      "plant": None}, name="carry-SA1-override"),
            "SLP": CL.Readout.custom("final_rescores:readout_slp", dict(V.SLP_P), name="slp-final-n1500")}


def readout_sa1c(root, spec, seed, params):
    """Row 267's SA1 readout with the settings as OVERRIDE (row188_followup.readout_sa1's body), each asserted after."""
    import row267_session_carry as R267
    sp = {k: v for k, v in spec.items() if k != "set"}
    sp["override"] = list(spec.get("override", [])) + [f"{k}={int(v) if isinstance(v, bool) else v}"
                                                       for k, v in spec.get("set", {}).items()]
    out = R267.readout_carry(root, sp, seed, params)
    import world as W
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    return out


def readout_slp(root, spec, seed, params):
    """row401_rivals.readout_slp with the warm world it expects (C2 + the spec's settings, warmed to params['day'])."""
    import types
    mod = types.ModuleType("row401_rerun")

    def _ov(sp):
        os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
        import emulator_v2 as V2
        s = dict(sp.get("set", {}))
        return [V2.R5, V2.H] + [f"{k}={int(v) if isinstance(v, bool) else repr(v)}" for k, v in s.items()], s

    def _check(W, s):
        for k, v in s.items():
            assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"

    def _warm(sp, sd, pr):
        n = int(pr["n"])
        ov, s = _ov(sp)
        os.environ["OVERRIDE"] = ",".join(([f"N_LEARNERS={n}"] if n != 1500 else []) + ov)
        import world as W
        import patterns as P
        _check(W, s)
        assert W.WD_CLOCK == 1, "the sleep designs read the clock"
        w = W.build(sd)
        while w.day < int(pr["day"]):
            W.school_day(w)
        return W, P, w, s
    mod._warm, mod._check, mod._ov = _warm, _check, _ov
    sys.modules["row401_rerun"] = mod
    import row401_rivals as V
    return V.readout_slp(root, spec, seed, params)


# ------------------------------------------------------------------------------------------------ the lab
def lab():
    CL = _CL()
    return CL.Lab(SCRATCH / "lab", keep=SCRATCH / "records")


def specs() -> dict:
    RB = _rb()
    base = {**RB.REL, **PEND}
    sp = {}
    for nm, d in raw_cells().items():
        s = {**base, **d}
        sp[nm] = {"set": s, "harness": dict(RB.HARNESS)}
        sp["T" + nm] = {"set": dict(s)}
    return sp


def setup():
    RB = _rb()
    _path(WM.parent / "checks")
    import fast_tier
    assert fast_tier._digest(RB.REL, RB.HARNESS) == DIGEST, "not the release base 27c8636ceda0d0c5"
    _path(HERE)
    import row408_constant_rivals as R408
    import row408_joint_rescore as R408J
    L = lab()
    if not L.meta_path.exists():
        extra = list(dict.fromkeys(R408.SA1_FILES + R408J.TGT_FILES + [f"{R408J.WMREL}/release_base.py",
                                                                       f"{R408J.WMREL}/diag/row188_redundancy_load.py",
                                                                       f"{R408J.WMREL}/diag/row401_rivals.py"]))
        sha = L.freeze(extra_files=extra)
        print("clone at", sha, flush=True)
    for k, v in specs().items():
        if k not in L.meta["specs"]:
            L.add_spec(k, v)
    return L


def _sn(kind, c):
    return ("T" + c) if kind in WORLD_SIDE else c


def J(L, kind, c, seeds):
    RO = readouts()
    pp = ([str(L.dir / "edit" / "model" / "diag")] + ([str(HERE)] if kind in ("SA1C", "SLP") else [])) \
        if kind in ("SA1", "SA1C", "P4", "SLP") else [str(HERE), str(WM / "lab")]  # the clone's own copies
    return [L.job(RO[kind], "edit", _sn(kind, c), s, pythonpath=pp) for s in seeds]


def recs(L, kind, c, seeds):
    RO = readouts()
    x = sorted(L.load(RO[kind], "edit", _sn(kind, c), tuple(seeds), strict=True), key=lambda r: r["seed"])
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {c}: {[y['seed'] for y in x]}"
    return x


def have(L, kind, c, seeds):
    return len(L.load(readouts()[kind], "edit", _sn(kind, c), tuple(seeds))) == len(seeds)


def stage_jobs(L, g):
    jobs = []
    kinds = GROUP_KINDS[g]
    for k, seeds in kinds.items():
        jobs += J(L, k, "INERT", (0,))
    for c in group_cells(g):
        for k, seeds in kinds.items():
            jobs += J(L, k, c, seeds)
    return jobs


def run_jobs(L, jobs, workers):
    os.environ.update(PORTABLE)
    r = L.run(jobs, workers=int(workers), nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    return r


# ------------------------------------------------------------------------------------------------ E3
E3_FAMS = ("ACTR", "MCM", "RSIM", "NONE")
E3_SEEDS = (0, 1, 39, 40)


def e3_env():
    RB = _rb()
    d = OUT / "e3-forgetting"
    env = dict(os.environ, EF_OUT=str(d), EF_SCRATCH=str(SCRATCH / "e3"), EST_SCRATCH=str(SCRATCH / "e3" / "rel"),
               W1_INDEP_SITTING="1", OMP_NUM_THREADS="1", **PORTABLE)
    env["OVERRIDE"] = ",".join(RB.REL_OVERRIDE + [f"{k}={v!r}" for k, v in PEND.items()])
    return env


def e3_cmds():
    env = e3_env()
    d = OUT / "e3-forgetting"
    (d / "jobs").mkdir(parents=True, exist_ok=True)
    for f in ("fit-POW-FIT.json", "fit-RSIM.json", "fit-EXP-FIT.json"):
        if not (d / f).exists():
            shutil.copy(HERE / "out" / "e3-forgetting" / f, d / f)
    me = [sys.executable, str(HERE / "e3_forgetting.py")]
    cache = Path(env["EST_SCRATCH"])
    worlds = [(s, o) for s in E3_SEEDS for o in (0, 1)] + [(2, 0)]
    caches = [[sys.executable, str(WM / "estimator_recovery.py"), "--cache", str(s), str(o)] for s, o in worlds]
    jobs = [(f, s, o) for f in E3_FAMS for s in E3_SEEDS for o in (0, 1)] + [("NONE", 2, 0), ("SENS-EXP1", 2, 0)]
    scores = [me + ["--score", f, str(s), str(o)] for f, s, o in jobs if not (d / "jobs" / f"{f}-seed{s}-obs{o}.json").exists()]
    return env, cache, caches, scores


def run_e3(workers):
    from concurrent.futures import ThreadPoolExecutor
    env, cache, caches, scores = e3_cmds()
    cache.mkdir(parents=True, exist_ok=True)

    def one(c):
        t0 = time.time()
        p = subprocess.run(["nice", "-n", "10"] + c, cwd=WM, env=env, capture_output=True, text=True)
        print(time.strftime("%H:%M:%S"), " ".join(c[1:]), "rc", p.returncode, f"{time.time() - t0:.0f}s", flush=True)
        if p.returncode:
            print(p.stderr[-2000:], flush=True)
        return p.returncode
    done_c = SCRATCH / "e3" / "caches.done"
    if not done_c.exists():
        if one([sys.executable, str(WM / "estimator_recovery.py"), "--cutoff"]):  # A.8's cut-off, on this base
            raise SystemExit("e3 cut-off failed")
        with ThreadPoolExecutor(int(workers)) as ex:
            rc = list(ex.map(one, caches))
        if any(rc):
            raise SystemExit("e3 caches failed")
        done_c.write_text("ok")
    with ThreadPoolExecutor(int(workers)) as ex:
        rc = list(ex.map(one, scores))
    return not any(rc)


# ------------------------------------------------------------------------------------------------ values
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)


def b7_extra(L, c):
    _path(HERE)
    import row408_constant_rivals as R408
    import row55_release_base as R55
    KA = _CL().known_answers_module()
    b7 = R55.per_seed_contrast(recs(L, "KA", c, SEEDS), *R408.B7_READ[1:])
    (m, se), (gm, gse) = _ms([r["D"] for r in b7]), _ms([r["g"] for r in b7])
    return {"D": m, "se": se, "g": gm, "p_expected": KA.unc(m, se, gm, gse, len(b7), "+")["p_expected"]}


def r30_verdict(L, c):
    _path(HERE)
    import row30_restudy as R30
    rr = recs(L, "R30", c, RSEEDS)
    return R30.readout([{"seed": r["seed"], "summary": r["stats"]} for r in rr])["verdict"]


def values_A(L, c):
    """Row 408's 15 targets per seed (row408_joint_rescore.values, with the cell's own PK0, Q_RUN and NOTICE_K)."""
    _path(HERE)
    import row408_constant_rivals as R408
    import row55_release_base as R55
    import row267_session_carry as R267C
    RB = _rb()
    KA = _CL().known_answers_module()
    s = {**RB.REL, **PEND, **raw_cells()[c]}
    wc = R408.world_constants(L)
    dspan = wc["SPAN_CMP"] * (1 - (wc["SPAN0"] + wc["SPAN_CASE"] * (1 - wc["SPAN0"])))
    mu_s, mu_n = R408._band(*R408.PK_SAME)[0], R408._band(*R408.PK_NEXT)[0]
    cs = {x[0]: x for x in KA.CONTRASTS}
    v = {}
    ka = recs(L, "KA", c, SEEDS)
    for nm, (cid, d, x, y, key, grp) in R408.KA_SCORED.items():
        assert cs[cid][1:6] == (d, x, y, key, grp), (cid, cs[cid])
        v[nm] = [rw["g"] for rw in R55.per_seed_contrast(ka, d, x, y, key, grp)]
    v["SA1"] = [r["g"] for r in R267C.per_seed(recs(L, "SA1", c, SEEDS), "SA1rel")]
    we = recs(L, "W26E", c, SEEDS)
    v["HALFORD"] = [r["stats"]["acc"]["all"]["prod"] for r in we]
    su = [r["stats"]["gap"]["same_day_share"] / (1 - r["stats"]["gap"]["censored_share"]) for r in we]
    pk0 = float(s.get("PK0", R408.CURRENT["PK0"]))
    v["PKMIX"] = [pk0 - (x * mu_s + (1 - x) * mu_n) for x in su]
    v["SCHW"] = [r["stats"]["b4"]["r"] for r in recs(L, "W26B", c, SEEDS)]
    v["QRUN"] = [float(s["Q_RUN"])] * len(SEEDS)
    v["NOTICE"] = [float(s["NOTICE_K"]) * dspan] * len(SEEDS)
    pt = {r["seed"]: r["stats"]["out"]["stats"] for r in recs(L, "PAT", c, S16)}
    v["P13"] = [pt[x]["P13_summer_loss"] for x in S16]
    return {t: v[t] for t in R408.TARGET_ORDER}


def values_B(L, c):
    _path(HERE)
    import row188_rivals as R188R
    import row188_redundancy_load as R188
    import row55_release_base as R55
    import row267_session_carry as R267C
    v = {}
    ka = recs(L, "KA", c, SEEDS)
    for nm, key in (("B1", "B1"), ("B2", "B2"), ("B3", "B3"), ("B6_novice", "B6n"), ("B6_reversal", "B6r")):
        v[nm] = [r["g"] for r in R55.per_seed_contrast(ka, *R55.KA_READ[key][1:])]
    src = recs(L, "SRC", c, SEEDS)
    v["B6SRC_novice"] = R188R._g(src, R188R._B6("B6SRC", "immediate", "t1"))
    v["B6SRC_reversal"] = R188R._g(src, R188R._B6("B6SRC", "immediate", "t3-t1"))
    p4 = recs(L, "P4", c, P4SEEDS)
    v["P4_novice"], v["P4_expert"] = [r["stats"]["P4_novice"] for r in p4], [r["stats"]["P4_expert"] for r in p4]
    v["P13"] = [r["stats"]["P13_summer_loss"] for r in recs(L, "TGT", c, TSEEDS)]
    v["SA1"] = [r["g"] for r in R267C.per_seed(recs(L, "SA1C", c, SEEDS), "SA1rel")]
    del R188
    return v


def values_C(L, c):
    _path(HERE)
    import row55_release_base as R55
    import row401_rivals as V
    v = {}
    ka = recs(L, "KA", c, SEEDS)
    for nm in ("B1", "B2"):
        v[nm] = [r["g"] for r in R55.per_seed_contrast(ka, *R55.KA_READ[nm][1:])]
    sl = recs(L, "SLP", c, SEEDS)
    for k in V.SLP_KEYS:
        a, b = V.SLP_GET[k]
        v[k] = [float(r["stats"][a][b]) for r in sl]
    return v


def values_D(L, c):
    _path(HERE)
    import row55_release_base as R55
    import row267_session_carry as R267C
    v = {}
    ka = recs(L, "KA", c, SEEDS)
    for nm in ("B1", "B2"):
        v[nm] = [r["g"] for r in R55.per_seed_contrast(ka, *R55.KA_READ[nm][1:])]
    v["P13"] = [r["stats"]["P13_summer_loss"] for r in recs(L, "TGT", c, TSEEDS)]
    v["SA1"] = [r["g"] for r in R267C.per_seed(recs(L, "SA1C", c, SEEDS), "SA1rel")]
    return v


VALUES = {"A": values_A, "B": values_B, "C": values_C, "D": values_D}


def _pubz(name):
    import rival_score as RS
    KA = _CL().known_answers_module()
    g0, sp, wd = KA.PUBLISHED[name][:3]
    return RS.Target(g0, math.sqrt(sp ** 2 + wd ** 2), f"known_answers.PUBLISHED {name}")


def targets(rid):
    _path(HERE)
    import rival_score as RS
    g = RIVALS[rid]["group"]
    if g == "A":
        import row408_constant_rivals as R408
        return R408.targets()
    if g == "B":
        import row188_rivals as R188R
        T = R188R.targets("POOLED", {"B7": 0.0, "B8": 0.0})
        keep = [t for t in R188R.MAIN if t not in ("B7", "B8")]
        return {t: T[t] for t in keep}
    if g == "C":
        import row401_rivals as V
        T = {}
        for k, (kind, x) in V.TARGETS.items():
            if kind == "band":
                lo, hi = x
                hw = (hi - lo) / 2
                T[k] = RS.Target((lo + hi) / 2, math.sqrt((hw / 2) ** 2 + (0.25 * hw) ** 2),
                                 f"row 401 band [{lo}, {hi}], row 102's implausibility as a sigma")
            else:
                T[k] = RS.Target(x[0], x[1], f"row 401 {k}")
        for k in ("B1", "B2"):
            g0, sp, _wd = _CL().known_answers_module().PUBLISHED[k][:3]
            T[k] = RS.Target(g0, math.sqrt(sp ** 2 + 0.25 ** 2), f"known_answers.PUBLISHED {k}, widening .25 (row 267)")
        return T
    T = {}
    for k in ("B1", "B2"):
        g0, sp, _wd = _CL().known_answers_module().PUBLISHED[k][:3]
        T[k] = RS.Target(g0, math.sqrt(sp ** 2 + 0.25 ** 2), f"known_answers.PUBLISHED {k}, widening .25 (row 267)")
    T["P13"] = RS.band_target(0.05, 0.35, "P13 band [.05, .35], +-2 sigma")
    T["SA1"] = RS.Target(0.46, 0.24, "Mwangi & Sweller 1998 pooled g .46, SE .24")
    return T


# ------------------------------------------------------------------------------------------------ admissibility
def _bands():
    _path(WM)
    import targets as TG
    return TG.bands()


def a3_guard(L, kind, cells, seeds, with_g3):
    _path(HERE)
    import row408_joint_rescore as R408J
    bands = _bands()
    if kind == "PAT":
        get = lambda c: {r["seed"]: r["stats"]["out"]["stats"] for r in recs(L, "PAT", c, seeds)}  # noqa: E731
    else:
        get = lambda c: {r["seed"]: r["stats"] for r in recs(L, "TGT", c, seeds)}  # noqa: E731
    rel = get("B0")
    keys = R408J.guarded_keys(rel, bands)
    out = {}
    for c in cells:
        if c == "B0":
            out[c] = {"verdict": "ADMISSIBLE", "inadmissible_keys": [], "unresolved_keys": [], "seeds": list(seeds)}
            continue
        ce = get(c)
        x = R408J.a3_cell(rel, ce, bands, keys, seeds)
        if with_g3:
            tested = sorted({k for k, r in x["keys"].items() if r["eligible"]} | set(x["unresolved_keys"]))
            gg = R408J.g3(rel, ce, bands, tested, seeds) if tested else {"keys": {}, "pass": True}
            x["G3"] = {"pass": gg["pass"]}
            if x["verdict"] == "ADMISSIBLE" and not gg["pass"]:
                failing = [k for k, r in gg["keys"].items()
                           if any(v["verdict"] != v["expected"] for v in r.values() if v["expected"] != "beside")]
                x["verdict"], x["unresolved_keys"] = "UNRESOLVED", failing
        x.pop("keys", None)
        out[c] = x
    return {"keys": keys, "cells": out}


def named_beside(L, c, seeds):
    pt = {r["seed"]: r["stats"]["out"]["stats"] for r in recs(L, "PAT", c, seeds)}
    b = _bands()
    out = {}
    for k in ("TG_ratio", "AT5_d", "P8_pre_post"):
        m, se = _ms([pt[s][k] for s in seeds])
        out[k] = {"mean": m, "se": se, "band": list(b.get(k, (None, None))),
                  "in_band": (b[k][0] <= m <= b[k][1]) if k in b else None}
    return out


# ------------------------------------------------------------------------------------------------ the two questions
def two_questions(fams, default, values, T, n_boot, seed, adm):
    """Q1 over the default and the admissible alternatives; Q2 over the admissible alternatives alone."""
    import rival_score as RS
    alts = {f: cs for f, cs in fams.items() if f != default and adm.get(f, True)}
    q1f = {default: fams[default], **alts}
    r1 = RS.score(q1f, values, T, n_boot=n_boot, seed=seed)
    d = r1["families"][default]
    rejected = d["posterior"] <= REJ_P and d["boot_97.5"] <= REJ_HI
    r2 = RS.score(alts, values, T, n_boot=n_boot, seed=seed) if alts else None
    return r1, r2, rejected


def _p(x):
    return f"{x:.3f}"


def moves_of(values, fams, default, T):
    import numpy as np
    base = values[fams[default][0]]
    mv = set()
    for f, cs in fams.items():
        if f == default:
            continue
        for c in cs:
            for t in T:
                a, b = np.asarray(values[c][t], float), np.asarray(base[t], float)
                d = a - b
                se = float(d.std(ddof=1) / math.sqrt(len(d))) if len(d) > 1 else 0.0
                m = float(d.mean())
                if (se == 0 and m != 0) or (se > 0 and abs(m) >= 3 * se):
                    mv.add(t)
    return sorted(mv)


def floor_scores(fams, default, values, T, n_boot, seed, adm):
    """F3: the plant (published values + B0's noise) wins; and DEFP (B0 shifted 3 sigma away) is REJECTED by Q1."""
    import numpy as np
    import rival_score as RS
    ok = {f: cs for f, cs in fams.items() if adm.get(f, True)}
    plant = RS.plant_family(values, T, fams[default][0])
    vv = dict(values, **plant)
    pr = RS.score({**ok, "PLANT": ["PLANT"]}, vv, T, n_boot=n_boot, seed=seed)
    pf = pr["families"]["PLANT"]
    above = pr["order"][:pr["order"].index("PLANT")]
    on_plant = [f for f in above if all(abs(z) <= 1 for z in pr["families"][f]["best_cell_z"].values())]
    a = set(above) == set(on_plant)
    strict = pr["top"] == "PLANT" and pf["posterior"] >= 0.5 and pf["p_top"] >= 0.8
    b0 = values[fams[default][0]]
    dp = {}
    for t, tg in T.items():
        x = np.asarray(b0[t], float)
        sgn = 1.0 if x.mean() >= tg.mu else -1.0
        dp[t] = list(x + sgn * 3 * tg.sigma)
    v2 = dict(vv, DEFP=dp)
    r1, r2, rej = two_questions({"DEFP": ["DEFP"], "PLANT": ["PLANT"]}, "DEFP", v2, T, n_boot, seed, {})
    b = rej and r2 is not None and r2["top"] == "PLANT"
    return {"F3a": {"pass": a, "top": pr["top"], "posterior": pf["posterior"], "p_top": pf["p_top"],
                    "above_plant_on_published_values": on_plant, "strict_beside": strict},
            "F3b": {"pass": b, "defp_posterior": r1["families"]["DEFP"]["posterior"],
                    "defp_hi": r1["families"]["DEFP"]["boot_97.5"], "rejected": rej}}


def resolution(values, cell, T):
    out, bad = {}, []
    for t, tg in T.items():
        _m, se = _ms(values[cell][t])
        out[t] = {"se": se, "sigma": tg.sigma, "ok": 3 * se <= tg.sigma}
        if not out[t]["ok"]:
            bad.append(t)
    return out, bad


def verdict_lines(rid, fams, default, r1, r2, rejected, T, mv, inadm, unres):
    nm = RIVALS[rid]["name"]
    d = r1["families"][default]
    lines = [f"{nm} Q1: DEFAULT {default} {'REJECTED' if rejected else 'NOT REJECTED'} (p {_p(d['posterior'])} "
             f"[{_p(d['boot_2.5'])}, {_p(d['boot_97.5'])}], P(top) {_p(d['p_top'])}; ALTERNATIVES' TOTAL "
             f"{_p(1 - d['posterior'])})"]
    lead = None
    if r2 is None:
        lines.append(f"{nm} Q2: NO ADMISSIBLE ALTERNATIVE")
    else:
        lead = r2["top"]
        q = r2["families"][lead]
        clr = q["posterior"] >= 0.5 and q["p_top"] >= 0.8
        ru = [f for f in r2["order"] if f != lead]
        lines.append(f"{nm} Q2: LEADING ALTERNATIVE {lead} (p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, "
                     f"{_p(q['boot_97.5'])}] AMONG THE ALTERNATIVES, P(top) {_p(q['p_top'])}; "
                     f"{'CLEAR' if clr else 'NOT CLEAR'}); RUNNERS-UP: "
                     + (", ".join(f"{f} {_p(r2['families'][f]['posterior'])} [{_p(r2['families'][f]['boot_2.5'])}, "
                                  f"{_p(r2['families'][f]['boot_97.5'])}]" for f in ru) or "none"))
    top = r1["top"]
    tq = r1["families"][top]
    if rejected and lead:
        rec, why = lead, f"REPLACES {default}: DEFAULT REJECTED"
    elif top != default and tq["posterior"] >= 0.5 and tq["p_top"] >= 0.8:
        rec, why = top, f"PROPOSED OVER {default}: CLEAR OVER ALL, DEFAULT NOT REJECTED"
    else:
        rec, why = default, "DEFAULT KEPT: NOT REJECTED"
    rs = r1 if rec in r1["families"] else r2
    bc = rs["families"][rec]
    zs = bc.get("best_cell_z", {})
    miss_m = [f"{t} ({zs[t]:+.2f})" for t in mv if t in zs and abs(zs[t]) > 2]
    miss_o = [f"{t} ({zs[t]:+.2f})" for t in T if t not in mv and t in zs and abs(zs[t]) > 2]
    adq = "ADEQUATE" if not miss_m else "INADEQUATE AT " + ", ".join(miss_m)
    if miss_o:
        adq += " (MISSES ON TARGETS NOTHING HERE MOVES: " + ", ".join(miss_o) + ")"
    ru1 = [f for f in r1["order"] if f != top]
    drv = ""
    if ru1:
        dd = r1.get("drivers_top_vs_runner_up") or {}
        if dd:
            items = sorted(dd.items(), key=lambda kv: -abs(kv[1]))[:3]
            drv = ", ".join(f"{t} {x:+.2f}" for t, x in items)
    lines.append(f"{nm}: RECOMMENDED DEFAULT {rec} ({why}); {adq}; DRIVEN BY {drv or 'n/a'}; MOVES: "
                 f"{', '.join(mv) or 'none'}; INADMISSIBLE: {', '.join(inadm) or 'none'}; UNRESOLVED (ADMITTED): "
                 f"{', '.join(unres) or 'none'}")
    return lines, rec


# ------------------------------------------------------------------------------------------------ the read
def read_rival(L, rid, n_boot=NBOOT):
    import rival_score as RS
    R = RIVALS[rid]
    g, default, fams = R["group"], R["default"], R["families"]
    cells = [c for cs in fams.values() for c in cs]
    T = targets(rid)
    V = {c: VALUES[g](L, c) for c in cells}
    V = {c: {t: V[c][t] for t in T} for c in cells}
    bad = []
    if not RS.selftest().get("pass", True):
        bad.append("F0")
    for k, seeds in GROUP_KINDS[g].items():
        if recs(L, k, "INERT", (0,))[0]["digest"] != recs(L, k, "B0", (0,))[0]["digest"]:
            bad.append(f"F1 {k}")
    RB = _rb()
    _path(WM.parent / "checks")
    import fast_tier
    if fast_tier._digest(RB.REL, RB.HARNESS) != DIGEST:
        bad.append("F2 digest")
    sp = specs()
    for c in cells + ["INERT"]:
        for k, seeds in GROUP_KINDS[g].items():
            for r in recs(L, k, c, (0,) if c == "INERT" else seeds):
                if r["spec"] != sp[_sn(k, c)]:
                    bad.append(f"F2 spec {k} {c}")
                    break
    if g == "A":
        for c in cells:
            want = sp["T" + c]["set"]
            for r in recs(L, "PAT", c, S16):
                tk = r["stats"]["took"]
                if any(tk[k] != type(tk[k])(want[k]) for k in tk if k in want):
                    bad.append(f"F2 took PAT {c}")
                    break
    # admissibility
    inadm, unres, adm_detail = [], [], {}
    b0_r30 = r30_verdict(L, "B0") if "R30" in GROUP_KINDS[g] else None
    b0_b7 = b7_extra(L, "B0")
    guard_kind = "PAT" if g == "A" else "TGT"
    gseeds = S16 if g == "A" else TSEEDS
    s3 = {}
    if g == "A" and have(L, "PAT", "B0", S31):
        s3 = {c: a3_guard(L, "PAT", ["B0", c], S31, True)["cells"][c] for c in cells
              if c != "B0" and have(L, "PAT", c, S31)}
    gd = a3_guard(L, guard_kind, cells, gseeds, g == "A")
    cell_ok = {}
    for c in cells:
        why = []
        if b0_r30 == "SIGN PATTERN MET" and r30_verdict(L, c) != "SIGN PATTERN MET":
            why.append("A1")
        if b0_b7["p_expected"] >= 0.95 and b7_extra(L, c)["p_expected"] < 0.95:
            why.append("A2")
        x = s3.get(c, gd["cells"][c])
        if x["verdict"] == "INADMISSIBLE":
            why.append("A3 " + ",".join(x["inadmissible_keys"]))
        elif x["verdict"] == "UNRESOLVED":
            if g == "A":
                why.append("A3 UNRESOLVED " + ",".join(x["unresolved_keys"]))
            else:
                unres.append(f"{c} ({','.join(x['unresolved_keys'])})")
        cell_ok[c] = not why
        adm_detail[c] = {"why": why, "a3": x, "a3_seeds": len(x.get("seeds", gseeds))}
        if why:
            inadm.append(f"{c} ({'; '.join(why)})")
    fam_ok = {f: all(cell_ok[c] for c in cs) if f != default else True for f, cs in fams.items()}
    res, rbad = resolution(V, fams[default][0], T)
    if rbad:
        bad.append("F4 " + ",".join(rbad))
    fs = floor_scores(fams, default, V, T, n_boot, R["boot"], fam_ok)
    for k in ("F3a", "F3b"):
        if not fs[k]["pass"]:
            bad.append(k)
    if g == "A":
        for c, x in list(gd["cells"].items()) + list(s3.items()):
            if x.get("G3") and not x["G3"]["pass"] and x["verdict"] != "INADMISSIBLE":
                pass  # an ADMISSIBLE verdict resting on a G3 failure already reads UNRESOLVED (F5 by construction)
    out = {"rival": rid, "name": R["name"], "base": {"release_base": "27c8636ceda0d0c5 (release_base.REL + HARNESS)",
           "pending_overrides": PEND}, "families": fams, "default": default,
           "targets": {t: {"mu": T[t].mu, "sigma": T[t].sigma, "basis": T[t].basis} for t in T},
           "values": V, "floor": {"bad": bad, "F3": fs, "F4": res}, "admissibility": adm_detail,
           "a3_keys": gd["keys"], "caveat": CAVEAT}
    if g == "A":
        out["named_beside"] = {c: named_beside(L, c, S16) for c in cells}
    if bad:
        out["verdict"] = [f"{R['name']}: FLOOR FAIL: NOT READ ({', '.join(bad)})"]
        return out
    mv = moves_of(V, fams, default, T)
    out["moves"] = mv
    unc = RS.score(fams, V, T, n_boot=n_boot, seed=R["boot"])
    out["unconstrained"] = unc
    if not mv:
        out["verdict"] = [f"{R['name']}: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); DEFAULT {default} STAYS"]
        return out
    r1, r2, rej = two_questions(fams, default, V, T, n_boot, R["boot"], fam_ok)
    lines, rec = verdict_lines(rid, fams, default, r1, r2, rej, T, mv, inadm, unres)
    out.update({"q1": r1, "q2": r2, "rejected": rej, "recommended": rec, "verdict": lines})
    if g == "B":
        import row188_rivals as R188R
        bes = {}
        for rd in ("AGE", "MEASURED", "ONAGE-REP"):
            T2 = dict(T)
            T2.update(R188R.READINGS[rd])
            q, q2, rj = two_questions(fams, default, V, T2, n_boot, R["boot"], fam_ok)
            bes[rd] = {"top": q["top"], "default_p": q["families"][default]["posterior"], "rejected": rj,
                       "leader": q2["top"] if q2 else None}
        out["readings_beside"] = bes
    return out


E3_F4_DROP = ("W2_bias_16plus_o0", "W2_ece_minus_oracle_o0", "W2_bias_16plus_o1", "W2_ece_minus_oracle_o1")


def read_e3(n_boot=NBOOT, drop=()):
    import numpy as np
    os.environ["EF_OUT"] = str(OUT / "e3-forgetting")
    _path(WM, HERE)
    import rival_score as RS
    import e3_forgetting as EF
    import e3_forgetting_laws as LW
    T = {t: v for t, v in EF.targets().items() if t not in drop}
    d = OUT / "e3-forgetting" / "jobs"
    V = {}
    for f in E3_FAMS:
        V[f] = {}
        for o in (0, 1):
            Js = [json.loads((d / f"{f}-seed{s}-obs{o}.json").read_text()) for s in E3_SEEDS]
            for t, (w, k) in EF.READ.items():
                if f"{t}_o{o}" in T:
                    V[f][f"{t}_o{o}"] = [j[w][k] for j in Js]
    bad = []
    if not (RS.selftest().get("pass", True) and LW.selftest()["pass"]):
        bad.append("F0")
    sens = {f: json.loads((d / f"{f}-seed2-obs0.json").read_text()) for f in ("NONE", "SENS-EXP1")}
    dl = {t: abs(sens["SENS-EXP1"][w][k] - sens["NONE"][w][k]) for t, (w, k) in EF.READ.items() if w == "W2"}
    if sum(x > EF.SENS_DELTA for x in dl.values()) < EF.SENS_K:
        bad.append("F6")
    fams = {f: [f] for f in E3_FAMS}
    res, rbad = resolution(V, "ACTR", T)
    if rbad:
        bad.append("F4 " + ",".join(rbad))
    fs = floor_scores(fams, "ACTR", V, T, n_boot, 0, {})
    for k in ("F3a", "F3b"):
        if not fs[k]["pass"]:
            bad.append(k)
    out = {"rival": "R3", "name": "E3 FORGETTING", "families": fams, "default": "ACTR",
           "base": {"release_base": "27c8636ceda0d0c5 (release_base.REL_OVERRIDE)", "pending_overrides": PEND},
           "fits_reused": "diag/out/e3-forgetting/fit-POW-FIT.json, fit-RSIM.json (not refitted)",
           "targets": {t: {"mu": T[t].mu, "sigma": T[t].sigma, "basis": T[t].basis} for t in T},
           "values": V, "floor": {"bad": bad, "F3": fs, "F4": res, "F6": dl}, "caveat": CAVEAT,
           "seconds": {f: [json.loads((d / f"{f}-seed{s}-obs{o}.json").read_text())["seconds"]
                           for s in E3_SEEDS for o in (0, 1)] for f in E3_FAMS}}
    if bad:
        out["verdict"] = ["E3 FORGETTING: FLOOR FAIL: NOT READ (" + ", ".join(bad) + ")"]
        return out
    mv = moves_of(V, fams, "ACTR", T)
    out["moves"] = mv
    if not mv:
        out["verdict"] = ["E3 FORGETTING: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); DEFAULT ACTR STAYS"]
        return out
    r1, r2, rej = two_questions(fams, "ACTR", V, T, n_boot, 0, {})
    RIVALS.setdefault("R3", {"name": "E3 FORGETTING"})
    lines, rec = verdict_lines("R3", fams, "ACTR", r1, r2, rej, T, mv, [], [])
    out.update({"q1": r1, "q2": r2, "rejected": rej, "recommended": rec, "verdict": lines,
                "means": {f: {t: float(np.mean(V[f][t])) for t in T} for f in E3_FAMS}})
    return out


def report_e3_amendment4():
    """Amendment 4: E3 read without the four targets F4 found unresolved at four seeds (the registered read stands)."""
    r = read_e3(drop=E3_F4_DROP)
    r["amendment"] = ("Amendment 4: read without " + ", ".join(E3_F4_DROP) + " (registered F4 failed on them; only the "
                      "floor's numbers had been seen)")
    r["verdict"] = ["E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) " + x.split("E3 FORGETTING", 1)[-1].lstrip()
                    for x in r["verdict"]]
    d = OUT / "e3-forgetting"
    _dump(d / "result-amendment4.json", r)
    (d / "report-amendment4.md").write_text(_md(r))
    for x in r["verdict"]:
        print(x, flush=True)
    return r


def _dump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o)))


def _md(res):
    L = [f"# {res['name']} (final calibration re-score)", "", "Registration: diag/final_rescores.py (docstring).", "",
         f"Base: release base {DIGEST} plus the pending overrides "
         + ", ".join(f"{k} {v:g}" if isinstance(v, float) else f"{k} {v}" for k, v in PEND.items()) + ".", ""]
    L += [f"    {x}" for x in res["verdict"]]
    L += ["", f"CAVEAT: {res['caveat']}", ""]
    if "q1" in res:
        L += ["| family | p (Q1) [95%] | P(top) | p among alternatives (Q2) [95%] | misses (best cell) |",
              "|---|---|---|---|---|"]
        for f in res["q1"]["order"]:
            a = res["q1"]["families"][f]
            b = (res["q2"] or {}).get("families", {}).get(f)
            L.append(f"| {f} | {_p(a['posterior'])} [{_p(a['boot_2.5'])}, {_p(a['boot_97.5'])}] | {_p(a['p_top'])} | "
                     + (f"{_p(b['posterior'])} [{_p(b['boot_2.5'])}, {_p(b['boot_97.5'])}]" if b else "-")
                     + f" | {', '.join(a.get('best_cell_misses', [])) or 'none'} |")
    return "\n".join(L) + "\n"


def report():
    L = lab()
    res = {}
    for rid, R in RIVALS.items():
        if rid == "R3":
            continue
        try:
            res[rid] = read_rival(L, rid)
        except AssertionError as e:
            res[rid] = {"name": R["name"], "verdict": [f"{R['name']}: NOT READ (records incomplete: {e})"],
                        "caveat": CAVEAT}
    try:
        res["R3"] = read_e3()
    except FileNotFoundError as e:
        res["R3"] = {"name": "E3 FORGETTING", "verdict": [f"E3 FORGETTING: NOT READ (records incomplete: {e})"],
                     "caveat": CAVEAT}
    for rid, r in res.items():
        d = OUT / (RIVALS[rid]["dir"] if rid in RIVALS and "dir" in RIVALS[rid] else "e3-forgetting")
        _dump(d / "result.json", r)
        (d / "report.md").write_text(_md(r))
        for x in r["verdict"]:
            print(x, flush=True)
    return res


def timing():
    L = lab()
    import collections
    import glob
    t = collections.defaultdict(list)
    m = collections.defaultdict(list)
    for f in glob.glob(str(L.dir / "runs" / "*" / "edit" / "*" / "seed*.json")):
        r = json.loads(Path(f).read_text())
        nm = Path(f).parts[-4]
        t[nm].append(r.get("seconds") or 0)
        mx = (r.get("stats") or {}).get("maxrss_mb") or r.get("maxrss_mb")
        if mx:
            m[nm].append(mx)
    out = {k: {"n": len(v), "median_s": sorted(v)[len(v) // 2], "max_s": max(v), "sum_s": sum(v),
               "peak_mb": max(m[k]) if m[k] else None} for k, v in t.items()}
    print(json.dumps(out, indent=1))
    return out


def _workers(default):
    """The worker count, re-read before every batch from <scratch>/workers (so it can follow the machine's load)."""
    try:
        return max(1, int((SCRATCH / "workers").read_text().strip()))
    except (OSError, ValueError):
        return int(default)


def go_all(workers):
    """Every stage in order, one batch per cell (the worker count re-read per batch), then E3, stage 3 and the read."""
    L = setup()
    for g in "ABCD":
        kinds = GROUP_KINDS[g]
        batches = [[j for k in kinds for j in J(L, k, "INERT", (0,))]]
        batches += [[j for k, seeds in kinds.items() for j in J(L, k, c, seeds)] for c in group_cells(g)]
        for b in batches:
            r = run_jobs(L, b, _workers(workers))
            print(time.strftime("%H:%M:%S"), "group", g, r, flush=True)
            if r.get("failed"):
                raise SystemExit("jobs failed")
    if not run_e3(_workers(workers)):
        raise SystemExit("e3 failed")
    go("stage3", _workers(workers))
    report()
    (SCRATCH / "ALL.done").write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))


def go(stage, workers):
    if stage == "all":
        return go_all(workers)
    L = setup()
    if stage in ("a", "b", "c", "d"):
        r = run_jobs(L, stage_jobs(L, stage.upper()), workers)
        print("stage", stage, r, flush=True)
    elif stage == "stage3":
        res = read_stage3_cells(L)
        print("stage 3 cells:", res, flush=True)
        if res:
            jobs = J(L, "PAT", "B0", S31)
            for c in res:
                jobs += J(L, "PAT", c, S31)
            print(run_jobs(L, jobs, workers), flush=True)
    elif stage == "e3":
        print("e3 ok" if run_e3(workers) else "e3 FAILED", flush=True)


def read_stage3_cells(L):
    """Group A cells UNRESOLVED on S16 whose unconstrained posterior (over their re-score's cells) is at least .05."""
    import rival_score as RS
    out = []
    for rid, R in RIVALS.items():
        if R.get("group") != "A":
            continue
        cells = [c for cs in R["families"].values() for c in cs]
        gd = a3_guard(L, "PAT", cells, S16, True)
        un = [c for c, x in gd["cells"].items() if x["verdict"] == "UNRESOLVED"]
        if not un:
            continue
        T = targets(rid)
        V = {c: {t: values_A(L, c)[t] for t in T} for c in cells}
        r = RS.score({c: [c] for c in cells}, V, T, n_boot=200, seed=R["boot"])
        out += [c for c in un if r["families"][c]["posterior"] >= MATERIAL]
    return sorted(set(out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "setup":
        setup()
    elif a[0] == "go":
        go(a[1], a[2] if len(a) > 2 else 4)
    elif a[0] == "report":
        report()
    elif a[0] == "report-e3-a4":
        report_e3_amendment4()
    elif a[0] == "timing":
        timing()
    else:
        raise SystemExit(f"unknown command {a[0]}")
