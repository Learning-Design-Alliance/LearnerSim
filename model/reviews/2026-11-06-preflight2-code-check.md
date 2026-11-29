# Independent code check: bundle pre-flight gates and scorer (`preflight2.py`, `score_preflight2.py`)

Checked 6 Nov 2026 by a fresh agent with no part in the pre-flight, its registration, its review or its runs. This is a
check of CODE against the rule it implements. It reads no result.

**Rule checked against:** `reviews/2026-11-06-bundle-preflight-registration.md` (all of it, with Amendments 1-3) and
`reviews/2026-11-06-bundle-preflight-registration-review.md` (all of it).

**Code read:**
- `preflight2.py` and `score_preflight2.py`, all of both.
- The pinned files, as far as the scorer calls into them:
  - `flight1_bridge06.py`: rows, sets, run_e3, planted_world, ctx_for, stat, summarise, floor, next_answer_verdict,
    retention_on, retention_steps, prediction_region, analyse.
  - `dry_flight.py`: auc, calib, learner_boot, false_mastery, learning_rate_split, set_retention.
  - `retention_v2.py`: Ctx, stat_v3, summarise.
  - `gap_dev.py`: derange_gaps, fit_arm, tstat, dose_rule, and the margins.
  - `estimator.py`: Obs, Att, calibrate with the item_pool and gap_term paths, run_filter, the gap basis and fit_gap.
  - `score.py`: Spec, load, run, go_verdict, edge_rows.
  - `score_flight1.py`: SPEC build, apply_staged, held_out_counted, and the import-time side effects.
  - `score_overlay1b.py`: apply_overlay, build, ensure_harm_reference, sha_problems and exact_flag_problems.
  - `gstate.py`: only `_probit_P` and `retention` are reached, through run_e3, which has already run.
- Unpinned modules the scorer reaches: `kt_check.folds`, and the import lists of targets.py, consolidate.py,
  staged_check.py, target_registry.py and target_grades.py.

**Run:**
- `python3 preflight2.py --gates`:
  - `RUN-OPEN: open` (gap floor PASS at an earlier commit);
  - `READ-OPEN: shut - no independent code check file`.
  - On the way it re-hashed every manifest entry, which passed. Hashing reads bytes; nothing was printed.
- `score_preflight2.py --selftest-flight1`: **PASS**. All four comparisons equal flight 1's published strings, and
  E3 - Best-LR on U is -0.02023575919430254 on both sides.
- `score_preflight2.py --rehearse-sim` (spent, already-read arms ov1b and ov1b-base):
  - adopted, no harm, `go` GO, label `PRE-FLIGHT PASS (flight 1 scope; attempt 2)`;
  - the harm-reference files score_flight1 and score_overlay1b rewrite at import were byte-identical afterwards.
- Three mock scripts of my own, kept in my working copy (cc-mock/) and not committed:
  - `mock_gates.py`: pins() and the amendment parsers on temporary files.
  - `mock_worlds.py`: worlds_reading, verdict and the JSON write, on mock world and prediction files written in the
    working copy, with `P.WSCR` and `P.SEAL_SCR` pointed there. No real world file and no sealed file is opened.
  - `mock_real.py`: the full (non-light) real-data path, with strata and R3, on flight 1's own stored E3 (already
    published), plus `integrity()` on the readable integrity records. Bootstrap B = 10, for speed only.

**Not opened:**
- anything under `out/sealed/` or `$PF2_SCRATCH/sealed/`;
- the world outcome files;
- any of the programme's private research folders;
- any untouched KDD Cup corpus. A top-level listing of a working copy shows a folder named `alg0607`, which I
  did not open.

The only files read under `$PF2_SCRATCH` are its top-level names, `env.sh` (variable names only, values masked) and the
first five lines of `run_bundle.sh` (paths and a wait loop). No environment value was printed.

---

## Summary

The gates are sound:
- run-open and read-open refuse in every wrong state I tried;
- read-open cannot open without this file and matching hashes;
- no code path opens a sealed file before read-open, except the count-only `--sim-identity`, which s3.1 permits.

