# Authors' answers to the final-pins code check

Constraint (as before): a change to any file in flight2.G6_FILES (score_flight2.py, flight2_floor.py, flight2.py,
preflight2.py, flight2_assist17.py, flight2_e3worlds.py) voids the committed G6 records; a fix there is the
maintainer's decision and was not made. flight2.py is attached unchanged, for context.

## BLOCKING 2 (uncommitted / any-actor assist17 cut) — FIXED outside G6_FILES
flight2_g6prior.check (run first by flight2_roster.roster_ok, which run_open calls as G14) now, when the registration's
last `G6 assist17 cut:` line names a decision, requires `cut_ok`: the decision log has no uncommitted change; the id is
in the log as committed at HEAD exactly once; its line is unchanged since the commit that first added it; decided_by is
exactly human:david, or `agent (delegated by human:david, <date>)` with the decision naming flight 2. Otherwise
run_open refuses, even though g6_ok (unchanged) would pass. Self-test refusals: an agent's own decision, a decision
not in the log, one edited after it was committed, one only in the worktree; accepted: committed human:david,
committed delegated naming flight 2.

## BLOCKING 1 (G14 nominal safeguards) — PARTLY FIXED
- Dependencies: `_call` now records (sys.setprofile) every .py file under the root or the repository whose code runs
  while the safeguard module loads and its self-test runs; roster_ok refuses unless the roster code check pins every one
  of them at its current sha256. Self-test: a safeguard importing an unpinned helper refused; a pinned helper changed
  since the check refused; pinned helper opens.
- Nominal safeguards: NOT fixed. flight2.py's own --gate-selftest (G6_FILES) builds constant-returning safeguard
  functions and requires G14 to open on them, so any code-level test that a self-test exercises production code would
  fail that self-test and needs a flight2.py change. Referred to the maintainer.

## MAJOR 1 (recovery provenance) and MAJOR 2 (_sealed rechecks only a flag) — NOT FIXED
Both are in score_flight2.py (G6_FILES). Referred to the maintainer. MINOR (G7 PASS prefix) is in flight2.py: not fixed.
