# Band review: tuned targets that repeat a held-out test (D0092)

Written 24 Dec 2026 for the pull request that records D0092. It edits two guarded files, so
`tools/check_band_review.py` asks for a band review. **No band changed.** No band, band edge, `band_from`, type, role or
clause was touched.

| file | change | effect on a band or a verdict |
|---|---|---|
| `model/targets.yaml`, `model/targets-2.yaml` | the field `repeats_held_out` added to `G1R_map`, `H1_bottom`, `H1_top` and `P1_gain` | none on the bands. These rows are no longer scored |
| `checks/fast-targets.yaml` | `P1_gain`, `H1_bottom` and `H1_top` removed (16 fast targets to 13) | the fast tier no longer refuses a change that moves them out of band |
| `checks/fast-targets-sd.json` | the same three removed | none: the other entries are unchanged |

**Could this make a model look better?** The count of tuned findings inside their bands goes from 26 of 32 to 23 of 29 on
version 1.2.0's readings, that is from 81% to 79%, because the three rows it drops were all inside. Both counts are printed from 1.3.0.
The three fast targets were in band when they were removed, so no failing check was taken away.

**How it was checked.** The edit to the target files was made by a script that compared every entry before and after: only
the new field differs, on these four rows. No held-out value or band was read for it.
