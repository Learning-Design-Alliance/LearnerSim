"""
Work queue row 423 (David, 24 Nov 2026, after row 422's switches): fit START_RHO, the correlation of a learner's starting
level with their limit L, against Simonsmeier et al. (2022)'s rNG with the source's measurement built in; read its side
effects on the targets readout with row 408's readouts and guard; and score the rival components of row 411 (the
learning-rate ties K1 and K3, the lesson's prep K4 through LESSON_PREP, overload K8) against it by the programme's rival
test (David's rule of 22 Nov: rivals are run on one base and seeds and scored on every affected target, the most probable
is proposed, the rest disclosed; row 408's form). THE OUTPUT IS A START_RHO VALUE FOR DAVID TO DECIDE. Nothing is
adopted and no default changes: world.py, patterns.py, release_base.py, the target registry and every pinned file are
untouched; every setting is a per-job override on a frozen clone. Settings are fitted together in one final calibration
pass (David, 25 Nov); this row chooses the form and the value to carry into it. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the pre-registration; the file is committed alone, before any run of it. Amendments are separate
commits made before the result they affect is read, each saying what had been seen.

THE SOURCE (verified for this row against the research repository's records, not a wiki page: its whole-model
SOURCE-CHECKS record of Simonsmeier et al. 2022, read in full from the published PDF, and row 410's reading of pp. 32,
34, 36, 38-39 and Table S1, here in diag/SOURCE-CHECKS.md "Row 410" and "Row 414"). Simonsmeier, B. A., Flaig, M.,
Deiglmayr, A., Schalk, L., & Schneider, M. (2022). Domain-specific prior knowledge and learning: A meta-analysis.
Educational Psychologist, 57(1), 31-54. doi:10.1080/00461520.2021.1939700. The correlation of pretest knowledge with
normalized knowledge gain, rNG -.059, 95% CI [-.150, .034], 697 effects in 69 studies (Table 2; Table S1 "Overall"), I2
96.9; prior = an objective domain-knowledge test score on its own fixed scale (p. 36); NG = (post - pre) / (scale max -
pre) (p. 34; pp. 38-39 for group designs); Fisher z, random effects, correction only where a study printed a
reliability (p. 39). SIMON below is ci_target(-.059, -.150, .034): sigma = .184 / 3.92 = .0469.

THE SWITCHES (world.py at this file's base, row 422; NOT REGISTERED, defaults byte-identical, each set here per job):
  START_RHO (l. 874; build() ll. 1390-1395): theta0 = START_SCALE exp(START_RHO log k_tilde + sqrt(1 - START_RHO^2) u)
    exp(START_H h), u independent with log k_tilde's per-component mean and SD, stream [seed, 4111]; 1 = today (no
    draw; r(theta0, L) about +.92, row 411 D2), 0 = a start independent of the limit, same marginal.
  LESSON_PREP (l. 878; ll. 2341, 2371): prep = (L / mean L) ** LESSON_PREP; 0 = no L scaling, own rate and headroom kept
    (row 411's K11, the clean form of its K4).
  RATE_B (l. 674), RATE_COMMON (l. 794), GAMMA_L (l. 381): row 411's K1, K3 and K8 switches, unchanged.

BASE: release_base.REL and HARNESS, imported, never retyped: the release base on learning-simulator main at this file's
parent commit (D0025, D0026, D0027; world.py's defaults are REL). G_UNANCHORED 1/8, NOTICE_K 8, SKIP_PAV .6, Q_RUN .5
(world.py's defaults). Row 408's proposal (NOTICE_K 8, SKIP_PAV .53, Q_RUN .74; adopted by David, 25 Nov, to enter the
release base in the final calibration pass) is NOT in this base; it is read beside on the rNG readout only (B408 below).
This is not row 414's base (row 414 ran before D0025 and D0027), so rows 410, 411 and 414's numbers are not expected to
recur on the current base; their records are reproduced on their own base as floor F2a.

THE CELLS (each one family in the rival test unless said; names fixed here):
  REL      the release base (START_RHO 1).
  SR grid  START_RHO .75, .5, .25, 0 (SR0p75, SR0p5, SR0p25, SR0).
  SR refine (stage A2, by rule): if the mean rNG (P below) crosses -.059 between two adjacent grid levels a > b, the
           midpoint (a + b) / 2 is added on the same seeds. One refinement only.
  SR fit   (stage A3, by rule): the fitted START_RHO r* (THE FIT below) rounded to the nearest .05, added on the same seeds
           unless it is already a run level (r* rounding to 1 is REL itself, and no START_RHO cell goes to stage B). It
           is the START_RHO cell carried into stage B. No refinement when r* falls exactly on a grid level.
  K1       RATE_B 0 (the learning rate's b loading; b also loads k_tilde and so L).
  K3       RATE_COMMON 1 (all rate heterogeneity off; subsumes K1).
  K4       LESSON_PREP 0 (the lesson's prep alone; row 411's K11).
  K8       GAMMA_L 0 (working-memory overload against a b-scaled capacity).
  KC       RATE_COMMON 1, LESSON_PREP 0, GAMMA_L 0 together: the gain-rate ties as one rival form (row 411: no single one
           reaches the source, the shifts are near additive). Added by this registration; disclosed as such.
  Each rival is at its off value, the setting that moves rNG furthest toward the source; START_RHO is at its fitted
  value. A rival with no free setting has a one-cell grid (rival_score's family = its cells).
  BESIDE (rNG only, deciding nothing): B408_SR1 = REL + SKIP_PAV .53, Q_RUN .74; B408_SR0p5 = the same + START_RHO .5;
  seeds 0-7. Whether START_RHO's rNG shift depends on row 408's adopted values.
  INERT    R188_RHO .75 (inert on the base, row 408's) + START_RHO 1.0 + LESSON_PREP 1.0 set explicitly.
  OLD414   row 414's base: REL with the keys D0025 and D0027 added at their earlier values (R401_SD 0, V8E2 0, V8E4 0,
           VALUE_UNITS 0, V8E5 0, V8F 0, V8F_BV .05, V8F_BI .15, V8E2_PSI .3, V8F_CA .25: release_base.py and world.py at
           row 414's registration commit), START_RHO 1.0 and LESSON_PREP 1.0 set explicitly. Floor F2a only.

THE STATISTIC (rNG, row 414's instrument imported unchanged from diag/row414_measurement.py; row 411's per-seed
statistics): at each curriculum lesson (16 events a seed, N 1500), tests of the taught component before its lesson and
at the end of its 45-day block, on deep copies.
  PRIMARY  P, configuration P (row 414, row 420's first form): studies of 20 learners, the same test before and after,
           the score whose pretest reliability is nearest .80, NG against the test maximum, uncorrected, per seed by
           DerSimonian-Laird random effects on Fisher z (SM3's RVE model with one effect a study), the mean over the 20
           seeds with SE and I3 = mean +- 3 SE. P carries the source's measurement: occasion and item error, n 20 and
           the +.018 small-sample Fisher-z bias the source's pooled value also carries. Mapping: P is read against
           SIMON's CI directly; FITS when I3 overlaps [-.150, .034], ABOVE when I3 lies above .034, BELOW below -.150.
  ROW 420's SECOND FORM (beside): the error-free test score T_EF against the source net of the cell's own measurement,
           -.059 - (P - T_EF), its interval widened over reliability .65-.90: [-.150 - (P90 - T_EF), .034 - (P65 - T_EF)]
           per seed mean (P65, P90: configuration P at reliability .65 and .90). At reliability .80 it gives the same
           point as P by construction (P = -.059 is T_EF = -.059 - (P - T_EF)); it differs in the widened interval.
  BESIDE   T_EF, M_ABS, M_REL, M_REL_LESSON, GROUP_SM3, D1 (partial on log L), D2 r(theta0, L) (row 411's).
  SHIFT    per cell, P(cell) - P(REL), paired over seeds, mean, SE, I3.

THE FIT (START_RHO's value, on the SR levels run in stages A-A2 plus REL at 1; P's seed means per level):
  piecewise-linear interpolation of mean P against START_RHO; r* solves P(r*) = -.059. If P is not monotone in
  START_RHO, the crossing with the largest START_RHO (the smallest change from today) is taken and the line says
  NON-MONOTONE. Intervals: SOURCE SPAN = the START_RHO values where the curve meets .034 and -.150 (the source CI
  inverted through the curve); SEED 95% = 2.5-97.5% of r* over 2000 paired seed bootstraps (rng 423; one index vector
  over the 20 seeds, the same for every level); FIT 95% = 2.5-97.5% over 2000 replicates, each a seed bootstrap and a
  target drawn from N(-.059, .0469) (the source's and the model's uncertainty together); a replicate with no crossing in
  [0, 1] is set to the end it lies beyond, and its share is reported. Row 420's second form: the START_RHO range where
  T_EF meets the widened net interval (beside).

THE SEEDS (spent only; clone_lab.SPENT = 0-31 less 12; nothing from 32-61): W423 on S20 = 0-11, 13-20 (row 414's);
  B408 on 0-7; PAT on S4 = 0-3, S16 = 0-16 less 12, S31 = SPENT; W26E, W26B, KA, SA1 on 0-9; R30 on 0-5; E19, E10 on S31.

THE READOUTS. W423: row 414's world readout (180 days) with took extended by this row's keys. PAT, W26E, W26B, KA, SA1,
R30, E19, E10: diag/row408_joint_rescore.py's and row408_constant_rivals.py's, imported unchanged (PAT = patterns.main at
N 1500 with the fast tier's PORTABLE settings, 73 live bands; P13 per seed from PAT on S16). NOT RUN: row 408's TGT
readout (as row 408's joint re-score: the guard reads PAT's bands).

THE STAGES (row 408 joint's pruning; decisions by rule, stored in the lab's metadata so a resumed run cannot change them):
  A   W423 on S20 for REL, SR0p75, SR0p5, SR0p25, SR0, K1, K3, K4, K8, KC; INERT at seed 0; OLD414 on S20; B408 on 0-7.
      Then the FIT FLOOR (below) on these cells; a failure stops the run ("ROW 423 FIT FLOOR: FAIL: NOT READ (...)").
  A2  SR refine (rule above) on S20.   A3  SR fit (rule above) on S20; its own FS checks before it is used.
  B1  (guard screen) PAT on REL at S16; PAT at S4 on every SR level run, K1, K3, K4, K8, KC; PAT500 on REL seed 0; PAT on
      INERT seed 0. A cell is EXCLUDED when A3 BY TEST (row 409's rule, row 408 joint's code: 4 paired seeds, tau from
      REL's 16, t at 3 df) reads INADMISSIBLE on any guarded key. Stage B1 can exclude, never admit. Every SR level's
      screen is reported (the side effects across START_RHO, deciding nothing but exclusion).
  B2  REL, SR fit and every rival not excluded at B1: PAT to S16; W26E, W26B, KA, SA1 on 0-9; R30 on 0-5; INERT at seed
      0 on each. If SR fit is excluded at B1, the run SR level nearest r* that is not excluded continues in its place,
      and every line says so. A3 BY TEST on S16 with G3 (row 409's plants) for each cell.
  B3  a B2 cell UNRESOLVED at S16 whose unconstrained posterior is at least .05 gets PAT on S31 (REL too); A3 re-read
      on S31 decides it.
  B4  advice: E19 and E10 on S31 for REL and the proposal if the proposal is not REL; INERT on E19 at seed 0.

THE GUARD AND ADMISSIBILITY (row 408 joint's, unchanged): A3 by test on every key with a band in targets.bands() that is
finite on every REL PAT record, P13_summer_loss excepted (scored); a cell is INADMISSIBLE if any key's away move has a
95% interval wholly above one REL seed SD, ADMISSIBLE if every key's lies below it (or the key is not eligible),
UNRESOLVED otherwise, and UNRESOLVED when an ADMISSIBLE verdict rests on a key failing G3. A1 (row 30's sign pattern) and
A2 (B7 P(expected) >= .95) as row 408, applied only where REL passes them. Only ADMISSIBLE cells are scored.
  SIDE EFFECTS, per B2 cell: the A3 line; per scored target the paired shift from REL with SE, MOVES when |shift| >= 3
  SE (row 108's K), TOWARD the target when |z| falls, AWAY when it rises, signed; TG_ratio, AT5_d, P8_pre_post beside.

THE RIVAL TEST (rival_score.score as committed): families = the admissible B2 cells, one family each, equal priors;
targets = row 408's fifteen (R408.targets(): HALFORD, PKMIX, QRUN, NOTICE, SCHW, B1-B5, B9, B6_novice, B6_reversal, SA1,
P13 with row 408's mappings, sigmas and widenings) plus SIMON on P per seed (S20); paired seed bootstrap, 2000
replicates, rng seed 423. Reported per cell: posterior, bootstrap 2.5-97.5%, P(top), z per target, misses. CLEAR:
posterior >= .5 and P(top) >= .8; else LEADING, NOT CLEAR. MOVES (positivity): a target moves when some scored cell's
paired shift from REL is at least 3 SE (any amount for an identity); none moving: NOT SEPARATED. ADEQUATE: the top cell
has no |z| > 2 on a moving target; misses on targets nothing moves are listed beside. The unconstrained posterior (every
B2 cell) beside. SENSITIVITIES (beside, deciding nothing): S1 every widening removed; S2 without SIMON (what the other
targets say alone); S3 SIMON in row 420's second form (T_EF per seed against the cell's widened net interval read as
+-2 sigma); S7 UNRESOLVED cells admitted.

THE FLOOR. FIT FLOOR (stage A; nothing about rNG is read unless it passes; FS6 or FS7 failing a cell gives that cell's
UNANSWERABLE line instead):
  F0  rival_score.selftest passes.
  F1  INERT: W423 digest at seed 0 equals REL's.
  F2a REPRODUCTION (floor (i)): W423 on OLD414 equals row 414's REL records (LDA_SCRATCH_DIR/row414/records/w414/edit/
      TREL) on all 20 seeds: the final-world digest and every recorded array (dtype, shape, bytes) identical.
  F3  TOOK: every W423 record's took carries REL (or OLD414), G_UNANCHORED 1/8, the cell's settings, and every other
      switch of this row at its world.py default.
  F4  PLANTED rNG (floor (ii)), per cell, on the cell's own true-score shape (row 414 FS1-FS3, row 411's code): planted
      rho in {+.30, 0, -.059, -.30}; the error-free pipeline within .02 of r_true with signs right at +-.30 (FS1); the
      observed pipeline within .02 of the all-learner observed value (FS2); observed readings ordered +.30 > 0 > -.30,
      each paired gap >= 3 SE (FS3). F4f FIT PLANT: on curves P(rho) = a + .5 rho + (each grid cell's own seed
      deviations), a set so the curve crosses -.059 at rho_true in {.2, .4, .6, .8}, THE FIT recovers rho_true within
      .05 and its FIT 95% interval contains it, every case.
  F5  DERANGED, FAMILY-MATCHED CONTROL (floor (iii)), per cell: within each n-20 study of one event (the family), NG
      paired with the pretest of another learner of the same study through a derangement (row 414 FS4's stream). A
      derangement of n reads about -r/(n - 1), so |der + P / 19| <= .02 is required (the raw value beside). SIZE (an
      assertion, the research repository's controls rule): the control moves the statistic by |P(REL) - der(REL)|; the
      treatments move it by |P(cell) - P(REL)| for every SR level and rival; the control must be at least .5 x the
      median treatment, and treatments larger than twice the control are named as NOT COVERED (reported, not failing).
      DIRECTION beside: the cell's shift of T_EF has the sign of its shift of P, and the shift of the cell's synthetic
      null reading (FS2's rho 0) is reported, so the part of a shift that is the measurement's null bias moving with the
      true-score spread is seen beside the treatment.
  F6  POSITIVITY and RELIABILITY (row 414 FS6, FS7) per cell.
  F7  RESOLUTION: 3 SE of P <= .03 and of the paired shift <= .03, per cell.
  F8  SWITCH ACTS (row 411 FS5): every non-REL cell's final-world digest differs from REL's on every seed; a cell that
      fails is "FLOOR FAIL: NOT READ; INERT SWITCH" (a switch that changes nothing is not read as a null). A cell failing
      FS1-FS3, F5's derangement, F7 or F8 is not read; the FIT FLOOR fails if any stage-A cell fails F4, F5, F6 or F7.
RIVAL FLOOR (stage B; the rival test and side effects are not read unless it passes):
  G0  INERT equals REL by digest at seed 0 on PAT, W26E, W26B, KA, SA1, R30.
  G1  PAT500 on REL at seed 0 equals checks/reference/release-base-n500-seed0.json by checks/fast_tier.py's comparison,
      and the reference's base digest is the current base's.
  G2  row 408's F4 (a)-(c): HALFORD's identity and REL's drop in (0, GAMMA_R); PKMIX's pK at the next attempt; SCHW's
      plants within .03 and its deranged control |mean| <= .02 on REL's W26B. And world.py's Q_RUN .5, NOTICE_K 8,
      SKIP_PAV .6, START_RHO 1, LESSON_PREP 1 read from the clone.
  G3  PLANT ON THE REAL TARGETS: rival_score.plant_family added to the admissible cells has the top posterior, >= .5,
      P(top) >= .8.
  G4  RES on REL (row 408's F6): 3 SE <= .15 for B1, B6_novice, SA1; <= .05 HALFORD; <= .03 SCHW; P13's SE <= .03.
ADVICE FLOOR: row 408 joint's AF1-AF3.

THE VERDICT STRINGS (fixed here; signed throughout; p point posterior, [lo, hi] bootstrap 2.5-97.5%, q P(top)):
  "ROW 423 FIT FLOOR: PASS" | "ROW 423 FIT FLOOR: FAIL: NOT READ (<checks>)"
  per cell: "ROW 423 <cell> (<settings>): rNG <r> [I3 <lo>, <hi>]; SHIFT <d> [I3 <lo>, <hi>]: <FITS SIMONSMEIER'S CI |
    ABOVE SIMONSMEIER'S CI | BELOW SIMONSMEIER'S CI>; <MOVES rNG DOWN | MOVES rNG UP | NOT SEPARATED FROM REL>;
    r(theta0, L) <D2>" (REL: no shift); or "ROW 423 <cell>: UNANSWERABLE (...)" | "ROW 423 <cell>: FLOOR FAIL: NOT READ".
  fit: "ROW 423 FIT: START_RHO <r*> (FIT 95% <lo>, <hi>; SEED 95% <lo>, <hi>; SOURCE SPAN <lo>, <hi>); <MONOTONE |
    NON-MONOTONE> IN START_RHO; LEVELS THAT FIT: <cells | none>"
    | "ROW 423 FIT: NO START_RHO IN [0, 1] REACHES SIMONSMEIER'S CI (START_RHO 0: rNG <r> [I3 <lo>, <hi>])"
    | "ROW 423 FIT: EVERY START_RHO IN [0, 1] IS BELOW -0.059 (START_RHO 1 ...)" (cannot happen at REL; kept total)
  rivals on rNG: "ROW 423 RIVALS ON rNG: <cells that FIT | none> FIT; <the rest> ABOVE | BELOW"
  row 420 beside: "ROW 423 ROW 420 FORM (beside): START_RHO <range> (T_EF inside the source net of measurement,
    reliability .65-.90)"
  "ROW 423 RIVAL FLOOR: PASS" | "ROW 423 RIVAL FLOOR: FAIL: NOT READ (<checks>)"
  "ROW 423 A3 <cell>: <ADMISSIBLE | INADMISSIBLE AT ... | UNRESOLVED AT ...> (<n> seeds)" (stage B1 lines say EXCLUDED
    AT B1 for an inadmissible screen)
  "ROW 423 SIDE EFFECTS <cell>: MOVES <target> <shift> (<TOWARD | AWAY>), ... | MOVES NO SCORED TARGET"
  "ROW 423 RIVAL TEST: <TOP> (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR | LEADING, NOT CLEAR>; <ADEQUATE | INADEQUATE AT
    <t (z)>, ...> [(MISSES ON TARGETS NOTHING MOVES: ...)]; REL <p [lo, hi] | INADMISSIBLE>; DRIVEN BY <three targets>;
    RIVALS: <the others, p [lo, hi]>; INADMISSIBLE: <cells (why)>; UNRESOLVED: <cells>; MOVES: <targets>"
    | "ROW 423 RIVAL TEST: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE)"
    | "ROW 423 RIVAL TEST: NO ADMISSIBLE CELL BUT REL; INADMISSIBLE: <...>"
  "ROW 423 FOR DAVID: START_RHO <r*> (<the rival test's verdict on the START_RHO form in a few words>); NOTHING ADOPTED"
  advice (row 408's rule): "ROW 423 ADVICE: NO ADVICE LABEL CHANGES" | "ROW 423 ADVICE: <c> CHANGES AT <cell>" |
    "ROW 423 ADVICE: NOT RUN (THE PROPOSAL IS THE CURRENT BASE)"; E10 beside, held out of the advice.
  CAVEAT on every result: development evidence on spent seeds; row 414's instrument (the model's test of one component
  stands for the source's tests; reliability .80 justified from the source, not printed in it); the model's studies are
  homogeneous, so the source's I2 is not reproduced; row 408's caveats on targets, mappings and the guard (a convention,
  one REL seed SD); a switch at an off value proposes no value; nothing is adopted: a default changes only by David's
  decision, in the final calibration pass.

NOT READ (held-out check, as rows 411 and 414): r(pre, post) and r(pre, post - pre) are never computed from the tests;
no test right after a lesson; TG_ratio, AT5_d and P8_pre_post (diagnostic and held-out rows) guard and are never scored;
no holdout file is opened; no sealed data (ASSISTments 2012, DataShop ds4845 and CodeWorkout F19 are not read).

AMENDMENT 1 (25 Nov 2026; committed alone, after stage A was read and before any stage-B result existed: the run was
stopped as stage B1 began, and no PAT record had been written). WHAT HAD BEEN SEEN: the fit floor passed; on the current
base REL reads +.190 (not row 414's +.334, made before D0025 and D0027); mean P falls monotonically with START_RHO to
-.038 at START_RHO 0, so no START_RHO in [0, 1] reaches the point -.059, while SR0p25 (+.027) and SR0 (-.038) have I3
inside the CI (source span: START_RHO <= .279); K1 and K3 also fit the CI, K4 and K8 lie above, KC below. TWO DEFECTS IN
THE REGISTRATION, BOTH FOUND BY THAT RESULT: (1) the registered fit line for "no crossing of -.059" printed "NO
START_RHO IN [0, 1] REACHES SIMONSMEIER'S CI", which is false when levels fit the CI; (2) with no crossing no START_RHO
cell went to stage B, so the rival test would have scored the rivals without the form it exists to test. CHANGED
(nothing else): (1) when the curve stays above -.059 on [0, 1] and some SR level's I3 overlaps the CI, the fit line reads
"ROW 423 FIT: NO START_RHO IN [0, 1] REACHES THE SOURCE'S POINT -0.059 (START_RHO 0: rNG <r> [I3 ..]); START_RHO <=
<span> PUTS rNG INSIDE SIMONSMEIER'S CI; FIT 95% <lo>, <hi> (<share> OF REPLICATES BEYOND 0); LEVELS THAT FIT:
<cells>"; the registered line stands only when no level fits. (2) In that case every SR level that fits the CI (at most
two, those with mean P nearest -.059) is carried into stage B in place of SR fit; here SR0 and SR0p25. The value for
David is then the boundary, START_RHO 0, with the span. Stage B1's screen, the guard, the rival test and every other rule
are unchanged. Compute: one more B2 cell (about 2 core-h).

AMENDMENT 2 (25 Nov 2026; committed alone after the rival floor was computed and before any rival-test, side-effect or
guard result past it was printed). WHAT HAD BEEN SEEN: stage A (Amendment 1), stage B1's screen lines (they decide
exclusion: SR0p5, SR0p25, K1, K3, K8 and KC INADMISSIBLE, SR0 and K4 UNRESOLVED, SR0p75 UNRESOLVED), stage B3 empty, no
advice run, and the rival floor: G0, G2, G3, G4 pass, G1 FAILS with the reference's base not the current base (423
differences). THE DEFECT: G1 was copied from row 408 joint, written before D0027. Since D0027 the fast tier runs the
release base with R5 switched off (checks/fast_tier.py R5_OFF) and checks the reference against read_digest(), not
base(); a PAT500 run on REL with R5 on can never equal that reference. CHANGED (nothing else): G1 = PAT500 at seed 0 on
REL with fast_tier.R5_OFF applied (spec TR5OFF, readout pat_r5off_readout: row 408 joint's pat_readout with its base
assertion pointed at that configuration), compared with checks/reference/release-base-n500-seed0.json by fast_tier's own
comparison, and fast_tier.read_digest() equal to the reference's base digest. One PAT500 job (about 2.5 min).

PRIORS (before any run; from rows 411 and 414's reports and the code; nothing of this row seen). REL P about +.30
[+.20, +.40] (row 414's +.334 was on the base before D0025 and D0027). P falls with START_RHO, monotone: SR0p75 +.15
[0, +.30], SR0p5 0 [-.15, +.15], SR0p25 -.15 [-.35, 0], SR0 -.30 [-.55, -.10]; D2 r(theta0, L) about .92 at 1 and about
.1-.3 at 0 (L keeps its growth coupling to theta). FIT: r* .55 [.3, .8], P .85 that some START_RHO in [0, 1] reaches
the CI. Rivals (shifts from REL like row 411's): K1 -.09, K3 -.10, K4 -.05 [-.12, 0], K8 -.05, KC -.22 [-.35, -.10];
none of K1-K8 fits (P .9), KC fits P .3. Guard: SR fit ADMISSIBLE P .55 (a start decoupled from L changes who is a
novice: P4_novice and the H1 keys may move). Rival test: SR fit top P [sealed] (SIMON at z about 0 against +4 to +5 for the
rivals), CLEAR P .6; REL p < .01. Advice: no label changes P .7.

COMPUTE AND PLACEMENT (the research repository's rented-compute lessons note, section 11). Local: 4 cores, 15 GB host,
the bash cgroup's memory limit unset (9223372036854771712), so the host's 15 GB binds; disk about 1.8 GB free on the
scratch volume (W423 records about 1.3 MB each, row 411: 279 MB for 220 jobs). Another session's job (row 426) holds
about 3 cores: this run starts at 1 worker and rises to 3 only when the 1-minute load falls below 1.5 (the worker count
is read from <scratch>/row423/workers.txt at every chunk of 30 minutes).
  | job                         | n                                   | measured s/job | peak memory | source                         | device              | limit |
  | W423 (row 414's readout)    | 10 x 20 + 20 + 1 + 16; + 20 + 20    | 44.9           | 448 MB      | timing smoke (below)           | local, nice 10      | 15 GB |
  | PAT (patterns.main N 1500)  | 16 + 11 x 4 + 1; up to 6 x 12; + B3 | 278.2          | 1291 MB     | timing smoke (below)           | same                | same  |
  | PAT500 (floor G1)           | 1                                   | 141.5          | 491 MB      | row 408 joint's docstring      | same                | same  |
  | W26E / W26B (180 days)      | up to 7 x 10 + 1 each               | 36.7 / 33.7    | 703 / 241   | row 408's timing smoke         | same                | same  |
  | KA (N 400) / SA1 (N 1000)   | up to 7 x 10 + 1 each               | 24.4 / 27.7    | 148 / 342   | same                           | same                | same  |
  | R30 (N 400)                 | up to 7 x 6 + 1                     | 21.2           | 168 MB      | same                           | same                | same  |
  | E19 / E10 (advice)          | 2 x 31 + 1 each                     | 61.8 / 0.5     | 172 MB      | same                           | same                | same  |
  PROJECTION: stage A 277 W423 jobs, 12,500 core-s (3.5 core-h); B1 61 PAT, 17,000 core-s (4.7 core-h);
  B2 at most 72 PAT and 7 x 1,350 s of the rest, 29,600 core-s (8.2 core-h); B3 at most 45 PAT, 12,500 core-s (3.5
  core-h); advice 3,900 core-s (1.1 core-h). At most about 21 core-h: 7 h wall at 3 workers, about 20 h at 1. Peak
  3 x 1.3 GB = 3.9 GB against 15 GB; records about 0.4 GB against 1.8 GB free. RENTED MACHINES NOT USED (row 408 joint's reason:
  a rented worker cannot fetch this repository, and a CPU-bound numpy job gains nothing from a GPU). Launched detached (setsid nohup); a tracked watcher by
  PID (sleep 120, timeout 7200000, restarted at its limit until done); resumable (per-job records are the checkpoint).
  Records in <LDA_SCRATCH_DIR>/row423/; aggregates only in diag/out/row423/ (report.json, report.md, timing.json).
  Seen before this commit: the timing smoke's seconds and memory (W423 at START_RHO 0, seed 0; PAT at START_RHO 0,
  seed 0, from the worktree checkout at main, without PORTABLE for W423; a throwaway lab, records deleted unread);
  seed_stats run on row 414's own REL record at seed 0 (already read and published by row 414: P +.323), to test the
  code; the fit code on synthetic curves only. Measured W423 time 44.9 s is below row 414's 55-58 s (a lighter host
  moment or the base): the projection uses it.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row423_start_rho.py setup | go [hours] | report | timing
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
import row408_joint_rescore as M  # noqa: E402  (row 408's readouts, guard, values, advice; unchanged)
import row414_measurement as R414  # noqa: E402  (the instrument; unchanged)
import row411_prior_gain as R411  # noqa: E402  (per-seed statistics and FS checks; unchanged)
sys.path.remove(str(HERE))
RS, R408, R108, CL, Lab, Readout = M.RS, M.R408, M.R108, M.CL, M.Lab, M.Readout
RB, _paths, layout = M.RB, M._paths, M.layout
REPO = M.REPO
WMREL = layout.MODEL_REL

REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
assert REL == R414.REL == M.REL
TEST = bool(os.environ.get("R423_TEST"))
ROOT = _paths.scratch_root() / ("row423_test" if TEST else "row423")
SCR, KEEP = ROOT / "lab", ROOT / "records"
CACHE = ROOT / "cache"
OUT = HERE / "out" / "row423"
WORKERS_FILE = ROOT / "workers.txt"

SIMON = R414.SIMON  # (-.059, -.150, .034)
SIMON_T = RS.ci_target(*SIMON, "Simonsmeier et al. 2022 rNG -.059 [-.150, .034] (Table 2); configuration P per seed")
S20 = R414.SEEDS
S8 = tuple(range(8))
S4, S16, S31 = M.S4, M.S16, M.S31
NBOOT, BOOT_SEED = 2000, 423
FIT_SEED = 423
MATERIAL = 0.05
CURRENT3 = {"NOTICE_K": 8.0, "SKIP_PAV": 0.6, "Q_RUN": 0.5}  # world.py's defaults (G2 checks them on the clone)
SWITCH_DEFAULTS = {"START_RHO": 1.0, "LESSON_PREP": 1.0, "RATE_B": 0.3, "RATE_COMMON": 0, "GAMMA_L": 0.6,
                   "SKIP_PAV": 0.6, "Q_RUN": 0.5, "NOTICE_K": 8.0}
TOOK_KEYS = sorted(SWITCH_DEFAULTS)
GRID = (0.75, 0.5, 0.25, 0.0)
RIVALS = {"K1": {"RATE_B": 0.0}, "K3": {"RATE_COMMON": 1}, "K4": {"LESSON_PREP": 0.0}, "K8": {"GAMMA_L": 0.0},
          "KC": {"RATE_COMMON": 1, "LESSON_PREP": 0.0, "GAMMA_L": 0.0}}
B408 = {"B408_SR1": {"SKIP_PAV": 0.53, "Q_RUN": 0.74}, "B408_SR0p5": {"SKIP_PAV": 0.53, "Q_RUN": 0.74, "START_RHO": 0.5}}
INERT = {"R188_RHO": 0.75, "START_RHO": 1.0, "LESSON_PREP": 1.0}
OLD414 = {**REL, "R401_SD": 0, "V8E2": 0, "V8E4": 0, "VALUE_UNITS": 0, "V8E5": 0, "V8F": 0, "V8F_BV": 0.05,
          "V8F_BI": 0.15, "V8E2_PSI": 0.3, "V8F_CA": 0.25, "START_RHO": 1.0, "LESSON_PREP": 1.0}
ROW414_RECORDS = _paths.scratch_root() / "row414" / "records" / "w414" / "edit" / "TREL"


def sr_name(v: float) -> str:
    return "SR" + f"{v:g}".replace(".", "p")


STATIC = {"REL": {}, **{sr_name(v): {"START_RHO": float(v)} for v in GRID}, **RIVALS}
STAGE_A = list(STATIC)

W423_RO = Readout.custom("row423_start_rho:world_readout", {"days": R414.DAYS}, name="w423")
W423_OLD_RO = Readout.custom("row423_start_rho:world_readout", {"days": R414.DAYS, "old414": True}, name="w423-old414")
PYPATH = [str(HERE), str(WM / "lab")]
R5OFF = None  # amendment 2: REL with fast_tier.R5_OFF, filled by _r5off()
PAT_R5OFF_RO = Readout.custom("row423_start_rho:pat_r5off_readout", {"n": 500}, name="pat-n500-r5off")


def _r5off() -> dict:
    sys.path.insert(0, str(REPO / "checks"))
    try:
        import fast_tier as FT
    finally:
        sys.path.remove(str(REPO / "checks"))
    off = {}
    for x in FT.R5_OFF:
        k, v = x.split("=")
        off[k] = int(v) if v.isdigit() else float(v)
    return {**REL, **off}


def pat_r5off_readout(root, spec, seed, params):
    """Amendment 2: row 408 joint's pat_readout on REL with the fast tier's R5_OFF (G1 only)."""
    want = dict(spec.get("set", {}))  # built by _r5off() in the parent (importing fast_tier here would load world)
    assert set(want) == set(REL) and {k for k in REL if want[k] != REL[k]} <= {
        k for k, src in RB.SOURCES.items() if src == "D0027"}, "pat_r5off_readout runs REL with R5_OFF only"

    class _B:
        @staticmethod
        def assert_module(W_):
            bad = {k: (getattr(W_, k), v) for k, v in want.items() if getattr(W_, k) != v}
            assert not bad, f"not REL with R5_OFF: {bad}"
    M.R403B.base_kind = lambda sets: "rel"
    M.RB = _B
    return M.pat_readout(root, spec, seed, params)


# ------------------------------------------------------------------------------------------------ job side
def world_readout(root, spec, seed, params):
    """Row 414's world readout, unchanged; took extended. old414: row 414's base (floor F2a only)."""
    if params.get("old414"):
        sets = dict(spec.get("set", {}))
        assert sets == OLD414, "the old414 readout runs row 414's base only"

        class _OldBase:
            @staticmethod
            def assert_module(W_):
                bad = {k: (getattr(W_, k), v) for k, v in OLD414.items() if getattr(W_, k) != v}
                assert not bad, f"not row 414's base: {bad}"

        R414.REL = dict(OLD414)
        R414.RB = _OldBase
    r = R414.world_readout(root, spec, seed, {"days": params["days"]})
    import resource
    import world as W
    r["stats"]["took"].update({k: getattr(W, k) for k in TOOK_KEYS})
    r["stats"]["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return r


# ------------------------------------------------------------------------------------------------ lab
def lab():
    return Lab(SCR, keep=KEEP)


def all_cells(L=None) -> dict:
    """Every scored cell (static + refine + fit) with its settings."""
    out = dict(STATIC)
    m = (L or lab()).meta if (L or lab()).meta_path.exists() else {}
    for k in ("refine", "fit"):
        v = m.get(k)
        if v is not None and v.get("name") and v["name"] not in out:
            out[v["name"]] = {"START_RHO": float(v["value"])}
    return out


def sr_value(cell, cells) -> float:
    return float(cells[cell].get("START_RHO", 1.0)) if cell == "REL" or set(cells[cell]) == {"START_RHO"} else None


def _patch_M(cells):
    """row408_joint_rescore's helpers read their cells from M.ALL_CELLS (Q_RUN, NOTICE_K) and label from M.label."""
    M.ALL_CELLS = {c: dict(CURRENT3) for c in list(cells) + ["INERT"]}
    M.label = lambda c: f"({settings_text(c, cells)})"


