# Flight 2 G5, the rented run: record (review condition 6) (2026-11-17)

The read-open amendment's G5 (R5-R7) run once on one rented machine from the half-A extract built and checked
here. This file is written and committed BEFORE launch (conditions, custody, the machine plan and the decision rules,
RENTED-COMPUTE-LESSONS checklist items 3, 9 and 10); the section "What happened" is appended after the run, with the
G5 record committed beside it (out/flight2-fullpath-rehearsal.json). Prior: out/ledger/prior-flight2-g5-rented.json,
committed alone before launch.

Sources: decisions -; the amendment reviews/2026-11-17-flight2-readopen-amendment.md (R5-R7, L1-L11); the
review [reviews/2026-11-17-flight2-readopen-amendment-review.md](2026-11-17-flight2-readopen-amendment-review.md) (condition 6, B2's R7 text); the code check of
record reviews/2026-11-17-flight2-code-check.md and its outside check
[reviews/2026-11-17-flight2-readopen-xfam-check-2.md](2026-11-17-flight2-readopen-xfam-check-2.md) (on main: the conduct limits);
[SETUP.md](../SETUP.md) section 4.

## Preconditions (each checked before launch)

Checked from the clone (a `git clone --shared` outside the working copy, sparse without,
`chmod -R a+rX`); the main checkout was not touched.

1. **Branch head descends from the review, the code check and condition 1's entry.** `git merge-base --is-ancestor`:
   (review), (code check of record) and (Amendment 14, the registration entry) are
   ancestors of the launch commit. `--gate-selftest` at an earlier commit: **PASS, 156 of 156 true** (604 s, exit 0; its
   remaining reason "G5: pinned files changed since the full-path rehearsal (re-run it)"). No pinned file changed
   after an earlier commit (the commits since carry records only).
2. **pins() returns ok** at the head, from the clone: "pinned files match the code check" (38 PINNED).
3. **The probe and the extract record are built here, checked and committed on the branch, never on main.**
   - The 17 Nov rehearsal root was moved whole, unread, by `--target rehearse-A --set-aside`.
   - `--gate-modules`: out/flight2-gate-modules.json, G8 true in its walk, 1 module, python 3.13.18,
     sha256 f8d23b07db10793c1fa10c1902f96902cb1d02c584857e91211e8cfdde6ff504.
   - score_flight2.py --selftest at the current code: SCORE SELF-TESTS: PASS, every part PASS, 6469 s.
     rehearse() requires this record at the current code (`score_selftests_at_current_code`) and its inputs are
     spent data in this container, so it ran here (coordinator decision (a)).
   - `--extract`: out/flight2-g5-extract.json, 15 files, 597,482,704 bytes, half A only (647 learners
     in kept-ids.txt), sha256 8dd7fe220b9f5c5b3b2d61666ff7c78818e4edcf444b5693dbbb1b97e2bf71d3.
     `--verify-extract` here after the commit: "EXTRACT: verified - extract: 15 files, half A only (647 learners),
     at the recorded hashes".
   - Prior out/ledger/prior-flight2-g5-rented.json committed alone.
4. **The machine's checkout is at a commit holding (3)**: the branch head at launch (this file's commit), shipped as a
   git bundle; the pipeline there checks HEAD equals it. On the machine `--gate-modules` is never run;
   `--verify-extract` runs first, then `--target rehearse-A --run --workers 30`, then `score_flight2.py --rehearse`.

## Custody of the extract (code check call 2, finding 1; review condition 6, L4)

- The extract is spent half-A per-row data (DataShop ds4524 terms, `kddcup2010-algebra0607`: research use, no
  redistribution). It is built here only, by `flight2.py --target rehearse-A --extract` (the pinned loader in rehearse
  mode through its half-drop path), and its record out/flight2-g5-extract.json is written only by that command and
  committed unedited. The gate probe out/flight2-gate-modules.json is written only by `--gate-modules` (here) and
  committed unedited. Neither command is run on the rented machine.
- Nobody edits any extract file from `--extract` until its deletion. The driver reads each file and sends its bytes;
  it opens nothing for writing. `--verify-extract` runs here before shipping, and the machine's own listing (size and
  sha256 of every file) is compared with the record after shipping; `--verify-extract` runs again there first.
- Half B never leaves this container: only the files the extract record lists are sent (the raw algebra 2006-07 file,
  every $FLIGHT2_SCRATCH/algebra0607-B path, out/sealed/ and stay here; the machine's checkout leaves out
  as this clone does). Nothing that reads half B runs there: `KDD_ALGEBRA0607` is unset on the machine, and
  the rehearsal's load() returns on the extract's cache without reading any raw file.
