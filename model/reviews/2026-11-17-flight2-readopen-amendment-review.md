# Flight 2 read-open amendment: independent review (PROCESS 46, cross-family per PROCESS 48) (2026-11-17)

Reviewed: reviews/2026-11-17-flight2-readopen-amendment.md on branch `flight2-readopen-amendment`, head 
(sha256...), the diff of flight2.py against main's base (... ->...; +402 -36),
flight2_readopen_selftest.py and the drafter's three priors. Also read, from main: the registration of record
(s8 G2, G5-G12; A3.5), the code check of record (reviews/2026-11-16-flight2-code-check.md), decisions and
-, the integrity records in out/flight2-integrity/ (module lists and hashes only), and the pinned code the
amendment relies on (reflight._attempt and CACHE_FILES; flight2.load, discard, paths, pins, closure, run, read_open;
flight2_loader.structure and its writes; flight2_roster.roster_ok, _call, _flight2, _default_rerun,
_default_review_check; traces/untested_spread.py in full; traces/untested_spread_flight2.py record_ok and code_sha256;
score_flight2.score, rehearse, G6Src, g6_score). Data terms: data/data-sources.json (kddcup2010-algebra0607),
the state-estimator benchmark.

Reviewer of record: Claude (claude-opus-5-5), no part in the work. Second reader: openai/gpt-6-sol (below).
Prior: out/ledger/prior-flight2-readopen-amendment-review.json, committed alone before any second-reader call.

Not read, not run: nothing under $FLIGHT2_SCRATCH/algebra0607-B/, out/sealed/ or; no RESULT file; no gate,
self-test, rehearsal, loader, scorer or flight2.py mode was run. Checks were git commands, a JSON count over the
committed integrity records, and an AST comparison of every top-level definition of flight2.py at an earlier commit and.

AMENDMENT REVIEW: APPROVED WITH CONDITIONS

The read rule (R1-R3) and the G8 change (R4) do what they say and accept nothing more. R8 stands: no line that G6
runs or reads changes what its records certify. The G5 route (R5-R7) does not work as coded and its counting rule
is unsound as written: two blocking findings, each with a fix given verbatim below, so the fixes need no further
review (PROCESS 46 addendum). Both readers found both.

## Blocking findings (fix before the code check of cascade item 1)