def settings_text(c, cells=None):
    cells = cells or all_cells()
    if c == "REL":
        return "release base"
    if c == "INERT":
        return ", ".join(f"{k} {v:g}" for k, v in INERT.items())
    return ", ".join(f"{k} {v:g}" for k, v in cells[c].items())


def specs(cells) -> dict:
    on = M.R403B.on_base_spec
    sp = {}
    for nm, st in list(cells.items()) + [("INERT", INERT)]:
        sp[nm] = on({"set": dict(st)})
        sp["T" + nm] = {"set": {**REL, **st}}
    for nm, st in B408.items():
        sp["T" + nm] = {"set": {**REL, **st}}
    sp["TOLD414"] = {"set": dict(OLD414)}
    sp["TR5OFF"] = {"set": _r5off()}  # amendment 2
    return sp


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=R408.SA1_FILES + M.TGT_FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    L = lab()
    for k, v in specs(all_cells(L)).items():
        if k not in L.meta["specs"]:
            L.add_spec(k, v)
    return lab()


def WJ(L, cell, seeds, old=False):
    ro = W423_OLD_RO if old else W423_RO
    return [L.job(ro, "edit", "T" + cell, s, pythonpath=PYPATH) for s in seeds]


def wrecs(L, cell, seeds, old=False):
    ro = W423_OLD_RO if old else W423_RO
    x = sorted(L.load(ro, "edit", "T" + cell, tuple(seeds), strict=True), key=lambda r: r["seed"])
    assert [y["seed"] for y in x] == list(seeds), f"missing W423 {cell}: {[y['seed'] for y in x]}"
    return x


