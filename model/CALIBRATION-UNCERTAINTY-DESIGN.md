# Calibration with target uncertainty: from hard bands to history matching (design, 11 Nov 2026)

Status: design only. No fit was run, and score.py, history.py, constants.yaml and targets.yaml are unchanged. It
applies UNCERTAINTY-DESIGN.md sections 7, 7.1 and 7.2 (approved by David, 10 Nov) and (model the fuzziness as
uncertainty, keep hard gates only where the knowledge is hard) to the one place they have not reached yet: the gate
that decides whether a registration's calibration holds, and the history matching that searches for settings.
Source: the targets session's work queue section 5 and out/audit/tuned-hazy-bands-2026-11-10.md. Adoption is a
registration step for the main session. Existing registrations change only by amendment. Updated 11 Nov
(Denver) to three answers and given the fresh cross-family review required (section 12): one round
BLOCKING 2, both fixed, re-check NO BLOCKING.

## 1. What the code does today

- **score.py's adoption gate.** `calibration_rows` (score.py 283-294) marks each `CalibRow` ok only if its pooled mean
  is inside its band, and `adopt` (score.py 1456) needs every row ok (`rep_ok`). Hazy rows count the same as firm ones.
- **history.py.** `base_stats` (history.py 59-66) takes every banded statistic in `targets.bands()` that the wind tunnel
  calls safe, minus an optional `HM_SPLIT` test list. Its implausibility is distance outside the band divided by
  sqrt(emulator error + seed variance) (history.py 331). So G2_share, H1_bottom, H1_top and S1_harvesters, all hazy,
  are hard constraints, and inside the band the distance is 0 whatever the band's uncertainty.
- **Held-out rows can enter history matching.** `targets.bands()` holds held-out targets too. Only a study that passes
  `HM_SPLIT` keeps them out (the pc and pd studies do; a working note not in this repository, hm-pd.sh). The default call does not. Section 9
  says what this voids.
