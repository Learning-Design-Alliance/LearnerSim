# Band review: V8_lag_Q_angle, V8_lag_r1, V8_lag_r0 (D0053)

Written 4 Dec 2026 for the pull request that records D0053. It edits a guarded file (`checks/reference/`), so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD or plant.

| file | change | band effect |
|---|---|---|
| `checks/reference/release-base-n500-seed0.json` | gains `stats.V8_lag_Q_angle`, `stats.V8_lag_r1`, `stats.V8_lag_r0`; no existing entry changed or removed | none: the keys are report-only and have no band |

How a band carries over (for whoever restates it): wherever r0 > 0, tan(angle) = r1 / r0, so a ratio band (q1, q2) is
the angle band (atan q1, atan q2); a band that admits r0 <= 0 has no ratio form and is stated on the angle directly. The
restated band is to be written by a reader who has seen no simulated value of the angle, r1 or r0.

Written without reading any simulated value of the new keys: the tests use constructed data only, the reference's diff
was checked by key names and counts, and the equivalence on seed 3 printed names and counts only.
