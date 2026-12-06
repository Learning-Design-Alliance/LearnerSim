"""
Joint, graded fit of every rival in the rival screen (PLAYBOOK 12.0 item 3, 12.2 step 2a "NEEDS A JOINT FIT", 12.5).
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a
calibration; no constant is adopted and no rival is discarded. This docstring is the pre-registration; it was committed
before any rival's joint score was computed.

WHY. The rival screen (diag/rival_screen.py, Amendment 3 in diag/missing_switches.py; out/rival-screen/screen.json,
amend3.json, table.md) read each rival readout by readout at k = 3 paired SE, one target at a time. Fourteen expressible
rivals were filed PARK (OPEN since PLAYBOOK 12.0): discrimination/none, options/misconception-only,
attribution/error-run-quitting, goals/no-harvest-link, coupling/no-intrinsic-growth, summer/use, transfer/no-span,
lesson/curriculum-ceiling, item-memory/none, discrimination/spacing-only, discussion/confidence-only,
value/R4-reliability, peers/nominations-not-help, estimation/class-prior. Several move up to five targets inside their
bands. Per-target counting cannot see a rival that leans on many targets a little. This study scores every rival
JOINTLY over all targets and known answers, as a graded quantity with an interval, plus how much it changes the size of
each design recommendation. The 14 are the focus; all 42 are scored where the records allow.

DATA (no new simulation except the floor's inert rerun below). The recorded aggregates only (the screen's per-seed
records were deleted after collation, so a paired-seed resampling over the rivals' targets is NOT possible; the
interval below is parametric, from the recorded paired SEs):
  TGT  screen.json rivals[r].tgt_rows (and amend3.json new8["self-concept/suppression-artefact"].tgt_rows): per key of
       the 33 C2 targets, head (base mean), edit (rival mean), change, head_seed_sd, paired_se; n = 4 seeds (0-3).
  KA   rivals[r].ka: per contrast B1-B8 the base g and se_g and the paired change in g (mean, se); B1_0d is reported
       only and left out, as in the screen.
  EVA  rivals[r].eva: per comparison E1, E2, E3, E6-E10 the base mean and se and the paired change (mean, se, t(3) 95%
       interval); E4, E5, E11-E13 are levels and left out, as in the screen. rivals[r].flags.advice.
  SIG  amend3.json expressibility[r]: each rival's signature statistic, base and rival means, paired SE, base seed SD.
  The readings and estimator forms: amend3.json new8 (summer/measurement-artefact P13 test-dated, value/R4-reliability,
       peers/nominations-not-help M4 on nominations) and new8.estimation (held-out log-loss gains).

THE MEASURE. For each readout term j a signed implausibility I_j(x) of a value x, from the band the target already
has; the joint misfit Q = r' S^-1 r over the terms, r_j = the numerator below and S the total variance (diagonal band
and discrepancy terms plus the seed-noise covariance); the score DQ = Q(rival) - Q(base) and the graded output
  L = -DQ / 2   (a log likelihood ratio, rival against base, in nats, under a Gaussian discrepancy model; > 0 favours
                 the rival). The weight relative to the base is exp(L); log10 is printed beside.
The same S (from the base's seed SD) is used for base and rival, so DQ is a fixed quadratic form of the two means.
  Targets (the 33): the registered form of history matching run 4 (emulator/emulator_v4.py implaus, "step 4, fixed
       there, never tuned"): band [lo, hi] from emulator/fit-config.json band_last_registration (clone_lab.
       fit_config_bands), z = midpoint, hw = half-width; numerator x - z; variance (hw/2)^2 + (.25 hw)^2 + s^2/n, with
       s = head_seed_sd and n = 4 (a 4-seed mean, where run 4 compared one run). Read off: max |I| for base and rival
       beside (run 4's cutoff 3; decides nothing).
  Known answers (PLAYBOOK 12.5: a known answer is a target with a wide band). Where known_answers.PUBLISHED prints a
       size (B1 .50, B2 .80, B3 .10, B4 .034, B5 1.21): numerator g - g_pub, variance spread^2 + widen^2 + se_g^2
       (se_g the base's), exactly known_answers' z. Sign-only contrasts (B6_novice +, B6_reversal -, B7 +, B8 -or0):
       the band is the half-line of the expected sign (B8: g <= 0); numerator the distance outside it (0 inside);
       variance .20^2 + se_g^2, the .20 a judgement (a small effect, Cohen) standing for a size nobody printed.
       SENSITIVITY, decides nothing: B2 at the primary's d .62, spread .32 and B1 at the delay-matched .69, spread .06
       (diag/SOURCE-CHECKS.md, not applied to known_answers.py).
  EXTENDED SET (the coordinator's message, 16 Nov, received before this was committed; pre-registered as a second,
       separately reported set): each rival's own signature statistic (amend3 expressibility, readout SIG) where
       targets.yaml (read, never written) gives it a band and it is not one of the 33: as the data-expert listed,
       M1_asymmetry [5, inf), C4S_gap [[sealed], inf), G4_wa [[sealed], [sealed]], TG_ratio [[sealed], inf), P8_pre_gain [[sealed], [sealed]],
       IAFM_theta [[sealed], [sealed]], M4_reciprocity [[sealed], [sealed]]; and by the same rule any other signature with a band
       (M4_density, LB_ratio_k, P5_item_repeat, AT3_quit, B1_test). Two-sided bands as the [sealed] One-sided bands
       [a, inf) or (-inf, a]: numerator the distance outside (0 inside), variance (.25 |a|)^2 + s^2/n (run 4's
       discrepancy fraction on the edge's size, a judgement). Each term exists only for the rival whose signature it
       is. FLAG "BASE OUTSIDE" where the base mean is itself outside the band: that target cannot separate base from
       rival until the base is fixed; it is still scored (the distance still grades) and the flag is printed beside.
       The extended score = the primary terms + the rival's extended terms, reported side by side with the primary.
  Primary = the 33 targets + the known answers; also reported: targets only, known answers only, extended.

NOISE AND CORRELATION (the assumptions). Each term's mean carries seed noise: the change c_j with its recorded paired
SE, the base level h_j with s_j / sqrt(n) (KA: se_g). Correlation between the 33 targets' noise is estimated from
history matching run 4's replicated runs (emulator/out/v4/runs.json: 112 design points with 2 or 4 seeds, 240 rows,
128 within-point df; within-point residuals pooled, Ledoit-Wolf shrinkage, sklearn) and ASSUMED to hold for the
paired changes (exact when a rival reshuffles the draws; under common random numbers the change noise may correlate
differently). Known answers: independent of the targets (separate runs, configuration C0) and ASSUMED independent of
each other (B2 and B3 share an arm; their correlation is not recorded). h and c noise ASSUMED independent. The SEs come
from 4 seeds, so each draw scales each term's SE by sqrt(3 / chi2_3) (t-like marginals). INDEPENDENCE (R = I) is
reported beside as a sensitivity; the label uses the correlated form.
INTERVAL: 20000 parametric draws (rng 20261116) of (h*, c*) about the recorded means; DQ* per draw; the estimate is
bias-corrected, DQ~ = 2 DQ_hat - mean(DQ*) (the c^2 term's noise inflates DQ_hat toward the base); the 95% interval is
the basic one, DQ~ - (quantiles of DQ* - mean DQ*). L and its interval follow.

LABELS (fixed here; none discards anything; every OPEN rival keeps a next action, PLAYBOOK 12.0):
  JOINT: DATA LEAN TO RIVAL when the 95% interval of L is above 0; DATA LEAN TO BASE when below 0; CANNOT TELL
       otherwise (and IDENTICAL when every term is bit-identical by construction: L = 0 exactly). Printed with L, its
       interval, log10 weight, the terms carrying most of DQ (top 5 by |contribution|, signed), and max |I| base/rival.
       CAVEAT carried on every LEAN TO BASE: the base was tuned on these spent targets and the rival is read at the
       base's constants, not refitted, so a lean to base is partly the tuning; it is not TESTED: DISFAVOURED.
  ADVICE (the EVA records; a design recommendation is a comparison's size): per comparison c the scale
       S_c = max(|base mean|, 3 x base se) and the relative change rho_c = change / S_c with its t(3) 95% interval
       (the recorded change ci95 / S_c). The advice spread is max_c |rho_c| (and its upper bound).
       MATTERS FOR ADVICE: the screen's ADVICE flag (a sign change), or some c with the change clear at 3 paired SE
         and |rho_c| >= .25 (a quarter of the recommendation's size).
       DOES NOT (on E1-E10 at the centre): every c's 95% interval of rho_c inside (-.25, .25).
       ADVICE UNRESOLVED: neither (the interval cannot exclude a change of a quarter).
       ADVICE NOT READ: no evaluator readout sees the rival (readings and estimator forms: the evaluator designs are
         identical by construction; for estimator forms the simulated platform does not act on E3).
  NEXT ACTION (each label names one; a rival carries all that apply):
       LEAN TO BASE  -> refit: stage 3 history matching with the rival as a switch (its dials varied); carry exp(L).
       LEAN TO RIVAL -> stage 3 with the rival as a switch; reviewed as a candidate fix (stage 2 side effects).
       CANNOT TELL / IDENTICAL -> NEEDS A TARGET OR A DESIGN: its signature to the data-expert as a candidate target;
                        a discriminating-design search (stage 5).
       MATTERS       -> the rival ensemble with a discriminating-design search (stages 4-5).
       DOES NOT      -> candidate for SETTLED FOR ADVICE: confirm the spread over run 4's 8 configurations, then settle.
       UNRESOLVED    -> EVA at n 8 seeds to narrow the advice interval.
       NOT READ      -> build the readout that lets advice see it (close the loop for an estimator; the implied world
                        for a reading).
  STATE: the 14 focus rivals become "OPEN: <joint> / <advice>" (each with its next actions), a fix-queue row each. For
       the other rivals the screen's class stands; the joint score is reported beside, and a fix-queue row is added
       only where it contradicts the class (a TESTED: DISFAVOURED or CANDIDATE FIX rival whose joint score leans the
       other way at 95%). A NOT YET EXPRESSIBLE rival's score is evidence about our switch, not the rival (12.2 step 2a).
  The readings: value/R4-reliability and the base share one world and one reading of the TIMSS latent slope, so every
       term is identical (IDENTICAL by construction). peers/nominations-not-help: the 33 and KA identical; its terms are
       M4_reciprocity and M4_density (help events = base, nominations = rival; bands from targets.yaml); the base level
       SE is not recorded and is ASSUMED equal to the paired SE. summer/measurement-artefact: P13 replaced by the
       test-dated reading in the 33. Estimator forms (estimation/*): no world readout changes, so the target and KA
       terms are identical; their own score is the recorded held-out log-loss gain per answer on the BASE world
       (new8.estimation.base: LL_gain_CP, _PL, _NL; LL_gain_LD with its sign reversed, since there the challenger,
       not the rival, adds the term) with its t(3) 95% interval, in nats per answer: a different scale, labelled by the
       same interval rule and never summed with the target terms.
  The 2 IS THE BASE rivals: L = 0 exactly (IDENTICAL).

FLOORS (before any rival is read; a failing floor makes its labels NOT READ; the scores are still printed).
  J0 base vs base: DQ = 0 exactly and CANNOT TELL/IDENTICAL.
  J1 the real null, a shuffle that respects pairing: the screen's inert rival PLANT_DRAW (one extra draw in build(): a
       reshuffled world, no mechanism changed) RERUN on the frozen clone (scratch $RSCREEN_SCRATCH/lab, commit
), with the head base, seeds 0-3, on TGT, KA and EVA: 24 jobs, one worker, nice 10 (about 30 min). The
       head base must reproduce screen.json's head means exactly (a check that the records are the run they claim).
       PASS: primary and extended labels CANNOT TELL (interval of L contains 0) and advice not MATTERS. Its per-seed
       values are kept (out/joint-fit/null-rerun.json; simulation output, no corpus data).
  J2 detection: on that inert rerun, plant a rival by shifting, in every seed, the 6 targets whose base |I| is largest
       (a shift is only visible where the base sits off its band's centre: a target at its midpoint cannot separate
       anything at first order, a property of any band measure, stated here) each by 2.0 x its own paired SE (each
       under 3 SE, so the screen's per-target rule flags none) toward its band midpoint. PASS: DATA LEAN TO RIVAL.
       Power: 2000 synthetic rivals with that mean shift and the recorded noise model (R, t-like scaling): detection
       rate >= .80. Size against the instrument (clone_lab.plant_visible): the plant's expected L >= 2 x the null SD of
       L, else PLANT TOO SMALL: NOT READ.
  J3 direction: the same shift AWAY from the midpoints must read DATA LEAN TO BASE; and the toward plant must give
       L > 0, the away plant L < 0 (a sign error in the measure would swap them).
  J4 the null false rate: 2000 synthetic null rivals (shift 0, the same noise model): the share labelled LEAN (either
       way) <= .10 (nominal .05). Reported with the independence form beside.
  JA advice floor: on the inert rerun, add .5 x |base E3| to the rival's E3 in every seed: must read MATTERS; the inert
       rerun as is must not.

AMENDMENT 1 (16 Nov, after the first full run; DISCLOSED: that run, as pre-registered, also printed every rival's score
beside its NOT READ label, so this amendment was written after those numbers were on screen. It changes no label, no
threshold and no rule, and relabels nothing). The first run: J0, J1 (inert rerun CANNOT TELL, L +0.72 [-5.9, +12.3];
the rerun's head base reproduced screen.json's head means exactly), J4 (null false rate .031) and JA passed; J2 FAILED
(plant toward, L +5.13 [-1.0, +16.1], CANNOT TELL; not visible against the null SD of L, 7.9), J3 FAILED (away,
L -4.43 [-11.7, +7.6]) and the J2 power was .30. So every joint label is NOT READ, as registered; the advice labels
(JA passed) are read. Why it fails, from the floor alone: (1) the per-term t-like scaling sqrt(3 / chi2_3) has a
c^2 term of infinite variance, so the interval is wide and the mean-based bias correction swings on a null (inert:
raw L -2.20, corrected +0.72); (2) even with known SEs (Gaussian draws), a 2-SE shift on 6 targets gives the
linear term z = 2.54 (power about .72 at 95%): a joint measure spends its noise over all 42 terms, and from 4 seeds of
recorded aggregates it cannot see a rival that moves six targets by 2 SE each. Added, reported only:
  (a) the detection curve: the J2 plant at 2, 3, 4 and 6 paired SE per target, power to read LEAN TO RIVAL, under the
      registered t(3) noise and under Gaussian known-SE noise, with each model's null false rate (500 synthetic rivals
      each). It states the smallest joint lean this instrument can see, which is the graded output a failed floor
      still gives.
  (b) L_med: the same score with a median bias correction (robust to the heavy tail), printed beside L.
The next action for every joint label is the instrument's: rerun the rivals' TGT and KA with per-seed records kept and
8 seeds (a paired-seed resampling over targets, the form this pre-registration preferred and the deleted records ruled
out), then this script's rules unchanged; a fix-queue row.

AMENDMENT 2 (16 Nov 2026, fix-queue row 143; written and committed BEFORE any job of the rerun below was launched and
before any score from it was computed. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND TARGETS). Amendment 1's next
action: the joint fit with power. What changes is the data and the noise model; the measure (Q, DQ, L, S), the term
definitions, the labels, the thresholds, the floors' plants and pass rules, the advice rules and the state rules are
unchanged except where named here.
  THE RERUN (`python3 diag/joint_fit.py rerun8`). The rival screen's frozen clone ($RSCREEN_SCRATCH/lab, commit
       its floor edits; the frozen clone is unchanged, and clone_lab refuses a changed one), its readouts TGT
       (clone_lab Readout.targets, N 1500) and KA (rival_screen's ka-c0-n400, B1-B8 at C0), unchanged. Specs: the head
       base (head/), the inert rival PLANT_DRAW (edit/), and the 11 focus rivals that are world settings (edit/, their
       screen specs): discrimination/none, options/misconception-only, attribution/error-run-quitting,
       goals/no-harvest-link, coupling/no-intrinsic-growth, summer/use, transfer/no-span, lesson/curriculum-ceiling,
       item-memory/none, discrimination/spacing-only, discussion/confidence-only. The other 3 of the 14 are not world
       settings: value/R4-reliability (a reading of the same world), peers/nominations-not-help (a reading) and
       estimation/class-prior (an estimator form). Their TGT and KA are the base's by construction, so nothing is run for
       them; their scores are as in the first run (below). Seeds 0-7 for every spec: 13 specs x 8 seeds x 2 readouts =
       208 jobs, of which the base's and PLANT_DRAW's seeds 0-3 already exist (J1's rerun; reused only if clone_lab
       finds them made under the same spec, readout and clone), so 192 to run: one worker, nice 10, one BLAS thread
       (about 3 h at about 95 s a TGT job and 16 s a KA job). EVA is not rerun: the advice labels of the first run stand
       (they were read; their next action, EVA at 8 seeds, is a separate row).
  SEEDS 4-7. The seed ledger is holdout.yaml (shared/holdout.py --check). On 16 Nov it records 0-31 as spent
       (development, calibration and early counted tests); 4 is in the calibration pool [0, 1, 2, 3, 4, 9], which is a
       development use, not a reservation; no range there marks any of 4-7 reserved, named, burned or sealed, and the
       only sealed directory that ever held spent seeds 0-4 (traces/effort_state_rig.md rig 3) was unsealed after rig 2
       was read. clone_lab asserts every job's seed is spent (0-31 less 12). So 4-7 are used as planned.
  PER-SEED RECORDS ARE KEPT (the process fix, lab/clone_lab.py KEEP): every record of the rerun, TGT and KA, is kept in
       diag/out/joint-fit/records-8seed/ (committed if under 5 MB, else listed with its generator in
       data/data-sources.json). The first run's files (result.json, null-rerun.json) are not overwritten; this run
       writes result-8seed.json.
  CHECK BEFORE ANY SCORE: seeds 0-3 of the rerun must reproduce the screen's recorded means exactly, for the base and
       for each of the 11 rivals (TGT head and edit means in screen.json tgt_rows; KA base g and change_g mean in
       screen.json ka). A rival that fails is NOT READ (its records are not the run they claim); a failing base stops
       the run.
  THE NOISE MODEL (replaces the parametric draws and the t-like scaling sqrt(3 / chi2_3)). For each term j and seed s a
       per-seed base value u_sj and paired change d_sj: TGT, the base target value and rival minus base; KA, the
       per-seed g (rival_screen._g1, as ka_compare computes it) and the per-seed change in g. The point values h_j and
       c_j are as before (side_effects and ka_compare at 8 seeds; n = 8 in the band variance s^2/n). B = 4000 paired-seed
       resamples (rng 20261116): draw 8 seed indices with replacement, the SAME indices for every term and for base and
       change (so the correlation among targets, known answers and base/change is the data's own, not run 4's R or an
       assumption); h*_j = h_j + f (mean_{s*} u_sj - mean_s u_sj), c*_j = c_j + f (mean_{s*} d_sj - mean_s d_sj), with
       f = sqrt(n / (n - 1)) = sqrt(8/7), the small-sample factor that makes the resampled variance of a mean equal
       s^2 / n (fixed here, not tuned). DQ* per resample; the estimate and the 95% interval as registered (bias-corrected
       DQ~ = 2 DQ_hat - mean DQ*, basic interval); L_med beside. S is unchanged (from the base seed SD, with run 4's R
       in its seed part; the independence form R = I in S reported beside as before). Terms with no per-seed records
       (the extended set's signature terms from amend3.json, the readings' M4 terms) are drawn independently,
       Gaussian, from their recorded SEs (4 seeds), within the same resamples; marked "4-seed parametric" in the output.
       The estimator form's own score (estimation/*) is unchanged (recorded log-loss gain, t(3) interval).
  THE FLOORS, RERUN FIRST, SAME PLANTS. J0 as before. J1 on the 8-seed inert rerun (PLANT_DRAW vs base), with the
       resampling interval. J2/J3: the same 6 targets' rule (largest base |I|, now at 8 seeds), each shifted in every
       seed by 2.0 x its own paired SE (now the 8-seed paired SE of the inert rerun) toward / away from its midpoint;
       "visible" against 2 x the null SD of L (resampling SD) as before. J2 power and J4 null false rate: 2000 synthetic
       rivals each, each an 8-seed sample of per-seed changes d_sj = shift_j + e_sj with e_s Gaussian, per-term SD the
       inert rerun's per-seed SD of d_j, correlation run 4's R among the 33 (KA independent, as before), on the real
       per-seed base values u_sj; each scored with the same resampling (B = 1000 for the synthetic rivals). Pass rules
       unchanged (power >= .80, false rate <= .10). JA: the same plant on the inert EVA records (4 seeds; EVA not rerun),
       expected to reproduce the first run's pass.
  REPORTED ONLY, DECIDES NOTHING: (a) the detection curve at 2, 3, 4 and 6 paired SE per target (500 synthetic rivals
       each, B = 1000) with the null false rate; (b) a sign-flip null (each synthetic rival's e_s = random signs times
       the inert rerun's centred per-seed changes, x f) beside J4; (c) the seed count a passing floor would need: the
       first run's plant in ABSOLUTE size (2 x the 4-seed paired SE per target, which is about 2.8 x the 8-seed SE) at n
       = 8, 12, 16, 24 and 32 seeds (synthetic, per-term SD as above), so that a failing floor names the seeds that would
       pass, as a fix-queue row.
  IF THE FLOOR FAILS AT 8 SEEDS: every joint label stays NOT READ (as registered), the detection curve and (c) are
       reported, and a fix-queue row proposes the seed count from (c). If it passes, the 14 are labelled by the
       registered rules and each changed state gets a fix-queue row; missing_switches.py's table guard must still pass.

AMENDMENT 3 (16 Nov 2026, in an earlier commit's source amendment to known_answers.py; written and committed BEFORE
any run8 score at 8 seeds was computed. DISCLOSED: before the rerun finished, run8's code was smoke-tested on the kept
seeds 0-3 only (base and PLANT_DRAW; the 11 rivals had no records and read NOT READ), with the synthetic counts cut
down, its output written to scratch and discarded. That printed 4-seed floor numbers and peers/nominations-not-help's
extended L (+15.4, from the same 4-seed amend3 aggregates as the first run). No 8-seed score and no rival's 8-seed
score had been computed when this was written. The rerun's jobs are unaffected: published sizes enter only scoring.)
  The known answers' published sizes. B1 and B2 were scored in Amendment 2 against wiki-sourced values (B1 g .50, B2 d
  .80, now known_answers.PUBLISHED_A0, which known_answers hands to any process run from joint_fit.py). The primary
  papers have been read (diag/SOURCE-CHECKS.md): B1 g .69, spread .064 (Rowland 2014 Table 1, p. 13, retention >= 1
  day); B2 d .617, spread .324 (Rohrer & Taylor 2007 Exp 1, p. 489, computed from the printed SEs). By CLAUDE.md (a
  value read off the wiki is a lead, not a source, once the paper is read), run8's PRIMARY known-answer terms use the
  primary-checked values: B1 (.69, .064, widening .25), B2 (.617, .324, widening .25), taken from known_answers'
  _B1_SE, _B2_D and _B2_SE (the same computation as its PUBLISHED); B3, B4, B5 unchanged. The Amendment 2 values (B1
  .50 spread .15, B2 .80 spread .30) are scored beside as the sensitivity set (`ka_sensitivity_A0`, replacing run8's
  ka_sensitivity_B1_B2, which held about the same numbers as the new primary), and decide nothing. This applies to the
  floors too (the J1-J4 terms carry B1-B8). The first run (result.json) is not rescored. Nothing else changes.

AMENDMENT 4 (16 Nov 2026, fix-queue row 164; written and committed ALONE, before any job of the rerun below was launched
and before any 16-seed score was computed. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND TARGETS. DISCLOSED: the
8-seed result (result-8seed.json) was read before this was written, including the inert rival's per-seed changes on
G1R_pap and G1R_pav; that is why this amendment exists, and it is why every rule below is fixed before 16-seed data.)
At 8 seeds the floor failed on two counts: the inert rival PLANT_DRAW read DATA LEAN TO BASE (L -2.29 [-3.33, -1.01],
carried by G1R_pap and G1R_pav), and J2's power was .76 against .80, with a plant defined in paired-SE units, whose
power barely grows with seeds. What changes is the seeds, the size in which the J2/J3 plant is stated, and the J1 null
(read over several inert rivals); the measure (Q, DQ, L, S), the terms, the labels, the thresholds, the Amendment 3
published sizes, the advice rules and the state rules are unchanged except where named here.
  SEEDS. 16: 0-11 and 13-16. holdout.yaml (shared/holdout.py --check passes, 16 Nov) records 0-31 as spent
       (development, calibration and early counted tests whose outcomes were read; 14-16 were v8e4's counted seeds and
       are spent, not reserved); no range marks any of 8-16 reserved, named, burned or sealed. 12 is not a development
       seed (clone_lab.SPENT and evaluate.SPENT_SEEDS exclude it: patterns.py's es1_answers fault at small N), so 16 is
       the next. No sealed or reserved data of any kind is read (row 160).
  THE RERUN (`python3 diag/joint_fit.py rerun16`). (a) On the rival screen's frozen clone ($RSCREEN_SCRATCH/lab,
       unchanged): TGT and KA, as Amendment 2, for the head base, PLANT_DRAW and the 11 world-setting focus
       rivals at the 8 new seeds 8-11 and 13-16: 13 x 8 x 2 = 208 jobs. Records kept in out/joint-fit/records-16seed/
       (new seeds only; seeds 0-7 stay in records-8seed/, which is not touched). Before the first job, the current
       job dict at seed 0 (spec, readout parameters, tree hash) must equal the kept seed-0 record's for the base and
       PLANT_DRAW, so the new seeds are made under the same readouts as the old. (b) THE INERT RIVALS. On the frozen
       clone PLANT_DRAW is `if PLANT_DRAW: rng.random()`, so row 164's "PLANT_DRAW at 2 and 3" would equal 1 there. A
       second clone is frozen at the same in an earlier commit ($RSCREEN_SCRATCH/lab-inert, kept records in
       out/joint-fit/records-inert/) with the rival screen's EDITS, the third edit's replacement changed only from
       `if PLANT_DRAW:` to `for _ in range(PLANT_DRAW):` (and its comment). Specs PLANT_DRAW (1), PLANT_DRAW_2 and
       PLANT_DRAW_3: k extra uniform draws at the start of build(), nothing else. INERT BY CONSTRUCTION: no mechanism
       and no constant changes; the world is the base's distribution read from a different position in the same
       generator's stream (vector draws shift by k, so learner i takes the base's draws of learner i + k on the main
       stream while the side streams keyed on the seed stay where they were). Expected change in every statistic is
       exactly 0 over seeds. The three inerts are not independent of the base or of each other (they share most draws,
       shifted); the rule below counts leans and assumes no independence. CHECKS, before any inert is scored (each
       failing check makes J1 FAIL: the inert records are not what they claim): (i) the new clone's head tree hash
       equals the frozen clone's; (ii) flags off (spec base on edit/) digests equal head/ at seed 0, TGT and KA (the
       loop with 0 draws is the HEAD path); (iii) the new clone's head base at seeds 0 and 8, and its PLANT_DRAW at
       seeds 0 and 8, digest-equal the frozen clone's records (TGT and KA): so 1 extra draw in the loop is
       bit-identical to the frozen PLANT_DRAW, and the base is the base; (iv) PLANT_DRAW_2 and PLANT_DRAW_3 differ in
       digest from the base and from each other and from PLANT_DRAW at every seed (distinct draws). PLANT_DRAW_2 and
       _3 at all 16 seeds, TGT and KA: 2 x 16 x 2 = 64 jobs, plus 10 check jobs. Total about 282 jobs, one worker,
       nice 10, one BLAS thread (about 4.4 h at 94 s a TGT job and 16 s a KA job). Resumable from kept records.
       PLANT_DRAW (1) is scored from the frozen clone's records (records-8seed/ + records-16seed/); the new clone's
       PLANT_DRAW records are for check (iii) only.
  NOISE. As Amendment 2 at n = 16: B = 4000 paired-seed resamples (rng 20261116), f = sqrt(16/15), band variance
       s^2/16; extended terms with no per-seed records stay 4-seed parametric, as before.
  THE FLOORS (in this order; every pass rule as before unless named).
    J0 base vs base: L = 0 exactly.
    J1 over three inert rivals: PLANT_DRAW, PLANT_DRAW_2, PLANT_DRAW_3, each scored against the base on the primary
       set (33 + KA, run 4's R in S). PASS: at most ONE of the three reads a LEAN (either way) at 95%, checks (i)-(iv)
       pass, and the inert advice is not MATTERS (EVA is not rerun; the first run's JA stands, as in Amendment 2). (At
       J4's nominal per-draw lean rate of about .07, two or more leans of three has probability about .015.) Each
       inert's L, interval, top terms, targets-only and KA-only scores are reported.
    J2/J3 in ABSOLUTE size: on PLANT_DRAW's records (the registered inert), shift every seed's change on the 6 targets
       with the largest base |I| (at 16 seeds) by 2 x that target's 4-seed paired SE from the first inert rerun
       (null-rerun.json, the first run's J2 plant size; it does not shrink with seeds) toward (J2) / away from (J3)
       its band midpoint. Its size in 16-seed paired SE is reported beside. J2 PASS: visible (|L_toward - L_inert| >=
       2 x the null SD of L) and DATA LEAN TO RIVAL. J3 PASS: DATA LEAN TO BASE, and L_toward > 0 > L_away.
    J2 POWER and J4 NULL FALSE RATE: 2000 synthetic rivals each (B = 1000 resamples each), 16-seed samples of per-seed
       changes d_sj = shift_j + e_sj, e Gaussian with per-term SD the root mean over the three inerts of their per-seed
       variances of d_j (pooled: a steadier estimate than one inert), run 4's R among the 33 (KA independent), on the
       real 16-seed base values. Power >= .80 at the absolute plant; null false rate (either way) <= .10. The sign-flip
       null (PLANT_DRAW's centred per-seed changes x f, random signs) beside, deciding nothing.
    REPORTED ONLY: the detection curve at 1, 1.5, 2 and 3 x the absolute plant, and at 2, 3, 4, 6 x the 16-seed SE
       (500 synthetic rivals each, B = 1000), with the null rate; and the inert scores with G1R_pap and G1R_pav left out.
  C1, THE CALIBRATION CHECK (computed and reported whatever J1 reads; it acts only through H). Per per-seed term j (the
       33 and the KA terms) over the three inerts k at n = 16: z_kj = c_kj / (sd_kj / 4), sd with ddof 1 (the
       resampling SE up to f); lambda_j = mean_k z_kj^2 / (15/13) (15/13 is E z^2 for a Gaussian t-ratio at 15 df, so
       lambda = 1 when calibrated); kappa_j = excess kurtosis of the 48 per-seed changes, each inert's centred on its own
       mean and scaled by its own SD. Reference: 4000 Gaussian draws per term with the term's own 3 x 3 correlation of
       the inerts' per-seed changes (estimated from the 16 seeds; the inerts share the base), rng 20261117. Term j is
       MISCALIBRATED when lambda_j or kappa_j exceeds its reference's .99 quantile (one-sided; an inflated null or heavy
       tails). G1R_pap and G1R_pav are named in advance as the terms the 8-seed lean rested on; the rule is the same
       for every term.
  H, WHAT IS CONCLUDED AND HOW IT IS HANDLED (fixed now):
    H1 J1 passes and C1 flags none of the top-2 DQ terms of any reading: the labels are read as registered. A lean of
       PLANT_DRAW alone is then "one of three null draws leaning, at the registered rate: a chance lean, no evidence that
       any term's SE is miscalibrated", and is reported so.
    H2 C1 flags a term (whether or not J1 passes): conclude "term j's resampling SE is miscalibrated at 16 seeds
       (inflated null dispersion or heavy tails)". Handling, a CALIBRATED READING: in the resampling, each flagged
       term's change deviations are scaled by sqrt(max(1, lambda_j)) (lambda from the inerts other than the one being
       scored, when an inert is scored; from all three for the floors' plants and the rivals), and its synthetic noise
       SD likewise; J1-J4 are rerun on the calibrated reading. If the calibrated floors pass, every label is read from
       the calibrated reading and carries "read with calibrated noise on <terms>"; the uncalibrated label is printed
       beside. A flagged term is down-weighted, never dropped (PLAYBOOK 12.0 item 3).
    H3 J1 fails and C1 flags no term carrying the leaning inerts' DQ (top 2 by |contribution|): conclude "the
       instrument's interval is too narrow at 16 seeds and the miscalibration is not localised to a term": every joint
       label NOT READ; the next action, a fix-queue row: a studentized (bootstrap-t) interval and more inert draws.
    H4 the calibrated floors of H2 fail: every joint label NOT READ; the fix-queue row names the flagged terms, their
       lambda and kappa, and proposes a per-term robust noise model (a rank or trimmed term for each flagged target).
  IF THE FLOOR PASSES (H1, or H2 with calibrated floors passing): the 14 are labelled by the registered rules at 16
       seeds (the 11 world rivals from their 16-seed records; value/R4-reliability, peers/nominations-not-help and
       estimation/class-prior as in Amendment 2), ka_sensitivity_A0 beside, each changed state a fix-queue row update
       (rows 144-157) and missing_switches.py's table guard must still pass. IF IT FAILS: the floor, the C1 table and
       the curve are reported, no rival label is read, and the next step is a fix-queue row (PLAYBOOK 12.0: no sink).
       The 8-seed and first-run outputs are not overwritten; this run writes result-16seed.json.
  4a (16 Nov, a clarification committed before any job; no data seen since Amendment 4). H1 and H2 overlap when C1
       flags a term that carries none of the top-2 DQ. The order is: when J1 fails, H3 is checked first (no flagged term
       among the leaning inerts' top-2 DQ terms: NOT READ); otherwise H2 governs whenever C1 flags any term; H1 applies
       only when J1 passes and C1 flags no term. In H2's calibrated synthetic rivals (J2 power, J4) the Gaussian noise
       SD of a flagged term is scaled by sqrt(lambda_j) and the resampling deviations are scaled again when scored, as
       real data would be (conservative: it widens the null and lowers power). The scaling enters `score` as an
       optional per-term factor (`cscale`, default none = the registered path, unchanged).

AMENDMENT 5 (17 Nov 2026, fix-queue row 180; written and committed ALONE, before any job of the run below was launched
and before any score from it was computed. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND TARGETS. DISCLOSED: the
16-seed result (result-16seed.json) was read before this was written, including every inert's L and every floor; the
14 rivals' 16-seed scores were computed by that run (it prints them beside their NOT READ labels) and were on file, but
were not opened for this amendment. While writing it the kept records' digests were listed at every seed, TGT and KA:
PLANT_DRAW and PLANT_DRAW_3 differ from the base and from each other at all 16 seeds; PLANT_DRAW_2 equals the base at
seed 15 only. No score was computed for this amendment.)
At 16 seeds every floor passed (no inert leans; J2/J3 seen with the right signs; power .98; null false rate .065; C1
finds G1R_pap and G1R_pav calibrated) except J1's construction check (iv): PLANT_DRAW_2 is bit-identical to the base at
seed 15, because 2 skipped values land back on the base's stream after a ziggurat rejection. Also, k extra draws mostly
relabel learners (learner i takes learner i+k's draws), so an extra-draw inert correlates about .4 with the base per
seed: a weaker null than an independent world. What changes is the set of inert rivals J1 reads and the checks that
come before them; the measure (Q, DQ, L, S), the terms, the labels, the thresholds, the Amendment 3 published sizes,
the noise model (B 4000, f sqrt(16/15), seeds 0-11 and 13-16), the J2/J3 plant, the J2 power and J4 rules, C1 and H
(Amendment 4 and 4a), the advice rules and the state rules are unchanged except where named here.
  THE STREAM INERTS (`python3 diag/joint_fit.py rerun5`). Amendment 4's scratch clones were lost with the container
       (every one of their records is kept, so none is needed to score). A third clone is frozen at the same commit
       ($RSCREEN_SCRATCH/lab-stream, records kept in out/joint-fit/records-stream/), with Amendment 4's inert
       edits (the rival screen's EDITS, PLANT_DRAW as k draws) and one change more: build()'s main generator reads
       `np.random.default_rng([seed, PLANT_STREAM] if PLANT_STREAM else seed)`, PLANT_STREAM a new world constant on
       the clone only, default 0 (= the HEAD path; world.py itself is not written). Specs PLANT_STREAM_1 {PLANT_STREAM:
       1} and PLANT_STREAM_2 {PLANT_STREAM: 2}, at all 16 seeds, TGT and KA: 64 jobs, plus 4 check jobs (head/ and
       edit/ base at seed 0, TGT and KA). One worker, nice 10, one BLAS thread (about 1 h). Resumable from kept
       records. INERT BY CONSTRUCTION: no mechanism and no constant changes; the main stream is a different, independent
       key of the same generator, so the world is the base's distribution and the expected change in every statistic is
       0 over seeds. WHAT "INDEPENDENT" COVERS: the main stream only. The side streams keyed on the seed (seed + 77xx,
       [seed, 2201], [seed, 4141], ...) stay the base's, so a stream inert is not independent of the base; the J1 rule
       counts leans and assumes no independence, as before. Stream keys [seed, 1] and [seed, 2] are used by no other
       generator in the frozen tree.
  CHECKS, ALL BEFORE ANY SCORE (`python3 diag/joint_fit.py check5` writes out/joint-fit/checks-a5.json; `run5`
       refuses to score unless that file exists, is current and passes). Each failing check makes J1 FAIL.
       (i) lab-stream's head tree hash equals the frozen clone's (records-8seed/lab.json) and the inert clone's
       (records-inert/lab.json), in an earlier commit. (ii) flags off (edit/ base) digest-equals head/ base at seed 0,
       TGT and KA. (iii) lab-stream's head/ base at seed 0 digest-equals the kept frozen-clone base record at seed 0,
       TGT and KA, and every lab-stream job's readout dict equals the kept seed-0 record's. (iv) at EVERY one of the 16
       seeds, TGT and KA, the four J1 inerts (PLANT_DRAW from records-8seed/ + records-16seed/, PLANT_DRAW_3 from
       records-inert/, PLANT_STREAM_1 and _2 from records-stream/) differ in digest from the base and from each other.
       REPLACEMENT, STATED IN ADVANCE: a stream inert that equals the base or another J1 inert at any seed (TGT or KA)
       is replaced by the next unused stream id, in order PLANT_STREAM_3, _4, _5, _6, run at all 16 seeds (32 jobs
       each) and checked by (iv) again; if _6 is used without two stream inerts passing, J1 FAILS. (PLANT_DRAW and
       PLANT_DRAW_3 already pass (iv) against each other and the base; if a stream inert collided with either, the
       stream inert is the one replaced.) PLANT_DRAW_2 is not a J1 inert: it is scored beside and decides nothing.
  THE FLOORS, in Amendment 4's order and with its rules, with these inerts:
    J1 over FOUR inert rivals: PLANT_DRAW, PLANT_DRAW_3, PLANT_STREAM_1, PLANT_STREAM_2 (or their replacements), each
       scored against the base on the primary set (33 + KA, run 4's R in S). PASS: at most ONE of the four reads a
       LEAN (either way) at 95%, checks (i)-(iv) pass, and the inert advice is not MATTERS (the first run's JA stands).
       (At J4's per-draw lean rate of about .065, two or more leans of four has probability about .023.)
    C1 and H as Amendment 4 and 4a, over the same four inerts (each term's lambda and kappa from 4 x 16 per-seed
       changes, its reference from Gaussian draws with the term's 4 x 4 correlation across the inerts; the
       leave-one-out lambda over the other three). J2 power and J4: the synthetic per-term SD is the root mean over the
       four J1 inerts of their per-seed variances. J0, J2, J3, the detection curve and JA: unchanged (PLANT_DRAW's
       records carry the plant).
    REPORTED ONLY, DECIDES NOTHING: PLANT_DRAW_2's score; each inert's per-seed correlation with the base over the 33
       targets (median over terms), so the stream inerts' looser tie to the base is measured, not assumed.
  WHAT PASSING MEANS. A floor that passes (H1, or H2 with calibrated floors passing) says: on four real null worlds,
       two of them on an independent main stream, the instrument leans no more often than its stated rate; it sees the
       first run's plant in absolute size with the right sign; and its synthetic power and false rate hold. It does not
       say any rival is right or wrong. Then the 14 OPEN rivals' joint labels ARE READ under the registered rules
       (Amendment 3's published sizes primary, ka_sensitivity_A0 beside; the extended set and its BASE OUTSIDE flags
       beside; the independence form beside): the 11 world rivals from their 16-seed records already kept (no rival job
       is rerun), value/R4-reliability, peers/nominations-not-help and estimation/class-prior as in Amendment 2. Each
       rival's state becomes "OPEN: <joint> / <advice>" with its next actions (PLAYBOOK 12.0), rows 144-157 are updated,
       and missing_switches.py's table guard must still pass. A LEAN TO BASE carries the registered caveat (the base
       was tuned on these targets; read at the base's constants, not refitted): it is not TESTED: DISFAVOURED.
  IF IT FAILS: the floor, C1 and the curve are reported, every joint label stays NOT READ, and the next step is a
       fix-queue row (no sink). The earlier outputs are not overwritten; this run writes result-16seed-a5.json.

RUN. python3 diag/joint_fit.py rerun   (J1's 24 jobs; needs RSCREEN_SCRATCH; resumable)
     python3 diag/joint_fit.py rerun8  (Amendment 2's 192 jobs, records kept; needs RSCREEN_SCRATCH; resumable)
     python3 diag/joint_fit.py run8    (Amendment 2: floors, then the 14 -> out/joint-fit/result-8seed.json)
     python3 diag/joint_fit.py run     (floors, then every rival -> out/joint-fit/result.json)
     python3 diag/joint_fit.py rerun16 (Amendment 4's 282 jobs on two clones, records kept; needs RSCREEN_SCRATCH)
     python3 diag/joint_fit.py run16   (Amendment 4: checks, floors, C1, then the 14 -> out/joint-fit/result-16seed.json)
     python3 diag/joint_fit.py rerun5  (Amendment 5's 68 jobs on lab-stream, records kept; needs RSCREEN_SCRATCH)
     python3 diag/joint_fit.py check5  (Amendment 5's checks (i)-(iv), before any score -> out/joint-fit/checks-a5.json)
     python3 diag/joint_fit.py run5    (Amendment 5: floors over four inerts, C1, then the 14 -> result-16seed-a5.json)
Compute: nice 10, one worker, one BLAS thread. No pinned file (world.py, patterns.py, simulator-statistic files,
flight2_*, rival_screen.py's logic), mechanisms.yaml, targets.yaml or target_registry.py is written; rival_screen's
functions are imported, not changed.
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
RS_OUT = HERE / "out" / "rival-screen"
OUT = HERE / "out" / "joint-fit"
SEEDS = (0, 1, 2, 3)
N = 4
DISC = 0.25            # run 4's structural discrepancy fraction
SIGN_ONLY_SD = 0.20    # judgement: the scale of an unprinted known-answer size
NDRAW = 20000
RNG = 20261116
EVA_KEYS = ["E1", "E2", "E3", "E6", "E7", "E8", "E9", "E10"]
ADV_FRAC = 0.25
K = 3.0
FOCUS = ["discrimination/none", "options/misconception-only", "attribution/error-run-quitting",
         "goals/no-harvest-link", "coupling/no-intrinsic-growth", "summer/use", "transfer/no-span",
         "lesson/curriculum-ceiling", "item-memory/none", "discrimination/spacing-only", "discussion/confidence-only",
         "value/R4-reliability", "peers/nominations-not-help", "estimation/class-prior"]
SIGN_ONLY = {"B6_novice": "+", "B6_reversal": "-", "B7": "+", "B8": "-or0"}
SIZED = ["B1", "B2", "B3", "B4", "B5"]
SENS_PUB = {"B2": (0.62, 0.32, 0.25), "B1": (0.69, 0.06, 0.25)}
T3 = 3.182446305284263  # t(.975, 3)


# ------------------------------------------------------------------------------------------------ inputs
def load_inputs():
    scr = json.loads((RS_OUT / "screen.json").read_text())
    am = json.loads((RS_OUT / "amend3.json").read_text())
    sys.path.insert(0, str(WM))
    from lab.clone_lab import fit_config_bands
    bands = fit_config_bands(WM)
    # run 4's records and the rival screen hold only each row's own key; a band read on another key
    # (V8E_r_value_pre on _gc4) cannot be scored from them, so the fit refuses rather than reading the plain key on it
    rows = json.loads((WM / "emulator" / "fit-config.json").read_text())["rows"]
    moved = {k: r["readout_key"] for k, r in rows.items() if r.get("readout_key", k) != k}
    if moved:
        raise SystemExit(f"joint_fit: refused: {moved} are banded on another key, which run 4's records and the rival "
                         "screen do not hold; re-run them on that key first (work queue row 259)")
    os.environ.setdefault("KA_SCRATCH", "/nonexistent-ka-unused")
    sys.path.insert(0, str(HERE))
    import known_answers as KA
    import yaml
    ents = {e["key"]: e for e in __import__("targets_files").load(WM)["entries"]}
    tbands = {k: [float(x) for x in e["band"]] for k, e in ents.items()
              if isinstance(e.get("band"), (list, tuple)) and len(e["band"]) == 2}
    return scr, am, bands, KA.PUBLISHED, tbands


def target_corr(keys):
    """Within-point seed residual correlation of the 33 targets, run 4 replicated points, Ledoit-Wolf shrunk."""
    from sklearn.covariance import LedoitWolf
    rows = json.loads((WM / "emulator" / "out" / "v4" / "runs.json").read_text())["rows"]
    g = {}
    for x in rows:
        g.setdefault(x["point"], []).append(x)
    res = []
    for p, v in g.items():
        if len(v) < 2:
            continue
        Y = np.array([[x["y"][k] for k in keys] for x in v], float)
        res.append((Y - Y.mean(0)) * math.sqrt(len(v) / (len(v) - 1)))
    Rr = np.vstack(res)
    Z = Rr / Rr.std(0, ddof=0)
    C = LedoitWolf(assume_centered=True).fit(Z).covariance_
    d = np.sqrt(np.diag(C))
    return C / np.outer(d, d), {"points": sum(1 for v in g.values() if len(v) > 1), "rows": int(len(Rr))}


# ------------------------------------------------------------------------------------------------ terms
class Term:
    """One readout term. kind: 'mid' (Gaussian about a centre z), 'half' (zero inside a half-line band, distance
    outside). h, c: base mean and change; se_h, se_c: their SEs; var: the fixed band + discrepancy variance."""

    def __init__(self, name, group, kind, h, c, se_h, se_c, var, z=None, lo=-math.inf, hi=math.inf, identical=False,
                 base_outside=False):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    def num(self, x):
        if self.kind == "mid":
            return x - self.z
        return np.where(x < self.lo, x - self.lo, np.where(x > self.hi, x - self.hi, 0.0))


def tgt_terms(rows, bands, override=None, n=None):
    n = n or N
    out = []
    for k in sorted(rows):
        r = dict(rows[k])
        if override and k in override:
            r.update(override[k])
        lo, hi = bands[k]
        hw = (hi - lo) / 2
        s = r["head_seed_sd"]
        out.append(Term(k, "tgt", "mid", r["head"], r["change"], s / math.sqrt(n), r["paired_se"],
                        (hw / 2) ** 2 + (DISC * hw) ** 2 + s ** 2 / n, z=(lo + hi) / 2, identical=r.get("identical", False)))
    return out


def ka_terms(ka, pub, sens=False, sens_pub=None):
    out = []
    for b in SIZED + list(SIGN_ONLY):
        if b not in ka:
            continue
        r = ka[b]
        h, seg = r["base"]["g"], r["base"]["se_g"]
        c, sec = r["change_g"]["mean"], r["change_g"]["se"]
        if b in SIZED:
            sp_ = SENS_PUB if sens_pub is None else sens_pub
            gp, sp, wd = (sp_.get(b) or pub[b][:3]) if sens else pub[b][:3]
            out.append(Term(b, "ka", "mid", h, c, seg, sec, sp ** 2 + wd ** 2 + seg ** 2, z=gp,
                            identical=r.get("identical", False)))
        else:
            sg = SIGN_ONLY[b]
            lo, hi = (0.0, math.inf) if sg == "+" else (-math.inf, 0.0)
            out.append(Term(b, "ka", "half", h, c, seg, sec, SIGN_ONLY_SD ** 2 + seg ** 2, lo=lo, hi=hi,
                            identical=r.get("identical", False)))
    return out


def band_term(name, lo, hi, h, c, s_seed, se_c, group="ext"):
    s2 = (s_seed ** 2 / N) if s_seed is not None else se_c ** 2
    se_h = math.sqrt(s2)
    outside = not (lo <= h <= hi)
    if math.isfinite(lo) and math.isfinite(hi):
        hw = (hi - lo) / 2
        return Term(name, group, "mid", h, c, se_h, se_c, (hw / 2) ** 2 + (DISC * hw) ** 2 + s2, z=(lo + hi) / 2,
                    base_outside=outside)
    a = lo if math.isfinite(lo) else hi
    return Term(name, group, "half", h, c, se_h, se_c, (DISC * abs(a)) ** 2 + s2, lo=lo, hi=hi, base_outside=outside)


# ------------------------------------------------------------------------------------------------ the score
def score(terms, R=None, rng_seed=RNG, ndraw=NDRAW, shift=None, tscale=True, ps=None, cscale=None):
    """L = -(Q(rival) - Q(base)) / 2 with a bias-corrected parametric 95% interval. R: correlation among the 'tgt'
    terms (in the order given), None = independence. shift: added to every c (planted floors).
    ps (Amendment 2): (U, D), per-seed base values and paired changes, shape (n seeds, terms); a column of NaN marks a
    term with no per-seed record (drawn Gaussian from its se_h, se_c). With ps the draws are ndraw paired-seed
    resamples, the same seed indices for every term, deviations scaled by sqrt(n / (n - 1)).
    cscale (Amendment 4, H2): an optional per-term factor on the change deviations; None = the registered path."""
    if not terms or all(t.identical for t in terms):
        return {"L": 0.0, "ci95": [0.0, 0.0], "identical": True, "n_terms": len(terms)}
    h = np.array([t.h for t in terms])
    c = np.array([t.c for t in terms]) + (0 if shift is None else shift)
    seh = np.array([t.se_h for t in terms])
    sec = np.array([t.se_c for t in terms])
    var = np.array([t.var for t in terms])
    tg = np.array([t.group == "tgt" for t in terms])
    m = len(terms)
    Rm = np.eye(m)
    if R is not None and tg.sum() > 1:
        idx = np.where(tg)[0]
        Rm[np.ix_(idx, idx)] = R
    # total variance: band/discrepancy diagonal + seed covariance of the base mean ('var' holds its diagonal seed part)
    band_part = var - seh ** 2
    S = np.diag(band_part) + np.outer(seh, seh) * Rm
    P = np.linalg.inv(S)
    mid = np.array([t.kind == "mid" for t in terms])

    def nums(x):
        out = np.empty_like(x)
        for j, t in enumerate(terms):
            out[..., j] = t.num(x[..., j])
        return out

    def Q(x):
        r = nums(x)
        return np.einsum("...i,ij,...j->...", r, P, r)

    def dq(hh, cc):
        return Q(hh + cc) - Q(hh)
    dq_hat = float(dq(h[None], c[None])[0])
    rng = np.random.default_rng(rng_seed)
    if ps is None:
        Lc = np.linalg.cholesky(Rm + 1e-12 * np.eye(m))
        zc = rng.standard_normal((ndraw, m)) @ Lc.T
        zh = rng.standard_normal((ndraw, m)) @ Lc.T
        kc = np.sqrt(3 / rng.chisquare(3, (ndraw, m))) if tscale else 1.0
        kh = np.sqrt(3 / rng.chisquare(3, (ndraw, m))) if tscale else 1.0
        cs = c + zc * sec * kc
        hs = h + zh * seh * kh
    else:
        U, D = (np.asarray(a, float) for a in ps)
        n = U.shape[0]
        f = math.sqrt(n / (n - 1))
        has = ~(np.isnan(U).any(0) | np.isnan(D).any(0))
        idx = rng.integers(0, n, (ndraw, n))
        Uz, Dz = np.where(has, U, 0.0), np.where(has, D, 0.0)
        du = Uz[idx].mean(1) - Uz.mean(0)
        dd = Dz[idx].mean(1) - Dz.mean(0)
        gh = rng.standard_normal((ndraw, m)) * seh
        gc = rng.standard_normal((ndraw, m)) * sec
        hs = h + np.where(has, f * du, gh)
        cs = c + np.where(has, f * dd, gc) * (1.0 if cscale is None else np.asarray(cscale, float))
    d = dq(hs, cs)
    est = 2 * dq_hat - d.mean()
    lo_, hi_ = est - (np.quantile(d, .975) - d.mean()), est - (np.quantile(d, .025) - d.mean())
    # per-term contribution (diagonal approximation, for reading only)
    rb, rr = nums(h[None])[0], nums((h + c)[None])[0]
    contrib = {t.name: float(-(rr[j] ** 2 - rb[j] ** 2) / (2 * S[j, j])) for j, t in enumerate(terms)}
    top = sorted(contrib.items(), key=lambda kv: -abs(kv[1]))[:5]
    Ib = rb / np.sqrt(np.diag(S))
    Ir = rr / np.sqrt(np.diag(S))
    est_m = 2 * dq_hat - np.median(d)  # Amendment 1: median bias correction, reported beside
    return {"L": float(-est / 2), "ci95": [float(-hi_ / 2), float(-lo_ / 2)], "L_raw": float(-dq_hat / 2),
            "L_med": float(-est_m / 2),
            "ci95_med": [float(-(est_m - (np.quantile(d, .025) - np.median(d))) / 2),
                         float(-(est_m - (np.quantile(d, .975) - np.median(d))) / 2)],
            "log10_weight": float(-est / 2 / math.log(10)), "null_sd": float(d.std() / 2),
            "top_terms": [[k, round(v, 3)] for k, v in top], "n_terms": m,
            "max_abs_I_base": float(np.abs(Ib).max()), "max_abs_I_rival": float(np.abs(Ir).max()),
            "worst_base": terms[int(np.abs(Ib).argmax())].name, "worst_rival": terms[int(np.abs(Ir).argmax())].name}


def joint_label(s):
    if s.get("identical"):
        return "IDENTICAL (CANNOT TELL)"
    lo, hi = s["ci95"]
    return "DATA LEAN TO RIVAL" if lo > 0 else ("DATA LEAN TO BASE" if hi < 0 else "CANNOT TELL")


def advice(eva, flags):
    if not eva:
        return {"label": "ADVICE NOT READ", "rows": {}}
    rows, matters, inside = {}, list(flags or []), True
    spread, spread_hi = 0.0, 0.0
    for c in EVA_KEYS:
        v = eva[c]
        S = max(abs(v["base"]["mean"]), 3 * v["base"]["se"])
        ch = v["change"]
        rho = ch["mean"] / S if S > 0 else 0.0
        ci = [ch["ci95"][0] / S, ch["ci95"][1] / S] if S > 0 else [0.0, 0.0]
        clear = ch["se"] > 0 and abs(ch["mean"]) >= K * ch["se"]
        if clear and abs(rho) >= ADV_FRAC:
            matters.append(f"SIZE {c} (rho {rho:+.2f})")
        if not (ci[0] > -ADV_FRAC and ci[1] < ADV_FRAC):
            inside = False
        rows[c] = {"base": v["base"]["mean"], "scale": S, "change": ch["mean"], "se": ch["se"], "rho": rho,
                   "rho_ci95": ci, "clear_k3": bool(clear)}
        spread = max(spread, abs(rho))
        spread_hi = max(spread_hi, abs(ci[0]), abs(ci[1]))
    lab = "MATTERS FOR ADVICE" if matters else ("DOES NOT" if inside else "ADVICE UNRESOLVED")
    return {"label": lab, "why": matters, "spread": spread, "spread_ci_hi": spread_hi, "rows": rows}


NEXT = {
    "DATA LEAN TO BASE": "refit: stage 3 history matching with the rival as a switch (its dials varied); carry exp(L) "
                         "as its weight (the base was tuned on these spent targets, so the lean is partly the tuning)",
    "DATA LEAN TO RIVAL": "stage 3 history matching with the rival as a switch; review as a candidate fix (stage 2 "
                          "side effects)",
    "CANNOT TELL": "NEEDS A TARGET OR A DESIGN: its signature statistic to the data-expert as a candidate target; a "
                   "discriminating-design search (stage 5)",
    "IDENTICAL (CANNOT TELL)": "NEEDS A TARGET OR A DESIGN: nothing scored differs from the base; its signature to the "
                               "data-expert; a discriminating-design search (stage 5)",
    "MATTERS FOR ADVICE": "rival ensemble with a discriminating-design search (stages 4-5)",
    "DOES NOT": "candidate for SETTLED FOR ADVICE: confirm the spread over run 4's 8 configurations, then settle",
    "ADVICE UNRESOLVED": "EVA at n 8 seeds to narrow the advice interval",
    "ADVICE NOT READ": "build the readout that lets advice see it (close the loop for an estimator form; the implied "
                       "world for a reading)",
}


# ------------------------------------------------------------------------------------------------ the rerun (J1)
def rerun():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    lab, _ = RS._lab()
    R = RS.readouts()
    js = []
    for k in ("TGT", "KA", "EVA"):
        js += RS.jobs(lab, R[k], "head", "base", SEEDS) + RS.jobs(lab, R[k], "edit", "PLANT_DRAW", SEEDS)
    r = lab.run(js, workers=1, nice=10, quiet=True)
    print("rerun:", r["done"], "done,", len(r["failed"]), "failed", flush=True)
    for f in r["failed"]:
        print("  FAILED", f)
    rec = {"label": "the inert rival PLANT_DRAW and the head base, rerun for joint_fit's floor J1 (spent seeds)",
           "commit": lab.meta["commit"]}
    for k in ("TGT", "KA", "EVA"):
        rec[k] = {"base": {str(x["seed"]): x["stats"] for x in lab.load(R[k], "head", "base", SEEDS)},
                  "inert": {str(x["seed"]): x["stats"] for x in lab.load(R[k], "edit", "PLANT_DRAW", SEEDS)}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "null-rerun.json").write_text(json.dumps(rec, indent=1, default=float))
    print("wrote", OUT / "null-rerun.json")


# ------------------------------------------------------------------------------------------------ Amendment 2: the 8-seed rerun
SEEDS8 = tuple(range(8))
WORLD11 = [r for r in FOCUS if r not in ("value/R4-reliability", "peers/nominations-not-help", "estimation/class-prior")]
REC8 = OUT / "records-8seed"


def lab8():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab
    scr = os.environ.get("RSCREEN_SCRATCH")
    assert scr, "set RSCREEN_SCRATCH"
    return Lab(Path(scr) / "lab", keep=REC8)


sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
def rerun8():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    lab = lab8()
    assert lab.meta["commit"].startswith(layout.history('an earlier commit')), lab.meta["commit"]
    R = RS.readouts()
    specs = [("head", "base"), ("edit", "PLANT_DRAW")] + [("edit", RS.spec_name(r)) for r in WORLD11]
    js = []
    for tree, sp in specs:
        for k in ("TGT", "KA"):
            js += RS.jobs(lab, R[k], tree, sp, SEEDS8)
    print(len(js), "jobs", flush=True)
    r = lab.run(js, workers=1, nice=10, quiet=False)
    print("rerun8:", r["done"], "done,", len(r["failed"]), "failed", flush=True)
    for f in r["failed"]:
        print("  FAILED", f, flush=True)


def inert_records(nr, bands):
    """The inert rerun collated with rival_screen's own comparison code."""
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.insert(0, str(WM))
    from lab.clone_lab import side_effects
    os.environ.setdefault("KA_SCRATCH", "/nonexistent-ka-unused")
    import known_answers as KA
    tb = {int(s): v for s, v in nr["TGT"]["base"].items()}
    ti = {int(s): v for s, v in nr["TGT"]["inert"].items()}
    rows = side_effects(tb, ti, keys=sorted(bands), bands=bands)["rows"]
    kb = {int(s): v for s, v in nr["KA"]["base"].items()}
    ki = {int(s): v for s, v in nr["KA"]["inert"].items()}
    ka, _, _ = RS.ka_compare(KA, kb, ki)
    eb = {int(s): v for s, v in nr["EVA"]["base"].items()}
    ei = {int(s): v for s, v in nr["EVA"]["inert"].items()}
    eva, flags, _ = RS.eva_compare(eb, ei)
    return rows, ka, eva, flags, (tb, ti, eb, ei)