- The extract is never committed or pushed to any git remote. The machine gets the code as a git bundle of the branch
  (full history; streamed from this clone, never written here) and holds no repository token. Only the G5 record
  comes back (the scorer writes no other file in the repository on this path; the machine's `git status` is checked).
- At the end the extract is deleted on the machine (and the machine destroyed, confirmed by RunPod's own list through
  rent.end) and here ($FLIGHT2_SCRATCH/rehearse-algebra0607-A), and both deletions are recorded below.

## The machine (checklist item 3; recorded per run below)

- Provider RunPod, secure cloud, CPU pod flavour **cpu3g-32-128** (32 vCPU, 128 GB; $1.28/h listed, create ceiling
  $1.60/h), container disk 40 GB, image python:3.12-slim for bench_rent's signed, sealed file server (PID 1) and git
  from apt. Jobs run as uid 10000, never root, with no repository token and no RunPod key.
- Python for the run: 3.13.18 (uv, as here), venv with numpy 2.4.6, scipy 1.17.1 (requirements.txt pins), pandas
  3.0.5, scikit-learn 1.9.1, pyyaml 6.0.3 (this container's versions).
- Recorded for the run below: pod id, data centre and host, CPU model and `nproc`, git and Python versions, start and
  end times, cost.
- Size from the measured G5: the 17 Nov G5 took about 5 h on 4 local cores (146 jobs, 13.4 job core-hours, the scorer
  1555 s); a rented vCPU is about 1.8x slower, so about 1 h of jobs on 30 workers plus about 0.8 h of scoring and
  0.4 h of setup. Memory 4 GB a vCPU against job peaks of 1-2 GB.
- Env on the machine: FLIGHT2_SCRATCH under the pod's work folder, KDD_ALGEBRA0607 unset, OMP/BLAS threads 1,
  GIT_OPTIONAL_LOCKS=0 (30 processes read one checkout; it stops git taking the index lock for refreshes and changes no
  answer).

## Deadline and owner (checklist item 9)

- The machine ends itself: its server's deadline (launch + 5 h) calls RunPod's podTerminate with the pod-scoped key,
  retried, then exits; a `kill -TERM 1` 300 s later is a second path (bench_rent.runpod_start_cmd's design).
- Owner here: `g5rent/owner.sh`, a tracked background task restarted at each 2-hour limit, reads the state file every
  2 minutes and ends the pod through rent.end once it is 5 minutes past its deadline. The driver ends it through
  rent.end at the end of the run. rent.end writes `destroy` only once RunPod's own list no longer shows the pod;
  `rent.py machines` is run after to confirm.
- Every long step here (shipping, the run) has a tracked watcher, restarted at its limit (CLAUDE.md).

## Decision rules, written before launch (checklist item 10; R7 as the review's B2 text)

R7, verbatim: "The G5 run that counts is the first rented run for which score_flight2.py writes
out/flight2-fullpath-rehearsal.json, whatever it reads. A record reading `FULL-PATH REHEARSAL: FAIL` is G5's result.
It is diagnosed under PROCESS 47 first. G5 runs again only on a decision by David that names the cause, and the FAIL
record is committed and kept beside any later record. A run that ends before that record is written is set aside and
not counted: a crash, a preemption, a lost machine, a time-out, or a stop during scoring after RESULT.json exists. Its
whole rehearsal root is moved outside the root (B1 item 3), a line naming the infrastructure cause is appended to
out/flight2-discards.ndjson, and the run restarts from a fresh copy of the extract, in an empty rehearsal root, that
passes --verify-extract. A stop caused by the code (a traceback from repository code in a job or scorer log) is not an
infrastructure cause. It is diagnosed as a FAIL is. At most two restarts are made without asking David. Every
set-aside line and every record comes back with the run and is committed with it."

How it is applied here (facts, code check call 2 finding 2):
- The first G5 record written on the machine counts, PASS or FAIL. It is pulled and committed on the branch before
  anything else is done (before any restart, any further run, any other commit about the run).
- A FAIL is not re-run. It is diagnosed (PROCESS 47) and reported; a further G5 needs David's decision naming the cause.
- A stop before the record exists (the pod lost or preempted, the transport lost, the self-enforced deadline reached,
  a stop during scoring after RESULT.json exists) with no traceback from repository code is set aside on the machine
  by `flight2.py --target rehearse-A --set-aside "<infrastructure cause>"` (the line comes back and is committed), and
  the run restarts from a fresh copy of the extract that passes --verify-extract. A
  restart is made on the same machine where it still runs; a new machine only after the old one is confirmed gone.
  **David's standing rule (relayed 18 Nov): a stop caused by the infrastructure (a pod or container
  restart) before the record exists is set aside and restarted without a limit; the two-restart cap is lifted.**
  Everything else in R7 stands.
- A stop with a traceback from repository code in a job or scorer log counts as a FAIL and is diagnosed as one.
- A `verify-extract` refusal on the machine stops the pipeline before `--run` (no job starts); it is reported, never
  routed around.
- Time-out: the machine ends itself at its deadline; a run not finished by then is a stop before the record
  (time-out), handled as above.
- Who may stop it: only this agent (the driver in this container) or the main session, by ending the pod through
  rent.end; the jobs are never killed one by one.
- The run that counted is named in "What happened" below.

## Spend

Cap $25 in all for G5: rent.py's sub-budget `flight2-g5` is set to $25 on the ledger before the launch, so
rent.check_budget refuses any launch that would pass it. One machine. Every create and destroy line is written by
rent.py's own functions (ledger_create_or_end, end); compute-spend.ndjson is never edited by hand.

## What happened (appended after the run, 18 Nov 2026)

**The run that counts: the first rented run, on pod q7ej91ezjgefqi. Its record reads `FULL-PATH REHEARSAL: FAIL`**
(out/flight2-fullpath-rehearsal.json, run_utc 2026-11-18T10:00:17Z, committed unedited in an earlier commit before anything
else). Under R7 it is G5's result. G5 is not re-run without David's decision naming the cause.

Launches (every line on the ledger through rent.py's functions). Two pods in EU-RO-1 (host 4617hl1qlkdf) and three
placed in US-CA-2 (excluded) never started and were ended at once, each confirmed gone from RunPod's list. The sixth
pod, with the data centre asked for (US-GA-2), started in 16 s. One pod ran at any time.

The machine (checklist item 3): RunPod secure CPU pod **cpu3g-32-128**, US-GA-2, host e52nfs95k8cb, **AMD EPYC 9354
32-Core Processor**, kernel 6.8.0-138-generic, git 2.47.3, server Python 3.12.16 (image python:3.12-slim), job Python
3.13.18 (uv) with numpy 2.4.6, scipy 1.17.1, pandas 3.0.5, scikit-learn 1.9.1, pyyaml 6.0.3. $1.28 an hour.
Created 09:10:34Z; destroyed 10:04:44Z, confirmed absent from RunPod's list by rent.end and `rent.py machines`
(0 pods, no flags). Deadline 14:10:33Z, self-enforced; not reached.

Sequence on the machine:
- The bundle arrived at its sha256 (314,889,168 bytes, 86 s). The checkout was at an earlier commit, with full history
  (6795 commits) and a clean `git status`.
- The extract arrived, and the machine's listing matched the record (15 files, 39 s).
- `--verify-extract` (09:14:15Z): "EXTRACT: verified - extract: 15 files, half A only (647 learners), at the
  recorded hashes".
- `--target rehearse-A --run --workers 30`: exit 0 after 2738 s. 220 jobs started and 220 finished; structure
  equality True, h3 dropped 0; "run complete in 2717 s".
- `score_flight2.py --rehearse`: exit 1 after 24 s. It wrote the FAIL record. No traceback in any job or scorer log.
- `git status` afterwards showed only the G5 record changed.

The record:
- gate: "spent half A (rehearsal): the gates do not apply; half B's gate path walked, G8 holds;
  MANIFEST.json (263 files) unchanged; rehearsal: jobs checked against the current code; every job's record and the
  load's present, run at the pinned code; every job's gate path loaded half B's walk's modules (1); roster read-open
  condition: none registered yet (vacuous for this target ...)". So the read-open path held, including R5's probe
  comparison.
- integrity_fails: 26 entries, `floor world <family>:<name> missing`, for every world of flight2_floor.all_worlds().
  harness_reached false, e3_reached false; valid_e3_run null; spread_status null.
- score self-tests PASS at the current code; unpinned_modules []; side file built true.

**Diagnosis (PROCESS 47, first reading; for David).** The cause is in the route, not the infrastructure:
- score_flight2's records-only integrity check reads the rehearsal floor worlds from
  `$FLIGHT2_SCRATCH/rehearse-algebra0607-A/floor`. That is flight2_floor.REHEARSE_FLOOR, written by
  `flight2_floor.py --rehearse-fit`, a G5 step before `--run`. The 17 Nov root held it (floor/, 358 MB).
- R6's extract file set lists no floor/ files. extract_check requires the rehearse root to hold exactly that set, and
  run() calls verify_extract before the jobs. So on this route the floor fit cannot run before `--run` without
  `--run` refusing, and nothing in the route runs it after.
- The amendment, the review, the code check and this agent's plan all missed the step.
- Fixing it changes registered code or the route (the floor worlds built here and carried in the extract, or a
  floor-fit step the verification allows). Neither is chosen here.

Deletion (L4):
- On the pod: `rm -rf` of the scratch and the bundle at 10:04Z, before the destroy. A `find` for *.npz, kept-ids.txt
  and users-main.txt outside the venv found none.
- Here: $FLIGHT2_SCRATCH/rehearse-algebra0607-A (the 15 extract files) deleted at 10:05Z. The 17 Nov root stays
  where --set-aside moved it, unread.

Spend: the ledger charges each create a whole billed hour, so the sub-budget reads $7.68 of $25 (six pods at $1.28).
RunPod bills by the second, so the actual cost is about $1.2: about 54 minutes on the running pod, and seconds on
each pod that never started.
