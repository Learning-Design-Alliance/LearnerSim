# D0052 M1_prevail_ratio without its pole: a bounded share and a continuity-corrected log ratio

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, from the search's investigation of the
statistics no emulator could fit; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys
beside M1_prevail_ratio, which is unchanged.

**Why.** M1_prevail_ratio = right / max(wrong, 1) compares, among mixed discussion pairs that settle, those settling on
the right answer with those settling on the wrong one. Where few settle wrong the ratio jumps by whole units from one
seed to the next and runs to the count of right where none does, so over the search's designs it was the second most
heavy-tailed statistic (excess kurtosis about 258) and no emulator fitted it.

**What changes.** `patterns.m1_m2_discussion` also returns, from the same two counts (`m1_prevail_bounded`):
- `M1_prevail_share` = right / (right + wrong), the share of settled mixed pairs settling right, in [0, 1] (NaN with no
  settled mixed pair). The ratio is share / (1 - share) wherever wrong > 0, so a ratio band maps onto it exactly;
- `M1_prevail_logratio` = log((right + .5) / (wrong + .5)), the continuity-corrected log ratio, symmetric in right and
  wrong (the rival form).

Nothing is drawn.

**Rival, not adopted as the registered form: the log ratio.** It keeps the ratio's scale and is unbounded but light-tailed;
the share is bounded and maps the source's ratio band exactly. The share is the form the search registers; the log ratio
is reported beside it.

**What does not change.** M1_prevail_ratio keeps its definition, target entry and band; the row is report-only, so no
band is set on the new keys here. No band, target, fast target or plant is edited; the fast tier's reference gains the two
keys and changes none.

**Test.** `checks/test_m1_prevail_bounded.py`, 11 of 11: closed forms (the share-to-ratio map, empty and one-sided counts,
the log ratio's antisymmetry); a constructed design over expected counts in which the ratio is heavy-tailed (excess
kurtosis 3.5, 1.8% of runs beyond 4 IQR) and the share and log ratio are not (-0.3, -0.45; none beyond 4 IQR); and on a
built world the keys equal the run's own counts. Every existing key bit-identical on a second spent seed (seed 3, N 500).
