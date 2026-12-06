# Band review: held-out bands read from a private file (D0068)

Written 6 Dec 2026 for the pull request that records D0068. It edits guarded files (`model/targets.py`,
`model/targets.yaml` and its parts, `checks/reference/`), so `tools/check_band_review.py` asks for a band review.
**No band changed.** No band edge, `band_from`, type, role or clause text was altered; held-out entries left the
repository and are read back unchanged from a private file when `LEARNERSIM_SEALED_BANDS` names it.

| file | change | band effect |
|---|---|---|
| `model/patterns.py`, `model/targets.py`, `model/age_runs.py`, 26 `model/versions/patterns_v*.py`, scorers | held-out dict entries moved to the private file, read back in their order | none with the file (every file's AST identical to before); without it the held-out bands are absent and their verdicts read `sealed` |
| `model/targets.yaml`, `targets-2.yaml`, `targets-3.yaml` | held-out records cut to stubs (`sealed_fields`); prose numbers beside a held-out name masked | none with the file (every record parses identical once restored); `check_band_review.py` without the file reads the stubs as band edits |
| `model/target-ages.json`, `target-ages-overrides.json` | held-out records cut to stubs | none with the file |
| `checks/reference/release-base-n500-seed0.json` | regenerated without the file | none: no statistic moved (457 scalars exact); held-out verdicts read `sealed` |

`model/targets.py` `current()` also gives a restated statistic that is not held out its band from its own registry
record when its held-out original is absent; no row uses that today (G1R_map carries its own corrected band, D0067).

Written without reading any held-out band or value: the moves were scripts that printed counts and names only, and the
checks compared restored structures in code.
