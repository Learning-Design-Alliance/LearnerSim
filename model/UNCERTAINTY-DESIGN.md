# Target uncertainty as modelled measurement error (design draft, 10 Nov 2026)

David, 10 Nov: "Rather than saying 'very little can work as a true test' ... classify all this as degrees of
measurement uncertainty that we can model ... as with weather forecasting, some things we can predict well and others
we can't, and as long as we model that uncertainty, we can at least have a useful model until we get more evidence."

Status: draft for an adversarial review (adversary.py) before anything is built. Adoption in registrations and flights
is David's decision through the main session; it changes ("only real tests count").

## 1. The problem with roles

PLAYBOOK 4.4 turns each target's evidence into a role: firm with an adequate band is an acceptance test, soft is a fit
band, hazy is report-only. After this week's work (age matching, two-family blind grades, the soft rule as written),
the honest count of held-out targets that can act as tests is about 3 of 44. The other 41 are not worthless. They are
measured with more error, off-age, single-study, or built on a construct a model coded. A role throws that gradation
away. The weather-forecast view keeps it: every observation enters with its own error, and the forecast is judged by
how well calibrated it is, not by whether each observation passed.

## 2. Each target gets a total variance, fixed before any model value is read

For target k with source estimate z_k, the evidence variance is a sum of terms, each computed by a rule that is
committed before it is applied:

    V_k = V_source + V_measure + V_transport + V_hetero + V_construct

- **V_source:** the printed interval: ((hi - lo) / (2 x 1.96))^2. With no interval (QUAL), the target enters only as a
  sign or ordering constraint (section 3).
- **V_measure (reliability):** where the source's reliability is unreported (the `unreported` records), the attenuation
  range from a cited reliability range for the instrument, as `widened_band()` already computes. Until a range is
  cited, a default range for the instrument's class from a pre-stated table (teacher-made test .60-.90, standardised
  test .85-.95, multi-item self-report scale .70-.90, single item .40-.70, log statistic: none).
- **V_transport (age):** zero when the source is on-age (ON). Otherwise the variance of the estimate across age strata,
  where the source or a sibling source prints strata. Where none does, a default calibrated empirically from this
  week's pairs of a pooled estimate and its on-age stratum (AT1_d [sealed] against [sealed]; G4_skip [sealed] against [sealed]; P2
  [sealed] against [sealed]; P4_novice [sealed] against [sealed]; G4_map and others), computed once, blind to model values, and fixed.
- **V_hetero (single study, N):** the between-study variance tau^2: the source's own tau^2 or I^2 where it is a
  meta-analysis; else a field default for the estimate's metric (education meta-analyses' typical tau), pre-stated.
- **V_construct (ID, model-coded):** a multiplier on the other terms for a construct the source does not identify, or a
  model coded without a human reference (D1). It is large, and stated.

**Conflicting evidence is not just wide.** Where on-age and pooled evidence disagree in sign (LC_rho, TG_routine,
P4_novice), the target is a two-component mixture over the two estimates, not one wide normal, so the model is not
rewarded for sitting between two incompatible findings.

The grade (firm, soft, hazy, contested) stays as a description of the evidence, but no longer sets a role: it is
summarised by V_k.

## 3. How the variances are used

- **Calibration (tuned targets, history matching).** Implausibility I_k(theta) = |z_k - f_k(theta)| / sqrt(V_k +
  V_disc,k + V_em,k), as in Craig et al.'s history matching, which hm_*.py already implements. A setting is ruled out
  when the third-largest I_k exceeds 3. Sign-only targets enter as a soft constraint (a probit on the sign with a
  stated scale).
- **Held-out targets.** No longer pass/fail. The model's predictive distribution of each statistic (seed spread plus
  parameter uncertainty) is compared with the target's distribution: the probability integral transform (PIT) value
  and the log predictive density. Across the held-out set, the registration pre-states two criteria: **calibration**
  (the PIT values are compatible with uniform) and **sharpness** (the average predictive width, reported).
- **Flights (real learners).** Forecast verification: proper scoring rules (log score, CRPS), reliability diagrams for
  next-answer probabilities, and the coverage of stated intervals. "Maximise sharpness subject to calibration"
  (Gneiting) is the criterion.

## 4. Safeguards (what keeps this falsifiable)

1. **Widths are blind and fixed in advance.** The rule table and every V_k are computed and committed before the
   model's value for that target is read. A width never changes after a read except by re-running the same rules on
   new source evidence.
2. **A detection floor for the whole assay.** Before any real run, null and deranged worlds (a model with the
   mechanism removed, and one with targets permuted within family) are scored the same way. If they come out as
   calibrated as the real model, the targets are too wide to tell anything apart, and the result is UNINFORMATIVE,
   not a pass. Each target's information is reported: how far it moves the parameter distribution relative to its
   prior.
