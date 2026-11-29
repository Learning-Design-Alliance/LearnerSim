# Ablation-defect switches: cross-family code check (12 Nov 2026)

Reviewer: openai/gpt-6-sol through shared/llm.py (served by Azure), two calls (review, one re-check), $0.144 in all. Author: claude/unspecified (ablation-defects worker). Excerpts given (blind: no result, prior or discrimination value): the six arms' boundaries from mechanism_map.yaml, the diff of world.py and clean_switches.py, current world.py excerpts (attempt's peer help and trap answer, weekly_belonging, goals/derangement, attribute/quit_chance, skip, protest, effort, every w.ident read), and traces/ablation_defect_tests.py. Prompt: reviews/2026-11-12-ablation-defects-calc/review.py (the re-check adds previous.txt).

## Review

## BLOCKING

1. **`direct()` has no `no_attribution` isolation check.** The reference run checks that the *old* arm reproduces the reference, and D2 checks only that the *new* arm changes the world. Neither would catch `Q_RUN=0` being added back to the new arm, or a required attribution consequence being left active. Add a direct check that `Q_RUN` still affects quitting while the listed attribution consequences do not.

2. **`readout()`’s `if ABL_MIS: frag = ...` is untested.** Every D1/D2 run and the D3 misconception checks use the default `FRAG=0`, which returns before this branch. Deleting the branch would leave those checks passing while fragmentary trap attempts remained possible with `FRAG=1`. Test `no_misconceptions` with `FRAG=1`, including the fragment result and stream alignment.

## NON-BLOCKING

- **`main()` does not call `direct()`.** The documented reference-world command therefore reports success without running any D3 isolation checks; those require a separate `--direct` invocation. Run both in the acceptance command, or make that split prominent in its output.
- **`_goal_derange(w)` recomputes the same permutation for every peer-help batch.** Cache the seed-derived mapping per world. This would retain the separate random stream while avoiding repeated work.

## VERDICT

2 blocking findings.

## Fixes after the review

1. No direct no_attribution isolation check: added four D3 checks (the arm does not set Q_RUN; under the arm a failure changes no beta, goal_state, helplessness or value state while err_run still counts, with an off control; an error run still raises quit_chance and an ability attribution does not).
2. readout()'s ABL_MIS frag branch untested (FRAG 0 by default): added two FRAG 1 checks (no fragment answer, no fragmentary attempt, frag stream aligned; off control has fragmentary attempts).
Non-blocking: the reference command now runs D3 too; the derangement is still recomputed per call (switch-on only, a fixed function of the seed).

## Re-check

## BLOCKING

- `res["goals: the derangement draws nothing from the main stream; one school day leaves goal_trait untouched"]` does not test its second claim. `np.array_equal(a1.goal_trait, a2.goal_trait)` checks only that the two arms end alike; both could change `goal_trait` identically. Compare each result with a copy taken before that school day. This is a test that does not test what it says.

The two findings from the first review are fixed: `direct()` now checks attribution isolation, including `Q_RUN` and `Q_AB`, and exercises the `ABL_MIS` readout with `FRAG=1` and an off control. The reference command runs those checks.

## NON-BLOCKING

- `d3f = sum(...) + (d3.returncode != 0 and not d3l)` should treat any nonzero subprocess exit as failure. A process that prints some PASS lines and then exits abnormally is currently reported as passing D3. Normal assertion failures do print FAIL, so this is a robustness issue rather than another ineffective check.
- `_goal_derange(w)` recomputes the permutation on each call. Caching it per world would avoid repeated work, but its separate, seed-fixed stream meets the stated random-stream boundary.

## VERDICT

1 blocking finding.

## Fixes after the re-check (no third review)

- The goals check now compares goal_trait with a copy taken before the school day on both branches (the blocking finding).
- Any non-zero exit of the D3 subprocess now counts as a failure (non-blocking).
- Derangement caching left as is.
