# Independent code re-check: bundle pre-flight gates and scorer, after Amendments 4 and 5

Checked 6 Nov 2026 by a fresh agent with no part in the pre-flight, its registration, its review, its runs, the first
code check or the fixes. This checks CODE against the rule it implements. It reads no result.

**Rule checked against:**
- `reviews/2026-11-06-bundle-preflight-registration.md`, all of it, Amendments 1-5 included;
- `reviews/2026-11-06-bundle-preflight-registration-review.md`, all of it;
- the first code check, `reviews/2026-11-06-preflight2-code-check.md` (NOT CHECKED, blocking B1), all of it.

**Code read:**
- The diff of `preflight2.py` and `score_preflight2.py` from an earlier commit to HEAD. is the commit of the first
  check: its line numbers match the files there, and both files are unchanged in it since an earlier commit.
- Both files at HEAD (for both; the working tree equals HEAD), all of them.
- Where the fixes call into them: `target_registry.load`; `score_flight1` (`_REG_LOAD`, `staged_registry`,
  `held_out_counted`, the import-time `TR.load = staged_registry` and `build()`); `score_overlay1b` (`sha_problems`,
  `freeze_problems`, `exact_flag_problems`, `apply_overlay`, `build`, `ensure_harm_reference`); `score.py`'s registry
  calls; `flight1_bridge06.sets` and `CLIP_MAX`.
- `target_grades.py`'s diff since an earlier commit (one added check in `check_entry`, which the scoring path does not call).

