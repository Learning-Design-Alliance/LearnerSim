# Band review: N1_low_takeovers, the BF1_context sub-run, P7_item_excess's width (D0066)

Written 6 Dec 2026 for the pull request that records D0066. It edits a guarded file (`checks/reference/`), so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD or plant.

| file | change | band effect |
|---|---|---|
| `checks/reference/release-base-n500-seed0.json` | gains `stats.N1_low_takeovers`; no existing entry changed or removed | none: the key is report-only and has no band |

The new sub-run keys (`BF1_context_sub`, `BF_ind_sub`, `BF2_angle_sub`) come from a separate script
(`model/precision_subrun.py`) that no check or reference runs; they have no band either.

## Who may set the bands

**Not the author of this pull request.** The author read simulated values of these rows (the search programme's
investigation notes, which print emulator fits, seed shares and spreads for N1_low_mean, BF1_context, LD_high_paired
and P7_item_excess, and the noise measurements of D0066 at the release base), so the author sets no edge, centre or
width here. Each band below is requested from a reader who has seen no simulated value of the row or its companion keys,
following the rule the wave-5 band record used (`2026-12-04-band-review-w5-blind-bands.md`: an interval type, and the
sampling, heterogeneity, instrument and transport variance each band holds). For new statistics this record gives the
definition and the source only.

## Requests

### 1. N1_low_takeovers: a band on the count (new statistic)

- **Definition.** The number of the 27 low-C games (committed shares .10, .15, .20 of each class, rounded half up to
  2, 4 and 5 of 25; the three original games and 8 further games per C, `patterns.n1_low_mean`) in which the minority's
  practice took over: final share of uncommitted learners using it above .5 (`patterns.N1_TAKEOVER`). An integer, 0 to 27.
- **Source.** Centola, D., Becker, J., Brackbill, D., & Baronchelli, A. (2018). Experimental evidence for tipping points
  in social convention. *Science, 360*(6393), 1116-1119. https://doi.org/10.1126/science.aas8827. Text p. 1118 (below
  25%, on average 6% of the non-committed adopted the alternative by the final round; converts reverted); the
  below-threshold trials in Fig. 2 (p. 1117) and Fig. 3 of the accepted manuscript (committed shares 17% to 21%, five
  trials), as read for N1_low_mean in the wave-5 band record. The 50% success line is the one the registry already uses
  (`model/target_grades.py`, `NULL_VALUE["N1_low"]`).
- **For the reader to decide.** The interval type for a count of successes from five source trials (none read above
  the line in that record), and how it maps to 27 games; the transport from the source's 17-21% to the harness's 8%, 16%
  and 20%; N1_low's off-age widening (source states no age), kept as for N1_low_mean; whether the band is on the count
  or the share of games.

### 2. BF1_context_sub, BF_ind_sub, BF2_angle_sub: does BF1_context's band carry over? (same statistic, larger sample)

- **Definition.** Exactly `explore_selfconcept.stats`' BF1_context, BF_ind and BF2_angle (year 1, observed
  self-concept at reliability .85, at the summer wave), on one world of 4,500 learners (180 classes of 25) instead of
  1,500 (`model/precision_subrun.py`; identical at the default size, `checks/test_precision_subrun.py`).
- **Source of the current band.** BF1_context's registered band in `model/targets.py` (`"BF1_context"`, D0044: Fang et
  al. 2018) and BF2_angle's registry entry (D0041, D0046).
- **For the reader to decide.** Whether the band carries over unchanged (the estimand is the same; only the model's
  sample is larger, so the model's sampling variance falls while the source's stays), or whether any component the band
  holds was sized to the model's 60 classes and should be restated.

### 3. P7_item_excess: a two-sided band, or a recorded width

- **Definition.** `patterns.p7_memory`: P7_item_excess = a3 - .20 a01 (D0041), where a01 and a3 are the item-repeat
  advantages at lags 0-1 and 3 days. Its band is one-sided (excess <= 0, the ratio band a3 <= .20 a01), so it has no
  width and the search's band-relative trust test (RMSE against the band's width) cannot be computed.
- **Source location.** `model/targets-2.yaml`, entry `key: P7_item_ratio`: `source.derivation` (the ratio derived as
  .15 to .28 depending on the <= 1 day reference bin; .20 a judgement inside that range, on the logit scale, where the
  harness uses accuracy), the `estimand` block (lag bins, contrast, estimator) and the two clause grades. The source is
  the programme's internal analysis, cited there; it is not a published source, so the row stays report-only and a fit
  band at most (its `test_status`).
