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

## Adoption: the candidate as the 1.1.0 default (added 5 Dec 2026)

The release session adopted the candidate (D0064, *Adoption*). This second pull request changes the defaults, so it
remakes the fast tier's reference and seed SDs (`checks/reference/`, `checks/fast-targets-sd.json`; base digest
`c6e49e9e1f3fa037`) and moves one fast target between `targets` and `confirmed_out`. It changes no band, band edge,
`band_from`, type, role, clause or plant.

**C4S_top moves to `confirmed_out`.** On the diagnostic instrument the C4S thirds move together and the gap stays closed,
so the top third falls below its band as the bottom third enters its own. This is the C4S_gap finding (D0061) seen from
the top: no setting in the fitted box opened the gap. C4S_bottom stays confirmed out while C4S_gap is, though it is now
inside its band on most seeds; its note says so. Moving it back into the gated targets is left to the release session.

Seed-to-seed reading on 16 spent seeds, N 500 (the base as D0063 left it, and the adopted base):

| target | band | before mean | after mean | after SD | in band, 16 seeds (before, after) | reference seed |
|---|---|---|---|---|---|---|
| C4S_top | [.60, .78] | .619 | .546 | .032 | 13, 1 | confirmed out (D0064), 2.2 SD below |
| C4S_bottom | [.23, .44] | .510 | .424 | .017 | 0, 12 | confirmed out (D0061), inside |
| C4S_gap | [.26, .44] | .109 | .122 | .029 | 0, 0 | confirmed out (D0061) |
| P1_gain | [.020, .100] | .0176 | .0341 | .0078 | 5, 15 | in band |
| P2_achievement | [.55, .80] | .781 | .773 | .020 | 13, 15 | in band |
| P13_summer_loss | [.05, .35] | .278 | .340 | .041 | 16, 11 | in band |
| H1_top | [.03, .45] | .277 | .413 | .067 | 16, 11 | in band |
| H1_bottom | [.03, .45] | .206 | .340 | .016 | 16, 16 | in band |
| KPbT_strong | [.55, .75] | .662 | .722 | .017 | 16, 15 | in band |

Every other fast target keeps its count. The fast tier passes on the new base, 17 of 17 gated targets in band.

**P13 and H1_top are the ones to watch.** P13 sits at the top of its band (.340 in the fast world; .330 at full size on
the fresh seeds, the registered guard). H1_top rises with the help-ask shift (help asked after an error roughly
doubles, D0064); its source's readout is held out and was not read. Neither band is touched.

**Nothing moved to pass.** The candidate was selected by a rule registered before its round was read, and confirmed on
fresh seeds before this reference was made; C4S_top's move follows that confirmation (.537 there). No band edge was
looked at to choose a setting. The reference and seed SDs are written by `checks/fast_tier.py`, which drops held-out
statistics (D0047).
