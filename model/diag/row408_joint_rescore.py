"""
Work queue row 408, the joint re-score (David, 24 Nov 2026): NOTICE_K, SKIP_PAV and Q_RUN scored TOGETHER against
every target they move, TG_ratio, AT5_d and P8_pre_post included, at full size over several spent seeds, with row 409's
Q_RUN question (.74 against .81) inside it; the most probable admissible combination is PROPOSED for the release base.
DEVELOPMENT EVIDENCE ON SPENT SEEDS. A PROPOSAL, NOT AN ADOPTION: release_base.py, world.py, patterns.py, the target
registry and every pinned file are untouched; constants are set per job on a frozen clone. This docstring is the
pre-registration; the file is committed alone, before any run of it. Amendments are separate commits made before the
result they affect is read, each saying what had been seen.

WHY. Row 408 (private repository, frozen copy; David, 23 Nov) scored each constant alone against its own source target, the
known-answer battery, SA1 and P13, and guarded with A3 on the targets job's 33 tuned rows only. It proposed Q_RUN .81,
NOTICE_K 3, SKIP_PAV .53 (David, 23 Nov). It never read patterns.py's own statistics, so it missed: NOTICE_K 3 takes TG_ratio
2.57 -> 1.13 (N 1500, seeds 0-3; band >= 1.8; David held NOTICE_K, 24 Nov), and with SKIP_PAV .53 and Q_RUN .81 the fast tier read
P8_pre_post [sealed] against [[sealed], [sealed]], each alone AT5_d [sealed] and [sealed] (N 500, seed 0). David held all three (24 Nov, THE HOLD) at
world.py's 8, .6, .5. Row 409 (31 seeds) found Q_RUN .74 admissible and tied with .81 (p .494 v .495; .5 p .012);
that tie is an input here (David, 24 Nov), not a result to reproduce.

BASE: release_base.REL and HARNESS, imported, never retyped: the current release base on learning-simulator main, merged
into this branch before this commit (R401_SD 3, D0025; world.py's defaults are REL, D0026; at this commit REL is G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1,
R56_POT .11248, G9_R102_AS .0625, G9_T1 1.74355, R188_RED 2, R188_KNOWN 4, R188_TAU 0, R188_RED_C 32, WD_CLOCK 1, R401_CS
1, R401_T 13.649, R401_SIGMA 1, R401_RHO 0, R401_TS 1.896, R401_IOTA 0, R401_TAU 0, R401_BRANCH 0, R401_SD 3; HARNESS
evaluate.R58_DESIGN_FIX True). This is not row 408's base (that of 23 Nov, before D0025), so row 408's and 409's records are not
reproduced here (a statistic beside, deciding nothing, sets REL's means beside row 408 re-read's). Clone: lab/clone_lab.py
frozen at this file's commit (git show), plus row 408's SA1 files and row 410's targets files; without row 408's
diag/row115_slot_tau.patch (as row 410: it is written for the private repository's layout and does not apply here; it is
inert at default, SLOT_TAU = .05 being the literal it replaces); run from a worktree. If main moves mid-run, the run finishes on this commit and
the README says so.

THE GRID (the three constants' published readings and current values, row 408's mapping; every value a runtime
override; each combination one cell and one family, equal priors):
  NOTICE_K {8 (current), 5 (between, the hold's), 3 (row 408's leader; Gick & Holyoak 1983's bound .75-7.1)}
  SKIP_PAV {.6 (current), .53 (row 408's leader; Schwinger et al. 2022's relative bound .53-.94 at SKIP_MAP .5)}
  Q_RUN    {.5 (current), .74, .81 (Johansson et al. 2024, preprint)}
  18 cells. "One value either side" of SKIP_PAV (THE HOLD), fixed here: below .53 there is no published reading (.53 is
  the source's lower bound under row 408's mapping), so none is added; .7047 (the source's point reading) is added, as
  stage 1b, only if every cell with SKIP_PAV .53 or .6 is excluded at stage 1, since .7047 reads SCHW further from the
  source than .6 (row 408: r rises with SKIP_PAV) and can lead only where both are inadmissible.
  Cell names: REL for (8, .6, .5); else N<nk>S<sp>Q<qr>, "." as "p" (e.g. N5S0p53Q0p74).

THE READOUTS (seeds spent only, clone_lab.SPENT, 0-31 less 12):
  PAT   NEW: patterns.main on the clone at N 1500 (world.py's default size), the release base by OVERRIDE as the fast tier
        sets it (REL_OVERRIDE plus the cell's constants), the fast tier's PORTABLE instruction-set settings and one BLAS
        thread; the whole output kept (as checks/fast_tier.py compares it, "seconds" and "version" left out). Its stats
        hold all 73 live bands of targets.bands() (TG_ratio, AT5_d, P8_pre_post, H1_bottom, G1R_*, P13_summer_loss, ...).
        World-side spec "T" + cell. PAT500 is the same at N 500 (the fast world), for the floor only.
  W26E, W26B, KA, SA1, R30, E19, E10: row 408's, imported from diag/row408_constant_rivals.py unchanged (row 26e's world
        capture; row 26b's world capture; the known-answer battery N 400; row 267's SA1 carry N 1000; row 30's design a,
        A1; row 26e's advice harness, E1-E9 and E10). Seeds as row 408: W26E, W26B, KA, SA1 0-9; R30 0-5; E19, E10 all 31.
  NOT RUN: row 408's TGT readout (the targets job, config C2 = emulator R5 + H, N 1500). P13 is read from PAT (the release
        base as it ships and as the fast tier runs it) in place of TGT's C2 world, and the guard reads PAT's 73 live bands
        in place of TGT's 33 C2 rows. Disclosed: the ten explore_selfconcept rows that only TGT computes are not guarded;
        row 409 read them on 31 seeds for Q_RUN .74 and .81 and for COMB (Q_RUN .81, NOTICE_K 3, SKIP_PAV .53) and none
        was INADMISSIBLE or UNRESOLVED.

THE STAGES (pruning by admissibility; the full grid on every readout is about 18 x 16 PAT jobs plus 18 x 64 others, near
11 h at 4 workers, too long locally; see COMPUTE):
  STAGE 1 (the guard screen): PAT on REL at the 16 seeds S16 = 0-16 less 12; PAT on every other cell at seeds 0-3.
    A cell is EXCLUDED at stage 1 when A3 BY TEST (below), run on seeds 0-3 against tau from REL's 16 seeds with t at 3
    df, reads INADMISSIBLE on any key: an interval wholly above one REL seed SD is a resolved exclusion at any seed count
    (row 409's lesson was about 4-seed POINT estimates against a 4-seed SD; here the interval carries the 4 seeds' own
    uncertainty and tau has 16). Few seeds can fail to EXCLUDE (low power), never admit: nothing is admitted at stage 1.
    Excluded cells are not run further and have no score (reported as "EXCLUDED AT STAGE 1 (key move SD [ci])").
  STAGE 1b: the SKIP_PAV .7047 rule above.
  STAGE 2: every cell not excluded: PAT to S16; W26E, W26B, KA, SA1 on 0-9; R30 on 0-5. INERT (REL with R188_RHO .75,
    read only under R188_GAIN, 0 on the base) on PAT, W26E, W26B, KA, SA1 and R30 at seed 0 (F1).
    A3 BY TEST is read on S16 for every cell (t at 15 df), with G3.
  STAGE 3 (by rule): a cell UNRESOLVED at S16 whose unconstrained posterior (over every stage-2 cell, admissible or not)
    is at least .05 gets PAT on every spent seed (31), REL too, and A3 BY TEST is re-read for it on 31 seeds (t at 30
    df), which then decides it. Otherwise UNRESOLVED stands (not admissible; beside: UNRESOLVED admitted).
  STAGE 4 (advice; only for the proposal, if it is not REL): E19 and E10 on all 31 spent seeds for REL and the proposed
    cell; INERT on E19 at seed 0 (AF1).

A3 BY TEST (row 409's rule, ported unchanged in code from the private repository's diag/row409_a3_seeds.py a3_key, which
is frozen there and not edited). Guarded keys: every key with a band in targets.bands() that is finite on every REL PAT
record, P13_summer_loss excepted (it is scored, as in row 408). Per cell and key on the seeds read, paired by seed: tau
= REL's seed SD on those seeds where the cell has them (stage 1: REL's 16); d = cell - REL; m, se = mean, SD/sqrt(n); away
direction +1 above the band, -1 below, from REL's mean; a key whose REL mean is inside its band is eligible only if the
cell's mean is outside it (then the direction is m's sign); a cell mean crossing to the band's other side reads
UNRESOLVED. ADMISSIBLE if not eligible or the 95% interval of the away move lies below +tau; INADMISSIBLE if wholly above;
UNRESOLVED otherwise. Cell: INADMISSIBLE if any key is, ADMISSIBLE if all are, else UNRESOLVED. REL is admissible by
definition. A1 (row 30's sign pattern) and A2 (B7 P(expected) >= .95) are row 408's, applied only where REL passes them.
  G3 (the guard's resolution, row 409's plant): at stage 2 and 3, for every cell and every key that is eligible for it
  (its mean outside the band) or that decided it, plants e'_s = REL_s + x tau + (d_s - mean d) read with direction +1
  and the key eligible: x = 0 and .5 must read ADMISSIBLE, 1.5 INADMISSIBLE, -1.5 ADMISSIBLE. A cell whose ADMISSIBLE
  verdict rests on a key failing G3 reads UNRESOLVED (BELOW THE INSTRUMENT'S RESOLUTION). An INADMISSIBLE verdict needs no
  G3 (its interval already excludes the guard).
  WHY THESE TARGETS AS THE GUARD, NOT IN THE LIKELIHOOD. TG_ratio is a diagnostic row and AT5_d and P8_pre_post are
  held-out rows in the target registry (targets.yaml's role field: "held-out (a test, never used to choose anything)";
  the same convention: "a fit's harm screen (no pattern harmed) is a guard on the fit, not a use of the patterns' rows to
  choose it"). the hold asks for them; A3 is the harm screen, so they decide admissibility and are not in the posterior.
  Beside (S6, deciding nothing): AT5_d and P8_pre_post added to the likelihood as bands read +-2 sigma.

THE TARGETS (the likelihood; row 408's, from its targets(), unchanged): HALFORD, PKMIX, QRUN, NOTICE, SCHW, B1, B2, B3,
B4, B5, B9, B6_novice, B6_reversal, SA1, P13, with row 408's mappings, sigmas and widenings W (QRUN and NOTICE are
identities of the installed value; SCHW is r(performance avoidance, share skipped) against Schwinger et al. 2022 Table 3
.272 [.231, .312], W .10). One change: P13 per seed from PAT on S16 (row 408: TGT on 0-3).

THE SCORE (diag/rival_score.py as committed). Families: the admissible cells, one family each, equal priors; evidence the
cell's Gaussian likelihood over the 15 targets; paired seed bootstrap, 2000 replicates, rng seed 408 (one index vector
over 10 seeds, one over 16 for P13). Reported per cell: posterior, bootstrap 2.5-97.5%, P(top), z per target, misses.
The unconstrained posterior over every stage-2 cell is reported beside. CLEAR: posterior >= .5 and P(top) >= .8; else
LEADING, NOT CLEAR. MOVES (positivity, per constant): a target moves for a constant when some pair of stage-2 cells that
differ only in that constant has a paired seed-mean shift of at least 3 SE (any amount for an identity). No target moving
for any constant: NOT SEPARATED. ADEQUATE: the top cell has no |z| > 2 on targets some constant moves; misses on targets
none of them moves are listed beside. Signs printed with every z (positive = the model above the source).
  MARGINALS (each constant): rival_score with one family per value of the constant holding every admissible cell with
  that value (its evidence is their average likelihood: uniform over the other two constants among admissible cells).
  Q_RUN .74 v .81 (row 409's question): the same with the two families {.74} and {.81} only.

THE VERDICT STRINGS (fixed here; p point posterior, [lo, hi] the bootstrap 2.5-97.5%, q P(top)):
  "ROW 408 JOINT: FLOOR PASS" | "ROW 408 JOINT: FLOOR FAIL: NOT READ (<checks>)"
  "ROW 408 JOINT: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); CURRENT (8, 0.6, 0.5) STAYS"
  "ROW 408 JOINT: NO ADMISSIBLE COMBINATION BUT THE CURRENT; CURRENT (8, 0.6, 0.5) STAYS; INADMISSIBLE: <...>"
  "ROW 408 JOINT: PROPOSED COMBINATION NOTICE_K <a>, SKIP_PAV <b>, Q_RUN <c> (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR |
    LEADING, NOT CLEAR>; <ADEQUATE | INADEQUATE AT <t (z)>, ...> [(MISSES ON TARGETS NONE OF THE THREE MOVES: ...)];
    CURRENT (8, 0.6, 0.5) p <p> [<lo>, <hi>]; DRIVEN BY <three targets, log-lik difference against the runner-up>;
    RIVALS: <the next five cells, p [lo, hi]>; INADMISSIBLE: <cells (keys)>; UNRESOLVED: <cells>; MOVES: <targets>"
    with "CURRENT COMBINATION (8, 0.6, 0.5) KEPT" in place of "PROPOSED COMBINATION ..." when the top cell is REL.
  "ROW 408 JOINT <C> (marginal): <v> p <p> [<lo>, <hi>], P(top) <q>; <CLEAR | LEADING, NOT CLEAR>; <other values p>"
  "ROW 408 JOINT Q_RUN .74 V .81: <v> p <p> [<lo>, <hi>], P(top) <q>; <SEPARATED | NOT SEPARATED>" (SEPARATED = CLEAR)
  "ROW 408 JOINT FOR ROW 412: SKIP_PAV <b> IN THE PROPOSED COMBINATION; <ROW 412'S STAGED READ AT .6 IS FINAL IF IT IS
    ADOPTED | ROW 412 RE-RUNS AT <b> IF IT IS ADOPTED>; SKIP_PAV MARGINAL <CLEAR | NOT CLEAR>"
  "ROW 408 JOINT A3 <cell>: <ADMISSIBLE | INADMISSIBLE AT <key away SD [ci]> | UNRESOLVED AT ...>" (per cell)
  "ROW 408 JOINT NAMED (beside): <cell> TG_ratio <m> AT5_d <m> P8_pre_post <m> (<in | out> of band each)"
  Advice (row 408's rule and lines, "ROW 408" printed "ROW 408 JOINT"): "ROW 408 JOINT <spec> (against REL): NO
    RECOMMENDATION CHANGES ON E1-E9 | RECOMMENDATION CHANGES AT ..."; "ROW 408 JOINT ADVICE: NO ADVICE LABEL CHANGES" |
    "ROW 408 JOINT ADVICE: <c> CHANGES AT <spec>"; E10 beside "(HELD OUT OF THE ADVICE)". E7 is read on all 31 spent
    seeds, as every E-comparison here (row 417's rule). If the proposal is REL: "ROW 408 JOINT ADVICE: NOT RUN (THE
    PROPOSAL IS THE CURRENT BASE)".
  CAVEAT on every result: development evidence on spent seeds; row 408's caveats on the targets and mappings stand; the
  guard is a convention (one REL seed SD; rows 267/401/408/409), not a sourced tolerance; stage 1 can exclude on 4 seeds,
  never admit; TG_ratio, AT5_d and P8_pre_post guard and are not scored (registry roles); a proposal is not an adoption.

SENSITIVITIES (beside, deciding nothing): S1 every W removed; S6 AT5_d and P8_pre_post as likelihood bands (+-2 sigma,
PAT S16); S7 UNRESOLVED cells admitted; S2 without SCHW (SKIP_PAV's own target).

THE FLOOR (nothing is read unless all pass; an advice-floor failure withholds the advice only; fixed only by a dated
amendment committed before the read it affects):
  F0 SCORER: rival_score.selftest passes.
  F1 INERT: INERT equals REL by record digest on PAT, W26E, W26B, KA, SA1 and R30 at seed 0.
  F2 REPRODUCTION: PAT500 on REL at seed 0 equals checks/reference/release-base-n500-seed0.json (the fast tier's
     reference, made on this base: checks/reference/base.json digest = release_base's) by checks/fast_tier.py's own
     comparison (exact or relative 1e-9). Beside, deciding nothing (the hold's trigger, made before D0025): PAT500 at seed 0
     on the pre-D0025 base (REL with R401_SD 0) with (SKIP_PAV [sealed], Q_RUN [sealed]), (SKIP_PAV [sealed]) and (Q_RUN [sealed]): P8_pre_post
     and AT5_d set beside the hold's [sealed], [sealed] and [sealed].
  F3 TOOK: every PAT record's took has NOTICE_K, SKIP_PAV, Q_RUN at the cell's values and every REL key at REL's; every
     W26B record's SKIP_PAV likewise; W26E and the lab-run readouts assert their sets in the job.
  F4 INSTRUMENTS: row 408's F4 (a) HALFORD's composite identity and REL's drop in (0, GAMMA_R); (b) PKMIX's pK at the
     next attempt; (c) SCHW's planted r +.30, -.30, +.27, 0 recovered within .03 on REL's W26B and the deranged
     control's |mean| <= .02; (d) world.py's SPAN0, SPAN_CASE, SPAN_CMP and the three constants' defaults (8, .6, .5) read
     from the clone, and QRUN and NOTICE strictly increasing in their constants over the stage-2 cells (over the
     grid where stage 1 kept one level: amended before any result past the floor was read).
  F5 PLANT ON THE REAL TARGETS: rival_score.plant_family (the published values plus REL's seed noise) added to the
     admissible cells has the top posterior, posterior >= .5, P(top) >= .8.
  F6 RES: on REL, 3 x seed SE <= .15 for B1, B6_novice and SA1 (g), <= .05 for HALFORD, <= .03 for SCHW; P13's SE <= .03.
  AF1 INERT on E19 at seed 0 equals REL by digest and comps. AF2 row 408's plants (each SETTLED comparison negated reads
     the opposite class; +-.10 on E6 and E9 where NO MATERIAL DIFFERENCE; a planted E6 +.10 named; REL against itself no
     change). AF3 every advice record has base_kind "rel", rel_took = REL and gamma_took .5.

PRIORS (before any run; from rows 408, 409 and the two holds' readings). NOTICE_K 3 cells are excluded at stage 1 on
TG_ratio (2.57 -> 1.13 against >= [sealed], tau about [sealed]); NOTICE_K 5 lies between and may sit near the edge. AT5_d's seed SD is
[sealed] at N 500 (checks/fast-targets-sd.json), so the hold's one-seed AT5_d readings ([sealed], [sealed] against REL's [sealed] at
seed 0) are within seed noise; P8_pre_post's is [sealed] there ([sealed] against REL's [sealed] is [sealed] SD): neither is expected to
exclude at N 1500. Q_RUN .74 and .81 stay tied (QRUN is their only separating target); SKIP_PAV .53 leads on SCHW. So:
(NOTICE_K 8, SKIP_PAV .53, Q_RUN .74 or .81) leads, NOT CLEAR at the cell level (the Q_RUN tie), SKIP_PAV .53 CLEAR in
its marginal, INADEQUATE at SCHW (r about .56 against .27).

COMPUTE AND PLACEMENT (the private repository's rented-compute lessons note, section 11). Local: 4 cores, 15 GB
host, bash cgroup memory limit unset (9223372036854771712), so the host's 15 GB binds; about 3 GB disk free (records
about 2-25 KB each).
  | job                       | n (stages 1-4)                    | measured s/job | peak memory | source                                          | device                    | limit |
  | PAT (patterns.main N 1500)| 16 + 17 x 4; + up to 17 x 12; + S3| 304.9          | 1281 MB     | timing smoke 24 Nov (REL seed 0; seconds only)  | local, 4 workers, nice 10 | 15 GB |
  | PAT500 (N 500, floor)     | 4                                 | 141.5          | 491 MB      | code test 24 Nov (N5S0p53Q0p81 seed 0, PORTABLE)| same                      | same  |
  | KA (N 400)                | up to 18 x 10 + 1                 | 24.4           | 148 MB      | row 408's timing smoke (its docstring)          | same                      | same  |
  | SA1 (N 1000)              | up to 18 x 10 + 1                 | 27.7           | 342 MB      | same                                            | same                      | same  |
  | R30 (N 400)               | up to 18 x 6 + 1                  | 21.2           | 168 MB      | same                                            | same                      | same  |
  | W26E (180 days)           | up to 18 x 10 + 1                 | 36.7           | 703 MB      | same                                            | same                      | same  |
  | W26B (180 days)           | up to 18 x 10 + 1                 | 33.7           | 241 MB      | same                                            | same                      | same  |
  | E19 / E10 (advice)        | 2 x 31 + 1 each                   | 61.8 / 0.5     | 172 MB      | same                                            | same                      | same  |
  PROJECTION: stage 1 84 PAT jobs, 25,600 core-s (1.8 h wall at 4 workers); stage 2 at most 17 cells x (12 PAT + 1,356 s
  of the rest) = 85,300 core-s (5.9 h), about 12 survivors expected (NOTICE_K 3 out): 60,200 core-s (4.2 h); stage 3
  15 PAT seeds per cell, 4,600 core-s (0.3 h) each plus REL's; advice 3,900 core-s (0.3 h). Expected total about 6.5 h
  wall, at most 8.5 h without stage 3. Peak 4 x 1.3 GB = 5.2 GB against 15 GB. RENTED MACHINES NOT USED: rent.py's
  DigitalOcean workers clone only the private repository (its GitHub token is scoped to that repository, rent.py's
  docstring), so a rented worker cannot fetch learning-simulator, and building a route to it is the logistics the lessons
  warn about; a CPU-bound numpy job gains nothing from a GPU; local is the only measured device and fits memory and disk.
  Launched detached; a tracked watcher by PID (sleep 120, timeout 7200000, restarted at its limit until done);
  resumable (per-job records are the checkpoint). Records in <LDA_SCRATCH_DIR>/row408rs/; aggregates only in
  diag/out/row408-joint/ (report.json, report.md, timing.json).
  Seen before this commit: the PAT timing smoke's seconds and memory (REL seed 0, run on the checkout without PORTABLE,
  output deleted unread); a code test of the PAT readout on a throwaway lab (row408rs_test): at N 100 and 300 patterns.py
  fails (it needs 500 learners), at N 500 on N5S0p53Q0p81 seed 0 it ran in 141.5 s with PORTABLE, 491 MB, returned all 73
  bands and took the three constants and R401_SD 3 (no statistic read); the A3 functions on synthetic arrays only.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row408_joint_rescore.py setup | go [hours] | report | timing
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
import row408_constant_rivals as R408  # noqa: E402  (targets, readouts, value helpers, advice; unchanged)
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
sys.path.remove(str(HERE))
RS, R108, R26C, R403B, CL, Lab, Readout, SPENT = R408.RS, R408.R108, R408.R26C, R408.R403B, R408.CL, R408.Lab, \
    R408.Readout, R408.SPENT
RB, layout, _paths = R408.RB, R408.layout, R408._paths
REPO = R408.REPO
WMREL = layout.MODEL_REL

ROOT = _paths.scratch_root() / ("row408rs_test" if os.environ.get("R408RS_TEST") else "row408rs")
SCR, KEEP = ROOT / "lab", ROOT / "records"
OUT = HERE / "out" / "row408-joint"
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}  # fast_tier's
P13 = "P13_summer_loss"
NAMED = ("TG_ratio", "AT5_d", "P8_pre_post")
S31 = tuple(sorted(SPENT))
S16 = tuple(s for s in range(17) if s != 12)
S4 = (0, 1, 2, 3)
SEEDS = tuple(range(10))
RSEEDS = tuple(range(6))
NBOOT = 2000
BOOT_SEED = 408
MATERIAL = 0.05
T_PLANTS = {0.0: "ADMISSIBLE", 0.5: "ADMISSIBLE", 1.5: "INADMISSIBLE", -1.5: "ADMISSIBLE"}
CONSTS = ("NOTICE_K", "SKIP_PAV", "Q_RUN")
CURRENT = {"NOTICE_K": 8.0, "SKIP_PAV": 0.6, "Q_RUN": 0.5}
GRID = {"NOTICE_K": [8.0, 5.0, 3.0], "SKIP_PAV": [0.6, 0.53], "Q_RUN": [0.5, 0.74, 0.81]}
SP_ABOVE = round(R408.SKIP_POINT, 4)  # .7047, stage 1b only
assert abs(SP_ABOVE - 0.7047) < 1e-9
INERT = {"R188_RHO": 0.75}
OLD_BASE = {**REL, "R401_SD": 0}  # the base the hold's fast-tier readings were made on (before D0025); F2 beside only
TRIGGER = {"OSQ": ("P8_pre_post", _SB.lit("model/diag/row408_joint_rescore.py@247-1")), "OS": ("AT5_d", _SB.lit("model/diag/row408_joint_rescore.py@247-2")), "OQ": ("AT5_d", _SB.lit("model/diag/row408_joint_rescore.py@247-3"))}


def cell_name(v: dict) -> str:
    if all(v[k] == CURRENT[k] for k in CONSTS):
        return "REL"
    return f"N{v['NOTICE_K']:g}S{v['SKIP_PAV']:g}Q{v['Q_RUN']:g}".replace(".", "p")


def grid_cells(sp_values=None) -> dict:
    sp = sp_values or GRID["SKIP_PAV"]
    out = {}
    for nk, s, q in itertools.product(GRID["NOTICE_K"], sp, GRID["Q_RUN"]):
        v = {"NOTICE_K": nk, "SKIP_PAV": s, "Q_RUN": q}
        out[cell_name(v)] = v
    return out


CELLS = grid_cells()
CELLS_B = {k: v for k, v in grid_cells([SP_ABOVE]).items()}  # stage 1b, by rule only
ALL_CELLS = {**CELLS, **CELLS_B}
assert len(CELLS) == 18 and "REL" in CELLS


def delta(cell: str) -> dict:
    """The cell's constants that differ from world.py's defaults (the REL cell: none)."""
    return {k: v for k, v in ALL_CELLS[cell].items() if v != CURRENT[k]}


# ------------------------------------------------------------------------------------------------ the PAT readout
PAT_RO = Readout.custom("row408_joint_rescore:pat_readout", {"n": 1500}, name="pat-n1500")
PAT500_RO = Readout.custom("row408_joint_rescore:pat_readout", {"n": 500}, name="pat-n500")


def pat_readout(root, spec, seed, params):
    """patterns.main on this tree (N params['n']), the base by OVERRIDE as the fast tier sets it; the whole output."""
    import contextlib
    import resource
    assert set(spec) <= {"set"}, spec
    sets = dict(spec.get("set", {}))
    for k, v in PORTABLE.items():
        assert os.environ.get(k) == v, f"{k} not set before numpy loaded (the driver sets it)"
    n = int(params["n"])
    assert "world" not in sys.modules and "patterns" not in sys.modules, "world imported before OVERRIDE was set"
    os.environ["OVERRIDE"] = ",".join([f"N_LEARNERS={n}"]
                                      + [f"{k}={int(v) if isinstance(v, bool) else v}" for k, v in sets.items()])
    os.environ["TAG"] = f"r408rs-{os.getpid()}"
    import world as W
    CL._assert_tree(root)
    for k, v in sets.items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    kind = R403B.base_kind(sets)
    if kind == "rel":
        RB.assert_module(W)
    else:
        assert sets == {**OLD_BASE, **{k: sets[k] for k in sets if k not in OLD_BASE}} and W.R401_SD == 0, \
            "PAT runs on the release base, or on the pre-D0025 base for F2's beside only"
    assert W.N_LEARNERS == n
    import patterns as P
    CL._assert_tree(root)
    argv = sys.argv
    sys.argv = ["patterns.py", "--seed", str(seed)]
    try:
        with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
            P.main()
    finally:
        sys.argv = argv
    f = root / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    out = {k: v for k, v in d.items() if k not in ("seconds", "version")}
    took = {k: getattr(W, k) for k in list(CONSTS) + list(REL) + ["N_LEARNERS"]}
    return {"stats": {"out": out, "took": took, "maxrss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024},
            "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ lab
RO = {"PAT": PAT_RO, "PAT500": PAT500_RO, "W26E": R408.W26E_RO, "W26B": R408.W26B_RO, "KA": R408.KA_RO,
      "SA1": R408.SA1_RO, "R30": R408.R30_RO, "E19": R408.E19_RO, "E10": R408.E10_RO}
WORLD_SIDE = {"PAT", "PAT500", "W26E", "W26B"}
SCORE_KINDS = ("W26E", "W26B", "KA", "SA1", "R30")
SEEDS_OF = {"W26E": SEEDS, "W26B": SEEDS, "KA": SEEDS, "SA1": SEEDS, "R30": RSEEDS, "E19": S31, "E10": S31}
PYPATH = [str(HERE), str(WM / "lab")]
TGT_FILES = [f"{WMREL}/{f}" for f in ("targets_files.py", "targets.yaml", "targets-2.yaml", "targets-3.yaml")]


def _sn(kind, cell):
    return ("T" + cell) if kind in WORLD_SIDE else cell


def specs() -> dict:
    sp = {}
    for nm in ALL_CELLS:
        d = delta(nm)
        sp[nm] = R403B.on_base_spec({"set": d})
        sp["T" + nm] = {"set": {**REL, **d}}
    sp["INERT"] = R403B.on_base_spec({"set": dict(INERT)})
    sp["TINERT"] = {"set": {**REL, **INERT}}
    for k, d in (("OSQ", {"SKIP_PAV": 0.53, "Q_RUN": 0.81}), ("OS", {"SKIP_PAV": 0.53}), ("OQ", {"Q_RUN": 0.81})):
        sp["TOLD" + k] = {"set": {**OLD_BASE, **d}}
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=R408.SA1_FILES + TGT_FILES)  # no row 115 patch (row 410's reason: old layout, inert)
        print("clone at", sha, "in", L.dir, flush=True)
    for k, v in specs().items():
        if k not in L.meta["specs"]:
            L.add_spec(k, v)


def J(L, kind, cell, seeds):
    pp = [str(L.dir / "edit" / WMREL / "diag")] if kind == "SA1" else PYPATH  # row 267's: the clone's own copy
    return [L.job(RO[kind], "edit", _sn(kind, cell), s, pythonpath=pp) for s in seeds]


def _run(L, jobs, deadline, portable=False):
    saved = {k: os.environ.get(k) for k in PORTABLE}
    if portable:
        os.environ.update(PORTABLE)
    else:
        for k in PORTABLE:
            os.environ.pop(k, None)
    try:
        r = L.run(jobs, workers=int(os.environ.get("R408RS_WORKERS", "4")), deadline=deadline, nice=10)
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def recs(L, kind, cell, seeds):
    x = sorted(L.load(RO[kind], "edit", _sn(kind, cell), tuple(seeds), strict=True), key=lambda r: r["seed"])
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {cell}: {[y['seed'] for y in x]}"
    return x


def have(L, kind, cell, seeds) -> bool:
    return len(L.load(RO[kind], "edit", _sn(kind, cell), tuple(seeds))) == len(seeds)


def pat(L, cell, seeds) -> dict:
    return {r["seed"]: r["stats"]["out"]["stats"] for r in recs(L, "PAT", cell, seeds)}


# ------------------------------------------------------------------------------------------------ A3 by test (row 409)
def _bands():
    sys.path.insert(0, str(WM))
    try:
        import targets as TG
    finally:
        sys.path.remove(str(WM))
    return TG.bands()


def guarded_keys(rel: dict, bands: dict) -> list:
    out = []
    for k in sorted(bands):
        if k == P13:
            continue
        vals = [rel[s].get(k) for s in rel]
        if all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in vals):
            out.append(k)
    return out


def _t975(df):
    from scipy import stats
    return float(stats.t.ppf(0.975, df))


def a3_key(h, e, band, tau, force_dir=None):
    """Row 409's a3_key; tau passed in (stage 1: REL's 16-seed SD against 4 paired seeds)."""
    import numpy as np
    h, e = np.asarray(h, float), np.asarray(e, float)
    n = len(h)
    d = e - h
    m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(n))
    lo, hi = band
    hm, em = float(h.mean()), float(e.mean())
    side = "above" if hm > hi else "below" if hm < lo else "inside"
    crossed = (side == "above" and em < lo) or (side == "below" and em > hi)
    if force_dir is not None:
        u, eligible = force_dir, True
    elif side == "inside":
        u, eligible = (1 if m > 0 else -1), not (lo <= em <= hi)
    else:
        u, eligible = (1 if side == "above" else -1), True
    a = u * m
    t = _t975(n - 1)
    ci = (a - t * se, a + t * se)
    if crossed and force_dir is None:
        v = "UNRESOLVED"
    elif not eligible or ci[1] < tau:
        v = "ADMISSIBLE"
    elif ci[0] > tau:
        v = "INADMISSIBLE"
    else:
        v = "UNRESOLVED"
    return {"verdict": v, "tau": tau, "move": m, "se": se, "away": a, "ci": list(ci),
            "away_sd": a / tau if tau else None, "ci_sd": [c / tau for c in ci] if tau else None,
            "half_width_sd": t * se / tau if tau else None, "rel_mean": hm, "cell_mean": em, "band": list(band),
            "rel_side": side, "eligible": bool(eligible), "crossed": bool(crossed), "n": n}


def a3_cell(rel: dict, cel: dict, bands, keys, seeds, tau_seeds=None):
    import numpy as np
    out = {}
    for k in keys:
        tau = float(np.std([rel[s][k] for s in (tau_seeds or seeds)], ddof=1))
        out[k] = a3_key([rel[s][k] for s in seeds], [cel[s][k] for s in seeds], bands[k], tau)
    inad = [k for k, r in out.items() if r["verdict"] == "INADMISSIBLE"]
    unres = [k for k, r in out.items() if r["verdict"] == "UNRESOLVED"]
    return {"verdict": "INADMISSIBLE" if inad else "UNRESOLVED" if unres else "ADMISSIBLE",
            "inadmissible_keys": inad, "unresolved_keys": unres, "keys": out, "seeds": list(seeds)}


def g3(rel: dict, cel: dict, bands, keys, seeds):
    """Row 409's plants, at the real paired noise, on each key that is eligible for the cell or decided it."""
    import numpy as np
    res, ok = {}, True
    for k in keys:
        h = np.array([rel[s][k] for s in seeds], float)
        e = np.array([cel[s][k] for s in seeds], float)
        d = e - h
        tau = float(h.std(ddof=1))
        rk = {}
        for x in list(T_PLANTS) + [1.0]:
            r = a3_key(h, h + x * tau + (d - d.mean()), bands[k], tau, force_dir=1)
            rk[f"{x:+.1f}"] = {"verdict": r["verdict"], "ci_sd": r["ci_sd"], "expected": T_PLANTS.get(x, "beside")}
            if x in T_PLANTS and r["verdict"] != T_PLANTS[x]:
                ok = False
        res[k] = rk
    return {"keys": res, "pass": ok}


