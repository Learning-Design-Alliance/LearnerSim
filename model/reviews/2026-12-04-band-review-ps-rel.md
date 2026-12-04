# Band review: PS_rel keys (D0055)

Written 4 Dec 2026 for the pull request that records D0055. It edits a guarded file (`checks/reference/`), so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD or plant.

| file | change | band effect |
|---|---|---|
| `checks/reference/release-base-n500-seed0.json` | gains the PS_rel keys present at QUIT_LOG 0 (the forced-out ones are NaN there); no existing entry changed or removed | none: the keys are report-only and have no band in this repository |

The rows' bands (set from an on-age classroom log by the search programme, before this port) stay with the search; a
registry entry for them here would come with its own band review.

Written without reading any simulated value of the new keys: the tests print pass or fail and counts of keys, the
reference's diff was checked by key names and counts, and the equivalence on seed 3 printed names and counts only.
