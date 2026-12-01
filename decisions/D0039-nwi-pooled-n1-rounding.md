# D0039 NWi_wicked_pooled beside NWi_wicked; practice_game rounds half up

Recorded 1 Dec 2026. Proposed and tested by the programme's structural search (an agent), adopted on the evidence under
the maintainer's rule of 1 Dec 2026 (adopt what tests show improves the model; disclose what did not).

**Why.** An investigation of untrusted emulators found that `NWi_wicked` is set mostly by chance: `open_tasks.run`
searches four wicked landscapes but reads raters-needed on the first only, with one draw of ten raters. Seed noise was
the whole of its spread across settings. It also found a rounding bug in `world.practice_game`: Python's `round` sends
2.5 to 2, so at C = .10 two of 25 learners in a class were committed (8%), not three.

**Decision.**
- `open_tasks.run` also computes `NWi_wicked_pooled`: raters-needed over all four landscapes already searched, 50
  ten-rater panels each, as the ratio of summed components, on its own stream (seed + 6499), so no other key moves.
  `NWi_wicked` is unchanged and stays the registered key until a registration reads the pooled one.
- `world.practice_game` commits `floor(share x class size + 0.5)` learners per class (round half up).

**Test.** Six of X4's design points on three spent seeds (13-15), the new and old keys from the same runs
(`studies/simulation/whole-model/search/d0039_noise_check.py` in the research programme):
| Key | Seed variance | Seed share of the spread across points |
|---|---|---|
| NWi_wicked | 0.638 | 1.00 |
| NWi_wicked_pooled | 0.096 | 0.72 |

**Tried and not adopted.** `G1R_*_exp` (the expected observed correlation in place of one injected draw of report
noise): seed share 1.05 against 1.02 for G1R_pap, 0.19 against 0.19 for G1R_map. The injected draw was not the cause;
the signal is small. Dropped.

**Checks.** Fast tier, reference regenerated: one statistic added (`NWi_wicked_pooled`), none changed or removed (the
fast world does not read N1). RULE, BASE, IDENTITY (419 of 419 exact), PLANTS, TARGETS 43 of 43 pass.