def a3_line(cell, x):
    def fk(ks):
        return ", ".join(f"{k} {x['keys'][k]['away_sd']:+.2f} SD [{x['keys'][k]['ci_sd'][0]:+.2f}, "
                         f"{x['keys'][k]['ci_sd'][1]:+.2f}]" for k in ks)
    v = x["verdict"]
    s = f"ROW 408 JOINT A3 {cell}: "
    if v == "INADMISSIBLE":
        return s + "INADMISSIBLE AT " + fk(x["inadmissible_keys"]) + f" ({len(x['seeds'])} seeds)"
    if v == "UNRESOLVED":
        why = x.get("why", "")
        return s + "UNRESOLVED AT " + (fk(x["unresolved_keys"]) or why) + f" ({len(x['seeds'])} seeds)"
    return s + f"ADMISSIBLE ({len(x['seeds'])} seeds)"


def stage1(L):
    bands = _bands()
    rel16 = pat(L, "REL", S16)
    keys = guarded_keys(rel16, bands)
    out = {}
    for c in CELLS_IN_PLAY(L):
        if c == "REL":
            continue
        x = a3_cell(rel16, pat(L, c, S4), bands, keys, S4, tau_seeds=S16)
        out[c] = {"verdict": x["verdict"], "excluded": x["verdict"] == "INADMISSIBLE", "a3": x}
    return {"keys": keys, "cells": out}