# ------------------------------------------------------------------------------------------------ run
def run():
    scr, am, bands, pub, tbands = load_inputs()
    keys = sorted(bands)
    R, rinfo = target_corr(keys)
    res = {"label": "development evidence on spent seeds and targets; a joint graded fit from recorded aggregates",
           "corr": {"source": "emulator/out/v4/runs.json within-point residuals, Ledoit-Wolf", **rinfo,
                    "max_abs_offdiag": float(np.abs(R - np.eye(len(keys))).max())}}
    # ---------------- floors
    fl = {}
    nr_path = OUT / "null-rerun.json"
    nr = json.loads(nr_path.read_text())
    rows0, ka0, eva0, flags0, (tb, ti, eb, ei) = inert_records(nr, bands)
    any_r = next(iter(scr["rivals"].values()))["tgt_rows"]
    repro = all(abs(rows0[k]["head"] - any_r[k]["head"]) < 1e-12 for k in keys)
    fl["J1_head_reproduces_screen"] = repro
    t0 = tgt_terms(rows0, bands)
    k0 = ka_terms(ka0, pub)
    # J0
    tb0 = [Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, 0.0, t.var, z=t.z, lo=t.lo, hi=t.hi, identical=True) for t in t0 + k0]
    s0 = score(tb0, R)
    fl["J0_base_vs_base"] = {"score": s0, "label": joint_label(s0), "pass": s0["L"] == 0.0}
    # J1
    s1 = score(t0 + k0, R)
    s1i = score(t0 + k0, None)
    adv1 = advice(eva0, flags0)
    fl["J1_inert"] = {"score": s1, "label": joint_label(s1), "independence": s1i, "label_indep": joint_label(s1i),
                      "targets_only": score(t0, R), "ka_only": score(k0, None), "advice": adv1["label"],
                      "advice_spread": adv1["spread"],
                      "pass": joint_label(s1) == "CANNOT TELL" and adv1["label"] != "MATTERS FOR ADVICE"}
    # J2/J3: plant on the 6 targets with the largest base |I|
    Ib = {t.name: abs(t.num(np.array(t.h))) / math.sqrt(t.var) for t in t0}
    pick = sorted(Ib, key=lambda k: -Ib[k])[:6]
    allt = t0 + k0
    sh_t = np.zeros(len(allt))
    for j, t in enumerate(allt):
        if t.name in pick and t.group == "tgt":
            sh_t[j] = -np.sign(t.h - t.z) * 2.0 * t.se_c
    sT, sA = score(allt, R, shift=sh_t), score(allt, R, shift=-sh_t)
    vis = abs(sT["L"] - s1["L"]) >= 2 * s1["null_sd"]
    fl["J2_plant_toward"] = {"targets": pick, "shift_in_SE": 2.0, "score": sT, "label": joint_label(sT),
                             "visible": bool(vis), "pass": bool(vis) and joint_label(sT) == "DATA LEAN TO RIVAL"}
    fl["J3_plant_away"] = {"score": sA, "label": joint_label(sA),
                           "pass": joint_label(sA) == "DATA LEAN TO BASE" and sT["L"] > 0 > sA["L"]}
    # power and null false rate (synthetic: c = shift + noise about zero)
    syn = []
    for t in allt:
        syn.append(Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, t.se_c, t.var, z=t.z, lo=t.lo, hi=t.hi))
    rng = np.random.default_rng(RNG + 1)
    m = len(syn)
    Rm = np.eye(m)
    idx = [j for j, t in enumerate(syn) if t.group == "tgt"]
    Rm[np.ix_(idx, idx)] = R
    Lc = np.linalg.cholesky(Rm + 1e-12 * np.eye(m))
    sec = np.array([t.se_c for t in syn])

    def rate(shift, nsim=2000, ndraw=2000, tscale=True):
        hits = {"rival": 0, "base": 0}
        for i in range(nsim):
            z = (rng.standard_normal(m) @ Lc.T) * sec * (np.sqrt(3 / rng.chisquare(3, m)) if tscale else 1.0)
            for j, t in enumerate(syn):
                t.c = float(shift[j] + z[j])
            lab_ = joint_label(score(syn, R, rng_seed=RNG + 2 + i, ndraw=ndraw, tscale=tscale))
            if lab_ == "DATA LEAN TO RIVAL":
                hits["rival"] += 1
            elif lab_ == "DATA LEAN TO BASE":
                hits["base"] += 1
        return {k: v / nsim for k, v in hits.items()}
    pw = rate(sh_t)
    nl = rate(np.zeros(m))
    fl["J2_power"] = {"rate_lean_rival": pw["rival"], "pass": pw["rival"] >= .80}
    fl["J4_null_false_rate"] = {**nl, "lean_either": nl["rival"] + nl["base"], "pass": nl["rival"] + nl["base"] <= .10}
    # Amendment 1 (a): the instrument's detection size, reported; decides nothing
    curve = {}
    for tsc in (True, False):
        nm = "t3_noise" if tsc else "gaussian_known_se"
        curve[nm] = {}
        for k_ in (2.0, 3.0, 4.0, 6.0):
            r_ = rate(sh_t * k_ / 2.0, nsim=500, ndraw=1000, tscale=tsc)
            curve[nm][str(k_)] = r_["rival"]
        curve[nm]["null_lean_either"] = sum(rate(np.zeros(m), nsim=500, ndraw=1000, tscale=tsc).values())
    fl["A1_detection_curve"] = {"plant": "the J2 plant (6 targets toward their midpoints), shift in paired SE per target",
                                "rate_lean_rival": curve}
    # JA
    eva_pl = dict(eva0)
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    bE3 = abs(np.mean([eb[s]["E3"] for s in eb]))
    ei2 = {s: {**v, "E3": v["E3"] + .5 * bE3} for s, v in ei.items()}
    evp, flp, _ = RS.eva_compare(eb, ei2)
    advp = advice(evp, flp)
    fl["JA_advice"] = {"plant_label": advp["label"], "inert_label": adv1["label"],
                       "pass": advp["label"] == "MATTERS FOR ADVICE" and adv1["label"] != "MATTERS FOR ADVICE"}
    floor_ok = all(fl[k]["pass"] for k in ("J1_inert", "J2_plant_toward", "J3_plant_away", "J2_power", "J4_null_false_rate")) \
        and fl["J0_base_vs_base"]["pass"] and repro
    res["floors"] = fl
    res["floor_ok"] = bool(floor_ok)
    res["advice_floor_ok"] = bool(fl["JA_advice"]["pass"])
    print(json.dumps({k: (v.get("pass") if isinstance(v, dict) else v) for k, v in fl.items()}), flush=True)
    # ---------------- rivals
    cls = am["classes"]
    exprs = am["expressibility"]
    new8 = am["new8"]
    out = {}
    world = dict(scr["rivals"])
    world["self-concept/suppression-artefact"] = {"tgt_rows": new8["self-concept/suppression-artefact"]["tgt_rows"],
                                                  "ka": new8["self-concept/suppression-artefact"]["ka"],
                                                  "eva": new8["self-concept/suppression-artefact"]["eva"],
                                                  "flags": {"advice": new8["self-concept/suppression-artefact"]["eva_flags"]}}
    base_rows = next(iter(scr["rivals"].values()))["tgt_rows"]
    ident_rows = {k: {**v, "edit": v["head"], "change": 0.0, "paired_se": 0.0, "identical": True} for k, v in base_rows.items()}
    ident_ka = {b: {**v, "change_g": {"mean": 0.0, "se": 0.0}, "identical": True} for b, v in ka0.items()}

    def ext_terms(rid):
        e = exprs.get(rid) or {}
        sig = e.get("signature")
        if not sig or e.get("readout") != "SIG" or sig in bands or sig not in tbands or e.get("base_mean") is None:
            return []
        lo, hi = tbands[sig]
        return [band_term(sig, lo, hi, e["base_mean"], e["rival_mean"] - e["base_mean"], e["base_seed_sd"],
                          e["paired_se"])]

    for rid in list(cls):
        c = cls[rid]["class"]
        rec = {"class": c, "focus": rid in FOCUS}
        sets = {}
        if rid in world:
            w = world[rid]
            tt = tgt_terms(w["tgt_rows"], bands)
            kk = ka_terms(w.get("ka") or {}, pub)
            ks = ka_terms(w.get("ka") or {}, pub, sens=True)
            ex = ext_terms(rid)
            sets = {"primary": tt + kk, "targets_only": tt, "ka_only": kk, "extended": tt + kk + ex,
                    "ka_sensitivity_B1_B2": tt + ks}
            rec["ka_note"] = None if kk else "KA NOT APPLICABLE (screen Amendment 2): primary = targets only"
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "lo": t.lo if t.kind == "half" else None,
                                      "band": tbands[t.name], "base_outside": t.base_outside} for t in ex]
            adv = advice(w.get("eva"), (w.get("flags") or {}).get("advice"))
        elif rid == "summer/measurement-artefact":
            n = new8[rid]["P13_immediate_vs_dated"]
            ov = {"P13_summer_loss": {"change": n["mean"], "paired_se": n["se"], "identical": False}}
            tt = tgt_terms(ident_rows, bands, override=ov)
            kk = ka_terms(ident_ka, pub)
            sets = {"primary": tt + kk, "targets_only": tt, "extended": tt + kk}
            adv = {"label": "ADVICE NOT READ", "rows": {}}
        elif rid == "peers/nominations-not-help":
            n = new8[rid]
            ex = []
            for key, ch in (("M4_reciprocity", "change_recip"), ("M4_density", "change_density")):
                lo, hi = tbands[key]
                ex.append(band_term(key, lo, hi, n[key]["help"], n[ch]["mean"], None, n[ch]["se"]))
            tt = tgt_terms(ident_rows, bands)
            kk = ka_terms(ident_ka, pub)
            sets = {"primary": tt + kk, "extended": tt + kk + ex}
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "band": tbands[t.name],
                                      "base_outside": t.base_outside} for t in ex]
            adv = {"label": "ADVICE NOT READ", "rows": {}}
        elif rid.startswith("estimation/"):
            eb_ = new8["estimation"]["base"]
            key, sgn = {"estimation/class-prior": ("LL_gain_CP", 1), "estimation/per-learner-dynamics": ("LL_gain_PL", 1),
                        "estimation/nonlinear-link": ("LL_gain_NL", 1),
                        "estimation/low-dimensional-state": ("LL_gain_LD", -1)}[rid]
            g = eb_[key]
            L = sgn * g["mean"]
            ci = sorted([sgn * (g["mean"] - T3 * g["se"]), sgn * (g["mean"] + T3 * g["se"])])
            sl = {"L": L, "ci95": ci, "unit": "nats per held-out answer (E3F, base world)", "statistic": key}
            rec["estimator_score"] = {**sl, "label": joint_label(sl)}
            sets = {"primary": []}
            adv = {"label": "ADVICE NOT READ", "rows": {}}
        else:  # IS THE BASE, value/R4-reliability (shared world and reading)
            sets = {"primary": []}
            adv = {"label": "ADVICE NOT READ" if rid == "value/R4-reliability" else "DOES NOT (identical)", "rows": {}}
        sc = {}
        for nm, ts in sets.items():
            s = score(ts, R)
            sc[nm] = {**s, "label": joint_label(s)}
        if "primary" in sets and sets["primary"]:
            si = score(sets["primary"], None)
            sc["primary_independence"] = {**si, "label": joint_label(si)}
        rec["scores"] = sc
        jl = rec.get("estimator_score", {}).get("label") or sc["primary"]["label"]
        if not floor_ok:
            jl = "NOT READ (joint floor failed)"
        al = adv["label"] if (res["advice_floor_ok"] or adv["label"].startswith("ADVICE NOT")) else "NOT READ (advice floor failed)"
        rec["joint"] = jl
        el = sc.get("extended", {}).get("label")
        rec["extended_label"] = el if (floor_ok or el is None) else f"NOT READ (joint floor failed; unread lead: {el})"
        rec["advice"] = {k: v for k, v in adv.items()}
        rec["advice_label"] = al
        rec["next_actions"] = [NEXT[x] for x in (jl, el, al.split(" (")[0]) if x in NEXT and floor_ok or x == al.split(" (")[0] and x in NEXT]
        if not floor_ok and not rid.startswith("estimation/") or (not floor_ok and rid.startswith("estimation/")):
            rec["next_actions"].insert(0, "joint fit with power: rerun TGT and KA with per-seed records kept, 8 seeds, "
                                          "then this script's rules unchanged (Amendment 1)")
        rec["next_actions"] = list(dict.fromkeys(rec["next_actions"]))
        if rid in FOCUS:
            rec["state"] = f"OPEN: {jl} / {al}"
        else:
            rec["state"] = c
            conflict = (("DISFAVOURED" in c and "LEAN TO RIVAL" in jl) or
                        (c.startswith("CANDIDATE FIX") and "LEAN TO BASE" in jl))
            if conflict:
                rec["state"] = f"{c}; CONFLICT with the joint fit ({jl}): re-read"
        out[rid] = rec
    res["rivals"] = out
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    print("wrote", OUT / "result.json")
    for rid in FOCUS + [r for r in out if r not in FOCUS]:
        r = out[rid]
        p = r["scores"].get("primary", {})
        e = r["scores"].get("extended", {})
        print(f"{rid:38s} {r['joint']:24s} L {p.get('L', 0):+9.2f} {p.get('ci95')}  ext {e.get('label')} "
              f"{e.get('L', float('nan')):+.2f}  | {r['advice_label']} spread {r['advice'].get('spread', float('nan')):.2f}")