**Run (with the working copy's `preflight2/env.sh` sourced; variable names only were listed, no value printed):**
- `python3 preflight2.py --gates`:
  - `RUN-OPEN: open - gap floor PASS at an earlier commit: {'assist17': 'FLOOR PASSES', 'bridge06': 'FLOOR PASSES'}`;
  - `READ-OPEN: shut - no independent code check file`, so every manifest and pinned-data check before the pins
    passed.
- `score_preflight2.py --selftest-flight1`: **PASS**. All four comparisons are equal, and E3 - Best-LR on U is
  -0.02023575919430254 on both sides. I ran it under a Python audit hook that refuses any open under `out/sealed/`,
  `$PF2_SCRATCH/sealed/` or a private research file of the programme. Nothing was refused, and there was no open of the working-tree `targets.yaml`.
- `score_preflight2.py --rehearse-sim`, under the same hook: adopted, no harm, `go` GO, `IAFM_delta_positive`,
  `IAFM_theta_below_mastery` and `P8_pre_post_dis` all pass, and the label is `PRE-FLIGHT PASS (flight 1 scope;
  attempt 2)`. The working-tree `targets.yaml` was opened exactly once, by `sha_problems`, to hash its bytes.
  `git status` showed no change to `out/*.json` (harm references) afterwards.
- Mock scripts of my own, in the working copy (`rc-mock/`), not committed. Every one ran under the audit hook.
  - `mock_registry.py` tests the Amendment 5 mechanism (below).
  - `mock_main.py main`: `main()` with `read_open` mocked open and the result paths in a temporary folder.
  - `mock_main.py integrity`: `integrity()` on the real readable records, then mutations on a copy of them.
  - `mock_main.py copy`: the M4 copy check on temporary "sealed" files.
  - `mock_main.py strata`: `strata_masks` on flight 1's spent row cache.
  - `mock_r3.py`: the full non-light real path with R3, using flight 1's own stored E3 (already published) as `ref`.
    `learner_boot` is stubbed, which R3 does not read.

**Not opened:**
- anything under `out/sealed/` or `$PF2_SCRATCH/sealed/`;
- the world outcome files (`$PF2_SCRATCH/worlds/`);
- any of the programme's private research folders;
- any untouched KDD Cup corpus, including the working copy's `alg0607` folder.

I did not run the scorer in reading mode.

---

## Summary

Every blocking and major finding of the first check is fixed, and every minor one is fixed or answered. Planted mocks
confirm the direction of each fix.

The Amendment 5 mechanism does what it says:
- S reads the reviewed `targets.yaml` blob (sha256 …) through every registry path the scoring code uses.
- The working tree's `targets.yaml` is touched only to hash it.
- A wrong blob, or the wrong import order, refuses loudly.

Nothing new breaks the clauses' directions, thresholds, row sets or NaN handling, the integrity-first order, the
exclusive single write, or the sealed door. The new findings are minor hardening only.

---

## The first check's findings

**B1. Fixed.** `strata_masks(df, Q, groups, S)` (score_preflight2.py lines 236-256) now begins with
`"U (all)": np.ones(n, bool)` and `"U-strict": S["U-strict"]` (line 248). The caller at line 201 passes `S`.
- Every stratum is still intersected with U (line 207).
- `mock_main.py strata` returns 20 strata. "U (all)" ∩ U equals U, and U-strict is a subset of U (1,739,588 of
  1,802,349 rows), so the intersection leaves U-strict unchanged.
- `mock_r3.py`: with the bundle equal to `ref`, R3 holds (`harmed_strata: []`). With logit noise (SD .6) added to the
  bundle, all 20 strata are named harmed, "U (all)" and "U-strict" first.

**M1. Fixed.** In `main` (lines 545-568), the order is:
1. read-open;
2. refuse if the MD exists;
3. create the JSON exclusively;
4. `integrity(form)`.

On a failure, `main` writes `NOT READ: INTEGRITY`, every clause `None`, the failures and a note, then returns 0.
`_OPEN["ok"]` is set only after that (line 568).
- `mock_main.py main` with integrity mocked to fail: return code 0, `_OPEN` still False, `real_reading` not called.
  The JSON carries the verdict and the clauses all None.
- With integrity mocked clean, the reading starts and `_OPEN` is True.
- `integrity()` reads only the integrity records, flight 1's row cache, its `rows.json`, its `harness.json` and its
  stored harness `.npy` files. None of these is sealed.

**M2. Fixed.** `integrity` (lines 453-504) loops over every file in `P.expected(form)`. It skips the simulator files,
whose identity is checked separately, and the `-lr5000` re-fits, whose convergence is checked in the world records.
For each remaining file it requires an integrity record that passes `_c7` (lines 445-450): `all_finite`,
`clipped_share <= FB.CLIP_MAX` (.10), no `error`, and `gap_converged` either None or a non-empty list that is all true.
A missing record fails.
- On the real records, `integrity` returns `[]` on both branches.
- Mutations, on a copy of the records, each fail I with the named file:
  - an unconverged bundle fold;
  - a non-finite ctrl world arm;
  - a deleted bundle floor record;
  - clipped share .11 on a sensitivity fit;
  - an `error` on a ref world fold;
  - an empty `gap_converged`;
  - an absent `clipped_share`;
  - an absent bitwise key.
- The `none` branch checks only its own fits, as it should.

**M3. Fixed.** Lines 485-503 check two things:
- the MD5 of `rows-main.npz` against `rows.json` `md5.main`;
- that `harness.json` reads `HARNESS PASS` with H3, and that the stored IRT and Best-LR predictions, placed by
  `KT.folds`, reproduce `variants.main.<m>.pooled_auc` to 1e-12. A non-finite AUC fails.

Both hold on the real files. A harness record with IRT's pooled AUC moved by 1e-9 fails I.

**M4. Fixed.** In `sim_reading` (lines 407-415), every sealed simulator output and self-concept file is paired with its
`out/` destination. An existing destination whose sha256 differs refuses, and a missing one is copied.
- `mock_main.py copy`, with a stale `ov1b-base` seed-79 file: refused.
- With a byte-identical file: it passes, and all 15 files are present.

**M5. Fixed.**
- `PINNED` adds `kt_check.py`, `targets.py`, `consolidate.py`, `staged_check.py`, `target_registry.py`,
  `target_grades.py` and `patterns.py`, which makes 18 files. `targets.yaml` was added by Amendment 4 and removed by
  Amendment 5, which replaces it with the reviewed blob (below).
- `PINNED_DATA` (flight 1's gated rows, `floor.json`, `harness.json` and `flight1.json`, and
  `out/preflight2-integrity/`) must be committed unchanged, checked by `_committed` in `manifests_ok`. All of them are.
- `sim_spec` calls `O1B.sha_problems()` and drops only the `targets.yaml ` entry: the prefix includes the space, so
  `targets.py` is still checked. It then calls `O1B.freeze_problems(O1B.apply_overlay())` and refuses on any problem.
  `apply_overlay` is idempotent: it returns `_APPLIED` once built.

**m1. Fixed.** `pins()` (lines 718-735) reads the new re-check file. It requires the list of lines starting
`Verdict:` to be exactly `["Verdict: CODE CHECKED"]`, and the file to be tracked, unchanged and with no untracked
copy (`_committed`).

**m2. Fixed.** `review_ok` requires REVIEW and REG to be committed unchanged. `_commit_ok` adds
`merge-base --is-ancestor <c> HEAD`, which covers the conditions line and `floor_verdict_at`. Run-open opens at HEAD.

**m3. Fixed.** The JSON is created with `open(OUT_JSON, "x")` before anything is read, and an existing MD also refuses.
In `mock_main.py main`, a second run, a run with only the JSON present and a run with only the MD present each return
2. See n5 for the crash case.

**m4. Fixed.** In R3 (lines 227-229), a non-finite AUC or slope, in either arm, in a stratum of at least 2,000 U rows
is harm. `mock_r3.py nan` set the U-strict slope to NaN, and R3 then read `['U-strict (non-finite)']`, not holding.

**m5. Fixed.** `manifests_ok` compares each manifest with `git show <commit>:<path>` (`MANIFEST_COMMITS`: ). They pass.

**m6. Fixed.** Before `np.load`, `worlds_reading` (lines 293-296) compares each world file's sha256 with the committed
`out/preflight2-integrity/world-hashes.json`, and refuses on a mismatch. `world_hashes()` writes that file once. I
compared only code and that committed file, and did not open the world files.

**m7. Fixed.** On counted seeds, `sim_reading` (lines 416-420) calls `exact_flag_problems("pf2", "ov1b-base", 77-81,
["out/consolidate/preflight2-counted-rent-jobs.txt"])` and refuses on any problem. That list is the one the rented
counted runs used (Amendment 3), and it is committed.

**m8. Answered**, as Amendment 4 says. `S_holds` is the counted adopted label with no vetoing harm, and `go` is printed
beside it. Lines 438-439 record why.

**m9. Fixed.** The M7 half-width is computed for every flying world arm (lines 327-330). The closure is called inside
its own iteration, so late binding cannot mix the arms.

**m10. Fixed.** `valid = "E3" in preds and all(...)` (line 121) short-circuits, so the `all-rows` lookup at line 131
is reached only with E3 present.

**m11. Fixed.** `floor_verdict_at` refuses a `floor` that is not a mapping, with its reason.

**m12. Fixed.**
- `job_real`, `job_floor_null` and `job_world` check for an existing integrity record before `_once` creates the lock.
- `job_refit_lr` unlinks its lock.
- `run_e3` calls `DF.set_retention(variant)` on every call.

No job remains to run.

**m13. Fixed.** `H_LEARNERS` is removed.

**m14. Answered.** It is flight 1's registered rule, used unchanged.

## Amendment 5: the reviewed registry

What `reviewed_registry()` (lines 358-384) does:
- It runs `git show:model/targets.yaml`. The commit and path are
  `P.REVIEWED_TARGETS_COMMIT` and `P.REVIEWED_TARGETS_PATH`, so they sit in the pinned `preflight2.py`.
- It requires the blob's sha256 to equal the literal … held in the pinned scorer. That literal equals
  `score_overlay1b.PINNED_SHA["targets.yaml"]`.
- It writes the blob to `$PF2_SCRATCH/reviewed-targets.yaml`.
- It replaces `TR.load` with a wrapper. The wrapper sends any path that resolves to the working-tree `targets.yaml` to
  that file, and passes every other path through.

`sim_spec` refuses if `score_flight1` is in `sys.modules` before installation, then installs the wrapper, then imports
`score_overlay1b` and `score_flight1`. `score_flight1` captures `_REG_LOAD = TR.load`, which is now the wrapper, and
sets `TR.load = staged_registry`. So the default call, `_REG_LOAD()`, `staged_registry(TR.REGISTRY)` and score.py's
`TR.load()` inside `apply_target_registry` all reach the blob.

Tested (`mock_registry.py`), with the working tree now different (sha256 …, against the blob's …):
- `TR.load()`, and `TR.load` given `TR.REGISTRY`, the same path as a string, as relative `targets.yaml`, or with a `./`
  in it, each return the reviewed registry and not the working tree.
- `SF._REG_LOAD()` equals the reviewed registry, `TR.load is SF.staged_registry`, and `staged_registry()` builds 143
  entries: the reviewed 142 plus `P8_pre_post_dis`.
- With `score_flight1` imported first: refused, "score_flight1 imported before the reviewed registry was installed".
- With the commit pointed at HEAD: refused, "the reviewed targets.yaml blob does not hash to overlay 1b's pin".

**Can S silently read the working-tree file?** No, on every path I could find:
- The audit hook saw exactly one open of it during `--rehearse-sim`, `sha_problems`' byte hash, and none during the
  self-test.
- No module on the S path reads `targets.yaml` except through `target_registry.load`. The modules imported during the
  simulator path are consolidate, score, score_flight1, score_overlay1b, staged_check, target_grades,
  target_registry, targets, patterns, world, response, open_tasks and shared/paths.
- `target_grades.py` reads no file.
- If the scratch copy disappeared, `load` would return an empty registry, and `apply_target_registry` raises on
  counted keys with no entry. That is loud, not silent.

The result records the registry's commit and hash under `simulator_counted.target_registry`.

One note on scope: Amendment 5 substitutes only the data file. The pinned code is HEAD's. `target_grades.py` changed
after an earlier commit (a check that `check_entry` reports and scoring does not call), and `score_flight1.py` and
`patterns.py` also changed after it. `--rehearse-sim` still reads overlay 1b's and flight 1's labels, and these files
are pinned as they are now. I record this; it is not a finding.

## Re-checked unchanged parts

- **Clause directions and thresholds:**
  - `verdict()` is byte-for-byte as the first check read it;
  - R3 keeps `auc < ref - .002` or `|slope - 1|` growing by more than .05;
  - W1 is `>= -.02`;
  - W2 keeps its null, sign-check and ratio branches;
  - R4, R1 and R2 are unchanged.
- **Row sets:** R3 reads `m & S["U"]` with the 2,000-row minimum. Strata under 50 rows or with one class are skipped
  in the report, as before.
- **NaN handling:** `_fill` keeps an arm only when all of it is finite. R3's NaN is now harm. `_c7` fails on NaN
  `clipped_share`.
- **Integrity first:** as M1 above.
- **Exclusive single write:** as m3 above.
- **Sealed door:** `_sealed` is still the only path to `SEAL_SCR` and `SEAL_REPO` in the scorer, and is reachable only
  after `_OPEN["ok"]` is set (line 568).
- **`preflight2.py`:** the hashing in `manifests_ok` and the count-only `--sim-identity` are unchanged.

## New findings

**Blocking:** none. **Major:** none.

**Minor:**
- **n1.** `reviewed_registry` checks the blob's hash when it writes the scratch copy, but each later `TR.load` re-reads
  `$PF2_SCRATCH/reviewed-targets.yaml` without re-hashing it. Only another scorer process writes that path, with the
  same bytes, so the risk is nil in practice.
  - *Hardening:* keep the bytes in memory and parse them in the wrapper, or re-hash on each load.
- **n2.** On counted seeds, `sim_reading` imports `score_overlay1b` (for `exact_flag_problems`, line 417) before
  `sim_spec` installs the registry. In `main` the spent pass runs first and installs it, so the order is always right.
  `score_overlay1b` neither imports `score_flight1` nor reads the registry at import. A direct counted-first call would
  still be correct, but the order rests on `main`.
  - *Hardening:* call `reviewed_registry()` at the top of `sim_reading`.
- **n3.** `patterns.py` imports `world.py`, `response.py` and `open_tasks.py`, and the scorer imports `shared/paths.py`.
  None of these four is pinned. On the S path they supply only module constants (simulation-time; for example
  `GOAL_REL`). I found no scoring decision that reads them. *Optional:* pin them.
- **n4.** `exact_flag_problems` reads `out/consolidate/preflight2-counted-rent-jobs.txt`, which is committed but is not
  in `PINNED_DATA`. *Optional:* add it.
- **n5.** If the scorer crashes after `open(OUT_JSON, "x")`, it leaves a partial or empty JSON, and every later run
  refuses. C5 allows a crash with no output to be fixed and re-run; here that needs a person to remove the file, and
  the reading should record that it was removed. The same happens if `worlds_reading` refuses on m6 after the
  real-data reading has run.
- **n6.** `_c7` treats an absent `error` field as no error, and an absent `gap_converged` as not applicable. The ref
  records predate A1.4's fields, and the bundle and ctrl records carry them. This is correct for the records as they
  are, but it is a default rather than a check.

None of these can make GO hold where a clause fails.

## What the gates will do after this file

Once this file is committed unchanged, with the hash lines below equal to the pinned files, `pins()` should pass and
READ-OPEN should open. The main session's `--gates` run is the record of that.

Verdict: CODE CHECKED
sha256 model/preflight2.py c0ee37c87efd33ab15d616ee7cecff655ab08f8c6b8ffd88bd63785c77c69a85
sha256 model/score_preflight2.py 1988a681961fce5d082ef361454b22be86ab9897943bd51d796c72a2905377e1
sha256 model/estimator.py 4788b4e85cae58843edc2ae4d46fcdd2b6e5d57eda577590b387597ef09e2c77
sha256 a separate study c9ba9baa90166b7b534782d9fa4a0d2d52340d10bdf6a771c6ff2c6ccae77a5f
sha256 model/score.py 7c9abe08df8f98b31a6ebe012b4239462eb47b0d0ce74db1931439e7f02bce5b
sha256 model/score_flight1.py 33311814aee63aecba8543e9d65dca9be37aab009dd63ff7743e89e1920f6c78
sha256 model/score_overlay1b.py 85592052158ad293f4a3bae5465bd6404afb27bf380a76a34529c8018221414f
sha256 a separate study 86f0919073a9dbb311fbd3e402f0932be844869d8dba9d28d23fde3aa21428fb
sha256 a separate study ac79cb17724865dd5cea93018742996b32fae16c4e2d459fafbc10107a0f4331
sha256 a separate study 992aa5e9d24cf793c6802ef324b4ff95d2d521ceacac727f6c9af804eafec9a8
sha256 a separate study c5627cc92b794f1f615a540f9f48e2f0cee3d9e08edbac62b64a2bf2556b073d
sha256 a separate study 40379fff754a57866c922e7f7780376510f1ac9ebad9e40e51c65911ea21567d
sha256 model/targets.py bbc617e29e2d26a4f9dcae57b51387879e0f33629609a9abe2ea4bfb1de7b2c3
sha256 model/consolidate.py 3723048db2e1c526ed795ad37269f87c5671ae57e6c8dd6e4b082d458577fd7f
sha256 model/staged_check.py f0edfe48ee299f4edf1f425f963bf68137ef928def64b6a76a41d5a8609acbfc
sha256 model/target_registry.py 081f327ba7ae63f14af07dc767d636bd9bb4efb4a1d60f47033ba7891a3605ea
sha256 model/target_grades.py 662dc7c5a346e5b3feaff717f4ec2a3c3b6958d3ae62642c123746945e9f8065
sha256 model/patterns.py dd0c82f46f6aac75f11f629c47d8f516b6d2bd7109e21ec67a7c197c879a2bab