def CELLS_IN_PLAY(L):
    return list(CELLS) + (list(CELLS_B) if L.meta.get("stage1b") else [])


def guard(L, cells, seeds):
    """A3 by test on `seeds` with G3 on the keys that are eligible for a cell or decided it."""
    bands = _bands()
    rel = pat(L, "REL", seeds)
    keys = guarded_keys(rel, bands)
    out = {}
    for c in cells:
        if c == "REL":
            out[c] = {"verdict": "ADMISSIBLE", "keys": {}, "seeds": list(seeds), "inadmissible_keys": [],
                      "unresolved_keys": []}
            continue
        ce = pat(L, c, seeds)
        x = a3_cell(rel, ce, bands, keys, seeds)
        tested = sorted({k for k, r in x["keys"].items() if r["eligible"]} | set(x["unresolved_keys"]))
        gg = g3(rel, ce, bands, tested, seeds) if tested else {"keys": {}, "pass": True}
        x["G3"] = gg
        if x["verdict"] == "ADMISSIBLE" and not gg["pass"]:
            failing = [k for k, r in gg["keys"].items() if any(v["verdict"] != v["expected"] for xx, v in r.items()
                                                               if v["expected"] != "beside")]
            x["verdict"] = "UNRESOLVED"
            x["unresolved_keys"] = failing
            x["why"] = "BELOW THE INSTRUMENT'S RESOLUTION (" + ", ".join(failing) + ")"
        out[c] = x
    return {"keys": keys, "cells": out, "seeds": list(seeds)}


