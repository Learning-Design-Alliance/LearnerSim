# Eedi M4 with a holdout pick (UNCALIBRATED)

`eedi_m4_holdout.py` (pre-registered in its docstring, 2026-11-01). Aggregates only; Eedi's data are not redistributed. Systematic share S = 1 - 3 x share of the least-chosen distractor, error-weighted, by ability third (leave-one-out accuracy deciles 1-3 / 4-7 / 8-10). 95% intervals: 1,000 bootstraps over questions.

13,777,255 answers, 114,605 learners, 12,832 questions. Synthetic floor: FAILS; bracket floor (amendment): holds (5 of 5 seeds, both conditions). In the synthetic check the primary recovers the planted S within .03 when the two lesser distractors are equal and falls .03-.05 below it when they are apart by U(0, .1).

| Estimate | Bottom | Middle | Top | Top - bottom |
|---|---|---|---|---|
| **Primary: pick on even, measure on odd** (>= 15 errors per half) | 0.254 [0.250, 0.259] | 0.446 [0.441, 0.452] | 0.565 [0.556, 0.573] | 0.310 [0.302, 0.319] |
| M4 as published (in-sample minimum, >= 30 errors) | 0.300 [0.296, 0.303] | 0.483 [0.479, 0.488] | 0.615 [0.608, 0.622] | 0.315 [0.309, 0.322] |
| In-sample minimum, odd half, primary's questions | 0.313 [0.310, 0.317] | 0.494 [0.489, 0.499] | 0.631 [0.624, 0.638] | 0.318 [0.311, 0.325] |
| Reverse: pick on odd, measure on even | 0.255 [0.250, 0.259] | 0.450 [0.445, 0.456] | 0.569 [0.560, 0.577] | 0.314 [0.305, 0.322] |
| Both directions pooled | 0.254 [0.250, 0.258] | 0.448 [0.443, 0.454] | 0.567 [0.558, 0.575] | 0.312 [0.304, 0.320] |
| Primary at >= 30 errors per half | 0.255 [0.251, 0.260] | 0.451 [0.445, 0.457] | 0.588 [0.577, 0.599] | 0.332 [0.322, 0.344] |

Questions (errors measured) per third:

- **Primary: pick on even, measure on odd** (>= 15 errors per half): bottom 12,190 (1,314,107); middle 11,549 (933,099); top 6,068 (240,326)
- M4 as published (in-sample minimum, >= 30 errors): bottom 12,384 (2,594,544); middle 11,890 (1,861,321); top 6,711 (500,122)
- In-sample minimum, odd half, primary's questions: bottom 12,190 (1,314,107); middle 11,549 (933,099); top 6,068 (240,326)
- Reverse: pick on odd, measure on even: bottom 12,190 (1,273,935); middle 11,549 (916,743); top 6,068 (238,391)
- Both directions pooled: bottom 12,190 (2,588,042); middle 11,549 (1,849,842); top 6,068 (478,717)
- Primary at >= 30 errors per half: bottom 10,252 (1,264,717); middle 9,046 (870,190); top 2,930 (165,635)

A holdout pick that misses the population minimum is biased down, the in-sample minimum up: the primary and the odd-half in-sample row bracket the population S. No band is set here; recentring goes through review.
