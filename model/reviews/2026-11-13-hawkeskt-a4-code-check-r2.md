# Cross-family code check: Amendment 4 DRAFT (HawkesKT built and trained as pyKT sets it up)

Branch gpudeep/hawkes-init at an earlier commit (round 2, after round 1's fix); blind excerpts (the amendment's sections 1-4, the diff of code/bench_pyktfit.py, the changed class, pyKT's own code). Advisory: each finding is checked against the code before anything changes.

## openai/gpt-6-sol (provider Azure, cost 0.0308885)

**BLOCKING**
- `selftest`, `l2_on_non_bias`: The check compares the optimiser’s decay with `HAWKES_L2`, not independently with `1e-5`, and counts the first group’s parameters without verifying that they are exactly HawkesKT’s six non-bias tensors. It could therefore pass after a change that violates the stated optimiser property. Assert the literal decay and parameter-group membership.

**MAJOR:** None.

**MINOR:** None.

The constructor, training batch, dtype conversion, and optimiser setup shown match the cited pyKT code for HawkesKT; the other models’ construction and training paths are unchanged.

VERDICT: CHECKED WITH FIXES

## deepseek/deepseek-v4-pro-0813 (provider Wafer, cost 0.048264576)

The change matches the amendment for HawkesKT only. I found no blocking defects.

MAJOR
- None.

MINOR
- `code/bench_pyktfit.py`, HawkesKT optimizer construction: `l2 = float(cfg.get("l2", HAWKES_L2))` allows a `cfg["l2"]` value to override the amendment’s stated pyKT example default `1e-5`. The amendment says the registered grid is `(lr, dropout)` and `HAWKES_L2` is the default, so this override path is not required and could silently diverge from the intended fixed setup if a config ever contains `l2`.
- `code/bench_pyktfit.py`, self-test `others_untouched`: it checks AKT and simpleKT but not IEKT, even though the amendment says no other model changes. The IEKT code path is unchanged, so this is only a coverage gap in the self-test.

VERDICT: CHECKED WITH FIXES