The clauses I, S, R1, R2, R4, W1 and W2 compute what the registration states, with the right signs and directions. The
self-test reproduces flight 1's next-answer, retention and false-mastery strings exactly. Planted mocks confirm the
directions of W2, of the dose rule and of R3:
- W2 holds when the bundle carries the offset, and fails with `NO-GO: W2` when it does not.
- Clause (a) fires on the gap worlds only.
- R3 names harmed strata when the reference is better.

**One clause, R3, computes less than the registration states, and that is blocking.** The other findings are
hardening: integrity scope, unpinned dependencies, and a seal step that reads on an integrity failure. They should be
fixed in the same revision, because any fix to a pinned file needs a new check anyway.

---

## Blocking

**B1. R3 leaves out the whole-U and U-strict strata** (`score_preflight2.py` `strata_masks`, lines 233-252; R3 at
lines 221-229).
- **The rule.** R3 applies "in every stratum of s2.1 with at least 2,000 U test rows". s2.1's list ends "all rows vs U
  vs U-strict". Read on U rows, as R3 is, those strata are the whole U set and U-strict.
- **The code.** `strata_masks` returns 18 strata (confirmed by `mock_real.py`): the item-support split and bins, first
  encounter, cold start, multi-KC, return or within sitting, and first or later step. It has no whole-U stratum and no
  U-strict stratum.
- **Effect.** R3 can read `holds` while the bundle's overall U AUC is more than .002 below `ref`'s, or its overall U
  slope moves more than .05 further from 1. AUC is not an average of stratum AUCs, so a drop on the whole set need not
  show in any listed stratum. So R3, and with it GO, can hold where the registered clause fails.
- **Fix.** In `strata_masks`, add `"U (all)": np.ones(n, bool)` and `"U-strict": S["U-strict"]`. The caller already
  intersects every stratum with U, so these give the whole U set and U-strict. Pass `S` in, or call `FB.sets(df)`.
- **Alternative.** If the main session meant R3 to exclude them, it must say so in a new amendment before read-open.
  The code would then stand as it is for this clause.

## Major

**M1. On an integrity failure the scorer still reads, and writes, every sealed reading** (`main`, lines 461-475;
`verdict`, lines 427-428).
- `integrity(form)` reads only integrity records, which are not sealed. But `main` then runs `real_reading`,
  `worlds_reading`, `n1_width_at` and both `sim_reading` calls regardless.
- It writes all of them into `out/preflight2-RESULT.json` beside `NOT READ: INTEGRITY`. s5 says a failure of I "stops
  the pre-flight at the harness level". Here a NOT READ verdict arrives with every sealed value read and recorded.
- *Fix:* compute `I` before `_OPEN["ok"] = True`. If it is non-empty, write the verdict, the clause list (all `None`)
  and `integrity_fails` only, and return without opening a sealed file.
- The records read clean today (`integrity()` returns `[]`), so the defect is latent.

**M2. Clause I does not cover the arm that flies** (`integrity`, lines 392-413). It checks:
- `valid` and the bitwise key on the five `real-ref` folds;
- finiteness and max_iter-5000 convergence on the `ref` world folds;
- sim identity.

It does not read:
- the integrity records of `real-bundle-f*` (C7: `valid`, `error`, `gap_converged`);
- `real-bundle@none` and `@fast`;
- `floor-*-bundle-*`;
- `world-*-bundle-*` and `world-*-ctrl-*`.

Clause I says "every real fold valid; ... every world fold finite", and A1.4 makes `gap_converged` false an invalid run.
- **Effect.** An invalid bundle fold does not give `NOT READ: INTEGRITY`. It gives `NO-GO: R1, R2, R4` through
  `valid_e3_run`. A non-finite world bundle or ctrl arm crashes with a KeyError at line 317 or 333, or drops silently
  out of `w["sparse"]` at line 315. GO is never reached wrongly, but the verdict string differs from s5's.
- Amendment 3 says all 46 bundle-side fits are valid, so no current record would fire.
- *Fix:*
  - In `integrity`, loop over every stem in `expected(form)` that has an integrity record. Require `valid` true and
    `all_finite` true on each, and `gap_converged` all true wherever it is not None.
  - Fail I on a missing record.

**M3. The harness and the row cache are never verified at reading** (`real_reading`, lines 99-110; `n1_width_at`,
lines 257-264; `worlds_reading`, line 287).
- s4 says H1-H3 "must reproduce flight 1's harness record (Best-LR .8033, IRT .7432) exactly". s2.1 says the row cache
  is "MD5 checked".