# ------------------------------------------------------------------------------------------------ stages
def go(hours):
    deadline = time.time() + float(hours) * 3600
    setup()
    L = lab()
    # floor runs and stage 1 (PAT with the fast tier's PORTABLE settings)
    jobs = J(L, "PAT500", "REL", (0,)) + [L.job(PAT500_RO, "edit", "TOLD" + k, 0, pythonpath=PYPATH) for k in TRIGGER]
    jobs += J(L, "PAT", "REL", S16) + J(L, "PAT", "INERT", (0,))
    for c in CELLS:
        if c != "REL":
            jobs += J(L, "PAT", c, S4)
    if not _run(L, jobs, deadline, portable=True):
        return print("chunk ended; run go again", flush=True)
    s1 = stage1(L)
    m = L.meta
    if "stage1b" not in m:
        both = [c for c, v in CELLS.items() if v["SKIP_PAV"] in (0.6, 0.53) and c != "REL"]
        m["stage1b"] = all(s1["cells"][c]["excluded"] for c in both)
        L._save(m)
    if m["stage1b"]:
        jobs = []
        for c in CELLS_B:
            jobs += J(L, "PAT", c, S4)
        if not _run(L, jobs, deadline, portable=True):
            return print("chunk ended; run go again", flush=True)
        s1 = stage1(L)
    keep = ["REL"] + [c for c, x in s1["cells"].items() if not x["excluded"]]
    print(f"stage 1 done: {len(keep)} cells continue", flush=True)
    # stage 2
    jobs = []
    for c in keep:
        jobs += J(L, "PAT", c, S16)
    jobs += J(L, "PAT", "INERT", (0,))
    if not _run(L, jobs, deadline, portable=True):
        return print("chunk ended; run go again", flush=True)
    jobs = []
    for kind in SCORE_KINDS:
        for c in keep:
            jobs += J(L, kind, c, SEEDS_OF[kind])
        jobs += J(L, kind, "INERT", (0,))
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again", flush=True)
    print("stage 2 done", flush=True)
    # stage 3 (by rule)
    st3 = stage3_cells(L, keep)
    print(f"stage 3: {len(st3)} cells", flush=True)
    if st3:
        jobs = J(L, "PAT", "REL", S31)
        for c in st3:
            jobs += J(L, "PAT", c, S31)
        if not _run(L, jobs, deadline, portable=True):
            return print("chunk ended; run go again", flush=True)
    # stage 4 (advice for the proposal)
    rd = read(L)
    prop = rd["proposal"]
    print("stage 4:", "advice" if prop not in (None, "REL") else "no advice run", flush=True)
    if prop not in (None, "REL"):
        jobs = J(L, "E19", "REL", S31) + J(L, "E10", "REL", S31) + J(L, "E19", prop, S31) + J(L, "E10", prop, S31) \
            + J(L, "E19", "INERT", (0,))
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
    print("all runs done; run report", flush=True)


