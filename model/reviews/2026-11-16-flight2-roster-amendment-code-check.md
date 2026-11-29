# Flight 2: fresh cross-family code check of the order-W roster amendment's code, as refilled (2026-11-16)

Replaces this file's earlier round, whose findings the fix pass answered and whose code has
since been refilled from the complete roster records (-).

Code checker: openai/gpt-6-sol through shared/llm.py (served model openai/gpt-6-sol; provider Azure; finish stop; seed
1). A model family other than the authors' (Claude) and other than the amendment's reviewer (Google); no part in the
work; blind of the author's conclusions: sent the code, the decision values and the amendment only, with every earlier
review's and code check's verdict cut from the decision values and marked [...]; no prior, no verdict string, no agent
reading. One call; no recheck (none was needed: no finding turned on a fact the checker could not see). Prompt sha256
b1720c50ec695201f36a77b9aa150f3aecb3c707e461bfa4562179b1f19651f0. Files sent:

- ROSTER-AMENDMENT.md (= reviews/2026-11-16-flight2-roster-amendment.md at 655882869): 662f63f09964e1a7506524f804a36065f84e08a7640900967c322d2c808a2204
- flight2_secondaries.py (at 655882869): 7efad1fa44f3361cceda09848f012e39a811f4df14f7bc37284b30497166a8f2
- flight2_safeguards.py: 9c0cadde1984b1863b15e3d9950c0d8f145301d13061c07656e33e261e977f56
- flight2_roster.py (G14, frozen): c454d047852b56265d103137e54a06158853e027cba8c393b566dd9f6534374d
- bench_rent-extract.py (from bench_rent.py at an earlier commit...: Refused, committed_unchanged, committed_decisions, signoff_line_problems, duplicate_ids, inflight_authorised, half_b_list, code_bundle, Remote, destroy, stage_prep, job_on, wait_and_pull, run_stage, destroy_retrying, make_secret and the constants DEFAULT_CODE, DEEP_CODE, PODJOB, REMOTE, INFLIGHT_REGISTRY, DECISIONS_REL, SIGNOFF_BY, DESTROY_WAIT): 17b7bcda00902724bd469c2d7d8b750d045cc6d2c899940ed7ea20b81e13e489
- bench_run-extract.py (bench_run.CODE_PATHS from bench_run.py at an earlier commit...): 611072ac5a5bfbff0aadb2bb4c7665358c1cdab21a854e4da419dade52f143d4
- rent-end-extract.py (rent.end from rent.py at an earlier commit...): 06a49ab664a8418c0310177de53292985f78fa2d79f42c526a41b03cfc8f2f4d
- DECISIONS.md (verbatim values of; earlier verdicts cut): 8b7f78228f290561c44b571cc8ac4b09ec260f5377520c1b56c211c9e95dcc00

Usage: {"prompt_tokens": 85269, "completion_tokens": 6457, "total_tokens": 91726, "cost": 0.277741, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 85266}, "completion_tokens_details": {"reasoning_tokens": 4932}}

Prior: out/ledger/prior-roster-amend-recheck-1116.json, committed before the call: CODE CHECKED .35,
NOT CHECKED .65.

Bears on: the roster amendment's registration (G14 reads this file);-
(3),-; A12.4 items 1-7.

HOLD respected: nothing sealed was opened or listed; the G14 run below used temporary review, code-check and
registration copies in a scratch folder and the self-tests' own synthetic stand-ins; no RUN-OPEN, no sign file, no
registration of record. No code was changed.

---
## The checker's findings (verbatim)