def _workers():
    try:
        return max(1, min(3, int(WORKERS_FILE.read_text().strip())))
    except (OSError, ValueError):
        return 1


def _run(L, jobs, deadline, portable=False):
    """M._run in chunks of 30 minutes, re-reading the worker count each chunk; True when every job is done."""
    while True:
        os.environ["R408RS_WORKERS"] = str(_workers())
        chunk = min(deadline, time.time() + 1800)
        if M._run(L, jobs, chunk, portable=portable):
            return True
        if time.time() >= deadline:
            return False


# ------------------------------------------------------------------------------------------------ statistics
def seed_stats(rec):
    """Row 411's seed_stats plus configuration P at reliability .65 and .90 (row 420's widening) and took."""
    import numpy as np
    S = R414.Seed(rec)
    p = R414.pooled(S, R414.CFG_P)
    out = {"seed": S.seed, "digest": rec["digest"], "took": rec["stats"]["took"], "P": p["r"],
           "dropped": p["dropped"], "left_out": p["left_out"]}
    out.update(R414.model_setting(S))
    out["P65"] = R414.pooled(S, R414.SENS["rel65"])["r"]
    out["P90"] = R414.pooled(S, R414.SENS["rel90"])["r"]
    out["GROUP_SM3"] = R411.group_sm3(S)
    out["D1_partial_logL"], out["D2_r_theta0_L"] = R411.diag_L(S)
    out["syn"] = {f"{rho:+.3f}": R414.synthetic(S, rho, j) for j, rho in enumerate(R414.SYN_RHO)}
    out["derange"] = R414.pooled(S, R414.CFG_P, derange=True)["r"]
    lo_sh, sd_min, rels = 0.0, 1.0, []
    for d in S.e:
        R = S.pick(d, R414.PRIMARY_T)
        x, _, o, rx, _ = R414.design_scores(d, R, "same")
        lo_sh = max(lo_sh, float((~o).mean()))
        sd_min = min(sd_min, float(x.std()))
        rels.append(rx)
    out["pos"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd_min, "mean_rel": float(np.mean(rels))}
    return out


