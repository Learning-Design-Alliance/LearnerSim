# Backhaus et al. 2008, held-out child check of C3-ND

Pre-registered in `model/diag/backhaus_heldout.py` (committed and pushed before any run). Release base digest
27c8636ceda0d0c5 (D0027), world.py defaults, no setting changed; arms C3-ND (the base) and CLK (the sleep-blind clock,
`R401_CS=0`); seeds 0-19, N 1500, 40 jobs, per-seed records in `records/`, summary in `result.json`.
Development evidence on spent seeds; the target (Backhaus) is held out: in no fit and no band.

**Verdict: `BACKHAUS HELD-OUT (C3-ND): PARTIAL`** (S3 sign OK, not PASS). Floor: `BACKHAUS HELD-OUT: FLOOR PASS`.

| statistic (words of 40) | model (seed SE) | paper (sigma) | z | |
| --- | --- | --- | --- | --- |
| S3 first-interval gain, sleep-first minus wake-first (primary) | +3.34 (.04) | +2.2 (.85) | +1.35 | REPRODUCED, sign OK |
| S1 sleep-first, criterion to test 1 | -4.17 (.03) | +3.5 (.58) | -13.1 | NOT REPRODUCED, sign NOT OK |
| S2 wake-first, criterion to test 1 | -7.51 (.03) | +1.3 (.76) | -11.5 | NOT REPRODUCED |
| S4a wake-first, test 1 to test 2 (the night after a day) | +3.28 (.04) | +1.0 (.30) | +7.5 | NOT REPRODUCED, sign OK |
| S4b sleep-first, test 1 to test 2 (the day after a night) | -3.32 (.04) | +0.1 (.37) | -9.2 | NOT REPRODUCED |

Not scored: criterion level 24.2 of 40 in both conditions (paper 28.7 and 26.9), trials to criterion 1.38 and 1.38 (paper
1.7 and 1.6), first-test difference +3.33 (paper +4.0, which carries a 1.8-word criterion difference by chance).

What it says. The model reproduces the contrast the paper's primary test rests on: after the same interval, sleep
first leaves recall about 3.3 words higher than a day awake (paper 2.2, within 1.4 combined SE). It does not reproduce
the levels: both orders lose words across the first interval (paper: sleep-first +3.5, wake-first +1.3 from a
pre-feedback criterion read), by 4.2 and 7.5 words; the second interval gives back +3.3 after a day and loses 3.3 after
a night, against +1.0 and +0.1. The second-interval pattern is the first test's own retrieval refreshing the fast
term (a test is an event in the model), which the sleep step then carries or not. Nothing was changed to pass; the
result is disclosed, not repaired.

Floor (pre-registered, all passed): F2 C3-ND minus CLK on S3, paired by seed, +3.28 words, 254 paired SE (CLK's own S3
+0.06, SE .04); F3 A/A null on C3-ND -0.09, SE .06 (ratio -1.68, limit 2); F4 3 x seed SE of S3 = 0.13 words (limit 1.1);
F5 about 1,251 learners per seed eligible and at criterion in both conditions (limit 300), every record differing from
CLK's; F1 digest 27c8636ceda0d0c5.

Caveats (also in the script's docstring): the model's age is 9.5 at day 180 against the children's mean 10.1; its facts
are not related pairs; the paper's SEs are derived as |difference| / t from rounded printed values; the criterion level
(not scored) is the model's first-trial recall.