# ------------------------------------------------------------------------------------------------ Amendment 2: run8
def _with_c(terms, c=None, scale_h=None):
    out = []
    for j, t in enumerate(terms):
        seh = t.se_h if scale_h is None else t.se_h * scale_h
        out.append(Term(t.name, t.group, t.kind, t.h, t.c if c is None else float(c[j]), seh, t.se_c,
                        t.var - t.se_h ** 2 + seh ** 2, z=t.z, lo=t.lo, hi=t.hi,
                        identical=False if c is not None else t.identical, base_outside=t.base_outside))
    return out


def pub_amend3(KA):
    """Amendment 3: run8's primary sizes (B1, B2 primary-checked) and its sensitivity set (the Amendment 2 values)."""
    a0 = KA.PUBLISHED_A0
    pub = {**a0, "B1": (0.69, KA._B1_SE, 0.25, "Rowland 2014 Table 1 (Amendment 3)"),
           "B2": (KA._B2_D, KA._B2_SE, 0.25, "Rohrer & Taylor 2007 p. 489 (Amendment 3)")}
    assert abs(pub["B1"][1] - .0638) < .001 and abs(pub["B2"][0] - .617) < .001 and abs(pub["B2"][1] - .324) < .001, pub
    return pub, {"B1": a0["B1"][:3], "B2": a0["B2"][:3]}