def _seed_job(path):
    return seed_stats(json.loads(Path(path).read_text()))


def cell_stats(L, cell, seeds=S20):
    """Per-seed statistics of one W423 cell, cached (keyed by the records' digests)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cp = CACHE / f"{cell}.json"
    rs = wrecs(L, cell, seeds)
    dig = [r["digest"] for r in rs]
    if cp.exists():
        c = json.loads(cp.read_text())
        if [x["digest"] for x in c] == dig:
            return c
    from concurrent.futures import ProcessPoolExecutor
    paths = [str(L.record_path(W423_RO, "edit", "T" + cell, s)) for s in seeds]
    with ProcessPoolExecutor(_workers()) as ex:
        c = list(ex.map(_seed_job, paths))
    cp.write_text(json.dumps(R414._slim(c)))
    return c


def agg(xs):
    return R414.agg(xs)


def place(a):
    lo, hi = SIMON[1], SIMON[2]
    if a["I3"][1] >= lo and a["I3"][0] <= hi:
        return "FITS SIMONSMEIER'S CI"
    return "ABOVE SIMONSMEIER'S CI" if a["I3"][0] > hi else "BELOW SIMONSMEIER'S CI"


def moves_text(sh):
    if sh["I3"][0] <= 0 <= sh["I3"][1]:
        return "NOT SEPARATED FROM REL"
    return "MOVES rNG DOWN" if sh["mean"] < 0 else "MOVES rNG UP"


# ------------------------------------------------------------------------------------------------ the fit
def _cross(xs, ys, y):
    """START_RHO values where the piecewise-linear curve (xs ascending) meets y."""
    out = []
    for i in range(len(xs) - 1):
        a, b = ys[i] - y, ys[i + 1] - y
        if a == 0:
            out.append(xs[i])
        elif a * b < 0:
            out.append(xs[i] + (xs[i + 1] - xs[i]) * a / (a - b))
    if ys[-1] - y == 0:
        out.append(xs[-1])
    return sorted(set(out))


def solve(xs, ys, y):
    """(value, side): the largest crossing; else None and 'above' (curve above y everywhere) or 'below'."""
    c = _cross(xs, ys, y)
    if c:
        return c[-1], "cross"
    return (None, "above") if min(ys) > y else (None, "below")


def fit(levels: dict, n_boot=NBOOT, seed=FIT_SEED, target=SIMON):
    """levels: {START_RHO: per-seed P list (aligned)}. THE FIT as registered."""
    import numpy as np
    xs = sorted(levels)
    Y = np.array([levels[x] for x in xs], float)  # levels x seeds
    m = Y.mean(1)
    mono = bool(np.all(np.diff(m) > 0))
    r_star, side = solve(xs, list(m), target[0])
    span = [solve(xs, list(m), target[1])[0], solve(xs, list(m), target[2])[0]]
    rng = np.random.default_rng(seed)
    n = Y.shape[1]
    sd_src = (target[2] - target[1]) / (2 * 1.959964)
    sb, fb, out_share = [], [], 0
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        mb = Y[:, idx].mean(1)
        v, s = solve(xs, list(mb), target[0])
        sb.append(v if v is not None else (xs[0] if s == "above" else xs[-1]))
        yt = target[0] + sd_src * rng.standard_normal()
        v2, s2 = solve(xs, list(mb), yt)
        if v2 is None:
            out_share += 1
            v2 = xs[0] if s2 == "above" else xs[-1]
        fb.append(v2)
    q = lambda a: [float(np.quantile(a, .025)), float(np.quantile(a, .975))]  # noqa: E731
    return {"xs": xs, "mean": [float(v) for v in m], "monotone": mono, "r_star": r_star, "side": side,
            "source_span": span, "seed95": q(sb), "fit95": q(fb), "fit_out_of_range_share": out_share / n_boot}


def fit_plant(levels: dict):
    """F4f: curves a + .5 rho + each level's own seed deviations, crossing -.059 at rho_true."""
    import numpy as np
    res, ok = {}, True
    for rt in (0.2, 0.4, 0.6, 0.8):
        a = SIMON[0] - 0.5 * rt
        lv = {x: list(a + 0.5 * x + (np.asarray(v, float) - np.mean(v))) for x, v in levels.items()}
        f = fit(lv, n_boot=500, seed=FIT_SEED + 1)
        good = f["r_star"] is not None and abs(f["r_star"] - rt) <= 0.05 and f["fit95"][0] <= rt <= f["fit95"][1]
        res[f"{rt:.1f}"] = {"r_star": f["r_star"], "fit95": f["fit95"], "pass": bool(good)}
        ok = ok and good
    return {"cases": res, "pass": ok}


