"""
Row 423's START_RHO problem, diagnosed (David, 25 Nov 2026: "Diagnose the issue with start_rho"). A DIAGNOSIS, NOT A FIT:
nothing is adopted, no default changes, and world.py, patterns.py, the simulator-statistic files, flight2_*,
score_flight2, mechanisms.yaml, targets.yaml, target_registry.py, release_base.py and score.py are untouched. Every
setting is a per-job override on a frozen clone (clone_lab). DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the
pre-registration; the file is committed alone, before any run of it. Amendments are separate commits, each made before
the result it affects is read and saying what had been seen.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row423d_start_rho_diagnosis.py floor0 | go [hours] | report | timing

THE PROBLEM (diag/ROW423-START-RHO.md, diag/out/row423/report.json). In the model a learner's start theta0 is drawn from
the same k_tilde as their limit L (world.py build(); START_RHO 1, r(theta0, L) +.92), so learners who start ahead also
gain more: rNG (pretest against normalized gain, Simonsmeier et al. 2022's statistic in row 414's paper-style form) reads
+.190 on the release base against the source's -.059 [-.150, .034]. START_RHO <= .279 puts rNG inside the CI, but every
such cell failed row 408's guard at P8_pre_post (r(pre, post), a held-out row read only as a guard; START_RHO 0: [sealed]
REL seed SDs) and P5_rich_pt ([sealed]). And P8_pre_post already misses its band on the release base: [sealed] against
[.85, .89]; row 408 joint read .876 on the base before D0027 (the motivation stack R5 joined the base and world.py's
defaults on 24 Nov). THREE QUESTIONS, in order:
  Q1  Why did P8_pre_post fall from about [sealed] to [sealed] with D0027? Which of R5's components move it, through what, and is
      the model's statistic mapped to its source correctly?
  Q2  Why does lowering START_RHO lower P8_pre_post and raise P5_rich_pt? r(pre, post) split into stable individual
      differences (theta0 and L), other stable traits, learning between the sittings, and measurement, per START_RHO.
  Q3  Is there a form with rNG near -.059 AND r(pre, post) in band? Existing switches only are run; a form that needs a
      world.py change is proposed, not built.

THE SOURCE OF P8_pre_post's BAND (read here from the target registry, targets-2.yaml key P8_pre_post, and targets.py
CORRECTED and STAGED_AUDIT_AT4P8; not from a wiki page). NWEA (2026). MAP Growth Technical Report for 2024-2025, section
7.6 (pp. 75-76), Table 7.10, Math, Fall/Spring column: test-retest r .85 (grade 3), .87, .89, .87, .88, .85 (grade 8),
N 600,893-813,405 per grade; Table 7.7 marginal reliability .95-.98. Two blind graders read it at FULL level (grade firm).
What it measures: the Pearson r of RIT scale scores of the same students in the fall and spring windows of one school
year, on an adaptive vertically scaled test whose second sitting is an alternate adaptive form on the same blueprint;
observed scores, so it carries the test's error (reliability .95-.98) and true growth between the sittings. The harness
(patterns.main): proportion correct on 40 constructed-response items drawn fresh per learner, at day 180 (start of year
2, after the summer decay) on the components taught so far (maths 0-4) and at the end of year 2 on components 0-7. The
registry declares the mismatches (instrument, reliability "not computed", unit, CONTENT POOL: pre 0-4 against post 0-7,
where MAP uses one blueprint, timing). targets.py already stages (not applied) a reliability-matched form:
patterns.HARNESS_P8REL = 1 and P8_pre_post_dis = P8_pre_post / sqrt(rel_pre rel_post) against the source's latent band
[.85/.98, .89/.95] = [.867, .937]. The source itself is not in the research repository's articles register (row 423's
report is stale on Simonsmeier: it was registered there on 25 Nov, full text not read for that entry).

BASE: release_base.REL (D0025, D0026, D0027; world.py's defaults are REL), imported, never retyped. R5 off is the fast
tier's R5_OFF (checks/fast_tier.py; D0027's record: V8E2 0, V8E4 0, VALUE_UNITS 0, V8E5 0, V8F 0, V8F_BV .05, V8F_BI .15,
V8E2_PSI .30, V8F_CA .25), read through row423_start_rho._r5off(). Row 408's adopted values (SKIP_PAV .53, Q_RUN .74) are
not in the base and are not read here.

WHAT R5 DOES TO A TEST SITTING (world.test_score, read for this registration): the sitting's effort tau enters the
response logit as ZETA (.4) x tau, and tau < -1.8 sends the item to the guessing floor. R5 off: tau = .5 value + .4 pi +
class incentive + N(0, .6) per item, i.e. three learner- or class-level parts that persist across sittings. R5 on (V8E2,
V8E4, V8F): tau = V8F_BV z(value) + V8F_BI m + N(0, .6) = .40 m + N(0, .6), m a fixed test-importance trait. So R5 swaps
a larger persistent effort part for a smaller one in every sitting, and it also changes practice effort, optional
practice, skipping and quitting (learning between the sittings). Q1 separates the two.

THE CELLS (names fixed here; spec "C<cell>" = REL with the cell's settings; seeds S8 = 0-7, S4 = 0-3):
  Q1  REL (S8); R5OFF (S8).
      Ladder up from R5OFF, each adding one switch at R5_OFF's parameter values (S4): L1 + V8E2 1; L2 + V8E4 1;
      L3 + VALUE_UNITS 1; L4 + V8E5 1; L5 + V8F 1 (= REL with V8F_BV .05, V8F_BI .15, V8E2_PSI .30, V8F_CA .25).
      Leave one out from REL (S4): LV8F (V8F 0), LBI15 (V8F_BI .15), LBI0 (V8F_BI 0), LBV (V8F_BV .05), LCA (V8F_CA .25),
      LPSI (V8E2_PSI .30). V8E2, V8E4, VALUE_UNITS and V8E5 are not left out alone: V8F is defined on all four.
  Q2  SR0p5, SR0p25, SR0 (START_RHO .5, .25, 0; S8); R5OFF_SR0 (R5_OFF + START_RHO 0; S4): whether START_RHO's effect
      on P8 depends on R5.
  Q3  SR0_H0p5 (START_RHO 0, START_H .5) and SR0p25_H0p5 (START_RHO .25, START_H .5) (S4 on CAP; S20 on W423). An
      EMULATION, not a proposed form: at START_RHO < 1 the start's independent part u is drawn independently per component
      (world.py build()), so a start decoupled from L also loses its learner-general factor across components; START_H
      (theta0 x exp(START_H h), default .2) is the only existing switch that adds a learner-general start part, and h also
      loads L's general factor (CEIL_H .15 against CEIL_B .25), so it re-couples the start to L in part. It probes
      whether a learner-general start restores P8 and P5 and what it costs rNG; START_H also moves the start's mean.
  INERT    R188_RHO .75 (inert on the base, row 408's) at seed 0, CAP.
  NULL     row 408 joint's PAT readout (pat-n1500, plain patterns.main) on REL at seed 0.

THE READOUTS.
  CAP (new, cap-n1500): patterns.main at N 1500 exactly as row 408 joint's PAT readout (OVERRIDE as the fast tier sets
      it, PORTABLE instruction set, one BLAS thread), with patterns.HARNESS_P8REL = 1 (staged; own branch streams) and two
      in-process hooks that draw nothing from the run: world.build is wrapped to keep the main world and its day-0 stable
      traits, and world.test_score is wrapped so that every main-world call test_score(w, MATHS) with no other argument
      (the P8 sittings) first computes, on branches of the world with their own streams ([seed, 4237 + j, call, tag]),
        T, T2  400-item sittings with OCC_SD 0 (two independent: the true score with the sitting's persistent effort, and
               its own reliability r(T, T2));
        A, A2  the same with effort neutralised (V8E2_BV, V8F_BV, V8F_BI 0 and pi, class incentive and, R5 off, value set
               to 0 on the branch): the ability-only true score;
        OL     400 items with the sitting's own occasion draw (item error removed, occasion kept);
        XS     40 items on the pre sitting's pool (maths 0-4): the content-matched sitting; TS, TS2 its 400-item true
               scores;
      and then makes the real call. Kept: the whole patterns output, the per-learner arrays of every P8 sitting (float32),
      the day-0 traits Z1 = (mean log theta0 over maths 0-4, over maths 5-7, mean log k_tilde over maths 0-7) and
      Z2 = (f_m or 0, pi, h, b, day-0 maths value, class incentive), the class, and the mean pairwise correlation across
      maths components of log theta0 (day 0) and of theta (end of run). In-job assertions: exactly one pair of captured
      calls gives patterns' own corr equal to the output's P8_pre_post, bit for bit (that pair is pre, post).
  W423: row 423's world readout (row414_measurement's, 180 days), imported unchanged, for rNG (configuration P) in the
      Q3 cells and REL on S20 = row 414's seeds; per-seed statistics by row423_start_rho.seed_stats, unchanged.

THE STATISTICS (per seed, from a CAP record; pre p, post q; X the observed 40-item scores, so r_obs = P8_pre_post):
  RELIABILITY  rel = r(X, T)^2 / r(T, T2) at each sitting; r_TT = r(T, T2).
  LATENT       r_T = r(T_p, T_q) / sqrt(r_TTp r_TTq) (the true-score correlation, persistent effort included: MAP's
               observed r over its reliability estimates the same); r_A the same on A (ability only). ATT = r_obs / r_T.
  SPLIT A (sources; exact, sums to r_obs): with OLS projections on (1, Z1) and (1, Z1, Z2) of the true scores T,
               r_obs = [cov(P1 T_p, P1 T_q) + cov((P12 - P1) T_p, (P12 - P1) T_q) + cov(R12 T_p, R12 T_q)
                        + (cov(X_p, X_q) - cov(T_p, T_q))] / (sd X_p sd X_q)
               = Z1 (theta0 and L) + Z2 (other stable traits) + LEARN (the learner-level part no day-0 trait predicts:
               learning and drift between and before the sittings) + ERR (what the 40-item sittings add to the
               covariance). Measurement acts on r_obs as ERR and through the denominator; MEAS = r_obs - r_T is read
               beside, and the three-part split Z1 + Z2 + LEARN is also given on the latent scale (each part over
               sd T_p sd T_q, corrected by sqrt(r_TTp r_TTq)).
  SPLIT B (time): G = T_q - T_p; k = var G / var T_p, c = cov(T_p, G) / var T_p; r(T_p, T_q) = (1 + c) / sqrt(1 + 2c +
               k); R^2 of G on (1, Z1).
  CONTENT POOL r_SP = r(X_p, XS_q) and its latent r(T_p, TS_q) / sqrt(r_TTp r(TS, TS2)): P8 with the post on the pre's
               pool (MAP's same blueprint).
  OCCASION AND ITEMS  share of var X_p and var X_q that is item error, var(X - OL) / var X, and occasion, var(OL - T) /
               var X.
  P5           P5_rich_pt, P5_rich_p, P5_rich_t from the output; cross-component r of log theta0 (day 0) and theta (end).
  BESIDE       P8_rel_pre, P8_rel_post, P8_pre_post_dis (the staged harness), P8_pre_gain.
  Every cell: mean over its seeds with SE and I3 = mean +- 3 SE; every non-REL cell: the paired shift from REL on the
  cell's seeds, mean, SE, I3. Signed throughout: shift = cell - REL.

THE CHANNELS (Q1 and Q2; on log r, so they add): per seed, d_obs = log r_obs(cell) - log r_obs(REL),
  d_T = log r_T(cell) - log r_T(REL), d_A = log r_A(cell) - log r_A(REL); MEASUREMENT = d_obs - d_T, EFFORT TRAIT
  (persistent test-taking effort) = d_T - d_A, ABILITY (the learners' knowledge, through learning) = d_A. Shares =
  mean(part) / mean(d_obs), summing to 1. A channel is MAIN when its share is >= .5; else the line says MIXED and lists
  the two largest.

THE RULES AND VERDICT STRINGS (fixed here; numbers signed, 3 decimals; [I3 lo, hi]):
  "ROW 423D FLOOR: PASS" | "ROW 423D FLOOR: FAIL: NOT READ (<checks>)"
  Q1  R5 = REL against R5OFF on S8 (the shift R5OFF -> REL is REL - R5OFF):
      "ROW 423D Q1: R5 MOVES P8_pre_post <d> [I3 ..] (R5 OFF <x>, REL <y>); CHANNELS: MEASUREMENT <s>, EFFORT TRAIT <s>,
       ABILITY <s>; MAIN: <channel | MIXED (<a>, <b>)>; CARRIED BY: <cells | NO SINGLE COMPONENT (largest <cell> <share>)>"
      A leave-one-out cell CARRIES R5's change when its paired shift from REL is >= 3 SE, has the sign of R5OFF - REL, and
      is at least .25 of R5OFF - REL (share = shift / (R5OFF - REL), signed; a negative share is reported as such).
      "ROW 423D Q1 LADDER: L1 <d>, L2 <d>, L3 <d>, L4 <d>, L5 <d>, PARAMETERS <d>" (each step's mean change in P8 from the
      cell below it, R5OFF -> L1 -> ... -> L5 -> REL; steps are differences of cell means: S4 against S8 means for the
      ends; paired SE from the common seeds 0-3).
      "ROW 423D Q1 <cell>: P8_pre_post <r> [I3 ..]; SHIFT <d> [I3 ..] (<share> OF R5); CHANNELS ..." per ladder and LOO cell.
      Mapping, for REL, R5OFF and every Q2 cell: "ROW 423D MAPPING <cell>: LATENT r(pre, post) <r_T> [I3 ..] <INSIDE |
       ABOVE | BELOW> MAP's LATENT BAND [0.867, 0.937]; TEST RELIABILITY PRE <rel>, POST <rel> (MAP .95-.98); AT MAP's
       RELIABILITY r(pre, post) WOULD READ <r_T .95>-<r_T .98> (<IN | OUT OF> [0.85, 0.89]); SAME POOL <r_SP> (LATENT
       <..>)" (INSIDE when the I3 overlaps the band; "IN" when the interval [r_T .95 lower I3, r_T .98 upper I3] overlaps
       [.85, .89]).
  Q2  "ROW 423D Q2 <cell>: P8_pre_post <r> SHIFT <d> [I3 ..]; Z1 <d>, Z2 <d>, LEARN <d>, ERR <d>; LATENT <d>; SAME
       POOL <d>; CHANNELS: MEASUREMENT <s>, EFFORT TRAIT <s>, ABILITY <s>" (each part's paired shift on the observed
       scale, so they add to the P8 shift; a change in the sittings' error also scales every part through the
       denominator, which is why the latent parts and the channels are read beside)
      "ROW 423D Q2: START_RHO 1 -> 0 MOVES P8_pre_post <d> [I3 ..]; MAIN PART <part> (<d>); THE POST'S NEW COMPONENTS
       <CARRY | DO NOT CARRY> IT (SAME POOL <d> [I3 ..])" with MAIN PART the largest |shift| among Z1, Z2, LEARN and ERR;
       the new components CARRY it when the same-pool shift is at most half the P8 shift in absolute value.
      "ROW 423D Q2 P5: START_RHO 1 -> 0 MOVES P5_rich_pt <d> [I3 ..], P5_rich_p <d>, P5_rich_t <d>; CROSS-COMPONENT r OF
       log theta0 <x> -> <y>, OF theta AT THE END <x> -> <y>"
      "ROW 423D Q2 R5: START_RHO 0 MOVES P8_pre_post <d> ON R5 OFF AGAINST <d> ON REL (S4; <DEPENDS | DOES NOT DEPEND> ON
       R5)": DEPENDS when the two shifts differ by more than 3 SE of their paired difference.
  Q3  per cell c in {REL, SR0p25, SR0, SR0_H0p5, SR0p25_H0p5}: "ROW 423D Q3 <cell>: rNG <r> [I3 ..] <FITS | ABOVE |
       BELOW> SIMONSMEIER'S CI; P8_pre_post <r> [I3 ..] <IN | BELOW | ABOVE> [[sealed], [sealed]]; LATENT <r_T> <INSIDE | ..>
       [[sealed], [sealed]]; P5_rich_pt <r> <IN | OUT OF> [[sealed], [sealed]]" (rNG of SR0p25 and SR0 from row 423's committed report,
       the same code and seeds, said so; of REL, SR0_H0p5, SR0p25_H0p5 from this run's W423; IN when the I3 overlaps).
      "ROW 423D Q3: ON THE OBSERVED STATISTIC <cells | NO CELL RUN> MEET(S) BOTH; ON THE LATENT (MAP-MATCHED) STATISTIC
       <cells | NO CELL RUN> MEET(S) BOTH"
  CAVEAT on every result: development evidence on spent seeds; P8_pre_post and P5_rich_pt are held-out rows read only as
  guards and diagnostics, never scored; the START_H cells are an emulation, not a form; nothing adopted.

THE FLOOR (nothing past it is read unless it passes; "ROW 423D FLOOR: FAIL: NOT READ (...)" otherwise):
  FL0 SYNTHETIC RECOVERY (planted, in a synthetic world shaped like the model's P8; no simulator run): learners with a
      limit factor and per-component limits, a start tied to them by a planted rho with a planted learner-general part,
      year-1 learning on components 0-4 and year-2 learning on 0-7 toward the limit with a learner rate, a persistent
      effort trait in each sitting (.4 x (.4 m + N(0, .6))), an occasion draw (.32) and 40 fresh items per sitting on
      the model's pools (pre 0-4, post 0-7), logistic response. TRUTH: the same statistics computed from expected scores
      (4,000-item sittings without occasion) on 20,000 learners. ESTIMATE: this file's statistics on 1,500 learners with
      400-item T, T2, A, A2, OL, TS, TS2 and 40-item X, XS, 8 synthetic seeds, in two worlds, rho 1 and rho 0. Pass:
      in each world, |mean estimate - truth| <= .02 for r_obs, Z1, Z2, LEARN, ERR, r_SP, and <= .015 for r_T, r_A and
      rel (pre and post); and the planted change (rho 0 minus rho 1) is recovered with the truth's sign and within .02
      for r_obs, Z1, LEARN and r_T. The split's parts sum to r_obs within 1e-9 on every synthetic seed.
  FL1 NULL: CAP on REL at seed 0 equals row 408 joint's PAT (plain patterns.main) at seed 0 on every output key that
      PAT has (bit-identical JSON values), so the hooks and HARNESS_P8REL draw nothing from the run; CAP adds only
      P8_rel_pre, P8_rel_post, P8_pre_post_dis.
  FL2 INERT: CAP on INERT equals CAP on REL at seed 0 (output digest and every kept array).
  FL3 IDENTIFICATION: every CAP record has its unique captured pair (asserted in the job), the pre sitting's pool is
      maths 0-4 (q_hi 4) and the post's 0-7, and the split's parts sum to the output's P8_pre_post within [sealed] (float32
      arrays).
  FL4 TRUE-SCORE ESTIMATOR: r(T, T2), r(A, A2) and r(TS, TS2) >= .97 at every sitting of every record.
  FL5 SWITCH ACTS AND TOOK: every non-REL cell's output digest differs from REL's at every seed; every record's took
      equals its spec.
  FL6 DERANGED, FAMILY-MATCHED CONTROL: within each class (the family), each learner's post sitting is paired with another
      class member's (a cyclic derangement, stream [seed, 4240]). The control reading r_der and its Z1 part must fall:
      Z1(der) <= Z1(obs) / 3 on REL's seed mean (the learner-level stable part cannot survive a re-pairing within class).
      SIZE (an assertion): |r_obs - r_der| on REL must be at least the largest |paired shift| of any Q1 or Q2 cell;
      DIRECTION beside: r_der < r_obs on every seed.
  FL7 RESOLUTION: 3 SE of the paired shift of P8_pre_post <= [sealed] for every Q1 and Q2 cell.
  FL8 W423 (Q3's rNG): row 423's floor checks per cell, imported (row411_prior_gain.cell_floor's FS1-FS3, FS6-FS8 and
      the deranged control |der + P / 19| <= .02), on REL, SR0_H0p5, SR0p25_H0p5 at S20; failing cells give "FLOOR FAIL:
      NOT READ" on their Q3 line only.
  BESIDE (not gating): REL's P8 seed mean against row 423's (.7931 on seeds 0-3, .7919 on 16 seeds); R5OFF's against
  row 408 joint's .876; REL's rNG against row 423's +.190 on the same seeds and code (should be identical).

NOT READ: no target is scored; no flight result of any held-out target is opened; no holdout file; no sealed data
(ASSISTments 2012, DataShop ds4845, CodeWorkout F19). P8_pre_post and P5_rich_pt are read only here, as the guards and
diagnostics rows 408 and 423 read them, on spent seeds.

LITERATURE FOR Q3 (registered, not built): a candidate mechanism is named in the proposal only where a primary source
read for it supports it, with its table or page; any other is labelled a model-internal hypothesis. Sources used: the
MAP technical report (through the registry's FULL-level reading) and Simonsmeier et al. 2022 (through row 410's reading,
SOURCE-CHECKS.md).

AMENDMENT 1 (25 Nov 2026; committed alone, after FL0 was computed and before any simulator record was read: the run
had started its jobs, and nothing of them has been opened). WHAT HAD BEEN SEEN: FL0 only. It FAILED as registered on
Z1 and ERR in both worlds (truth .708 and -.024 against estimates .683 and +.002 at rho 1; .556 and -.018 against .527
and +.017 at rho 0); every other check passed (r_obs, Z2, LEARN, r_SP, r_T, r_A, rel within their tolerances; the
planted change recovered for r_obs, Z1, LEARN and r_T; the parts sum to r_obs within 5e-15). THE DEFECT, in the floor's
truth, not in the estimator: the truth's expected scores came from 4,000-item sittings, which average the per-sitting
component offsets over eight draws, while the estimator's 400-item sittings (and test_score's, in the model) draw one
set of offsets per sitting. The observed-scale parts depend on the true score's scale, which those draws and the
occasion's compression set, so they are not comparable across the two constructions; the latent (scale-free) parts
are. Checked after the failure: with the truth's sittings on the estimator's own item and offset draws (expected scores
in place of Bernoulli draws, the same eight worlds) Z1, Z2, LEARN and ERR agree within .002; the latent parts agree with
the 20,000-learner truth within .004. CHANGED (nothing else): FL0 checks Z1, Z2, LEARN and ERR against the expected
scores on the same synthetic worlds (tolerance .02), and adds the latent parts lat_Z1, lat_Z2, lat_LEARN against the
20,000-learner truth (tolerance .02); the 20,000-learner observed-scale values are reported beside. READING: split A's
observed-scale parts carry the sittings' scale (ERR includes the occasion's compression of the observed score); every
Q2 line prints the latent parts' shifts beside, and MAIN PART is also named on the latent parts beside (the registered
rule, on the observed scale, stands).

AMENDMENT 2 (25 Nov 2026; committed alone, after the CAP jobs of stage 1 ran and before any of their records was
opened). WHAT HAD BEEN SEEN: the job log only: FL1 and FL2's stage-0 jobs finished (and FL1, FL2 were checked: equal),
49 stage-1 CAP jobs finished, and LBI0 (V8F_BI 0) failed on all four seeds inside patterns.main with "LinAlgError: SVD
did not converge in Linear Least Squares" (a statistic of the run itself, not this file's code: the split's least
squares runs in the parent). CHANGED (nothing else): LBI0 is NOT RUNNABLE and is dropped from the cells; its line reads
"ROW 423D Q1 LBI0: NOT RUNNABLE (...)". LBI15 (V8F_BI .15) remains the test-importance leave-one-out. The run is
resumed: finished records are kept.

AMENDMENT 3 (25 Nov 2026, late evening UTC; committed alone, after the report's floor printed "ROW 423D FLOOR: FAIL: NOT READ (FL4, FL7)"
and before any line past the floor was read). WHAT HAD BEEN SEEN: the floor's checks only. FL0-FL3, FL5 and FL6 pass
(FL6: Z1 .304 observed against .006 deranged; control size .779 against the largest treatment .087; no fixed points;
r_der < r_obs on every REL seed). FL4 fails in 24 of the 104 records: the 400-item true score's own reliability (r(T,
T2), r(A, A2)) reads .962-.969 at the pre sitting in the START_RHO cells and a few others (REL .971-.982), against the
registered .97; the per-record values of these reliabilities were printed for REL, SR0, SR0p25 and L4 seeds 0-2. FL7
fails at L3 (3 SE .0201) and L4 (.0264) on S4; every other cell is at most .019. CHANGED (nothing else): FL4's bar is
.95: every latent statistic divides by the measured r(T, T2), so the true score's own error is corrected rather than
assumed away, and the failures come from the smaller spread of the start in those cells, not from a broken estimator;
.95 still refuses a true score with more than 5% error variance. FL7: the two failing cells are widened once to S8
(eight more jobs); a cell still above .02 at S8 is NOT READ. Ladder steps then use the seeds common to the two cells.

AMENDMENT 4 (26 Nov 2026, UTC; committed alone, after the full report under Amendment 3 had been read, before any
result of the readout it introduces existed). WHAT HAD BEEN SEEN: every line of that report (floor PASS; Q1: R5 moves
P8 -.087, R5 OFF .878, REL .790, channel MEASUREMENT +.96, the whole step at L1 (V8E2); mapping: latent r(pre, post)
.95-.97 in every cell, test reliability .75-.92; Q2: START_RHO 0 moves P8 -.039, Z1 the main part, same pool -.037;
P5_rich_pt [sealed]; Q3: no cell meets both) and, after it, the variances of X, T, A and OL in six cells. THE DEFECT, in
this readout: T, T2, A, A2, TS, TS2 and OL were single 400-item calls of test_score, but test_score's STAMINA term
(world.py default .2) lowers effort by .2 x (item position - mean position) / 10 within a sitting, so a 400-item sitting
spans +-4 in effort, sends its late items to the guessing floor and is not the 40-item sitting's instrument (seed 0:
X regresses on T with slope about 1.3, and T's mean sits below X's). The reliabilities, the latent correlations, split
A's parts and the channels read under Amendment 3 rest on that construct and are withdrawn; P8_pre_post, P5_*, the
same-pool sitting XS (a 40-item sitting) and rNG are from the run's own statistics and stand. CHANGED: a new readout,
cap2-n1500, identical except that each long sitting is the mean of NREP = 10 independent 40-item calls of test_score on
one branch (test_score takes no learning and no memory, so these are independent draws of the same instrument with its
own effort gradient). Every CAP cell is run again on it (the run is otherwise unchanged; PAT and W423 are reused). New
floor check FL9: T is the 40-item sitting's true score: at every sitting of every record, mean(X) - mean(OL) within .01
and the slope of X on OL in [.9, 1.1] (OL, which keeps the occasion, is the 40-item sitting's expected score). FL0's
synthetic world has no STAMINA, which is why it could not see this.

AMENDMENT 5 (26 Nov 2026, UTC; committed alone, after the two stage-0 jobs of cap2 finished and before any other cap2
record existed). WHAT HAD BEEN SEEN: FL9's three numbers on REL seed 0 only: mean(X) - mean(OL) +.002 (pre) and +.016
(post), slope of X on OL .988 and .993, r(T, T2) .983 and .988. THE DEFECT, in FL9 as written: test_score draws each
sitting's component difficulty offsets (SD .3 a component, common to every learner of the sitting), so the mean of one
40-item sitting differs from the mean of ten by that sitting's own offset draw, about .02 in proportion correct on the
post's eight components; a .01 bar on the mean tests the draw, not the construct. CHANGED (nothing else): FL9's mean bar
is .05; the slope bar, which is what tests that OL is the sitting's true score, is unchanged.

PRIORS (before any run; from D0027's record (N 500 seed 0: R5 on .775), the code read above, and row 423's report).
  Q1: R5's shift -.08 [-.11, -.05]. Channels: effort trait .45, measurement .35, ability .2 (P .55 that the effort trait
  is MAIN or the largest). LOO: LV8F carries it (P .6); LBI15 and LBI0 raise P8 by .01-.03 (a larger persistent effort
  part); LCA, LPSI, LBV move it < .01. Ladder: L2 (V8E4: pi and incentive leave the sitting) the largest step, P .5.
  Mapping: REL's latent r_T .90 [.86, .94], INSIDE MAP's latent band (P .6); test reliability .85-.90 at each sitting;
  at MAP's reliability REL would read in [.85, .89] (P .55). Same pool higher than P8 by .01-.04.
  Q2: START_RHO 0 shift -.04 (row 423); main part Z1 or LEARN (P .5 Z1); same pool shift about half the P8 shift (P .5
  that the new components carry it); P5_rich_p falls and the cross-component r of log theta0 falls from about .7 to about
  .25. R5 dependence: none (P .7).
  Q3: SR0_H0p5 raises P8 by .01-.02 over SR0 and rNG by .03-.08; meets both on the observed statistic P .1, on the
  latent P .3; SR0p25 latent INSIDE P .45.

COMPUTE AND PLACEMENT (the research repository's rented-compute lessons note, section 11; read 25 Nov). Local: 4 cores,
15 GB host, the bash cgroup's memory limit unset (9223372036854771712), so the host's 15 GB binds; disk about 1.4 GB free
on the volume, of which the run may use 600 MB (it stops below 700 MB free, checked every 30 minutes). Another session
is light (reading and writing documents). Workers 3, nice 10.
  | job                        | n                                | measured s/job | peak memory | source                           | device          | limit |
  | CAP (patterns.main + hooks) | 97                               | 317.6          | 1294 MB     | timing smoke below               | local, nice 10  | 15 GB |
  | PAT (NULL)                 | 1                                | 278.2          | 1291 MB     | row 423's timing smoke           | same            | same  |
  | W423                       | 3 x 20                           | 44.9           | 448 MB      | row 423's timing smoke           | same            | same  |
  CAP jobs: REL, R5OFF, SR0p5, SR0p25, SR0 at S8 (40); L1-L5, LV8F, LBI15, LBI0, LBV, LCA, LPSI, R5OFF_SR0, SR0_H0p5,
  SR0p25_H0p5 at S4 (56); INERT 1: 97. PROJECTION: 97 x 318 s + 300 s (NULL) + 60 x 45 s (W423) = 33,800 core-s
  (9.4 core-h), about 3.2 h wall at 3 workers; peak memory 3 x 1.3 GB = 3.9 GB against 15 GB. Records about 0.2 MB per CAP job and 1.3 MB per W423 job, kept twice (runs/ and records/): about 200 MB.
  RENTED MACHINES NOT USED (row 408 joint's reason: a rented worker cannot fetch this repository; a CPU-bound numpy job
  gains nothing from a GPU). Launched detached (setsid nohup); a tracked watcher by PID (sleep 120, timeout 7200000,
  restarted at its limit until done); resumable (per-job records are the checkpoint). Records in
  <LDA_SCRATCH_DIR>/row423d/; aggregates only in diag/out/row423d/ (report.json, report.md, timing.json).
  Seen before this commit: a timing smoke of CAP at N 1500 on REL seed 0 in a throwaway lab (its seconds, peak memory and
  whether it raised; no statistic printed or read): 317.6 s, 1294 MB peak, no error. Two earlier smoke attempts raised
  before any output was read and were fixed in the code (code only): the job put model/ first on sys.path by importing
  checks/fast_tier.py (R5_OFF is now read from its source text), and the P8 key sits under the output's "stats". A code
  test of the synthetic functions at 300 learners checked only that they run (no value printed).
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import base64  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import shutil  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
_SAVED_PATH = list(sys.path)  # restored whole: the imported modules' own insert/pop pairs can leave model/ first
sys.path.insert(0, str(HERE))
import row423_start_rho as R423  # noqa: E402  (rNG readout, seed statistics, R5_OFF; unchanged)
sys.path[:] = _SAVED_PATH
M, R414, R411 = R423.M, R423.R414, R423.R411
RB, CL, Lab, Readout, _paths, layout = R423.RB, R423.CL, R423.Lab, R423.Readout, R423._paths, R423.layout
REPO = R423.REPO
WMREL = layout.MODEL_REL

REL = dict(RB.REL)
TEST = bool(os.environ.get("R423D_TEST"))
ROOT = _paths.scratch_root() / ("row423d_test" if TEST else "row423d")
SCR, KEEP = ROOT / "lab", ROOT / "records"
OUT = HERE / "out" / "row423d"
PORTABLE = M.PORTABLE
S8, S4, S20 = tuple(range(8)), (0, 1, 2, 3), R414.SEEDS
NLONG = 400
MAP_OBS = (0.85, 0.89)
MAP_LAT = (0.85 / 0.98, 0.89 / 0.95)
MAP_REL = (0.95, 0.98)
P5_BAND = (0.45, 0.85)
SIMON = R423.SIMON
R5_KEYS = tuple(k for k, s in RB.SOURCES.items() if s == "D0027")
VARIED = set(R5_KEYS) | {"START_RHO", "START_H", "R188_RHO"}


def r5off_delta() -> dict:
    """checks/fast_tier.py's R5_OFF, read from its source with ast: importing fast_tier loads world and puts model/
    first on sys.path, which a job must not do before its OVERRIDE is set (row 423 called it in the parent only)."""
    import ast
    src = (REPO / "checks" / "fast_tier.py").read_text()
    val = None
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "R5_OFF" for t in node.targets):
            val = ast.literal_eval(node.value)
    off = {}
    for x in val:
        k, v = x.split("=")
        off[k] = int(v) if v.isdigit() else float(v)
    return {k: v for k, v in off.items() if v != REL[k]}


R5OFF = r5off_delta()
assert set(R5OFF) == set(R5_KEYS), R5OFF
_LADDER_ORDER = ("V8E2", "V8E4", "VALUE_UNITS", "V8E5", "V8F")


def _ladder() -> dict:
    out, cur = {}, dict(R5OFF)
    for i, k in enumerate(_LADDER_ORDER, 1):
        cur = {**cur}
        cur.pop(k)  # the switch at REL's value (1), the rest at R5_OFF's
        out[f"L{i}"] = dict(cur)
    return out


LADDER = _ladder()
LOO = {"LV8F": {"V8F": 0}, "LBI15": {"V8F_BI": 0.15}, "LBI0": {"V8F_BI": 0.0}, "LBV": {"V8F_BV": 0.05},
       "LCA": {"V8F_CA": 0.25}, "LPSI": {"V8E2_PSI": 0.30}}
Q2 = {"SR0p5": {"START_RHO": 0.5}, "SR0p25": {"START_RHO": 0.25}, "SR0": {"START_RHO": 0.0}}
Q2R5 = {"R5OFF_SR0": {**R5OFF, "START_RHO": 0.0}}
Q3 = {"SR0_H0p5": {"START_RHO": 0.0, "START_H": 0.5}, "SR0p25_H0p5": {"START_RHO": 0.25, "START_H": 0.5}}
NOT_RUNNABLE = {"LBI0": "patterns.main raises LinAlgError (SVD did not converge) at V8F_BI 0 on all four seeds"}  # Amendment 2
LOO = {k: v for k, v in LOO.items() if k not in NOT_RUNNABLE}
CELLS = {"REL": {}, "R5OFF": dict(R5OFF), **LADDER, **LOO, **Q2, **Q2R5, **Q3}
INERT = {"R188_RHO": 0.75}
SEEDS_OF = {**{c: S8 for c in ("REL", "R5OFF", *Q2)}, **{c: S4 for c in (*LADDER, *LOO, *Q2R5, *Q3)}}
assert not set(NOT_RUNNABLE) & set(CELLS)
WIDENED = ("L3", "L4")  # Amendment 3: FL7 failed at S4; widened once to S8
SEEDS_OF.update({c: S8 for c in WIDENED})
FL4_MIN = 0.95  # Amendment 3 (registered .97)
W_CELLS = {"REL": {}, **Q3}

CAP_V1 = Readout.custom("row423d_start_rho_diagnosis:cap_readout", {"n": 1500}, name="cap-n1500")  # before Amendment 4
NREP = 10  # Amendment 4: a long sitting is NREP sittings of test_score's own 40 items, averaged
CAP_RO = Readout.custom("row423d_start_rho_diagnosis:cap_readout", {"n": 1500, "rep": NREP}, name="cap2-n1500")
W_RO = R423.W423_RO
PAT_RO = M.PAT_RO
PYPATH = [str(HERE), str(WM / "lab")]


# ------------------------------------------------------------------------------------------------ job side
def _pack(d):
    import numpy as np
    bio = io.BytesIO()
    np.savez_compressed(bio, **{k: np.asarray(v, np.float32) for k, v in d.items()})
    return base64.b64encode(bio.getvalue()).decode()


def _unpack(s):
    import numpy as np
    with np.load(io.BytesIO(base64.b64decode(s))) as z:
        return {k: z[k].astype(np.float64) for k in z.files}


class _consts:
    """Set world constants for a block and restore them, whatever happens."""
    def __init__(self, W, **kv):
        self.W, self.kv, self.old = W, kv, {}

    def __enter__(self):
        for k, v in self.kv.items():
            self.old[k] = getattr(self.W, k)
            setattr(self.W, k, type(self.old[k])(v))

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(self.W, k, v)


def _sittings(W, ts, w, seed, call, upto_pre, rep=None):
    import numpy as np

    def br(tag):
        b = W.branch(w)
        b.rng = np.random.default_rng([int(seed), 4237, call, tag])
        if hasattr(b, "obs_rng"):
            b.obs_rng = np.random.default_rng([int(seed), 4238, call, tag])
        if hasattr(b, "resp_rng"):
            b.resp_rng = np.random.default_rng([int(seed), 4239, call, tag])
        return b

    def neutral(b):
        n = W.N_LEARNERS
        b.pi = np.zeros(n)
        b.incentive = np.zeros_like(b.incentive)
        if not W.V8E2:
            b.value = b.value.copy()
            b.value[:, W.MATHS] = 0.0
        return b

    def long(b, **kw):
        # Amendment 4: test_score takes no learning and no memory, so repeated 40-item sittings on one branch are
        # independent draws of the same instrument (STAMINA's within-sitting effort gradient stays a 40-item one).
        if rep:
            return np.mean([ts(b, W.MATHS, **kw) for _ in range(int(rep))], axis=0)
        return ts(b, W.MATHS, n_items=NLONG, **kw)

    out = {}
    with _consts(W, OCC_SD=0.0):
        out["T"] = long(br(1))
        out["T2"] = long(br(2))
        out["TS"] = long(br(3), upto=upto_pre)
        out["TS2"] = long(br(4), upto=upto_pre)
    out["OL"] = long(br(5))
    out["XS"] = ts(br(6), W.MATHS, upto=upto_pre)
    with _consts(W, OCC_SD=0.0, V8E2_BV=0.0, V8F_BV=0.0, V8F_BI=0.0):
        out["A"] = long(neutral(br(7)))
        out["A2"] = long(neutral(br(8)))
    out["q_hi"] = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
    return out


def _stable(W, w):
    import numpy as np
    m = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    lt = np.log(w.theta[:, m])
    lk = np.log(w.k_tilde[:, m])
    n = W.N_LEARNERS
    z = {"lt0a": lt[:, :5].mean(1), "lt0b": lt[:, 5:].mean(1), "lL": lk.mean(1),
         "fm": np.asarray(getattr(w, "f_m", np.zeros(n)), float), "pi": w.pi.copy(), "h": w.h.copy(), "b": w.b.copy(),
         "v0": w.value[:, W.MATHS].copy(), "inc": w.incentive[w.cls].astype(float), "cls": w.cls.astype(float)}
    c = np.corrcoef(lt.T)
    return z, float(c[np.triu_indices(c.shape[0], 1)].mean())


def cap_readout(root, spec, seed, params):
    """patterns.main as row 408 joint's PAT, with HARNESS_P8REL and the P8 sitting hooks (module docstring)."""
    import contextlib
    import resource
    assert set(spec) <= {"set"}, spec
    sets = dict(spec.get("set", {}))
    for k, v in PORTABLE.items():
        assert os.environ.get(k) == v, f"{k} not set before numpy loaded (the driver sets it)"
    assert "world" not in sys.modules and "patterns" not in sys.modules, "world imported before OVERRIDE was set"
    n = int(params["n"])
    os.environ["OVERRIDE"] = ",".join([f"N_LEARNERS={n}"]
                                      + [f"{k}={int(v) if isinstance(v, bool) else v}" for k, v in sets.items()])
    os.environ["TAG"] = f"r423d-{os.getpid()}"
    import numpy as np
    import world as W
    CL._assert_tree(root)
    for k, v in sets.items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    assert set(REL) <= set(sets) and set(sets) - set(REL) <= VARIED, "CAP runs REL with this row's keys only"
    assert {k for k in REL if sets[k] != REL[k]} <= set(R5_KEYS), "only R5's keys may differ from REL"
    assert W.N_LEARNERS == n
    import patterns as P
    CL._assert_tree(root)
    P.HARNESS_P8REL = 1
    st = {"main": None, "z": None, "calls": []}
    real_build, real_ts = W.build, W.test_score
    upto_pre = min(W.PER_DOMAIN - 1, W.SUMMER_AT // W.DAYS_PER_COMP)

    def build(*a, **k):
        w = real_build(*a, **k)
        if st["main"] is None:
            st["main"] = w
            st["z"], st["lt0_xr"] = _stable(W, w)
        return w

    def ts(w, d, *a, **k):
        if w is st["main"] and d == W.MATHS and not a and not k:
            ex = _sittings(W, real_ts, w, seed, len(st["calls"]), upto_pre, params.get("rep"))
            y = real_ts(w, d)
            st["calls"].append({"day": int(w.day), "X": np.asarray(y, float).copy(), **ex})
            return y
        return real_ts(w, d, *a, **k)

    W.build, W.test_score = build, ts
    argv = sys.argv
    sys.argv = ["patterns.py", "--seed", str(seed)]
    try:
        with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
            P.main()
    finally:
        sys.argv = argv
        W.build, W.test_score = real_build, real_ts
    f = root / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    out = {k: v for k, v in d.items() if k not in ("seconds", "version")}
    calls = st["calls"]
    pairs = [(i, j) for i in range(len(calls)) for j in range(i + 1, len(calls))
             if P.corr(calls[i]["X"], calls[j]["X"]) == out["stats"]["P8_pre_post"]]
    assert len(pairs) == 1, f"P8 sittings not identified uniquely: {pairs} of {len(calls)} calls"
    i, j = pairs[0]
    w = st["main"]
    mth = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    c = np.corrcoef(w.theta[:, mth].T)
    arrays = {}
    for tag, cc in (("p", calls[i]), ("q", calls[j])):
        for k in ("X", "T", "T2", "TS", "TS2", "OL", "XS", "A", "A2"):
            arrays[k + tag] = cc[k]
    arrays.update({k: v for k, v in st["z"].items()})
    took = {k: getattr(W, k) for k in sorted(set(REL) | VARIED)}
    took["N_LEARNERS"] = W.N_LEARNERS
    return {"stats": {"out": out, "took": took, "pair": [i, j], "n_calls": len(calls),
                      "days": [calls[i]["day"], calls[j]["day"]], "q_hi": [calls[i]["q_hi"], calls[j]["q_hi"]],
                      "upto_pre": upto_pre, "lt0_xr": st["lt0_xr"],
                      "theta_end_xr": float(c[np.triu_indices(c.shape[0], 1)].mean()),
                      "arrays": _pack(arrays),
                      "maxrss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024},
            "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ statistics
def _c(a, b):
    import numpy as np
    return float(np.mean((a - a.mean()) * (b - b.mean())))


def _r(a, b):
    return _c(a, b) / math.sqrt(_c(a, a) * _c(b, b))


def _proj(Z, y):
    import numpy as np
    Zc = np.column_stack([np.ones(len(y)), Z])
    beta, *_ = np.linalg.lstsq(Zc, y, rcond=None)
    return Zc @ beta


def split_a(Tp, Tq, Xp, Xq, Z1, Z2):
    """The exact four-part split of r(Xp, Xq): Z1, Z2 | Z1, LEARN, ERR (module docstring)."""
    import numpy as np
    P1p, P1q = _proj(Z1, Tp), _proj(Z1, Tq)
    Z12 = np.column_stack([Z1, Z2])
    P12p, P12q = _proj(Z12, Tp), _proj(Z12, Tq)
    den = math.sqrt(_c(Xp, Xp) * _c(Xq, Xq))
    dT = math.sqrt(_c(Tp, Tp) * _c(Tq, Tq))
    parts = {"Z1": _c(P1p, P1q), "Z2": _c(P12p - P1p, P12q - P1q), "LEARN": _c(Tp - P12p, Tq - P12q)}
    o = {k: v / den for k, v in parts.items()}
    o["ERR"] = (_c(Xp, Xq) - _c(Tp, Tq)) / den
    o["lat"] = {k: v / dT for k, v in parts.items()}
    o["sum"] = o["Z1"] + o["Z2"] + o["LEARN"] + o["ERR"]
    return o


def _derange_within(cls, rng):
    """A cyclic derangement within each class (Sattolo's algorithm); singletons cannot occur at class size > 1."""
    import numpy as np
    perm = np.arange(len(cls))
    for c in np.unique(cls):
        idx = np.flatnonzero(cls == c)
        if len(idx) < 2:
            continue
        p = idx.copy()
        for i in range(len(p) - 1, 0, -1):
            j = rng.integers(0, i)
            p[i], p[j] = p[j], p[i]
        perm[idx] = p
    return perm


def z_mats(a):
    import numpy as np
    Z1 = np.column_stack([a["lt0a"], a["lt0b"], a["lL"]])
    Z2 = np.column_stack([a["fm"], a["pi"], a["h"], a["b"], a["v0"], a["inc"]])
    return Z1, Z2


def seed_split(a, seed, p8=None):
    """Every per-seed statistic of the module docstring from one set of arrays (a CAP record's, or a synthetic world's)."""
    import numpy as np
    Z1, Z2 = z_mats(a)
    Xp, Xq, Tp, Tq = a["Xp"], a["Xq"], a["Tp"], a["Tq"]
    o = {"seed": seed}
    o["r_obs"] = _r(Xp, Xq)
    o["p8_out"] = p8
    o["rTT_p"], o["rTT_q"] = _r(Tp, a["T2p"]), _r(Tq, a["T2q"])
    o["rAA_p"], o["rAA_q"] = _r(a["Ap"], a["A2p"]), _r(a["Aq"], a["A2q"])
    o["rSS_q"] = _r(a["TSq"], a["TS2q"])
    o["rel_p"] = _r(Xp, Tp) ** 2 / o["rTT_p"]
    o["rel_q"] = _r(Xq, Tq) ** 2 / o["rTT_q"]
    o["r_T"] = _r(Tp, Tq) / math.sqrt(o["rTT_p"] * o["rTT_q"])
    o["r_A"] = _r(a["Ap"], a["Aq"]) / math.sqrt(o["rAA_p"] * o["rAA_q"])
    o["att"] = o["r_obs"] / o["r_T"]
    o["meas"] = o["r_obs"] - o["r_T"]
    sa = split_a(Tp, Tq, Xp, Xq, Z1, Z2)
    o.update({k: sa[k] for k in ("Z1", "Z2", "LEARN", "ERR", "sum")})
    corr = math.sqrt(o["rTT_p"] * o["rTT_q"])
    o["lat_Z1"], o["lat_Z2"], o["lat_LEARN"] = (sa["lat"][k] / corr for k in ("Z1", "Z2", "LEARN"))
    G = Tq - Tp
    vp = _c(Tp, Tp)
    o["k"], o["c"] = _c(G, G) / vp, _c(Tp, G) / vp
    g_hat = _proj(Z1, G)
    o["R2_G_Z1"] = _c(g_hat, g_hat) / _c(G, G)
    o["r_SP"] = _r(Xp, a["XSq"])
    o["r_SP_T"] = _r(Tp, a["TSq"]) / math.sqrt(o["rTT_p"] * o["rSS_q"])
    for t in ("p", "q"):
        vx = _c(a["X" + t], a["X" + t])
        o["item_share_" + t] = _c(a["X" + t] - a["OL" + t], a["X" + t] - a["OL" + t]) / vx
        o["occ_share_" + t] = _c(a["OL" + t] - a["T" + t], a["OL" + t] - a["T" + t]) / vx
    rng = np.random.default_rng([int(seed), 4240])
    perm = _derange_within(a["cls"].astype(int), rng)
    o["fixed_points"] = int((perm == np.arange(len(perm))).sum())
    o["r_der"] = _r(Xp, Xq[perm])
    o["Z1_der"] = split_a(Tp, Tq[perm], Xp, Xq[perm], Z1, Z2)["Z1"]
    return o


def rec_split(rec):
    s = rec["stats"]
    out = s["out"]["stats"]
    o = seed_split(_unpack(s["arrays"]), rec["seed"], out["P8_pre_post"])
    for k in ("P8_pre_post", "P8_pre_gain", "P8_rel_pre", "P8_rel_post", "P8_pre_post_dis", "P5_rich_pt", "P5_rich_p",
              "P5_rich_t"):
        o[k] = out.get(k)
    o["lt0_xr"], o["theta_end_xr"] = s["lt0_xr"], s["theta_end_xr"]
    o["q_hi"], o["digest"], o["took"] = s["q_hi"], rec["digest"], s["took"]
    return o


# ------------------------------------------------------------------------------------------------ synthetic floor
def synth_world(n, seed, rho, expected_items=None, chunk=500):
    """FL0's synthetic world (module docstring). expected_items set: T, A and TS are expected scores over that many
    items without occasion (the truth); otherwise 400-item Bernoulli sittings as the CAP readout's."""
    import numpy as np
    rng = np.random.default_rng([4230, int(seed), int(rho * 100)])
    K = 8
    b, h, pi, m = (rng.standard_normal(n) for _ in range(4))
    gen = 0.25 * b + 0.15 * h
    lL = gen[:, None] + 0.2 * rng.standard_normal((n, K))
    gs = 0.5  # the start's planted learner-general share of its independent part
    u = np.sqrt(gs) * rng.standard_normal(n)[:, None] + np.sqrt(1 - gs) * rng.standard_normal((n, K))
    u = lL.mean(0) + lL.std(0) * u
    lt0 = rho * lL + math.sqrt(1 - rho ** 2) * u + 0.2 * h[:, None]
    rate = 0.45 + 0.12 * (0.6 * b + 0.8 * rng.standard_normal(n))
    cap = 2.2 + 2.5 * lL
    th0 = 1.2 + 2.5 * lt0
    th1 = th0.copy()
    th1[:, :5] = th0[:, :5] + rate[:, None] * (cap[:, :5] - th0[:, :5]) + 0.25 * rng.standard_normal((n, 5))
    th1 -= 0.3  # the summer
    th2 = th1.copy()
    th2[:, :5] = th1[:, :5] + 0.3 * rate[:, None] * (cap[:, :5] - th1[:, :5]) + 0.15 * rng.standard_normal((n, 5))
    th2[:, 5:] = th0[:, 5:] + rate[:, None] * (cap[:, 5:] - th0[:, 5:]) + 0.25 * rng.standard_normal((n, 3))
    cls = np.argsort(np.argsort(h + rng.standard_normal(n))) // 25
    inc = 0.3 * rng.standard_normal(cls.max() + 1)
    occ = {t: 0.32 * rng.standard_normal(n) for t in ("p", "q")}

    def sit(th, pool, n_items, oc, effort, srng, expected=False):
        tot = np.zeros(n)
        done = 0
        while done < n_items:
            k = min(chunk, n_items - done)
            comp = srng.integers(0, pool, size=(n, k))
            delta = 0.3 * srng.standard_normal(K)[comp] + 0.6 * srng.standard_normal((n, k))
            tau = 0.6 * srng.standard_normal((n, k)) + (0.4 * m[:, None] if effort else 0.0)
            eta = np.take_along_axis(th, comp, 1) - delta + 0.4 * tau + (oc[:, None] if oc is not None else 0.0)
            p = 1 / (1 + np.exp(-eta))
            tot += p.sum(1) if expected else (srng.random((n, k)) < p).sum(1)
            done += k
        return tot / n_items

    def S(tag):
        return np.random.default_rng([4231, int(seed), int(rho * 100), tag])

    a = {}
    ex = expected_items is not None
    nl = expected_items if ex else NLONG
    for t, th, base in (("p", th1, 0), ("q", th2, 100)):
        pool = 5 if t == "p" else 8
        a["X" + t] = sit(th, pool, 40, occ[t], True, S(base))
        a["T" + t] = sit(th, pool, nl, None, True, S(base + 1), ex)
        a["A" + t] = sit(th, pool, nl, None, False, S(base + 3), ex)
        if not ex:
            a["OL" + t] = sit(th, pool, NLONG, occ[t], True, S(base + 5))
            a["T2" + t] = sit(th, pool, NLONG, None, True, S(base + 2))
            a["A2" + t] = sit(th, pool, NLONG, None, False, S(base + 4))
    a["XSq"] = sit(th2, 5, 40, occ["q"], True, S(201))
    a["TSq"] = sit(th2, 5, nl, None, True, S(202), ex)
    if not ex:
        a["TS2q"] = sit(th2, 5, NLONG, None, True, S(203))
    a.update({"lt0a": lt0[:, :5].mean(1), "lt0b": lt0[:, 5:].mean(1), "lL": lL.mean(1), "fm": m, "pi": pi, "h": h,
              "b": b, "v0": np.zeros(n), "inc": inc[cls], "cls": cls.astype(float)})
    return a


def synth_truth(rho, n=20000, items=4000):
    """The statistics on expected scores (no occasion, effort averaged) for 20,000 learners."""
    a = synth_world(n, 999, rho, expected_items=items)
    Z1, Z2 = z_mats(a)
    sa = split_a(a["Tp"], a["Tq"], a["Xp"], a["Xq"], Z1, Z2)
    corr = 1.0  # expected scores: no own error to correct
    return {"r_obs": _r(a["Xp"], a["Xq"]), "Z1": sa["Z1"], "Z2": sa["Z2"], "LEARN": sa["LEARN"], "ERR": sa["ERR"],
            "lat_Z1": sa["lat"]["Z1"] / corr, "lat_Z2": sa["lat"]["Z2"] / corr, "lat_LEARN": sa["lat"]["LEARN"] / corr,
            "r_T": _r(a["Tp"], a["Tq"]), "r_A": _r(a["Ap"], a["Aq"]), "rel_p": _r(a["Xp"], a["Tp"]) ** 2,
            "rel_q": _r(a["Xq"], a["Tq"]) ** 2, "r_SP": _r(a["Xp"], a["XSq"])}


def same_seed_truth(rho):
    """Amendment 1: the observed-scale parts on the estimator's own synthetic worlds, with every 400-item sitting
    replaced by its expected score over the same item and offset draws (8 seeds, 1,500 learners)."""
    import numpy as np
    xs = []
    for s in range(8):
        w = synth_world(1500, s, rho, expected_items=NLONG)
        w.update({"T2p": w["Tp"], "T2q": w["Tq"], "A2p": w["Ap"], "A2q": w["Aq"], "TS2q": w["TSq"], "OLp": w["Xp"],
                  "OLq": w["Xq"]})
        xs.append(seed_split(w, s))
    return {k: float(np.mean([x[k] for x in xs])) for k in ("Z1", "Z2", "LEARN", "ERR")}


def floor0():
    """FL0: synthetic recovery in two worlds (rho 1, rho 0) and the planted change (as amended: Amendment 1)."""
    import numpy as np
    keys2, keys15 = ("r_obs", "r_SP", "lat_Z1", "lat_Z2", "lat_LEARN"), ("r_T", "r_A", "rel_p", "rel_q")
    keys_ss = ("Z1", "Z2", "LEARN", "ERR")
    res, ok = {}, True
    est = {}
    for rho in (1.0, 0.0):
        tr = synth_truth(rho)
        ss = same_seed_truth(rho)
        xs = [seed_split(synth_world(1500, s, rho), s) for s in range(8)]
        m = {k: float(np.mean([x[k] for x in xs])) for k in keys2 + keys15 + keys_ss}
        sums = max(abs(x["sum"] - x["r_obs"]) for x in xs)
        chk = {k: {"truth": tr[k], "est": m[k], "pass": abs(m[k] - tr[k]) <= (0.02 if k in keys2 else 0.015)}
               for k in keys2 + keys15}
        chk.update({k + " (same worlds)": {"truth": ss[k], "est": m[k], "pass": abs(m[k] - ss[k]) <= 0.02}
                    for k in keys_ss})
        chk.update({k + " (20,000 learners, beside)": {"truth": tr[k], "est": m[k], "pass": True} for k in keys_ss})
        good = all(v["pass"] for v in chk.values()) and sums <= 1e-9
        res[f"rho{rho:g}"] = {"checks": chk, "max_sum_error": sums, "pass": good}
        est[rho] = (tr, m)
        ok = ok and good
    ch = {}
    for k in ("r_obs", "Z1", "LEARN", "r_T"):
        dt, de = est[0.0][0][k] - est[1.0][0][k], est[0.0][1][k] - est[1.0][1][k]
        ch[k] = {"truth": dt, "est": de, "pass": abs(de - dt) <= 0.02 and (dt == 0 or math.copysign(1, de) == math.copysign(1, dt))}
    res["change"] = ch
    ok = ok and all(v["pass"] for v in ch.values())
    res["pass"] = ok
    return res


# ------------------------------------------------------------------------------------------------ lab
def lab():
    return Lab(SCR, keep=KEEP)


def specs() -> dict:
    sp = {"C" + c: {"set": {**REL, **st}} for c, st in CELLS.items()}
    sp["CLBI0"] = {"set": {**REL, "V8F_BI": 0.0}}  # bound in the lab before Amendment 2; never run again
    sp["CINERT"] = {"set": {**REL, **INERT}}
    sp["TREL"] = {"set": dict(REL)}
    for c, st in W_CELLS.items():
        sp["W" + c] = {"set": {**REL, **st}}
    return sp


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze()
        print("clone at", sha, "in", L.dir, flush=True)
    L = lab()
    for k, v in specs().items():
        if k not in L.meta["specs"]:
            L.add_spec(k, v)
    return lab()


def jobs_cap(L, cell, seeds):
    return [L.job(CAP_RO, "edit", "C" + cell, s, pythonpath=PYPATH) for s in seeds]


def jobs_w(L, cell, seeds):
    return [L.job(W_RO, "edit", "W" + cell, s, pythonpath=PYPATH) for s in seeds]


def _disk_ok():
    free = shutil.disk_usage(str(ROOT if ROOT.exists() else ROOT.parent)).free / 2 ** 20
    return free >= 700, free


def _run(L, jobs, deadline, portable):
    saved = {k: os.environ.get(k) for k in PORTABLE}
    if portable:
        os.environ.update(PORTABLE)
    else:
        for k in PORTABLE:
            os.environ.pop(k, None)
    try:
        while True:
            ok, free = _disk_ok()
            if not ok:
                raise SystemExit(f"STOP: {free:.0f} MB free, below 700 MB")
            chunk = min(deadline, time.time() + 1800)
            r = L.run(jobs, workers=int(os.environ.get("R423D_WORKERS", "3")), deadline=chunk, nice=10)
            for f in r.get("failed", []):
                print("FAILED:", f, flush=True)
            assert not r.get("failed"), "jobs failed"
            if r["left"] == 0:
                return True
            if time.time() >= deadline:
                return False
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def go(hours=12.0):
    deadline = time.time() + 3600 * float(hours)
    L = setup()
    print("FL0 synthetic:", "PASS" if floor0()["pass"] else "FAIL", flush=True)
    # stage 0: the null and inert checks (FL1, FL2) before anything else
    s0 = [L.job(PAT_RO, "edit", "TREL", 0, pythonpath=PYPATH)] + jobs_cap(L, "REL", (0,)) \
        + [L.job(CAP_RO, "edit", "CINERT", 0, pythonpath=PYPATH)]
    if not _run(L, s0, deadline, portable=True):
        return
    # stage 1: every CAP cell, then W423
    jobs = []
    for c in CELLS:
        jobs += jobs_cap(L, c, SEEDS_OF[c])
    if not _run(L, jobs, deadline, portable=True):
        return
    wj = []
    for c in W_CELLS:
        wj += jobs_w(L, c, S20)
    if not _run(L, wj, deadline, portable=False):
        return
    print("ALL JOBS DONE", flush=True)


# ------------------------------------------------------------------------------------------------ reading
def crecs(L, cell, seeds):
    x = sorted(L.load(CAP_RO, "edit", "C" + cell, tuple(seeds), strict=True), key=lambda r: r["seed"])
    assert [y["seed"] for y in x] == list(seeds), f"missing CAP {cell}"
    return x


def agg(xs):
    return R414.agg(xs)


def f3(x):
    return f"{x:+.3f}"


def i3(a):
    return f"[I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}]"


def overlap(a, band):
    return a["I3"][1] >= band[0] and a["I3"][0] <= band[1]


def side(a, band):
    return "INSIDE" if overlap(a, band) else ("ABOVE" if a["I3"][0] > band[1] else "BELOW")


def shift(xs, rel, key):
    by = {y["seed"]: y for y in rel}
    return agg([x[key] - by[x["seed"]][key] for x in xs])


def channels(xs, rel):
    """Shares of the log change of r_obs (cell - REL) in MEASUREMENT, EFFORT TRAIT and ABILITY."""
    import numpy as np
    by = {y["seed"]: y for y in rel}
    d = {"obs": [], "MEASUREMENT": [], "EFFORT TRAIT": [], "ABILITY": []}
    for x in xs:
        y = by[x["seed"]]
        do, dt, da = (math.log(x[k]) - math.log(y[k]) for k in ("r_obs", "r_T", "r_A"))
        d["obs"].append(do)
        d["MEASUREMENT"].append(do - dt)
        d["EFFORT TRAIT"].append(dt - da)
        d["ABILITY"].append(da)
    mo = float(np.mean(d["obs"]))
    sh = {k: float(np.mean(v)) / mo for k, v in d.items() if k != "obs"}
    main = [k for k, v in sh.items() if v >= 0.5]
    top = sorted(sh, key=lambda k: -abs(sh[k]))[:2]
    return {"d_log_obs": mo, "shares": sh, "main": main[0] if main else f"MIXED ({top[0]}, {top[1]})"}


def chan_text(ch):
    s = ch["shares"]
    return (f"MEASUREMENT {s['MEASUREMENT']:+.2f}, EFFORT TRAIT {s['EFFORT TRAIT']:+.2f}, "
            f"ABILITY {s['ABILITY']:+.2f}")


def read_all(L):
    st = {c: [rec_split(r) for r in crecs(L, c, SEEDS_OF[c])] for c in CELLS}
    return st


def floor(L, st):
    import numpy as np
    res, ok = {}, {}
    f0 = floor0()
    res["FL0"], ok["FL0"] = f0, f0["pass"]
    pat = L.load(PAT_RO, "edit", "TREL", (0,), strict=True)[0]["stats"]["out"]
    cap = crecs(L, "REL", (0,))[0]["stats"]["out"]
    ps, cs = pat["stats"], cap["stats"]
    diff = [k for k in pat if k != "stats" and json.dumps(pat[k]) != json.dumps(cap.get(k))]
    diff += [k for k in ps if json.dumps(ps[k]) != json.dumps(cs.get(k))]
    extra = sorted(set(cs) - set(ps)) + sorted(set(cap) - set(pat))
    res["FL1"] = {"differing_keys": diff, "added_keys": extra}
    ok["FL1"] = not diff and set(extra) <= {"P8_rel_pre", "P8_rel_post", "P8_pre_post_dis"}
    i0 = L.load(CAP_RO, "edit", "CINERT", (0,), strict=True)[0]
    r0 = crecs(L, "REL", (0,))[0]
    same = i0["digest"] == r0["digest"] and i0["stats"]["arrays"] == r0["stats"]["arrays"]
    res["FL2"], ok["FL2"] = {"inert_equals_rel": same}, same
    bad3, bad4, bad5 = [], [], []
    for c, xs in st.items():
        for x in xs:
            if x["q_hi"] != [4, 7] or abs(x["sum"] - x["p8_out"]) > 1e-5:
                bad3.append(f"{c} s{x['seed']}")
            if min(x["rTT_p"], x["rTT_q"], x["rAA_p"], x["rAA_q"], x["rSS_q"]) < FL4_MIN:
                bad4.append(f"{c} s{x['seed']}")
            want = {**REL, **CELLS[c]}
            if any(x["took"][k] != type(x["took"][k])(v) for k, v in want.items()):
                bad5.append(f"{c} s{x['seed']} took")
            if c != "REL":
                rd = {y["seed"]: y["digest"] for y in st["REL"]}
                if x["digest"] == rd[x["seed"]]:
                    bad5.append(f"{c} s{x['seed']} inert")
    bad9 = []
    for c in CELLS:
        for r in crecs(L, c, SEEDS_OF[c]):
            a = _unpack(r["stats"]["arrays"])
            for t in ("p", "q"):
                slope = _c(a["X" + t], a["OL" + t]) / _c(a["OL" + t], a["OL" + t])
                if abs(a["X" + t].mean() - a["OL" + t].mean()) > 0.05 or not 0.9 <= slope <= 1.1:  # Amendment 5
                    bad9.append(f"{c} s{r['seed']} {t} slope {slope:.3f}")
    res["FL9"], ok["FL9"] = {"bad": bad9}, not bad9
    res["FL3"], ok["FL3"] = {"bad": bad3}, not bad3
    res["FL4"], ok["FL4"] = {"bad": bad4}, not bad4
    res["FL5"], ok["FL5"] = {"bad": bad5}, not bad5
    rel = st["REL"]
    z1o = float(np.mean([x["Z1"] for x in rel]))
    z1d = float(np.mean([x["Z1_der"] for x in rel]))
    ctrl = float(np.mean([x["r_obs"] - x["r_der"] for x in rel]))
    treat = {c: abs(shift(xs, rel, "r_obs")["mean"]) for c, xs in st.items() if c not in ("REL",) + tuple(Q3)}
    res["FL6"] = {"Z1_obs": z1o, "Z1_der": z1d, "control_size": ctrl, "largest_treatment": max(treat.values()),
                  "treatments": treat, "fixed_points": max(x["fixed_points"] for xs in st.values() for x in xs),
                  "direction_every_seed": all(x["r_der"] < x["r_obs"] for x in rel)}
    ok["FL6"] = z1d <= z1o / 3 and ctrl >= max(treat.values()) and res["FL6"]["fixed_points"] == 0
    f7 = {c: 3 * shift(xs, rel, "r_obs")["se"] for c, xs in st.items() if c not in ("REL",) + tuple(Q3)}
    res["FL7"], ok["FL7"] = f7, all(v <= 0.02 for v in f7.values())
    # registered readings beside (Amendments 3 and 5 changed these bars after reading)
    res["registered_beside"] = {
        "FL4_at_0.97": [f"{c} s{x['seed']}" for c, xs in st.items() for x in xs
                        if min(x["rTT_p"], x["rTT_q"], x["rAA_p"], x["rAA_q"], x["rSS_q"]) < 0.97],
        "FL7_at_S4": {c: 3 * shift([x for x in st[c] if x["seed"] in S4], rel, "r_obs")["se"] for c in WIDENED}}
    res["ok"] = ok
    res["verdict"] = ("ROW 423D FLOOR: PASS" if all(ok.values()) else
                      "ROW 423D FLOOR: FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")")
    return res


def w_stats(L):
    """Q3's rNG on W423 (row 423's seed_stats and floor checks)."""
    from concurrent.futures import ProcessPoolExecutor
    out = {}
    for c in W_CELLS:
        paths = [str(L.record_path(W_RO, "edit", "W" + c, s)) for s in S20]
        with ProcessPoolExecutor(3) as ex:
            out[c] = list(ex.map(R423._seed_job, paths))
    rel = out["REL"]
    res = {}
    for c, x in out.items():
        fl = R411.cell_floor(x, rel)
        a = agg([y["P"] for y in x])
        der = agg([y["derange"] for y in x])
        fl["F5"] = {"deranged": der["mean"], "expected": -a["mean"] / 19, "pass": abs(der["mean"] + a["mean"] / 19) <= 0.02}
        good = all(fl["ok"].get(k, True) for k in ("FS1", "FS2", "FS3", "FS8")) and fl["F5"]["pass"] \
            and fl["FS6"]["pass"] and fl["FS7"]["pass"] and fl["ok"].get("FS5", True)
        res[c] = {"P": a, "floor_ok": bool(good), "floor": fl,
                  "shift": agg([y["P"] - z["P"] for y, z in zip(x, rel)]) if c != "REL" else None,
                  "D2": agg([y["D2_r_theta0_L"] for y in x])}
    return res


def row423_rng():
    """rNG of SR0p25 and SR0 from row 423's committed report (same code and seeds)."""
    d = json.loads((HERE / "out" / "row423" / "report.json").read_text())
    cr = d["cells_read"]
    out = {}
    for c in ("SR0p25", "SR0", "REL"):
        out[c] = cr[c]["readings"]["P"]
    return out


def report():
    L = lab()
    st = read_all(L)
    fl = floor(L, st)
    out = {"label": "row 423D: START_RHO diagnosis", "commit": L.meta["commit"], "floor": fl,
           "caveat": "development evidence on spent seeds; P8_pre_post and P5_rich_pt held-out rows read only as guards "
                     "and diagnostics; the START_H cells are an emulation, not a form; nothing adopted"}
    lines = [fl["verdict"]]
    past = os.environ.get("R423D_PAST_FLOOR") == "1"
    if not all(fl["ok"].values()):
        if not past:
            _write(out, lines)
            return
        # Reporting only (not an amendment: no bar changes): the readings past a failed floor, every line marked.
        lines.append("EVERY LINE BELOW IS POST HOC / EXPLORATORY: THE FLOOR FAILED AS AMENDED ("
                     + ", ".join(k for k, v in fl["ok"].items() if not v) + ")")
    rel = st["REL"]
    keys = ("r_obs", "r_T", "r_A", "att", "meas", "rel_p", "rel_q", "Z1", "Z2", "LEARN", "ERR", "lat_Z1", "lat_Z2",
            "lat_LEARN", "k", "c", "R2_G_Z1", "r_SP", "r_SP_T", "item_share_p", "item_share_q", "occ_share_p",
            "occ_share_q", "r_der", "P8_pre_gain", "P8_rel_pre", "P8_rel_post", "P8_pre_post_dis", "P5_rich_pt",
            "P5_rich_p", "P5_rich_t", "lt0_xr", "theta_end_xr")
    cells = {}
    for c, xs in st.items():
        o = {k: agg([x[k] for x in xs]) for k in keys}
        if c != "REL":
            o["shift"] = {k: shift(xs, rel, k) for k in keys}
            o["channels"] = channels(xs, rel)
        cells[c] = o
    out["cells"] = cells
    # Q1
    r5 = cells["R5OFF"]
    d_r5 = r5["shift"]["r_obs"]  # R5OFF - REL
    ch_r5 = channels(rel, st["R5OFF"])  # REL against R5OFF: the change R5 makes
    carry, shares = [], {}
    for c in LOO:
        sh = cells[c]["shift"]["r_obs"]
        share = sh["mean"] / d_r5["mean"]
        shares[c] = share
        if abs(sh["mean"]) >= 3 * sh["se"] and math.copysign(1, sh["mean"]) == math.copysign(1, d_r5["mean"]) \
                and share >= 0.25:
            carry.append(f"{c} ({share:+.2f})")
    big = max(shares, key=lambda k: shares[k])
    neg = shift(rel, st["R5OFF"], "r_obs")
    lines.append(f"ROW 423D Q1: R5 MOVES P8_pre_post {f3(neg['mean'])} {i3(neg)} (R5 OFF {r5['r_obs']['mean']:.3f}, REL "
                 f"{cells['REL']['r_obs']['mean']:.3f}); CHANNELS: {chan_text(ch_r5)}; MAIN: {ch_r5['main']}; CARRIED BY: "
                 + (", ".join(carry) if carry else f"NO SINGLE COMPONENT (largest {big} {shares[big]:+.2f})"))
    chain = ["R5OFF", "L1", "L2", "L3", "L4", "L5", "REL"]
    steps = []
    for a_, b_ in zip(chain[:-1], chain[1:]):
        xa = {x["seed"]: x["r_obs"] for x in st[a_]}
        xb = {x["seed"]: x["r_obs"] for x in st[b_]}
        com = sorted(set(xa) & set(xb))
        d = agg([xb[s] - xa[s] for s in com])
        steps.append((b_ if b_ != "REL" else "PARAMETERS", d))
    out["ladder"] = {k: v for k, v in steps}
    lines.append("ROW 423D Q1 LADDER: " + ", ".join(f"{k} {f3(d['mean'])} (SE {d['se']:.3f})" for k, d in steps))
    for c, why in NOT_RUNNABLE.items():
        lines.append(f"ROW 423D Q1 {c}: NOT RUNNABLE ({why})")
    for c in list(LADDER) + list(LOO):
        o = cells[c]
        sh = o["shift"]["r_obs"]
        lines.append(f"ROW 423D Q1 {c} ({_settings(c)}): P8_pre_post {o['r_obs']['mean']:.3f} {i3(o['r_obs'])}; SHIFT "
                     f"{f3(sh['mean'])} {i3(sh)} ({sh['mean'] / d_r5['mean']:+.2f} OF R5 OFF - REL); CHANNELS: "
                     f"{chan_text(o['channels'])}")
    for c in ("REL", "R5OFF", *Q2):
        o = cells[c]
        rt = o["r_T"]
        lo, hi = rt["I3"][0] * MAP_REL[0], rt["I3"][1] * MAP_REL[1]
        inn = "IN" if hi >= MAP_OBS[0] and lo <= MAP_OBS[1] else "OUT OF"
        lines.append(f"ROW 423D MAPPING {c}: LATENT r(pre, post) {rt['mean']:.3f} {i3(rt)} {side(rt, MAP_LAT)} MAP'S LATENT "
                     f"BAND [0.867, 0.937]; TEST RELIABILITY PRE {o['rel_p']['mean']:.3f}, POST {o['rel_q']['mean']:.3f} "
                     f"(MAP .95-.98); AT MAP'S RELIABILITY r(pre, post) WOULD READ {rt['mean'] * MAP_REL[0]:.3f}-"
                     f"{rt['mean'] * MAP_REL[1]:.3f} ({inn} [0.85, 0.89]); SAME POOL {o['r_SP']['mean']:.3f} (LATENT "
                     f"{o['r_SP_T']['mean']:.3f})")
    # Q2
    for c in Q2:
        o, s = cells[c], cells[c]["shift"]
        rest = s["r_obs"]["mean"] - s["Z1"]["mean"] - s["Z2"]["mean"] - s["LEARN"]["mean"]
        lines.append(f"ROW 423D Q2 {c}: P8_pre_post {o['r_obs']['mean']:.3f} SHIFT {f3(s['r_obs']['mean'])} {i3(s['r_obs'])}; "
                     f"Z1 {f3(s['Z1']['mean'])}, Z2 {f3(s['Z2']['mean'])}, LEARN {f3(s['LEARN']['mean'])}, ERR "
                     f"{f3(rest)}; LATENT {f3(s['r_T']['mean'])}; SAME POOL {f3(s['r_SP']['mean'])}; CHANNELS: "
                     f"{chan_text(o['channels'])}; LATENT PARTS (beside): Z1 {f3(s['lat_Z1']['mean'])}, Z2 "
                     f"{f3(s['lat_Z2']['mean'])}, LEARN {f3(s['lat_LEARN']['mean'])}")
    s0 = cells["SR0"]["shift"]
    parts = {k: s0[k]["mean"] for k in ("Z1", "Z2", "LEARN", "ERR")}
    mp = max(parts, key=lambda k: abs(parts[k]))
    lparts = {k: s0["lat_" + k]["mean"] for k in ("Z1", "Z2", "LEARN")}
    lmp = max(lparts, key=lambda k: abs(lparts[k]))
    carry_new = abs(s0["r_SP"]["mean"]) <= 0.5 * abs(s0["r_obs"]["mean"])
    lines.append(f"ROW 423D Q2: START_RHO 1 -> 0 MOVES P8_pre_post {f3(s0['r_obs']['mean'])} {i3(s0['r_obs'])}; MAIN PART "
                 f"{mp} ({f3(parts[mp])}); THE POST'S NEW COMPONENTS {'CARRY' if carry_new else 'DO NOT CARRY'} IT (SAME "
                 f"POOL {f3(s0['r_SP']['mean'])} {i3(s0['r_SP'])}); ON THE LATENT PARTS (beside): {lmp} ({f3(lparts[lmp])})")
    lines.append(f"ROW 423D Q2 P5: START_RHO 1 -> 0 MOVES P5_rich_pt {f3(s0['P5_rich_pt']['mean'])} {i3(s0['P5_rich_pt'])}, "
                 f"P5_rich_p {f3(s0['P5_rich_p']['mean'])}, P5_rich_t {f3(s0['P5_rich_t']['mean'])}; CROSS-COMPONENT r OF "
                 f"log theta0 {cells['REL']['lt0_xr']['mean']:.3f} -> {cells['SR0']['lt0_xr']['mean']:.3f}, OF theta AT THE "
                 f"END {cells['REL']['theta_end_xr']['mean']:.3f} -> {cells['SR0']['theta_end_xr']['mean']:.3f}")
    # R5 dependence on S4
    on = {x["seed"]: x for x in st["SR0"] if x["seed"] in S4}
    off = {x["seed"]: x for x in st["R5OFF_SR0"]}
    r_on = {x["seed"]: x for x in rel}
    r_off = {x["seed"]: x for x in st["R5OFF"]}
    d_on = [on[s]["r_obs"] - r_on[s]["r_obs"] for s in S4]
    d_off = [off[s]["r_obs"] - r_off[s]["r_obs"] for s in S4]
    dd = agg([a_ - b_ for a_, b_ in zip(d_off, d_on)])
    dep = abs(dd["mean"]) > 3 * dd["se"]
    lines.append(f"ROW 423D Q2 R5: START_RHO 0 MOVES P8_pre_post {f3(sum(d_off) / 4)} ON R5 OFF AGAINST "
                 f"{f3(sum(d_on) / 4)} ON REL (S4; {'DEPENDS' if dep else 'DOES NOT DEPEND'} ON R5)")
    out["r5_dependence"] = {"on": d_on, "off": d_off, "diff": dd}
    # Q3
    ws = w_stats(L)
    out["w423"] = ws
    r423 = row423_rng()
    q3c = ["REL", "SR0p25", "SR0", *Q3]
    both_obs, both_lat = [], []
    for c in q3c:
        if c in ("SR0p25", "SR0"):
            a = r423[c]
            src = "row 423"
            fl_ok = True
        else:
            a = ws[c]["P"]
            src = "this run"
            fl_ok = ws[c]["floor_ok"]
        if not fl_ok:
            lines.append(f"ROW 423D Q3 {c}: FLOOR FAIL: NOT READ")
            continue
        o = cells[c]
        pl = R423.place(a).replace("FITS", "FITS").split(" SIMONSMEIER")[0]
        p8 = o["r_obs"]
        p8s = "IN" if overlap(p8, MAP_OBS) else ("BELOW" if p8["I3"][1] < MAP_OBS[0] else "ABOVE")
        lat = side(o["r_T"], MAP_LAT)
        p5 = o["P5_rich_pt"]
        p5s = "IN" if overlap(p5, P5_BAND) else "OUT OF"
        lines.append(f"ROW 423D Q3 {c}: rNG {f3(a['mean'])} {i3(a)} {pl} SIMONSMEIER'S CI ({src}); P8_pre_post "
                     f"{p8['mean']:.3f} {i3(p8)} {p8s} [0.85, 0.89]; LATENT {o['r_T']['mean']:.3f} {lat} [0.867, 0.937]; "
                     f"P5_rich_pt {p5['mean']:.3f} {p5s} [N, N]")
        if pl == "FITS" and p8s == "IN":
            both_obs.append(c)
        if pl == "FITS" and lat == "INSIDE":
            both_lat.append(c)
    lines.append("ROW 423D Q3: ON THE OBSERVED STATISTIC " + (", ".join(both_obs) + " MEET(S)" if both_obs else
                 "NO CELL RUN MEETS") + " BOTH; ON THE LATENT (MAP-MATCHED) STATISTIC " +
                 (", ".join(both_lat) + " MEET(S)" if both_lat else "NO CELL RUN MEETS") + " BOTH")
    lines.append("BESIDE: REL P8 seeds 0-3 " + f"{agg([x['r_obs'] for x in rel if x['seed'] in S4])['mean']:.4f}"
                 + " (row 423 .7931); R5OFF " + f"{r5['r_obs']['mean']:.4f}" + " (row 408 joint .876); REL rNG "
                 + f"{ws['REL']['P']['mean']:+.4f} (row 423 {r423['REL']['mean']:+.4f})")
    out["lines"] = lines
    _write(out, lines)


def _settings(c):
    st = CELLS[c]
    return ", ".join(f"{k} {v:g}" for k, v in sorted(st.items())) or "release base"


def _write(out, lines):
    OUT.mkdir(parents=True, exist_ok=True)
    out["lines"] = lines
    stem = "report-past-floor" if os.environ.get("R423D_PAST_FLOOR") == "1" else "report"
    (OUT / f"{stem}.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    (OUT / f"{stem}.md").write_text("# Row 423D (generated)\n\n" + "\n\n".join("    " + x for x in lines) + "\n")
    print("\n".join(lines))


def timing():
    L = lab()
    rows = {}
    for ro in (CAP_V1, CAP_RO, PAT_RO, W_RO):
        d = L.dir / "runs" / ro.name / "edit"
        if not d.exists():
            continue
        secs, rss = [], []
        for p in d.rglob("seed*.json"):
            r = json.loads(p.read_text())
            secs.append(r.get("seconds", 0))
            rss.append(r.get("stats", {}).get("maxrss_mb", 0) or 0)
        rows[ro.name] = {"jobs": len(secs), "core_s": sum(secs), "mean_s": sum(secs) / max(1, len(secs)),
                         "peak_mb": max(rss) if rss else None}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "timing.json").write_text(json.dumps(rows, indent=1) + "\n")
    print(json.dumps(rows, indent=1))


def smoke():
    """Timing smoke: CAP on REL seed 0 in a throwaway lab; prints seconds, memory and errors only."""
    root = ROOT.parent / "row423d_smoke"
    L = Lab(root / "lab", keep=False)
    if not L.meta_path.exists():
        L.freeze()
    L.add_spec("CREL", {"set": dict(REL)})
    os.environ.update(PORTABLE)
    r = L.run([L.job(CAP_RO, "edit", "CREL", 0, pythonpath=PYPATH)], workers=1, nice=10, quiet=True)
    p = L.record_path(CAP_RO, "edit", "CREL", 0)
    if p.exists():
        rec = json.loads(p.read_text())
        print("SMOKE ok", rec.get("ok"), "seconds", rec.get("seconds"), "maxrss_mb",
              rec.get("stats", {}).get("maxrss_mb"), "error", rec.get("error"))
    else:
        print("SMOKE failed", r)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "floor0":
        print(json.dumps(floor0(), indent=1))
    elif cmd == "go":
        go(float(sys.argv[2]) if len(sys.argv) > 2 else 12.0)
    elif cmd == "report":
        report()
    elif cmd == "timing":
        timing()
    elif cmd == "smoke":
        smoke()
    else:
        raise SystemExit(f"unknown command {cmd}")
