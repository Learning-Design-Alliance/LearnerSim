# Flight 2: four fixes to the final pins (15 Nov 2026)

Status: code committed with self-tests (round 1; round 2). chose option B: the read-open hook is added (section below) and the G6 version-2 re-runs follow it. Hold stands: half B
sealed, no RUN-OPEN, no G1 line, no S-H1 sign file, no scoring. G5 not started.

What this answers: the final-pins cross-family code check and its re-check (reviews/2026-11-14-flight2-final-pins-xfam-
check.md, -recheck.md), both NOT CHECKED on four items, which -(3) requires fixed before RUN-OPEN.

## The four fixes

1. **[BLOCKING] G14 opened on constant safeguard self-tests** (flight2_roster.py; flight2.py --gate-selftest).
   Before: G14 called each safeguard's self-test and opened when it returned `pass: True` with the required check names
   true; flight2.py's own gate self-test built constant-returning safeguards and required G14 to open on them.
   Now: each safeguard line of the roster amendment also names the production function(s) it guards,
   `safeguard <k>: <code path> <function> <guarded path>:<guarded function> [...]` (likewise). G14 then
   requires, besides everything it required before: (a) EXERCISED: on the ordinary call every guarded function ran
   (G14's profiler records each function that runs, by file and name); (b) DETECTED: for each guarded function in turn
   G14 plants a failure (replaces it with a stub that does nothing and returns None, in the self-test's module or in a
   fresh copy of the guarded module put in sys.modules under its file name for that call only), calls the self-test
   again, and requires that the stub was reached and that the self-test then reports failure. The guarded files must be
   committed and pinned by the roster code check; guarded modules are loaded fresh from their files for every call, so
   the code that runs is the code pinned. A self-test reaching the guarded code by another import path is not planted,
   still passes, and refuses (fails closed).
   What a G14 pass now means (PROCESS 46): every named safeguard's self-test runs the production code it names and
   fails when that code is disabled. Whether the named code is the code flight actually uses stays the roster
   amendment's review and code check's to judge, as before.
2. **[MAJOR] recovery provenance** (score_flight2.recovery_ranges; flight2_a12_recovery.py; flight2.NEW_FILES).
   Before: a recovery job record counted when estimator.py and preflight2.py were unchanged. Now: when every file the
   numbers depend on is unchanged: the E3 path, the recovery machinery and simulator (estimator_recovery.py,
   e3_trial4.py, e3_dfix3.py, world.py) and the runner flight2_a12_recovery.py itself (RECOVERY_CODE, written out in the
   scorer, not read from the runner). The runner now hashes itself, and is pinned in flight2.NEW_FILES (so G2 covers
   it). Consequence: the committed records (written before the runner hashed itself) no longer count, so the disclosure
   reads numbers labelled "(registered E3, before Amendment 12)" until the eight plain-world recovery jobs are
   re-run at the final pins (about 40 core-minutes).
3. **[MAJOR] the sealed-file door rested on one flag** (score_flight2._sealed, score).
   Before: `_sealed()` opened any name once `score()` had set `_OPEN["ok"]`. Now every call requires, each checked then:
   the flag with the sha256 of the manifest read_open checked (taken straight after read_open held); the RUN-OPEN
   record integrity/load.json (the first record flight2.run writes after run_open held) present, and on the real run
   committed unchanged; the manifest unchanged since read_open and, on the real run, committed unchanged; and the file
   inside the sealed folder, listed in that manifest and re-hashing to its listed sha256.
4. **[MINOR] G7's direct PASS was a prefix test** (flight2.g7_ok). Now `g7_pass_ok` requires the verdict to be exactly
   `Retention floor: PASS at <commit>` (G7_PASS_FORM, the string flight2_floor --rehearse-bank writes, matched whole).

Nothing else in what a gate's pass means was changed.

## Self-tests (each fails on the old code and passes on the new)

Each fix's new self-test was run twice: on the new code, and with the HEAD (pre-fix) function or file swapped in
(scratch scripts /old_vs_new.py and, for the recovery block of --selftest-e3v2 alone,/rec_block.py; nothing tracked written). The refusal reasons of every G14 case were logged and
read, so no refusal passes for an unrelated reason (one G7 case did at first: re-writing one record file made later
versions fail the prior-first rule, not the verdict test; fixed with one file per case and a positive control after).

| fix | self-test | new code | old code |
|---|---|---|---|
| 1 G14 | flight2.py --gate-selftest (a12_gate_selftest, G14 block: 35 checks, real fixture safeguards guarding fixture production code; constant, ignore-the-guard, constant-pass, unexercised-guard, unpinned/changed guarded file cases) | PASS | FAIL (7 checks: the old gate cannot open a real safeguard named on the new line) |
| 1 G14, the finding itself | five constant safeguards (pass True, every required check True, no production code run) | refused: "never ran the production code it guards" | OPENS |
| 2 recovery | score_flight2.py --selftest-e3v2 (recovery block: a record without the runner's sha256, with a different runner, with a different world.py) | PASS (the block's 9 checks) | FAIL (3 checks: all three fell through as current-code) |
| 3 _sealed | score_flight2.py --selftest-sealed (new; 15 checks) | PASS | FAIL (9 checks: the flag alone opened every case) |
| 4 G7 | a12_gate_selftest, G7 PASS block (5 checks, one file per case) | PASS | FAIL (3 checks: trailing text, no commit, PASSED) |

flight2.py --gate-selftest on the new code: PASS, 123 checks (scratch /gate-selftest-final.json).

## Round 2: the fresh code check's findings and the answers (15 Nov)

The fresh cross-family code check (reviews/2026-11-15-flight2-xfam-check.md, openai/gpt-6-sol, whole files, no
conclusions given) read NOT CHECKED on two BLOCKING items, both new as BLOCKING; the independent review
(reviews/2026-11-15-flight2-review.md, google/gemini-4-argon) read REVIEW: NO BLOCKING (one MINOR: say plainly to
roster authors that guarded modules are imported by file name; the docstring says so). Answers:

- **BLOCKING: a sealed file could open after a gate stops holding.** `_sealed()` now re-runs `flight2.read_open(target)`
  at EVERY call (condition (0) in its docstring) besides the four independent checks, and RunSrc.extra() does the same.
  Self-test: read_open made to stop holding mid-reading refuses the next sealed file; holding again opens
  (--selftest-sealed, 17 checks). Cost: one full read_open per sealed file opened (the manifest re-hashed each time);
  the scorer's run time grows accordingly, once, at the reading and in G5.
- **BLOCKING: G14 could run a stale imported copy of a pinned helper.** For each safeguard call `_call` now takes every
  module loaded from a .py file under the repository out of sys.modules (restored after the call) and points
  sys.pycache_prefix at a fresh empty folder, so every import during the call compiles the bytes on disk, the bytes
  the roster code check's sha256 lines are compared with. Self-tests (flight2.py --gate-selftest): a helper whose old
  copy sits in sys.modules while its pinned file now fails is refused, and the old copy is put back afterwards; a
  helper whose stale bytecode cache (same size and mtime) Python would accept is refused (with a precondition check
  that the cache exists). Both opened on the round-1 gate.
- **MAJOR: flight2_g6prior.py's self-test fixture still wrote two-token safeguard lines**, which the new G14 refuses
  before reaching the helper-pinning cases. Fixed: its fixture safeguards guard `code/prod.py:guard`; G6PRIOR_SHA256 in
  flight2_roster.py re-pinned; G6 PRIOR CHECK SELF-TEST: PASS (out/flight2-g6prior-selftest.json). check() unchanged.
- **MAJOR: diag/g6_slopes_offset.py, which selftest_e3v2's world-reference check executes, is not in PINNED.** Not
  changed here: pinning it adds a file to G2 and G5, outside four fixes (the brief's limit). Referred to the
  roster-amendment pass, which edits flight2.NEW_FILES anyway (one line).

flight2.py --gate-selftest after round 2: PASS, 128 checks (40 in the G14 block). Against round 1's code (its function swapped in; scratch /stale_cmp.py, ovn-2.json): round 1's `_call` fails exactly the two stale-code checks (both open); round 1's `_sealed` fails exactly the read-open-stops-holding check.

**Re-check (the one allowed; reviews/2026-11-15-flight2-xfam-recheck.md):** both BLOCKING items resolved, no new
blocking problem, the g6prior fixture MAJOR resolved; verdict still "NOT CHECKED: unpinned world-reference self-test"
on the one item left by design (diag/g6_slopes_offset.py not in PINNED), which the checker lists in its verdict line
although it graded it MAJOR. Code check: NOT CHECKED (diag/g6_slopes_offset.py unpinned). Spend: LLM $0.53 (check
$0.32, review $0.05, re-check $0.16).

## Separability from the roster amendment (checked before any G6 re-run, as the brief asks)

**The four fixes are separable; the G6 version-2 re-runs are not, so they were not started.**

- The fixes do not depend on the roster amendment or the benchmark table. G14's planted-failure rule is generic: the
  roster amendment only has to name, per safeguard, its self-test and the production function(s) it guards, on the
  line format flight2_roster.py now defines. flight2_roster.py is outside G6_FILES, so a later change to it voids G2
  and G5, never a G6 record. flight2.py's gate self-test exercises G14 on fixture safeguards and needs no change when
  the real safeguards are named.
- **But the roster amendment's own code, as Amendment 12 revision 2's A12.4 registers it, lands in G6_FILES.** A12.4
  requires the roster amendment to carry "the code for items 1-4 and the training jobs":
  - item 2, "a secondary section in flight 2's write-once manifest ... written when the secondaries finish, before any
    outcome of half B is read for any purpose": the write-once manifest is out/sealed/flight2/MANIFEST.json, written
    once by flight2.write_manifest (called from flight2.run) and checked by flight2.manifest_ok, which requires it to
    list exactly flight2.expected(P). A section in it means editing flight2.py;
  - items 2 and 5 together (nothing of half B read before the secondary section exists, or the scheduled read time
    passes): a new condition on the primary's read, i.e. on flight2.read_open or score_flight2.score/placeholder;
  - item 3, the integrity check extended to that section: flight2.manifest_ok/records_ok or score_flight2.integrity;
  - item 4 (READ-OPEN SECONDARIES) and the training jobs can live in new files, but any new module the scorer or a
    flight-2 job loads must be in flight2.PINNED (flight2.NEW_FILES, in flight2.py) or closure() refuses it.
  Every one of those files is in G6_FILES (flight2.py, score_flight2.py), and at_code voids all three G6 version-2
  records on any change. A G6 re-run now would have to be repeated after the roster amendment: two re-runs.
- **Smallest split that keeps G6 to one re-run.** Option A (no decision needed): G6 waits; when the benchmark table
  lands, the roster amendment makes its flight2.py / score_flight2.py changes, then priors, G6 v2 on half A,
  bridge06 and assist17 (one re-run), G5, the eight plain recovery jobs and the G2 code check of record, all at the
  final pins. Cost: G6 (about 9-10 h on 3 local cores for half A, a few hours for assist17; bridge06 last ran on a
  rented CPU) moves onto the critical path after the table, beside G5 (about 7.4 h). Option B (a main-session
  decision, the G14 pattern of): one small flight2.py hook now, before the G6 re-run, in which
  read_open also calls a read-open condition kept in flight2_roster.py (inert until the roster amendment defines it,
  since G14 already refuses run-open until the amendment exists), with the roster amendment then (i) writing its
  secondary section as a SEPARATE write-once manifest (out/sealed/flight2-secondary-rivals/MANIFEST.json) rather than a
  section of flight 2's, which is a reading of A12.4 item 2 the roster amendment would record, (ii) keeping items 2-4
  and the training jobs in new modules pinned by the roster code check and run from source (as G14's safeguards are),
  never imported by flight2.py or score_flight2.py. With B, G6 can re-run now, once. B adds a rule to read_open, so it
  is not one of four fixes and was not made here.

## (option B): the read-open hook, the pin, and re-run history (15 Nov)

- **The hook (flight2.py, G6_FILES).** `read_open` asks `read_open_condition(target, P)` LAST, after every other check
  has passed; it holds only on exactly `(True, <str>)` from `flight2_roster.read_open_condition(target, P, ROOT)`;
  False, any other value or an exception refuses. So it can add a refusal and never remove one. The default in
  flight2_roster.py is vacuous (True). flight2_roster.py's docstring records where the roster amendment's code goes:
  the secondary section as a separate write-once manifest out/sealed/flight2-secondary-rivals/MANIFEST.json; items 2-4
  and the training jobs in modules pinned by the amendment's own code check and run from source, never imported by
  flight2.py or score_flight2.py; the primary-read condition (A12.4 items 2 and 5) written in read_open_condition.
  Self-test (a12_gate_selftest): the default is vacuous for half B and the rehearsal; with every other check forced
  open the default opens; a planted False, a raising condition, a truthy non-True value and a bare True each refuse;
  the refusal names the planted reason; a True condition cannot open read_open when run_open, manifest_ok or
  records_ok refuses; the condition is asked last; the real read-open is unchanged (shut, same reason).
- **The pin.** diag/g6_slopes_offset.py is added to flight2.NEW_FILES in the same commit. said "if that does
  not touch G6_FILES; otherwise in the roster pass": it necessarily touches flight2.py, but this commit touches
  flight2.py anyway, before the G6 re-runs, while under option B the roster pass must not touch G6_FILES at all, so
  leaving it to the roster pass would void the re-runs a second time. It is pinned here; the roster pass does not need
  to touch flight2.py for it.
- **Re-run history (found while preparing the re-runs; needed for them to be judged as intend).**
  The re-run removes each superseded version-2 record (committed removal; git keeps it) and re-adds the new one.
  (i) flight2.first_version_unchanged (G6's accepted-FAIL path) read "first added" as the path's OLDEST version-2 blob,
  so a re-run assist17 FAIL could never be accepted by a new decision of David's: now it reads within the current
  incarnation (from the latest commit that added the path); edits after the re-add still refuse. (ii)
  flight2_g6prior._one took the record's oldest commit as its first, so the superseded 1114 priors would have passed
  for the re-run records and a fresh prior would have been refused: now it uses the latest add and requires the prior
  to postdate the superseded record's removal. flight2.prior_first already required a prior after the previous
  version. Self-tests: three G6-acceptance re-run cases and three prior-check re-run cases; on the old code the
  re-run acceptance and all three prior-check re-run cases fail (scratch /rerun_cmp.py). The G6 prior self-test no
  longer requires the real repository to PASS (during a re-run its records are absent); it reports it.
- flight2.py --gate-selftest: PASS, 144 checks. G6 PRIOR CHECK SELF-TEST: PASS (G6PRIOR_SHA256 re-pinned).

### The hook's code check and the one fix

Code check of the hook in an earlier commit (openai/gpt-6-sol; reviews/2026-11-15-flight2-hook-xfam-check.md): NOT
CHECKED on two BLOCKING items; re-run history judged sound. Fixed once:
- **BLOCKING 1, the hook's effects.** The condition now gets a deep copy of the paths, and read_open re-runs the
  manifest check (every listed file re-hashed), the pins and every job record after it, and refuses if any no longer
  holds or the pinned code changed. Self-tests: a condition whose effects break an earlier check refuses; a condition
  mutating its P reaches nothing.
- **BLOCKING 2, a roster could pass with the condition vacuous.** The roster amendment must name exactly one line
  `Read-open condition: <code path> <function>`; G14 refuses an amendment without it, with two, or with the file not
  committed and pinned by the roster code check. flight2_roster.read_open_condition runs that function from source
  (pinned like a safeguard, every file it runs pinned) as `<function>(target, P)`; with no roster amendment registered
  it refuses half B and is vacuous for the other targets. Self-tests: the registered condition holds or refuses as it
  says; a changed condition file refuses until re-checked; no amendment refuses half B.
- **MAJOR, safeguards ran before earlier gates held.** run_open now evaluates each gate only after every earlier one
  held, so G14's code never runs while G1-G10 refuse.
flight2.py --gate-selftest: PASS, 155 checks. G6 PRIOR CHECK SELF-TEST: PASS (G6PRIOR_SHA256 re-pinned).

**Re-check of the hook fix (reviews/2026-11-15-flight2-hook-xfam-recheck.md): NOT CHECKED, still blocking.**
The MAJOR item is resolved. Both BLOCKING items stand, now on what the roster amendment's own code does: (1) a
condition can read or disclose a sealed file without changing anything, or change a run-open input (the registration,
a decision), since read_open does not re-run run_open after it; (2) G14 requires a named, pinned condition but not
that it implements the secondary-manifest-or-scheduled-time rule, so `return (True, "ready")` passes. Per 
the pass STOPPED here: no G6 priors, no record removal, no re-runs. The decision is the coordinator's (see the report).
LLM spend on the hook: check $0.17, re-check about $0.12.