- The scorer loads `$FLIGHT1_SCRATCH/rows-main.npz` and `jobs/harness-main-*-f*.npy` without either check. These files
  are in a working copy, under no manifest and no pin.
- `integrity_checks_not_tests` lists "H1-H3 on flight 1's stored harness" as a check, but no code performs it.
- *Fix:* in `integrity()`:
  - compare the MD5 of `rows-main.npz` with `rows.json`'s `md5.main`;
  - recompute both pooled AUCs on all rows from the stored harness files and compare them to
    `a separate study` `variants.main.*.pooled_auc` to 1e-12;
  - check `H3` from the same file.
  - A mismatch fails I.

**M4. Sealed simulator outputs are copied only "if not exists"** (`sim_reading`, lines 360-371).
- The scorer copies each sealed `patterns-v7k-ee-<tag>-seed<s>.json` and `explore-selfconcept-pf2-seed<s>.json` into
  `out/`, where `score.run` reads by tag.
- If a file of that name is already in `out/`, the copy is skipped and that file is scored instead. That file could be
  stale, left by a crashed job (the job lines write to `out/` and then `mv`), or produced elsewhere. Nothing checks it
  against the manifest.
- None exists today for pf2 (seeds 0-4 and 77-81) or for ov1b-base seeds 77-81 (checked by filename).
- *Fix:* if `dst` exists and `sha256(dst) != sha256(src)`, refuse. Otherwise copy. Equivalently, compare `dst` with
  the manifest entry after copying.

**M5. The pin list leaves out code and data that decide clauses** (`preflight2.py` PINNED, lines 77-84). Read-open
pins 11 files, but the verdict also depends on the following.
- **`a separate study`.** `KT.folds` decides which stored harness file is placed on
  which learners' rows (lines 107-109, 263-264). It also decides the world folds and the item-support strata. A change
  there misaligns every baseline silently.
- **The counted simulator rule (S) and the harm rule:**
  - `targets.py` and `targets.yaml`: bands and the registry;
  - `consolidate.py`: the pattern pass rules;
  - `staged_check.py`: the overlays;
  - `target_registry.py` and `target_grades.py`: grading;
  - `patterns.py`, imported by targets.py.
  - Overlay 1b's own `PINNED_SHA` covers targets.py and targets.yaml, and both match today (`...`,
    `...`). But `sim_spec` never calls `score_overlay1b.sha_problems` or `freeze_problems`.
- **Data the scorer reads:**
  - `out/flight1-gated-rows.json`, the gated set SPEC is built from;
  - `a separate study`, Best-LR's floor pass in R4;
  - `out/preflight2-integrity/*.json`, the input of clause I and of `real_valid`.
- *Fix:*
  - Add the seven code files above to `PINNED`.
  - In `sim_reading`, call `O1B.sha_problems()` and `O1B.freeze_problems(O1B._APPLIED)`, and refuse on any problem.
  - In `manifests_ok`, require the three data paths to be committed and unchanged, as the manifests already are.
  - Optionally, pin `shared/semisynth.py`. The scorer does not call it.

## Minor

- **m1.** `pins()` (lines 682-696) opens on any line beginning `Verdict: CODE CHECKED`, even beside a
  `Verdict: NOT CHECKED` line (confirmed with `mock_gates.py`). It also does not require the check file to be
  committed. *Fix:* require exactly one `Verdict:` line, and require the file to be committed unchanged
  (`git ls-files --error-unmatch` and `git diff --quiet HEAD`), as `manifests_ok` does.
- **m2.** `review_ok`, `amendments`, `conditions_ok` and `gap_floor_ok` read the working tree, so an uncommitted edit
  to the registration counts. The commits on the conditions line and the floor commit need only exist; they need not be
  ancestors of HEAD (lines 580-581, 626). *Fix:*
  - require REG and REVIEW committed unchanged;
  - require each named commit to satisfy `git merge-base --is-ancestor <c> HEAD`.
- **m3.** "Writes once" is check-then-write (lines 458-478):
  - Two concurrent runs both pass the existence check.
  - A crash between the JSON and MD writes leaves one file, and the scorer then refuses.
  - *Fix:* create `OUT_JSON` with `open(..., "x")` (or a lock) before `_OPEN["ok"] = True`. Write the MD from the same
    result in one step.