def build8(bt, rt, bk, rk, bands, pub, KA, RS, sens=False, sens_pub=None):
    """Terms at 8 seeds (side_effects and ka_compare, n = 8) and their per-seed (U, D) arrays."""
    from lab.clone_lab import side_effects
    seeds = sorted(set(bt) & set(rt))
    rows = side_effects(bt, rt, keys=sorted(bands), bands=bands)["rows"]
    tt = tgt_terms(rows, bands, n=len(seeds))
    nan = float("nan")
    U = [[nan if bt[s].get(t.name) is None else bt[s][t.name] for t in tt] for s in seeds]
    D = [[nan if (bt[s].get(t.name) is None or rt[s].get(t.name) is None) else rt[s][t.name] - bt[s][t.name]
          for t in tt] for s in seeds]
    kk, ka = [], {}
    if bk is not None:
        ka, _, _ = RS.ka_compare(KA, bk, rk)
        kk = ka_terms(ka, pub, sens, sens_pub)
        con = {c[0]: c for c in KA.CONTRASTS}
        for i, s in enumerate(seeds):
            gb = [RS._g1(KA, {"summary": bk[s]}, con[t.name]) for t in kk]
            gr = [RS._g1(KA, {"summary": rk[s]}, con[t.name]) for t in kk]
            U[i] += gb
            D[i] += [y - x for x, y in zip(gb, gr)]
    return tt, kk, np.array(U, float), np.array(D, float), rows, ka