def stage3_cells(L, keep):
    g = guard(L, keep, S16)
    unres = [c for c, x in g["cells"].items() if x["verdict"] == "UNRESOLVED"]
    if not unres:
        return []
    V, X = values(L, keep)
    T = R408.targets()
    r_un = RS.score({c: [c] for c in keep}, {c: {t: V[c][t] for t in T} for c in keep}, T, n_boot=200, seed=BOOT_SEED)
    return [c for c in unres if r_un["families"][c]["posterior"] >= MATERIAL]


# ------------------------------------------------------------------------------------------------ values
def values(L, cells):
    """Per-seed values of the 15 targets per cell (row 408's values_of, with P13 from PAT on S16)."""
    import numpy as np
    import row55_release_base as R55
    import row267_session_carry as R267C
    import row30_restudy as R30
    KA = CL.known_answers_module()
    wc = R408.world_constants(L)
    dspan = wc["SPAN_CMP"] * (1 - (wc["SPAN0"] + wc["SPAN_CASE"] * (1 - wc["SPAN0"])))
    mu_s, mu_n = R408._band(*R408.PK_SAME)[0], R408._band(*R408.PK_NEXT)[0]
    V, X = {}, {}
    cs = {c[0]: c for c in KA.CONTRASTS}
    for cell in cells:
        v, extra = {}, {}
        ka = recs(L, "KA", cell, SEEDS)
        for nm, (cid, d, x, y, key, grp) in R408.KA_SCORED.items():
            assert cs[cid][1:6] == (d, x, y, key, grp), (cid, cs[cid])
            v[nm] = [rw["g"] for rw in R55.per_seed_contrast(ka, d, x, y, key, grp)]
        b7 = R55.per_seed_contrast(ka, *R408.B7_READ[1:])
        (m, se), (gm, gse) = R408._ms([r["D"] for r in b7]), R408._ms([r["g"] for r in b7])
        extra["B7"] = {"D": m, "se": se, "g": gm, "p_expected": KA.unc(m, se, gm, gse, len(b7), "+")["p_expected"]}
        v["SA1"] = [r["g"] for r in R267C.per_seed(recs(L, "SA1", cell, SEEDS), "SA1rel")]
        we = recs(L, "W26E", cell, SEEDS)
        v["HALFORD"] = [r["stats"]["acc"]["all"]["prod"] for r in we]
        su = [r["stats"]["gap"]["same_day_share"] / (1 - r["stats"]["gap"]["censored_share"]) for r in we]
        v["PKMIX"] = [R408.CURRENT["PK0"] - (s * mu_s + (1 - s) * mu_n) for s in su]
        wb = recs(L, "W26B", cell, SEEDS)
        v["SCHW"] = [r["stats"]["b4"]["r"] for r in wb]
        v["QRUN"] = [ALL_CELLS[cell]["Q_RUN"]] * len(SEEDS)
        v["NOTICE"] = [ALL_CELLS[cell]["NOTICE_K"] * dspan] * len(SEEDS)
        pt = pat(L, cell, S16)
        v["P13"] = [pt[s][P13] for s in S16]
        rr = recs(L, "R30", cell, RSEEDS)
        rdd = R30.readout([{"seed": r["seed"], "summary": r["stats"]} for r in rr])
        extra["R30"] = {"verdict": rdd["verdict"]}
        extra["we"], extra["wb"], extra["pat"] = we, wb, pt
        extra["named"] = {k: [pt[s][k] for s in S16] for k in NAMED}
        V[cell], X[cell] = {t: v[t] for t in R408.TARGET_ORDER}, extra
    return V, X


# ------------------------------------------------------------------------------------------------ the read
def _p(x):
    return f"{x:.3f}" if x >= 0.001 else "<.001"


def _pq(r, f):
    q = r["families"][f]
    return f"p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, {_p(q['boot_97.5'])}]"


def label(cell):
    v = ALL_CELLS[cell]
    return f"({v['NOTICE_K']:g}, {v['SKIP_PAV']:g}, {v['Q_RUN']:g})"


def moves(V, cells, T):
    """Per constant and target: the largest paired shift between two cells differing only in that constant."""
    import numpy as np
    out = {}
    for const in CONSTS:
        others = [k for k in CONSTS if k != const]
        per = {}
        for t in T:
            best = None
            for a, b in itertools.combinations(cells, 2):
                va, vb = ALL_CELLS[a], ALL_CELLS[b]
                if va[const] == vb[const] or any(va[k] != vb[k] for k in others):
                    continue
                d = np.asarray(V[b][t], float) - np.asarray(V[a][t], float)
                m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(len(d)))
                mv = (abs(m) >= R108.K * se) if se > 0 else (m != 0)
                if best is None or (mv and not best["moves"]) or (mv == best["moves"] and abs(m) > abs(best["shift"])):
                    best = {"pair": [a, b], "shift": m, "se": se, "moves": bool(mv)}
            per[t] = best
        out[const] = per
    return out


def admissibility(X, gd, cells):
    rel = X["REL"]
    rel_fail = {"A1": rel["R30"]["verdict"] != "SIGN PATTERN MET", "A2": not rel["B7"]["p_expected"] >= 0.95}
    out = {}
    for c in cells:
        x, g = X[c], gd[c]
        reasons = ([f"A1 ({x['R30']['verdict']})"] if x["R30"]["verdict"] != "SIGN PATTERN MET" and not rel_fail["A1"]
                   else []) + ([f"A2 (B7 P {x['B7']['p_expected']:.2f})"] if not x["B7"]["p_expected"] >= 0.95
                               and not rel_fail["A2"] else [])
        if g["verdict"] != "ADMISSIBLE":
            reasons.append(a3_line(c, g).split(": ", 1)[1])
        out[c] = {"admissible": not reasons, "a3": g["verdict"], "reasons": reasons,
                  "unresolved_only": g["verdict"] == "UNRESOLVED" and len(reasons) == 1}
    return out, rel_fail