- **m4.** R3 treats NaN as no harm (line 227): `nan < x` and `nan > .05` are False. *Fix:* treat a non-finite AUC or
  slope in a stratum of 2,000 or more U rows as harmed (or as an integrity failure).
- **m5.** `MANIFEST.json` is said to be frozen at an earlier commit (A1.9), but `manifests_ok` checks only that the file is
  committed unchanged at HEAD. History agrees today: is its last commit. *Fix:* compare it with
  `git show:<path>`, and pin each later manifest to its commit.
- **m6.** The world outcome files (`$PF2_SCRATCH/worlds/*.npz`) are read at line 289 with no hash. They are scratch by
  design, but W1 and W2 score against them. *Fix:* record their sha256 in the integrity record, or re-derive them from
  the seed and compare.
- **m7.** S does not check the original s5's I1 for the counted runs: that every job line carries the exact iAFM flag.
  A1.2's restatement of S omits I1, so this is not a deviation. The check exists:
  `score_overlay1b.exact_flag_problems("pf2", "ov1b-base", P.COUNTED_SEEDS, ["out/consolidate/preflight2-counted-jobs.txt"])`.
  Calling it costs nothing.
- **m8.** A1.2 says "A GO-advisory anywhere in S returns to triage". `S_holds` reads `adopted` and `harmed` only and
  ignores the counted pass's `go` (line 387). Under score.py, margin decides only on a spent-seed pass, so as
  amended the sentence has nothing to bite on. *Fix:* state that in the result, or require `go == "GO"` if the sentence
  was meant to apply.
- **m9.** M7 (report only): the per-world half-width is computed for `E3-ref` only (lines 320-322), not for the bundle
  that flies.
- **m10.** If `valid_e3_run` is false because `E3` is missing from `preds`, line 135 raises a KeyError. That is a crash
  with no output, not a wrong verdict.
- **m11.** `floor_verdict_at` catches only JSON errors. A `floor` value that is not a dict raises an AttributeError
  (line 635).
- **m12.** Two small leftovers in `preflight2.py`:
  - `_once` leaves its `.running` lock when `job_real` or `job_floor_null` returns early on an existing integrity
    record, and `job_refit_lr` never removes its lock.
  - `run_e3` changes the global retention curve through `DF.set_retention`, so chained jobs in one CLI call (`--real
    ... --variant none --world ...`) would inherit it. Every job has run, so neither matters now.
- **m13.** `H_LEARNERS` (line 45) is unused.
- **m14.** This one is in pinned flight-1 code, reported only. In `flight1_bridge06.retention_steps` (line 677), the
  `RETENTION UNINFORMATIVE: BAND DOES NOT SEPARATE` branch cannot fire, because the line before returns unless
  Best-LR's CI is wholly below 0. It is flight 1's registered rule, used here unchanged.

---

## Answers to the five questions

1. **Does each clause compute what the registration states?**
   - **I:** partly (M2, M3). The ref-fold bitwise check treats an absent key as a failure (m4 of the review). World
     convergence at max_iter 5000 is required, and the real folds are exempt by name. Sim identity requires
     `differ == 0` and fails on "missing".
   - **S:** flight 1's counted SPEC is used, with candidate pf2, base ov1b-base, seeds 77-81, overlay 1b applied, and
     zero and matched arms removed (the disclosed departure). `S_holds` = adopted and no harm.
     `score.run` with `spent_screen` False makes `adopted` the counted label. The spent pass is report only.
   - **R1:** `next_answer_verdict` on U, with N3 from the all-rows calibration. N1 is `ci[0] >= -.02` (signed), N2 is
     `ci[0] > 0`, and N3 is ECE <= .02 with slope in [.9, 1.1]. Invalid becomes FAIL. Correct.
   - **R2:** the claim reads `E3_mast`, which is pre-offset: `sx = m + beta x`, with the offset subtracted only in the
     predictive, as estimator.run_filter shows. The excess CI upper bound is <= .05 in all, slow and fast, with too few
     treated as a failure. E3_mast_h is reported. Correct.
   - **R3:** the thresholds and signs are correct (AUC below ref - .002, or |slope - 1| growing by more than .05), but
     the strata are incomplete (B1).
   - **R4:** in order: Best-LR floor v2, then E3's null floor for the arm that flies (every CI covers 0 and |mean T| <=
     .01, as `flight1_bridge06.floor`), then validity, then steps 2-4 on U, then on all rows. PASS requires exactly
     `FLIGHT 1 RETENTION: PASS`. On the FAIL branch only E3_null_pass gates. Correct.
   - **W1:** sparse rows (< 30 training rows) of folds 0 and 1. ref and bundle minus Best-LR (the max_iter-5000 fit)
     must be >= -.02; the oracle is printed. Correct.
   - **W2:** the oracle is `p` with the offset (M8). Null worlds: clause (a) does not fire and |dT| <= .005.
     Gap worlds: `T_ref < 0`, else NOT READ and not holding; then |T_b - T_o| <= .5 |T_r - T_o|.
     `dose_rule(..., p_gap=bundle, p_ctrl=ctrl)` computes ll(ctrl) - ll(gap) >= .0005 with CI > 0, in that argument
     order. The ctrl gaps are deranged separately in training and test rows with seed 1000 x world seed + fold. T is
     version 2 on the test rows (`ctx_for(df, sel)`). Correct, and the planted mock confirms the direction both ways.