def _ps(terms, U, D):
    """(U, D) padded with NaN columns for terms beyond the per-seed ones (no per-seed record)."""
    extra = len(terms) - U.shape[1]
    pad = np.full((U.shape[0], extra), np.nan)
    return np.hstack([U, pad]), np.hstack([D, pad])


def run8():
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    from lab.clone_lab import load_kept, side_effects
    import rival_screen as RS
    scr, am, bands, _pub_a0, tbands = load_inputs()
    import known_answers as KA
    pub, sens_a0 = pub_amend3(KA)
    keys = sorted(bands)
    R, rinfo = target_corr(keys)
    Rd = RS.readouts()

    def get(tree, sp, rd):
        return {r["seed"]: r["stats"] for r in load_kept(REC8, Rd[rd], tree, sp, SEEDS8)}
    base_t, base_k = get("head", "base", "TGT"), get("head", "base", "KA")
    assert sorted(base_t) == list(SEEDS8) and sorted(base_k) == list(SEEDS8), "base records incomplete"
    res = {"label": "development evidence on spent seeds and targets; joint_fit Amendment 2: 8 seeds, per-seed "
                    "records kept (out/joint-fit/records-8seed/), paired-seed resampling",
           "seeds": list(SEEDS8), "B": 4000, "f": math.sqrt(8 / 7),
           "published_primary_amendment3": {k: list(pub[k][:3]) for k in ("B1", "B2", "B3", "B4", "B5")},
           "published_sensitivity_A0": {k: list(v) for k, v in sens_a0.items()},
           "corr": {"source": "emulator/out/v4/runs.json within-point residuals, Ledoit-Wolf (in S only)", **rinfo}}
    # ---------------- reproduction of the screen at seeds 0-3
    s4 = (0, 1, 2, 3)
    any_r = next(iter(scr["rivals"].values()))
    rep = {}
    rb4 = side_effects({s: base_t[s] for s in s4}, {s: base_t[s] for s in s4}, keys=keys)["rows"]
    rep["base"] = all(rb4[k]["head"] == any_r["tgt_rows"][k]["head"] for k in keys)
    ka_b4, _, _ = RS.ka_compare(KA, {s: base_k[s] for s in s4}, {s: base_k[s] for s in s4})
    rep["base_ka"] = all(ka_b4[b]["base"]["g"] == any_r["ka"][b]["base"]["g"] for b in ka_b4)
    assert rep["base"] and rep["base_ka"], f"the 8-seed base does not reproduce the screen at seeds 0-3: {rep}"
    recs = {}
    for rid in ["PLANT_DRAW"] + WORLD11:
        sp = rid if rid == "PLANT_DRAW" else RS.spec_name(rid)
        rt, rk = get("edit", sp, "TGT"), get("edit", sp, "KA")
        recs[rid] = (rt, rk)
        if rid == "PLANT_DRAW":
            continue
        ok = sorted(rt) == list(SEEDS8) and sorted(rk) == list(SEEDS8)
        if ok:
            r4 = side_effects({s: base_t[s] for s in s4}, {s: rt[s] for s in s4}, keys=keys)["rows"]
            k4, _, _ = RS.ka_compare(KA, {s: base_k[s] for s in s4}, {s: rk[s] for s in s4})
            sr = scr["rivals"][rid]
            ok = all(r4[k]["edit"] == sr["tgt_rows"][k]["edit"] for k in keys) and \
                all(k4[b]["change_g"]["mean"] == sr["ka"][b]["change_g"]["mean"] for b in k4)
        rep[rid] = bool(ok)
    res["reproduces_screen_seeds_0_3"] = rep
    print("reproduction:", rep, flush=True)
    # ---------------- floors
    fl = {}
    pt, pk = recs["PLANT_DRAW"]
    assert sorted(pt) == list(SEEDS8) and sorted(pk) == list(SEEDS8), "inert records incomplete"
    t0, k0, U0, D0, _, _ = build8(base_t, pt, base_k, pk, bands, pub, KA, RS)
    allt = t0 + k0
    ps0 = (U0, D0)
    B = 4000
    z0 = [Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, 0.0, t.var, z=t.z, lo=t.lo, hi=t.hi, identical=True) for t in allt]
    s0 = score(z0, R, ndraw=B, ps=(U0, np.zeros_like(D0)))
    fl["J0_base_vs_base"] = {"score": s0, "label": joint_label(s0), "pass": s0["L"] == 0.0}
    s1 = score(allt, R, ndraw=B, ps=ps0)
    s1i = score(allt, None, ndraw=B, ps=ps0)
    first = json.loads((OUT / "result.json").read_text())
    adv_first = first["floors"]["JA_advice"]
    fl["J1_inert"] = {"score": s1, "label": joint_label(s1), "independence": s1i, "label_indep": joint_label(s1i),
                      "targets_only": score(t0, R, ndraw=B, ps=(U0[:, :len(t0)], D0[:, :len(t0)])),
                      "ka_only": score(k0, None, ndraw=B, ps=(U0[:, len(t0):], D0[:, len(t0):])),
                      "advice": adv_first["inert_label"],
                      "pass": joint_label(s1) == "CANNOT TELL" and adv_first["inert_label"] != "MATTERS FOR ADVICE"}
    Ib = {t.name: abs(t.num(np.array(t.h))) / math.sqrt(t.var) for t in t0}
    pick = sorted(Ib, key=lambda k: -Ib[k])[:6]
    sh = np.zeros(len(allt))
    for j, t in enumerate(allt):
        if t.name in pick:
            sh[j] = -np.sign(t.h - t.z) * 2.0 * t.se_c
    sT, sA = score(allt, R, ndraw=B, shift=sh, ps=ps0), score(allt, R, ndraw=B, shift=-sh, ps=ps0)
    vis = abs(sT["L"] - s1["L"]) >= 2 * s1["null_sd"]
    fl["J2_plant_toward"] = {"targets": pick, "shift_in_SE": 2.0, "shift": {allt[j].name: float(sh[j]) for j in np.nonzero(sh)[0]},
                             "score": sT, "label": joint_label(sT), "visible": bool(vis),
                             "pass": bool(vis) and joint_label(sT) == "DATA LEAN TO RIVAL"}
    fl["J3_plant_away"] = {"score": sA, "label": joint_label(sA),
                           "pass": joint_label(sA) == "DATA LEAN TO BASE" and sT["L"] > 0 > sA["L"]}
    # synthetic rivals: 8-seed samples of per-seed changes
    m = len(allt)
    Rm = np.eye(m)
    idx = [j for j, t in enumerate(allt) if t.group == "tgt"]
    Rm[np.ix_(idx, idx)] = R
    Lc = np.linalg.cholesky(Rm + 1e-12 * np.eye(m))
    sdD = D0.std(0, ddof=1)
    sdU = U0.std(0, ddof=1)
    rng = np.random.default_rng(RNG + 1)
    f8 = math.sqrt(D0.shape[0] / (D0.shape[0] - 1))

    def rate(shift, nsim, nb=1000, mode="gauss", U=None, scale_h=None):
        n = D0.shape[0]
        hits = {"rival": 0, "base": 0}
        for i in range(nsim):
            if mode == "gauss":
                E = (rng.standard_normal((n, m)) @ Lc.T) * sdD
            else:
                E = rng.choice([-1.0, 1.0], (n, 1)) * (D0 - D0.mean(0)) * f8
            Dm = shift + E
            Uu = U if U is not None else U0
            lab_ = joint_label(score(_with_c(allt, Dm.mean(0), scale_h), R, rng_seed=RNG + 2 + i, ndraw=nb, ps=(Uu, Dm)))
            if lab_ == "DATA LEAN TO RIVAL":
                hits["rival"] += 1
            elif lab_ == "DATA LEAN TO BASE":
                hits["base"] += 1
        return {k: v / nsim for k, v in hits.items()}
    pw = rate(sh, 2000)
    nl = rate(np.zeros(m), 2000)
    fl["J2_power"] = {"rate_lean_rival": pw["rival"], "pass": pw["rival"] >= .80}
    fl["J4_null_false_rate"] = {**nl, "lean_either": nl["rival"] + nl["base"], "pass": nl["rival"] + nl["base"] <= .10}
    sf = rate(np.zeros(m), 2000, mode="signflip")
    fl["A2b_signflip_null"] = {**sf, "lean_either": sf["rival"] + sf["base"]}
    print("floors so far:", {k: v.get("pass") for k, v in fl.items()}, flush=True)
    curve = {}
    for k_ in (2.0, 3.0, 4.0, 6.0):
        curve[str(k_)] = rate(sh * k_ / 2.0, 500)["rival"]
    curve["null_lean_either"] = sum(rate(np.zeros(m), 500).values())
    fl["A2a_detection_curve"] = {"plant": "the J2 plant (6 targets toward their midpoints), shift in 8-seed paired SE per "
                                          "target", "rate_lean_rival": curve}
    # (c) the first run's plant in absolute size (2 x the 4-seed paired SE of the first inert rerun) at n seeds
    nr = json.loads((OUT / "null-rerun.json").read_text())
    rows4, _, _, _, _ = inert_records(nr, bands)
    sh_abs = np.zeros(m)
    for j, t in enumerate(allt):
        if t.name in pick:
            sh_abs[j] = -np.sign(t.h - t.z) * 2.0 * rows4[t.name]["paired_se"]
    seedc = {"plant_in_8seed_SE": {allt[j].name: float(abs(sh_abs[j]) / allt[j].se_c) for j in np.nonzero(sh_abs)[0]}}
    LcU = np.linalg.cholesky(Rm + 1e-12 * np.eye(m))
    NSIM_C = 300
    for n in (8, 12, 16, 24, 32):
        r_ = {}
        for rep_ in range(2):  # plant, then the null at this n
            shift = sh_abs if rep_ == 0 else np.zeros(m)
            hh = {"rival": 0, "base": 0}
            for i in range(NSIM_C):
                Uu = U0.mean(0) + (rng.standard_normal((n, m)) @ LcU.T) * sdU
                E = (rng.standard_normal((n, m)) @ Lc.T) * sdD
                Dm = shift + E
                lab_ = joint_label(score(_with_c(allt, Dm.mean(0), math.sqrt(8 / n)), R, rng_seed=RNG + 9000 + i,
                                         ndraw=1000, ps=(Uu, Dm)))
                if lab_ == "DATA LEAN TO RIVAL":
                    hh["rival"] += 1
                elif lab_ == "DATA LEAN TO BASE":
                    hh["base"] += 1
            r_["power" if rep_ == 0 else "null_lean_either"] = (hh["rival"] if rep_ == 0 else hh["rival"] + hh["base"]) / NSIM_C
        seedc[str(n)] = r_
        print("seed count", n, r_, flush=True)
    fl["A2c_seed_count_absolute_plant"] = seedc
    fl["JA_advice"] = {**adv_first, "note": "EVA not rerun (Amendment 2): the first run's JA on the kept 4-seed inert EVA"}
    floor_ok = all(fl[k]["pass"] for k in ("J0_base_vs_base", "J1_inert", "J2_plant_toward", "J3_plant_away", "J2_power",
                                          "J4_null_false_rate"))
    res["floors"] = fl
    res["floor_ok"] = bool(floor_ok)
    res["advice_floor_ok"] = bool(adv_first["pass"])
    print(json.dumps({k: (v.get("pass") if isinstance(v, dict) else v) for k, v in fl.items()}), flush=True)
    # ---------------- the 14
    exprs = am["expressibility"]
    new8 = am["new8"]

    def ext_terms(rid):
        e = exprs.get(rid) or {}
        sig = e.get("signature")
        if not sig or e.get("readout") != "SIG" or sig in bands or sig not in tbands or e.get("base_mean") is None:
            return []
        lo, hi = tbands[sig]
        return [band_term(sig, lo, hi, e["base_mean"], e["rival_mean"] - e["base_mean"], e["base_seed_sd"],
                          e["paired_se"])]
    out = {}
    tb_id, kb_id, Ub, Db, _, _ = build8(base_t, base_t, base_k, base_k, bands, pub, KA, RS)
    for rid in FOCUS:
        fr = first["rivals"][rid]
        rec = {"class": fr["class"], "first_run_joint": fr["joint"], "advice": fr["advice"], "advice_label": fr["advice_label"]}
        sc = {}
        if rid in WORLD11 and rep.get(rid):
            rt, rk = recs[rid]
            tt, kk, U, D, rows, ka = build8(base_t, rt, base_k, rk, bands, pub, KA, RS)
            _, ks, Us, Ds, _, _ = build8(base_t, rt, base_k, rk, bands, pub, KA, RS, sens=True, sens_pub=sens_a0)
            ex = ext_terms(rid)
            nt = len(tt)
            sets = {"primary": (tt + kk, U, D), "targets_only": (tt, U[:, :nt], D[:, :nt]),
                    "ka_only": (kk, U[:, nt:], D[:, nt:]), "extended": (tt + kk + ex, U, D),
                    "ka_sensitivity_A0": (tt + ks, Us, Ds)}
            for nm, (ts, Uu, Dd) in sets.items():
                s_ = score(ts, None if nm == "ka_only" else R, ndraw=B, ps=_ps(ts, Uu, Dd))
                sc[nm] = {**s_, "label": joint_label(s_)}
            s_ = score(tt + kk, None, ndraw=B, ps=(U, D))
            sc["primary_independence"] = {**s_, "label": joint_label(s_)}
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "band": tbands[t.name],
                                      "base_outside": t.base_outside, "noise": "4-seed parametric"} for t in ex]
            rec["moved_k3_8seed"] = [k for k, r in rows.items() if r["paired_se"] > 0 and abs(r["change"]) >= K * r["paired_se"]]
            jl = sc["primary"]["label"]
        elif rid in WORLD11:
            jl = "NOT READ (records do not reproduce the screen)"
        elif rid == "peers/nominations-not-help":
            n_ = new8[rid]
            ex = []
            for key, ch in (("M4_reciprocity", "change_recip"), ("M4_density", "change_density")):
                lo, hi = tbands[key]
                ex.append(band_term(key, lo, hi, n_[key]["help"], n_[ch]["mean"], None, n_[ch]["se"]))
            ident = [Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, 0.0, t.var, z=t.z, lo=t.lo, hi=t.hi, identical=True)
                     for t in tb_id + kb_id]
            s_ = score(ident, R, ndraw=B, ps=(Ub, Db))
            sc["primary"] = {**s_, "label": joint_label(s_)}
            s_ = score(ident + ex, R, ndraw=B, ps=_ps(ident + ex, Ub, Db))
            sc["extended"] = {**s_, "label": joint_label(s_)}
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "band": tbands[t.name],
                                      "base_outside": t.base_outside, "noise": "4-seed parametric"} for t in ex]
            jl = sc["primary"]["label"]
        elif rid.startswith("estimation/"):
            rec["estimator_score"] = fr["estimator_score"]
            sc = {"primary": {"L": 0.0, "ci95": [0.0, 0.0], "identical": True, "label": "IDENTICAL (CANNOT TELL)"}}
            jl = fr["estimator_score"]["label"]
        else:  # value/R4-reliability: one world, one reading
            sc = {"primary": {"L": 0.0, "ci95": [0.0, 0.0], "identical": True, "label": "IDENTICAL (CANNOT TELL)"}}
            jl = sc["primary"]["label"]
        if not floor_ok and not jl.startswith("NOT READ"):
            jl = "NOT READ (joint floor failed at 8 seeds)"
        rec["scores"] = sc
        rec["joint"] = jl
        el = sc.get("extended", {}).get("label")
        rec["extended_label"] = el if (floor_ok or el is None) else f"NOT READ (joint floor failed; unread lead: {el})"
        al = fr["advice_label"]
        acts = [NEXT[x] for x in (jl, el) if floor_ok and x in NEXT] + ([NEXT[al]] if al in NEXT else [])
        if not floor_ok:
            acts.insert(0, "joint fit with power: the seed count Amendment 2 (c) names (fix-queue row), same rules")
        rec["next_actions"] = list(dict.fromkeys(acts))
        rec["state"] = f"OPEN: {jl} / {al}"
        out[rid] = rec
    res["rivals"] = out
    (OUT / "result-8seed.json").write_text(json.dumps(res, indent=1, default=float))
    print("wrote", OUT / "result-8seed.json")
    for rid in FOCUS:
        r = out[rid]
        p_ = r["scores"].get("primary", {})
        e = r["scores"].get("extended", {})
        print(f"{rid:38s} {r['joint']:30s} L {p_.get('L', 0):+8.2f} {[round(x, 2) for x in p_.get('ci95', [])]} "
              f"ext {e.get('label')} {e.get('L', float('nan')):+.2f} {[round(x, 2) for x in e.get('ci95', [])]} | {r['advice_label']}")


