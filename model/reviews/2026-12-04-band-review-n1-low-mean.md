# Band review: N1_low_mean, N1_low_mean_1game, N1_low_games (D0054)

Written 4 Dec 2026 for the pull request that records D0054. It edits a guarded file (`checks/reference/`), so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD or plant.

| file | change | band effect |
|---|---|---|
| `checks/reference/release-base-n500-seed0.json` | gains `stats.N1_low_mean`, `stats.N1_low_mean_1game`, `stats.N1_low_games`; no existing entry changed or removed | none: the keys are report-only and have no band |

For whoever restates the band: N1_low (a maximum over three games) and N1_low_mean (a mean over 27) answer the same
question, but a maximum sits above a mean of the same games, so N1_low's band edges do not carry over unchanged; the
restatement goes back to the source's low-C trials, keeping N1_low's off-age widening.

Written without reading any simulated value of the new keys: the test prints pass or fail only, the reference's diff was
checked by key names and counts, and the equivalence on seed 3 printed names and counts only.
