# Checks

## The fast tier (every pull request, and pushes to `dev` and `main`)

    python3 checks/fast_tier.py

| check | passes when |
|---|---|
| BASE | `model/release_base.py`'s base is the one the reference was made on (`reference/base.json`, by digest), and `world.py`'s defaults are that base (D0026), read as it ships, R5 on (D0061; from D0027 to D0061 the runs set R5 off). Changing the base is a decision (D0002): record it, set `world.py`'s default, and regenerate the reference in the same commit |
| IDENTITY | the fast world (500 learners, seed 0) on `world.py`'s defaults, the release base, gives the reference's statistics (`reference/release-base-n500-seed0.json`). Every run holds numpy and OpenBLAS to the AVX2 instruction set, so the same code gives the same bits on every CPU; floats are still compared to 1e-9 relative as a margin. A new mechanism must sit behind a switch that is off by default, and off it must leave this identical |
| PLANTS | every planted effect in `plants.yaml` is found: its statistic moves from the base run in the stated direction by at least the stated size. A change that adds a mechanism adds its own plant |
| RULE | the TARGETS rule passes its own floor on the reference: a value well outside a band fails, one just outside within 2 seed SDs is a near miss, an in-band value passes (D0023) |
| TARGETS | every fast target in `fast-targets.yaml` is inside its band (`model/targets.py`, `current()`), or outside it by no more than 2 seed SDs (`fast-targets-sd.json`), which is a NEAR MISS: printed loudly, CI passes, and a base that is to be adopted with one confirms it at full size over several spent seeds in its D-record (D0023). A fast target confirmed outside its band at full size on the release base is listed under `confirmed_out` with its D-record: printed on every run as CONFIRMED OUT, not gated, its band unchanged (D0061) |

A change that is meant to move the reference (a switch moving into the base, a corrected statistic) regenerates it
with `python3 checks/fast_tier.py --update-reference` in the same commit, and says why in the commit message and,
for a base change, in a decision record.
A base change also remeasures the seed SDs (`python3 checks/fast_tier.py --measure-sd`, 16 spent seeds, about
ten minutes on four cores; each seed is saved as it ends and a relaunch skips it); until then every miss fails.

**Held-out statistics** (`sealed-keys.json`, in plaintext: names and name prefixes) are scored only at the programme's
held-out stage, so the fast tier never stores, prints or gates on them (D0047): the reference and
`fast-targets-sd.json` hold none of them, IDENTITY compares the run with their entries dropped (`sealed_keys.py`),
RULE and TARGETS skip any listed as a fast target and print how many they skipped, and a plant on one prints its
verdict alone. `tools/check_sealed_values.py` (CI) refuses any new held-out name within 80 characters of a number, and
any held-out key holding a number in JSON or YAML, against the hits that predate it (`sealed-baseline.json`); it
prints the path, the lines and the name, never the value. A stricter
check reads comments at any distance and on the lines above and below: a hit a change adds fails, and those already
here are a notice, listed by `--comments`, until a reader has gone through them. A new held-out set replaces `sealed-keys.json`; then
`python3 tools/seal_reference.py` drops its keys from the fast tier's files. Held-out bands, target values and registry records are not stored here
(D0068): `model/sealed_bands.py` reads them from the private file named by `LEARNERSIM_SEALED_BANDS`, and without it
a check on a held-out band reads `sealed`. `tools/seal_bands.py --check` (CI) refuses any that comes back.

Everything the fast tier reads is development evidence: the fast world is small, one seed, and its targets are the
ones it passes on the reference. A nightly full run and sealed validation are separate (not built yet).

## The scored statistics' definitions (every pull request, and pushes to `dev` and `main`)

    python3 checks/test_scored_statistics.py
    python3 tools/mutation_statistics.py --survivors

