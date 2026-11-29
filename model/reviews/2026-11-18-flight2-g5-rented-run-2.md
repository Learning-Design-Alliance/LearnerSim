# Flight 2 G5, the second rented run: record (2026-11-18)

The read-open amendment's G5 (R5-R7, R6 as changed by the floor fix) run once more on one rented machine, as
allows, after the first rented run's FAIL (the 26 rehearsal floor worlds missing from the extract).
This file is written and committed BEFORE launch; "What happened" is appended after the run, with the G5 record
committed beside it. Everything in reviews/2026-11-17-flight2-g5-rented-run.md (the first run's record) stands for this
run except where this file says otherwise: custody of the extract, the machine plan, the deadline, the decision
rules. Prior: out/ledger/prior-flight2-g5-rented-2.json, committed alone before launch.

## What changed since the first run

- The fix: reviews/2026-11-18-flight2-g5-floor-fix.md (flight2.py only; the extract carries the 26 rehearsal floor
  worlds, fitted here by the pinned `flight2_floor.py --rehearse-fit` on the extract's own structure cache).
- PROCESS 46: independent review reviews/2026-11-18-flight2-g5-floor-fix-review.md (google/gemini-4-argon, REVIEW:
  APPROVED WITH CONDITIONS, both applied); cross-family code check
  reviews/2026-11-18-flight2-g5-floor-fix-code-check.md (openai/gpt-6-sol, VERDICT: CODE CHECKED, one minor finding
  applied in an earlier commit and confirmed); the code check of record [reviews/2026-11-18-flight2-code-check.md](2026-11-18-flight2-code-check.md).
- The owner loop: the first run's loop sourced its env file after setting its own path variable, and the env file
  unsets it, so it read /state.json and never saw the pod. The loop for this run (scratch g5fix/owner.sh) sources the
  env file first, then sets its paths, and logs the pod id and minutes left on every pass; it is started before the
  launch and checked to log "live <pod> ..." once the pod exists.

## Preconditions (each checked before launch; filled in below)

Checked from the clone (a local clone of the branch; the main checkout was not touched).

1. **Branch descent.** The review, the code check of record and the fix
   are ancestors of the launch commit. `--gate-selftest` at an earlier commit: PASS, 156 of 156.
2. **pins** at the head: "pinned files match the code check" (38 PINNED; flight2.py...).
3. **Built here at the current code and committed on the branch only:**
   - `--gate-modules`: G8 true in its walk, modules [flight2_roster.py], unchanged from the first run.
   - the first run's extract record moved aside unedited;
   - `--extract`: a first build was stopped at 16:08Z by this session's tracked-task limit during the floor fit
     (infrastructure), set aside and deleted unread (line); the rebuild from an empty root
: 41 files (the 15 of the first run plus 26 floor worlds), 972,258,101 bytes, half A only (647
     learners), record sha256 758ecb3b636a9b7dc283eddd6b269274d00ba81da7da53886a711fb38cae7687, 7354 s. The
     structure cache's md5 (...) equals the first run's. `--verify-extract` here after the commit: "EXTRACT:
     verified - extract: 41 files, half A only (647 learners), at the recorded hashes".
   - score_flight2.py --selftest at the current code: SCORE SELF-TESTS: PASS, code_sha256 equal to the current pins, 8626 s (run beside the floor fit once two local cores were free).
   - Prior out/ledger/prior-flight2-g5-rented-2.json, committed alone before launch.
4. **On the machine**, as for the first run: the checkout at the launch commit (this file's commit) as a git bundle;
   `--verify-extract`, then `--target rehearse-A --run --workers 30`, then `score_flight2.py --rehearse`; no
   `--gate-modules`. Machine cpu3g-32-128, deadline launch + 5 h, the extract deleted there and here at the end, the
   pod destroyed and confirmed through rent.end and `rent.py machines`.

## Decision rules

R7 and the first run's application of it stand (reviews/2026-11-17-flight2-g5-rented-run.md), with: this run's
first written record counts, PASS or FAIL, and is committed before anything else; an infrastructure stop before the
record is set aside and re-run (no limit); a code-caused stop is a FAIL. Budget: the flight2-g5 sub-budget,
$25, $7.68 committed by the first run (whole-hour ledger accounting); this launch is checked against the remainder.

## What happened (appended after the run, 19 Nov)

**G5 verdict, verbatim: `FULL-PATH REHEARSAL: PASS`** (out/flight2-fullpath-rehearsal.json, run_utc
2026-11-19T00:13:37Z, sha256 64bb3c2e2a44f7fd..., committed unedited in an earlier commit before anything else). It is this
run's first written record, so it is G5's result (R7 with). integrity_fails [] (the 26 floor worlds read and
checked against planted()), harness and E3 reached, valid_e3_run true, spread computed, T-G/T-E/T-P read, all 20
strings well formed, unpinned_modules [], side file built in the extract's load, score self-tests PASS at the current
code; gate "spent half A (rehearsal): ... half B's gate path walked, G8 holds; MANIFEST.json (263 files)
unchanged; ... every job's gate path loaded half B's walk's modules (1)". The first run's FAIL record is kept beside it,
unchanged, as out/flight2-fullpath-rehearsal-run1-FAIL.json (from an earlier commit).

**The machine (a change from the plan, recorded).** cpu3g-32-128 and cpu3c-32-64 were out of stock at RunPod from 20:00Z
(SUPPLY_CONSTRAINT on every try). The launch cycled the three 16-vCPU-or-larger classes; five pods were created and ended
at once because they never started or were placed in an excluded data centre (EU-RO-1, US-CA-2): h4n24j3vwy3mhh,
oehbd67egqbhnj, 13dv0y4x0nl40b, 2cybh1r9yplqq1, s4tm4v9vdzxhy3, each with a destroy line confirmed against RunPod's list.
The run went on **uf4sithxz0q4p8, cpu3g-16-64** (16 vCPU effective, 64 GB; $0.64/h), data centre EU-CZ-1, host
vgo3kozfa8jr, CPU AMD EPYC 9654, created 20:39:10Z, destroyed 00:16:11Z (confirmed: not in RunPod's list; `rent.py
machines`: runpod 0 pods, flags none). Workers 14 instead of 30, sized to the class; the worker count is a run setting and
changes no pinned file or what PASS means. Python 3.13.18 with numpy 2.4.6, scipy 1.17.1, pandas 3.0.5, scikit-learn
1.9.1, pyyaml 6.0.3. Only one pod existed at any time; the deadline (01:39Z) was not reached.

**On the machine.** The bundle (315,500,859 bytes) and the extract (41 files) arrived at their hashes; the checkout was
at an earlier commit with a clean status; `--verify-extract`: "EXTRACT: verified - extract: 41 files, half A only (647 learners),
at the recorded hashes"; `--run --workers 14`: 220 of 220 jobs in 4757 s, no traceback; `score_flight2.py --rehearse`:
exit 0 after 7284 s, no traceback; the checkout's `git status` afterwards showed only the record. The scorer spent its
first hour mostly in path-limited `git log` calls (prior_first checks), slow on a fresh clone with no commit-graph; at
23:50Z `git commit-graph write --reachable --changed-paths` was run in the pod's checkout (git's own index of history; no
tracked file, commit or answer changes), after which it finished in about 25 minutes. A later rented run should write
the commit-graph right after the clone.

**Owner loop.** g5fix/owner.sh sourced its env file before setting its paths and logged "live uf4sithxz0q4p8 <n> min
left" every two minutes from 20:39Z until the destroy; it was restarted at each 2-hour limit.

**Here.** Before launch, a first `--extract` was stopped by this session's tracked-task limit during the floor fit
(infrastructure): set aside and the partial root deleted unread; the rebuild is the extract that ran.

**Custody and cleanup.** The extract was deleted on the pod before the destroy (`find` for npz and id lists there:
none) and here ($FLIGHT2_SCRATCH/rehearse-algebra0607-A removed). Only the record came back.

**Spend.** The flight2-g5 sub-budget reads $14.72 of $25 committed (the ledger charges whole hours per create: the
first run $7.68, this run $7.04 over six creates). RunPod bills by the second: about $2.3 for the pod that ran (3.6 h
at $0.64/h) plus a few cents for the five that never started.