# ------------------------------------------------------------------------------------------------ Amendment 4: 16 seeds
SEEDS16 = tuple(list(range(12)) + [13, 14, 15, 16])
NEW8 = tuple(x for x in SEEDS16 if x not in SEEDS8)
REC16 = OUT / "records-16seed"
RECI = OUT / "records-inert"
INERTS = ["PLANT_DRAW", "PLANT_DRAW_2", "PLANT_DRAW_3"]
INERT_SPECS = {"PLANT_DRAW": 1, "PLANT_DRAW_2": 2, "PLANT_DRAW_3": 3}
NAMED_G1R = ("G1R_pap", "G1R_pav")


def lab16():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab
    scr = os.environ.get("RSCREEN_SCRATCH")
    assert scr, "set RSCREEN_SCRATCH"
    return Lab(Path(scr) / "lab", keep=REC16)


def inert_edits(edits):
    """The rival screen's EDITS with PLANT_DRAW read as a number of extra draws (Amendment 4 (b)); 1 = the frozen path."""
    out = [list(e) for e in edits]
    a = "PLANT_DRAW 1 takes one extra draw at the start of build()"
    assert out[0][2].count(a) == 1
    out[0][2] = out[0][2].replace(a, "PLANT_DRAW k takes k extra draws at the start of build()")
    a = "    if PLANT_DRAW:\n        rng.random()\n"
    assert out[2][2].count(a) == 1
    out[2][2] = out[2][2].replace(a, "    for _ in range(PLANT_DRAW):\n        rng.random()\n")
    return [tuple(e) for e in out]


def lab_inert():
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    from lab.clone_lab import Lab
    import rival_screen as RS
    scr = os.environ.get("RSCREEN_SCRATCH")
    assert scr, "set RSCREEN_SCRATCH"
    old = Lab(Path(scr) / "lab").meta
    lab = Lab(Path(scr) / "lab-inert", keep=RECI)
    if not lab.meta_path.exists():
        lab.freeze(commit=old["commit"], files=old["files"])
        lab.apply_edits(inert_edits(RS.EDITS), label="rival-screen floor plants, PLANT_DRAW as k draws (joint_fit A4)")
    for sp, k in INERT_SPECS.items():
        lab.add_spec(sp, {"set": {"PLANT_DRAW": k}})
    assert lab.meta["commit"] == old["commit"]
    assert lab.tree_hash("head") == Lab(Path(scr) / "lab").tree_hash("head"), "check (i): head trees differ"
    return lab


def rerun16():
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    from lab.clone_lab import canon
    lab = lab16()
    assert lab.meta["commit"].startswith(layout.history('an earlier commit')), lab.meta["commit"]
    R = RS.readouts()
    # the new seeds are made under the readouts the kept 8-seed records were made under
    for tree, sp in (("head", "base"), ("edit", "PLANT_DRAW")):
        for k in ("TGT", "KA"):
            j = lab.job(R[k], tree, sp, 0, pythonpath=[str(HERE)])
            r = json.loads((REC8 / R[k].name / tree / sp / "seed0.json").read_text())
            for f in ("spec", "readout", "tree_hash"):
                assert canon(r[f]) == canon(j[f]), f"{k} {tree}/{sp}: {f} differs from the kept 8-seed record"
    li = lab_inert()
    first = []
    for k in ("TGT", "KA"):
        first += RS.jobs(lab, R[k], "head", "base", (8,)) + RS.jobs(lab, R[k], "edit", "PLANT_DRAW", (8,))
    checks = []
    for k in ("TGT", "KA"):
        checks += RS.jobs(li, R[k], "head", "base", (0, 8)) + RS.jobs(li, R[k], "edit", "base", (0,)) \
            + RS.jobs(li, R[k], "edit", "PLANT_DRAW", (0, 8))
    inert = []
    for sp in INERTS[1:]:
        for k in ("TGT", "KA"):
            inert += RS.jobs(li, R[k], "edit", sp, SEEDS16)
    rest = []
    for tree, sp in [("head", "base"), ("edit", "PLANT_DRAW")] + [("edit", RS.spec_name(r)) for r in WORLD11]:
        for k in ("TGT", "KA"):
            rest += RS.jobs(lab, R[k], tree, sp, NEW8)
    print(len(first) + len(checks) + len(inert) + len(rest), "jobs", flush=True)
    for nm, lb, js in (("first", lab, first), ("checks", li, checks), ("inert", li, inert), ("rest", lab, rest)):
        r = lb.run(js, workers=1, nice=10, quiet=False)
        print(f"rerun16 {nm}:", r["done"], "done,", len(r["failed"]), "failed", flush=True)
        for f in r["failed"]:
            print("  FAILED", f, flush=True)


def c1_check(Ds, names, rng_seed=RNG + 1):
    """C1: per term, lambda (null z^2 over the inerts / 15/13 at n 16) and kappa (pooled excess kurtosis), each against
    its own .99 quantile from Gaussian draws with the term's correlation across the inerts."""
    Ds = [np.asarray(D, float) for D in Ds]
    n, K = Ds[0].shape[0], len(Ds)
    ez2 = (n - 1) / (n - 3)
    rng = np.random.default_rng(rng_seed)

    def stats(X):  # X: (..., n, K)
        mu = X.mean(-2, keepdims=True)
        sd = X.std(-2, ddof=1, keepdims=True)
        z = mu[..., 0, :] / (sd[..., 0, :] / math.sqrt(n))
        lam = (z ** 2).mean(-1) / ez2
        x = (X - mu) / sd
        kap = (x ** 4).mean((-2, -1)) - 3.0
        return lam, kap
    out = {}
    for j, nm in enumerate(names):
        X = np.stack([D[:, j] for D in Ds], 1)
        if np.any(X.std(0, ddof=1) == 0) or not np.all(np.isfinite(X)):
            out[nm] = {"lambda": None, "kappa": None, "flag": False, "note": "no per-seed variation or missing"}
            continue
        lam, kap = stats(X)
        C = np.corrcoef(X, rowvar=False)
        L = np.linalg.cholesky(C + 1e-9 * np.eye(K))
        G = rng.standard_normal((4000, n, K)) @ L.T
        gl, gk = stats(G)
        ql, qk = float(np.quantile(gl, .99)), float(np.quantile(gk, .99))
        z = [float(D[:, j].mean() / (D[:, j].std(ddof=1) / math.sqrt(n))) for D in Ds]
        out[nm] = {"lambda": float(lam), "lambda_q99": ql, "kappa": float(kap), "kappa_q99": qk, "z": z,
                   "corr_across_inerts": C.round(3).tolist(), "flag": bool(lam > ql or kap > qk),
                   "why": [w for w, c in (("lambda", lam > ql), ("kappa", kap > qk)) if c]}
    return out


