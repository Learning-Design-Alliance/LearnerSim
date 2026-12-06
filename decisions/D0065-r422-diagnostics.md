# D0065 Diagnostics for two subsystem tests: belonging year to year, effort within a sitting (#422)

Recorded 6 Dec 2026. Proposed and tested by an agent for the maintainer, as issue #422 asks, on the 1.1.0 release base
(D0063, D0064). Every key is report-only and draws nothing: no existing statistic moves, no band, target or fast target
is edited, and no key is scored. A key becomes a target only with a registry entry and its own band review. The
real-data readings these are compared with have not been made; this record fixes the model's side first.

**Keys** (`model/patterns.py`, `r422_belonging` and `r422_rapid`, computed in `main()` on the standard run).
- `bel_next_ach_beta`: the standardised partial coefficient of maths belonging at the end of year 1 (the last school
  day before the break, read before the break) on maths achievement at the end of year 2, controlling for year-1 maths
  (the spring sitting, form 1301, the same sitting P13 reads). Each of the three variables is z-scored within class and
  one OLS is fitted pooled over classes, so the coefficient is in within-class SD units. Classes are the same in both
  years of the standard run.
- `bel_resid_stability_1y`: r of year-1 and year-2 maths belonging (end of each year), each class-demeaned and
  residualised (linear, pooled) on that year's class-relative maths standing. Standing is the mean of the weekly
  class-relative z that `weekly_belonging` receives, over the second half of the year (days 90-179 and 270-359), the
  definition of the within-year diagnostic `model/diag/c1_belonging_pp.py`. `bel_raw_stability_1y` is the same r without
  the residualisation, beside it. The weekly z is recorded by the existing read-only wrapper on the main world.
- `sitting_rapid_acc_coupling`: the within-learner r across sittings between a sitting's rapid share and its accuracy on
  unrushed attempts. A sitting is one learner's maths attempts on one day (as PS's). Each sitting's two values are
  centred on the learner's mean over their eligible sittings, then pooled. A sitting is eligible with at least 5
  attempts and one unrushed; a learner needs two eligible sittings. NaN when no centred rapid share varies. Beside it:
  `sitting_rapid_share` (rapid share of maths attempts), `sitting_rapid_n_eligible` and `sitting_rapid_n_varying`
  (eligible sittings whose centred rapid share is not zero): the positivity counts.

**The rapid threshold, and the rival rule.** The issue says "the item's rapid threshold" without a rule. The primary rule
is Wise's normative threshold NT10 (10% of the item's mean response time over all attempts, capped at 10 s), the
convention a real-data reading would use. On the model it flags almost nothing: the model's rapid guesses take 2 s or
more (5th to 95th percentile about 2.0 to 5.6 s on seed 0, N 1500, measured on the log before this change) while its maths items' mean response times are a few
seconds (the median of its other attempts is about 6 s), so NT10 thresholds sit near 1 s. Under NT10 the key is
therefore undefined or rests on very few sittings, and the positivity counts say which. NT30 (30%, the same cap) is
reported beside it as `*_nt30`: it flags about 5% of maths attempts. A fixed 5 s threshold was also measured
and not adopted: it flags 87% of guesses but 15% of other attempts, so its rapid share is mostly not rapid guessing. The
reading should be made under both NT10 and NT30, and the comparison with the model is made under the rule the model
can answer; a model that cannot answer under NT10 is a finding about its response-time scale, not a null.

**Seed readings** (seeds 0-2, N 1500, the standard run on the release base):

| key | mean | seed interval (t2) | seeds 0 / 1 / 2 |
|---|---|---|---|
| `bel_next_ach_beta` | +0.097 | [+0.066, +0.128] | +0.107 / +0.083 / +0.102 |
| `bel_resid_stability_1y` | 0.981 | [0.973, 0.989] | 0.980 / 0.985 / 0.978 |
| `bel_raw_stability_1y` | 0.970 | [0.960, 0.981] | 0.967 / 0.975 / 0.969 |
| `sitting_rapid_acc_coupling` | +0.002 | [-0.012, +0.016] | +0.003 / +0.007 / -0.004 |
| `sitting_rapid_acc_coupling_nt30` | -0.288 | [-0.297, -0.278] | -0.286 / -0.285 / -0.292 |

Positivity: under NT10 the rapid share of maths attempts is 0.000036-0.000055 and 322-787 of 33824-38158 eligible sittings have a centred rapid share that is not zero, so the NT10 coupling rests on about 1-2% of sittings and is read as not answerable on the model, not as a null. Under NT30 the share is 0.051-0.058. The interval is mean ± t(2) × SD / √3 over the three seeds.

**Test.** `checks/test_r422_diagnostics.py`, 14 of 14: the beta equals the closed-form partial from the pooled
within-class correlations for a planted positive and a planted negative coefficient, and is unchanged by class offsets
and class-specific scales; the residual stability is .6 exactly from orthonormal parts with class offsets, the raw r
its closed form, and each year's own second half is the one used; the coupling, its NT30 variant and the eligible count
equal an independent hand count on a constructed log (verbal rows, a 4-attempt sitting and one-sitting learners
excluded; an item with mean 300 s has a 10 s threshold), the planted negative sign holds, and with no rapid attempt the
key is NaN with 0 varying.

**Checks.** Fast tier, reference regenerated: 11 statistics added, none changed or removed (checked key by key against the previous reference); RULE, BASE, IDENTITY (456 scalars, all exact), PLANTS, TARGETS 17 of 17 pass. Reference SHA-256 32310f3d62fa1f9b46731b42acbdf26ff751dcd280acc785dd8dfdc8ed7a30a1. The release base is unchanged.
