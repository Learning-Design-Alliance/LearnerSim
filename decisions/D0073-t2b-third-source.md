# D0073 T2b_item_value_lrr: a third source, Bridge to Algebra 2008-09 half A; the band does not move

Recorded 7 Dec 2026. Made and merged by an agent, under the programme's rule for an agent's own pull request. No band,
band source, type, role or check changes, so no band review is needed (`tools/check_band_review.py` finds no guarded
change).

**The question.** `T2b_item_value_lrr` (item teaching value: the split-half correlation over items of the mean centred
LR-recent residual of a learner's next first try on the same component) rested on two corpora, KDD Cup 2010
Bridge to Algebra 2006-07 (bridge06) and one learner half of Algebra I 2006-07. A separate study of one learner half
(half A) of KDD Cup 2010 Bridge to Algebra 2008-09 (Stamper, Niculescu-Mizil, Ritter, Gordon & Koedinger, 2010; PSLC
DataShop), the study D0072's rows come from, re-estimated it in the row's own form.

**Disclosure.** That half had already been read by another analysis before this study, so the estimate is
development evidence from a spent half: it may inform a band, never confirm one, and it is no test of the model.
The band was known before the estimate was read.

| corpus | estimate [95%, learner jackknife] | follow-ups per item a half |
|---|---|---|
| bridge06 | +.203 [.151, .255] | about 65 |
| algebra0607 half A | +.205 [.087, .323] | not printed in the record |
| **bridge0809 half A** (new) | **+.2289 [+.2073, +.2506]** (19,819 items, 5,549,393 pairs, r_lag1 -.005) | about 140 |

**The pooling rule, and why the band does not move.** The row's band is the hull of its corpora's printed intervals
(`band_derivations`, 20 Nov 2026; `type_basis`). The new interval lies inside the hull of the first two, so the hull
is [.087, .323], as before. The entry gains a third `band_derivations` record, its source, the spent-half disclosure,
a declared mismatch and the third interval in `uncertainty.source_se`; its band, `band_from`, type and role are
unchanged.

**Rival, not taken.** Pooling the three as a random-effects mean (DerSimonian-Laird on the interval SEs: Q .92 on 2 df,
tau^2 0) gives +.225, 95% CI [.205, .244], and a prediction interval with t on 1 df of [.097, .352]. Taking the CI
of the mean would narrow the band to about a sixth of its width: a band change, which needs a band review, and the
wrong target, since a row like this is a prediction for one corpus like the sources (D0067's stance), not their
mean. The prediction interval is wider than the hull; with three corpora it is dominated by t on 1 df and adds
nothing the hull does not.

**The mismatch the new source adds.** The statistic grows with follow-ups per item, and the harness converts the
simulator to bridge06's 65 a half. The new source is read at about 140 a half (counted as the bridge06 figure is), so
it is not on the converted scale. Projected to 65 by Spearman-Brown it would be about +.12 (+.11 to +.13 from its
interval): a projection, not a reading, recorded as a declared mismatch, and also inside the band. So the three
corpora agree on the sign and lie inside the band; that their raw values sit together (+.20 to +.23) is partly the
different follow-up counts.

**What changes.** `model/targets-3.yaml`, the T2b_item_value_lrr entry only (fields no check guards). Nothing in the
code, the fast tier's reference or the bands.
