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
