# Band review: held-out ablation z sealed, IL1_d1 a calibration target (D0069)

Written 6 Dec 2026 for the pull request that records D0069. It edits guarded files (`model/targets.py`,
`model/targets.yaml`, `checks/reference/`), so `tools/check_band_review.py` asks for a band review.

| file | change | band effect |
|---|---|---|
| `model/targets.py`, `model/patterns.py`, `model/targets.yaml`, `model/target-ages.json`, frozen versions | IL1_d1's entries restored from the private file in their original order | none: the band and record are what they were before D0068 (AST and parsed records compared with the file) |
| `model/targets.yaml` | IL1_d1 `role` held out -> `tuned` | a role change, by the maintainer's decision of 4 Dec 2026; no edge, `band_from` or type changed |
| `checks/reference/release-base-n500-seed0.json` | regenerated without the private file | IL1's verdict checks read `failed` where they read `sealed`; IL1_d1's statistic and band added; nothing else moved |
| `model/out/discrimination-v2/result-fixed.json`, `model/out/NOCHUNKS-R5.txt` | held-out z masked | none: a z is not a band |

**No band edge changed.** Written without reading any held-out band, value or z: the moves were scripts that printed
counts and names only, and the checks compared restored structures in code.