IDENTITY says a statistic did not change. The first script says what it is: it runs the statistic's code on constructed
inputs and compares it with a second computation written another way. The second plants small faults in the lines the
first covers and fails if one that nobody has read goes uncaught. A change to a covered definition changes its case in the
same pull request. What the tests do not show (that a definition is the source's, and seven keys with no case) is in the
first script's docstring.

## The state estimator's smoke test (every pull request, and pushes to `dev` and `main`)

    python3 checks/estimator_smoke.py

The estimator it checks is named in one setting, `current` in `checks/state-estimator.yaml` (today E3), so the check
is named by its role and a new estimator version changes that file, its pipeline and its reference, not the CI
wiring (D0028). For E3 it runs DEFAULT (the forgetting law is ACT-R's), SELFTEST and IDENTITY against
`reference/e3-smoke-actr-seed0-obs0.json` (`model/diag/E3-FORGETTING.md`). `checks/e3_smoke.py`, the old name, runs
it unchanged.

## Faults of four kinds (every pull request, and pushes to `dev` and `main`)

| check | refuses |
|---|---|
| `checks/test_step_invariance.py` | a state update that takes a time and gives a different state when an idle gap is cut up. `KNOWN` lists the open cases, each strict: fix one and the test fails until its entry goes. A new function that takes a time and writes state must be listed there |
| `checks/test_locality.py` | an event that changes a learner who took no part |
| `tools/check_settles.py` (pull requests) | a changed function that gains a fixed-step loop feeding on its own result, or a scipy fit, and does not say whether it settled |
| `checks/test_ci_wiring.py` | a test file no workflow runs and this page does not list, or a test function its file never calls |

A failure that is accepted for now is written as a strict known failure with its issue number, never as a narrower test.

## Worked examples (every pull request, and pushes to `dev` and `main`)

    python3 checks/test_worked_examples.py

Fixed numbers, worked out by hand from each written rule on made-up states and round settings: waiting, a right and a wrong
review, a lesson, the end of a day, transfer span and the memory for one question, with a case on both sides of each
condition. The property tests write a rule out again with the simulator's own names, so a wrong number inside a rule, or a
condition moved by one day, can pass them. If you change a rule on purpose, work its example out again by hand; never paste
in what the simulator returns. A changed default does not fail here: the examples set their own.

## Tests CI does not run

CI's `unit-tests` job runs the quick tests that no other job ran, about two minutes together, and `short-tests` eleven more
that take 4 to 32 seconds each on GitHub, about three minutes together. The slower ones run once a week on
`dev` instead (`.github/workflows/weekly.yml`, one job per test; also by hand, from the Actions page, and on a pull
request that changes that file). GitHub starts scheduled and hand-started runs only from the default branch's copy of a
workflow, so both begin with the first release that holds the file. The times are one run
each: on GitHub's machine, and on one core of a four-core container with other work beside it.

### Run weekly

| test | on GitHub, setup included | in a busy container |
|---|---|---|
| `formal/supports/tests/test_fingerprints6.py` | 1 min | 3 min |
| `formal/supports/tests/test_open_proofs_signs.py` | 1 min | 3 min |
| `checks/test_precision_subrun.py` | 42 s | 5 min |
| `model/test_switches.py` | 57 s | 8 min |
| `checks/test_design_contrast.py` (CI runs all but its real units on every pull request: `--no-runs`) | 2 min | 11 min |
| `formal/supports/tests/test_fingerprints5.py` | 4 min | 12 min |
| `model/test_clean_switches.py` | 3 min | 15 min |
| `model/emulator/test_ensemble_switches.py` | 1 min | 5 min |
| `model/lab/test_clone_lab.py` | 8 min | 6 min |
| `checks/test_grading_item_fit.py` | 8 min | over 25 min before the faster fit |

### Not run anywhere

Five tests of `model/checks.py` that compared a run with a stored output of the earlier history are gone, since neither the
outputs nor that history is here. `checks/test_old_switches_off.py` (CI, 10 s) stands in for them. It shows that each old
switch, when off, is absent from the code that runs and leaves the run unchanged. It does not show that the run gives the
numbers of the version before the switch, as the old tests did.

| test | why |
|---|---|
| `model/diag/chunk1104_test.py` | a study's run script, not a test (about 35 min) |
| seven named in `checks/test_model_checks.py` | five need the private held-out bands (D0068), two a file of the earlier history; CI runs every other test of `model/checks.py` |
| `checks/test_statistic_fix_keys.py` | needs the private held-out bands (D0068) |

## The equivalence record

`EQUIVALENCE.md`: the comparison showing that this repository's simulator gives the same results as the code it was
copied from.
