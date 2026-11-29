# Flight 2 read-open amendment: read half B against the run-time pins; close the G8 leak; G5 from an extract (2026-11-17)

Decided by (David, 17 Nov: "Amend, keep the run"), with the scope addition of 17 Nov 19:45 UTC (G5 re-run on a
rented machine from a half-A-only extract). Priors: out/ledger/prior-flight2-readopen-amendment.json and
its addenda out/ledger/prior-flight2-readopen-amendment-g5.json and -g6.json (route (b),
R8), and -review-fixes.json (the review's fixes), each committed alone before the code and self-tests it
predicts. Reviewed under PROCESS 46: [reviews/2026-11-17-flight2-readopen-amendment-review.md](2026-11-17-flight2-readopen-amendment-review.md) (on main),
APPROVED WITH CONDITIONS. Its blocking fixes B1 and B2 and its conditions 1-4 are applied here, B2's text verbatim;
conditions 5 and 6 belong to the code check and the rented-run plan. Drafted on branch `flight2-readopen-amendment`. Nothing sealed was opened or listed: no
file under $FLIGHT2_SCRATCH/algebra0607-B/, out/sealed/flight2-secondary-rivals/ or was read, no RESULT file
was read, and flight2.py --run, --job, --read, --discard, score_flight2.py (any mode), G5, G6 and every rehearsal were
not run. The one exception is the self-test's B1-e, which runs `--target rehearse-A --discard x` with
$FLIGHT2_SCRATCH pointed at an empty temporary folder, to confirm that it refuses. The only half-B artefacts read are the committed integrity records in out/flight2-integrity/ (job names,
seconds, convergence flags, hashes and module lists; no per-row value, no outcome statistic).

**One pinned file changes: `model/flight2.py`** (in PINNED and in G6_FILES). Every other
pinned file, flight2_loader.py included, is at its run-time pin; the self-test checks that. One new file,
`flight2_readopen_selftest.py`, holds the self-test. Nothing imports it and no gate loads it, so it is not pinned.

**Status: DRAFT FOR REVIEW. It is applied only in the order of the last section: after the eleven rivals finish and
their manifest is written, and before anything is read.**

## What happened

`python3 flight2.py --gates` reads RUN-OPEN open and READ-OPEN shut. The shut comes from records_ok: all 220 job
records and load.json list `model/traces/untested_spread.py` under `unpinned_modules`, and
load.json lists it under `loader_unpinned_modules` too. The 221st record checked, structure-equal.json, has no module
list. (Counted on the committed records: 200 records with an `unpinned_modules` field outside the job-*.json names
plus 20 job-*.json records, each exactly `[traces/untested_spread.py]`; load.json both lists exactly that.)

The cause is in G8. Each half-B job process (`flight2.py --target halfB --job <j>`) runs run_open("halfB") before its
job, and so does the loader's subprocess (flight2_loader.load calls flight2.run_open for the real run), and so did the
main process that wrote load.json. G8 (g8_ok) put traces/ on sys.path and imported the pinned
traces/untested_spread_flight2.py, which does `import untested_spread as US` at module level. traces/untested_spread.py
is not in PINNED, so closure() reports it in every process that passed through G8.

The file itself is not unknown code. Its last change is in an earlier commit (6 Nov 2026); its git blob is
an earlier commit; its sha256 is...c76c29c6. Each of the eight committed G8 records
carries that sha256 under `code_sha256["traces/untested_spread.py"]`, and G8's own check (untested_spread_flight2.
record_ok) recomputes it from the file at every call. So every job's run_open, in matching G8, confirmed that the
file it had just imported hashed to at that moment. It was hash-checked by G8. It was never listed in
PINNED, so closure() could not know that.

## Why G5 could not see it

G5's run is `--target rehearse-A`, and run_open("rehearse-A") returned at its first line ("the gates do not apply")
without running any gate. The rehearsal's job processes therefore never imported untested_spread_flight2, their
closure() was empty, and G5's records were clean. The rehearsal exercised every job but did not walk the gate path the
real jobs walk. The fix for future rehearsals is R5 below: the rehearsal walks half B's gate path and compares the
modules it loads with a probe.

## How the run-time code check is identified (R1)

The code check in force when the run started is the one committed in the parent of the commit that recorded the run's
first post-RUN-OPEN record:

