# Flight 2 G5 floor fix: short fresh independent review (PROCESS 46) (2026-11-18)

Reviewed: the floor fix at an earlier commit on branch `flight2-readopen-amendment` (reviews/2026-11-18-flight2-g5-floor-fix.md;
flight2.py and flight2_readopen_selftest.py, diff against).
Reviewer: google/gemini-4-argon through shared/llm.py (served google/gemini-4-argon; provider Google;
generation gen-1795009440-6fTVfQar6AnBWBzhgYNH; one call, seed 518, model-default temperature). A model family other than the
fix's author (Claude); no part in the amendment, its review, its code check, the first rented run or the fix. Blind of the
author's prior and expected verdict. Sent (prompt sha256 1aaeadb3cd8cc461, 53799 characters): the
first FAIL record's verdict, gate, integrity_fails, harness_reached and e3_reached; the amendment's G5 section (R5-R7);
the fix document; the diff; flight2.py's _floor_files, _extract_files, extract_check, build_extract, verify_extract and
load; flight2_floor.py's libs, world_list, all_worlds, world_file, job, fit_all, main and REHEARSE_*; score_flight2.py's
integrity and rehearse. Prior: out/ledger/prior-flight2-g5-floor-fix-review.json, committed alone before
the call.

REVIEW: APPROVED WITH CONDITIONS

## Adjudication (by the fix's author, against the code)

1. Condition (a structure/ left in the rehearse root is reused, so the floor could be fitted on a cache this call did
   not build). Holds; it is the limit the 17 Nov code check had named for the structure cache, and the floor now rides
   on it. Applied: build_extract refuses a present structure/ as it refuses floor/ (flight2.py build_extract), tested by
   the new self-test case F5. flight2_readopen_selftest.py: PASS, 70 of 70.
2. Condition (R6 and L1 of the amendment text to match). Applied as a dated addendum at the end of
   reviews/2026-11-17-flight2-readopen-amendment.md (the 17 Nov text is left as it was, since the registration cites
   it at an earlier commit); the fix document points to it.
3-6. Notes, agreeing that the cause is closed, that no half-B id, hand-placed file or other-code file can ride in the
   floor files, that moving the fit to the local build is acceptable and stated, and that F0 or D1c would have caught
   the omission. No action.
Could not determine (its own list): (1) floor_world_integrity was not sent; it is the function F0 reads, and it reads
only the 26 world files (score_flight2.py lines 384-420). score_flight2.py line 258 (the scorer's floor_world source for Best-LR's floor worlds)
reads the same files through FL.REHEARSE_FLOOR. (2) --run does not read the floor worlds: no e3 or e3null job reads
FL.REHEARSE_FLOOR (only job_floorrun does, after an H3 drop: it refits the world on the run cache and seals it); the first rented run
finished 220 of 220 jobs without them. harness_reached and e3_reached were false because score() returned at the
integrity fails. (3) The amendment text is now updated (item 2).

## The reviewer's reply, verbatim

REVIEW: APPROVED WITH CONDITIONS

1. [condition] **Pre-existing `structure/` folder bypasses fresh generation in `build_extract` (Question 2).**
   - **Evidence:** In `flight2.py` lines 1283–1287, `build_extract` refuses if `root`, `cache`, `integ`, or `floor` exist, ensuring `load()` and `flight2_floor.py --rehearse-fit` always run fresh at the current code. However, it does not refuse if `P["structure"]` exists; instead, line 1291 checks `if not (P["structure"] / "rows-main.npz").exists():` and skips running `flight2_loader.py --structure --half A` if the file is already there.
   - **Meaning for G5:** While `flight2_loader.py` is pinned and `extract_check` verifies that `structure/` contains only half-A IDs and exact expected files, a leftover `structure/` directory (e.g., if someone manually deleted `run/` and `floor/` instead of using `--set-aside`) would cause the new floor worlds to be fitted on a pre-existing structure cache rather than one freshly built during this `--extract` call. Either `P["structure"]` should be added to the refusal check in `build_extract`, or this relies strictly on the operator using `--set-aside` to clear the entire rehearse root before `--extract`.

2. [condition] **Update the amendment text (R6 and L1) to match the code and fix document (Question 3).**
   - **Evidence:** The fix document states "This changes R6 of the read-open amendment" and updates `flight2.py`'s docstring (lines 94–95), `_extract_files()`, and `build_extract()`. However, the R6 text in the amendment document itself (`reviews/2026-11-17-flight2-readopen-amendment.md`) still lists only the 15 cache/structure files in `extract_check`'s exact file set and does not list the floor-fit step between step 3 and step 4 or the `floor/` refusal in step 1. Likewise, L1 states what is run locally vs. on the rented machine without mentioning `flight2_floor.py --rehearse-fit`.
   - **Meaning for G5:** To keep the pre-registered amendment text aligned with the code and the fix document, R6 and L1 in the amendment markdown must be updated before the commit is finalized for the G2 code check.

