# Age-transport variance for off-age tuned targets (rule written 10 Nov 2026, before any default is computed)

David, 10 Nov: off-age tuned targets enter calibration as intervals widened for the age gap (option 2), not as
direction-only. Held-out targets do not change: an off-age held-out target with no adopted age match stays
direction-only (UNCERTAINTY-DESIGN.md 7.2). This file fixes the rule for V_transport (UNCERTAINTY-DESIGN.md section 2,
the V_transport bullet) before it is computed, then records the computation once.

Blindness: written from the source side only (UNCERTAINTY-DESIGN.md, target_uncertainty.py, the source fields of
targets.yaml, the age-match records of 9-10 Nov, out/audit/tuned-hazy-bands-2026-11-10.md, PROCESS 46). No model value,
no ledger model map, no discrimination file, no [PREREGISTRATION.md](../../PREREGISTRATION.md), no `traces/` output, no run output, nothing under
a private research file of the programme was opened. Disclosure: several candidate pairs' source values (AT1_d [sealed] / [sealed], G4_skip [sealed] / [sealed], P2
[sealed] / [sealed], P4_novice [sealed] / [sealed]) are printed in UNCERTAINTY-DESIGN.md and in the age-match records, so they were seen
before this rule was written. They are source values, not model values; the rule below does not choose among pairs by
their values.

## 1. Rule (pre-registered)

**1.1 Which pairs qualify.** A pair is a pooled estimate and its on-age stratum of one estimand, where:
- both are point estimates printed by the source (not computed by us from other printed numbers, not read off a plot);
- they come from one source, or from a sibling source: a companion publication of the same analysis (its supplement,
  erratum or the authors' own report of the same pooled data set). An independent study of the same estimand (a
  replication, an AGE-MATCHED-SOURCE study) does not qualify: its gap from the pooled estimate mixes between-study
  heterogeneity, which V_hetero carries separately, with the age gap;
- the stratum is the one age-match rule step 1 picks (out/audit/age-match-rule-2026-11-09.md: the narrowest printed
  stratum inside ages 8-11, else the narrowest containing 8.5-10.5 within ages 6-12), whether or not it prints an
  interval (a step-1 stratum with a printed point and no interval, verdict NOT-DERIVABLE, still qualifies). A stratum
  that fails the span rule does not qualify. A continuous age slope is not a stratum;
- both are on the same metric (the same statistic, on the same scale, as printed).

Pairs are taken from this week's age-match records only, fixed here: reviews/2026-11-09-age-match-a.yaml,
reviews/2026-11-09-age-match-b.yaml, reviews/2026-11-10-ladder-search.yaml (its rule-step-1 blocks) and
reviews/2026-11-10-tuned-age-match.yaml, with the pooled estimate read from the same record or from the entry's
`source.locator` in targets.yaml. Every record in those files is screened, every qualifying pair is used, and every
screened candidate is listed with the reason it qualifies or not. Entries that share a source and an estimand (for
example P2_self_concept and P2-SC) count once. Two estimands from one source table (for example low- and high-prior
learners) count as two pairs; the dependence is noted.

**1.2 Metrics: separate defaults per metric family, in the family's own units.** Two families:
- **d-type:** standardised mean differences (d, g, SMD, standardised gains);
- **r-type:** correlations (r, rho, latent r), standardised regression or path coefficients (beta), partial r, and
  differences of these.

