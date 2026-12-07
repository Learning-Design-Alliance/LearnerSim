# Band review: held-out statistics out of the fast tier (D0047)

Written 4 Dec 2026 for the pull request that records D0047. It edits guarded files (`checks/fast-targets.yaml`,
`checks/fast-targets-sd.json`, `checks/plants.yaml`, `checks/reference/`), so `tools/check_band_review.py` asks for a
band review. **No band changed.** No band, band edge, `band_from`, type, role or clause in `model/targets.py`,
`model/targets*.yaml` or `model/target-ages*.json` was touched.

| file | change | band effect |
|---|---|---|
| `checks/fast-targets.yaml` | 21 held-out statistics removed from the fast targets | none: their bands stay in the registry; the fast tier no longer gates them |
| `checks/fast-targets-sd.json` | the same 21 removed | none |
| `checks/reference/release-base-n500-seed0.json` | held-out statistics and their stored band records removed | none: the stored band records are copies the run writes; the registry is the band's source |
| `checks/plants.yaml` | the plant reads `SIG_retest_r` instead of a held-out statistic; floor 0.05 | none: a plant is a detection floor, not a band |

Written without reading any held-out value or band: the removal was a script that printed counts only, and the new
plant's floor was set from the fitting statistic's own base and planted runs.