def sr_levels(L, cells, ok_cells):
    """{START_RHO: per-seed P} over the SR cells read (and REL at 1)."""
    out = {}
    for c in cells:
        if c in ok_cells and (c == "REL" or set(cells[c]) == {"START_RHO"}):
            v = 1.0 if c == "REL" else cells[c]["START_RHO"]
            out[v] = [x["P"] for x in cell_stats(L, c)]
    return out


# ------------------------------------------------------------------------------------------------ fit floor and read
def fit_read(L, cells):
    """THE FIT FLOOR and the rNG readings of every W423 cell in `cells` (REL included)."""
    import numpy as np
    res = {"ok": {}}
    st = RS.selftest()
    res["F0"], res["ok"]["F0"] = st, st["pass"]
    i0, r0 = wrecs(L, "INERT", (0,))[0], wrecs(L, "REL", (0,))[0]
    res["F1"], res["ok"]["F1"] = {"inert_equals_rel": i0["digest"] == r0["digest"]}, i0["digest"] == r0["digest"]
    f2 = {}
    for r in wrecs(L, "OLD414", S20, old=True):
        p = ROW414_RECORDS / f"seed{r['seed']}.json"
        if not p.exists():
            f2[r["seed"]] = None
            continue
        o = json.loads(p.read_text())
        same_d = o["digest"] == r["digest"]
        a, b = R414._unpack(o["stats"]["arrays"]), R414._unpack(r["stats"]["arrays"])
        same_a = set(a) == set(b) and all(a[k].dtype == b[k].dtype and a[k].shape == b[k].shape
                                          and a[k].tobytes() == b[k].tobytes() for k in a)
        same_e = o["stats"]["events"] == r["stats"]["events"]
        f2[r["seed"]] = bool(same_d and same_a and same_e)
    res["F2a"] = {"seeds": f2}
    res["ok"]["F2a"] = len(f2) == len(S20) and all(v is True for v in f2.values())
    cs = {c: cell_stats(L, c) for c in cells}
    bad3 = []
    for c, x in cs.items():
        want = {**{k: v for k, v in SWITCH_DEFAULTS.items()}, **cells[c]}
        for y in x:
            t = y["took"]
            if abs(t["G_UNANCHORED"] - 1 / 8) > 1e-12 or any(t[k] != v for k, v in REL.items()) \
                    or any(abs(float(t[k]) - float(v)) > 1e-12 for k, v in want.items()):
                bad3.append(f"{c} seed {y['seed']}")
    for r in wrecs(L, "OLD414", S20, old=True):
        t = r["stats"]["took"]
        if abs(t["G_UNANCHORED"] - 1 / 8) > 1e-12 or any(t[k] != v for k, v in OLD414.items() if k in t):
            bad3.append(f"OLD414 seed {r['seed']}")
    res["F3"], res["ok"]["F3"] = {"bad": bad3}, not bad3
    rel_c = cs["REL"]
    per = {}
    for c, x in cs.items():
        fl = R411.cell_floor(x, rel_c)  # FS1-FS8 (FS4 there is |der| <= .02; replaced by F5 below)
        a = agg([y["P"] for y in x])
        der = agg([y["derange"] for y in x])
        exp_der = -a["mean"] / 19
        fl["F5"] = {"deranged": der["mean"], "se": der["se"], "expected": exp_der,
                    "pass": abs(der["mean"] - exp_der) <= 0.02}
        per[c] = fl
    res["cells_floor"] = per
    f4 = all(per[c]["ok"]["FS1"] and per[c]["ok"]["FS2"] and per[c]["ok"]["FS3"] for c in per)
    res["ok"]["F4"] = f4
    levels = sr_levels(L, cells, cells)
    fp = fit_plant({k: v for k, v in levels.items()})
    res["F4f"], res["ok"]["F4f"] = fp, fp["pass"]
    res["ok"]["F5"] = all(per[c]["F5"]["pass"] for c in per)
    # F5 size: the control against the treatments, in rNG units
    pr = agg([y["P"] for y in rel_c])["mean"]
    ctrl = abs(pr - agg([y["derange"] for y in rel_c])["mean"])
    treat = {c: abs(agg([y["P"] for y in x])["mean"] - pr) for c, x in cs.items() if c != "REL"}
    med = float(np.median(list(treat.values()))) if treat else 0.0
    res["F5_size"] = {"control": ctrl, "median_treatment": med, "ratio": ctrl / med if med else None,
                      "not_covered": sorted(c for c, v in treat.items() if v > 2 * ctrl), "treatments": treat,
                      "pass": med == 0 or ctrl >= 0.5 * med}
    res["ok"]["F5_size"] = res["F5_size"]["pass"]
    res["ok"]["F6"] = all(per[c]["FS6"]["pass"] and per[c]["FS7"]["pass"] for c in per)
    res["ok"]["F7"] = all(per[c]["ok"]["FS8"] for c in per)
    res["verdict"] = ("ROW 423 FIT FLOOR: PASS" if all(res["ok"].values()) else
                      "ROW 423 FIT FLOOR: FAIL: NOT READ (" + ", ".join(k for k, v in res["ok"].items() if not v) + ")")
    # readings (used only when the floor passes)
    rd, lines = {}, {}
    for c, x in cs.items():
        fl = per[c]
        o = {"settings": settings_text(c, cells)}
        if not fl["FS6"]["pass"]:
            o["line"] = f"ROW 423 {c}: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)"
        elif not fl["FS7"]["pass"]:
            o["line"] = f"ROW 423 {c}: UNANSWERABLE AT THE SOURCE'S RELIABILITY"
        else:
            keys = ("P", "P65", "P90", "T_EF", "M_ABS", "M_REL", "M_REL_LESSON", "T_P", "GROUP_SM3", "D1_partial_logL",
                    "D2_r_theta0_L")
            o["readings"] = {k: agg([y[k] for y in x]) for k in keys}
            o["null_bias"] = agg([y["syn"]["+0.000"]["pipe_obs"] for y in x])
            a = o["readings"]["P"]
            d2 = o["readings"]["D2_r_theta0_L"]["mean"]
            o["place"] = place(a)
            head = f"ROW 423 {c} ({o['settings']}): rNG {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}]"
            if c == "REL":
                o["line"] = f"{head}: {place(a)}; r(theta0, L) {d2:+.3f}"
            else:
                sh = agg([y["P"] - z["P"] for y, z in zip(x, rel_c)])
                o["shift"] = sh
                o["shift_T_EF"] = agg([y["T_EF"] - z["T_EF"] for y, z in zip(x, rel_c)])
                o["shift_null_bias"] = agg([y["syn"]["+0.000"]["pipe_obs"] - z["syn"]["+0.000"]["pipe_obs"]
                                            for y, z in zip(x, rel_c)])
                o["direction_T_EF_agrees"] = (math.copysign(1, sh["mean"]) == math.copysign(1, o["shift_T_EF"]["mean"]))
                o["line"] = (f"{head}; SHIFT {sh['mean']:+.3f} [I3 {sh['I3'][0]:+.3f}, {sh['I3'][1]:+.3f}]: {place(a)}; "
                             f"{moves_text(sh)}; r(theta0, L) {d2:+.3f}")
            # row 420's second form, beside
            t_ef = o["readings"]["T_EF"]["mean"]
            m80 = a["mean"] - t_ef
            lo = SIMON[1] - (o["readings"]["P90"]["mean"] - t_ef)
            hi = SIMON[2] - (o["readings"]["P65"]["mean"] - t_ef)
            o["row420"] = {"T_EF": t_ef, "net_point": SIMON[0] - m80, "net_lo": lo, "net_hi": hi,
                           "inside": lo <= t_ef <= hi}
        if not all(fl["ok"].get(k, True) for k in ("FS1", "FS2", "FS3", "FS5", "FS8")) or not fl["F5"]["pass"]:
            o["line"] = f"ROW 423 {c}: FLOOR FAIL: NOT READ" + ("; INERT SWITCH" if not fl["ok"].get("FS5", True) else "")
            o.pop("readings", None)
        rd[c], lines[c] = o, o["line"]
    res["cells"] = rd
    res["lines"] = lines
    return res