3. [note] **Completeness of the fix for the rented route (Question 1).**
   - **Evidence:** The first rented G5 record (in an earlier commit) walked the gate path, checked the manifest and job records, and failed solely in `integrity` with the 26 `floor world <family>:<name> missing` errors. In `score_flight2.py` (lines 313–381), `integrity` reads `run/cache/*`, `run/integrity/load.json`, `run/integrity/e3-*.json`, `run/integrity/e3null-*.json`, `run/jobs/harness-main-*.npy`, `run/integrity/structure-equal.json`, and calls `floor_world_integrity(P, z)`. `_floor_files` (lines 1204–1209) uses `FL.world_file(f, n, Path("floor"))` over `FL.all_worlds`, which matches `flight2_floor.py` (`fit_all` lines 261, 265 and `REHEARSE_FLOOR` line 254).
   - **Meaning for G5:** Every file the scorer's `integrity()` check needs from the extract is now present. The remaining files read by `integrity()` and `rehearse()` (`e3-*`, `e3null-*`, `harness-*`, `structure-equal.json`, `RESULT.json`) are generated on the rented machine by `--run` and `--rehearse`, and `out/flight2-score-selftests.json` (`SELFTEST_OUT`) is committed in the repo before the run.

4. [note] **Half-A-only and code-provenance guarantees hold for the floor files (Question 2).**
   - **Evidence:** `extract_check` (lines 1261–1269) verifies that every floor `.npz` file contains only `FLOOR_KEYS` (`{"y", "pred", "p_true", "iters"}`) plus optionally `"p_noforget"`, and that all arrays except `iters` have length equal to `structure/rows-main.npz`'s `user_id` array (`n_struct`). `build_extract` (lines 1285–1287, 1295–1298) refuses if `floor/` exists prior to the run and fits the worlds in a subprocess at the pinned `flight2_floor.py`.
   - **Meaning for G5:** Because ` FLOOR_KEYS` contains only numeric outcome/prediction/iteration arrays at the verified half-A structure row count, no half-B learner ID or extra array can ride in the floor files. Because `build_extract` refuses if `floor/` exists and `verify_extract` checks the committed SHA-256 of all 41 files at the current `code_hashes()`, no hand-placed file or file fitted at other code can ride in the extract.

5. [note] **Moving the floor fit to the local extract build is acceptable and honestly stated (Question 3).**
   - **Evidence:** In `flight2_floor.py` (lines 257–270), `--rehearse-fit` fits Best-LR on `REHEARSE_STRUCT` (`structure/rows-main.npz`) with no gate walk (`if not rehearse: require_code_check()`). Its output is static input to `score_flight2.py` on the rehearsal path. Both the `flight2.py` docstring (lines 94–95) and the fix document ("What it means for G5, and what it does not change") explicitly state that the 26 rehearsal floor worlds are fitted locally on the extract's structure cache by the pinned `flight2_floor.py --rehearse-fit` and carried in the extract.
   - **Meaning for G5:** Moving an 80-minute deterministic pre-run step on the half-A structure cache from the rented machine to the local extract build does not weaken G5's rehearsal of `--run` (job execution, gate walks, `gate_modules` verification, structure equality) or `--rehearse` (scoring and integrity verification, which still re-verifies `y` and `p_true` against `planted()` on the run cache).

6. [note] **Self-test coverage (Question 4).**
   - **Evidence:** In `flight2_readopen_selftest.py` (lines 247–293, 398–401), case `F0` parses `score_flight2.py`'s `floor_world_integrity` AST, confirms it reads `FL.REHEARSE_FLOOR` and `FL.all_worlds()`, and asserts those 26 paths are a subset of `F._extract_files(Pe)`. Cases `F1`–`F4` test missing `floor/`, wrong row counts, unauthorized arrays (`user_id`), allowed `p_noforget`, and `build_extract`'s refusal when `floor/` already exists. Case `D1c` tests the end-to-end decoy extract build including the real subprocess call to `flight2_floor.py --rehearse-fit`.
   - **Meaning for G5:** `F0` directly bridges the scorer's expectation and `_extract_files()`, and `D1c` tests the actual generation. Either check would have caught the 18 Nov omission before the first rented run.

**What could not be determined from the text and code provided:**
1. The exact implementation of `floor_world_integrity(P, z)` and `score("rehearse-A")` in `score_flight2.py` (the context provides lines 313–381 and 1515–1551, omitting `floor_world_integrity` and `score`). Consequently, I could not independently verify from the snippet alone whether `floor_world_integrity` or `score("rehearse-A")` reads any other file in `$FLIGHT2_SCRATCH/rehearse-algebra0607-A/`, though `F0` and the first rented run's complete `integrity_fails` list strongly evidence that only the 26 `world-<fam>-<name>.npz` files were missing.
2. Whether any other job in `--target rehearse-A --run` (such as `e3null-*` jobs) reads from `REHEARSE_FLOOR` during `--run` and whether `harness_reached: false` / `e3_reached: false` in the first FAIL record was caused by `score("rehearse-A")` returning early when `integrity_fails` is non-empty, or by `--run` jobs failing on missing floor worlds. (In either case, carrying the 26 floor worlds in the extract resolves it before `--run` starts.)
3. Whether the amendment markdown file (`reviews/2026-11-17-flight2-readopen-amendment.md`) has already been edited in the working tree to reflect the R6 changes described in the fix document.