- **hm_v8f.py and the refit scripts** carry hard-coded band copies and centre-distance objectives (the audit's section 3).
- **target_uncertainty.py** already gives every target a form (interval, direction, contested, not-scored), a centre and
  an SD, and the off-age widening of 7.2. No fit imports it yet.

PLAYBOOK 4.4 calls hazy "report-only", so a hazy band that blocks adoption is misused. UNCERTAINTY-DESIGN 7 instead keeps
tuned rows in calibration with their uncertainty. David approved section 7 on 10 Nov. His 7.2 decision has off-age tuned
targets enter calibration as widened intervals, which presupposes the second reading. So this design takes it: a hazy
tuned row informs calibration through its variance, and is never a pass/fail band. **Decided (11 Nov):**
PLAYBOOK 4.4's "report-only" applies to counted tests (acceptance clauses, flight and pre-flight verdicts), not to a
tuned row's use in a fit. A tuned row informs calibration through its stated variance and never acts as a pass/fail
band. Model-coded and contested rows stay out (section 2), and `source_spread` binds (section 7b). The other two rule
questions sent to David were answered by too: bounded shares are scored on the empirical-logit scale
(section 3), and there is no group gate on mean residuals (section 4).

## 2. Which rows enter

1. **Tuned rows only, by registry role.** A calibration row is a targets.yaml entry with `role: tuned`, read through
   `target_uncertainty.build(staged=<the registration's choice>)`. The role decides this, not a list in a script. A
   held-out or diagnostic key in a calibration list is refused. That refusal goes into `target_registry.py --check`
   and into `history.base_stats` itself, not into `HM_SPLIT`.
2. **Interval rows** enter with their centre and total variance (section 3).
3. **Direction rows** (one-sided bands, size contested with the direction kept) enter one-sided (section 4).
4. **Contested rows** (6 today: DC1_near, RE4_coef, V8E2_r_sc_pre, V8E6_VS6_within_ar, V8F_TE1_r_effort_score,
   V8F_TE3_effort_given_sc) are not scored. Each is printed beside the result with both readings: the implausibility the
   setting would have under each of the two conflicting estimates, where the record carries two. They never enter the
   maximum. This follows 7.2: conflicting findings are low-information until a joint or on-age study resolves them.
5. **Not-scored rows** (a model-coded construct with no human reference, or no band) are printed and never scored.
   CLAUDE.md does not allow an unvalidated code to act as a gate or a target.

Today this gives 31 interval and 6 contested tuned rows on both the live and the staged evidence (target_uncertainty
--check, 11 Nov). A registration scores the subset its model's patterns compute.

## 3. The variance of each row

For interval row k with centre z_k, the variance in the implausibility denominator is

    V_total,k(theta) = V_k  +  V_disc,k  +  V_em,k(theta)  +  V_seed,k(theta) / n_seeds

**Evidence side, V_k (fixed before any model value is read; target_uncertainty.py):**
- *What the printed interval already holds (review B5).* Each record states `interval_contains`, a subset of
  {sampling, heterogeneity, measurement}, read from the source (a random-effects meta-analytic CI holds heterogeneity; a
  disattenuated estimate's CI holds measurement). No term below is added for a component the printed interval already
  holds. A record without the field is checked from its source before the registration, not assumed.
- *Sampling:* the band read as the source's 95% interval, sd = (hi - lo) / (2 x 1.96). Where a record's source prints
  more spread than its band, the record carries that spread (section 7b), and sd = max(band sd, spread sd).
- *Reliability (measurement, not sampling):* the hull over the cited reliability range (the 1/sqrt(r) scale factor,
  `widened_band`), as built and approved. It is read as a measurement term, and is not added where `interval_contains`
  holds measurement.
  Where the 1/sqrt(r) rule does not apply (S1_harvesters, N2_bottom, KPa_intuitive: "not applicable", 11 Nov), sampling
  uncertainty only. BF2_ratio's widening is still owed. Until it is cited, the row is flagged, not dropped.
- *Construct:* a hazy row graded ID (the source does not identify the construct) has V_k multiplied by 4 (its SD doubled).
  This is a stated judgement, the "large, and stated" multiplier of UNCERTAINTY-DESIGN section 2, and the registration
  can change it only before any run. A model-coded construct with no human reference is not scored (section 2.5).
- *Single study (grade code N):* plus V_hetero, only where `interval_contains` lacks heterogeneity: a single study, or
  a fixed-effect pooled estimate. Where the source reports tau^2 (a fixed-effect analysis printing I^2 and tau^2), that
  tau^2 is used. Otherwise a pre-stated field default per metric family, fixed in the registration before the floor and
  any run: r-type 0.01 (tau .10), d-type 0.04 (tau .20), shares and ratios 0 (their relative transport term already
  dominates). A random-effects interval gets nothing added. These defaults are judgements, and the report shows which
  verdicts change at 0 and at twice them.
- *Two readings (grade code FORK, not contested):* the hull of the two readings' intervals.
- *Age transport (off-age tuned rows):* V_transport from 7.2 (source strata, else the r-type 0.01648 or d-type 0.1115
  default, else the relative fallback (0.877 x the band's largest magnitude)^2), as built.

**Model side (computed at each setting; never from held-out targets, 7.4):**
- *V_seed,k / n_seeds:* between-seed variance of statistic k at that setting, from the design's replicate seeds. Between
  replicate points it is the pooled replicate variance (history.py's present term).
- *V_em,k(theta), the emulator's error for the seed MEAN, with seed noise taken out (review B3).* The emulator is
  fitted to seed means. Its held-out error is measured on validation points run on at least 3 seeds:
  V_em,k = max(0.25 x MSE_heldout,k, MSE_heldout,k - mean over held-out points of V_seed,k / n_seeds). Seed noise is
  therefore counted once, in V_seed / n. The floor of a quarter of the held-out MSE (a stated judgement) means the
  subtraction can never set the emulator's error to zero (DeepSeek re-check); the report prints how many rows sit on the
  floor, and the verdict with V_em uncorrected (V_em = MSE_heldout) is one of section 8's analysis alternatives. For the GP (hm_gp.py), the nugget is the seed-noise term and the
  latent predictive variance (pointwise) is V_em. It is used only where held-out 2-SD coverage is .90-.98. Both terms are
  reported per row.
- *An untrusted emulator never makes a setting look better (review B3).* A row whose emulator has held-out R^2 < .7 or
  fails coverage cannot rule a setting OUT in a wave (it does not narrow the region), and it cannot let one IN: every
  setting proposed for adoption or confirmation is run directly, and that row's I_k is computed from the direct runs and
  enters the maximum there. So the region may be wider for want of an emulator, but no adopted setting escapes the row.
- *V_disc,k (model discrepancy, review Q1):* a pre-stated scale per metric family, not tied to the evidence SD (so a
  hazy row is not given more discrepancy room for being hazy): sd_disc = .05 for r-type, .10 for d-type, and 20% of the
  band centre's magnitude for shares and ratios (at least .005). These are judgements, fixed in the registration before the
  floor. The result is also reported at 0 and at twice them. A setting retained only under the doubled term is flagged
  "retained only by discrepancy". Per 7.4, discrepancy is never estimated from held-out targets. The calibration misfit
  at the best retained setting is printed beside the assumed term.

**Bounded shares: the empirical-logit scale (amends UNCERTAINTY-DESIGN 7.2 for these rows only).** A row
is a *bounded share row* when its estimand is a share or proportion (target_uncertainty's `other` family with a unit
naming a share, proportion or percentage) and its raw-scale interval, centre +/- 1.96 sd after every widening, crosses
0 or 1. On the staged evidence that is four tuned rows, not the two named in: G2_share and S1_harvesters (raw
centre .035, sd .054), and H1_bottom (.129, sd .186) and H1_top (.297, sd .369), which are also shares (the share of
errors followed by a help request, Wood & Wood 1999) and also cross 0 (H1_top crosses 1 as well). The rule is applied
by this test, so a fifth row that comes to cross is scored the same way, and a share that stops crossing goes back to
the raw scale. Ratios and other bounded statistics that are not shares are not covered. Direction rows keep the raw
scale (an edge at 0 has no logit).

- *Evidence side.* Where the source prints a count that IS the band's estimand (k events of n, recorded as
  `count: {k, n}` on the source side), the centre is the empirical logit, logit((k + .5) / (n + 1)), and the sampling
  variance is 1/(k + .5) + 1/(n - k + .5), or the band's logit variance below if that is larger (clustered counts
  understate). Otherwise the band edges are read as the 95% interval on the logit scale: centre (logit(lo) + logit(hi)) / 2,
  sd (logit(hi) - logit(lo)) / (2 x 1.96), after the reliability widening. No row qualifies for the count route today.
  G2_share's 563 observations carry a rounded 3% with the pooling unstated; S1_harvesters' printed counts (65 of 502;
  657 of 103,370) are different estimands from the band drawn across them; Wood & Wood print no counts. The counts are
  printed beside those rows.
- *Transport term, applied on the logit scale.* The 7.2 relative fallback is a raw-scale SD, sd_T = 0.877 x the band's
  largest magnitude. It is carried to the logit scale by the delta method at the raw band centre p_c:
  sd_T,logit = sd_T / (p_c (1 - p_c)). This is a stated judgement, fixed before the floor. The other natural reading,
  the relative gap read as a ratio (sd log(1 / (1 - .877)) = 2.10), is wider still, and the verdict is reported at both.
- *Model side.* Each seed's share becomes logit((k_sim + .5) / (n_sim + 1)), with n_sim the number of units the
  statistic averages over in that run, so a seed with no events stays finite. V_seed is the variance of the per-seed
  logits, the emulator is fitted to seed-mean logits, and V_disc's 20% relative term becomes .2 x p_c / (p_c (1 - p_c))
  on the logit scale (at least .005 / (p_c (1 - p_c))).
- *What it does, stated before any run.* On the staged evidence the four rows' logit SDs are 1.63 (G2_share,
  S1_harvesters), 1.67 (H1_bottom) and 1.77 (H1_top), almost all of it the transport term (1.56-1.74). The I = 3 range
  in raw units is then about .0002-.77 for G2_share and S1_harvesters, against -.13 to .20 on the raw scale. So the logit
  scale removes the impossible lower half and also loosens the upper side about fourfold: these rows rule out only
  extreme settings. That is the honest reading of an off-age share carrying the relative fallback, not a defect of the
  scale. GAME_BASE (one row, G2_share) gets almost nothing from it (section 6).
- *Printed beside.* The raw-scale I_k and verdict for every bounded share row, as a sensitivity. Where the
  two verdicts differ the verdict string carries both (section 8, analysis alternatives).

## 4. The implausibility rule and its cut

    I_k(theta) = |z_k - f_k(theta)| / sqrt(V_total,k(theta))                        interval rows
    I_k(theta) = max(0, s_k (edge_k - f_k(theta))) / sqrt(V_dir,k + V_disc,k + V_em,k + V_seed,k / n)
                                                                                    direction rows (sign s_k)

A setting is **not ruled out** when max_k I_k <= 3 over the scored rows (UNCERTAINTY-DESIGN 7.3: the largest
implausibility, a cut of 3 per target; no joint Mahalanobis rule until correlations are measured). The cut can only
rise from 3, by the synthetic-truth rule below, and is then frozen; everywhere in this file, "3" in a rule (max I <= 3,
the I = 3 boundary) means that frozen cut. For a bounded share row, z_k, f_k and every variance term are on the logit
scale (section 3).

**Direction rows are soft, not 0-or-infinity (review B5, DeepSeek B3).** target_uncertainty.implausibility returns 0 or
inf for a direction row. Calibration does not use that return. It uses the line above, where the evidence term V_dir,k
is the uncertainty of the edge itself: the source's SE where it prints one, else the metric family's age-transport
default (r .01648, d .1115, other (0.877 x |edge or base value|)^2). This is how far a sign judged from other ages or
designs may sit from the truth. V_disc is the family default above. So a value just past the edge is not ruled out by a
zero seed SD, and a setting far on the wrong side still is. Held-out targets keep target_uncertainty's rule, unchanged.

**A coherent bias across rows is reported, not gated (DeepSeek B2).** The max rule cannot see every row of one source
or construct sitting 1.5 SD off in the same direction. 7.3 refuses a joint rule until correlations are measured. So the
report prints, for each group of rows sharing a source or an instrument (7.1.6), the mean signed standardised residual
and its sum of squares against chi-square on the group's row count. A group past its .01 point is flagged "coherent
misfit". It does not change whether the setting is ruled out, because that would need an assumed correlation, which 7.3
refuses until correlations are measured. It does have two consequences (re-check, both reviewers). The verdict string
reads "CALIBRATION HOLDS WITH COHERENT MISFIT (<group>)". And no constant whose rows are in a flagged group may be called
refitted (section 6): it stays judgement. **No group gate.** A gate on a group's mean residual needs an
assumed within-source correlation, the one number nobody has measured; with about 25 rows a wrong value either rules out
good settings or gives false comfort. So the flag stays as designed, the floor's correlated-noise runs (rho .3 and .6,
section 8 step 2) are reported, and a gate is reconsidered only once within-source correlations are measured. For a
bounded share row the residual is taken on the logit scale (section 3).

**Reported with every verdict:** each row's I_k, the second and third largest I, the share of the sampled box not
ruled out, and the *redraw retention* of the setting being adopted. That is the share of 200 parametric redraws of the
evidence centres (z_k ~ N(z_k, V_k)) under which max I <= 3. It is a sensitivity fraction, not a posterior
probability (review), and the share of the box depends on how the box is parameterised, so both are labelled that way.
A verdict string never stands alone.

**What the cut costs (review B4).** If the m rows were independent Gaussians at the true setting, P(max I > 3) would
be 1 - .9973^m: .065 at m = 25, .08 at 31. Rows share sources and simulator outputs, so that figure is an illustration,
not the rate. The rate is measured on synthetic truths only (section 8, step 2): simulator runs at planted settings,
with evidence noise drawn from the real rows' V_k. That noise is drawn independently, and also with correlation rho
= .3 and rho = .6 among rows sharing a source or an instrument, as sensitivities. No real row's residual is
read. The cut is max(3, the smallest value giving a false-exclusion rate <= .05 under independent noise on the synthetic
truths): one target, not a .05-.10 gap (re-check). The rates under rho .3 and .6 at that cut are printed beside every
verdict, as the coverage the verdict has if the rows share errors to that degree. They are sensitivities, not
established rates: no within-source correlation has been measured (7.2 item 2), so no claim is made that the .05 holds
for this corpus. That cut is frozen in the registration before any real row is compared.

## 5. What replaces "every row in band"

**score.py (a new rule beside the old; the old one only for frozen scorers, review B2):**
- `ScoreSpec.calibration_rule: "band" | "implausibility"`. The dataclass default stays "band", so every frozen scorer and
  its past verdicts reproduce byte for byte. A frozen scorer is one whose spec existed when the rule was adopted, listed by
  name in score.FROZEN_BAND_SCORERS. `target_registry.py --check` and score.py itself refuse "band" on any other spec. So
  a new registration cannot select or inherit the old rule.
- Under either rule, a calibration list may name only tuned keys. score.py refuses a held-out or diagnostic key in
  `spec.calibration` at load, not only under the new rule.
- With "implausibility", `calibration_rows` looks up each `CalibRow` by its label (the targets.yaml key; `row.path` is where the
  value is read, e.g. `V8E_r_value_pre_gc4` or a self-concept file path) in `target_uncertainty.build(staged)`. It computes I_k from the pooled mean over the counted seeds, with model_var =
  between-seed variance / n + V_disc (no emulator term: the scorer reads direct runs). Then
  `ok_all = max over scored rows of I_k <= 3`. Contested and not-scored rows are printed with their readings and never
  enter `ok_all`. The old band pass/fail is printed beside each row as the counterfactual, as counted tests already are.
- `calib_flips` compares I-pass rather than band-pass. `rep_ok` and `adopt` keep their places in the adoption line
  (score.py 1456), so only what "the calibration holds" means changes.
- GO margin: `go_rows` itself changes, not only `calibration_rows`. Under "implausibility" it emits each scored
  calibration row as (label, values, I-boundary) and never `row.band`. Contested and not-scored rows are not emitted.
  `edge_rows` then applies rule on the implausibility scale: the pooled mean is at least one between-seed SD
  inside the I = 3 boundary, i.e. I_k + sd_seed,k / sqrt(V_total,k) <= 3 (for a direction row, the same with its soft
  denominator; for a bounded share row, on the logit scale with sd_seed the SD of the per-seed logits). Counted
  held-out tests are adoption checks, not calibration, and keep their bands and signs unchanged.
- **Entry-point tests (review, most important change).** One test file injects a hazy row with its mean outside its band
  but within I <= 3, a contested row, and a held-out key into every entry point: `calibration_rows`, `go_rows`,
  `edge_rows`, `adopt`, `history.base_stats`, `history.implausibility` and `hm_v8f`. It asserts that the hazy row does
  not block, the contested row is not scored, and the held-out key is refused.
- `target_registry.py --check` refuses: a scorer with rule "implausibility" whose calibration list names a non-tuned key;
  and any scorer whose CalibRow band differs from the targets.yaml band it claims to score. That second check is the
  guard for record problem 7a.

**history.py:**
- `base_stats` reads the tuned interval and direction rows from target_uncertainty, refusing any held-out or diagnostic
  key, instead of `targets.bands()`. `dist(band, x)` becomes |z_k - f_k|. The denominator becomes
  sqrt(V_k + V_disc,k + V_em,k + sd_k(seed)^2 / n), with V_em the seed-corrected emulator error of section 3 (today's
  `mse` holds the seed noise once more). A row with an untrusted emulator does not narrow the region (section 3). G2_share, H1_bottom, H1_top and S1_harvesters stop being hard and enter
  on the logit scale (section 3) with logit SDs 1.63, 1.67, 1.77 and 1.63 on the staged evidence (raw .054, .186,
  .369, .054, printed beside).
- `report` gains the lines (section 4) and the contested rows' two readings.
- The refocus rule (next wave over the settings not ruled out) is unchanged.
- `hm_v8f.py` reads its rows from target_uncertainty instead of its hard-coded copies. The refit scripts (goal_refit,
  sigtau_refit, ca_refit, bi_refit, v8fh_refit, v8h_refit) are not re-run as fits. Their constants are refitted by the
  plan in section 6.

## 6. The nine constants fitted only to hazy or contested rows

V8E2_A, V8E2_PSI, V8F_BV, V8F_BI, V8F_AV, V8F_PHI_S, V8F_WC, V8F_CP, GAME_BASE.

**Now (at the next registration's constants.yaml patch, not here):** each becomes `role: judgement`, with the flag
`fitted-to-hazy-evidence` and the 6 Nov grade reference. Its fit record is kept as history. GAME_BASE is already
judgement and only gains the flag.

**The refit (exploration, spent seeds):**
- *Design.* One history match per stack, over the nine and the constants that share their rows. These are V8F_CA,
  V8E2_SIGMA, V8E2_TAU and GOAL_SCALE, entered as free constants, not held, because holding them would hide trade-offs.
  This gives 8 on v8f-r7/v8g-c1 (V8E2_A, V8E2_PSI, V8F_BV, V8F_BI, V8F_AV, V8F_PHI_S, V8F_WC, V8F_CP) plus V8F_CA,
  V8E2_SIGMA and V8E2_TAU: 11 dimensions. The base stack has GAME_BASE and GOAL_SCALE: 2 dimensions.
- *Box.* Each constant's box is the judgement bracket in constants.yaml, or multipliers 0.5-1.5 where there is none. A
  natural-zero constant (V8F_BV) runs from 0.
- *Waves.* Maximin LHD, 10 x d points plus 30% held out, at N 500, seeds 0-2 (spent). Wave 1, then one
  refocus wave on the region not ruled out.
- *Rows.* All scored tuned rows of the stack, each at V_total. Contested rows are printed, never scored. Held-out
  targets are never read.

**A constant counts as refitted only if** (i) the detection floor passes for that constant (section 8, steps 2-5), (ii) its marginal
over the region not ruled out covers less than 50% of its box, and (iii) a full-size confirmation (N 1500, spent seeds
20-22, 5 points spread over the region) keeps max I <= 3 at all 5 points (fresh review, blocking 2: with 3 of 5, two
full-size failures inside the region would still let the constant be called refitted). A point that fails is reported,
and the constant stays judgement. A row whose emulator is untrusted does not narrow the wave's region (section 3), so
it can only widen c's marginal: condition (ii) is conservative for such rows, never lenient, and condition (iii)'s
direct full-size runs score every row, trusted or not. A constant failing (ii) stays
judgement, with that marginal recorded as its plausible range. That range is the representation of "we do not
know".

**What to expect, stated before running:** V8F_BV, V8F_BI and V8F_PHI_S lose their own rows (TE1, TE3 and VS6 are
contested). V8F_BI's are its only rows, so it should stay judgement. GAME_BASE's one row (G2_share; logit sd 1.63, raw sd .054 around .035)
barely constrains it. So most of the nine will probably stay judgement with recorded ranges. That is an acceptable result.
The design's claim is that the record will then say what the evidence supports.

## 7. The two record problems

**a. DC1_near and DC4_near_minus_far: graded on one band, scored on a restated one.** targets.yaml carries the
`V8F_SC_ROWS` bands, and every scorer since reads the restated latent-readout bands (score_v8h.py 39). The
restatement is a different estimand (latent readout), so it becomes its own key (DC1_near_latent,
DC4_near_minus_far_latent). It needs a source side (the derivation), its own grades (two families, PROCESS 48) and
its own band_adequacy. Until then (re-check, GPT: a hull of two estimands' bands is evidence about neither):
- the scorer's row maps to the restated key;
- the restated key is `not-scored`: printed, never in the maximum;
- the registry check of section 5 refuses any new scorer that reads a band targets.yaml does not carry;
- the registry keys DC1_near and DC4_near_minus_far are scored only against the statistic their bands were graded on.
  A row's value is never read against the band of another estimand, in either direction: a stack that computes only
  the latent readout does not compute the registry pattern, so the registry row is not in that stack's maximum
  (section 2: a registration scores the subset its model's patterns compute), and the scorer-row-to-key mapping of
  section 5 is what enforces it.
DC1_near itself is contested and out of the maximum either way. V8E2_PSI's one row is DC4, so V8E2_PSI cannot be refitted
until the restated key is sourced and graded. It stays judgement.

**b. Hazy bands narrower than their sources.** A new source-side field, `source_spread` (the printed interval, or the
printed estimates the band was drawn from), and target_uncertainty takes sd = max(band sd, spread sd). For a band that is
exactly two printed estimates a and b, spread sd = |a - b| / sqrt(2) (their sample SD), plus their SEs where printed.
- V8E_ach_to_value (two estimates) and V8E5_effort_on_value_given_sc (printed interval wider than the band) are already
  widened by age transport to sd .129 and .138, wider than their spread. No change in effect.
- V8E_r_P_value_within_a70 is on-age with sd .028, from a band that is just its two printed correlations (.18, .29). It
  goes to about .08, the one row where the fix binds (`source_spread` binds). That row feeds V8F_CP.

## 8. The detection floor

The floor asks whether history matching, on these rows, recovers a known constant and rules out a wrong one before any
real row is read. It runs on each refit stack, with that wave's emulators, on synthetic truths only. Revised after the
review (B1, DeepSeek B4): one planted test per constant that is to be called refitted, and wrong values that move that
constant alone.

1. **Planted truths (three, re-check B1).** theta_star_1 is the wave's design centre (every constant at its box
   midpoint in log-multiplier space). theta_star_2 and theta_star_3 are the two held-out validation points of wave 1
   farthest from the centre and from each other (maximin, chosen by design distance before any output is read), so the
   floor covers more than the middle of the box. Each is run directly on seeds 0-2 and is never in the emulators'
   training set. Each one's seed-mean outputs are a separate set of synthetic targets, and steps 2-4 run for each.
   Every theta_star is added to the 200,000 sampled settings, so a failure to retain it cannot come from its absence.
   In each test the other constants are free, so a constant that another can compensate for shows a wide marginal.
2. **Evidence noise.** 200 draws z_k = f_k(theta_star) + e_k, e_k ~ N(0, V_k), using the real rows' V_k (so the floor
   has their informativeness, wide shares included, bounded shares drawn on the logit scale). This is done independently,
   and again with correlation rho = .3 and rho = .6 among rows sharing a source or an instrument (the sensitivities of
   section 4). The independent draws measure the false-exclusion rate that sets the cut (section 4): the share of draws
   in which theta_star is ruled out. Steps 3 and 4 are reported under all three noise models; the pass thresholds apply
   to the independent draws, and a constant that passes there but fails under rho .6 is flagged "recovery depends on
   independent evidence errors".
3. **Recovery, per constant c.** For each draw, the region not ruled out is computed. Constant c passes recovery when:
   theta_star is retained in >= 90% of draws; c's marginal over the region contains theta_star's value of c in >= 90%;
   and that marginal covers < 50% of c's box in >= 50% of draws (otherwise the whole box would count as recovering it).
   "Covers" is measured as the share of 20 equal bins of c's box holding at least 1% of the retained settings, not as
   max minus min, so a region of two small disjoint clusters is not read as covering the span between them (fresh
   review); the same measure is used for refit condition (ii) in section 6.
4. **A wrong value of c alone is ruled out.** For each constant c, two counterfactual settings are made: theta_star
   with c moved by +1/4 and by -1/4 of its box, every other constant held. Each is run directly on seeds 0-2, and each
   is ALSO evaluated through the fitted wave emulators, exactly as the wave does: emulator mean, V_em,k in the
   denominator, and rows whose emulator is untrusted not ruling it out (fresh review, blocking 1: the direct runs alone
   test whether the rows respond to c, not whether the history match, which rules out through its emulators, can see
   it). Pass: each of the two is ruled out in >= 80% of the draws of step 2 on BOTH routes, the direct-run means and seed
   variances, and the emulator route. A constant passing only on direct runs is reported "identifiable by the
   simulator, not by this wave's emulators" and is not called refitted. Because only c moved, a rule-out can come only
   from rows that respond to c. P(ruled out) is also reported against the size of the move, at 1/8, 1/4 and 1/2, on both
   routes.
5. **Negative control.** The design carries one inert column, a dummy coordinate the simulator never reads, sampled
   like the others and fitted by the emulators like the others. It must NOT be recovered: its marginal must cover >= 50%
   of its box in >= 90% of draws. Its +/-1/4 moves are theta_star itself, so their rule-out rate must equal theta_star's
   own false-exclusion rate. The direct runs of the moves are identical by construction, so that part only checks the
   bookkeeping. The test that can fail is the emulator's marginal: an emulator that finds signal in a column nothing
   reads would narrow it.
6. **The score.py rule's floor.** On stored base runs (spent seeds 0-9), base outputs are split into 5 "truth" and 5
   "candidate" seeds (252 splits). In each split, the truth seeds' mean plus a planted shift on one row is the target,
   and I is computed from the candidate seeds' mean and their own variance. The shift is delta x sqrt(V_k + V_disc,k +
   Vbar_seed,k / 5), the scorer's own denominator with Vbar_seed the row's mean seed variance over all 10 seeds, fixed per
   row (fresh review: a shift in sqrt(V_k) alone is far below the denominator on a tight row whose V_disc dominates). Each
   split's own seed variance and seed mean still move I, so detection is not true by construction. Report detection
   (I > 3) against delta in {2, 3, 4, 5}, and the same shifts in sqrt(V_k) units beside them. Pass: >= .80 at delta 4,
   and <= .05 false flags at delta 0. A limit, stated: where Vbar_seed / 5 is small beside V_k + V_disc,k, detection at
   delta 4 is close to certain by construction (the scorer reads direct runs, so seed noise is its only noise). There the
   parts that can fail are the false-flag rate at delta 0 and detection at delta 2 and 3, and the report prints, per row,
   the share of the denominator that is seed variance.

**Pass for a stack:** steps 2-5 pass for a constant, at all three planted truths, before it may be called refitted
(section 6, condition i). Step 6
passes before score.py's new rule is used in any registration. If a step fails, no constant on that stack is called
refitted, and the report says the rows cannot identify them. The floor's thresholds (90% retention and containment,
50% coverage, 80% rule-out, the 1/4-box move, delta 4, the 20 bins) and the coherent-misfit flag's .01 point are stated
judgements, fixed before any run, as are the sensitivities rho .3 and .6. Cost of step 4: 2 settings per constant per
planted truth, at 3 seeds each, at N 500 (the emulator route costs no runs). For 11 constants and 3 truths: about 66 x 3 x 2.5 core-minutes, about 8 core-hours. Step 5
needs no runs.

