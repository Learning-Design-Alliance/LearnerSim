# Independent code check: re-flight gates, loader, split and scorer (DRAFT: findings only, no verdict yet)

Checked 6 Nov 2026 by a fresh agent with no part in the re-flight, its registration draft, its review, its runs or the
pre-flight's code checks. This is a check of CODE against the rule it implements. It reads no result. This file is the
first stage: findings only. The final file, [`reviews/2026-11-06-reflight-code-check.md`](2026-11-06-reflight-code-check.md), will carry the verdict line and
the pins after the full-path rehearsal reads PASS and the fixes land.

**Rule checked against:** [`reviews/2026-11-06-reflight-registration-DRAFT.md`](2026-11-06-reflight-registration-DRAFT.md), all of it (s1-s11). For the reused
scoring: flight 1's registration (`a separate study`, C1 and the harness criteria) and
`flight1_bridge06.py` (floor, next_answer_verdict, retention_on, retention_steps, prediction_region, analyse). For the
pattern of checking: the findings of `reviews/2026-11-06-preflight2-code-check.md` and `-code-recheck.md`.

**Code read** (HEAD; every pinned file equals HEAD in the working tree):
- `reflight.py`, `score_reflight.py`, `reflight_loader.py`, `reflight_split.py`: all of each.
- Where they call into pinned code: `preflight2.py` (CAL_KW, ITEM_POOL, flight1, run_e3), `score_preflight2.py` (_fill,
  _c7, strata_masks, its imports), `flight1_bridge06.py` (module constants, build_rows, rows, sets, planted_world,
  job_harness, job_floor_world, floor, next_answer_verdict, retention_on, retention_steps, prediction_region, analyse,
  main's job dispatch), `kt_check.py` (folds, fit_predict, SEED, CS), `dry_flight.py` (auc, calib, learner_boot),
  `reflight_rehearsal.py` (aucs), `shared/paths.py` (data_path), and the import lists of `estimator.py`, `gstate.py`,
  `fstep.py`, `engine.py`, `tstate.py`, `calibrate.py`, `irt_guess.py`, `shared/stats.py`.
- `shared/fetch.py` (autofetch_enabled, touch_env, ensure), which `shared/paths.data_path` reaches when an env var is
  unset (finding m1).

**Run** (environment from the working copy's `reflight-env.sh`; variable names only were listed, no value printed):
- `python3 reflight.py --corpus algebra0607 --gates`: `RUN-OPEN: shut` and `READ-OPEN: shut`, both "0 files match
  reviews/*-reflight-registration.md".
- `python3 reflight.py --gate-selftest`: PASS, 16 of 16.
- Mock and mutation scripts of my own, in the working copy (`rfcc/`), not committed:
  - `mock_gates.py`: in a sparse local clone in scratch (no `out/sealed/`, no private research file of the programme), a mock registration (the
    draft plus the opening line), a mock review and a mock full-path record at the current hashes, committed there.
    run-open opened on the baseline and refused on each of: an uncommitted edit to the registration; no opening line;
    a quoted opening line (`> Half A ...`); WITH CONDITIONS without a met line; condition 1 listed twice; a later
    NO-GO verdict line; a later result-file line naming a missing file; two registrations; an uncommitted change to a
    harness-path file (`kt_check.py`, H0 refuses); an uncommitted change to a non-harness pinned file
    (`shared/stats.py`, the full-path record refuses). It opened with WITH CONDITIONS and both conditions met by
    ancestor commits. read-open refused with "MANIFEST.json missing". The loader's own `gate()` accepted an arbitrary
    file `anything.md` holding the opening line (B1).
  - `mock_score.py`: `score()` with `read_open` mocked open, on a synthetic run tree in scratch. With a `--keep all`
    load record: `REFLIGHT NOT READ: INTEGRITY: the cache is not a clean half-A load of this corpus`, `_OPEN` stayed
    False, no open under any `sealed` path (audit hook), JSON and MD written, a second call refused (exit 2). With
    `integrity/load.json` absent: FileNotFoundError after the exclusive create, a 0-byte RESULT.json, and the second
    call refused (M2).
  - `mock_reading.py`: `reading()` on flight 1's spent, published bridge06 outputs, under an audit hook refusing any
    open under `out/sealed`, a private research file of the programme, `alg0607` or any `sealed/` path, with `learner_boot` cut to B = 3 for speed.
    - Invalid run (cur fold 2 errored, no output): `NEXT ANSWERS: FAIL: NOT A VALID E3 RUN`, `RETENTION NOT JUDGED:
      NOT A VALID E3 RUN`, `FALSE MASTERY NOT JUDGED: NOT A VALID E3 RUN`, `REFLIGHT: FAILED: NOT A VALID E3 RUN`,
      region `untested`; every string well formed by `GRAMMAR`; no crash on the non-light path; closure `[]`.
    - Full non-light reading: completed, 20 strata, every string well formed, closure `[]`. (These are flight 1's
      published strings, computed again; nothing new.)
- `score_reflight.py --selftest-flight1`: a first run was stopped by my own 600 s timeout (the machine is shared with
  the rehearsal), with no change to `out/reflight-selftest-flight1.json`; a second run is in progress and its result
  goes in the final file. The mock above runs the same `reading()` path.

**Not opened:** any Algebra I 2006-07 data (the working copy's alg0607 folder, the Drive file); anything under
`out/sealed/` or any scratch `sealed/` folder; anything under the programme's private research folder; the real or the rehearsal run's readings,
including `out/reflight-fullpath-rehearsal.json` and the rehearsal's scratch tree, which I did not touch. The re-flight
registration's review, now in HEAD, was not read (the mock clone replaced it with a mock one without reading it).

---

## Summary

The scorer computes what the registration states. Every clause N1, N2, N3, H2, H3, C7, the floor (version 2, N, S, K
and E3's null rule), retention steps 2-4 on U then all rows, F1-F2, the C8 suffix, the C9 composition, and the
re-flight's region rule follow flight 1's functions or are copied from them line for line. Signs, thresholds and row
sets match: N1 `ci[0] >= -.02` on U, N2 `ci[0] > 0` on U, N3 on all rows (ECE <= .02, slope in [.9, 1.1]), H2
`Best-LR - IRT > 0` on all rows, H3 zero drops. NaN fails every judged clause, because each comparison is False on NaN
and `_fill` keeps a prediction only when every row is finite. I found no path to `REFLIGHT: PASSED` with a failing
clause. The order is right: integrity, then the harness (no E3 file opened on a harness failure), then E3. The single
write is exclusive.

The run-side gates (`run_open`, `read_open`, `pins`) refuse in every wrong state I tried.

**One gate is weaker than its rule, and it is the gate on the held-out corpus itself: blocking.** The loader opens
Algebra I half A for any non-DRAFT file that carries the opening line (B1). The other findings are about records that
do not check what they say (the load record, the subprocess closures) and a crash that would spend the reading with no
result. Each needs a fix in a pinned file, and any such fix needs the full-path rehearsal re-run at the new hashes
(`fullpath_ok` compares every PINNED hash), then this check's final pins.

---

## Blocking

**B1. The loader's gate accepts any non-DRAFT file with the opening line** (`reflight_loader.py` `gate`, lines 88-94;
`main`, lines 229-231).
- **The rule.** s3 and the loader's docstring: the loader refuses Algebra I "unless it is given the re-flight's
  reviewed registration". The brief: it refuses "without an approved non-DRAFT registration carrying `Half A may be
  opened: yes`".
- **The code.** `gate()` checks only that the path exists, that "DRAFT" is not in its name, and that the line is in it.
  It does not check that the file is the registration (`reviews/*-reflight-registration.md`), that it is committed, or
  that the review approved it. `mock_gates.py`: `gate("algebra0607", "anything.md")` passes.
- **Effect.** `python3 reflight_loader.py --corpus algebra0607 --keep A --out <dir> --registration <any file>` parses
  half A's outcomes into a row cache with no RUN-OPEN. `reflight.py --run` starts the loader only after RUN-OPEN, so the
  sanctioned path is safe. But the loader is a standalone command on held-out data, and its own refusal is the one the
  registration names.
- **Fix.** In `gate()`, for a held-out corpus, call `reflight.run_open(corpus)` (import inside the function; reflight
  does not import the loader at module level). Refuse unless it is open and its registration path `.resolve()` equals
  `Path(registration).resolve()`.

## Major

**M1. The load is a job with no checked record** (`reflight.py` `load`, lines 576-611; `records_ok`, lines 397-411;
`score_reflight.py` `integrity`, lines 137-175).
- `records_ok` walks `job_list()`, which does not include the load. So READ-OPEN never checks that
  `out/reflight-integrity/load.json` exists, or that its `code_sha256` equals the code check's pins. It also never
  checks that the load ran with no unpinned module: the record has no `unpinned_modules` field, and the loader ran in a
  subprocess whose modules nobody listed.
- The loader is the code that drops half B. Of all the run's code, its hashes matter most at READ-OPEN.
- *Fix:* in `read_open` (or `records_ok`), require `P["integ"]/"load.json"`: present, committed, `code_sha256` equal to
  `pinned`, `file.checked` true, and `md5` equal to the cache's `rows.json`. See M3 for the loader's closure.

**M2. Any exception after the exclusive create spends the reading with an empty result** (`score_reflight.py` `score`,
lines 558-575).
- `open(..., "x")` comes before `integrity()` and `reading()`, and `fh.write` comes only at the end. Any exception in
  between leaves a 0-byte `RESULT.json`, and the scorer then refuses forever. Examples are a missing file, a KeyError,
  or a crash in a report-only stratum after the sealed predictions were opened.
- `mock_score.py` shows it with `integrity/load.json` absent, which is a reachable state. `load()` skips when
  `cache/load.json` exists (line 577). If the run stops after the loader writes it but before line 610 writes the
  integrity record, a later `--run` continues without one.
- The reading would then be spent with no record of what happened. The single write holds, but the run is lost, and
  read-open would have to be opened again on held-out data to learn why.
- *Fix:*
  - Wrap everything after the create in `try/except BaseException`. On an exception, write
    `{"flight": "REFLIGHT NOT READ: SCORER ERROR", "error": repr(e)[:300], "opened_sealed": _OPEN["ok"]}` with no
    values, then re-raise.
  - Add the string to s6 by amendment.
  - In `load()`, skip only when `P["integ"]/"load.json"` also exists, and fold M1's check into read-open.

**M3. The closure is measured in the wrong process for 17 of the 51 jobs and for the load** (`reflight.py` `run_job`,
lines 546-552 and 561-565; `load`, lines 590-598).
- The 10 harness jobs and the 6 floor-world jobs run `flight1_bridge06.py --job` as a subprocess. The `reflight.py
  --job` process that records `unpinned_modules: closure()` never imports flight 1's code, so `[]` there says nothing
  about what ran. The `lr5000` jobs and the E3 jobs run in process and are measured correctly. The loader is a
  subprocess with no closure recorded at all.
- By reading the code, these subprocesses load only pinned repo modules today: `shared/paths.py`, `kt_check.py`,
  `reflight_split.py`. One exception is m1, if an env var is unset. So the defect is latent. But the record claims a
  check it does not make, which is the shape CLAUDE.md warns about ("a value that read cleanly and was not what it
  appeared to be").
- *Fix:*
  - Run the harness and floor-world jobs in process: import `flight1_bridge06` and call `job_harness`, `job_floor_world`
    and the done-json write as its `main()` does.
  - Or have each subprocess write its own closure: a small wrapper that runs `runpy` on the script and then dumps
    `sys.modules` files.
  - Same for the loader: have `load()` write `unpinned_modules` computed inside the loader process into `load.json`,
    and record it.
  - Also hash at job start as well as at the end (lines 509, 564), as `h0()` does, so a pinned file changed while a job
    ran cannot pass.

## Minor

- **m1. An unset env var reaches unpinned code that can download** (`reflight.py` line 583, `reflight_loader.py` line
  102, through `shared/paths.data_path`). If `$KDD_ALGEBRA0607` is unset, `data_path` falls back to the registry
  default. It imports `shared/fetch.py`, which is not pinned, and may fetch the held-out file unattended
  (`autofetch_enabled()` is on unless `LDA_NO_AUTOFETCH=1`). The run's `reflight-env.sh` does not set it today: it must
  be set at the run. *Fix:* for a held-out corpus, refuse unless `os.environ.get(env_var)` is set, in both places.
- **m2. `load()` does not refuse `keep != "A"` for the held-out corpus** (`reflight_loader.py` lines 97-101). Only
  `main()` refuses it (lines 229-230). Python callers of `load()` (the rehearsal module imports this file) bypass the
  rule that half B stays untouched. *Fix:* in `load()`, `if cfg["held_out"] and keep != "A": raise SystemExit(...)`.
- **m3. The header read hands about 8 KB of the first data rows, of both halves, to Python** (`reflight_loader.py`
  lines 106-107). `open(...).readline()` buffers and decodes a block beyond the header. Nothing parses or keeps it, so
  this is a literal-reading point only: "no half-B byte is parsed" holds, "none reaches Python" does not. Flight 1's
  `read_rows` did the same. *Fix:* read the header with `subprocess.run(["head", "-n", "1", path])`.
- **m4. Integrity's coverage check is a count, not a cover** (`score_reflight.py` lines 159-174). It sums `n_test_rows`
  over the five `cur` records against `rows.json`. It does not check that the folds' rows partition the cache, and it
  does not check the C7 fields of the 15 `floor-est` records. A floor record missing `all_finite` therefore reads
  `RETENTION NOT READ: FLOOR (E3)` instead of `NOT READ: INTEGRITY`. The direction is safe. The learner check covers
  `users-main.txt` only, not `users-no10.txt` or `kept-ids.txt`. *Fix:*
  - Check `KT.folds` on `users-main` against the records' counts per fold.
  - Run the same field check over the `floor-est` records.
  - Run the half check over `kept-ids.txt` too.
- **m5. The closure after the reading is recorded, not enforced** (`score_reflight.py` line 571). A module first loaded
  during `reading()` would show in `unpinned_modules` beside a verdict that stands. The rehearsal fails on it, the real
  reading would not. *Fix:* if `R.closure()` is non-empty at the end, prefix the flight string with a marker, or state in
  s7 that the rehearsal is the check.
- **m6. A committed record carries an outcome-derived value** (`reflight.py` `job_lr_beside` line 532, then
  `run_job` lines 558-565). `job-lr5000-<f>.json` in `out/reflight-integrity/` holds `C`, the harness's
  inner-validation argmax of AUC on half A's real outcomes. s7 allows no outcome statistic in those records except the
  H3 count. Three values from {.1, 1, 10} say very little, but the rule is literal. *Fix:* drop `C` (and `n_iter`, if
  convergence is enough) from the committed record. It stays in the unsealed `cache/jobs` JSON.
- **m7. Baseline outcome statistics sit unsealed in scratch before read-open, by design** (`flight1_bridge06.job_harness`
  writes `inner.val_auc` per C, with the predictions, to `cache/jobs`). The registration seals only E3 and the
  floor-est fits, as flight 1 did, so this is not a deviation. It is the honest answer to "can any outcome of half A be
  read before read-open": through code, no (nothing prints or commits them, beyond m6 and the H3 count in the load
  log). From scratch, yes, the row cache and the baselines, by anyone who opens them. If that is not intended, move
  `cache/jobs/harness-*` under `sealed/`, and read them through `_sealed()` after integrity.
- **m8. Run-open does not tie the review to this registration, or the conditions to time** (`reflight.py` lines
  251-273 and 343).
  - The review need not name the registration file.
  - A condition may be "met" by a commit older than the review.
  - The opening line may come before the reviewer's verdict text, although s9 says "after it".
  - *Fix:* require the review to name the registration's filename, each condition commit to descend from the review's
    first commit (`merge-base --is-ancestor <review-add-commit> <c>`), and the opening line to follow the last
    `Verdict:` line.
- **m9. Two orchestrators can load at once** (`reflight.py` `load`, line 576). The jobs take a lock, the load does not.
  *Fix:* take a `locks/load.running` lock with `open(..., "x")`, as `_lock` does.
- **m10. H0 reuses leftover harness outputs** (`reflight.py` `h0`, lines 694-715). If `h0-bridge06-all/cache/jobs`
  holds JSON from an earlier attempt, `flight1_bridge06 --job` skips (its lines 887-890), and H0 compares outputs made by
  older code. The before/after hashes cover only this run. H0 is recorded and passed, so this applies only to a re-run.
  *Fix:* refuse unless `cache/jobs` is empty at the start.
- **m11. `rehearse()` returns 0 on FAIL** (`score_reflight.py` line 627). *Fix:* return 1 when the verdict is FAIL.
- **m12. Report-only items short of s4 and s5.1.** Strata with fewer than 50 U rows are dropped silently (line 444).
  s5.1's "result against the bundle's mechanism" (E3 - Best-LR on `<30 rows` at or below -.05 on U) is not computed as
  a flag. It can be read from `strata_U["<30 rows"]`, but s5.1 says "reported". *Fix:* print the flag, and list the
  dropped strata with their counts.
- **m13. Carried from flight 1, reported only.**
  - `retention_steps`' `BAND DOES NOT SEPARATE` branch cannot fire. Step 2 returns unless Best-LR's CI is wholly below
    0, and step 3 needs that CI to cover 0. This is flight 1's registered C1 rule, used unchanged (pre-flight check
    m14).
  - `learner_boot` takes `nanpercentile`, so a resample with a NaN AUC is dropped from the CI rather than failing it.
- **m14. Small.**
  - The loader keeps its own copy of the half rule (`reflight_loader.half`). Integrity checks the salt, not the
    function. *Fix:* assert `L.half(RS.SALT, x) == RS.half(x)` on `RS.GOLDEN`.
  - `pool` never closes the job log handles.
  - `converged` in `job_lr_beside` is `n_iter < 5000`, so a fit that converges on iteration 5000 exactly reads as not
    converged.

---

## Answers to the questions

1. **Does every clause compute exactly what the registration states?** Yes, for every judged clause:
   - **H0:** `h0_ok()` at the current harness-path code, at RUN-OPEN and again in the reading.
   - **H2:** pooled AUC on all rows, `Best-LR - IRT > 0`.
   - **H3:** zero drops. The parenthetical "or the counts are recomputed and the drop reported" is read as no
     tolerance, as flight 1's code read it.
   - **N1-N3:** flight 1's `next_answer_verdict` on U, with N3 from the all-rows calibration. Bootstrap 200 resamples,
     seed 3, over learners.
   - **C7:** `_c7` on the five `cur` records: finite, clipped share <= .10, no error, every gap-term pass converged.
     The null-floor fits use the same test, and a failure leaves `E3_null_pass` False.
   - **Floor:** version 2, on half A's own cache and seeds, then steps 2-4 on U, then on all rows. The first string that
     applies wins and names its set.
   - **False mastery:** `E3_mast` on all rows, upper CI bound <= .05 in all, slow and fast learners, too few fails.
     `E3_mast_h` is reported beside.
   - **Region:** (a)-(e) on U, as s5.2 states.
   - **Strata, slices, KC report:** as s4, except m12.
   - **Folds:** `kt_check.folds` (SEED 0) everywhere, so the harness, E3, `lr5000` and the strata align.
2. **Can a GO come out when a clause fails?** I found no way. `REFLIGHT: PASSED` needs all of:
   - a valid run;
   - a U string beginning `PASS`, with the C8 suffix carried, as s6 says;
   - `FALSE MASTERY WITHIN TOLERANCE`;
   - `RETENTION: PASS`, which needs the floor, E3's null rule and validity, and steps 2-4 passing on both sets.

   NaN fails every judged clause. The invalid path was exercised by mock (above).
3. **Do the gates refuse in every wrong state?** The run-side gates do, in every state in "Run" above. The loader's own
   gate does not (B1). The load record is outside READ-OPEN (M1).
4. **Can any outcome of half A be read before read-open, or any of half B at all?**
   - **Half B:** no. Pass 1 gives Python field 2 only. Pass 2's `awk` emits half-A rows only, before `cut` and pandas.
     The loader asserts the parsed rows and learners equal pass 1's kept set. The M6 poison test showed it on spent
     bridge06. m3 is the literal exception: a buffered header block, which is not parsed.
   - **Half A before read-open:** E3, its sensitivities and the null-floor fits are sealed, and open only through
     `_sealed()`, after read-open and a clean integrity. The baselines and the row cache are unsealed scratch by design
     (m7), and one committed value is outcome-derived (m6). Outside the run, B1 lets the loader parse half A with no
     gate.
5. **Is every module a run loads pinned?** For the processes that are measured (the E3 and `lr5000` jobs, the
   scorer): yes. The first rehearsal's three missing modules are pinned now, and my mock readings show closure `[]`.
   For the harness and floor-world subprocesses and the loader: by reading the code yes, but unmeasured (M3), and m1 can
   pull in `shared/fetch.py`.
6. **Is the result written exactly once?** Yes: exclusive create before anything is read, and refusal when either file
   exists, as shown in the mock. But an exception after the create leaves an empty file and spends the reading (M2).

**What would turn this into CODE CHECKED:**
1. Fix B1.
2. Preferably fix M1-M3 in the same revision. Each touches a pinned file, so they cost no extra rehearsal.
3. Re-run `score_reflight.py --selftest-flight1`, `reflight.py --gate-selftest` and the full-path rehearsal at the new
   hashes, the rehearsal reading `FULL-PATH REHEARSAL: PASS`.
4. A focused re-check of the diff, which then writes the final file with its pins.