2. **Can the verdict be wrong?**
   - GO with a failing clause: through B1 only. NaN is covered by m4 (R3 only). Every other clause fails on NaN,
     because the comparisons are written so that NaN is False.
   - NOT APPLICABLE counts as holding on `form == "none"` only (m3 of the review), and the FAIL branch reads `ref`.
   - Missing files raise before anything is written.
   - Integrity failures give NOT READ, but only for the checks clause I actually makes (M2), and only after reading
     everything (M1).
3. **Do the gates refuse in every wrong state, and can read-open open before this file exists with matching hashes?**
   - Run-open refused on: no review verdict; NOT APPROVED; missing or partial conditions; a non-existent commit; no
     floor line, two floor lines, or a floor line with no commit; a floor commit not descending from an earlier commit, or
     without the file; PASS against a FAIL file; and a mismatched form.
   - I reran the two-line and partial-conditions cases on temporary text.
   - Read-open needs every branch manifest to be committed and unchanged, every listed file to re-hash equal, and this
     file with a `Verdict: CODE CHECKED` line and every pin equal.
   - It cannot open before this file exists: `pins()` returns "no independent code check file" (shown by `--gates`).
     With this file's verdict as written below, it stays shut.
   - Gaps: m1, m2, m5.
4. **Does anything read a sealed file before read-open?**
   - In the scorer, no. `_sealed()` is the only door, and `_OPEN["ok"]` is set only after `read_open()` holds.
     `--selftest-flight1` reads flight 1's jobs, and `--rehearse-sim` reads spent `out/` runs.
   - In `preflight2.py`, `--sim-identity` reads the sealed pf2 spent runs to count differing non-IAFM leaves, by
     design (s3.1, m7 of the review), and records counts only.
   - `manifest()` and `manifests_ok()` hash bytes and print nothing.
5. **Does the scorer write its result exactly once?**
   - Yes, in the sequential case: it refuses if either result file exists, and writes both at the end.
   - It is not exclusive against a concurrent run (m3).
   - It also writes copies of sealed simulator files into `out/` (M4).
   - Importing score_flight1 and score_overlay1b rewrites a harm-reference file only when its content differs. Both
     were byte-identical after `--rehearse-sim`.

**Should unpinned modules be pinned?** Yes:
- `kt_check.py`, and the S chain: targets.py, targets.yaml, consolidate.py, staged_check.py, target_registry.py,
  target_grades.py and patterns.py.
- The data files named in M5.
- `targets.py` and `targets.yaml` already match overlay 1b's pins.

**What would turn this into CODE CHECKED:**
1. Fix B1 in `score_preflight2.py`, or have a new amendment, before read-open, exclude the whole-U and U-strict strata
   from R3.
2. Preferably fix M1-M5 in the same revision.
3. Have a fresh check of the changed files (a focused re-check of the diff is enough), which then pins the hashes.

Verdict: NOT CHECKED

Blocking reason: B1. R3 omits the whole-U and U-strict strata that s2.1 lists, so R3, and GO, can hold where the
registered clause fails.