def run16(inerts=None, inert_dirs=None, checks=None, outname="result-16seed.json", tag=None, next_row="row 164",
          beside=()):
    """Amendment 4 (defaults). Amendment 5 passes its four J1 inerts, their kept directories, its precomputed checks,
    the output name and the inerts scored beside (deciding nothing)."""
    INERTS = list(inerts or globals()["INERTS"])
    inert_dirs = inert_dirs or {}
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    from lab.clone_lab import load_kept, canon, sha_bytes
    import rival_screen as RS
    scr, am, bands, _pub_a0, tbands = load_inputs()
    import known_answers as KA
    pub, sens_a0 = pub_amend3(KA)
    keys = sorted(bands)
    R, rinfo = target_corr(keys)
    Rd = RS.readouts()
    n16 = len(SEEDS16)
    B = 4000

    def recs(tree, sp, rd, dirs=(REC8, REC16)):
        out = {}
        for d in dirs:
            for r in load_kept(d, Rd[rd], tree, sp, SEEDS16):
                assert r["seed"] not in out, (d, sp, r["seed"])
                out[r["seed"]] = r
        return out

    def stats(rr):
        return {s: r["stats"] for s, r in rr.items()}
    res = {"label": tag or ("development evidence on spent seeds and targets; joint_fit Amendment 4: 16 seeds, "
                            "per-seed records kept (records-8seed/ + records-16seed/, inert rivals in records-inert/), "
                            "paired-seed resampling, three inert rivals, the J2/J3 plant in absolute size, C1 and H"),
           "j1_inerts": INERTS,
           "seeds": list(SEEDS16), "B": B, "f": math.sqrt(n16 / (n16 - 1)),
           "published_primary_amendment3": {k: list(pub[k][:3]) for k in ("B1", "B2", "B3", "B4", "B5")},
           "published_sensitivity_A0": {k: list(v) for k, v in sens_a0.items()},
           "corr": {"source": "emulator/out/v4/runs.json within-point residuals, Ledoit-Wolf (in S only)", **rinfo}}
    base = {rd: recs("head", "base", rd) for rd in ("TGT", "KA")}
    for rd in ("TGT", "KA"):
        assert sorted(base[rd]) == list(SEEDS16), f"base {rd} records incomplete: {sorted(base[rd])}"
    inert = {"PLANT_DRAW": {rd: recs("edit", "PLANT_DRAW", rd) for rd in ("TGT", "KA")}}
    for sp in list(INERTS[1:]) + [b for b in beside if b not in INERTS]:
        inert[sp] = {rd: recs("edit", sp, rd, dirs=inert_dirs.get(sp, (RECI,))) for rd in ("TGT", "KA")}
    if checks is not None:  # Amendment 5: computed by check5 before any score
        checks_ok = bool(checks["pass"])
        res["checks"] = checks
    if checks is None:
        # ---------------- checks (i)-(iv)
        ck = {}
        mo, mi = json.loads((REC8 / "lab.json").read_text()), json.loads((RECI / "lab.json").read_text())
        ck["i_head_tree_equal"] = bool(mo["commit"] == mi["commit"] and
                                       sha_bytes(canon(mo["hashes"]["head"]).encode()) == sha_bytes(canon(mi["hashes"]["head"]).encode()))
        ii, iii = {}, {}
        for rd in ("TGT", "KA"):
            hb = recs("head", "base", rd, dirs=(RECI,))
            eb = recs("edit", "base", rd, dirs=(RECI,))
            ep = recs("edit", "PLANT_DRAW", rd, dirs=(RECI,))
            ii[rd] = bool(0 in eb and 0 in hb and eb[0]["digest"] == hb[0]["digest"])
            iii[rd] = {f"base_s{s}": bool(s in hb and hb[s]["digest"] == base[rd][s]["digest"]) for s in (0, 8)}
            iii[rd].update({f"PLANT_DRAW_s{s}": bool(s in ep and ep[s]["digest"] == inert["PLANT_DRAW"][rd][s]["digest"])
                            for s in (0, 8)})
        ck["ii_flags_off_equals_head"] = ii
        ck["iii_reproduces_frozen_clone"] = iii
        iv = {}
        for rd in ("TGT", "KA"):
            bad = []
            for s in SEEDS16:
                ds = [base[rd][s]["digest"]] + [inert[sp][rd][s]["digest"] for sp in INERTS if s in inert[sp][rd]]
                if len(ds) != 1 + len(INERTS) or len(set(ds)) != len(ds):
                    bad.append(s)
            iv[rd] = {"distinct_every_seed": not bad, "bad_seeds": bad}
        ck["iv_distinct"] = iv
        checks_ok = ck["i_head_tree_equal"] and all(ii.values()) and all(all(v.values()) for v in iii.values()) \
            and all(v["distinct_every_seed"] for v in iv.values())
        res["checks"] = {**ck, "pass": bool(checks_ok)}
        print("checks:", json.dumps(res["checks"]), flush=True)
    base_t, base_k = stats(base["TGT"]), stats(base["KA"])
    # ---------------- inert terms
    IT = {}
    for sp in INERTS:
        it, ik = stats(inert[sp]["TGT"]), stats(inert[sp]["KA"])
        assert sorted(it) == list(SEEDS16) and sorted(ik) == list(SEEDS16), f"{sp} records incomplete"
        IT[sp] = build8(base_t, it, base_k, ik, bands, pub, KA, RS)
    for sp in beside:
        it, ik = stats(inert[sp]["TGT"]), stats(inert[sp]["KA"])
        IT[sp] = build8(base_t, it, base_k, ik, bands, pub, KA, RS)
    names = [t.name for t in IT["PLANT_DRAW"][0] + IT["PLANT_DRAW"][1]]
    for sp in INERTS:
        assert [t.name for t in IT[sp][0] + IT[sp][1]] == names
    ntg = len(IT["PLANT_DRAW"][0])
    m = len(names)
    # ---------------- C1
    c1 = c1_check([IT[sp][3] for sp in INERTS], names)
    flagged = [nm for nm in names if c1[nm]["flag"]]
    lam_all = np.array([max(1.0, c1[nm]["lambda"]) if c1[nm]["flag"] else 1.0 for nm in names])
    ez2 = (n16 - 1) / (n16 - 3)

    def lam_loo(sp):
        o = [IT[x][3] for x in INERTS if x != sp]
        v = np.ones(m)
        for j, nm in enumerate(names):
            if nm in flagged:
                z2 = [(D[:, j].mean() / (D[:, j].std(ddof=1) / math.sqrt(n16))) ** 2 for D in o]
                v[j] = max(1.0, float(np.mean(z2)) / ez2)
        return v
    res["C1"] = {"terms": c1, "flagged": flagged, "named_in_advance": {k: c1.get(k) for k in NAMED_G1R}}
    print("C1 flagged:", flagged, {k: (round(c1[k]["lambda"], 2), round(c1[k]["lambda_q99"], 2), round(c1[k]["kappa"], 2),
                                      round(c1[k]["kappa_q99"], 2)) for k in NAMED_G1R}, flush=True)

    if beside or inerts:
        rep_ = {}
        for sp in list(INERTS) + [b for b in beside if b not in INERTS]:
            tt, kk, U, D, _, _ = IT[sp]
            nt = len(tt)
            cs = [float(np.corrcoef(U[:, j], U[:, j] + D[:, j])[0, 1]) for j in range(nt)
                  if U[:, j].std() > 0 and (U[:, j] + D[:, j]).std() > 0]
            rep_[sp] = {"median_corr_with_base_33": float(np.median(cs)), "n_terms": len(cs),
                        "role": "J1 inert" if sp in INERTS else "beside, decides nothing"}
            if sp not in INERTS:
                s_ = score(tt + kk, R, ndraw=B, ps=(U, D))
                rep_[sp]["score"] = {**s_, "label": joint_label(s_)}
        res["inerts_reported_only"] = rep_
        print("inerts reported only:", {k: round(v["median_corr_with_base_33"], 3) for k, v in rep_.items()}, flush=True)

    def floors(cal):
        """J0-J4 on the uncalibrated (cal False) or H2 calibrated reading."""
        fl = {}
        t0, k0, U0, D0, _, _ = IT["PLANT_DRAW"]
        allt = t0 + k0
        z0 = [Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, 0.0, t.var, z=t.z, lo=t.lo, hi=t.hi, identical=True)
              for t in allt]
        s0 = score(z0, R, ndraw=B, ps=(U0, np.zeros_like(D0)))
        fl["J0_base_vs_base"] = {"score": s0, "label": joint_label(s0), "pass": s0["L"] == 0.0}
        first = json.loads((OUT / "result.json").read_text())
        adv_first = first["floors"]["JA_advice"]
        j1, leans = {}, []
        for sp in INERTS:
            tt, kk, U, D, _, _ = IT[sp]
            cs = np.sqrt(lam_loo(sp)) if cal else None
            s_ = score(tt + kk, R, ndraw=B, ps=(U, D), cscale=cs)
            lab_ = joint_label(s_)
            if "LEAN" in lab_:
                leans.append(sp)
            nt = len(tt)
            keep = [j for j, t in enumerate(tt + kk) if t.name not in NAMED_G1R]
            j1[sp] = {"score": s_, "label": lab_,
                      "independence": score(tt + kk, None, ndraw=B, ps=(U, D), cscale=cs),
                      "targets_only": score(tt, R, ndraw=B, ps=(U[:, :nt], D[:, :nt]), cscale=None if cs is None else cs[:nt]),
                      "ka_only": score(kk, None, ndraw=B, ps=(U[:, nt:], D[:, nt:]), cscale=None if cs is None else cs[nt:]),
                      "without_G1R_pap_pav": score([(tt + kk)[j] for j in keep],
                                                   R[np.ix_([j for j in keep if j < nt], [j for j in keep if j < nt])],
                                                   ndraw=B, ps=(U[:, keep], D[:, keep]),
                                                   cscale=None if cs is None else cs[keep])}
        fl["J1_inerts"] = {"by_inert": j1, "leaning": leans, "advice": adv_first["inert_label"],
                           "checks_pass": bool(checks_ok),
                           "pass": bool(checks_ok) and len(leans) <= 1 and adv_first["inert_label"] != "MATTERS FOR ADVICE"}
        s1 = j1["PLANT_DRAW"]["score"]
        Ib = {t.name: abs(t.num(np.array(t.h))) / math.sqrt(t.var) for t in t0}
        pick = sorted(Ib, key=lambda k: -Ib[k])[:6]
        nr = json.loads((OUT / "null-rerun.json").read_text())
        rows4, _, _, _, _ = inert_records(nr, bands)
        sh = np.zeros(m)
        for j, t in enumerate(allt):
            if t.name in pick:
                sh[j] = -np.sign(t.h - t.z) * 2.0 * rows4[t.name]["paired_se"]
        csa = np.sqrt(lam_all) if cal else None
        sT = score(allt, R, ndraw=B, shift=sh, ps=(U0, D0), cscale=csa)
        sA = score(allt, R, ndraw=B, shift=-sh, ps=(U0, D0), cscale=csa)
        vis = abs(sT["L"] - s1["L"]) >= 2 * s1["null_sd"]
        fl["J2_plant_toward_absolute"] = {"targets": pick, "shift": {allt[j].name: float(sh[j]) for j in np.nonzero(sh)[0]},
                                          "shift_in_16seed_SE": {allt[j].name: float(abs(sh[j]) / allt[j].se_c)
                                                                 for j in np.nonzero(sh)[0]},
                                          "score": sT, "label": joint_label(sT), "visible": bool(vis),
                                          "pass": bool(vis) and joint_label(sT) == "DATA LEAN TO RIVAL"}
        fl["J3_plant_away_absolute"] = {"score": sA, "label": joint_label(sA),
                                        "pass": joint_label(sA) == "DATA LEAN TO BASE" and sT["L"] > 0 > sA["L"]}
        Rm = np.eye(m)
        idx = list(range(ntg))
        Rm[np.ix_(idx, idx)] = R
        Lc = np.linalg.cholesky(Rm + 1e-12 * np.eye(m))
        sdD = np.sqrt(np.mean([IT[sp][3].var(0, ddof=1) for sp in INERTS], 0))
        if cal:
            sdD = sdD * np.sqrt(lam_all)
        rng = np.random.default_rng(RNG + 1)
        f16 = math.sqrt(n16 / (n16 - 1))

        def rate(shift, nsim, nb=1000, mode="gauss"):
            hits = {"rival": 0, "base": 0}
            for i in range(nsim):
                if mode == "gauss":
                    E = (rng.standard_normal((n16, m)) @ Lc.T) * sdD
                else:
                    E = rng.choice([-1.0, 1.0], (n16, 1)) * (D0 - D0.mean(0)) * f16
                Dm = shift + E
                lab_ = joint_label(score(_with_c(allt, Dm.mean(0)), R, rng_seed=RNG + 2 + i, ndraw=nb, ps=(U0, Dm),
                                         cscale=csa))
                if lab_ == "DATA LEAN TO RIVAL":
                    hits["rival"] += 1
                elif lab_ == "DATA LEAN TO BASE":
                    hits["base"] += 1
            return {k: v / nsim for k, v in hits.items()}
        pw = rate(sh, 2000)
        nl = rate(np.zeros(m), 2000)
        fl["J2_power"] = {"rate_lean_rival": pw["rival"], "pass": pw["rival"] >= .80}
        fl["J4_null_false_rate"] = {**nl, "lean_either": nl["rival"] + nl["base"], "pass": nl["rival"] + nl["base"] <= .10}
        sf = rate(np.zeros(m), 2000, mode="signflip")
        fl["signflip_null"] = {**sf, "lean_either": sf["rival"] + sf["base"]}
        print(("calibrated " if cal else "") + "floors:", {k: v.get("pass") for k, v in fl.items()}, flush=True)
        curve = {"absolute_x": {}, "se16_x": {}}
        for k_ in (1.0, 1.5, 2.0, 3.0):
            curve["absolute_x"][str(k_)] = rate(sh * k_, 500)["rival"]
        se_sh = np.array([np.sign(sh[j]) * allt[j].se_c if sh[j] else 0.0 for j in range(m)])
        for k_ in (2.0, 3.0, 4.0, 6.0):
            curve["se16_x"][str(k_)] = rate(se_sh * k_, 500)["rival"]
        curve["null_lean_either"] = sum(rate(np.zeros(m), 500).values())
        fl["detection_curve"] = curve
        fl["JA_advice"] = {**adv_first, "note": "EVA not rerun: the first run's JA on the kept 4-seed inert EVA"}
        ok = all(fl[k]["pass"] for k in ("J0_base_vs_base", "J1_inerts", "J2_plant_toward_absolute",
                                         "J3_plant_away_absolute", "J2_power", "J4_null_false_rate"))
        return fl, bool(ok)
    fl, ok_raw = floors(False)
    res["floors"] = fl
    res["floor_ok_uncalibrated"] = ok_raw
    leaning = fl["J1_inerts"]["leaning"]
    top2 = {nm for sp in leaning for nm, _ in fl["J1_inerts"]["by_inert"][sp]["score"]["top_terms"][:2]}
    j1_ok = fl["J1_inerts"]["pass"]
    # ---------------- H (Amendment 4 and 4a)
    if not j1_ok and not (top2 & set(flagged)):
        h, floor_ok, cal = "H3", False, False
        if leaning:
            concl = ("J1 failed and C1 flags none of the leaning inerts' top-2 DQ terms: the interval is too narrow at 16 "
                     "seeds and the miscalibration is not localised to a term")
        else:  # reporting correction after the run (rules unchanged): H3's premise, a leaning inert, is absent
            concl = ("J1 failed on its construction checks, not on a lean (no inert leans): the registered rule makes the "
                     "floor fail; H3's conclusion about the interval does not apply")
    elif flagged:
        flc, ok_c = floors(True)
        res["floors_calibrated"] = flc
        h, floor_ok, cal = ("H2", True, True) if ok_c else ("H4", False, True)
        concl = (f"C1 flags {flagged}: their resampling SE is miscalibrated at 16 seeds (inflated null dispersion or heavy "
                 f"tails); calibrated floors {'pass: labels read from the calibrated reading' if ok_c else 'fail: NOT READ'}")
    else:
        h, floor_ok, cal = "H1", ok_raw, False
        concl = ("C1 flags no term" + (f"; {leaning} lean(s) among three null draws, at the registered rate: a chance "
                                       "lean, no evidence that any term's SE is miscalibrated" if leaning else "")
                 + ("" if ok_raw else "; but the floor fails on " + ", ".join(
                     k for k in ("J0_base_vs_base", "J1_inerts", "J2_plant_toward_absolute", "J3_plant_away_absolute",
                                 "J2_power", "J4_null_false_rate") if not fl[k]["pass"])))
    res["J1_failure_reason"] = (None if j1_ok else ("checks: " + json.dumps({k: v for k, v in res["checks"].items()
                                                                           if k != "pass"}) if not checks_ok else "")
                                + (f" leaning: {leaning}" if leaning else ""))
    res["H"] = {"case": h, "conclusion": concl, "calibrated_terms": flagged if cal else [],
                "lambda_used": {nm: float(lam_all[j]) for j, nm in enumerate(names) if lam_all[j] > 1}}
    res["floor_ok"] = bool(floor_ok)
    res["advice_floor_ok"] = bool(fl["JA_advice"]["pass"])
    print("H:", h, concl, "floor_ok", floor_ok, flush=True)
    # ---------------- the 14
    first = json.loads((OUT / "result.json").read_text())
    exprs = am["expressibility"]
    new8 = am["new8"]

    def ext_terms(rid):
        e = exprs.get(rid) or {}
        sig = e.get("signature")
        if not sig or e.get("readout") != "SIG" or sig in bands or sig not in tbands or e.get("base_mean") is None:
            return []
        lo, hi = tbands[sig]
        return [band_term(sig, lo, hi, e["base_mean"], e["rival_mean"] - e["base_mean"], e["base_seed_sd"],
                          e["paired_se"])]

    def csx(ts):
        if not cal:
            return None
        lm = dict(zip(names, np.sqrt(lam_all)))
        return np.array([lm.get(t.name, 1.0) for t in ts])
    out = {}
    tb_id, kb_id, Ub, Db, _, _ = build8(base_t, base_t, base_k, base_k, bands, pub, KA, RS)
    for rid in FOCUS:
        fr = first["rivals"][rid]
        rec = {"class": fr["class"], "first_run_joint": fr["joint"], "advice": fr["advice"], "advice_label": fr["advice_label"]}
        sc = {}
        if rid in WORLD11:
            sp = RS.spec_name(rid)
            rt, rk = stats(recs("edit", sp, "TGT")), stats(recs("edit", sp, "KA"))
            assert sorted(rt) == list(SEEDS16) and sorted(rk) == list(SEEDS16), f"{rid} records incomplete"
            tt, kk, U, D, rows, ka = build8(base_t, rt, base_k, rk, bands, pub, KA, RS)
            _, ks, Us, Ds, _, _ = build8(base_t, rt, base_k, rk, bands, pub, KA, RS, sens=True, sens_pub=sens_a0)
            ex = ext_terms(rid)
            nt = len(tt)
            sets = {"primary": (tt + kk, U, D), "targets_only": (tt, U[:, :nt], D[:, :nt]),
                    "ka_only": (kk, U[:, nt:], D[:, nt:]), "extended": (tt + kk + ex, U, D),
                    "ka_sensitivity_A0": (tt + ks, Us, Ds)}
            for nm, (ts, Uu, Dd) in sets.items():
                s_ = score(ts, None if nm == "ka_only" else R, ndraw=B, ps=_ps(ts, Uu, Dd), cscale=csx(ts))
                sc[nm] = {**s_, "label": joint_label(s_)}
                if cal:
                    s_ = score(ts, None if nm == "ka_only" else R, ndraw=B, ps=_ps(ts, Uu, Dd))
                    sc[nm + "_uncalibrated"] = {**s_, "label": joint_label(s_)}
            s_ = score(tt + kk, None, ndraw=B, ps=(U, D), cscale=csx(tt + kk))
            sc["primary_independence"] = {**s_, "label": joint_label(s_)}
            keep = [j for j, t in enumerate(tt + kk) if t.name not in NAMED_G1R]
            s_ = score([(tt + kk)[j] for j in keep], R[np.ix_([j for j in keep if j < nt], [j for j in keep if j < nt])],
                       ndraw=B, ps=(U[:, keep], D[:, keep]))
            sc["without_G1R_pap_pav"] = {**s_, "label": joint_label(s_)}
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "band": tbands[t.name],
                                      "base_outside": t.base_outside, "noise": "4-seed parametric"} for t in ex]
            rec["moved_k3_16seed"] = [k for k, r in rows.items() if r["paired_se"] > 0 and abs(r["change"]) >= K * r["paired_se"]]
            jl = sc["primary"]["label"]
        elif rid == "peers/nominations-not-help":
            n_ = new8[rid]
            ex = []
            for key, ch in (("M4_reciprocity", "change_recip"), ("M4_density", "change_density")):
                lo, hi = tbands[key]
                ex.append(band_term(key, lo, hi, n_[key]["help"], n_[ch]["mean"], None, n_[ch]["se"]))
            ident = [Term(t.name, t.group, t.kind, t.h, 0.0, t.se_h, 0.0, t.var, z=t.z, lo=t.lo, hi=t.hi, identical=True)
                     for t in tb_id + kb_id]
            s_ = score(ident, R, ndraw=B, ps=(Ub, Db))
            sc["primary"] = {**s_, "label": joint_label(s_)}
            s_ = score(ident + ex, R, ndraw=B, ps=_ps(ident + ex, Ub, Db))
            sc["extended"] = {**s_, "label": joint_label(s_)}
            rec["extended_terms"] = [{"key": t.name, "base": t.h, "rival": t.h + t.c, "band": tbands[t.name],
                                      "base_outside": t.base_outside, "noise": "4-seed parametric"} for t in ex]
            jl = sc["primary"]["label"]
        elif rid.startswith("estimation/"):
            rec["estimator_score"] = fr["estimator_score"]
            sc = {"primary": {"L": 0.0, "ci95": [0.0, 0.0], "identical": True, "label": "IDENTICAL (CANNOT TELL)"}}
            jl = fr["estimator_score"]["label"]
        else:  # value/R4-reliability: one world, one reading
            sc = {"primary": {"L": 0.0, "ci95": [0.0, 0.0], "identical": True, "label": "IDENTICAL (CANNOT TELL)"}}
            jl = sc["primary"]["label"]
        if not floor_ok and not jl.startswith("NOT READ"):
            jl = "NOT READ (joint floor failed at 16 seeds)"
        elif floor_ok and cal and rid in WORLD11:
            rec["calibration_note"] = f"read with calibrated noise on {flagged}"
        rec["scores"] = sc
        rec["joint"] = jl
        el = sc.get("extended", {}).get("label")
        rec["extended_label"] = el if (floor_ok or el is None) else f"NOT READ (joint floor failed; unread lead: {el})"
        al = fr["advice_label"]
        acts = [NEXT[x] for x in (jl, el) if floor_ok and x in NEXT] + ([NEXT[al]] if al in NEXT else [])
        if not floor_ok:
            acts.insert(0, f"joint fit: the instrument's next step (fix-queue row after {next_row}), same rules")
        rec["next_actions"] = list(dict.fromkeys(acts))
        rec["state"] = f"OPEN: {jl} / {al}"
        out[rid] = rec
    res["rivals"] = out
    (OUT / outname).write_text(json.dumps(res, indent=1, default=float))
    print("wrote", OUT / outname)
    for rid in FOCUS:
        r = out[rid]
        p_ = r["scores"].get("primary", {})
        e = r["scores"].get("extended", {})
        print(f"{rid:38s} {r['joint']:30s} L {p_.get('L', 0):+8.2f} {[round(x, 2) for x in p_.get('ci95', [])]} "
              f"ext {e.get('label')} {e.get('L', float('nan')):+.2f} {[round(x, 2) for x in e.get('ci95', [])]} | {r['advice_label']}")