- `out/flight2-integrity/load.json` was added exactly once, by **an earlier commit** (17 Nov
  08:17 UTC, "Flight 2 RUN-OPEN record"), which is an ancestor of HEAD. `git log --diff-filter=A` on the path returns
  that commit alone.
- In the tree of an earlier commit^ exactly one non-DRAFT file matches reviews/*-flight2-code-check.md:
  **reviews/2026-11-16-flight2-code-check.md**. The only other code check ever added, reviews/2026-11-07-flight2-code-
  check.md, is not in that tree. does not change the file, and no commit since an earlier commit (16 Nov
  15:44, its last change) has changed it.
- Its text at an earlier commit^ hashes to **39da565c9e8c75fb0d82eeca5b0b22f8cc2dff4887bd4f0aa483ab9327c0aa06** (as git
  show prints it). It carries one `Verdict: CODE CHECKED` and pins all 38 PINNED files (39 lines; the extra one is
  flight2_g6prior.py).
- Cross-check: all 221 records' `code_sha256` and `code_sha256_start` equal those 38 pins exactly, and every PINNED
  file is at its pin today.

The code (`readopen_runtime`) re-derives each of these facts from git at every read: one add of load.json, by that
commit, an ancestor of HEAD; exactly that one code check in the parent's tree; unchanged by the commit; the text hash;
the verdict line; a pin for every PINNED file. The constants name the facts. They are not trusted on their own.

## The new rule

For the real half-B run only (`P["real"]` and target halfB), records_ok:

- **R1.** Takes the run-time pins as above. Any failure to identify them unambiguously refuses.
- **R2.** Requires the code check in force now (pins(), which read_open has already found equal to the files now) to
  equal the run-time pins for **every PINNED file except model/flight2.py**. It then compares
  every job record and load.json (`code_sha256` and `code_sha256_start`) with the **run-time** pins. A record at the
  current pins, at neither set, or a load started at other code refuses.
- **R3.** Accepts an `unpinned_modules` list (job records and load.json) or `loader_unpinned_modules` list (load.json)
  only when it is `[]` or exactly `["model/traces/untested_spread.py"]`. It accepts that one
  entry only when the file is the 6 Nov file. Its sha256 must be the G8 records'..., its git blob on disk and
  at HEAD must be, no commit since an earlier commit may touch it, and it may have no uncommitted change
  (`leak_ok`). leak_ok also requires that no commit in `^..HEAD` touches traces/untested_spread/flight2/
  (review condition 4). The G8 records are unchanged since an earlier commit (10 Nov), so each job's G8 at run time matched
  against the file on disk. That is the argument R3 rests on, and it is now a check. A second module, another module in its place, or the same entry twice refuses.

readopen_runtime refuses a pin dict that lacks any PINNED file, whatever extra keys it carries (`not set(PINNED) <=
set(pinned)`; L7 and the review's non-blocking note). The earlier test raised KeyError there: a crash, not an
opening.

For every other target (the rehearsal, the G6 targets) records_ok is the pre-amendment check, unchanged
(`_records_check` with no allowance). The rehearsal adds R5's module check.

## The leak, fixed for future runs (R4)

g8_ok now runs untested_spread_flight2.record_ok, unchanged, in a child process (`python -I -c G8_CHILD`) and reads
one JSON answer line. The child puts traces/ on its own sys.path and imports the module there. The calling process
imports neither module and its sys.path is not touched. A child that fails to start, exits non-zero, prints no answer
line or a malformed one, or does not answer for exactly the eight mechanisms in order refuses G8. A record it cannot
read answers false.

Why a subprocess, and not the other two options:
- Removing the modules from sys.modules after an in-process import is fragile. untested_spread pulls in yaml and
  whatever its own imports load. Deleting entries from sys.modules does not undo the side effects of loading them, and
  the old code also left traces/ on sys.path for the rest of the job.
- Checking the record without importing would mean copying record_ok's fields (NULLS9, ARMS, the bundle setting, the
  proxies read from flight.yaml, SEEDS, N, the code hashes). That copy could drift from the runner the code check
  reviewed. G8's acceptance would then rest on a second implementation.
- A child runs exactly the reviewed code and leaves nothing in the job. The loader already uses the same pattern:
  load() runs flight2_loader.py in a subprocess.

`-I` keeps PYTHONPATH, PYTHONSTARTUP and the user site out of the child. That stops an environment variable from
choosing which `untested_spread_flight2` is imported. G8's cost per run_open is one interpreter start and a yaml
import (about a second).

## G5 after this amendment (R5, R6, R7; the scope addition)

Half B never leaves this container, and the rivals hold its four cores, so G5 is re-run on a rented machine.

**R6. The extract.** `python3 flight2.py --target rehearse-A --extract`, run here only:
1. It refuses if out/flight2-g5-extract.json exists, or if the rehearsal's `run/` folder exists at all, so load()
   always runs the pinned loader on the raw file at the current code (review B1 item 2). It names run/cache and
   run/integrity in the same refusal, so a hand-placed file cannot ride along and load() cannot return early (L6,
   from the outside code check at an earlier commit).
2. It runs run_open("rehearse-A") (R5's walk; G8 must hold).
3. It builds the structure-only half-A cache if it is missing (`flight2_loader.py --structure --half A`).
4. It calls load(P, None), the same function run() calls. load() runs the pinned flight2_loader.py in rehearse mode on
   the full raw file through its half-drop path (pass 1's half rule, then awk before cut).
5. It runs `extract_check` and writes **out/flight2-g5-extract.json**. That record holds sha256 and bytes for every
   file, learner counts, the loader's sha256 and code_sha256. It holds no learner id.

`extract_check` refuses unless all of these hold:
- The extract folder holds exactly these files and nothing else: run/cache/{rows-main.npz, rows-no10.npz, rows.json,
  load.json, users-main.txt, users-no10.txt, kept-ids.txt} (plus rows-extra.npz when load.json says it was built),
  run/integrity/load.json, run/logs/load.log, and structure/{rows-main.npz, users-main.txt, kept-ids.txt,
  structure.json}.
- Every id in every kept-ids.txt and users-*.txt is half A under reflight_loader.half with algebra0607's salt (the
  loader's own rule, sha256(salt NUL id)[0] even).
- Every rows-*.npz user_id indexes its users list.
- run/integrity/attempts.ndjson is in the file set, and every line of it is a JSON object whose `job` is `"load"`
  (review B1 item 1). Its sha256 and bytes are recorded like every other file.
- The cache's load.json reads `keep` "A", rehearse mode and `poison` null. When rows-extra.npz is listed, its arrays
  have rows-main.npz's row count. structure.json reads `half` "A" (review condition 3).

**Clearing the rehearse root (review B1 item 3).** The exact-file check keeps the whole rehearse root as its scope. A
rehearsal root that has to be cleared, the 17 Nov one before `--extract` and any interrupted rented run before a
restart, is moved whole to `$FLIGHT2_SCRATCH/rehearse-algebra0607-A.set-aside-<utc>`, outside the root, by
`flight2.py --target rehearse-A --set-aside <reason>`. `--discard` is not used for rehearse-A, and main refuses it
there. One line in discard()'s format (target, utc, reason, moved_unread, code_sha256) is appended to
out/flight2-discards.ndjson for each move.

The rule decides each id by itself, so no half-B id list is needed and none is built, read or sent. Only the extract
is copied to the rented machine. The raw file and every half-B path stay here.

On the rented machine, `--verify-extract` checks the following, and `--target rehearse-A --run` now refuses unless
they hold:
- the record is committed;
- it was taken at the code now;
- every file passes extract_check at its recorded sha256.

load() then finds the cache and its integrity record present and returns without reading any raw file. The machine
needs a git checkout of the repository at the amendment's commit, with history, because the gate path reads committed
state.

**R5. The rehearsal walks half B's gate path.** run_open("rehearse-A") calls `_gates(walk=True)`. These are half B's
checks, G1 to G10, the same list run_open("halfB") uses, evaluated in order without gating (spent data: the gates do
not apply). Each outcome is recorded. G14 runs only if every earlier check held (order holds in the walk too).
Otherwise flight2_roster is only imported, as run_open's G14 imports it. G8 must hold, or the rehearsal's run_open
refuses. So every rehearsal job process runs G8's real code path, as every half-B job did.

Each job process records `gate_modules`: the repository modules it gained between `import flight2` and the end of
run_open. Every new job record carries it. `python3 flight2.py --gate-modules`, run here in a fresh process, walks the
same path and writes out/flight2-gate-modules.json (the modules, the walk's outcomes, code_sha256). The rehearsal's
records_ok then requires:
- that probe is committed;
- it was taken at the code now;
- G8 held in its walk;
- every rehearsal job's gate_modules equals its modules.

A rehearsal job that loaded one module fewer (the 17 Nov shape) or one more refuses. score_flight2's G5 path reads
through read_open("rehearse-A"), so a mismatch fails G5.

**What G5 then means, and its limits, stated for the reviewer to accept or refuse:**
- L1. G5 runs the full rehearsal path from the extract: every job, structure equality, the manifest, the scorer, and
  in every job process the walk of half B's gate path with G8's real check. It does **not** run the loader's half-drop
  on the full raw file inside the rented run. That step runs here, once, when the extract is built (at R6 step 4),
  and the 17 Nov G5 (out/flight2-fullpath-rehearsal.json, run_utc 2026-11-17T07:51:52Z, PASS) rehearsed it end to
  end. That G5 ran at flight2_loader.py sha256 146492759180a0c8..., which is the loader's sha256 now and its run-time
  pin. The amendment does not change the loader (checked by the self-test).
- L2. The walk is not run_open("halfB") with every gate open. While G5 is being made, G5 refuses, so the walk never
  runs G14's safeguard code. A real half-B run_open with every gate open also runs roster_ok, which may load
  modules the walk does not. The probe and the rehearsal walk the same path, so their comparison catches a difference
  between machines or a target-dependent branch. It does not catch modules only G14's safeguards load. No future
  half-B job is planned (the run is complete), so this limit bears on the meaning of G5, not on half B's records.
- L3. The loader's own gate path is not walked in the rehearsal. flight2_loader.gate returns before run_open in
  rehearse mode, and the loader is pinned and not edited here. With R4 the real loader's run_open no longer imports
  untested_spread either.
- L4. The data terms. DataShop ds4524's terms are research use and no redistribution. The extract is spent half-A
  per-row data, copied to a machine we rent and destroy. That is a copy we control, not a release. David decided the
  route (19:45 UTC). It still belongs in the rented-run record, under checklist
  item 6, with the extract deleted and the machine's destruction confirmed at the end.

**R7. Which run counts.** The G5 run that counts is the first rented run for which score_flight2.py writes
out/flight2-fullpath-rehearsal.json, whatever it reads. A record reading `FULL-PATH REHEARSAL: FAIL` is G5's result.
It is diagnosed under PROCESS 47 first. G5 runs again only on a decision by David that names the cause, and the
FAIL record is committed and kept beside any later record. A run that ends before that record is written is set
aside and not counted: a crash, a preemption, a lost machine, a time-out, or a stop during scoring after RESULT.json
exists. Its whole rehearsal root is moved outside the root (B1 item 3), a line naming the infrastructure cause is
appended to out/flight2-discards.ndjson, and the run restarts from a fresh copy of the extract, in an empty
rehearsal root, that passes --verify-extract. A stop caused by the code (a traceback from repository code in a job
or scorer log) is not an infrastructure cause. It is diagnosed as a FAIL is. At most two restarts are made without
asking David. Every set-aside line and every record comes back with the run and is committed with it.

(This is the review's B2 text, verbatim. It replaces the draft's "first to finish with every check true".)

## What is not loosened

- Every other check in records_ok stays as strict (`_records_check` is the old body with `want` and `allow`
  parameterised): a record for every job, structure-equal.json present, the load record's file check and its
  rows.json MD5, out/flight2-integrity/ committed unchanged.
- read_open is unchanged. It still calls run_open (every gate, G2 against the new code check and G5 at the current
  pins), then manifest_ok, then pins(), then records_ok(P, pinned), then the roster condition last, and then re-runs
  everything after the condition.
- pins() is unchanged. The new code check must pin every PINNED file equal to the files now.
- The allowance is one module, at one blob, for one run, identified by one commit. A future half-B run (after a
  discard) would add load.json a second time, and R1 would then refuse rather than extend the allowance.
- The rehearsal gets no allowance. untested_spread in a rehearsal record refuses (M7). The rehearsal's read is
  stricter than before (R5).
- run_open("halfB")'s gate order and checks are unchanged. The list moved into `_gates`, which run_open calls. The two
  source-text self-tests in --gate-selftest that read the list now read `_gates`.

## Which registered text it alters

Review condition 1. The registration of record (reviews/2026-11-17-flight2-registration.md) gains an entry amending
these clauses as written below. The entry belongs to the registration, in a commit that descends from the review:

- **s8 G12 (READ-OPEN).** For half B, every job's integrity record and the load's are at the run-time pins: the code
  check committed at an earlier commit^, fixed by R1. They have no unpinned module except
  model/traces/untested_spread.py at its 6 Nov file (R3). Every PINNED file except flight2.py
  is still at its run-time pin (R2).
- **s8 G2.** The code check in force at the read is the new one, which pins flight2.py as amended. The run-time code
  check is fixed by R1. It is the one in force at RUN-OPEN and is what half B's records are read against.
- **s8 G5 and A3.5's G5.** The half-drop runs once, here, when the extract is built (R6). The rented run reads the
  cache and load record built then, and the side-file condition is met by that load record. The 17 Nov G5 at the
  run-time pins stays the full-path rehearsal of the code half B's jobs ran; the new G5 rehearses the read-time code.
  Each rehearsal job walks half B's gate path and is read against the committed probe (R5). R7 says which run counts.
- **A3.5's G6.** A G6 record may carry flight2.py at its run-time pin, as readopen_runtime derives it (R8). Every other
  G6_FILES entry is at the code now.
- flight2.py's docstring says the same, and G8's paragraph says the check runs in a child process (R4). What G8
  accepts is unchanged.

No verdict string, pin list, gate order, record format of the existing records, or scorer rule changes. New job
records gain one field, `gate_modules`. That field is additive, and score_flight2 checks only the fields it needs.

## The cascade it triggers (to cost before applying; PROCESS 49 (3))

1. **A new G2 code check of the complete pinned set at the new flight2.py**, cross-family (PROCESS 48), under PROCESS
   49 (1). Its pass file must match pins()'s glob `*-flight2-code-check.md`, and find_one wants exactly one such file
   (no DRAFT in its name). So on the branch the new check of record replaces the 11-16 file by `git mv` to a new
   `*-flight2-code-check.md` name, written over with the new text. readopen_runtime reads the run-time check from
   ^'s tree, never from the working tree, so R1 keeps working; the self-test checks this (N1).
2. **An independent review of this amendment under PROCESS 46.** It changes what READ-OPEN accepts and what G5 means,
   so a code check does not count. The review is cross-family, and the final text is reviewed as written (46's
   addendum).
3. **G6: no re-run (R8, route (b), David's choice).** flight2.py is in G6_FILES, so without R8 any edit to it would
   shut G6 on all three corpora. David chose (b) over (a). Option (a) was to re-run G6 on three corpora, with a new
   assist17 acceptance replacing. R8 below is the change; L5 is the loosening it makes.
4. **The G5 re-run (R5-R7), after 1-3**: --gate-modules here (committed), --extract here (committed record), then G5
   on the rented machine under its prior, at the frozen pins (PROCESS 49 (1)-(2)). The rented-machine checklist in
   applies.
5. To check: whether G14 (roster_ok) starts running flight2.py code inside a safeguard. If it does, the roster
   amendment's code check must also pin the new flight2.py. Today that check pins 8 files and G14 holds, which
   suggests it does not.

## R8. G6 at flight2.py's run-time pin (route (b); limit L5)

g6_ok's code check (`at_code(fp, G6_FILES)`) now accepts, **for flight2.py only**, either the file's hash now or its
run-time pin (...). The run-time pin is taken from `readopen_runtime`, the same derivation R1 uses for half B
(no second one), applied to the code check in force now (`pins()`). So G6 also refuses unless:
- the run-time code check is identified unambiguously;
- every PINNED file other than flight2.py is still at its run-time pin.

Every other G6_FILES entry must match the code now exactly: score_flight2.py, flight2_floor.py, preflight2.py,
flight2_assist17.py and flight2_e3worlds.py. A record whose flight2.py hash is neither pin refuses. The rest of g6_ok is
unchanged: the version-2 verdict, acceptance of assist17 at its commit (g6_accepted_ok), prior_first. The code
is `at_code`'s optional `also` mapping, three lines in g6_ok, and nothing else.

**L5, the loosening (review condition 2's wording).** G6's three records were run with flight2.py at an earlier commit, not
with the file that will be in force. The diff does change code G6 runs, but only in two ways:
- the additive `gate_modules` field, written after the fit (job_e3, run_job);
- the module measurement around run_open in main's `--job` branch. For a g6 target that run_open still returns at
  once.

No fit input, fit, sealed output or verdict changes. g6_score's current-code check would refuse to re-score the old
job records: it compares `code_sha256` and `code_sha256_start` of each e3null record with `F2.code_hashes()`. R8 does
not need that re-score, because the committed G6 records stand as written. The review's AST comparison of every
top-level definition between and found the functions G6's verdict depends on unchanged:
null_worlds, e3_null_worlds, job_list, outputs, expected, paths, g6_cache, _frame and g6. R8 also applies to a future
G6 record at the new flight2.py hash, which is checked exactly as before.

## Order of application

1. Not before the eleven rivals finish training on half B and their secondary manifest is written and committed.
   Each rival job runs run_open("halfB") in the main checkout, which refuses the moment a pinned file changes there.
   Until then this exists only on its branch.
2. Then, before anything is read: merge the branch, then the code check (cascade 1), the review (2) with its
   blocking findings fixed (including L5's diff reading), and G5 (4). G6 is not re-run (R8).
3. Only then may score_flight2.py --placeholder and --read run. No sealed file is opened before every step above is
   committed.

## Self-tests (`python3 flight2_readopen_selftest.py`; temporary folder only, never out/)

**SELF-TEST: PASS, 62 of 62**, every check as the priors predicted (the four addenda included). They run on copies of the 221 committed
integrity records (with a mock rows.json carrying load.json's MD5), on copies of the G8 records and of a G6 record,
and on generated extracts:
- Real shapes accepted: the half-B records against the run-time pins with flight2.py amended. The pre-amendment rule
  refuses the same records (the shut this fixes).
- M1, M1b: a second unpinned module in a job record, or in load.json's loader list. Each refuses.
- M2, M2b: untested_spread.py at another hash, or touched by a commit since an earlier commit. Each refuses. The 6 Nov file
  holds.
- M3: a PINNED file other than flight2.py (score_flight2.py) re-pinned. Refuses.
- M4, M4b: a record at neither pin set; a record at the current pins only. Each refuses.
- M5-M6b: load.json added twice; two code checks at RUN-OPEN; the run-time code check's text altered; the code check
  changed in the RUN-OPEN commit. Each refuses (git answers injected). The real history is found.
- M7: the rehearsal gets no allowance.
- G1-G2d: rehearsal gate_modules equal to the probe accepted. A record with none, a record one module short, or a
  probe whose G8 refused: each refuses.
- G3, G3b and L1, L1b: G8's child holds on copies of the committed records and refuses a planted bad record, and the
  rehearsal's gate path refuses with it. Run in a fresh child process, G8 and the whole rehearsal walk each hold with
  closure() empty and neither module in sys.modules. **Planted failure:** the pre-amendment in-process import, run the
  same way, shows exactly traces/untested_spread.py in closure().
- E1-E6b: a half-A mock extract accepted. Each of these refuses: a half-B id in users-main.txt; one in kept-ids.txt
  only; a user_id past its list; an extra file; a file changed after the record; a record taken at other code.
- R8: the three real G6 records pass g6_ok with flight2.py amended, and the strict at_code refuses each of them. These
  refuse: flight2.py's run-time pin not derivable (load.json added twice; two code checks), through g6_ok (R8-M2);
  another G6_FILES entry differing (R8-M1); flight2.py at neither pin (R8-M3). A record at flight2.py's current hash is
  accepted (R8-M4).
- Review fixes. These refuse: an attempts.ndjson line whose job is not the load (B1-a); attempts.ndjson missing
  (B1-b); --extract with run/ present (B1-c); --discard for rehearse-A, run against an empty temporary scratch root,
  moving nothing (B1-e); the cache's load.json at keep B, poison not null or mode not rehearse (C3-a to C3-c);
  rows-extra.npz with another row count (C3-d); structure.json at half B (C3-f); a commit since an earlier commit^ touching
  the G8 records, through leak_ok (C4); a partial pin dict with an extra key, which refuses and does not raise KeyError
  (NB, L7). rows-extra.npz at rows-main's row count is accepted (C3-e). set-aside moves the whole root outside itself
  and writes one discard-format line (B1-d).
- Outside check. **D1:** the real build_extract runs end to end on a decoy raw file of made-up ids in the KDD column
  layout. The test points FILE_ID, SCR2 and EXTRACT_FILE at a temporary folder; nothing else is patched. It covers
  run_open's rehearsal walk, the pinned loader in rehearse mode through its half-drop path, the structure-only cache,
  the side file and extract_check. It writes its record, and the extract passes extract_check. **D1b:** none of the
  decoy's half-B ids appears in any extract file. **D2:** a second --extract refuses. **L6:** --extract with only
  run/cache, or only run/integrity, present refuses. **N1:** with the code check renamed, find_one finds exactly the
  new file and readopen_runtime still holds.
- flight2_loader.py, and every PINNED file but flight2.py, at its run-time pin.

One run in between read FAIL on R8-M4. I had edited flight2.py while the test was running, so the hash the test took
at its start no longer matched the file. A clean re-run, with flight2.py's sha256 identical before and after, passes
62 of 62.

Existing self-tests on the final file: `--closure-selftest` PASS (closure empty). `--gate-selftest` was not re-run
in this round: the review requires it from the main checkout (condition 5), where the rivals are training, so the code
checker runs it. At, from this worktree:
153 of 155 true, exit 1. The two false checks are "read-open condition: the registered amendment's condition holds when it holds" and "read-open condition: re-checked, it runs". **Both fail identically on the unamended flight2.py** (a baseline worktree at an earlier commit, run the same way: 152 of 155, those two plus "run-open shut now", which is false there only because RUN-OPEN is open on main and the check predates RUN-OPEN). They exercise flight2_roster.read_open_condition's isolated child on a scratch fixture (Amendment 13), whose code this amendment does not touch. So the amendment changes no result there.

Probed directly with flight2_roster._run_isolated on a decoy function, the isolated child fails ("the isolated
condition process failed") for any root under a working copy. That covers the self-test fixture and this
worktree, whose folder is 0700 and so closed to uid 65534. At the main checkout, run with main's own flight2_roster.py,
the child runs. The probe called reflight_loader.half on a dict and got the expected "did not run to a result" from
its exception, with the files it ran reported. **Effect on read_open on half B:** read_open accepts the condition only
as exactly (True, str), so a child that cannot run refuses. These failures can delay the read, never open it, and only
if the read is run from a root under the working copy. From the main checkout the condition can run.

## What I left for the reviewer

- That `_gates(walk=False)` is run_open's old body, line for line. The G1 file lookups were restructured into
  variables so that the walk can record them.
- That `_records_check` is the old records_ok with only `want` and `clean()` parameterised.
- R7 is the review's B2 text. The rented-run record must name its time-out and its owner before launch
  (review condition 6).
- L1-L4, and L5 (R8's diff reading).
- That the rented machine's checkout is at the amendment's commit with full history, and that GATE_PROBE_FILE and
  EXTRACT_FILE are committed before the rented run.
- That G8's child under `-I` sees the same yaml and site packages as the jobs. It does here; the self-test's L1 shows
  it.
- data/data-sources.json: the extract is a derived file whose generator is now committed (flight2.py --extract). It
  never enters the repository. Whether it needs an entry is the main session's call (this branch registers no env
  var).

## Diff summary

flight2.py: +446 -36 (git diff --numstat against); the review's fixes added 44 lines to the +402 -36 that was reviewed. The parts:
- g8_ok runs its check through `_g8_child` / `G8_CHILD` (R4).
- run_open's body moved into `_gates(walk=False)`, unchanged. `_gates(walk=True)` is the rehearsal's walk;
  run_open("rehearse-A") calls `rehearse_gate_path` (R5).
- records_ok: the half-B branch (`readopen_runtime`, `leak_ok`) and the rehearsal's `gate_modules_ok`.
  `_records_check` is the old body.
- R8: `at_code` gains `also`; g6_ok passes flight2.py's run-time pin from `readopen_runtime`.
- Constants: AMENDED_FILE, RUN_OPEN_RECORD, RUN_OPEN_COMMIT, RUNTIME_CODE_CHECK, RUNTIME_CODE_CHECK_SHA256,
  LEAK_MODULE, LEAK_COMMIT, LEAK_BLOB, LEAK_SHA256, GATE_PROBE_FILE, EXTRACT_FILE and STRUCT_FILES.
- `_repo_modules`, `gate_probe` (--gate-modules), `_extract_files`, `extract_check`, `build_extract` (--extract),
  `verify_extract` (--verify-extract; run() requires it for rehearse-A).
- `gate_modules` written by the four job-record writers and measured in the --job branch.
- The two source-text checks in gate_selftest now read `_gates`. The module docstring gains a READ-OPEN AMENDMENT
  paragraph and a note on G6.

flight2_readopen_selftest.py: new, 406 lines, unpinned.
- Review fixes in flight2.py: `_extract_files` lists attempts.ndjson; extract_check reads attempts.ndjson, the
  cache's load.json, structure.json and the side file's row count; build_extract refuses when run/, run/cache or
  run/integrity exists; `set_aside` and `--set-aside`; main refuses --discard for rehearse-A; leak_ok's G8-record
  history check; readopen_runtime's subset test.

**What I cut, and why:**
- The self-test moved out of flight2.py (−252 lines from the pinned diff). It is test code, not gate code. Nothing
  imports it, so it needs no pin, and the reviewer can read the rule apart from its test.
- extract_check's cross-check of the kept-learner count against load.json's pass 1. R6 needs only the half rule per
  id, the exact file set and the index range; the count cross-check added nothing those do not already establish.
- `_records_check`'s injectable `committed_fn`: the self-test patches flight2's `committed` instead.
- The rehearsal gate path's per-gate summary string.
- Seven self-test checks beyond the priors' list: another module in place of untested_spread; untested_spread listed
  twice; the load started at other code; an unreadable spread record; a probe at other code; a file outside the
  expected extract folders; a half-B id in the structure cache's ids. Each was a variant of a kept check on the same
  code line.

New sha256 of flight2.py: 12497e5725415971c430fe0131251c42f6f1c5286120333842f3d8842f59bebd (run-time pin
302861d646fcbc6d73b411ec8e2d63571b124d1e85b266384eb0dae325bb9641).

## Addendum, 18 Nov 2026: the rehearsal floor worlds in the extract (R6 and L1 as changed)

The first rented G5 read FULL-PATH REHEARSAL: FAIL: R6's extract held none of the 26 rehearsal floor
worlds the scorer reads (flight2_floor.REHEARSE_FLOOR), and the exact file set left the route nowhere to fit them.
David named the cause. The change is reviews/2026-11-18-flight2-g5-floor-fix.md, reviewed in
reviews/2026-11-18-flight2-g5-floor-fix-review.md. As changed, R6 reads:

1. `--extract` refuses if out/flight2-g5-extract.json exists, or if run/, run/cache, run/integrity, floor/ or
   structure/ exists in the rehearse root (a root to be cleared is set aside whole).
2. It runs run_open("rehearse-A") (R5's walk; G8 must hold).
3. It builds the structure-only half-A cache (`flight2_loader.py --structure --half A`).
3a. It fits the 26 rehearsal floor worlds on that cache with the pinned `flight2_floor.py --rehearse-fit`, the
   command the 17 Nov G5 ran before `--run`, and stops on a non-zero exit.
4. It calls load(P, None), as before.
5. It runs extract_check and writes the record, as before.

extract_check's exact file set adds floor/world-<family>-<name>.npz for every flight2_floor.all_worlds() (41 files
with the side file), and each floor world must hold only y, pred, p_true, iters (and p_noforget) at the structure
cache's row count. verify_extract binds them to the record like every other file.

L1 as changed: the rented run does not run the loader's half-drop on the full raw file, and it does not fit the
rehearsal floor worlds; both run here, once, when the extract is built, with the pinned code at the code check's pins.
The rented run reads the floor worlds from the extract, and the scorer still checks each world's y and p_true against
planted on the run cache. R5 and R7 are unchanged; the record stays committed, and the next rented run's
first written record counts.
