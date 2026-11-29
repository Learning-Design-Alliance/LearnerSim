# Priors: why the re-flight's null worlds read T > 0 (7 Nov 2026)

Written by the auditor (a fresh agent, no part in the re-flight's floor work) BEFORE any per-row file was opened or any
number recomputed. Read so far: PLAYBOOK §1; out/reflight-RESULT.json `floor` and `retention` blocks; the
registration's retention and floor rules ([reviews/2026-11-06-reflight-registration.md](../../reviews/2026-11-06-reflight-registration.md) s4, m4); flight 1's floor.json
(bridge06 versions 1 and 2); the code of `flight1_bridge06.planted_world`, `job_floor_world`, `stat`, `floor`,
`retention_v2.Ctx`, `stat_v3`, `summarise` and `kt_check.encode` (Best-LR's features: item, KC multi-hot, log1p of
prior attempts and wins per KC, on the item, and in total; no learner term, no time term).

Already seen (so not priors): half A version-2 nulls +.0063 [.0008, .0116], -.0004 [-.0056, .0045], +.0031 [-.0022,
+.0088], mean +.0030 (limit .005, met); N failed only on null-a's CI. Bridge06 version 2 nulls were -.0021, -.0038,
-.0005 (mean -.0022): the sign of the null mean differs between the corpora. CI half-widths are about .0055, so one
world's SE is about .0028.

## The question split in two

T on a null world is T(y - pred) = T(y - p_true) + T(p_true - pred). The first term is outcome noise: Best-LR's
prediction for a row uses only earlier rows, so it has expectation 0 exactly. The second is Best-LR's misfit to the
planted world, read through the contrast: the systematic part. It can be computed on the stored worlds with no refit.

| # | Statement | Prior |
|---|---|---|
| P1 | The systematic part (mean over the three nulls of T(p_true - pred)) is below .001 in absolute value: the failure is chance | .35 |
| P2 | It is between .001 and .004, same sign as the observed mean (+) | .50 |
| P3 | It is above .004 | .15 |
| P4 | Under an unbiased instrument, P(at least one of three 95% CIs excludes 0) is about .14 (independent worlds); the registered N rule fails a centred instrument about 1 time in 7 | .80 that the computed rate is in [.08, .20] |
| P5 | Re-reading the stored worlds with a different statistic moves the systematic part by more than the CI half-width (.0055) | .10 |

Share of the systematic part (if P2 or P3) I expect each candidate to explain (sums to 1):

| Candidate | Expected share |
|---|---|
| Opportunity within the bins (gap rows sit early in each bin: median opportunity 8 against 27) and the bin edges | .35 |
| Learner history: Best-LR has no learner term, so its ability proxy (total and per-KC win/attempt counts) is less informed at rows earlier in a learner's history; gap and same rows in one stratum differ in total history | .30 |
| The KC-versus-combination mismatch (the world's learning runs on the combination's opportunity; Best-LR counts per KC across combinations) | .10 |
| Learner-level weighting (learners equal; D_u weighted by gap rows) | .10 |
| The null world's own construction leaving a schedule effect (truth is exactly 0 by construction, so only through Best-LR's misfit) | .05 |
| Other / unexplained | .10 |

Expected outcome for flight 2: a statistic version 3 that adds a finer opportunity stratification and a learner-history
covariate, read against many null worlds (not three) with a centring rule on the pooled null mean and its CI, is what
I expect to propose (.55); a floor-rule change alone (chance) .30; something else .15.