> **Assessment:** The ordering gates prevent late or post-primary rival fits from being scored, but several failure and reporting paths do not implement the amendment. In particular, the promised all-NOT-RUN result cannot be produced when the manifest misses its deadline.
>
> 1. **MAJOR — fails closed — `flight2_secondaries.py`, `read_open_secondaries`, `write_manifest`.** The primary can read at the scheduled time without a secondary manifest: `read_open_condition` returns `SCHEDULED READ TIME PASSED`. But `write_manifest` then refuses a late write, while `read_open_secondaries` refuses to run without a valid manifest. Section E instead promises that, in this case, *every secondary reads NOT RUN*. No secondary result is produced. Otherwise, `late_refusal`, `_fold_entry`, and `secondary_read_order` prevent a fold finished after the deadline, or a manifest committed after the deadline or primary result, from being scored. A merely present manifest does not open the early read; the normal `write_manifest()` path writes exclusively and commits its path alone.
>
> 2. **MAJOR — fails closed — `flight2_secondaries.py`, `train_local`, `train_rented`, `_claim`, `_finish`.** A claim makes a job single-use, and both routes have a plausible fit invocation: local `--fit` calls `bench_fit.fit_main`; rented `--remote-fit` opens the shipped cache, invokes that fit, and seals predictions. But a failure after `_claim` and before `_finish` leaves `STARTED`, which the manifest calls NOT RUN, not `ERROR <type>`. Examples include local `subprocess.run` failing and rented sealing failing. More specifically, `bench_rent.Refused` subclasses `SystemExit`, so `train_rented`’s `except Exception` does **not** record a refused stage as ERROR. A claimed job cannot be retried. Thus neither “every refusal or failure is recorded” nor the stated rented-failure status holds.
>
> 3. **MAJOR — fails open — `flight2_secondaries.py`, `train_rented`; `bench_rent.py`, `run_stage`/`wait_and_pull`.** Rented DONE requires `st` to have no `error`, a verified flight record, and a sealed prediction file. It does not require `st["exit"] == 0`, the returned `fit-<rival>.json`, or the job log. `wait_and_pull` records a nonzero command exit without itself making it an error. Accordingly the code can accept predictions as DONE without establishing a successful fit or receipt of all three promised return artifacts. The specified pull list limits normal pulls, and `remote_fit` removes its input and plaintext prediction on its normal path; its cleanup is not comprehensive on exceptions.
>
> 4. **MAJOR — fails open — `flight2_secondaries.py`, `rows_out_of_git`, `train_rented`.** The git guard covers only `ROWS`. `FLIGHT2_SCRATCH` is environment-selected without a check that it lies outside the repository; the half-B cache, sealed shipping copy, pulled fit record, and other scratch outputs can consequently be placed under a git-staged tree. The claimed blanket guarantee that no half-B per-row output or parameter reaches git is not enforced by this guard. `_rows_guard` is called in training preflight, manifest writing, and secondary read; `integrity` itself does not call it, contrary to section F.
>
> 5. **MAJOR — fails open — `flight2_secondaries.py`, `score_rival`, `rival_string`.** A `report-only` T still receives `RIGHT`/`WRONG` sign and INSIDE/OUTSIDE band readings; no-clock rivals also receive a `RIGHT`/`WRONG` side reading. Setting `x["scored"] = False` does not undo those verdicts. This affects all five deep rivals’ registered report-only T predictions. The printed rival line also omits the U AUC/log-loss readings and the size, T-band, side, and absorbed-share readings that the JSON computes. Direction uses the paired all-row point estimate, size uses the unrounded band, and the contrast bootstrap explicitly uses 200 learner draws with seed 3. T intervals instead come from `score_flight2.retention_on`/`FB.summarise`; the supplied code does not establish their draw count or seed.
>
> 6. **MAJOR — fails open as a compliance claim — `flight2_secondaries.py`, `read_open_condition`, `condition_selftest`.** The requested statement is **false literally**. `read_open_condition → manifest_valid → p.read_text` reads `out/sealed/flight2-secondary-rivals/MANIFEST.json`. `condition_selftest → _fx_job` writes synthetic `rows/` files, and its production `write_manifest → build_manifest → _fold_entry → verify_prediction` reads them. Those self-test rows are in temporary repositories, **not real half B**, and the condition reads manifest metadata rather than per-row data; the amendment should state that exception instead of claiming *no sealed path*. Neither function branches explicitly on P, uid, or PID; the test calls the unmodified production condition both ways with `{}`. Git checks in that condition inherit `os.environ` through `_git`, however, so environment-independence is not absolute. Its manifest and RUN-OPEN paths are the flight defaults when not in the synthetic fixture.
>
> 7. **MINOR — fails open as documentation — `ROSTER-AMENDMENT.md` sections A, K; `flight2_secondaries.py`, `ROSTER_FILL`.** The supplied code fills all eleven statuses and predictions, with deep T separability report-only. The displayed contrasts use unrounded described differences for bands; `described_check` checks AUC rounding once. I found no second rounding in scoring. But sections A and K still say three rivals are pending and G14 refuses their placeholders, contrary to the filled code and. The supplied records file was not included, so its hash and all source figures cannot be independently re-derived here.
>
> 8. **MINOR — fails closed as to planted failures — `flight2_safeguards.py` section-L functions.** Each of the five tests calls its named top-level production functions, with positive and refusal cases that make a planted no-op detectable. `condition_selftest` likewise calls its four guarded functions. No section-L line guards `score_rival`, `flight_frame`, the scratch-location protection, or the rented DONE criteria above; G14’s planted-failure checks cannot establish those properties.
>
> **Other integrity detail:** `build_manifest` takes pins and configuration from DONE fit records and rejects differing folds; `_fold_entry` verifies each prediction against its fit-time hash, and `integrity` compares it and the pins/configuration to the manifest. This checks *agreement among those records*, not independently that local code hashes were captured before the fit: `train_local` calculates them after the subprocess returns.
>
> CHECKER ASSESSMENT: MAJOR no-manifest NOT RUN result missing; MAJOR failures left STARTED; MAJOR rented DONE lacks fit/exit checks; MAJOR scratch git exposure; MAJOR report-only T graded; MAJOR no-sealed-path claim false

