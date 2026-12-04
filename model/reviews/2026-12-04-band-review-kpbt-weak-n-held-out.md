# Band review: KPbT_weak_n joins the held-out set (D0048)

Written 4 Dec 2026 for the pull request that records D0048. It edits guarded files (`checks/fast-targets.yaml`,
`checks/fast-targets-sd.json`, `checks/reference/`), so `tools/check_band_review.py` asks for a band review. **No band
changed.** No band, band edge, `band_from`, type, role or clause in `model/targets.py`, `model/targets*.yaml` or
`model/target-ages*.json` was touched.

| file | change | band effect |
|---|---|---|
| `checks/fast-targets.yaml` | KPbT_weak_n removed from the fast targets | none: its band stays in the registry; the fast tier no longer gates it |
| `checks/fast-targets-sd.json` | the same key removed | none |
| `checks/reference/release-base-n500-seed0.json` | its stored entry removed | none: the registry is the band's source |

Written without reading the held-out value or band: the removal was a script that printed counts only, and the change
was checked by `git diff --stat`, counts and the CI check's names-only output.
