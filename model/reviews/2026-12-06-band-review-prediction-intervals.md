# Band review: prediction intervals and re-centred bands for fourteen rows (D0067)

Written 6 Dec 2026 for the pull request that records D0067. A check of the registered bands against the inference
stance found that several bands were confidence intervals of a pooled mean where the target is one study like the
source's, that some were centred on the wrong stratum or outcome, and that two were sign bands the source cannot
carry. This file re-derives each from its source. **It contains no model value**: no band here was set, moved or checked
against a simulated reading. Every band was fixed, in `model/targets.py` and the registry, before any check that reads
the model was run (see Blindness).

## Blindness

The reader opened no run output, emulator output or reading of these rows, and no investigation or study note that
quotes one. Disclosed, because each could anchor a reader:

1. `model/targets.py` (`SETTLED_AS_CALIBRATION`, near the top) quotes an earlier simulated reading of P2_achievement
   beside its old band. It was seen while reading the file to edit it. P2_achievement's new band is mechanical: the tests
   row of Möller et al. (2009) Table 6 under the prediction-interval rule, with no choice left to the reader (the rival
   strata are listed below). The new upper edge (.85) contains that earlier reading; the old one (.80) did not.
2. `model/patterns.py`, read for the bands first registered, also shows the bands (not values) of three held-out keys.
   No band, choice or reading here concerns them. The exposure is reported for the held-out record's keeper.
3. The fast tier was run after the bands were fixed (Checks, below). Its IDENTITY check compares stored pattern verdicts,
   and two of them changed: in two stored version summaries LD is no longer listed among the failed patterns. That is a
   verdict against a band, not a value, and it was seen after every band here was written; nothing was changed after it.
   It is recorded because it is the case the band-review rule exists for: a band edit that turns a failing pattern into
   a passing one. The LD bands were widened because the source's own intervals are wider than the old bands (LD_low's
   old band was narrower than the source's confidence interval and centred on 0, which the source does not estimate).

## The rule each band follows

The inference stance's rule (i): where the target is "a study like these" (the simulator runs one cohort under one
design), the band is the 95% prediction interval, V = SE² + τ² (Higgins, Thompson & Spiegelhalter, 2009). τ² is the
printed between-study variance where the source prints one; otherwise the DerSimonian-Laird estimate from the printed Q
or from the source's own per-study effects, said which; otherwise the field default (correlations .01 on Fisher z, d .04),
with the band also given at 0 and at twice the default. A single study in a heterogeneous literature takes the field
default too. Correlations are carried on Fisher z with t on k − 2 df and back-transformed, so the bands are asymmetric
about the printed estimate, which is the centre. Every number was rounded once, at print, from unrounded inputs.

A band that admits zero cannot accept a direction. Where the new band does, the registry's direction clause moves from
`acceptance` to `fit-band` (`target_grades.clause_role`), each with a `band_task` of status `reviewed` saying why: the
prediction interval admits the null although the pooled estimate does not. Its grade does not move. The size clauses'
texts now state the new bands and the band each was graded on.

