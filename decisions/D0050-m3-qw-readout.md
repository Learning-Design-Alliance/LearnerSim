# D0050 M3_qw: the matched readout of M3_pairs, read from the pairs' answers with no draw

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, from an instrument-matching review of M3_pairs;
adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys beside M3_pairs, which is unchanged.

**Why.** M3_pairs is the relative change in wrong answers after random-pair discussion of trap items. Its source (Levin
& Druyan 1993, groups discussing a misconception problem) reports which answer prevails in mixed groups, so its band is
derived through M3 = p (2 q_w - 1) - (1 - p) c, with q_w (the share of mixed groups settling on the wrong answer) from the
source and p (the share of mixed pairs) and c (both-wrong pairs reaching the right answer) taken as ranges from other
sources. Most of the band's width is the derivation's, not the source's: under independent uniform ranges q_w carries
about 59% of the band's variance and p, c and their interactions the rest. `world.discuss_pairs` already returns both
members' answers before and after, so the simulator can report q_w itself, and p and c become its own quantities rather
than band width.

**What changes.** `patterns.m3_central`'s pairs arm also returns, pooled over its items and classes:
- `M3_qw`: mixed pairs (one right, one wrong) that end both wrong, over mixed pairs;
- `M3_qw_settled`: the same over mixed pairs that settle (the source's groups did not all settle; the simulator's mixed
  pairs always do, so the two are equal here and the key is kept for the source's reading);
- `M3_p_mixed`: mixed pairs over pairs; `M3_coconstruct`: both-wrong pairs ending both right over both-wrong pairs;
- `M3_n_mixed`: the count of mixed pairs (the readout's denominator).

The keys are computed from the answers the arm already draws (`m3_pair_counts`, `m3_qw_keys`); nothing new is drawn. NaN
where a denominator is 0.

**Rival, not adopted: replace M3_pairs.** The keys sit beside M3_pairs, which keeps its definition and band, so earlier
runs stay comparable. Whether q_w replaces M3_pairs as the fitted row is a reading of the next search wave (a matched
readout narrows only if its emulator is trusted and its denominator falls), not a decision here.

**What does not change.** No band, target, fast target or plant is edited, and no key is scored: the q_w band is set
from the source by a reader who has seen no simulated value of these keys, with its own band review. The fast tier's
reference gains the five keys and changes none.

**Test.** `checks/test_m3_qw.py`, 15 of 15: the counts and keys against constructed answers (an unsettled pair, empty
denominators, the band derivation's identity); on a built world (N 200, 90 days) the keys are read from the pairs arm's
own discussions, mixed pairs always settle, and the change in wrong answers equals mixed pairs ending wrong less those
ending right less twice the both-wrong pairs reaching right. Every existing key bit-identical on a second spent seed
(seed 3, N 500: 831 of 831 statistic paths; the `version` string aside).