- **For the reader to decide.** Either a two-sided band (for example the derivation's ratio range restated on the
  excess, which needs a01's size from the same source, since excess = (ratio - .20) a01 for a01 > 0), or only a width
  for the band-relative test, with its interval type.

### 4. No band requested

- **LD_high_paired**: stays report-only; no affordable size reaches a fitting ceiling (D0066, section 3).
- **G1R_pap**: stays report-only (noise ceiling .57); no change.
- **N1_low_mean**: unchanged; its band record stands (D0059).

## 5. The bands, set by a blind reader

Written 6 Dec 2026 by a reader who had seen no simulated value of N1_low_takeovers, N1_low_mean, N1_low_games,
BF1_context or its sub-run keys, BF_ind, BF2_angle or the P7 rows. This section is the band record the requests above
ask for. **It contains no model value.** The registry and `model/targets.py` are not edited: every row stays
report-only, as requested, and the bands are read by the search programme's reading with this record.

**What the reader saw.** This file's sections 1-4, the registry entries they name (N1_low, BF1_context, BF2_angle,
P7_item_ratio) and `model/targets.py`. Disclosed, as possible anchors: in section 4, "noise ceiling .57" for G1R_pap
(a property of the row's noise, not a reading of it; no band here concerns G1R_pap); while reading `model/targets.py`
for another band record (`2026-12-06-band-review-prediction-intervals.md`), an earlier simulated reading of
P2_achievement and the bands, not values, of three held-out keys. None concerns a row here.

| row | centre | low | high | interval_type | variance holds |
|---|---|---|---|---|---|
| N1_low_takeovers (games of 27) | 0 | 0 | 11 | prediction, one-sided (beta-binomial predictive) | sampling of the source's trials and of the 27 games; transport bounded (below); off-age widening added at reading, as for N1_low_mean |
| BF1_context_sub | as BF1_context | | | as BF1_context | as BF1_context: nothing in it is sized to the model's sample |
| BF_ind_sub, BF2_angle_sub | as BF_ind, BF2_angle | | | as registered | as registered |
| P7_item_excess (as the ratio a3/a01) | .20 | .15 | .39 | judgement envelope (reference bin x scale transport) | the source derivation's range, and the logit-to-accuracy transport; internal source, so report-only or a fit band at most |

### N1_low_takeovers

**Source.** Centola et al. (2018), above. Below the tipping point no trial took over: the five below-threshold trials
(Fig. 2, p. 1117: committed minorities of 4 of 20, 4 of 21, 6 of 29, 5 of 26 and 5 of 30, 17% to 21%) ended with
final adoption shares among the non-committed of 0, .056, .165, 0 and .078 (Fig. 3 of the accepted manuscript), every
one below the .5 line; p. 1118 gives their mean, 6%. So the source's count is 0 takeovers in 5 trials.

**Derivation.** The band is on the count, a prediction for 27 new games from 0 of 5. With a Jeffreys prior on the
per-game takeover probability, the posterior is Beta(.5, 5.5) and the predictive for 27 games is beta-binomial; its 97.5%
quantile is 11, so the band is [0, 11] (a share of games at most .41). Sensitivity: the 95% quantile is 9; a uniform
prior gives 13 (97.5%) and 11 (95%); Kerman's prior gives 10 and 7; the Clopper-Pearson upper bound on 0 of 5 (.52)
gives 14. The games share a world and are not fully independent, which widens the true predictive somewhat; the
Jeffreys band is kept as the stance's default and the uniform prior's 13 is its rival.

**Transport.** The harness's committed shares are .08, .16 and .20 (2, 4 and 5 of 25). Two of the three sit below the
source's 17-21% and one inside it, so the per-game takeover probability can be no higher than in the source's trials
(a smaller minority tips no more often): the band is conservative upward for those games. The source's participants
were adults online with no age stated; the reading adds N1_low's off-age widening, as for N1_low_mean. Lower edge 0 is
the count's floor, not a test: a model that takes over in no game is inside the band, as the source is.

### BF1_context_sub, BF_ind_sub and BF2_angle_sub

The bands carry over unchanged. No component of either band was sized to the model's 60 classes. BF1_context's band
describes the coefficient of one study like Fang et al.'s primary-school studies: its sampling and between-study parts
come from those studies, not from the model, and the model's own sampling enters the implausibility through the seed
term, which shrinks with the larger world as it should. Class size stays 25, so the bias in the contextual coefficient
from the class mean's unreliability, which depends on class size and not on the number of classes, is the same.
BF2_angle's band [-0.733, -0.423] is the arctangent of Guo et al.'s ratio [-.90, -.45] (a judgement conversion, D0046);
nothing in it depends on the model's size. BF_ind_sub carries BF_ind's band likewise.

So `BF1_context_sub` carries whichever band `BF1_context` holds. `2026-12-06-band-review-prediction-intervals.md` (pull
request #434) rebuilds that band as a prediction interval, [-.48, .10]; until it merges, the registered band stands.

### P7_item_excess

**Source.** The internal analysis cited in `P7_item_ratio`'s registry entry: item-repeat gains on the logit scale of
1.21 below one minute, .566 at 8-24 hours and .132 at 1-3 days, so a3 / a01 is .15 to .28 depending on which bin
stands for lags 0-1 (the derivation's range; .20 a judgement inside it).

**Derivation.** The harness reads accuracy, not logits. Transported over base accuracies .5 to .9 and an a01 of .57 to
1.21 on the logit scale (the two candidate reference bins), the accuracy ratio a3 / a01 spans [.154, .392]. The
two-sided band is on the ratio: **[.15, .39]** (width .24), centre the registered .20. On the excess as defined
(a3 − .20 a01), the same band is excess / a01 in [−.05, +.19], a width of .24 a01. The source cannot give a01's size on
the accuracy scale (it runs from .04 to .27 over the transport), so a width in absolute units would be invented.

**Recommendation.** The band-relative trust test uses the ratio form, or a width of .24 a01 with the model's own a01 as
the scale, disclosed beside its verdict. The registered one-sided band (excess ≤ 0, ratio ≤ .20) is stricter than the
source supports once the scale is transported: a ratio up to .39 is inside the source's range. The row stays report-only
(internal source); this record does not change the registry.