**Analysis alternatives (DeepSeek re-check).** The report gives the verdict under each of: logit against raw scale for
the bounded share rows (logit is the rule; raw is the sensitivity), the logit transport term by the delta method
against the ratio reading (section 3), V_disc at 0, 1 and 2 times its default, V_hetero at 0, 1 and 2 times its
defaults, and V_em seed-corrected against uncorrected. Where they agree, it says so. Where they disagree, the verdict
string carries both. These are choices of analysis, not rival mechanisms, and the floor does not claim to separate them.
Two of them cannot be separated by construction (GPT re-check): age transport, discrepancy and heterogeneity enter a row
only through their sum in V_total, so any split with the same sum gives the same I_k; the report therefore states the
sum's components as assumptions, never as estimates.

## 9. What it voids

- **Past adoption verdicts stand.** They were made under the registered rule, and changes registrations only by
  amendment. From the next registration, "calibration replicated" on hazy rows is no longer evidence that the
  calibration holds. Each past report keeps its band record.
- **The nine constants' "fitted" status.** They become judgement constants. Their fit records stay as history.
- **"Structural failure" calls in history-matching reports that rest on hazy rows** (out/HISTORY*.md, wherever G2_share,
  H1_bottom, H1_top or S1_harvesters is the row no setting reaches). Under section 3 these rows admit far more, so each
  such call is void until re-reported. The re-report reuses the stored design runs and costs no simulation. It is
  descriptive only, since those runs predate later world.py changes.