**B1. R6 cannot record an extract, and R7's re-run cannot verify one.** `build_extract` calls `load(P, None)`, and
load() calls `_attempt(P, "load", "start")` and `"done"`. The pinned `reflight._attempt` appends to
`P["integ"] / "attempts.ndjson"`, which for rehearse-A is `run/integrity/attempts.ndjson` (the committed
out/flight2-integrity/attempts.ndjson shows the two load lines the real run wrote). `_extract_files` does not list
it, and `extract_check` refuses any file under `$FLIGHT2_SCRATCH/rehearse-algebra0607-A` outside that list. So
`--extract` refuses every time. The self-test passes because its mock extract (flight2_readopen_selftest.py, `build()`)
has no attempts file. Two further states refuse in the same way. `discard()` renames the run folder beside itself
(`run.discarded-<utc>`, inside the rehearse root), so any re-run after a discard fails extract_check. And the 17 Nov
rehearsal folder cannot be cleared with `--discard`, which refuses once `run/RESULT.json` is non-empty ("nothing is
discarded after a reading"), so `--extract` stays refused while that folder is there. Also, build_extract refuses only
when jobs, sealed outputs or manifests exist. With a cache and load record already present, load() returns without
running the loader ("load done"), so an extract could be recorded without the half-drop running at the current code.
All of this fails closed, but it stops G5. Fix, verbatim:
1. `_extract_files` also lists `run/integrity/attempts.ndjson`. `extract_check` requires every line of it to be a JSON
   object whose `job` is `"load"`, and records its sha256 and bytes like every other file.
2. `build_extract` refuses if `P["root"]` (the rehearsal's `run/` folder) exists at all, so load() always runs the
   pinned loader on the raw file at the current code.
3. The exact-file check keeps the whole rehearse root as its scope. A rehearsal root that has to be cleared, the
   17 Nov one before `--extract` and any interrupted rented run before a restart, is moved whole to
   `$FLIGHT2_SCRATCH/rehearse-algebra0607-A.set-aside-<utc>`, outside the root. `--discard` is not used for
   rehearse-A. One line in discard()'s format (target, utc, reason, moved_unread, code_sha256) is appended to
   out/flight2-discards.ndjson for each move.
4. The self-test's mock extract gains the attempts file. Add mutations for an attempts line whose job is not `load`,
   and for an `--extract` with `run/` present. Each must refuse.

**B2. R7 lets a completed FAIL be retried until it passes, and its discard route misses the scoring phase.** "The
G5 run that counts is the first to finish with every check true" counts the first PASS. Nothing in the code tells an
infrastructure failure from a real one (the amendment says so), so a completed FAIL could be re-run until a PASS.
That changes what G5 PASS means. Separately, score_flight2.score opens `run/RESULT.json` (mode "x") before scoring and
writes it even on a scorer error, and rehearse() writes the G5 record only after that. A stop in between meets R7's
"stops partway", but `--discard` then refuses (second reader's finding, confirmed in the code). Replace R7's text with
this, verbatim:

> **R7. Which run counts.** The G5 run that counts is the first rented run for which score_flight2.py writes
> out/flight2-fullpath-rehearsal.json, whatever it reads. A record reading `FULL-PATH REHEARSAL: FAIL` is G5's result.
> It is diagnosed under PROCESS 47 first. G5 runs again only on a decision by David that names the cause, and the
> FAIL record is committed and kept beside any later record. A run that ends before that record is written is set
> aside and not counted: a crash, a preemption, a lost machine, a time-out, or a stop during scoring after RESULT.json
> exists. Its whole rehearsal root is moved outside the root (B1 item 3), a line naming the infrastructure cause is
> appended to out/flight2-discards.ndjson, and the run restarts from a fresh copy of the extract, in an empty
> rehearsal root, that passes --verify-extract. A stop caused by the code (a traceback from repository code in a job
> or scorer log) is not an infrastructure cause. It is diagnosed as a FAIL is. At most two restarts are made without
> asking David. Every set-aside line and every record comes back with the run and is committed with it.

## Conditions (met by commits that descend from this review, before G5 runs)

1. **Registered text.** The amendment's "Which registered text it alters" names, and the registration of record gains
   an entry amending, these clauses as written. Today it names only flight2.py's docstring.
   - s8 G12: half B's records are at the run-time pins, with the one module R3 accepts.
   - s8 G2: the code check in force at the read is the new one. The run-time one is fixed by R1.
   - s8 G5 and A3.5's G5: the half-drop runs once, here, when the extract is built. The rented run reads the cache
     and load record built then, and the side-file condition is met by that load record. The 17 Nov G5 at the
     run-time pins stays the full-path rehearsal of the code half B's jobs ran; the new G5 rehearses the read-time
     code.
   - A3.5's G6: flight2.py may be at its run-time pin (R8).
2. **L5's wording.** Correct L5's claim that the diff "touches no function G6 runs or reads" (second reader). The run
   path changes only by the additive `gate_modules` field, written after the fit (job_e3, run_job), and the module
   measurement around run_open in main's `--job` branch. No fit input, fit, sealed output or verdict changes.
   g6_score's current-code check (`code_sha256` and `code_sha256_start` of each e3null record against
   `F2.code_hashes()`) would refuse to re-score the old job records, and R8 does not need it to.
3. **Extract content checks.** extract_check also requires these:
   - the cache's load.json reads `keep` "A", rehearse mode and `poison` null;
   - when rows-extra.npz is listed, its arrays have rows-main.npz's row count;
   - structure.json reads `half` "A".
   That binds every per-row file, not only the id lists and the three user_id arrays, to half A (second reader's
   finding; half B never leaves this container).
4. **The run-time inference, in code.** leak_ok also requires that no commit in `^..HEAD` touches
   traces/untested_spread/flight2/. The G8 records are unchanged since an earlier commit (10 Nov), so each job's G8 at run
   time matched against the file on disk. That is the argument R3 rests on, and it becomes a check, as the
   amendment does for its other constants.
5. **The code check (cascade 1)** reads the fixes above as code. It runs `--gate-selftest` from a root the isolated
   condition child can reach (the main checkout) and records 155 of 155, or names each false check against the
   baseline at an earlier commit. It also runs flight2_readopen_selftest.py.
6. **The rented run.**
   - The checkout is at a commit holding the frozen pins and the committed probe and extract records
     (`committed()` compares with HEAD, so "the amendment's commit" is not enough).
   - `--gate-modules` is never run there: it overwrites the committed probe.
   - RENTED-COMPUTE-LESSONS items 3, 9 and 10 are written before launch. R7 as above is item 10's rule.
   - L4: the extract is deleted and the machine's destruction confirmed and recorded.

## What I judged, item by item

- **R1 (run-time code check).** Unambiguous. I reproduced each fact independently. load.json was added once, by
  (one parent). The tree of an earlier commit^ holds exactly one file matching
  `*-flight2-code-check.md` without DRAFT: 2026-11-16-flight2-code-check.md. preflight2's does not match the
  hyphenated suffix, and the 11-07 DRAFT is excluded. Its text hashes to... and carries one `Verdict: CODE
  CHECKED`. Its two `Verdict after R046x:` lines do not start with `Verdict:`. It pins flight2.py at an earlier commit, the
  hash on main now. The constant RUNTIME_CODE_CHECK_SHA256 is re-derived from git, so a different file cannot stand
  in.
- **R2-R3 (the read rule).** It accepts nothing beyond the one module at its 6 Nov hash. `clean()` admits `[]` or
  exactly `[LEAK_MODULE]`. The 221 records with a list all hold exactly that, and all carry one code_sha256 set.
  leak_ok fixes the file now (sha256, blob on disk and at HEAD, no commit since an earlier commit, no
  uncommitted change). For the run-time file: the eight G8 records carry, have been unchanged since 10 Nov,
  and record_ok recomputes the hash from disk at each call (`code_sha256()`), so every job's G8 matched the file it
  had just imported. untested_spread.py is constants and definitions; its imports (json, math, sys, pathlib, yaml)
  have no import-time side effect. No other repository module appears in any closure(), so the traces/ path entry
  shadowed nothing. Every other PINNED file must equal its run-time pin, and the rehearsal gets no allowance.
- **R4 (G8 in a child).** It does not change what G8 certifies. The child runs the same pinned record_ok on the same
  files and code hashes, with answers bool-cast from `ok is True`. A record that raises now refuses instead of
  crashing run_open. `-I` keeps PYTHONPATH and the user site out, and fails closed if yaml lives only in the user site.
- **`_gates(walk=False)`** is run_open's old body. The G1 early returns are restructured with the same messages and
  the same `reg`, and the checks list and its loop are unchanged. **`_records_check`** is the old records_ok body:
  with `allow=()`, `clean(m)` is `m == []`, exactly the old `!= []` refusal.
- **R5 and L2.** L2 is acceptable as stated. Its gap had observed size zero on the run of record: the 221 half-B
  records were made with G14 run in full in every job, and they list no module except untested_spread.py. No half-B
  job is planned again, and R1 refuses a second load.json.
- **L1.** Acceptable as a disclosed, bounded substitute once condition 1 amends G5's registered wording. The half-drop
  still runs at the frozen code, once, when the extract is built. Its load.json is checked by the rehearsal's
  records_ok at the current pins. The rented run exercises every job, structure equality, the manifest, the scorer
  and half B's gate path.
- **L3.** Acceptable (the loader is pinned and unchanged; with R4 its run_open no longer imports untested_spread).
- **L4.** Acceptable. LICENCES.md (10 Nov, DataShop Terms of 16 Jan 2012 re-read) records half A on a rented DO
  machine as "yes, as this container (our processing, not distribution)". The copy stays ours: no release, no third
  party, deleted at the end. The checklist items go in the rented-run record (condition 6). No data-sources.json
  entry is required: the extract is a derived file whose generator (flight2.py --extract) is committed, and it never
  enters the repository.
- **R8 / L5.** R8 stands. Of the top-level definitions, only these differ by AST between and:
  a12_gate_selftest, at_code, g6_ok, g8_ok, job_e3, job_e3spread, job_floorrun, main, records_ok, run, run_job and
  run_open. g6, pool, null_worlds, e3_null_worlds, job_list, outputs, expected, paths, g6_cache, _frame, _lock,
  _attempt, closure, code_hashes, load, discard and read_open are equal. In G6's run, job_e3 and run_job add one
  record field after `PF.run_e3` and after the sealed `savez`. main's `--job` branch measures modules around a
  run_open that returns at once for g6 targets. at_code with `also=None` behaves as before. g6_score reads only
  `code_sha256` and `code_sha256_start` from the e3null records, and the verdict comes from the unchanged
  e3_null_rule. All three v2 records carry flight2.py at an earlier commit, and every other G6_FILES entry equals the file
  now. The second reader first called L5 false (MAJOR) and, on recheck with g6_score's text, withdrew that: R8
  stands, and L5's wording is corrected (condition 2).
- **G14 and flight2.py code.** G14 does run flight2.py code. Its entry, roster_ok, is a function in flight2.py.
  flight2_roster calls `_flight2().paths("halfB")` in its strict production-key check. It would call `F2._added` and
  `F2.review_ok` for a roster review reading APPROVED WITH CONDITIONS (the review of record reads APPROVED, so it does
  not). The read-open condition's re-run calls `F2.run_open`. None of these changes: paths, _added and review_ok are
  AST-equal, and run_open's half-B branch is `_gates()`, equivalent to the old body. The traced safeguard self-tests
  (`_call`, whose profiler lists every executed .py file and refuses any file the roster code check does not pin)
  run no flight2.py code. G14 held in every half-B job and at 08:10 17 Nov while that check pins eight files without
  flight2.py. So the roster amendment's code check needs no new pin (cascade item 5).

## Non-blocking notes

- `readopen_runtime`: `if set(pinned) < set(PINNED)` should be `if not set(PINNED) <= set(pinned)`. A partial pin dict
  with extra keys passes the test and then raises KeyError. That is a crash, not an opening. g6_ok passes `pins()[2]`
  even when pins() fails.
- In the walk, G14's call (`checks[-1][1]()`) is not inside the try that records the other outcomes. This matters only
  once G5 holds.
- The probe is taken here without the job environment (pool sets FLIGHT1_SCRATCH), and the jobs run on another
  machine. A difference in walked modules fails G5 closed, and under B2 it costs a diagnosis, not a pass. Taking the
  probe with `_env(P)` would remove one source of a spurious FAIL.
- score_flight2's `side_file_built_in_this_load` now reads the extract's load.json. The G5 record could also carry
  the extract record's sha256 and the probe's, for provenance.

## Second reader (PROCESS 48)

openai/gpt-6-sol through shared/llm.py: preflight ok; served model openai/gpt-6-sol; provider Azure; temperature 0,
seed 0. It was sent the same evidence the reviewer of record read: the amendment text, the full diff, the new
flight2.py in full, the self-test, the drafter's priors, the registration excerpt, the code context, the data terms,
the PROCESS sections and decisions, and the git and record facts as command output. It was sent no verdict, no prior
and no finding of the reviewer of record. One question named the R6-R7 route (build, verify, run, discard, re-run)
without saying what was wrong with it. Read level: full text of every file listed (no PDFs involved). Two calls, the
limit.

Call 1 prompt sha256 6de87651cc125669f2c496bf7e1494ca57a5b6de85ac8c163a45981dcb370865; usage 88712 prompt + 4651
completion tokens, cost 0.2682885. Files sent:
sha256 AMENDMENT.md aeaa7708664c5ed38c41cf9b7b9de1e24a4132e46e4f02ddfab680802a3d46e0
sha256 flight2.diff 32f5607e81757bcb1af353e3acb7f75414dc959b20553495aec341d3e810eac2
sha256 FACTS.md cd51b8a32148787da6a1200f90b6c134dcf19e5d2aafcf9231ce7bf00ec57279
sha256 REGISTRATION-EXCERPT.md faf55c8cdcf4053c0d157c4b492344db3fc0afa4bf96f0404a6f238e23bdf1a6
sha256 CODE-CONTEXT.md bdc6dc5267f7b1521c3102f6766e00b3917dd50fdc392a1f6d4834c240f29f50
sha256 DATA-TERMS.md 51da18a3cf6e817632f50ee52140b7b0054dc93c642dff0955519aab7906eb7c
sha256 PROCESS-AND-DECISIONS.md 9c4e0295b84d13a83e2595c32a0d80c906da9749acee38a6863d02f1a833447e
sha256 PRIORS-OF-DRAFTER.ndjson 032cb91eb2d9b18ab58149539b6b2019bb58413536ee32d89fb5d19a4bb21a8d
sha256 flight2_readopen_selftest.py ddb67c6081d8ec5a92513ea24a8a9a5ccf8f4b5ae129bc0d7e4c2fa0765ccf4d
sha256 flight2.py 2c9f71ec8a53c47ca97e0b2d151e3d065485f31c785874d582a5aec39fdfbdac

Call 2 (recheck of R8 only) prompt sha256 0ce0ba91077bfcd2ad4bb31aa0d524e21c36bec63e12c7f26ec8f3162e078498; usage
16844 + 1692 tokens, cost 0.0590285. It carried the call-1 R8 finding verbatim (the reader's own words), the AST
comparison's output, the diff, and the new g6, job_e3, run_job and main, plus score_flight2's G6Src and g6_score and
the amendment's R8 section. It asked a neutral question, (a)-(e), with no answer of the reviewer of record.

### Call 1, verbatim
## Findings

- **BLOCKING — R6, extract construction cannot pass its own check.** `build_extract()` calls `load(P, None)` and then `extract_check(P)`. `load()` calls `_attempt(P, "load", "start")` and `"done"`; the pinned `_attempt` appends `run/integrity/attempts.ndjson`. But `_extract_files()` permits only `run/integrity/load.json` in that directory, and `extract_check()` refuses *any* extra file. The proposed extract therefore cannot be recorded as coded. **Fix:** specify, hash and verify `attempts.ndjson` as part of the extract, or explicitly stage a separate, audited file subset before applying the exact-file check. Test the actual loader route, not just a generated mock extract.

- **BLOCKING — R7, a partway scoring failure need not be discardable.** `score_flight2.score()` writes a nonempty `run/RESULT.json` before `rehearse()` writes the G5 record. `discard()` explicitly refuses when that result exists. A crash or timeout in that interval meets R7’s “stops partway” definition but cannot take R7’s promised discard-and-re-run route. The proposed “first to finish with every check true” also lacks an enforceable distinction between an infrastructure interruption and a completed FAIL. **Fix:** define and implement a safe disposition for every interruption point, including a written result without a G5 record; record every attempt; and make a completed FAIL require diagnosis and a decision, not retries until PASS. Set the timeout, retry limit and authority to stop a run before launch.

- **MAJOR — R8/L5’s required claim about G6 is false.** The diff *does* change code G6 runs and reads. `g6()` calls `pool()`, whose `--job e3null:...` processes now execute the added `_repo_modules()` measurement in `main()` and write the added `gate_modules` field through `job_e3()` and `run_job()`. `g6_ok()` itself now calls `readopen_runtime(pins()[2])` and the changed `at_code()`. These may leave fits and sealed outputs unchanged, but they are not “no function G6 runs or reads changes,” which is L5’s stated test. **Fix:** withdraw R8 and take the stated G6 re-run route, or submit a revised, independently reviewed L5 that accurately identifies every changed G6 path and establishes why the old records still certify the proposed claim. Do not approve L5 on the present assertion.

- **MAJOR — R5/R6 change the registered meaning of G5 more than the amendment acknowledges.** Registration s8 G5 says the full-path run goes “through the loader’s half-drop path”; A3.5 requires its side file to be built. On the rented run, `run()` calls `verify_extract()`, then `load()` returns immediately when both load records exist. The scorer still describes a run through the loader and labels its check `side_file_built_in_this_load`, although it reads the cached `load.json`. The 17 November PASS and unchanged loader hash are useful evidence for **L1**, but they do not make this rented run an end-to-end loader rehearsal. **Fix:** explicitly amend the registration and scorer’s G5 description to distinguish extract construction here from execution there, and state precisely what the combined evidence certifies. L1 is acceptable only as that disclosed, bounded substitute—not as the registered full-path claim unchanged.

- **MAJOR — R5’s probe does not establish the full half-B gate-module path.** `_gates(walk=True)` runs G14 only if *all* earlier outcomes hold. While a new G5 is pending, its G5 outcome refuses, so the walk merely imports `flight2_roster`; `gate_modules_ok()` compares jobs with a probe of that same shortened walk. **L2** accurately admits that G14’s safeguard code and modules are not checked. Moreover, G14 can use flight2.py: the supplied `flight2_roster.py` code calls `F2.paths("halfB")` in the strict safeguard check, uses `F2._added` and `F2.review_ok` in its conditional review check, and `_default_rerun` can call `F2.run_open`. The changed `_gates` path must not be described as absent from G14’s concerns. **Fix:** retain L2 as an explicit limitation of G5, establish which flight2.py calls the production safeguards actually execute and whether their code check needs a new pin, and do not claim that the probe compares with every gate module a fully open half-B job loads.

- **MAJOR — R6’s “half-A only” check has narrower coverage than claimed.** `extract_check()` verifies IDs in the listed text files and `user_id` bounds in three NPZ files. It does not inspect optional `rows-extra.npz` or establish that other arrays and the JSON/log files cannot carry half-B per-row content. Bounds establish that the three checked `user_id` arrays index half-A user lists; they do not, by themselves, prove the entire staged file set contains only half-A rows. `build_extract()` also lets `load()` return on pre-existing cache and integrity records rather than necessarily invoking the claimed loader pass. **Fix:** build in a clean staging root; verify the loader actually ran on the registered raw file for this extract; audit every staged file, including the optional side file, for half-B content; and test the production-built extract before copying it.

- **MAJOR — the amendment does not identify all registered clauses it changes.** “Which registered text it alters” discusses the module docstring, but registration s8 **G2** says pins equal files at RUN-OPEN, **G12** says jobs ran at the pinned hashes with no unpinned module, and **G5** specifies the loader half-drop path. A3.5 additionally describes G6’s `job_e3` as unchanged and its record as at current `G6_FILES`; the diff and R8 change those descriptions. **Fix:** enumerate and amend these registration clauses as written, with the corresponding independent review. Changing only flight2.py’s docstring does not reconcile the registration of record.

## Checks and limits that do hold on the supplied evidence

- **R1–R3:** The facts identify one addition of `load.json`, one matching non-DRAFT code check in its parent tree, and its stated text hash. `readopen_runtime()` requires those facts and equality of every other PINNED pin; `_records_check()` requires each job’s and load’s start/end dictionaries to equal the *entire* runtime pin set. `clean()` admits only `[]` or the single-element list naming `untested_spread.py`; `leak_ok()` fixes its current bytes/blob and history. Thus the read rule does not admit a second or substituted listed module. The code’s history checks, rather than the constants alone, identify the runtime check. This is a bounded exception for the recorded run, not a general unpinned-code exemption.
- **R4:** The child imports the same pinned `untested_spread_flight2.record_ok`; `g8_ok()` requires eight answers in order and each `ok is True`. A missing, failed or malformed child refuses. This preserves G8’s field acceptance rule, subject to confirming the rented interpreter’s dependencies; it changes where imports occur, not what `record_ok` tests.
- **Refactors:** For `walk=False`, `_gates()` retains the former G1 early refusals, ordered checks, first-failure return and G14-last evaluation. `_records_check()` retains the old record, load, MD5, structure-record and commit checks, parameterising only the desired pin dictionary and the unpinned-list test. No additional loosening is apparent in those old-body paths.
- **L4:** The supplied DataShop reading permits research processing on a rented machine under the team’s own control as processing rather than redistribution; it does not permit releasing the extract. Access control, staging, deletion and confirmed machine destruction remain necessary. The checklist calls for deciding retries and retained data *before* launch, not merely noting them afterward.

## Conditions for a revised submission

1. Resolve the two route blockers and demonstrate the real build → committed extract record → rented verification → run → scoring path, plus an interruption after `RESULT.json` is written.
2. Resolve R8/L5 by re-running G6 or obtaining review of an accurate replacement claim; complete the new full-set cross-family code check at frozen pins before G5.
3. Reconcile the cited registration and scorer text with L1–L2 and the actual G6 path. Treat a completed G5 FAIL as a FAIL pending PROCESS 47 diagnosis.
4. Verify the production extract’s provenance and complete half-A-only content; copy only to the controlled rented machine, record its environment and all attempts, then delete the extract and confirm destruction.
5. Commit the probe and extract record before the rented run; retain the stated gate order, read-open rechecks and refusal of every module other than the single R3 exception. Have the final amended text reviewed as written before any sealed read.

AMENDMENT REVIEW: NOT APPROVED
### Call 2, verbatim
My earlier **MAJOR** finding was too broad. The diff changes functions G6 executes, but that fact alone does not show that the old records cease to certify the null rule.

| Question | Answer and deciding line |
|---|---|
| (a) Input to an E3 fit? | **No.** In `job_e3`, the added `gate_modules` entry is in `rec`, constructed *after* `PF.run_e3(df, y, te, gap_term, arms=arms, variant=variant, cal_kw=PF.CAL_KW_A12)`. The `--job` branch measures modules around `run_open`; for a `g6-` target, `run_open` still returns before the gates. |
| (b) A fit? | **No.** The `PF.run_e3(...)` call is unchanged; the changed `job_e3` line only adds a record field after that call. |
| (c) A sealed output? | **No.** `np.savez_compressed(P["sealed"] / f"{stem}.npz", **out)` precedes the changed record line and is unchanged. |
| (d) A value the scorer’s G6 path reads? | **Yes, for a *new* run’s provenance hashes—not for a fit value or the new field.** `g6_score` sets `now = F2.code_hashes()` and compares it with each job record’s `code_sha256` and `code_sha256_start`; changing `flight2.py` changes that hash. Thus the new scorer would refuse to score the *old job records afresh* as current-code jobs. It does not read `gate_modules`. The old records’ stored hashes and the already-written G6 records are not changed by this diff. |
| (e) The verdict the G6 record carries? | **No.** The unchanged scorer derives `e3n = e3_null_rule(...)`, and `g6_record` stores `"verdict": e3n["verdict"]`. Neither the added field nor the hash-provenance change alters that computed verdict in an existing record. |

The old G6 records therefore still certify **E3’s null rule as coded**, in the substantive sense R8 needs: the planted-world and fit paths, sealed fit data, and scoring rule relevant to the verdict have not changed. They do **not** claim that their jobs ran at the new `flight2.py` hash; R8 explicitly permits their run-time pin for that file. **R8 should stand, not be withdrawn for a G6 re-run.**

L5 should nevertheless be corrected: its instruction to confirm that the diff “touches no function G6 runs or reads” is false. It should state the narrower, supportable conclusion above, including the scorer’s current-code hash check.

**AMENDMENT REVIEW: APPROVED WITH CONDITIONS.** This changes my earlier R8-based rejection: that finding mistook a changed executed path for a changed null-rule result. The condition is to correct L5’s inaccurate path claim; this review of R8 does not dispose of any unrelated conditions.
## Reconciliation (PROCESS 48 item 5)

The readers agree on the verdict, so it is in force: **APPROVED WITH CONDITIONS**. The second reader's call-1 verdict
was NOT APPROVED. That rested on its R8 finding, which it withdrew on recheck: "My earlier MAJOR finding was too
broad... R8 should stand", "AMENDMENT REVIEW: APPROVED WITH CONDITIONS". Finding by finding:

| item | reviewer of record | second reader | in force |
|---|---|---|---|
| B1 extract file set (attempts.ndjson) | blocking | blocking (independently) | blocking, B1 |
| B1 discard siblings; build over an existing cache | blocking (B1) | major (clean staging root; the loader actually ran) | blocking, B1 items 2-3 |
| B2 R7 retry-until-pass | blocking | blocking | blocking, B2 |
| B2 a stop after RESULT.json cannot be discarded | not found | blocking | blocking, B2 (confirmed in score_flight2.score) |
| R8 / L5 | stands | major in call 1, then withdrawn: stands, L5 wording corrected | R8 stands; condition 2 |
| registered text not enumerated | condition | major | condition 1 |
| L1 changes G5's registered meaning | acceptable with condition 1 | major: acceptable only as a disclosed substitute | condition 1 |
| extract content coverage (rows-extra, other files) | not found | major | condition 3 |
| L2 / G14 runs flight2.py code | acceptable; G14 calls only unchanged functions | major: keep L2; establish G14's flight2.py calls | accepted; established above (no new pin) |
| R1-R3, R4, the refactors, L4 | sound | sound | sound |

**For David.** These are the disagreements the second reader's verdict depended on.
(1) Call 1 graded R8/L5 MAJOR and the amendment NOT APPROVED. On recheck with g6_score's text it reversed both. The
    reviewer of record holds R8 on the AST comparison and g6_score's reads. Route (b) stands unless you prefer (a).
(2) The second reader graded as MAJOR the extract content coverage, the G5 registered-meaning change and G14's calls
    into flight2.py. They are taken here as conditions 1 and 3 and an established fact, not as reasons to refuse.

## Prior against outcome

Prior: verdict APPROVED WITH CONDITIONS, with p .55 that the second reader concurs. It concurred on
recheck and dissented in call 1. Concurrence on the findings:
- B1, p .30: concurred independently.
- B2, p .75: concurred, and extended it to the scoring phase, which the reviewer of record had missed.
- R8 stands, p .80: dissented, then concurred on recheck.
- R2-R3, p .80: concurred.
- R4, p .80: concurred.
The second reader found two things the reviewer of record did not: the scoring-phase hole in R7, and the extract's
content coverage.

## Proposed decision line (not written; the main session writes the ledger)

{"id": "", "date": "2026-11-17", "kind": "decision", "subject": "Flight 2 read-open amendment: independent review APPROVED WITH CONDITIONS (PROCESS 46, cross-family)", "action": "set", "value": "reviews/2026-11-17-flight2-readopen-amendment-review.md: AMENDMENT REVIEW: APPROVED WITH CONDITIONS (reviewer of record Claude; second reader openai/gpt-6-sol via Azure, NOT APPROVED in call 1, APPROVED WITH CONDITIONS on an R8 recheck). R1-R3 accept nothing beyond traces/untested_spread.py at an earlier commit/4385f5b3; R4 leaves what G8 certifies unchanged; R8 stands (no G6 fit input, fit, sealed output or scored value changes). Blocking before the code check: B1 the extract route refuses as coded (load writes run/integrity/attempts.ndjson outside the exact file set; discard renames inside the root; an existing cache skips the loader), fix verbatim; B2 R7 replaced verbatim (the first rented run whose G5 record is written counts, PASS or FAIL; a FAIL is diagnosed and re-run only on David's decision naming the cause; set-aside runs moved outside the root, at most two restarts). Conditions 1-6: registered text G2/G5/G12/A3.5 amended as written; L5 wording; extract content checks; leak_ok checks the G8 records unchanged since an earlier commit^; the code check runs both self-tests from the main checkout; the rented-run record (checkout with committed probe and extract records, no --gate-modules there, checklist items 3, 9, 10, deletion and destruction).", "reason": "PROCESS 46 and 48; the amendment changes what READ-OPEN accepts and what G5 means. Cost of the fixes: code and text only, before the freeze; no long run is voided (G5 has not run at the new pins)."}