---
## Run by the agent: G14 strict at the repository root

`flight2_roster.roster_ok(reg, <scratch reviews>, committed, sha256, REPO, last_line)`, strict at its default (True at
the root), the repository's files' committed state read from git, the scratch files counted committed:

- On the amendment as committed (no REGISTERED line), with a temporary registration line naming it, a temporary
  unconditional review and a temporary code check: **(False, "2026-11-16-flight2-roster-amendment.md does not carry
  exactly one line 'Roster amendment: REGISTERED'")** (7 s). The G6 prior check and G10's committed-unchanged check
  passed before it.
- On a scratch copy with `Roster amendment: REGISTERED` appended: **(True, "... their self-tests run now: PASS, each
  exercising its guarded production code and failing when a failure is planted in it")** (44 s). Each of the six
  self-tests passes on the ordinary call with every guarded function traced as run, and all 14 planted failures are
  reached and detected: sg1 inflight_authorised (stub called 5 times) and half_b_list (4); sg2 seal_file (1) and
  open_file (2); sg3 run_stage (1) and verify_flight_record (1); sg4 rent.end (4) and verify_flight_record (1);
  record_prediction (1) and verify_prediction (3); condition_selftest read_open_condition (7), late_refusal (6),
  write_manifest (2), secondary_read_order (2). No placeholder is left (`placeholders_left()` is []); `python3
  flight2_roster_fill.py --check`: CURRENT.
- The files the self-tests ran (G14's trace; every one must be pinned below): shared/holdout.py, shared/paths.py,
  bench_rent.py, bench_run.py, flight2_safeguards.py, flight2_secondaries.py, rent.py, roles.py.
- Re-run with this file and reviews/2026-11-16-flight2-roster-amendment-review.md (as committed with it) in place
  of the temporary ones: on the amendment as committed, the same single refusal (no REGISTERED line; 7 s); on the
  REGISTERED scratch copy, (True, ...) again (45 s), so the eight pins below cover every file G14 compares.

---
## Adjudication (agent, against the code)

The checker found nothing that lets a late, unrostered or post-primary secondary be scored, and nothing that ships or
commits half-B data on the default paths; its own assessment line opens by saying the ordering gates hold. Taking each
finding against the code at 655882869:

1. **No secondary result when the manifest misses the read time: REAL, fails closed; a limit and a text correction,
   not a defect.** read_open_secondaries (l.1531-1558) refuses without a valid manifest, and write_manifest refuses
   after the read time (late_refusal, l.917-931), so no `SECONDARY <rival>: NOT RUN` lines are written in that case.
   Nothing is scored, which is the rule; section E's "every secondary reads NOT RUN" is then true only in the sense
   that none is read. The registration of record or RESULT should say so. No code change.
2. **A failure between _claim and _finish leaves STARTED (read NOT RUN, not ERROR): REAL, fails closed; a limit and a
   text correction.** Confirmed: bench_rent.Refused subclasses SystemExit (bench_rent.py l.110), and train_rented
   catches only Exception (l.1189), so a refused stage leaves its record STARTED, which _fold_entry reads as NOT
   RUN. NOT RUN and ERROR are both never scored, and a job running once is the rule ((7b)). Section G's "a
   refused or failed stage is that fold's ERROR <type>" overstates it for a refusal. No code change.
3. **Rented DONE without the exit code or fit record: NOT REAL.** remote_fit (l.1130-1148) seals the predictions only
   when the in-process fit returned 0 and its prediction file exists, and the pod is fresh, so a sealed prediction file
   implies a successful fit; open_file authenticates it (AES-GCM), so a truncated file is an error. The fit record and
   log are not needed to establish DONE. Cleanup on an exception leaves plaintext only on the pod, which 
   destroys and confirms.
4. **FLIGHT2_SCRATCH inside the repository: ALREADY A RECORDED LIMIT (minor items).** SCR2 here is flight2.py's
   own expression (flight2_secondaries.py l.106, flight2.py l.121, PINNED); its default /tmp/flight2 is outside the
   repository, and the workspace's auto-commit stages `studies board docs` honouring .gitignore. The half-B cache's
   location is the primary's, not this amendment's. The text part is real and MINOR: integrity() does not itself call
   _rows_guard (section F says it does); its only caller, read_open_secondaries, calls the guard just before (l.1541).
5. **Report-only T readings carry RIGHT/WRONG and INSIDE/OUTSIDE: REAL, MINOR (presentation).** score_rival
   (l.1371-1429) computes the sign, band and side words for every T and marks a report-only one `scored: false` with
   the label "(report only: not separable at half B's size)", which rival_string prints on the same line. So the
   record and the printed line both say the reading is not scored; what they also carry is a RIGHT/WRONG word that a
   reader could take as a score. A12.4 item 6 keeps every secondary outside the verdict, a suffix and a tier, so
   nothing registered changes. It can be met without a code change by the registration text: "a report-only T's sign,
   band and side words are descriptive and not scored". Also text, MINOR: section B's "every interval is a 95%
   learner-bootstrap percentile interval (200 draws, seed 3)" holds for the contrasts (_learner_ci); the T intervals
   are the scorer's own retention reading (score_flight2.retention_on, FB.summarise), whose draws this check did not
   establish.
6. **, the condition's reads: CONFIRMED IN SUBSTANCE, with the exception stated.** read_open_condition
   (l.896-914) and its helpers read the secondary manifest out/sealed/flight2-secondary-rivals/MANIFEST.json (statuses,
   hashes and pins: aggregates, committed by design, deliberately not masked by flight2_roster.sealed_masks, which
   masks rows/), the RUN-OPEN record out/flight2-integrity/load.json, and git; they read no per-row file, no half-B
   cache and no raw export. They do not branch on P (never read), the uid or the PID. The environment reaches only
   git, through _git, which inherits os.environ: in flight the condition runs in flight2_roster's isolated child with
   a fixed minimal environment; in G14's unisolated self-test call it inherits the caller's (the GIT_* limit recorded
   at and the residual risk of, section J). The paths are flight's defaults; condition_selftest moves
   the module's path globals into temporary repositories (_MOVABLE) and calls the unmodified production function both
   ways with P = {}, which G14's watch confirmed (refusing and holding half-B calls). The amendment's words "read no
   sealed path" should read "read no sealed per-row or half-B data path; the committed secondary manifest is read".
7. **Stale prose in sections A, H and K: REAL, MINOR (text only).** The generated tables, the code (every rival
   ROSTERED, no placeholder) and agree; the paragraph on the rivals "being run on rented CPU", section H's list of pending rivals and section K's "the three pending" describe the state before. G14 is unaffected.
8. **No line guards the scoring or the rented DONE rule: AGREED, a limit already stated** (section C: the scoring code
   has no G14 line kind and is held by this file's pin of flight2_secondaries.py, which G14 re-hashes at every
   run_open and read_open).
9. **Fit code pins taken after the local fit (other detail): REAL, MINOR, fails closed.** train_local hashes the fit
   code after the subprocess returns; the files are committed and frozen, and a change during a fit would make
   the folds' pins differ (ERROR pins) rather than pass.

Not checked here: the records file's figures against their sources (the fill agent's `--check` and described_check
re-derive them; the checker did not receive the records file); a deep fit on a pod or locally (needs spending or a
deep runtime this machine does not have); the scoring frame's wiring (flight_frame), which runs only on half B
(section J).

No finding needs a code change. Findings 1, 2 and 9 fail closed and are recorded as limits (PROCESS 49 rule 4);
findings 4 (text part), 5, 6 and 7 are corrections for the registration text of record (or for the amendment's prose,
which this check does not pin); finding 3 is not real; finding 8 is a stated limit.

Prior (out/ledger/prior-roster-amend-recheck-1116.json): CODE CHECKED .35, NOT CHECKED .65. Outcome: CODE
CHECKED.

## Pins: every safeguard file, guarded file and read-open condition file G14 names, and every file the self-tests ran, as they are now (HEAD; code at 655882869)

sha256 model/flight2_safeguards.py 9c0cadde1984b1863b15e3d9950c0d8f145301d13061c07656e33e261e977f56
sha256 model/flight2_secondaries.py 7efad1fa44f3361cceda09848f012e39a811f4df14f7bc37284b30497166a8f2
sha256 the state-estimator benchmark 4442e2eab76dd70f31bf777a843b1acf3d379266d9ccfc82aeede0a72f391d7a
sha256 model/rent.py 48cf9809ca0e6d55e918801a490db01c9cad021e73f1866387f6744057c2c8aa
sha256 the state-estimator benchmark 47568e3eaeeb7c8eba610f9707bd8f36b8f3bac3a4d50dd5e3005e4213908749
sha256 model/roles.py 50dd7caadb508e898e3a28edeefbf6bd23751a080c87b57c148e7ba4899cf919
sha256 shared/holdout.py 465050b26f20847ec16b5a017d8ad755eb1a793b56178c13f0ee879d1a9da6dc
sha256 shared/paths.py 80f7dfd393ef6275c6d47d49224f3e68dbd3fdd0b7a463b03ee294098542f344

The first four are the files section L names (flight2_secondaries.py is also the read-open condition's file). The last
four are support modules the self-tests import (G14's trace), pinned so G14 can check them; they were not sent to the
checker in full (bench_run.py's CODE_PATHS was), and this amendment does not change them. bench_rent.py and rent.py
were sent as the extracts listed above.

Verdict: CODE CHECKED