def fit_lines(L, cells, fr):
    """THE FIT on the SR cells read, and the rival and row 420 lines."""
    ok_cells = [c for c in cells if "readings" in fr["cells"][c]]
    levels = sr_levels(L, cells, ok_cells)
    f = fit(levels)
    fits = [c for c in ok_cells if fr["cells"][c].get("place") == "FITS SIMONSMEIER'S CI"]
    sr_fits = [c for c in fits if c == "REL" or set(cells[c]) == {"START_RHO"}]
    if f["r_star"] is None and f["side"] == "above" and sr_fits:  # amendment 1
        a = fr["cells"][min(sr_fits, key=lambda c: cells[c].get("START_RHO", 1.0) if c != "REL" else 1.0)]["readings"]["P"]
        hi = f["source_span"][1]
        line = (f"ROW 423 FIT: NO START_RHO IN [0, 1] REACHES THE SOURCE'S POINT -0.059 (START_RHO {min(cells[c].get('START_RHO', 1.0) for c in sr_fits if c != 'REL'):g}: "
                f"rNG {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}]); START_RHO <= "
                f"{hi:.3f} PUTS rNG INSIDE SIMONSMEIER'S CI; FIT 95% {f['fit95'][0]:.3f}, {f['fit95'][1]:.3f} "
                f"({f['fit_out_of_range_share']:.2f} OF REPLICATES BEYOND 0); LEVELS THAT FIT: " + ", ".join(sr_fits))
    elif f["r_star"] is None:
        if f["side"] == "above":
            lo_c = min((c for c in ok_cells if c == "REL" or set(cells[c]) == {"START_RHO"}),
                       key=lambda c: cells[c].get("START_RHO", 1.0) if c != "REL" else 1.0)
            a = fr["cells"][lo_c]["readings"]["P"]
            line = (f"ROW 423 FIT: NO START_RHO IN [0, 1] REACHES SIMONSMEIER'S CI (START_RHO "
                    f"{cells[lo_c].get('START_RHO', 1.0) if lo_c != 'REL' else 1.0:g}: rNG {a['mean']:+.3f} "
                    f"[I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}])")
        else:
            line = "ROW 423 FIT: EVERY START_RHO IN [0, 1] IS BELOW -0.059"
    else:
        sp = ", ".join("<0" if v is None else f"{v:.3f}" for v in f["source_span"])
        line = (f"ROW 423 FIT: START_RHO {f['r_star']:.3f} (FIT 95% {f['fit95'][0]:.3f}, {f['fit95'][1]:.3f}; SEED 95% "
                f"{f['seed95'][0]:.3f}, {f['seed95'][1]:.3f}; SOURCE SPAN {sp}); "
                f"{'MONOTONE' if f['monotone'] else 'NON-MONOTONE'} IN START_RHO; LEVELS THAT FIT: "
                + (", ".join(sr_fits) or "none"))
    riv = [c for c in ok_cells if c in RIVALS]
    rline = ("ROW 423 RIVALS ON rNG: " + (", ".join(c for c in riv if c in fits) or "none") + " FIT; "
             + ", ".join(f"{c} {fr['cells'][c]['place'].split(' ')[0]}" for c in riv if c not in fits))
    # row 420 beside: START_RHO range where T_EF lies inside the widened net interval
    srs = sorted(((1.0 if c == "REL" else cells[c]["START_RHO"]), c) for c in ok_cells
                 if c == "REL" or set(cells[c]) == {"START_RHO"})
    inside = [v for v, c in srs if fr["cells"][c]["row420"]["inside"]]
    r420 = ("ROW 423 ROW 420 FORM (beside): START_RHO " + (", ".join(f"{v:g}" for v in inside) if inside else "none")
            + " (T_EF inside the source net of measurement, reliability .65-.90)")
    return {"fit": f, "line": line, "rivals_line": rline, "row420_line": r420, "sr_fits": sr_fits}


# ------------------------------------------------------------------------------------------------ stage B
def stage1(L, cells, screened):
    bands = M._bands()
    rel16 = M.pat(L, "REL", S16)
    keys = M.guarded_keys(rel16, bands)
    out = {}
    for c in screened:
        x = M.a3_cell(rel16, M.pat(L, c, S4), bands, keys, S4, tau_seeds=S16)
        out[c] = {"verdict": x["verdict"], "excluded": x["verdict"] == "INADMISSIBLE", "a3": x}
    return {"keys": keys, "cells": out}


def b2_cells(L, cells, s1):
    m = L.meta
    fitc = (m.get("fit") or {}).get("name")
    keep = ["REL"]
    if fitc and fitc != "REL":
        if not s1["cells"][fitc]["excluded"]:
            keep.append(fitc)
        else:
            r = m["fit"]["r_star"]
            alt = [c for c in s1["cells"] if c.startswith("SR") and not s1["cells"][c]["excluded"]]
            if alt:
                keep.append(min(alt, key=lambda c: abs(cells[c]["START_RHO"] - r)))
    for c in (m.get("amend1") or {}).get("carry", []):  # amendment 1
        if c not in keep and not s1["cells"][c]["excluded"]:
            keep.append(c)
    keep += [c for c in RIVALS if not s1["cells"][c]["excluded"]]
    return keep


def screened_cells(cells):
    return [c for c in cells if c != "REL"]


def l(s):
    return s.replace("ROW 408 JOINT", "ROW 423")


# ------------------------------------------------------------------------------------------------ driver
def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = setup()
    cells = all_cells(L)
    _patch_M(cells)
    # stage A
    jobs = WJ(L, "OLD414", S20, old=True) + WJ(L, "INERT", (0,))
    for c in STAGE_A:
        jobs += WJ(L, c, S20)
    for c in B408:
        jobs += WJ(L, c, S8)
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again", flush=True)
    fr = fit_read(L, {c: cells[c] for c in STAGE_A})
    print(fr["verdict"], flush=True)
    if not fr["verdict"].endswith("PASS"):
        return print("stage A floor failed: stopping (an amendment decides)", flush=True)
    m = L.meta
    if "refine" not in m:
        fl = fit_lines(L, {c: cells[c] for c in STAGE_A}, fr)["fit"]
        ref = None
        if fl["r_star"] is not None and not any(abs(fl["r_star"] - x) < 1e-9 for x in fl["xs"]):
            xs = fl["xs"]
            for a, b in zip(xs, xs[1:]):
                if a <= fl["r_star"] <= b and b - a > 0.25 - 1e-9:
                    ref = (a + b) / 2
            if ref is not None and any(abs(ref - x) < 1e-9 for x in xs):
                ref = None
        m["refine"] = {"name": sr_name(ref) if ref is not None else None, "value": ref}
        L._save(m)
        L = setup()
        cells = all_cells(L)
        _patch_M(cells)
    if L.meta["refine"]["name"]:
        if not _run(L, WJ(L, L.meta["refine"]["name"], S20), deadline):
            return print("chunk ended; run go again", flush=True)
    m = L.meta
    if "fit" not in m:
        sa = [c for c in cells if c in STAGE_A or c == m["refine"]["name"]]
        fr = fit_read(L, {c: cells[c] for c in sa})
        fl = fit_lines(L, {c: cells[c] for c in sa}, fr)["fit"]
        if fl["r_star"] is None:
            m["fit"] = {"name": None, "value": None, "r_star": None}
        else:
            v = round(round(fl["r_star"] / 0.05) * 0.05, 2)
            m["fit"] = {"name": "REL" if v == 1.0 else sr_name(v), "value": v, "r_star": fl["r_star"]}
        L._save(m)
        L = setup()
        cells = all_cells(L)
        _patch_M(cells)
    m = L.meta
    if m["fit"]["name"] is None and "amend1" not in m:  # amendment 1: the SR levels that fit the CI go to stage B
        sa = [c for c in cells if c in STAGE_A or c == m["refine"]["name"]]
        fr = fit_read(L, {c: cells[c] for c in sa})
        fx = fit_lines(L, {c: cells[c] for c in sa}, fr)
        cand = [c for c in fx["sr_fits"] if c != "REL"]
        cand = sorted(cand, key=lambda c: abs(fr["cells"][c]["readings"]["P"]["mean"] - SIMON[0]))[:2]
        m["amend1"] = {"carry": cand, "side": fx["fit"]["side"], "span": fx["fit"]["source_span"]}
        L._save(m)
    fitc = L.meta["fit"]["name"]
    if fitc and fitc != "REL":
        if not _run(L, WJ(L, fitc, S20), deadline):
            return print("chunk ended; run go again", flush=True)
    print("stage A done; fit cell", fitc, flush=True)
    # stage B1
    scr = screened_cells(cells)
    jobs = M.J(L, "PAT500", "REL", (0,)) + M.J(L, "PAT", "REL", S16) + M.J(L, "PAT", "INERT", (0,))
    for c in scr:
        jobs += M.J(L, "PAT", c, S4)
    if not _run(L, jobs, deadline, portable=True):
        return print("chunk ended; run go again", flush=True)
    s1 = stage1(L, cells, scr)
    keep = b2_cells(L, cells, s1)
    print("stage B1 done; B2 cells:", keep, flush=True)
    # stage B2
    jobs = []
    for c in keep:
        jobs += M.J(L, "PAT", c, S16)
    if not _run(L, jobs, deadline, portable=True):
        return print("chunk ended; run go again", flush=True)
    jobs = []
    for kind in M.SCORE_KINDS:
        for c in keep:
            jobs += M.J(L, kind, c, M.SEEDS_OF[kind])
        jobs += M.J(L, kind, "INERT", (0,))
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again", flush=True)
    print("stage B2 done", flush=True)
    st3 = stage3_cells(L, cells, keep)
    print("stage B3:", st3, flush=True)
    if st3:
        jobs = M.J(L, "PAT", "REL", S31)
        for c in st3:
            jobs += M.J(L, "PAT", c, S31)
        if not _run(L, jobs, deadline, portable=True):
            return print("chunk ended; run go again", flush=True)
    rd = rival_read(L, cells)
    prop = rd["proposal"]
    print("stage B4:", "advice for " + prop if prop not in (None, "REL") else "no advice run", flush=True)
    if prop not in (None, "REL"):
        jobs = M.J(L, "E19", "REL", S31) + M.J(L, "E10", "REL", S31) + M.J(L, "E19", prop, S31) \
            + M.J(L, "E10", prop, S31) + M.J(L, "E19", "INERT", (0,))
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
    print("all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ the rival read
def values(L, cells, keep):
    V, X = M.values(L, keep)
    for c in keep:
        V[c]["SIMON"] = [x["P"] for x in cell_stats(L, c)]
        X[c]["T_EF"] = [x["T_EF"] for x in cell_stats(L, c)]
    return V, X


def targets():
    T = dict(R408.targets())
    T["SIMON"] = SIMON_T
    return T


def stage3_cells(L, cells, keep):
    g = M.guard(L, keep, S16)
    unres = [c for c, x in g["cells"].items() if x["verdict"] == "UNRESOLVED"]
    if not unres:
        return []
    V, _ = values(L, cells, keep)
    T = targets()
    r_un = RS.score({c: [c] for c in keep}, {c: {t: V[c][t] for t in T} for c in keep}, T, n_boot=200, seed=BOOT_SEED)
    return [c for c in unres if r_un["families"][c]["posterior"] >= MATERIAL]


def _p(x):
    return f"{x:.3f}" if x >= 0.001 else "<.001"


def _pq(r, f):
    q = r["families"][f]
    return f"p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, {_p(q['boot_97.5'])}]"


def side_effects(V, keep, T):
    import numpy as np
    out = {}
    for c in keep:
        if c == "REL":
            continue
        rows = {}
        for t, tg in T.items():
            a, b = np.asarray(V["REL"][t], float), np.asarray(V[c][t], float)
            d = b - a
            m = float(d.mean())
            se = float(d.std(ddof=1) / math.sqrt(len(d))) if len(d) > 1 else 0.0
            mv = (abs(m) >= R108.K * se) if se > 0 else (m != 0)
            za = abs((a.mean() - tg.mu) / tg.sigma)
            zb = abs((b.mean() - tg.mu) / tg.sigma)
            rows[t] = {"shift": m, "se": se, "moves": bool(mv), "toward": bool(zb < za)}
        mvd = [t for t, r in rows.items() if r["moves"]]
        line = (f"ROW 423 SIDE EFFECTS {c}: " + ("MOVES " + ", ".join(
            f"{t} {rows[t]['shift']:+.3f} ({'TOWARD' if rows[t]['toward'] else 'AWAY'})" for t in mvd)
            if mvd else "MOVES NO SCORED TARGET"))
        out[c] = {"targets": rows, "line": line}
    return out


def rival_read(L, cells, n_boot=NBOOT):
    import numpy as np
    _patch_M(cells)
    scr = screened_cells(cells)
    s1 = stage1(L, cells, scr)
    keep = b2_cells(L, cells, s1)
    g16 = M.guard(L, keep, S16)
    gd = {c: g16["cells"][c] for c in keep}
    st3 = [c for c in keep if c != "REL" and M.have(L, "PAT", c, S31)] if M.have(L, "PAT", "REL", S31) else []
    g31 = M.guard(L, st3, S31) if st3 else None
    for c in st3:
        gd[c] = g31["cells"][c]
    T = targets()
    V, X = values(L, cells, keep)
    adm, rel_fail = M.admissibility(X, gd, keep)
    ok = [c for c in keep if adm[c]["admissible"]]
    Vs = {c: {t: V[c][t] for t in T} for c in keep}
    r_un = RS.score({c: [c] for c in keep}, Vs, T, n_boot=n_boot, seed=BOOT_SEED)
    r = RS.score({c: [c] for c in ok}, Vs, T, n_boot=n_boot, seed=BOOT_SEED) if ok else None
    se = side_effects(V, keep, T)
    moving = sorted({t for c in se for t, x in se[c]["targets"].items() if x["moves"] and c in keep},
                    key=list(T).index)
    a3 = {}
    for c, x in s1["cells"].items():
        a3[c] = {"stage": "B1", "line": l(M.a3_line(c, x["a3"])).replace("INADMISSIBLE AT", "EXCLUDED AT B1: INADMISSIBLE AT")
                 if x["excluded"] else l(M.a3_line(c, x["a3"])) + " (B1 screen)", "a3": x["a3"]}
    for c in keep:
        if c != "REL":
            a3[c + "@B2"] = {"stage": "B3" if c in st3 else "B2", "line": l(M.a3_line(c, gd[c])), "a3": gd[c]}
    excl1 = [c for c, x in s1["cells"].items() if x["excluded"]]
    carried = [(L.meta.get("fit") or {}).get("name")] + (L.meta.get("amend1") or {}).get("carry", [])
    inad = [f"{c} (EXCLUDED AT B1)" for c in excl1 if c in RIVALS or c in carried]
    inad += [f"{c} ({'; '.join(adm[c]['reasons'])})" for c in keep
             if not adm[c]["admissible"] and gd[c]["verdict"] != "UNRESOLVED"]
    unres = [c for c in keep if gd[c]["verdict"] == "UNRESOLVED"]
    head = "ROW 423 RIVAL TEST: "
    proposal = None
    if not moving:
        line, proposal = head + "NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE)", "REL"
    elif r is None or ok == ["REL"]:
        line, proposal = head + "NO ADMISSIBLE CELL BUT REL; INADMISSIBLE: " + ("; ".join(inad) or "none"), "REL"
    else:
        top = r["top"]
        proposal = top
        q = r["families"][top]
        zz = q["best_cell_z"]
        mine = [t for t in q["best_cell_misses"] if t in moving]
        other = [t for t in q["best_cell_misses"] if t not in moving]
        adequacy = "ADEQUATE" if not mine else "INADEQUATE AT " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in mine)
        if other:
            adequacy += " (MISSES ON TARGETS NOTHING MOVES: " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in other) + ")"
        line = (head + f"{top} ({settings_text(top, cells)}) ({_pq(r, top)}, P(top) {q['p_top']:.2f}); "
                f"{'CLEAR' if r['clear'] else 'LEADING, NOT CLEAR'}; {adequacy}")
        if top != "REL":
            line += "; REL " + (_pq(r, "REL") if "REL" in r["families"] else "INADMISSIBLE")
        if r["drivers_top_vs_runner_up"]:
            drv = sorted(r["drivers_top_vs_runner_up"].items(), key=lambda kv: -abs(kv[1]))[:3]
            line += "; DRIVEN BY " + ", ".join(f"{t} {d:+.2f}" for t, d in drv)
        line += "; RIVALS: " + (", ".join(f"{f} {_pq(r, f)}" for f in r["order"] if f != top) or "none")
        line += "; INADMISSIBLE: " + ("; ".join(inad) or "none")
        line += "; UNRESOLVED: " + (", ".join(unres) or "none")
        line += "; MOVES: " + ", ".join(moving)
    bands = M._bands()
    named = []
    for c in keep:
        bits = []
        for k in M.NAMED:
            mm = float(np.mean(X[c]["named"][k]))
            lo, hi = bands[k]
            bits.append(f"{k} {mm:+.4f} ({'in' if lo <= mm <= hi else 'out'})")
        named.append(f"ROW 423 NAMED (beside): {c} " + " ".join(bits))
    return {"s1": s1, "keep": keep, "g16": g16, "g31": g31, "stage3": st3, "gd": gd, "T": T, "V": V, "X": X,
            "adm": adm, "rel_fail": rel_fail, "ok": ok, "score": r, "score_unconstrained": r_un, "side": se,
            "moving": moving, "line": line, "proposal": proposal, "a3": a3, "named_lines": named, "Vs": Vs}