Why per family in natural units, not a scale-free form: the age gap is a property of the effect, not of how precisely
it was estimated. A gap in units of the pooled estimate's SE or band half-width would scale with the pooled study's
precision: a k = 100 meta-analysis has a tiny SE, so its gap would read as many SEs, and that multiple, applied to a
single-study tuned band, would inflate it for a reason (the pair source's precision) that has nothing to do with the
tuned target's age gap. A gap relative to the size of the estimate is unstable near zero and undefined under sign
change. The natural-unit form keeps the widening in the units the band is in.

Targets in other metrics (proportions, shares, dimensionless ratios of coefficients, unstandardised or count-scale
quantities) have no family default. They get the **relative fallback** (1.4). The family of each off-age tuned target
is assigned from its `estimand.unit` text and listed in section 3 with the reason.

**1.3 Estimator.** For a family with pairs i = 1..n, gap_i = stratum_i - pooled_i (signed, listed), and

    V_family = (1/n) * sum_i gap_i^2          (the mean squared gap; its root is the RMS gap)

No sampling variance is subtracted: the stratum's SE is not printed for every pair, and leaving it in widens rather
than narrows. The mean signed gap is reported beside it (a check on direction: a systematic sign would be a shift,
which this rule does not apply). As a sensitivity, reported and not used, the median-based estimate
median(gap_i^2) / 0.455 (the median of chi-square on 1 df).

**Minimum: 5 pairs per family.** A variance from fewer than 5 squared gaps is too unstable to fix once (with 4 df its
95% range spans about 0.36 to 8.6 times the true value).

**1.4 Fallbacks.**
- *A family with fewer than 5 pairs:* the other family's pairs are converted to its metric, each estimate converted
  before the gap is taken (equal-group conversions, r = d / sqrt(d^2 + 4); d = 2r / sqrt(1 - r^2)), and V_family is the
  mean squared gap over all pairs in that metric. Converted pairs are marked.
- *Other metrics (relative fallback):* V_transport = (c x |centre|)^2, where centre is the target's interval centre and
  c is the RMS over all qualifying pairs (both families) of |gap_i| / max(|pooled_i|, |stratum_i|), a scale-free
  ratio bounded by 2. It uses at least 5 pairs.
- *Fewer than 5 qualifying pairs in all:* no default exists; off-age tuned targets with no source strata stay
  direction-only, and David is told.

**1.5 A source-printed strata variance comes first.** Where the target's own source (or a sibling source, as in 1.1)
prints point estimates of the target's own estimand in two or more age strata, V_transport for that target is the
unweighted sample variance (n - 1 denominator) of those printed stratum points. It is recorded on the entry as
`age_strata` in targets.yaml (strata, values as printed, locator, metric), written from the source text only, and only
where the metric is the band's own. Otherwise the default for the target's family applies.

**1.6 Application.** For a tuned target whose `age_status` is not ON and that has no adopted age match (under
`--staged`, a staged age match counts as adopted, as for held-out), the form is `interval`, centred where the band
(after the reliability widening) is centred, with

    sd = sqrt(sd_band^2 + V_transport)

where sd_band is the SD the band would have on-age ((hi - lo) / (2 x 1.96), after the reliability widening). V_transport
is added in quadrature to the SD, never to the band edges. One-sided, contested and not-scored tuned targets keep
their current forms (no centre to widen). Held-out targets do not change. Diagnostic targets do not change (they are
reported, never decide). The note on each widened target names the V_transport value and its basis (source strata or
the family default).

**1.7 Fixed once.** The default is computed once, from the pairs in 1.1, and written in section 2. It is not refitted
when a pair is added or a model value is read; a change needs a new dated rule and a review (PROCESS 46).

## 1A. Amendment after the cross-family review (reviews/2026-11-10-adversary-age-transport-default.md; committed before computing)

The review (openai/gpt-6-sol) was weighed point by point. Taken:

1. **Pairs are not independent when they share a source (review 3).** The minimum counts *sources*, not pairs: at least
   5 independent sources per family. The estimator weights sources equally: within a source, the squared gaps of its
   pairs are averaged; V_family is the mean of those source means. The relative fallback's c is computed the same way
   (RMS over sources of the within-source RMS ratio), with at least 5 sources. Pairs of one source that share stratum
   studies (P4_novice, P4_expert) are one source.
2. **The relative fallback must not vanish at a zero centre (review 2).** It becomes V_transport = (c x m)^2 with
   m = max(|lo|, |hi|) of the target's band (after the reliability widening), the largest magnitude the band admits, not
   |centre|. A band touching zero on one side still gets the width of its other edge.
3. **A systematic shift is checked, not only a spread (reviews 1, 2, 5).** For each family the signed gap is also taken
   in the direction of the pooled estimate, s_i = (stratum_i - pooled_i) x sign(pooled_i) (negative: the on-age effect
   is smaller in the pooled direction or reversed). Its source-weighted mean and that mean's standard error are
   reported. The rule does not shift any centre (UNCERTAINTY-DESIGN 7.2 shifts only by a printed age moderator); if the
   mean is more than 2 SE from zero, the result says so and it goes to David as a finding: a variance cannot represent
   a shift, and a wide interval around a shifted centre can still miss.
4. **What the gap contains, stated (review 1).** The pooled estimate usually includes the stratum, which shrinks the
   gap; the stratum's sampling error, left in (1.3), inflates it. The two act in opposite directions and neither is
   corrected. V_transport therefore also carries composition and measurement differences between strata, not age
   alone; it is a stated default, not an estimate of a developmental effect.
5. **What the widening can and cannot show (review 3).** Widening a tuned interval only makes a tuned target easier to
   meet. A calibration that fits better on widened tuned targets is not evidence that the default is right; the
   default stays an assumption until it is checked against independent age-stratified estimates that no fit used. The
   number of tuned targets widened, and by how much, is reported with every calibration that uses them.
6. **The d-r conversion is a fallback only (review 2).** The equal-group conversion is used only if a family has fewer
   than 5 sources, and converted pairs are marked. Grouping betas and partial r with r is kept: the tuned bands
   themselves are on those scales, and no pair source prints a conversion between them.

Not taken, with the reason:
- **An age-distance-dependent model of shift and variance (review 4).** It would add a mechanism the pairs cannot
  support: most pooled estimates print no mean age, so the age distance of a pair is not known, and 5-10 sources cannot
  fit a slope and a residual variance. Recorded as the long-run fix (independent age-stratified estimates, predicted
  coverage at stated age gaps, scored on estimates no fit used), for David.
- **Rival separability (review 5).** The rule fixes a widening; it does not adjudicate rivals. Point 3 above reports
  the shift-versus-spread question rather than resolving it.

These changes are taken from the review; points 1-3 modify the estimator, so under PROCESS 46's addendum David may ask
for a further review of this amendment.

## 2. Computation

(Written after the review and its amendment, above. Computed once by `target_uncertainty.transport_defaults()` from
`TRANSPORT_PAIRS`; `target_uncertainty.py --check` fails if the code's defaults move from the values below.)

### 2.1 Screening (every record in the four files of 1.1)

Qualifying pairs (gap = stratum - pooled; signed shift s = gap x sign(pooled)):

| source (independent unit) | record key | family | pooled | on-age stratum | gap | s | locator |
|---|---|---|---|---|---|---|---|
| Mezulis et al. 2004 | AT1_d | d | [sealed] | [sealed] (8-11 years) | [sealed] | [sealed] | pooled p. 721, k 503; Table 3 p. 731, k 111 (age-match-a) |
| Tetzlaff et al. 2025 | P4_novice | d | [sealed] | [sealed] (primary education) | [sealed] | [sealed] | abstract; Table 1, low prior, j 2 k 4 (ladder-search) |
| Tetzlaff et al. 2025 | P4_expert | d | [sealed] | [sealed] (primary education) | [sealed] | [sealed] | abstract / Table 1, k 88; Table 1, high prior, j 2 k 4 (age-match-b) |
| Schwinger et al. 2014 | G4_skip | r | [sealed] | [sealed] (elementary school) | [sealed] | [sealed] | abstract, k 49; Table 3, k 6 (age-match-a) |
| Fritz et al. 2023 | G4_map | r | [sealed] | [sealed] (primary) | [sealed] | [sealed] | Table 4, 24 studies; Table 5, 2 effects (age-match-b) |
| Simonsmeier et al. 2022 (+ supplement, sibling) | P8_pre_gain | r | [sealed] (rNG) | [sealed] (primary education, rNG) | [sealed] | [sealed] | Table 2, 69 studies; Supplementary Table S1, j 19 (ladder-search, step-1 block) |
| Fang et al. 2018 | BF1_context | r | -0.28 | -0.21 (primary school) | +0.07 | -0.07 | Results, k 56; age moderator, k 9 (tuned-age-match) |
| Moller et al. 2009 | P2_self_concept (= P2-SC) | r | 0.10 | 0.27 (before Year 7) | +0.17 | +0.17 | Table 3 p. 1148, k 69; p. 1152 (tuned-age-match) |

Screened and not qualifying:
- *No printed point for the step-1 stratum:* AT5_d (children k 2, excluded by the authors), LA_r (count only), LA_diff
  (the step-1 stratum is Table 6's 6-10 'total' row, whose value is not in the records; the G_q rows in the locator are a
  domain subset whose pooled counterpart is the stem-equivalent subset, so not one metric), KPg_gap.
- *Stratum eligibility not established:* RE1 and RE2 (Wu et al. 2021 'childhood' prints values, but whether it lies
  within ages 6-12 and contains [sealed]-[sealed] is unread), NWa_r (Kim 2005 'elementary' is K-5, beyond the span rule).
- *A slope, not a stratum:* IL1_d1 (Brunmair & Richter), G1R_map/pap/pav (Van Yperen, continuous age), P8_pre_gain's
  age slope (the educational-level stratum above is used instead).
- *No pooled estimate to pair:* the source's own sample is on-age or single-study (D1_interactivity, D1_trap,
  V8E4_PF2_value_direct Putwain Year 6, V8E_ach_to_value Garon-Carrier, P8_pre_gain's absolute gain rAG, which has no
  stratum).
- *An independent study, not a stratum ([sealed]):* every ladder-search replication (P3_d10, NWa_r, AT3_beta, LC_rho,
  N2_bottom, G2_partial, G3_pap, KPa_intuitive, TK_trap, B1_test, TG_routine, RF1_d, P4_novice's Leahy & Sweller),
  LF_rt (AGE-MATCHED-SOURCE).
- *No on-age stratum:* the NO-ON-AGE-ESTIMATE and remaining NOT-DERIVABLE / NEEDS-PDF records.

### 2.2 Defaults

- **r-type: V_r = 0.01648** (RMS gap 0.128), from **5 sources, 5 pairs**: mean of 0.0036, 0.0225, 0.0225, 0.0049,
  0.0289. Signed shift: mean -0.028, SE 0.063 (within 2 SE of zero: no systematic shift reported). Sensitivity (not
  used): median-based 0.049.
- **d-type: 2 sources (Mezulis, Tetzlaff), fewer than 5: fallback 1.4.** The 5 r-type pairs converted to d
  (d = 2r / sqrt(1 - r^2), each estimate before the gap) are added: **V_d = 0.1115** (RMS 0.334), 7 sources, 8 pairs,
  5 of them converted. Signed shift -0.063, SE 0.125 (within 2 SE). Sensitivity (not used): 0.204. No off-age tuned
  target is d-type, so V_d is not applied today.
- **Relative fallback (other metrics): c = 0.877**, from 7 sources (ratios per source 0.244; Tetzlaff RMS 1.147 of
  1.574 and 0.393; 0.207; 0.888; 1.648; 0.250; 0.630). V_transport = (0.877 x max(|lo|, |hi|))^2.
- **Source strata (1.5)** are on the entry as `age_strata` in targets.yaml for BF1_context (Fang: -0.21, -0.28, -0.32,
  -0.23; V 0.00247) and P2_self_concept / P2-SC (Moller 2009: 0.27, 0.01, 0.09; V 0.01773). They take precedence over
  the default.

## 3. Off-age tuned targets: family and effect

The 27 tuned targets not ON (13 PART, 14 OFF). Family from `estimand.unit` (`target_uncertainty._family`, with
`FAMILY_OVERRIDE` where the unit text does not settle it). Forms before and after are the same: the change is the width.

- **Widened, r-type default (V 0.01648):** DC2_far, DC2_gap (difference of standardised paths), DC4_near_minus_far
  (difference of latent r), G1R_map, G1R_pap, G1R_pav, RE1, RE2, RE4_r, V8E4_PF2_value_direct,
  V8E5_effort_on_value_given_sc, V8E_ach_to_value, V8E_r_effort_pre (13).
- **Widened, source strata:** BF1_context (live only; under --staged its age match is adopted and it is on-age),
  P2_self_concept, P2-SC (3).
- **Widened, relative fallback (other metrics):** BF2_ratio (ratio), DC3_far_ratio, DC3_near_ratio (ratios), G2_share
  (percentage), H1_bottom, H1_top (proportions), S1_harvesters (share) (7).
- **Unchanged, contested (not scored):** DC1_near, RE4_coef, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc
  (V8F_TE3 would be r-type: its band is the converted standardised coefficient).

Counts (`python3 target_uncertainty.py`, interval / direction / contested / not-scored):
- live, tuned: 31 / 0 / 6 / 0 before and after; off-age tuned intervals widened 0 -> 23.
- staged, tuned: 31 / 0 / 6 / 0 before and after; widened 0 -> 22 (BF1_context staged on-age).
- held-out and diagnostic: unchanged (live held-out 1 / 40 / 1 / 2, staged 17 / 24 / 1 / 2).

The widening is large for the relative fallback where the band is single-study and the metric is a share or a ratio
(H1_top sd 0.060 -> 0.369; BF2_ratio 0.115 -> 0.625): those targets now constrain calibration little. Per 1A.5, a
better calibration fit on these widened targets is not evidence that the default is right.