def _marg(fam_of, ok, Vs, T, n_boot=NBOOT):
    fams = {}
    for c in ok:
        fams.setdefault(fam_of(c), []).append(c)
    if len(fams) < 2:
        return None
    return RS.score(fams, {c: Vs[c] for c in ok}, T, n_boot=n_boot, seed=BOOT_SEED)


def read(L, n_boot=NBOOT):
    """Everything up to the proposal (no advice): the guard, the values, the scores and the lines."""
    setup_done = L.meta
    s1 = stage1(L)
    keep = ["REL"] + [c for c, x in s1["cells"].items() if not x["excluded"]]
    g16 = guard(L, keep, S16)
    gd = {c: g16["cells"][c] for c in keep}
    st3 = [c for c in keep if have(L, "PAT", c, S31) and c != "REL"] if have(L, "PAT", "REL", S31) else []
    g31 = guard(L, st3, S31) if st3 else None
    for c in st3:
        gd[c] = g31["cells"][c]  # stage 3 decides it
    T = R408.targets()
    V, X = values(L, keep)
    adm, rel_fail = admissibility(X, gd, keep)
    ok = [c for c in keep if adm[c]["admissible"]]
    Vs = {c: {t: V[c][t] for t in T} for c in keep}
    r_un = RS.score({c: [c] for c in keep}, Vs, T, n_boot=n_boot, seed=BOOT_SEED)
    r = RS.score({c: [c] for c in ok}, Vs, T, n_boot=n_boot, seed=BOOT_SEED) if len(ok) >= 1 else None
    mv = moves(V, keep, T)
    moving = sorted({t for const in CONSTS for t, m in mv[const].items() if m and m["moves"]},
                    key=R408.TARGET_ORDER.index)
    excl1 = {c: x for c, x in s1["cells"].items() if x["excluded"]}
    inad = [f"{c} {label(c)} (EXCLUDED AT STAGE 1: " + a3_line(c, x["a3"]).split(": ", 1)[1] + ")" for c, x in excl1.items()]
    inad += [f"{c} {label(c)} ({'; '.join(adm[c]['reasons'])})" for c in keep
             if not adm[c]["admissible"] and gd[c]["verdict"] != "UNRESOLVED"]
    unres = [f"{c} {label(c)}" for c in keep if gd[c]["verdict"] == "UNRESOLVED"]
    head = "ROW 408 JOINT: "
    proposal = None
    if not moving:
        line = head + "NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); CURRENT (8, 0.6, 0.5) STAYS"
        proposal = "REL"
    elif r is None or ok == ["REL"]:
        line = head + "NO ADMISSIBLE COMBINATION BUT THE CURRENT; CURRENT (8, 0.6, 0.5) STAYS; INADMISSIBLE: " \
            + ("; ".join(inad) or "none")
        proposal = "REL"
    else:
        top = r["top"]
        proposal = top
        q = r["families"][top]
        zz = q["best_cell_z"]
        mine = [t for t in q["best_cell_misses"] if t in moving]
        other = [t for t in q["best_cell_misses"] if t not in moving]
        adequacy = "ADEQUATE" if not mine else "INADEQUATE AT " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in mine)
        if other:
            adequacy += " (MISSES ON TARGETS NONE OF THE THREE MOVES: " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in other) + ")"
        v = ALL_CELLS[top]
        lead = ("CURRENT COMBINATION (8, 0.6, 0.5) KEPT" if top == "REL" else
                f"PROPOSED COMBINATION NOTICE_K {v['NOTICE_K']:g}, SKIP_PAV {v['SKIP_PAV']:g}, Q_RUN {v['Q_RUN']:g}")
        line = head + f"{lead} ({_pq(r, top)}, P(top) {q['p_top']:.2f}); {'CLEAR' if r['clear'] else 'LEADING, NOT CLEAR'}; "
        line += adequacy
        if top != "REL":
            line += "; CURRENT (8, 0.6, 0.5) " + (_pq(r, "REL") if "REL" in r["families"] else "INADMISSIBLE")
        if r["drivers_top_vs_runner_up"]:
            drv = sorted(r["drivers_top_vs_runner_up"].items(), key=lambda kv: -abs(kv[1]))[:3]
            line += "; DRIVEN BY " + ", ".join(f"{t} {d:+.2f}" for t, d in drv)
        line += "; RIVALS: " + (", ".join([f"{label(f)} {_pq(r, f)}" for f in r["order"] if f != top][:5]) or "none")
        line += "; INADMISSIBLE: " + ("; ".join(inad) or "none")
        line += "; UNRESOLVED: " + (", ".join(unres) or "none")
        line += "; MOVES: " + ", ".join(moving)
    marg, mlines = {}, []
    for const in CONSTS:
        mr = _marg(lambda c, k=const: f"{ALL_CELLS[c][k]:g}", ok, Vs, T, n_boot)
        marg[const] = mr
        if mr is None:
            vals = sorted({ALL_CELLS[c][const] for c in ok})
            mlines.append(f"ROW 408 JOINT {const} (marginal): ONLY {', '.join(f'{x:g}' for x in vals)} ADMISSIBLE")
            continue
        t_ = mr["top"]
        mlines.append(f"ROW 408 JOINT {const} (marginal): {t_} {_pq(mr, t_)}, P(top) {mr['families'][t_]['p_top']:.2f}; "
                      f"{'CLEAR' if mr['clear'] else 'LEADING, NOT CLEAR'}; "
                      + ", ".join(f"{f} {_pq(mr, f)}" for f in mr["order"] if f != t_))
    okq = [c for c in ok if ALL_CELLS[c]["Q_RUN"] in (0.74, 0.81)]
    qr = _marg(lambda c: f"{ALL_CELLS[c]['Q_RUN']:g}", okq, Vs, T, n_boot)
    if qr is None:
        qline = "ROW 408 JOINT Q_RUN .74 V .81: NOT BOTH ADMISSIBLE (" + ", ".join(
            sorted({f"{ALL_CELLS[c]['Q_RUN']:g}" for c in okq})) + ")"
    else:
        qline = (f"ROW 408 JOINT Q_RUN .74 V .81: {qr['top']} {_pq(qr, qr['top'])}, P(top) "
                 f"{qr['families'][qr['top']]['p_top']:.2f}; {'SEPARATED' if qr['clear'] else 'NOT SEPARATED'}")
    sp = ALL_CELLS[proposal]["SKIP_PAV"] if proposal else None
    spm = marg.get("SKIP_PAV")
    l412 = None
    if proposal:
        l412 = (f"ROW 408 JOINT FOR ROW 412: SKIP_PAV {sp:g} IN THE PROPOSED COMBINATION; "
                + ("ROW 412'S STAGED READ AT .6 IS FINAL IF IT IS ADOPTED" if sp == 0.6 else
                   f"ROW 412 RE-RUNS AT {sp:g} IF IT IS ADOPTED")
                + f"; SKIP_PAV MARGINAL {'CLEAR' if (spm and spm['clear']) else 'NOT CLEAR'}")
    import numpy as np
    bands = _bands()
    named = []
    for c in keep:
        bits = []
        for k in NAMED:
            mm = float(np.mean(X[c]["named"][k]))
            lo, hi = bands[k]
            bits.append(f"{k} {mm:+.4f} ({'in' if lo <= mm <= hi else 'out'})")
        named.append(f"ROW 408 JOINT NAMED (beside): {c} {label(c)} " + " ".join(bits))
    return {"s1": s1, "keep": keep, "g16": g16, "g31": g31, "stage3": st3, "gd": gd, "T": T, "V": V, "X": X,
            "adm": adm, "rel_fail": rel_fail, "ok": ok, "score": r, "score_unconstrained": r_un, "moves": mv,
            "moving": moving, "line": line, "proposal": proposal, "marginals": marg, "marginal_lines": mlines,
            "q_line": qline, "q_score": qr, "row412_line": l412, "named_lines": named, "Vs": Vs}