Limitation: `model/target_uncertainty.py` reads a finite band as a symmetric 95% interval about its midpoint. The two
variances below are recorded for the scorer that reads them (`score_rule.py`'s asymmetric rule); in
`target_uncertainty.py` an asymmetric band is still read about its midpoint.

## Bands

| row | was | centre | low | high | interval_type | τ² and its source |
|---|---|---|---|---|---|---|
| BF1_context | ci-mean [-.30, -.12] | -.21 | -.48 | .10 | prediction | .016, DerSimonian-Laird on Fang et al.'s nine primary-school effect sizes (Table 1; Q 349.1 on 8 df, I² .98) |
| G1R_map | judgement, mean ± .08 | .13 | -.06 | .31 | prediction | .0088, DerSimonian-Laird on Van Yperen et al.'s Appendix S3 education rows (one row left out; below) |
| G1R_pap | judgement | .10 | -.11 | .30 | prediction | .011, DerSimonian-Laird, Appendix S3 education rows |
| G1R_pav | judgement | -.14 | -.29 | .02 | prediction | .0062, DerSimonian-Laird, Appendix S3 education rows |
| G1_pap, G1_pav | as G1R_pap, G1R_pav | | | | prediction | shared with G1R_* (same source and band, as before) |
| LD_low | judgement [-.10, .10] | -.10 | -.64 | .44 | prediction | field default .04 (d; one paper) |
| LD_high | sign (> 0) | .40 | -.21 | 1.01 | prediction, **report-only** | field default .04 |
| RE1 | ci-mean / judgement [.12, .22] | .18 | -.06 | .40 | prediction, asymmetric | .013, derived from the printed I² and the overall CI (not printed) |
| RE2 | [.03, .13] | .06 | -.09 | .21 | prediction, asymmetric | .0054, derived from the printed I² and the overall CI |
| PH_intrusive | sign, centred -.27 | -.30 | -.47 | -.09 | prediction (now constant) | field default .01 (one study) |
| PH_supportive | sign, centred .22 | .25 | .05 | .43 | prediction (now constant) | field default .01 |
| P2_achievement | judgement [.55, .80], all measures | .74 | .58 | .85 | prediction | .02, printed (Table 6, PV) |
| V8E_r_effort_pre | union of two sampling CIs at n 586 [-.02, .22] | .10 | -.13 | .32 | prediction (union of two) | field default .01 (one study) |

Rows whose band admits zero (BF1_context, the G1 rows, LD_low, LD_high, RE1, RE2, V8E_r_effort_pre) are reported beside
their verdict as uninformative about the sign at the cut.

### BF1_context

**Source.** Fang, J., Huang, X., Zhang, M., Huang, F., Li, Z., & Yuan, Q. (2018). The big-fish-little-pond effect on
academic self-concept: A meta-analysis. *Frontiers in Psychology, 9*, 1569. https://doi.org/10.3389/fpsyg.2018.01569.
Table 3, primary school: β -.21, Z -4.98 (SE on z .043). Table 1 lists the nine primary-school effect sizes and Ns.

**Derivation.** DerSimonian-Laird on the nine Fisher-z effects (variance 1/(N − 3)): Q 349.1 on 8 df, I² .977, τ² .0159;
its mean, -.217, reproduces the printed -.21 (the printed CI of that row is not consistent with its Z, so the SE is taken
from Z). PI about the printed centre, t on 7 df: [-.48, .10]. At τ² 0: [-.30, -.11]; at 2τ²: [-.57, .22]. REML gives
τ² .0138 (a little narrower). One source, Liou (2014), contributes two effect sizes from one sample; left as printed.

### G1R_map, G1R_pap, G1R_pav (and G1_pap, G1_pav)

**Source.** Van Yperen, N. W., Blaga, M., & Postmes, T. (2014). A meta-analysis of self-reported achievement goals and
nonself-report performance across three achievement domains (work, sports, and education). *PLoS ONE, 9*(4), e93594.
https://doi.org/10.1371/journal.pone.0093594. Tables 3-5, education rows: MAp r .13 (k 72), PAp .10 (k 75), PAv -.14
(k 55); SE from each row's Z. Appendix S3 lists the primary correlations.

**Derivation.** τ² is not printed. DerSimonian-Laird on the Appendix S3 education rows: MAp τ² .0088, PAp .0107, PAv
.0062 (REML .0091, .0115, .0072). The appendix holds more education rows than the tables count for MAp (84 against 72)
and PAp (86 against 75); PAv matches (55). One MAp row (Bandalos, Finney & Geske, 2003) is printed as r .90, outside
the range Table 2 prints for that cell; it is left out (k 83). Kept, it gives τ² .035 and a band of [-.24, .46]. The
centre and SE come from the printed tables, τ² from the appendix. PI, t on k − 2 df:

| row | band | at τ² 0 | at 2τ² |
|---|---|---|---|
| G1R_map | [-.06, .31] | [.10, .16] | [-.13, .38] |
| G1R_pap | [-.11, .30] | [.07, .13] | [-.19, .37] |
| G1R_pav | [-.29, .02] | [-.17, -.11] | [-.35, .08] |

G1_pap and G1_pav share these bands, as they shared the old ones. Rival, not taken: disattenuating for the harness's
true-goal readout (1/√reliability), which would widen the band and move its centre outward; the source reports observed
correlations, as the harness reads.

### LD_low and LD_high

**Source.** Smith, M. A., & Karpicke, J. D. (2014). Retrieval practice with short-answer, multiple-choice, and hybrid
tests. *Memory, 22*(7), 784-802. https://doi.org/10.1080/09658211.2013.831454. Table 10, short answer minus multiple
choice (d): Experiment 1 -.37 [-1.09, .35], 2 .08 [-.56, .72], 3 -.07 [-.65, .51], 4 .40 [-.07, .87].

**LD_low** (Experiments 1-3, low retrieval success). Inverse-variance pool: -.10, SE .188, [-.47, .27]; Q .85 on 2 df,
so DerSimonian-Laird gives 0. All three come from one paper and one population, so the field default for d (.04) is
added: [-.64, .44]. At 0: [-.47, .27]; at .08: [-.77, .57]. The old band [-.10, .10] was narrower than the source's own
interval and centred on 0.

**LD_high** (Experiment 4). The source's only high-success estimate spans 0 ([-.07, .87]), so a sign band is not
supportable. Prediction interval with τ² .04: [-.21, 1.01] (at 0: [-.07, .87]; at .08: [-.33, 1.13]). The row becomes
report-only (`targets.STAT_IN_DOUBT`) and its type a scalar band. LD_high_paired shares the source and is not changed here.

### RE1 and RE2

**Source.** Wu, H., Guo, Y., Yang, Y., Zhao, L., & Guo, C. (2021). A meta-analysis of the longitudinal relationship
between academic self-concept and academic achievement. *Educational Psychology Review, 33*(4), 1749-1778.
https://doi.org/10.1007/s10648-021-09600-1. Childhood: achievement to self-concept .18 [.15, .22] (Table 3, p. 1767);
self-concept to achievement .06 [.04, .08] (Table 4). Overall paths: Q(60) 874.78, I² 92.21%, [.12, .18] (61 studies);
Q(61) 372.51, I² 85.2%, [.07, .11] (62 studies) (Table 2).

**Derivation.** τ² is not printed (robust variance estimation). From the overall path, τ² = I² × N × SE², with SE from
the printed CI: RE1 .0133 (τ .115), RE2 .0054 (τ .073). The two variances about the printed centre are the printed
half-widths (one on each side) plus τ², t on the childhood cell's df:

| row | band | SD below | SD above | at τ² 0 | within-age τ² instead |
|---|---|---|---|---|---|
| RE1 | [-.06, .40] | .120 | .111 | [.15, .22] | [-.05, .39] (τ² .0124) |
| RE2 | [-.09, .21] | .078 | .076 | [.04, .08] | [-.08, .20] (τ² .0048) |

Both admit 0. The RE2 ≤ RE1 + .03 ordering clause is not a band and is not changed.

### PH_intrusive and PH_supportive

**Source.** Moroni, S., Dumont, H., Trautwein, U., Niggli, A., & Baeriswyl, F. (2015). The need to distinguish between
quantity and quality in research on parental involvement: The example of parental help with homework. *The Journal of
Educational Research, 108*(5), 417-431. https://doi.org/10.1080/00220671.2014.901283. Table 1 (p. 423): correlations of
the two help styles with the grade-6 reading test, the grade-6 grade and the grade-5 ELFE reading test. Table 2,
Model 3a (reading test): SE .03 (supportive) and .04 (intrusive), from a clustered, multiply imputed model.

**Derivation.** Partial r with grade-5 ELFE controlled, from Table 1: supportive .250 on the test, .210 on the grade;
intrusive -.296 and -.266. The earlier centres (.22, -.27) match the grade column; the harness reads a test, so the test
column is the centre. Prediction interval with the field default .01 (one study): supportive [.05, .43], intrusive
[-.47, -.09]. At 0: [.19, .30] and [-.37, -.22]; at .02: [-.03, .49] and [-.53, -.02]. Rival (grade column): [.01, .39]
and [-.45, -.06]. Both rows change from sign bands to scalar bands. The ELFE test's reliability (alpha .62) and the
sample's age (grades 5-6, mean age 9.8 at the first wave) are recorded; the bands do not correct for either.

### P2_achievement

**Source.** Möller, J., Pohlmann, B., Köller, O., & Marsh, H. W. (2009). A meta-analytic path analysis of the internal/
external frame of reference model of academic achievement and academic self-concept. *Review of Educational Research,
79*(3), 1129-1167. https://doi.org/10.3102/0034654309337522. Table 6, tests: Fisher z .95, PV .02, r .74 [.72, .76];
Table 1, tests k 40 (N 100,637).

**Derivation.** PV is read as the between-study variance on z; checked: (PV + v)/k with v ≈ .0004 gives SE .0226, which
reproduces the printed CI, and the all-samples row checks the same way. The harness correlates two tests, so the tests
row is the stratum (the old band was centred on all measures, .67). Prediction interval, t on 38 df: [.58, .85]. Printed
PV is rounded; .015 to .025 gives lower edges .56-.60 and upper edges .83-.85.

### V8E_r_effort_pre

**Source.** Putwain, D. W., Nicholson, L. J., Pekrun, R., Becker, S., & Symes, W. (2019). Expectancy of success,
attainment value, engagement, and achievement: A moderated mediation analysis. *Learning and Instruction, 60*, 117-125.
https://doi.org/10.1016/j.learninstruc.2018.11.005. Table 3, latent r of T1 achievement with T2 engagement .16 (n 586)
and with T4 engagement .07 (n 433, section 2.1); 36 classes, mean 16.3 pupils each; ICCs at most .05 (engagement) and
.10 (achievement).

**Derivation.** Each correlation multiplied by the readout's √.80 (.143, .063). The old lower edge used n 586 for the T4
correlation and no clustering. Each now on its own n, with the design effect 1 + (m − 1)ρxρy = 1.08. At τ² 0: T2
[.069, .215], T4 [-.025, .149], union [-.03, .22] (the sampling-only rival). With the field default .01 (one study, as
the stance requires): T2 [-.05, .32], T4 [-.13, .25]; union [-.13, .32], centre .10. At .02: [-.20, .38]. The direction
clause's earlier `band_task` (not derivable) is replaced by a `reviewed` one: no on-context band clear of zero exists,
and a prediction interval would not be clear of zero even if one did.

## Rows confirmed, not changed

- **P5_item_repeat** stays report-only, with no centre (`interval_type` judgement). Its registered source does not report
  the estimand; the internal analysis that might is withheld from this repository. Nothing to rebuild.
- `patterns.BANDS` keeps every band as first registered; the new bands are in `targets.CORRECTED` (and `V8F_*`) and the
  registry.

## Checks

Fast tier, contributor checks, target registry (`--check`: the 51 problems that predate this change, none new), name
check on the changed files. The band edits change the fast tier's reference: two stored version-summary verdicts move
(LD in each), and nothing else (no statistic). The reference is regenerated with `--update-reference` in the same commit;
its SHA-256 moves from ba9c6ede…a7d164 to e43164a5…31f4f. P2_achievement and PH_supportive are fast targets; both are
still gated, on the new bands.
