# D0069 Held-out ablation z read from the private file; IL1_d1 becomes a calibration target

Recorded 6 Dec 2026, on the maintainer's decisions of 4 and 6 Dec 2026. Proposed and merged by an agent, under the
programme's rule for an agent's own pull request. An addendum to D0068.

## 1. The ablation z of held-out statistics is sealed like their bands

**Why.** D0068 left public the `z` map in `model/out/discrimination-v2/result-fixed.json`: 1,265 entries, one per
(ablation arm, held-out statistic), each the statistic's shift in seed SDs when the arm's mechanism is switched off. A
z is not a band, but it says how far and in which direction a mechanism moves a held-out statistic, which is a choice a
fitting session could steer by. The maintainer decided on 6 Dec 2026 to seal them like the bands.

**What changes.**
- `tools/seal_bands.py --extract` moves every held-out entry of a z map to the private file (site
  `model/out/discrimination-v2/result-fixed.json:z`) and writes it `null` in place, keeping the key and order. The four
  held-out rows of `model/out/NOCHUNKS-R5.txt` read `[sealed] SD)`, with ` moved` where |z| >= 3, the same disclosure
  as the public `moved` lists (site `model/out/NOCHUNKS-R5.txt`).
- `model/subsystems.py` restores the z through `sealed_bands` when `LEARNERSIM_SEALED_BANDS` is set. Each mechanism's
  `isolation` gains `block_without_held_out`, the block built from public z alone, written to `mechanisms.yaml` where it
  differs from `block` (seven mechanisms: lesson-attachment, transfer-span, misconceptions, known-state, attendance,
  option-elimination, parental-help). The export records `held_out_z: restored | sealed`.
- `model/mechanisms_registry.py --check`: with the z restored it checks `block` and `block_without_held_out`; without
  them it checks `block_without_held_out` and prints that the seven blocks are `SEALED`, never a pass or a fail. The
  trace reader accepts `[sealed] SD)`.
- `model/graph_analysis.py` reads the z through the same restore and drops absent ones.
- CI: `tools/seal_bands.py --check` now also fails on a held-out entry of a z map that holds a number (any `.json`
  under `model/out/` with a `z` map) and on a held-out trace row (`model/out/*.txt`) that shows its z. Self-test cases
  cover both, and a removal. `checks/sealed-baseline.json` shrinks to 53 hits in 46 rows.

**Checked.** With the file, the z map and the trace restore exactly, `subsystems.py --export` is identical to before,
and the registry check gives the same result as before. Without it, the fast tier, `test_mechanisms_registry.py`,
the registry check (0 problems, seven `SEALED`), `seal_bands.py --check` and `check_sealed_values.py` pass.

**Stays public.** The `moved` lists and the per-arm counts in `result-fixed.json` (which held-out statistics an arm
moves past |z| 3, not by how much); git history keeps every earlier z.

**Rivals, not adopted.** *Leave the z public* (D0068's position): a fitting session can read a mechanism's effect on a
held-out target. *Delete the z map and the trace*: the registry's isolation blocks rest on them. *Drop the held-out
edges from the blocks for good*: changes seven mechanisms' published structure; the split keeps both readings.

## 2. IL1_d1 is a calibration target, no longer held out

**Why.** The maintainer's decision of 4 Dec 2026: IL1_d1's band was seen during the programme's fitting work, and a
review could not establish that a battery reading from the same source is a different statistic, so the two are
compared openly; IL1_d1 becomes a calibration (fitting) target.

**What changes.**
- `checks/sealed-keys.json` no longer lists IL1_d1.
- `tools/seal_bands.py --unseal KEY --private PATH --literal SITE...` puts a key's entries back where D0068 took them
  from, in their original order, and removes them from the private file. IL1_d1's band and registry record are back in
  26 files (`model/patterns.py`, `model/targets.py`, `model/targets.yaml`, `model/target-ages.json`, the frozen
  `model/versions/patterns_v*.py`, scorers and diagnostics); every Python file's AST equals its pre-D0068 form with the
  file. One literal in `model/diag/model_flags.py` stays sealed: it may also hold a held-out band. Prose masks of
  IL1_d1 numbers in reviews and outputs stay; git history keeps them.
- `model/targets.yaml`: IL1_d1 `role: tuned`, its `role_basis` naming this decision
  (`target_registry.CALIBRATION_BY_DECISION`, which also exempts it from the "tuned names no fitted constant" rule).
- `model/mechanisms.yaml`: IL1_d1 leaves the held-out targets and misses of discrimination, observation-measurement and
  state-estimation; their focus scores and open misses are recomputed.
- The fast tier's reference is regenerated: IL1's checks in the V6A, V7F, V7H and V7I verdict lines now read a result
  (`failed`) where they read `sealed`, and IL1_d1's statistic and band join the reference. No other statistic moved.

**Disclosure.** Results scored before this change counted IL1_d1 among the held-out statistics; from now on it is a
fitting target, and a held-out result does not include it.

Band review: `model/reviews/2026-12-06-band-review-held-out-z-il1.md`.