# ------------------------------------------------------------------------------------------------ Amendment 5: stream inerts
RECS = OUT / "records-stream"
STREAM_IDS = (1, 2, 3, 4, 5, 6)
STREAM_SPECS = {f"PLANT_STREAM_{k}": k for k in STREAM_IDS}
FIXED5 = ["PLANT_DRAW", "PLANT_DRAW_3"]
CHECKS5 = OUT / "checks-a5.json"


def stream_edits(edits):
    """Amendment 4's inert edits plus Amendment 5's PLANT_STREAM: build()'s main generator keyed [seed, k]; 0 = HEAD."""
    out = [list(e) for e in inert_edits(edits)]
    a = "PLANT_RESTUDY, PLANT_DRAW = 0.0, 0\n"
    assert out[0][2].count(a) == 1
    out[0][2] = out[0][2].replace(a, "# PLANT_STREAM k > 0 keys build()'s main generator [seed, k] (joint_fit A5; 0 = HEAD).\n"
                                     "PLANT_RESTUDY, PLANT_DRAW, PLANT_STREAM = 0.0, 0, 0\n")
    a = "    rng = np.random.default_rng(seed)\n    for _ in range(PLANT_DRAW):\n"
    assert out[2][2].count(a) == 1
    out[2][2] = out[2][2].replace(a, "    rng = np.random.default_rng([seed, PLANT_STREAM] if PLANT_STREAM else seed)\n"
                                     "    for _ in range(PLANT_DRAW):\n")
    return [tuple(e) for e in out]


def lab_stream():
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    from lab.clone_lab import Lab
    import rival_screen as RS
    scr = os.environ.get("RSCREEN_SCRATCH")
    assert scr, "set RSCREEN_SCRATCH"
    old = json.loads((REC8 / "lab.json").read_text())
    lab = Lab(Path(scr) / "lab-stream", keep=RECS)
    if not lab.meta_path.exists():
        lab.freeze(commit=old["commit"], files=old["files"])
        lab.apply_edits(stream_edits(RS.EDITS), label="rival-screen floor plants, PLANT_DRAW as k draws, PLANT_STREAM "
                                                      "(joint_fit A5)")
    for sp, k in STREAM_SPECS.items():
        lab.add_spec(sp, {"set": {"PLANT_STREAM": k}})
    assert lab.meta["commit"] == old["commit"]
    return lab


def _dig(d, rd, tree, sp, s):
    p = Path(d) / rd / tree / sp / f"seed{s}.json"
    if not p.exists():
        return None
    r = json.loads(p.read_text())
    return r["digest"] if r.get("ok") else None


def _rdname():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    R = RS.readouts()
    return {k: R[k].name for k in ("TGT", "KA")}, R


def checks5(streams=None):
    """Checks (i)-(iv) of Amendment 5 from kept records only (no score). Returns (checks, chosen stream inerts,
    streams that need running)."""
    from lab.clone_lab import canon, sha_bytes
    nm, R = _rdname()
    ck = {}
    mo, mi = json.loads((REC8 / "lab.json").read_text()), json.loads((RECI / "lab.json").read_text())
    ms = json.loads((RECS / "lab.json").read_text()) if (RECS / "lab.json").exists() else None
    th = lambda m: sha_bytes(canon(m["hashes"]["head"]).encode())
    ck["i_head_tree_equal"] = bool(ms is not None and ms["commit"] == mo["commit"] == mi["commit"]
                                   and th(ms) == th(mo) == th(mi))
    ii, iii = {}, {}
    for rd in ("TGT", "KA"):
        n_ = nm[rd]
        hb, eb = _dig(RECS, n_, "head", "base", 0), _dig(RECS, n_, "edit", "base", 0)
        ii[rd] = bool(hb is not None and hb == eb)
        fz = _dig(REC8, n_, "head", "base", 0)
        ro = True
        for tree, sp in (("head", "base"), ("edit", "base")) + tuple(("edit", x) for x in STREAM_SPECS):
            p = RECS / n_ / tree / sp / "seed0.json"
            if p.exists():
                ro = ro and canon(json.loads(p.read_text())["readout"]) == canon(R[rd].as_dict())
        k0 = json.loads((REC8 / n_ / "head" / "base" / "seed0.json").read_text())
        iii[rd] = {"base_s0_equals_frozen": bool(hb is not None and hb == fz),
                   "readout_equals_kept": bool(ro and canon(k0["readout"]) == canon(R[rd].as_dict()))}
    ck["ii_flags_off_equals_head"] = ii
    ck["iii_reproduces_frozen_clone"] = iii

    def digs(sp, rd, s):
        n_ = nm[rd]
        if sp == "base":
            return _dig(REC8, n_, "head", "base", s) or _dig(REC16, n_, "head", "base", s)
        if sp == "PLANT_DRAW":
            return _dig(REC8, n_, "edit", sp, s) or _dig(REC16, n_, "edit", sp, s)
        if sp.startswith("PLANT_DRAW"):
            return _dig(RECI, n_, "edit", sp, s)
        return _dig(RECS, n_, "edit", sp, s)
    chosen, tried, need, coll = list(FIXED5), [], [], {}
    fixed_ok = True
    for sp in ["base"] + FIXED5:
        for rd in ("TGT", "KA"):
            for s in SEEDS16:
                if digs(sp, rd, s) is None:
                    fixed_ok = False
    for rd in ("TGT", "KA"):
        for s in SEEDS16:
            ds = [digs(x, rd, s) for x in ["base"] + FIXED5]
            if len(set(ds)) != len(ds):
                fixed_ok = False
                coll.setdefault("fixed", []).append((rd, s))
    for sp in (streams or STREAM_SPECS):
        if len(chosen) == 4:
            break
        tried.append(sp)
        miss = [(rd, s) for rd in ("TGT", "KA") for s in SEEDS16 if digs(sp, rd, s) is None]
        if miss:
            need.append(sp)
            break
        bad = [(rd, s) for rd in ("TGT", "KA") for s in SEEDS16
               if digs(sp, rd, s) in {digs(x, rd, s) for x in ["base"] + chosen}]
        if bad:
            coll[sp] = bad  # replaced by the next stream id (Amendment 5)
            continue
        chosen.append(sp)
    iv = {"j1_inerts": chosen, "tried": tried, "collisions": {k: [list(x) for x in v] for k, v in coll.items()},
          "distinct_every_seed": bool(fixed_ok and len(chosen) == 4 and not need),
          "seeds": list(SEEDS16), "readouts": ["TGT", "KA"]}
    ck["iv_distinct"] = iv
    ok = ck["i_head_tree_equal"] and all(ii.values()) and all(all(v.values()) for v in iii.values()) \
        and iv["distinct_every_seed"]
    allrec = {f"{sp}/{rd}/s{s}": digs(sp, rd, s) for sp in ["base"] + chosen for rd in ("TGT", "KA") for s in SEEDS16}
    ck["records_digest"] = sha_bytes(canon(allrec).encode())
    ck["pass"] = bool(ok)
    return ck, chosen, need


def _kept_ok(job):
    from lab.clone_lab import canon
    p = RECS / Path(job["out"]).relative_to(Path(job["out"]).parents[3])
    if not p.exists():
        return False
    r = json.loads(p.read_text())
    return bool(r.get("ok")) and all(canon(r.get(k)) == canon(job[k]) for k in ("spec", "readout", "tree_hash"))


def rerun5():
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    from lab.clone_lab import canon
    lab = lab_stream()
    R = RS.readouts()
    th8 = json.loads((REC8 / "lab.json").read_text())
    from lab.clone_lab import sha_bytes
    assert lab.tree_hash("head") == sha_bytes(canon(th8["hashes"]["head"]).encode()), "check (i): head trees differ"
    for k in ("TGT", "KA"):  # the new records are made under the readouts the kept records were made under
        j = lab.job(R[k], "head", "base", 0, pythonpath=[str(HERE)])
        r = json.loads((REC8 / R[k].name / "head" / "base" / "seed0.json").read_text())
        for f in ("spec", "readout", "tree_hash"):
            assert canon(r[f]) == canon(j[f]), f"{k} head/base: {f} differs from the kept 8-seed record"
    checks = []
    for k in ("TGT", "KA"):
        checks += RS.jobs(lab, R[k], "head", "base", (0,)) + RS.jobs(lab, R[k], "edit", "base", (0,))
    r = lab.run(checks, workers=1, nice=10, quiet=False)
    print("rerun5 checks:", r["done"], "done,", len(r["failed"]), "failed", flush=True)
    todo = ["PLANT_STREAM_1", "PLANT_STREAM_2"]
    while todo:
        js = []
        for sp in todo:
            for k in ("TGT", "KA"):
                js += RS.jobs(lab, R[k], "edit", sp, SEEDS16)
        js = [j for j in js if not _kept_ok(j)]  # resume from kept records (a lost scratch clone reruns nothing kept)
        print(len(js), "jobs to run:", todo, flush=True)
        r = lab.run(js, workers=1, nice=10, quiet=False)
        print("rerun5:", r["done"], "done,", len(r["failed"]), "failed", flush=True)
        for f in r["failed"]:
            print("  FAILED", f, flush=True)
        if r["failed"]:
            raise SystemExit("failed jobs: rerun to resume")
        ck, chosen, need = checks5()
        print("check (iv):", json.dumps(ck["iv_distinct"]), flush=True)
        n_more = 4 - len(chosen)
        used = set(ck["iv_distinct"]["tried"])
        nxt = [sp for sp in STREAM_SPECS if sp not in used]
        todo = nxt[:n_more] if (n_more > 0 and not need) else need
        if n_more > 0 and not nxt and not need:
            print("stream ids used up: J1 FAILS (Amendment 5)", flush=True)
            break


def check5():
    sys.path.insert(0, str(WM))
    ck, chosen, need = checks5()
    ck["note"] = "Amendment 5's checks (i)-(iv), computed from kept records before any score"
    CHECKS5.write_text(json.dumps(ck, indent=1) + "\n")
    print(json.dumps(ck, indent=1))


def run5():
    sys.path.insert(0, str(WM))
    assert CHECKS5.exists(), "run check5 first (Amendment 5: checks before any score)"
    ck = json.loads(CHECKS5.read_text())
    now, chosen, _ = checks5()
    assert now["records_digest"] == ck["records_digest"] and now["pass"] == ck["pass"], "checks-a5.json is stale"
    if not ck["pass"]:
        print("Amendment 5 checks fail: J1 FAILS; scoring proceeds for the report, every joint label NOT READ")
    dirs = {sp: (RECS,) for sp in chosen if sp.startswith("PLANT_STREAM")}
    dirs.update({"PLANT_DRAW_3": (RECI,), "PLANT_DRAW_2": (RECI,)})
    run16(inerts=chosen, inert_dirs=dirs, checks=ck, outname="result-16seed-a5.json", next_row="row 180",
          beside=("PLANT_DRAW_2",),
          tag="development evidence on spent seeds and targets; joint_fit Amendment 5: 16 seeds, records kept "
              "(records-8seed/ + records-16seed/, inert rivals in records-inert/ and records-stream/), J1 over four "
              "inert rivals (two on an independent main stream), checks before any score, otherwise Amendment 4's "
              "rules")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    {"rerun": rerun, "run": run, "rerun8": rerun8, "run8": lambda: run8(), "rerun16": rerun16, "run16": run16, "rerun5": rerun5, "check5": check5,
     "run5": run5}[cmd]()