- **History-matching studies run without HM_SPLIT.** These are the default study, identity and pb, if they did not set
  one. They used held-out bands as calibration constraints. Any held-out target such a study targeted cannot later be
  presented as an independent check of the constants that study chose (UNCERTAINTY-DESIGN 7.1.3). Which studies set a
  split is checked from their job files at adoption, and the list is written into the registration.
- **The refit scripts' centre-distance fits** (goal_refit's equal weights let four hazy rows outvote three soft ones).
  They are superseded as fits, and kept as history.
- **Untouched:** held-out tests (their bands, signs and GO margins), discrimination, flight 2, and every pinned file.

## 10. Cost

- Wave design: about 10 x d points plus 30% held out, times 3 seeds, at N 500 (about 2-3 core-minutes a run).
- v8f/v8g stack, d = 11: 143 points, 430 runs, 14-21 core-hours per wave.
- Base stack, d = 2: 26 points, 78 runs, 3-4 core-hours per wave.
- Two waves each: 34-50 core-hours.
- Floor (section 8, revised): three planted truths on 3 seeds and the per-constant +/-1/4 moves at each. About 8-9
  core-hours on the v8f/v8g stack, about 1 on the base stack. The redraws are arithmetic.
- Full-size confirmation: 5 points x 3 seeds x 2 stacks at N 1500 (6-10 core-minutes a run): 3-5 core-hours.
- Re-reporting stored history-matching runs: 0 simulation.
- Code (score.py rule, history.py rows, registry checks, target_uncertainty `source_spread`): no runs, tests only.
- Total: about 50-65 core-hours, $0 locally (2-3 days on 1 core, about 1 day on 2). Spent seeds only.

