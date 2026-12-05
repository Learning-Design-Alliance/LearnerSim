# Band review: practice-observation switches and their fitted candidate (D0064)

Written 5 Dec 2026 for the pull request that records D0064. The pull request adds switches that are off by default and
a test; it changes no band, band edge, `band_from`, type, role or clause, no fast target, plant or reference, and moves
no target between `targets` and `confirmed_out`.

## Bands the fit used that are not in the registry

| statistic | band | interval type | source |
|---|---|---|---|
| curriculum practice accuracy | [.742, .870] | range of three corpora (not an interval of one estimate) | ASSISTments 2015 skill builders .742; KDD Cup Algebra I 2006-07 .744; Bridge to Algebra 2006-07 .870 |
| first-attempt accuracy | [.605, .656] | range of the same three corpora | .656, .605, .648 |
| C4S_diag_acc | [.614, .648] | range of the three thirds' question accuracies | Eedi diagnostic questions, error rates .386 / .366 / .352 |

They are fitting targets of this study, not registry entries; adding them to the registry is a separate band change.

## What the candidate does to the fast targets (eight fresh seeds, N 500)

| target | band | base | candidate | in band (base, candidate) |
|---|---|---|---|---|
| C4S_top | [.60, .78] | .620 | .537 | yes, no |
| P1_gain | [.020, .100] | .016 | .035 | no, yes |
| P13_summer_loss | [.05, .35] | .263 | .332 | yes, yes |
| KPbT_strong | [.55, .75] | .667 | .725 | yes, yes |
| H1_bottom, H1_top | [.03, .45] | .201, .280 | .330, .376 | yes, yes |

Every other fast target keeps its band status. C4S_gap (.117 base, .120 candidate) and C4S_bottom (.503 base, .417
candidate) are confirmed out (D0061); under the candidate C4S_bottom is inside its band.

**Nothing moved to pass.** No band was looked at to change it. Written without reading any held-out value or band;
the fit's harness dropped held-out statistics before writing.