def rival_floor(L, rd, cells):
    import numpy as np
    sys.path.insert(0, str(REPO / "checks"))
    try:
        import fast_tier as FT
    finally:
        sys.path.remove(str(REPO / "checks"))
    res, ok = {}, {}
    g0 = {}
    for kind in ("PAT",) + M.SCORE_KINDS:
        g0[kind] = M.recs(L, kind, "INERT", (0,))[0]["digest"] == M.recs(L, kind, "REL", (0,))[0]["digest"]
    res["G0"], ok["G0"] = g0, all(g0.values())
    ref = json.loads((REPO / "checks" / "reference" / "release-base-n500-seed0.json").read_text())
    new = L.load(PAT_R5OFF_RO, "edit", "TR5OFF", (0,), strict=True)[0]["stats"]["out"]  # amendment 2
    FT.NEAR.clear()
    diffs = FT.same({k: v for k, v in new.items() if k not in FT.IGNORED},
                    {k: v for k, v in ref.items() if k not in FT.IGNORED})
    base_ok = json.loads((REPO / "checks" / "reference" / "base.json").read_text())["digest"] == FT.read_digest()
    res["G1"] = {"differences": diffs[:20], "n_differences": len(diffs), "reference_base_is_read_digest": base_ok,
                 "registered_G1_REL_with_R5_on": "not comparable since D0027 (amendment 2)"}
    ok["G1"] = not diffs and base_ok
    X, V = rd["X"], rd["V"]
    g2 = {}
    devs = [(r["stats"]["acc"]["ka_max_dev"], r["stats"]["acc"]["ka_n"]) for c in rd["keep"] for r in X[c]["we"]]
    hrel = R408._ms(V["REL"]["HALFORD"])[0]
    g2["a"] = {"max_dev": max(d for d, _ in devs), "min_n": min(n for _, n in devs), "rel_prod": hrel}
    g2["a_pass"] = g2["a"]["max_dev"] <= 1e-6 and g2["a"]["min_n"] > 0 and 0 < hrel < R408.CURRENT["GAMMA_R"]
    pk = [(r["stats"]["gap"]["pk_at_next_is_pk0"], r["stats"]["gap"]["n_uncensored"]) for c in rd["keep"]
          for r in X[c]["we"]]
    g2["b_pass"] = all(a for a, _ in pk) and min(n for _, n in pk) > 0
    wb = X["REL"]["wb"]
    pl = {k: float(np.mean([r["stats"]["b4"]["plants"][k] for r in wb])) for k in ("+0.30", "-0.30", "+0.27", "+0.00")}
    der = float(np.mean([r["stats"]["b4"]["r_deranged"] for r in wb]))
    g2["c"] = {"plants": pl, "deranged": der}
    g2["c_pass"] = all(abs(m - float(k)) <= 0.03 for k, m in pl.items()) and abs(der) <= 0.02
    wc = R408.world_constants(L)
    src = (L.dir / "edit" / (WMREL + "/world.py")).read_text()
    import ast
    dflt = {}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ("START_RHO", "LESSON_PREP"):
            dflt[node.targets[0].id] = ast.literal_eval(node.value)
    g2["d"] = {"world": {k: wc.get(k) for k in CURRENT3}, "switches": dflt}
    g2["d_pass"] = all(abs(wc[k] - v) < 1e-12 for k, v in CURRENT3.items()) and dflt == {"START_RHO": 1.0,
                                                                                         "LESSON_PREP": 1.0}
    res["G2"], ok["G2"] = g2, g2["a_pass"] and g2["b_pass"] and g2["c_pass"] and g2["d_pass"]
    T = rd["T"]
    vals = {c: rd["Vs"][c] for c in rd["ok"]}
    vals.update(RS.plant_family(vals, T, "REL"))
    r5 = RS.score({**{c: [c] for c in rd["ok"]}, "PLANT": ["PLANT"]}, vals, T, n_boot=500, seed=BOOT_SEED)
    res["G3"] = {"top": r5["top"], "posterior": r5["families"]["PLANT"]["posterior"],
                 "p_top": r5["families"]["PLANT"]["p_top"]}
    ok["G3"] = r5["top"] == "PLANT" and res["G3"]["posterior"] >= 0.5 and res["G3"]["p_top"] >= 0.8
    Vr = V["REL"]
    rs = {t: 3 * R408._ms(Vr[t])[1] for t in ("B1", "B6_novice", "SA1", "HALFORD", "SCHW")}
    rs["P13_se"] = R408._ms(Vr["P13"])[1]
    res["G4"] = rs
    ok["G4"] = all(rs[t] <= 0.15 for t in ("B1", "B6_novice", "SA1")) and rs["HALFORD"] <= 0.05 \
        and rs["SCHW"] <= 0.03 and rs["P13_se"] <= 0.03
    res["ok"] = ok
    res["verdict"] = "ROW 423 RIVAL FLOOR: PASS" if all(ok.values()) else \
        "ROW 423 RIVAL FLOOR: FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