## 11. Open questions, as the review answered them

1. **Discrepancy scale.** Both reviewers said tying V_disc to the evidence SD was wrong. It now uses a scale per metric
   family (section 3). The values are judgements, reported at 0 and at twice them.
2. **V_hetero and ID defaults.** They are kept as judgements, fixed before the floor. V_hetero is never added where the
   printed interval already holds heterogeneity (section 3).
3. **Logit scale for bounded shares.** Both reviewers said yes, and decided it: every share row whose raw
   interval crosses 0 or 1 (four today: G2_share, S1_harvesters, H1_bottom, H1_top) is scored on the empirical-logit
   scale with the transport term applied there, and the raw verdict is printed beside it (section 3).
4. **Cut of 3 with about 25 rows.** It is measured on synthetic truths and frozen before real rows are compared
   (section 4).

## 12. Review record

Cross-family, blind (each reviewer saw this file and excerpts of target_uncertainty.py, score.py and history.py, not
the other's review and no model value):
- openai/gpt-6-sol: reviews/2026-11-11-adversary-calibration-uncertainty-design-openai.md.
- deepseek/deepseek-v4-pro-0813: reviews/2026-11-11-adversary-calibration-uncertainty-design-deepseek.md.

Blocking findings and what changed:
- **B1, floor (GPT):** the scorer floor was true by construction, and the floor tested one coordinate. Fixed: section 8
  now has per-constant one-at-a-time moves run directly, theta_star in the sample, a dummy-coordinate negative control,
  and a resampled scorer floor.
- **B2, hard-gate routes (GPT):** a new scorer could inherit "band"; `go_rows` read `row.band`. Fixed: "band" is allowed
  only for named frozen scorers; tuned-only is enforced under both rules; `go_rows` itself changes; entry-point tests.
- **B3, emulators and double-counting (GPT, DeepSeek B1):** a poor emulator dropped its row, and seed noise was counted
  twice. Fixed: V_em is seed-corrected; an untrusted row neither narrows nor admits; direct runs score it at adoption.
- **B4, cut and correlation (GPT, DeepSeek B2):** the false-exclusion arithmetic assumed independence, and the cut was
  tuned on real residuals. Fixed: the rate is measured on synthetic truths (with a correlated-noise sensitivity) and
  frozen before real rows; a coherent-misfit diagnostic per source group is reported, not gated (7.3 allows no joint
  rule).
- **B5, variance bookkeeping and direction rows (GPT, DeepSeek B3):** tau^2 could be added to random-effects CIs, and
  direction rows were 0-or-infinity with no evidence term. Fixed: `interval_contains` per record; soft direction rows
  with an edge uncertainty V_dir.
- **DeepSeek B4, wrong point differing in many inputs:** fixed by the one-at-a-time moves (section 8, step 4).

Re-check, once, by the same reviewers, each blind to the other (the "-recheck" files beside the reviews above):
- **GPT:** B2, B3 and B5 resolved. B1 not resolved: one planted truth at the centre. B4 not resolved: the correlated
  null is assumed, and the cut target had a .05-.10 gap. New blocking item: DC4 scored on a hull of two estimands.
- **DeepSeek:** B1, B3 and B4 resolved. B2 partial: coherent misfit is only flagged. New: no check of the analysis
  alternatives, and V_em could clip to zero.

What changed after the re-check, in this final text:
- three planted truths, with the other constants free (section 8.1);
- one cut target of .05, with the correlated-noise rate printed beside each verdict (section 4);
- the restated DC4 not scored until it is sourced and graded, so V8E2_PSI stays judgement (section 7a);
- coherent misfit now blocks calling that group's constants refitted and enters the verdict string (section 4);
- analysis alternatives reported (section 8);
- a floor under V_em (section 3).

These changes were not reviewed by the same two reviewers a third time (their brief allowed one re-check). The fresh
review below read them, and found each of the five answered.

Left open, and said so:
- Correlated evidence errors cannot be modelled until they are measured (7.3). The coverage the verdict has under
  rho .3 and .6 is printed with it, as a sensitivity.
- (11 Nov) settled the three rule questions: report-only covers counted tests only; bounded shares on the
  empirical-logit scale (amending 7.2 for those rows); no group gate on mean residuals until correlations are measured.
  The text above was updated to them before the fresh review below.

**Fresh review of the text (PROCESS 46).** Blind and cross-family, a family not used on this design
before: google/gemini-4-argon (served by Google), given this file as updated to and UNCERTAINTY-DESIGN.md 7-7.2,
no earlier review: reviews/2026-11-11-adversary-calibration-uncertainty-design-fresh.md. Called through a working copy
wrapper of adversary.py's prompt with max_tokens 16000 (adversary.py's 4000 can empty a reply). VERDICT: BLOCKING (2).
It found the five items the last re-check left answered by this text (only one planted truth, the assumed correlated
null, DC4 on a hull of two estimands, V_em clipped to zero, analysis alternatives), and no rule changing what a pass
means without saying so. Its blocking findings and the fixes, in its words where possible:
- **1, floor step 4 under-tests the history match:** the wrong-value moves were judged on direct runs only, while the
  wave rules settings out through its emulators (with V_em, and with untrusted rows unable to rule out). Fixed: each move
  is also evaluated through the wave's emulators exactly as the wave does, and passes only on both routes (section 8,
  step 4).
