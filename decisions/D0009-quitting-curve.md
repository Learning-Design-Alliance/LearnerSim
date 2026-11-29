# D0009 The quitting curve

Recorded 23 Nov 2026 (adopted 21 Nov 2026). Decided by the maintainer (David).

**Decision.** `QUIT_CURVE = 2` in the release base, with `QC_GAMMA = 0.433`, `QC_KSTEP = 0.181`, `QC_T0 = 6` (as set in
`world.py`). With the switch on, the odds of quitting grow with the attempt's position in its sitting, and the
error-run term steps once at the first failure and once more from the second.

**Why.** Under D0004: these values come from a study that is not yet published. Its reasons and evidence are added to
this record when it is.