def sensitivities(rd, fr):
    out = {}
    ok, Vs, T = rd["ok"], rd["Vs"], rd["T"]

    def top(r):
        return None if r is None else {"top": r["top"], "p": r["families"][r["top"]]["posterior"],
                                       "order": {f: r["families"][f]["posterior"] for f in r["order"]}}
    if not ok:
        return out
    T1 = dict(R408.targets(widen=False))
    T1["SIMON"] = SIMON_T
    out["S1_no_widening"] = top(RS.score({c: [c] for c in ok}, {c: {t: rd["V"][c][t] for t in T1} for c in ok}, T1,
                                         n_boot=500, seed=BOOT_SEED))
    T2 = {t: v for t, v in T.items() if t != "SIMON"}
    out["S2_without_SIMON"] = top(RS.score({c: [c] for c in ok}, {c: {t: Vs[c][t] for t in T2} for c in ok}, T2,
                                           n_boot=500, seed=BOOT_SEED))
    # S3: SIMON in row 420's second form, a per-cell target is not a common target, so T_EF is centred on each cell's
    # own net interval: value T_EF - net centre, target 0 with sigma a quarter of the net width
    T3 = {t: v for t, v in T.items() if t != "SIMON"}
    V3 = {}
    sig = []
    for c in ok:
        r4 = fr["cells"][c]["row420"]
        cen = (r4["net_lo"] + r4["net_hi"]) / 2
        sig.append((r4["net_hi"] - r4["net_lo"]) / 4)
        V3[c] = {**{t: Vs[c][t] for t in T3}, "SIMON420": [x - cen for x in rd["X"][c]["T_EF"]]}
    T3["SIMON420"] = RS.Target(0.0, max(sig), "row 420's second form: T_EF against the cell's net interval, +-2 sigma")
    out["S3_row420_form"] = top(RS.score({c: [c] for c in ok}, V3, T3, n_boot=500, seed=BOOT_SEED))
    ok7 = [c for c in rd["keep"] if rd["adm"][c]["admissible"] or rd["adm"][c]["unresolved_only"]]
    out["S7_unresolved_admitted"] = top(RS.score({c: [c] for c in ok7}, {c: Vs[c] for c in ok7}, T, n_boot=500,
                                                 seed=BOOT_SEED))
    return out


CAVEAT = ("development evidence on spent seeds; row 414's instrument (the model's test of one component stands for the "
          "source's tests; reliability .80 justified from the source, not printed in it); the model's studies are "
          "homogeneous, so the source's I2 is not reproduced; row 408's caveats on targets, mappings and the guard (a "
          "convention, one REL seed SD); a switch at an off value proposes no value; nothing is adopted: a default "
          "changes only by David's decision, in the final calibration pass")


def report():
    L = lab()
    cells = all_cells(L)
    _patch_M(cells)
    m = L.meta
    sa = [c for c in cells if c in STAGE_A or c in ((m.get("refine") or {}).get("name"), (m.get("fit") or {}).get("name"))]
    out = {"design": "diag/row423_start_rho.py docstring (pre-registration)",
           "label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a value for David, nothing adopted, no default changed",
           "commit": "the pre-registration commit (the lab's metadata; not printed: the name check refuses hashes)",
           "base": {"set": REL, "harness": HARNESS}, "cells": cells,
           "refine": m.get("refine"), "fit_cell": m.get("fit"), "caveat": CAVEAT}
    fr = fit_read(L, {c: cells[c] for c in sa})
    out["fit_floor"] = {k: v for k, v in fr.items() if k not in ("cells", "lines")}
    print(fr["verdict"], flush=True)
    if not fr["verdict"].endswith("PASS"):
        return _write(out)
    out["cells_read"] = fr["cells"]
    fl = fit_lines(L, {c: cells[c] for c in sa}, fr)
    out["fit"] = fl
    b408 = {}
    for c in B408:
        x = [seed_stats(r) for r in wrecs(L, c, S8)]
        b408[c] = {"P": agg([y["P"] for y in x]), "D2": agg([y["D2_r_theta0_L"] for y in x])}
    rel8 = [y for y in cell_stats(L, "REL") if y["seed"] in S8]
    sr5 = [y for y in cell_stats(L, "SR0p5") if y["seed"] in S8] if "SR0p5" in cells else []
    b408["REL_on_S8"] = agg([y["P"] for y in rel8])
    if sr5:
        b408["SR0p5_on_S8"] = agg([y["P"] for y in sr5])
        b408["shift_SR0p5_base"] = b408["SR0p5_on_S8"]["mean"] - b408["REL_on_S8"]["mean"]
        b408["shift_SR0p5_b408"] = b408["B408_SR0p5"]["P"]["mean"] - b408["B408_SR1"]["P"]["mean"]
    out["b408_beside"] = b408
    for c in sa:
        print(fr["cells"][c]["line"], flush=True)
    for x in (fl["line"], fl["rivals_line"], fl["row420_line"]):
        print(x, flush=True)
    have_b = M.have(L, "PAT", "REL", S16) and all(M.have(L, k, "REL", M.SEEDS_OF[k]) for k in M.SCORE_KINDS)
    if not have_b:
        out["rival"] = {"line": "ROW 423 RIVAL TEST: NOT YET RUN"}
        return _write(out)
    rd = rival_read(L, cells)
    rf = rival_floor(L, rd, cells)
    out["rival_floor"] = rf
    print(rf["verdict"], flush=True)
    if rf["verdict"].endswith("PASS"):
        r, r_un, T = rd["score"], rd["score_unconstrained"], rd["T"]
        tab = {}
        for c in rd["keep"]:
            e = {"settings": settings_text(c, cells), "admissible": rd["adm"][c]["admissible"],
                 "reasons": rd["adm"][c]["reasons"], "posterior_unconstrained": r_un["families"][c]["posterior"],
                 "z": r_un["cell_z"][c], "misses": [t for t in T if abs(r_un["cell_z"][c][t]) > 2],
                 "means": {t: R408._ms(rd["V"][c][t])[0] for t in T}}
            if r is not None and c in r["families"]:
                q = r["families"][c]
                e.update({k: q[k] for k in ("posterior", "boot_2.5", "boot_97.5", "p_top")})
            tab[c] = e
        out["rival"] = {"line": rd["line"], "proposal": rd["proposal"], "table": tab, "a3": {k: v["line"] for k, v in
                                                                                             rd["a3"].items()},
                        "a3_detail": {k: v["a3"] for k, v in rd["a3"].items()},
                        "side_effects": {c: v for c, v in rd["side"].items()}, "named_lines": rd["named_lines"],
                        "kept": rd["keep"], "stage3": rd["stage3"], "admissibility": rd["adm"],
                        "score": {k: (r or {}).get(k) for k in ("order", "top", "runner_up", "clear", "adequate",
                                                                "drivers_top_vs_runner_up", "leave_one_out")},
                        "sensitivity": sensitivities(rd, fr)}
        print(rd["line"], flush=True)
        for v in rd["a3"].values():
            print(v["line"], flush=True)
        for v in rd["side"].values():
            print(v["line"], flush=True)
        prop = rd["proposal"]
        f = fl["fit"]
        rs = f"{f['r_star']:.3f}" if f["r_star"] is not None else "NONE IN [0, 1]"
        if f["r_star"] is None and m.get("amend1", {}).get("carry"):  # amendment 1
            rs = f"0 (THE BOUNDARY; START_RHO <= {f['source_span'][1]:.3f} FITS THE CI)"
        if prop in (None, "REL"):
            verdict_bit = "THE RIVAL TEST KEEPS THE RELEASE BASE"
        elif prop.startswith("SR"):
            verdict_bit = ("THE START_RHO FORM LEADS THE RIVAL TEST, " + ("CLEAR" if r["clear"] else "NOT CLEAR")
                           + f", AT {cells[prop]['START_RHO']:g}")
        else:
            verdict_bit = f"THE RIVAL TEST LEADS WITH {prop} ({settings_text(prop, cells)}), NOT START_RHO"
        out["for_david"] = f"ROW 423 FOR DAVID: START_RHO {rs} ({verdict_bit}); NOTHING ADOPTED"
        print(out["for_david"], flush=True)
        if prop in (None, "REL"):
            out["advice"] = {"line": "ROW 423 ADVICE: NOT RUN (THE PROPOSAL IS THE CURRENT BASE)"}
        elif M.have(L, "E19", prop, S31) and M.have(L, "E10", prop, S31):
            af = M.advice_floor(L, prop)
            out["advice_floor"] = af
            print(l(af["verdict"]), flush=True)
            if all(af["ok"].values()):
                a = M.advice(L, prop)
                out["advice"] = {"line": l(a["line"]).replace("COMBINATION ", ""), "verdict": l(a["spec"]["verdict"]),
                                 "E10_line": l(a["spec"]["E10_line"]).replace("COMBINATION ", ""), "REL": a["REL"]}
                for k in ("verdict", "E10_line", "line"):
                    print(out["advice"][k], flush=True)
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(R414._slim(out), indent=1, default=float) + "\n")
    md = ["# Row 423: START_RHO fitted against Simonsmeier et al. (2022), with rivals", "",
          f"Clone frozen at {out['commit']}. {out['label']}.", "", "## Fit floor", "",
          out["fit_floor"]["verdict"], "", "```", json.dumps(out["fit_floor"]["ok"]), "```", ""]
    if "fit" in out:
        md += ["## rNG per cell (configuration P)", ""] + [f"- {v['line']}" for v in out["cells_read"].values()] + [""]
        md += ["## The fit", "", out["fit"]["line"], "", out["fit"]["rivals_line"], "", out["fit"]["row420_line"], ""]
        md += ["B408 beside: " + json.dumps({k: (v["P"]["mean"] if isinstance(v, dict) and "P" in v else v)
                                             for k, v in out["b408_beside"].items()}, default=float), ""]
    if "rival_floor" in out:
        md += ["## Rival floor", "", out["rival_floor"]["verdict"], "", "```", json.dumps(out["rival_floor"]["ok"]), "```",
               ""]
    if "rival" in out:
        md += ["## Rival test", "", out["rival"]["line"], ""]
        if "a3" in out["rival"]:
            md += ["## Guard", ""] + [f"- {x}" for x in out["rival"]["a3"].values()] + [""]
            md += ["## Side effects", ""] + [f"- {x['line']}" for x in out["rival"]["side_effects"].values()] + [""]
            md += [f"- {x}" for x in out["rival"]["named_lines"]] + [""]
            md += ["Sensitivities: " + json.dumps(out["rival"]["sensitivity"], default=float), ""]
    if "for_david" in out:
        md += ["## For David", "", out["for_david"], ""]
    if "advice" in out:
        md += ["## Advice", ""] + [out["advice"].get(k) for k in ("verdict", "E10_line", "line") if out["advice"].get(k)]
        md += [""]
    md += ["Caveat: " + out["caveat"], ""]
    (OUT / "report.md").write_text("\n".join(md))
    print("written", OUT, flush=True)
    return out


def timing():
    import numpy as np
    L = lab()
    cells = all_cells(L)
    out = {}
    ros = [("W423", W423_RO, "T"), ("W423-old", W423_OLD_RO, "T")] + [(k, ro, "T" if k in M.WORLD_SIDE else "")
                                                                       for k, ro in M.RO.items()]
    for kind, ro, pre in ros:
        for c in list(cells) + ["INERT", "OLD414"] + list(B408):
            rs = L.load(ro, "edit", pre + c, sorted(set(S31) | set(range(21))))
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


def g1(hours=1):
    """Amendment 2: the G1 job."""
    L = setup()
    os.environ["R408RS_WORKERS"] = "1"
    M._run(L, [L.job(PAT_R5OFF_RO, "edit", "TR5OFF", 0, pythonpath=PYPATH)], time.time() + float(hours) * 3600,
           portable=True)


if __name__ == "__main__":
    {"g1": g1, "setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 24), "report": report,
     "timing": timing}[sys.argv[1]]()
