# D0006 Storage rates, calibrated

Recorded 23 Nov 2026 (adopted 19 and 22 Nov 2026). Decided by the maintainer (David), the second step under D0003.

**Decision.** `G9_R102 = 1`: the storage rates of D0005's form are `G9_R102_AR` and `G9_R102_AS`, calibrated rather
than taken from the rule. Then `G9_R102_AS = 0.0625` (an eighth of the first calibration) and `G9_T1 = 1.7435547991921907`
days (half the rule's), the form named S16T2.

**Evidence.** A calibration on spent seeds (development evidence, not validation) to the targets B1, B2 and
P13_summer_loss, chosen by a pre-registered search. The second step compared eleven rival settings on the same base
and seeds: S16T2 had probability .146 [.122, .172] and was best in 82% of seed resamples, not separated from the next
(.129, .121, .113). Disclosed with it: B1, B2 and P13 were refitted here, so none of them is held out for this
setting; no level of these two constants has a source of its own; no source reports how fast restudy forgets. Two
diagnostic statistics moved away from their bands when `G9_R102` was turned on (a recall-recognition ratio and an
occasion retest drop) and are reported beside it.

**Why.** With the rule's rates the summer loss was too large (P13 .371 against its band) and B1 sat at z -2.35.