# ------------------------------------------------------------------------------------------------ floor
def floor(L, rd):
    import numpy as np
    sys.path.insert(0, str(REPO / "checks"))
    try:
        import fast_tier as FT
    finally:
        sys.path.remove(str(REPO / "checks"))
    res, ok = {}, {}
    st = RS.selftest()
    res["F0"], ok["F0"] = st, st["pass"]
    f1 = {}
    for kind in ("PAT",) + SCORE_KINDS:
        f1[kind] = recs(L, kind, "INERT", (0,))[0]["digest"] == recs(L, kind, "REL", (0,))[0]["digest"]
    res["F1"], ok["F1"] = f1, all(f1.values())
    ref = json.loads((REPO / "checks" / "reference" / "release-base-n500-seed0.json").read_text())
    new = recs(L, "PAT500", "REL", (0,))[0]["stats"]["out"]
    FT.NEAR.clear()
    diffs = FT.same({k: v for k, v in new.items() if k not in FT.IGNORED},
                    {k: v for k, v in ref.items() if k not in FT.IGNORED})
    base_ok = json.loads((REPO / "checks" / "reference" / "base.json").read_text())["digest"] == FT.base()[4]
    res["F2"] = {"differences": diffs[:20], "n_differences": len(diffs), "near": len(FT.NEAR), "reference_base_is_REL": base_ok}
    ok["F2"] = not diffs and base_ok
    bes = {}
    for k, (stat, val) in TRIGGER.items():
        x = L.load(PAT500_RO, "edit", "TOLD" + k, (0,))
        bes[k] = {"stat": stat, "hold": val, "here": x[0]["stats"]["out"]["stats"][stat] if x else None}
    res["F2_beside_hold"] = bes
    bad = []
    for c in rd["keep"]:
        want = ALL_CELLS[c]
        for s, r in [(r["seed"], r) for r in recs(L, "PAT", c, S16)]:
            t = r["stats"]["took"]
            if any(abs(t[k] - want[k]) > 1e-12 for k in CONSTS) or any(t[k] != v for k, v in REL.items()):
                bad.append(f"PAT {c} seed {s}")
        for r in rd["X"][c]["wb"]:
            t = r["stats"]["took"]
            if abs(t["SKIP_PAV"] - want["SKIP_PAV"]) > 1e-12 or any(t[k] != v for k, v in REL.items()):
                bad.append(f"W26B {c} seed {r['seed']}")
    res["F3"], ok["F3"] = {"bad": bad}, not bad
    f4 = {}
    X, V = rd["X"], rd["V"]
    devs = [(r["stats"]["acc"]["ka_max_dev"], r["stats"]["acc"]["ka_n"]) for c in rd["keep"] for r in X[c]["we"]]
    hrel = R408._ms(V["REL"]["HALFORD"])[0]
    f4["a"] = {"max_dev": max(d for d, _ in devs), "min_n": min(n for _, n in devs), "rel_prod": hrel}
    f4["a_pass"] = f4["a"]["max_dev"] <= 1e-6 and f4["a"]["min_n"] > 0 and 0 < hrel < R408.CURRENT["GAMMA_R"]
    pk = [(r["stats"]["gap"]["pk_at_next_is_pk0"], r["stats"]["gap"]["n_uncensored"]) for c in rd["keep"] for r in X[c]["we"]]
    f4["b_pass"] = all(a for a, _ in pk) and min(n for _, n in pk) > 0
    wb = X["REL"]["wb"]
    pl = {k: float(np.mean([r["stats"]["b4"]["plants"][k] for r in wb])) for k in ("+0.30", "-0.30", "+0.27", "+0.00")}
    der = float(np.mean([r["stats"]["b4"]["r_deranged"] for r in wb]))
    f4["c"] = {"plants": pl, "deranged": der}
    f4["c_pass"] = all(abs(m - float(k)) <= 0.03 for k, m in pl.items()) and abs(der) <= 0.02
    wc = R408.world_constants(L)
    f4["d_world_constants"] = wc
    d_ok = (wc["SPAN0"], wc["SPAN_CASE"], wc["SPAN_CMP"]) == (0.3, 0.05, 0.25) and all(
        abs(wc[k] - CURRENT[k]) < 1e-12 for k in CONSTS)
    # Amendment (code only, before any result past the floor was read): stage 1 can keep one level of a constant
    # (it kept only NOTICE_K 8), and then "strictly increasing over the stage-2 cells" cannot be evaluated. QRUN and
    # NOTICE are analytic in their constant (values()), so with one level kept the mapping is checked over the grid.
    dspan = wc["SPAN_CMP"] * (1 - (wc["SPAN0"] + wc["SPAN_CASE"] * (1 - wc["SPAN0"])))
    readout = {"QRUN": lambda c: ALL_CELLS[c]["Q_RUN"], "NOTICE": lambda c: ALL_CELLS[c]["NOTICE_K"] * dspan}
    f4["d_over"] = {}
    for const, t in (("Q_RUN", "QRUN"), ("NOTICE_K", "NOTICE")):
        assert all(abs(V[c][t][0] - readout[t](c)) < 1e-12 for c in rd["keep"]), t
        xs = sorted({(ALL_CELLS[c][const], V[c][t][0]) for c in rd["keep"]})
        f4["d_over"][t] = "stage-2 cells"
        if len({x for x, _ in xs}) < 2:
            xs = sorted({(ALL_CELLS[c][const], readout[t](c)) for c in ALL_CELLS})
            f4["d_over"][t] = "grid (one level kept)"
        d_ok = d_ok and len(xs) >= 2 and all(b[1] > a[1] for a, b in zip(xs, xs[1:]))
    f4["d_pass"] = bool(d_ok)
    res["F4"], ok["F4"] = f4, f4["a_pass"] and f4["b_pass"] and f4["c_pass"] and f4["d_pass"]
    T = rd["T"]
    vals = {c: rd["Vs"][c] for c in rd["ok"]}
    vals.update(RS.plant_family(vals, T, "REL"))
    r5 = RS.score({**{c: [c] for c in rd["ok"]}, "PLANT": ["PLANT"]}, vals, T, n_boot=500, seed=BOOT_SEED)
    res["F5"] = {"top": r5["top"], "posterior": r5["families"]["PLANT"]["posterior"],
                 "p_top": r5["families"]["PLANT"]["p_top"]}
    ok["F5"] = r5["top"] == "PLANT" and res["F5"]["posterior"] >= 0.5 and res["F5"]["p_top"] >= 0.8
    Vr = V["REL"]
    rs = {t: 3 * R408._ms(Vr[t])[1] for t in ("B1", "B6_novice", "SA1", "HALFORD", "SCHW")}
    rs["P13_se"] = R408._ms(Vr["P13"])[1]
    res["F6"] = rs
    ok["F6"] = all(rs[t] <= 0.15 for t in ("B1", "B6_novice", "SA1")) and rs["HALFORD"] <= 0.05 \
        and rs["SCHW"] <= 0.03 and rs["P13_se"] <= 0.03
    res["ok"] = ok
    res["verdict"] = "ROW 408 JOINT: FLOOR PASS" if all(ok.values()) else \
        "ROW 408 JOINT: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


def advice_floor(L, prop):
    rel = recs(L, "E19", "REL", S31)
    ok = {}
    i0, r0 = recs(L, "E19", "INERT", (0,))[0], rel[0]
    ok["AF1"] = i0["digest"] == r0["digest"] and all(i0["stats"]["comp"][c] == r0["stats"]["comp"][c] for c in R408.ADV)
    fl2 = {}
    for c in R408.ADV:
        b = R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in R26C._comp(rel, c, "g")], [-x for x in R26C._comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 408 JOINT:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in R26C._comp(rel, c, "g")], R26C._comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    plant = copy.deepcopy(rel)
    for r in plant:
        r["stats"]["comp"]["E6"]["g"] += 0.10
    pl = R26C.adv_level("PLANT", "PLANT", plant, rel, R408.ADV)
    sm = R26C.adv_level("SAME", "SAME", rel, rel, R408.ADV)
    e6_nmd = R108.summarise(R26C._comp(rel, "E6", "g"), R26C._comp(rel, "E6", "d"))["primary"]["label"].endswith(
        "NO MATERIAL DIFFERENCE")
    fl2["verdict machinery"] = {"plant_changes": [c for c, v in pl["comparisons"].items() if v["advice_change"]],
                                "pass": ((not e6_nmd) or pl["comparisons"]["E6"]["advice_change"])
                                and not any(v["advice_change"] or v["shift"] != 0 for v in sm["comparisons"].values())}
    ok["AF2"] = all(v["pass"] for v in fl2.values())
    bad = []
    for cell in ("REL", prop):
        for kind in ("E19", "E10"):
            for r in recs(L, kind, cell, S31):
                if r["stats"]["base_kind"] != "rel" or r["stats"]["gamma_took"] != [R408.CURRENT["GAMMA_R"]] or any(
                        t[k] != v for t in r["stats"]["rel_took"] for k, v in REL.items()):
                    bad.append(f"{kind} {cell} seed {r['seed']}")
    ok["AF3"] = not bad
    verdict = "ROW 408 JOINT ADVICE FLOOR PASS" if all(ok.values()) else \
        "ROW 408 JOINT ADVICE FLOOR FAIL: ADVICE WITHHELD (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return {"AF2": fl2, "AF3_bad": bad, "ok": ok, "verdict": verdict}