- **2, confirmation on 3 of 5 points:** two full-size failures inside the region still let a constant be called
  refitted. Fixed: all 5 points (section 6, condition iii). Its second half, that the marginal is computed over a region
  where untrusted rows are off, is answered in the text rather than changed: such rows only widen the region, so the
  condition is conservative for them.
Not blocking, also changed: step 6's shift is in units of the scorer's own denominator, with V_k units printed beside
(section 8, step 6); a marginal's coverage is the share of 20 bins occupied, not max minus min, so two disjoint clusters
are not read as covering the span (section 8, step 3); the floor's thresholds are labelled judgements. Not changed, and
left open: symmetric errors on correlations near |r| .7 (three tuned interval rows have centres there on the staged
evidence: RE4_r .675, V8E_r_value_beta .72, V8E_stab_value .615; a Fisher-z scale for them would be a further amendment
of 7.2, so it goes to the main session as a proposal, not into this design); the max rule's blindness to coherent shifts (the coherent-misfit
flag).

Re-check, once, by the same reviewer (reviews/2026-11-11-adversary-calibration-uncertainty-design-fresh-recheck.md):
VERDICT: NO BLOCKING. Both blocking findings RESOLVED; none of the later changes (steps 3, 4 and 6, condition iii and
the paragraph after it, the labelling of judgements) introduces a blocking flaw or changes what a pass means without
saying so. One sentence was added after the re-check and is not reviewed: the stated limit on step 6 (detection at
delta 4 is near certain by construction where seed variance is a small share of the denominator). It adds no rule; it
narrows what step 6 is claimed to show.

Proposed decision line (for the main session; not written to the decision log): "Calibration moves from hard bands to
history matching with target uncertainty (CALIBRATION-UNCERTAINTY-DESIGN.md): tuned rows only, by registry role; max
I <= 3 with the cut frozen on synthetic truths; contested and model-coded rows not scored; PLAYBOOK 4.4's report-only
applies to counted tests, not to a tuned row's variance-weighted use in a fit; the nine constants fitted only to hazy or
contested rows are judgement constants until the refit of section 6 says otherwise. Frozen scorers keep the band rule.
Bounded share rows (four today: G2_share, S1_harvesters, H1_bottom, H1_top) are scored on the empirical-logit scale with
the transport term carried there by the delta method, raw verdict beside. Fresh cross-family review
(gemini-4-argon) BLOCKING 2, both fixed (floor step 4 also through the wave's emulators; confirmation at 5 of 5), re-check
NO BLOCKING."