3. **Measurement uncertainty and model discrepancy are kept apart.** V_disc (whether the model's structure is right) is
   estimated separately, from held-out misfit across patterns, and reported. It is never absorbed into V_k, so a
   structural flaw cannot hide inside wide source error.
4. **Calibration is checked, not assumed.** Coverage is reported per target family (motivation, memory, social), so
   one well-calibrated family cannot mask another that is miscalibrated.

## 5. What changes and what is built

- The roles in PLAYBOOK 4.4 and "only real tests count" are replaced, for calibration and held-out scoring, by
  the variance and calibration rules above. Pre-registration, blind grading and the two-family rule stay.
- **Build:** `target_uncertainty.py` computes V_k per target from targets.yaml (most inputs exist: intervals, age
  status and strata, unreported records, grades and codes, construct flags); the default table and the empirical
  transport calibration are committed first; then the null-world floor on spent seeds. Nothing is adopted before
  David decides.

## 6. Revisions after the cross-family review (reviews/2026-11-10-adversary-uncertainty-design.md)

The reviewer (openai/gpt-6-sol) found that the draft could let a wrong model look calibrated. Each point is accepted
and changes the design:

1. **A joint observation model, not one variance per target.** Targets that share a study or an instrument get
   correlated errors: a block covariance with a pre-stated within-source correlation (a sensitivity range is reported).
   Implausibility and scoring use the covariance, so one miscalibrated test cannot count as several independent
   confirmations.
2. **No double counting.**
   - Reliability is a scale factor on the estimate (attenuation), carried as an uncertain parameter over its cited
     range and integrated out, not added as sampling variance.
   - Where the printed interval already includes measurement error or between-study heterogeneity (a random-effects
     prediction interval), nothing is added for it.
   - I^2 is never used as tau^2; only a printed or derivable tau^2 is.
3. **Age transport is an estimated shift, not a blanket inflation.** Where the source (or a sibling source) prints an
   age moderator or strata, the on-age value is predicted from it, with its uncertainty. Where none exists, the target
   keeps its direction but its size enters with an uninformative prior and is labelled direction-only. The six
   pooled/on-age pairs are reported as a descriptive check, not used as a default: they are few, not independent, and
   not exchangeable across metrics.
4. **A stricter rejection rule.** History matching uses the largest implausibility, taken jointly over the covariance
   (a Mahalanobis form across correlated targets), with a pre-stated cut. The third-largest rule let two badly missed
   targets pass.
5. **One untouched validation set.** Before any read, the held-out targets are split at random, within target family,
   into a discrepancy set (V_disc is estimated there) and a sealed validation set. The validation set is scored once
   and never used to estimate anything.
6. **Sharpness is binding.** The registration pre-states a minimum information gain over the prior, per family, and a
   per-family and per-age-group calibration check for flights. A model that is calibrated only because it is vague
   fails.
7. **The floor is separability, not caricatures.** Before calibration counts as a test, data are simulated from each
   rival mechanism (PROCESS 45's rivals) at the real sample sizes, and a pre-registered statistic must tell each pair
   apart, including on the joint (dependence) structure, not only on marginal scores. Null and permuted worlds stay as a
   minimum check.
8. **Conflicting evidence, specified.** A mixture has equal weights and each component's own variance. Where the
   components overlap enough that a prediction between them scores well (a pre-stated overlap measure), the target is
   reported as contested and low-information, not scored.

The review's decisive-evidence point stands as the long-run plan: independent on-age studies and learner flights that
measure targets jointly, scored out of sample against rival mechanisms.

## 7. The version to build (after the second review, reviews/2026-11-10-adversary-uncertainty-design-r2.md)

The second review found that section 6 closed the history-matching loophole but asked for things the evidence cannot
supply yet (within-source correlations nobody measured, a split of about 40 held-out targets into halves too thin to
use, a full rival simulation without joint data). Its minimum version, which this section adopts for approval:

1. **Two tiers.**
   - **Validation core (falsifiable).** A small, pre-registered set of observables that are on-age, independently
     sourced, and predicted differently by two rival mechanisms that are already implemented. Before it counts, a
     simulation at the real sample sizes shows that a pre-stated statistic separates those rivals. It is then scored
     once, on data or targets no fit has touched. Only the core can validate or falsify a mechanism.
   - **Descriptive tier (everything else).** All other targets keep their stated uncertainty and inform calibration and
     the forecast, but are labelled descriptive. A good fit there is reported as consistency, never as validation.
2. **Uncertainty per target, without invented structure.**
   - Printed uncertainty is kept as printed.
   - Reliability is a scale factor over a cited range, integrated out (numeric where a cited range exists; owed on 1: BF2_ratio, a ratio of two meta-analytic coefficients that needs a range for each part; not applicable where no scale is attenuated, and sampling uncertainty is carried instead: the P1 pair and P7 (bootstrap intervals), KPa_intuitive (binomial), N2_bottom (sampling interval plus a regression-to-the-mean sensitivity) and S1_harvesters (binomial plus a one-sided miss allowance); David, 11 Nov 2026).
   - An off-age target is shifted by a printed age moderator where one exists. Otherwise it is direction-only.
   - Correlated errors are modelled only where studies measured targets jointly (same sample). Elsewhere, a
     sensitivity range is reported, not an assumed correlation.
   - Conflicting findings are reported as contested and low-information, not scored as a mixture, until a joint or
     on-age study resolves them.
3. **Calibration (history matching) uses the largest implausibility** with a pre-stated cut per target (3, as now);
   no joint Mahalanobis rule until correlations are measured.
4. **No discrepancy estimated from the scarce held-out targets.** Model discrepancy is reported from calibration
   misfit only, and the validation core stays untouched by it.
5. **Flights are forecast verification:** proper scores (log score, CRPS) and coverage, by family and by age group,
   where the groups are large enough (a minimum per group is pre-stated). A flight's pass needs calibration and a
   pre-stated minimum sharpness, compared with a baseline model.
6. **What this changes.** For the descriptive tier, PLAYBOOK 4.4's roles become labels on the uncertainty, not gates.
   ("only real tests count") stays true for validation: only the core can validate. Adoption is David's decision,
   through the main session.

First build steps, none of which adopts anything:
- `target_uncertainty.py`: per-target uncertainty from targets.yaml, with the inputs listed in 2.
- The candidate list for the validation core: on-age, independent, discriminating targets whose rivals are implemented.
  From this week's work: AT4_r, P8_pre_post, P1_gain_1101b, plus G4_skip and NWa_r, whose direction clauses are firm.
- The separability simulation for that core.

### 7.1 Changes after the review of the final text (reviews/2026-11-10-adversary-uncertainty-design-final.md)

The final text was reviewed before approval (PROCESS 46 addendum). Accepted:

1. **The candidate list is a list to investigate, not a core.** A candidate enters the core only after a registered
   table shows it meets all four conditions: on-age measurement, an independent source, a statistic two implemented
   rivals predict differently, and both rivals implemented. "Its direction clause is firm" is not evidence of any of
   them. AT4_r, P8_pre_post, P1_gain_1101b, G4_skip and NWa_r are candidates to check, nothing more.
2. **One sealed assay, specified in full before it is chosen by looking.** The core is registered as one assay: the
   observable, its source and age match, the data boundary no fit has touched, the rival generators and their plausible
   parameter ranges, the statistic, and the pass criterion. The separability simulation shows useful power across
   those parameter ranges at each source's actual sample size. This is done before any target-informed selection or
   tuning of the candidate, and selection reasons are recorded.
3. **The descriptive tier is quarantined in writing.** No report, paper or page cites a fit on descriptive targets as
   support for a mechanism; such fits are reported as "consistent with", beside the core's result. A registration
   lists which targets informed calibration, so none is later presented as an independent check.
4. **The core's claims are limited to what it can separate.** It adjudicates only between the named rival pairs.
   Rivals that differ only in how targets co-vary (dependence), or only in magnitude on direction-only targets, are
   outside its claims unless jointly measured data or a magnitude statistic are added.
5. **Flight choices are fixed in the registration:** the baseline models (the flight-1 baselines, best logistic and
   IRT), the minimum learners per reported group, and the statement that a calibrated forecast shows forecasting
   skill, not that the model's mechanism is the cause.
6. **Errors that share an instrument are not independent** even across separate studies. Core candidates that share
   an assessment are treated as one source when counting independence.


### 7.2 Tuned off-age targets (David, 10 Nov)

David decided (10 Nov, option 2): an off-age tuned target enters calibration as an interval widened for the age gap,
not as direction-only. Held-out targets are unchanged: an off-age held-out target with no adopted age match stays
direction-only (section 7, item 2). Diagnostic targets are unchanged.

The rule (pre-registered, reviewed cross-family and amended before computing: out/audit/age-transport-default-2026-11-10.md,
reviews/2026-11-10-adversary-age-transport-default.md): for a tuned target with no age_status ON and no adopted age match
(under `--staged`, a staged age match counts as adopted), sd = sqrt(sd_band^2 + V_transport), centre unchanged.
V_transport is the sample variance of the source's printed age strata where the entry carries `age_strata`; otherwise
a fixed default per metric family, the source-weighted mean squared gap between a printed pooled estimate and its
printed on-age stratum (age-match step 1) from this week's age-match records: r-type 0.01648 (5 sources), d-type 0.1115
(2 sources, so the r-type pairs converted to d are added); other metrics (shares, ratios) take a relative fallback,
(0.877 x the band's largest magnitude)^2. No centre is shifted; the signed gaps showed no shift beyond 2 SE. A better
calibration fit on widened targets is not evidence that the default is right (`target_uncertainty.py`).