def advice(L, prop):
    import numpy as np
    rel, rel10 = recs(L, "E19", "REL", S31), recs(L, "E10", "REL", S31)
    lv = "COMBINATION " + label(prop)
    a = R26C.adv_level(prop, lv, recs(L, "E19", prop, S31), rel, R408.ADV)
    fix = lambda s: s.replace("ROW 26c: GAMMA_R ", "ROW 408 JOINT: ").replace("ROW 26c GAMMA_R ", "ROW 408 JOINT ")  # noqa: E731
    a["lines"] = [fix(x) for x in a["lines"]]
    a["verdict"] = fix(a["verdict"])
    chg = []
    for c, v in a["comparisons"].items():
        v["line"] = fix(v["line"])
        if v["advice_change"]:
            chg.append(c)
    e10 = recs(L, "E10", prop, S31)
    s = R108.summarise(R26C._comp(e10, "E10", "g"), R26C._comp(e10, "E10", "d"))
    D = np.array(R26C._comp(e10, "E10", "g")) - np.array(R26C._comp(rel10, "E10", "g"))
    a["E10_line"] = (f"ROW 408 JOINT {lv} E10 (HELD OUT OF THE ADVICE): {s['primary']['label']} "
                     f"(g {s['g']:+.3f}, shift {float(D.mean()):+.3f})")
    line = ("ROW 408 JOINT ADVICE: NO ADVICE LABEL CHANGES" if not chg else
            "ROW 408 JOINT ADVICE: " + "; ".join(f"{c} CHANGES AT {lv}" for c in chg))
    base = {c: R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d")) for c in R408.ADV}
    return {"spec": a, "line": line, "REL": {c: {"g": b["g"], "label": b["primary"]["label"]} for c, b in base.items()}}


def sensitivities(rd):
    out = {}
    ok, Vs = rd["ok"], rd["Vs"]
    T = rd["T"]

    def top(r):
        return None if r is None else {"top": r["top"], "label": label(r["top"]), "p": r["families"][r["top"]]["posterior"]}
    T1 = R408.targets(widen=False)
    out["S1_no_widening"] = top(RS.score({c: [c] for c in ok}, {c: {t: rd["V"][c][t] for t in T1} for c in ok}, T1,
                                         n_boot=500, seed=BOOT_SEED))
    bands = _bands()
    T6 = dict(T)
    V6 = {}
    for k in ("AT5_d", "P8_pre_post"):
        T6[k] = RS.band_target(*bands[k], f"{k} band read as +-2 sigma (beside only; registry role held-out)")
    for c in ok:
        V6[c] = {**Vs[c], **{k: rd["X"][c]["named"][k] for k in ("AT5_d", "P8_pre_post")}}
    out["S6_named_in_likelihood"] = top(RS.score({c: [c] for c in ok}, V6, T6, n_boot=500, seed=BOOT_SEED))
    ok7 = [c for c in rd["keep"] if rd["adm"][c]["admissible"] or rd["adm"][c]["unresolved_only"]]
    out["S7_unresolved_admitted"] = top(RS.score({c: [c] for c in ok7}, {c: Vs[c] for c in ok7}, T, n_boot=500,
                                                 seed=BOOT_SEED))
    T2 = {t: v for t, v in T.items() if t != "SCHW"}
    out["S2_without_SCHW"] = top(RS.score({c: [c] for c in ok}, {c: {t: Vs[c][t] for t in T2} for c in ok}, T2,
                                          n_boot=500, seed=BOOT_SEED))
    return out


CAVEAT = ("development evidence on spent seeds; row 408's caveats on the targets and mappings stand; the guard is a "
          "convention (one REL seed SD; rows 267/401/408/409), not a sourced tolerance; stage 1 can exclude on 4 seeds, "
          "never admit; TG_ratio, AT5_d and P8_pre_post guard and are not scored (registry roles); a proposal is not an "
          "adoption: a default changes only by David's decision")


def report():
    import numpy as np
    L = lab()
    rd = read(L)
    fl = floor(L, rd)
    print(fl["verdict"], json.dumps(fl["ok"]), flush=True)
    T = rd["T"]
    out = {"design": "diag/row408_joint_rescore.py docstring (pre-registration)",
           "label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a proposal, nothing adopted, no default changed",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "grid": GRID,
           "stage1b_run": bool(L.meta.get("stage1b")), "floor": fl, "caveat": CAVEAT,
           "targets": {t: {"mu": v.mu, "sigma": v.sigma, "basis": v.basis} for t, v in T.items()}}
    if fl["verdict"] != "ROW 408 JOINT: FLOOR PASS":
        _write(out)
        return out
    a3 = {}
    for c, x in rd["s1"]["cells"].items():
        if x["excluded"]:
            a3[c] = {"stage": 1, "line": a3_line(c, x["a3"]), "a3": x["a3"]}
    for c in rd["keep"]:
        if c != "REL":
            a3[c] = {"stage": 3 if c in rd["stage3"] else 2, "line": a3_line(c, rd["gd"][c]), "a3": rd["gd"][c]}
    out.update({"stage1_keys": rd["s1"]["keys"], "a3": a3, "kept": rd["keep"], "stage3": rd["stage3"],
                "rel_admissibility_conditions_failed_by_REL": rd["rel_fail"], "admissibility": rd["adm"],
                "moves": rd["moves"], "moving": rd["moving"], "line": rd["line"], "proposal": rd["proposal"],
                "marginal_lines": rd["marginal_lines"], "q_line": rd["q_line"], "row412_line": rd["row412_line"],
                "named_lines": rd["named_lines"]})
    r, r_un = rd["score"], rd["score_unconstrained"]
    tab = {}
    for c in rd["keep"]:
        e = {"label": label(c), "admissible": rd["adm"][c]["admissible"], "reasons": rd["adm"][c]["reasons"],
             "posterior_unconstrained": r_un["families"][c]["posterior"], "z": r_un["cell_z"][c],
             "misses": [t for t in T if abs(r_un["cell_z"][c][t]) > 2],
             "means": {t: R408._ms(rd["V"][c][t])[0] for t in T},
             "named_means": {k: float(np.mean(rd["X"][c]["named"][k])) for k in NAMED}}
        if r is not None and c in r["families"]:
            q = r["families"][c]
            e.update({"posterior": q["posterior"], "boot_2.5": q["boot_2.5"], "boot_97.5": q["boot_97.5"],
                      "p_top": q["p_top"]})
        tab[c] = e
    out["table"] = tab
    out["score"] = {k: (r or {}).get(k) for k in ("order", "top", "runner_up", "clear", "adequate",
                                                  "drivers_top_vs_runner_up", "leave_one_out")}
    out["marginals"] = {k: (None if m is None else {f: {kk: m["families"][f][kk] for kk in
                                                         ("posterior", "boot_2.5", "boot_97.5", "p_top")}
                                                     for f in m["families"]}) for k, m in rd["marginals"].items()}
    out["sensitivity"] = sensitivities(rd)
    for x in [rd["line"]] + rd["marginal_lines"] + [rd["q_line"], rd["row412_line"]]:
        print(x, flush=True)
    prop = rd["proposal"]
    if prop in (None, "REL"):
        out["advice"] = {"line": "ROW 408 JOINT ADVICE: NOT RUN (THE PROPOSAL IS THE CURRENT BASE)"}
    else:
        af = advice_floor(L, prop)
        out["advice_floor"] = af
        print(af["verdict"], flush=True)
        if all(af["ok"].values()):
            out["advice"] = advice(L, prop)
            print(out["advice"]["spec"]["verdict"], flush=True)
            print(out["advice"]["spec"]["E10_line"], flush=True)
    if "advice" in out:
        print(out["advice"]["line"], flush=True)
    _write(out)
    return out


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    md = ["# Row 408 joint re-score (David's hold of 24 Nov): NOTICE_K, SKIP_PAV, Q_RUN together", "",
          f"Commit {out['commit']}. {out['label']}.", "",
          f"Floor: {out['floor']['verdict']} {json.dumps(out['floor']['ok'])}", "",
          "F2 beside (the hold's readings, pre-D0025 base, N 500, seed 0): " + json.dumps(out["floor"].get("F2_beside_hold")), ""]
    if "line" in out:
        md += ["## Verdict", "", out["line"], ""] + out["marginal_lines"] + ["", out["q_line"], "", out["row412_line"], ""]
        md += ["## Cells", "", "| cell | (NK, SP, QR) | admissible | p | 2.5% | 97.5% | P(top) | p unconstrained | misses | "
               "TG_ratio | AT5_d | P8_pre_post |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for c, e in sorted(out["table"].items(), key=lambda kv: -kv[1]["posterior_unconstrained"]):
            md.append(f"| {c} | {e['label']} | {'yes' if e['admissible'] else 'no: ' + '; '.join(e['reasons'])} | "
                      f"{_p(e['posterior']) if 'posterior' in e else '-'} | {_p(e['boot_2.5']) if 'boot_2.5' in e else '-'} | "
                      f"{_p(e['boot_97.5']) if 'boot_97.5' in e else '-'} | {e.get('p_top', '-')} | "
                      f"{_p(e['posterior_unconstrained'])} | " + ", ".join(f"{t} {e['z'][t]:+.2f}" for t in e["misses"])
                      + " | " + " | ".join(f"{e['named_means'][k]:+.4f}" for k in NAMED) + " |")
        md += ["", "## Guard (A3 by test)", ""] + [x["line"] for x in out["a3"].values()] + [""]
        md += ["## Named targets (beside)", ""] + out["named_lines"] + [""]
        md += ["Sensitivities: " + json.dumps(out["sensitivity"]), ""]
    if "advice_floor" in out:
        md += ["## Advice", "", out["advice_floor"]["verdict"], ""]
    if "advice" in out:
        if "spec" in out["advice"]:
            md += [out["advice"]["spec"]["verdict"], out["advice"]["spec"]["E10_line"], ""]
        md += [out["advice"]["line"], ""]
    md += ["Caveat: " + out["caveat"], ""]
    (OUT / "report.md").write_text("\n".join(md))


def timing():
    import numpy as np
    L = lab()
    out = {}
    for kind, ro in RO.items():
        for c in list(ALL_CELLS) + ["INERT"] + ["OLD" + k for k in TRIGGER]:
            seeds = S31 if kind in ("PAT", "E19", "E10") else (0,) if kind == "PAT500" else SEEDS_OF[kind]
            try:
                rs = L.load(ro, "edit", _sn(kind, c), seeds)
            except Exception:  # noqa: BLE001
                rs = []
            if not rs:
                continue
            sec = [x["seconds"] for x in rs]
            mem = [x["stats"].get("maxrss_mb") for x in rs if isinstance(x.get("stats"), dict)
                   and x["stats"].get("maxrss_mb") is not None]
            out[f"{ro.name}/{c}"] = {"n": len(rs), "mean_s": round(float(np.mean(sec)), 1), "max_s": round(max(sec), 1),
                                     "peak_mb": round(max(mem)) if mem else None}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "timing.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"jobs": sum(v["n"] for v in out.values()),
                      "core_h": round(sum(v["n"] * v["mean_s"] for v in out.values()) / 3600, 2)}))


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 24), "report": report,
     "timing": timing}[sys.argv[1]]()
