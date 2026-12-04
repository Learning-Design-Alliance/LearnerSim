# Band review: M1_prevail_share and M1_prevail_logratio (D0052)

Written 4 Dec 2026 for the pull request that records D0052. It edits a guarded file (`checks/reference/`), so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD or plant.

| file | change | band effect |
|---|---|---|
| `checks/reference/release-base-n500-seed0.json` | gains `stats.M1_prevail_share`, `stats.M1_prevail_logratio`; no existing entry changed or removed | none: the keys are report-only and have no band |

**The definition** (the review the row needs, since it is report-only): the share right / (right + wrong) is the ratio
right / wrong mapped to [0, 1] (ratio = share / (1 - share) for wrong > 0), so a ratio band (a, b) on the source's
prevail ratio is (a / (1 + a), b / (1 + b)) on the share with nothing lost; the counts are the same mixed pairs
M1_prevail_ratio counts. The log ratio's +.5 is the usual continuity correction; it biases small counts toward 0 and is
reported, not registered.

Written without reading any simulated value of the new keys: the tests print pass or fail and constructed quantities,
the reference's diff was checked by key names and counts, and the equivalence on seed 3 printed names and counts only.
