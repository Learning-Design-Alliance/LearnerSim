# Answers to the code check of parts 1 and 2 (authors)

## BLOCKING 1: the world-hash check covers only the 15 E3-only worlds — FIXED
- `score_flight2.e3_world_integrity(P, df)` (run in `score()` after `integrity()`, before `_OPEN` is set, so before any
  sealed file opens) now re-plants ALL 35 worlds on the run frame (`_planted_any`: E3-only through
  `flight2_e3worlds.planted` by (family, name), the registered 20 through `flight2_floor.planted`, exactly as
  `job_e3`'s `_null_y`) and compares each with all five e3null job records' `world_sha256`.
- `e3_worlds(src, df, worlds)` (called by `reading()` and `g6_score`) now also checks the registered 20 *as the scorer
  reads them* (`worlds`: the floor's world files in flight, `flight2_floor.planted` in G6) against the job records,
  before re-planting the 15; a mismatch raises `IntegrityError` (g6_score refuses on it).
- `flight2_e3worlds.world_sha` hashes y as int32 and p_true as float64, so a world read back from a file hashes as the
  planted arrays did (the floor files store y int32, p_true float64; checked).
- New self-test: a registered world (slopes s2004) one bit off its jobs' sha is refused by `e3_worlds`
  (selftest-e3v2-partial.json, 58 checks PASS).
- The string: `score()` writes `"FLIGHT 1 NOT READ: INTEGRITY: ..."` in flight 1's wording on purpose; every string is
  renamed at the end by `strings(res)` -> `rename2` (score_flight2.py:834-841: "FLIGHT 1 " -> "FLIGHT 2 "), and the
  flight grammar accepts only `FLIGHT 2 NOT READ: (HARNESS|SCORER ERROR|INTEGRITY: .+)`. This is the registered
  scorer's existing convention (module docstring: "Strings are computed in flight 1's wording and, at the very end,
  renamed"); the printed and recorded string is `FLIGHT 2 NOT READ: INTEGRITY: ...`. No change.

## BLOCKING 2: G14 can be satisfied without functional safeguards — STRENGTHENED
- G14 is a G2-style gate: G2 itself opens on a committed code check with `Verdict: CODE CHECKED` and matching hashes;
  no gate can prove in code that another file implements a policy. Q5 condition 4 reads "register and code-check the
  order-W roster amendment (with the safeguards) before RUN-OPEN, or gate run_open on it".
- Strengthened so a nominal amendment cannot pass: each safeguard line is now
  `safeguard <k>: <code path> <self-test record path>` (k = 1..4, the four conditions) and
  `safeguard: <code path> <self-test record path>`; G14 requires each self-test record committed, reading
  `...: PASS`, with `code_sha256[<code path>]` equal to that file now (the safeguard was exercised at its current code,
  as G5 and G8 require of their records), besides the review (APPROVED / WITH CONDITIONS), the code check (`Verdict:
  CODE CHECKED`, pinning every safeguard file as it is now) and the REGISTERED line.
- New refusals in --gate-selftest: a self-test record not reading PASS; one run at other code; a safeguard named
  without its record; an uncommitted record. run_open with every other gate forced open still refuses on G14 now.
- For context: conditions 1-4 already exist in code in the benchmark's rented route (bench_rent.half_b_list /
  inflight_authorised refuse half B unless the flight-2 sign-off record is committed; AES-GCM sealed transport;
  per-file sha256 in the flight record; destroy confirmed by RunPod's own list), so the roster amendment's safeguards
  have real code and self-tests to name.

## MAJOR 1: acceptance decisions read from the worktree — FIXED
- New `flight2.committed_decision(did)`: reads the decision log as committed at HEAD (`git show HEAD:...`), requires
  the id exactly once there, finds the commit that first added it (`git log -S '"id": "<id>"'`), and requires the line
  at HEAD to equal the line in that commit. `g6_accepted_ok` uses it always (and the adding commit for the
  postdates-the-record test); `g7_ok` uses it on the real path (the text-mutation self-tests still pass a text).
- New refusals: a decision present only in the worktree; a decision edited after it was committed; restored opens.
  The real G7 line still opens on the committed log.

## MAJOR 2: recovery disclosure not tied to the new pins — FIXED
- The recovery harness (flight2_a12_recovery.py, unpinned) now records per job and in the aggregate the sha256 of the
  E3 path (estimator.py, preflight2.py, estimator_recovery.py, e3_trial4.py, e3_dfix3.py, world.py), asserts it did not
  change during a job, and the aggregate's string is only written complete when every job is at the current code. The
  queue was restarted from zero so every record carries it.
- `recovery_ranges` accepts the record only if committed, complete (jobs_done == jobs_total, no job off the current
  code) and its estimator.py and preflight2.py hashes equal the files now; otherwise it prints numbers labelled
  "(registered E3, before Amendment 12)".
- `write_md`'s false-mastery line now prints `recovery_ranges`' false-mastery range with its label, not 
  hard-coded.

## After the re-check (NOT CHECKED on two items; the brief allowed one re-check, so these are UNVERIFIED by a checker)
- **G14:** moved to its own pinned file `flight2_roster.py` (in PINNED, deliberately not in G6_FILES, so a later fix
  voids G2 and G5 and never a G6 record). The gate no longer trusts any committed PASS record: when run_open asks, it
  imports each named safeguard module from its committed file and CALLS its self-test function, requiring pass True,
  every check True, and every behaviour `flight2_roster.REQUIRED` names for conditions 1-4 and present.
  --gate-selftest (104 checks) refuses a self-test missing a required behaviour, failing a check, reporting pass False,
  raising, or naming a function its module lacks. Whether a safeguard is adequate still rests on the roster
  amendment's review and code check.
- **Recovery disclosure:** `score_flight2.recovery_ranges` no longer reads the aggregate. It recomputes the coverage and
  false-mastery ranges from the eight committed plain-world job records, each required committed, run at estimator.py
  and preflight2.py as they are now, and carrying CAL_KW_A12's options and its own world, seed and OBS; anything
  missing or off falls back to numbers labelled "(registered E3, before Amendment 12)". Five new self-test
  checks in --selftest-e3v2.
