# D0092 Four tuned targets that repeat a held-out test are no longer scored

Recorded 24 Dec 2026. The maintainer approved it. No band, clause, role, default or model output changes.

**Why.** `G1R_map`, `H1_bottom`, `H1_top` and `P1_gain` each measure what a held-out test measures. A choice that uses one
of them has in effect looked at that test, and the test can then no longer judge the choice.

**What changes.** Each keeps the role `tuned`, because constants were fitted to it: `GOAL_SCALE` to the first three, and six
practice constants to `P1_gain` (D0064). Each now also carries `repeats_held_out`: "repeats a held-out test: not scored, and
may not choose, size or refuse anything". What follows from the mark:

- **Scoring.** A registration that counts one has it reported, not counted (`score.apply_target_registry`).
- **Calibration.** `final_calibration.rows_scored` leaves them out, so a later fit does not use them. The count of tuned
  rows inside their bands is given without and with them (`target_registry.inside_counts`).
- **The fast tier.** `P1_gain`, `H1_bottom` and `H1_top` leave the fast targets, which would otherwise refuse a change that
  moves them out of band. `G1R_map` was not on the list. This is the reason held-out statistics left it (D0047).
- **The registry check** refuses a mark with other words, on a row that is not tuned, or on a row firm enough to veto.

**The count.** Version 1.2.0 reports 26 of 32 tuned findings inside their bands, and that count stands. Three of the 32 are
marked, all inside. Without them it is 23 of 29, on the same readings. `P1_gain` was not among the 32. From 1.3.0 both counts are
given, the one without them first.

**Not changed.** Fits already made, and the records of past scorers and emulators, which name these rows as they were used.

**What it costs.** The fast tier no longer warns when a change moves these three out of band. It still reports any change to
their values, because every statistic is compared with the stored reference.

**Test.** `checks/test_repeats.py`, with planted faults.
