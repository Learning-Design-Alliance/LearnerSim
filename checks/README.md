# Checks

## The fast tier (every push and pull request)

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
prints the path, the lines and the name, never the value. A new held-out set replaces `sealed-keys.json`; then
`python3 tools/seal_reference.py` drops its keys from the fast tier's files. Held-out bands, target values and registry records are not stored here
(D0068): `model/sealed_bands.py` reads them from the private file named by `LEARNERSIM_SEALED_BANDS`, and without it
a check on a held-out band reads `sealed`. `tools/seal_bands.py --check` (CI) refuses any that comes back.

Everything the fast tier reads is development evidence: the fast world is small, one seed, and its targets are the
ones it passes on the reference. A nightly full run and sealed validation are separate (not built yet).

## The scored statistics' definitions (every push and pull request)

    python3 checks/test_scored_statistics.py
    python3 tools/mutation_statistics.py --survivors

IDENTITY says a statistic did not change. The first script says what it is: it runs the statistic's code on constructed
inputs and compares it with a second computation written another way. The second plants small faults in the lines the
first covers and fails if one that nobody has read goes uncaught. A change to a covered definition changes its case in the
same pull request. What the tests do not show (that a definition is the source's, and seven keys with no case) is in the
first script's docstring.

## The state estimator's smoke test (every push and pull request)

    python3 checks/estimator_smoke.py

The estimator it checks is named in one setting, `current` in `checks/state-estimator.yaml` (today E3), so the check
is named by its role and a new estimator version changes that file, its pipeline and its reference, not the CI
wiring (D0028). For E3 it runs DEFAULT (the forgetting law is ACT-R's), SELFTEST and IDENTITY against
`reference/e3-smoke-actr-seed0-obs0.json` (`model/diag/E3-FORGETTING.md`). `checks/e3_smoke.py`, the old name, runs
it unchanged.

## Tests CI does not run

CI's `unit-tests` job runs the quick tests that no other job ran, about two minutes together. These are left out. The
times are one run each on one core (four-core container, up to four tests at once), so read them as rough.

| test | time | result | why it is left out |
|---|---|---|---|
| `model/evaluator/test_workarounds.py` | 34 s | passes | over the two-minute budget |
| `checks/test_readouts.py` | 34 s | passes | over the budget |
| `formal/supports/tests/test_open_proofs_cl.py` | 44 s | passes | over the budget |
| `checks/test_proxy_block.py` | 1 min | passes | over the budget |
| `checks/test_prac_sel.py` | 1 min | passes | over the budget |
| `checks/test_practice_switches.py` | 2 min | passes | slow |
| `checks/test_g9_cons.py` | 2 min | passes | slow |
| `checks/test_ps_rel.py` | 2 min | passes | slow |
| `checks/test_quit_log.py` | 2 min | passes | slow |
| `formal/supports/tests/test_fingerprints6.py` | 3 min | passes | slow |
| `formal/supports/tests/test_open_proofs_signs.py` | 3 min | passes | slow |
| `checks/test_n1_low_mean.py` | 5 min | passes | slow |
| `checks/test_precision_subrun.py` | 5 min | passes | slow |
| `model/test_switches.py` | 8 min | passes | slow |
| `checks/test_design_contrast.py` | 11 min | passes | slow |
| `formal/supports/tests/test_fingerprints5.py` | 12 min | passes | slow |
| `model/test_clean_switches.py` | 15 min | passes | slow |
| `checks/test_grading_item_fit.py` | over 25 min | not finished | slow; stopped at 25 minutes |
| `model/diag/chunk1104_test.py` | about 35 min | not run | a study's run script, not a test |
| `model/checks.py` | 4 min | 32 of 189 fail | CI runs two of its tests by name. Most failures assume a default, file or band that has since moved; not each has been traced |
| `checks/test_effort_identity.py` | 1 s | fails | reads the code before its switch from git history, which starts at 1.0.0, after the switch |
| `checks/test_grading_identity.py` | 1 s | fails | the same |
| `checks/test_grading_lik_identity.py` | 2 s | fails | the same |
| `checks/test_r422_identity.py` | 1 s | fails | the same |
| `checks/test_v1_switches_identity.py` | 1 s | fails | the same |
| `model/lab/test_clone_lab.py` | 9 s | fails | freezes a commit older than this repository's history |
| `model/emulator/test_ensemble_switches.py` | 3 min | fails | its `disc_spacing_only` arm sets `DISC_G`, which the release base no longer reads (`IL_D1`, D0063) |
| `checks/test_statistic_fix_keys.py` | 1 s | cannot finish | needs the private held-out bands (D0068) |

## The equivalence record

`EQUIVALENCE.md`: the comparison showing that this repository's simulator gives the same results as the code it was
copied from.
