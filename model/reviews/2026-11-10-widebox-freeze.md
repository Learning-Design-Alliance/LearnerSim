# Independent freeze check: rival_coupling_widebox (pre-registration and Amendments 1-2)

Verifier: an independent agent with no part in writing the study. This is the same verifier as reviews/2026-11-10-fadeout-freeze.md. Date 2026-11-10.

## Hashes

- Commit verified: `an earlier commit` (HEAD at the time of the check).
- sha256 `rival_coupling_widebox.py`: `089f925de2281f48d3721dccbec8a283fcb8a5d7ae36a366efda61256cde3e4e`
- sha256 `rival_coupling_fadeout.py`: `ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc`. Unchanged, the same as at the fade-out freeze.
- sha256 `rival_coupling_cc.py`: `6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab`. Unchanged.

## What I read

- The whole of `rival_coupling_widebox.py`: the docstring, AMENDMENT_1, AMENDMENT_2 and the wrapper code.
- `reviews/2026-11-10-adversary-rival-coupling-widebox.md`.
- In `rival_coupling_cc.py`, the code only: `fit_specs`, `specs_fit1`, `point_stats`, `targets_from_base`, `row_score`, `features`, `emulate`, `report_fit1`'s screen, `job` and `fitrun`.

## Verdict

**NOT FROZEN.** The three fixes are listed at the end. Everything else passes.

## Checklist

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Frozen hashes | PASS | Both files match. `FROZEN` holds the right values. `hashcheck` runs before round 1, before the floor and before the rig, and stops the study on any mismatch. |
| 2a | GO NOT FOUND wording | PASS | `final_verdict` returns `GO NOT FOUND UNDER THIS SEARCH (wide box)` or `GO NOT FOUND (screen coverage failed)`, with an optional `(bias correction not shown to transfer)` suffix. The docstring's section 6 (ii) is superseded by Amendment 1 (1), and the code has no RIVAL-NOT-FITTABLE path. |
| 2b | Screen-coverage plants | PASS | `pick_plants` uses only the round-1 design `U` (maximin LHD, generator 20261113). It implements the P_int, P_old and P_new rules, with ties to the lower index and taken points skipped. `plants.json` is written before any job runs. The selftest confirms the choice is deterministic: {P_int 42, P_old 10, P_new 38}. Plant targets use the plant's own centres; F1's tolerance is the base P13 SD. Coverage requires (a) the plant is kept by the screen and (b) a selected point lies within d*, the median nearest-neighbour distance of the design. Both reuse the round-1 emulators, the cut of 3 and generator 20261115. |
| 2c | Confirmation on seeds 92-96 | PASS | `CONF_SEEDS` = 92-96. The confirmation specs emit exactly these seeds, and GO is judged on them. The centres come from tier 1's full-size `confirm` base (seeds 0-4), and round 2 ranks on seeds 0-2. |
| 2d | Bias correction with residual variance | **FAIL (one term)** | The `BIAS` values match Amendment 1 (4)'s raw shifts and residual SDs, and the prediction is shifted by the mean shift. The denominator, however, is `sqrt(err + resid^2)`. The frozen screen's denominator is `sqrt(err + t["sd"]^2)` (`report_fit1`). The docstring adds the discrepancy variance "to its denominator", and Amendment 1 says the residual variance "is added to the implausibility denominator". So the registered form is `sqrt(err + sd^2 + resid^2)`. The code drops the target seed variance `sd^2`, which makes the screen, and the coverage test built on it, stricter than registered. The transfer check is implemented as registered. |
| 2e | Scope limits | PASS | Stated in the text (Amendment 1 (5)). They need no code. |
| 2f | Edge-fit wording | PASS (advisory) | `edge_fitted` applies the frozen influence-and-5% test on BOX_W, excluding the natural floors, and the verdict carries `(rival edge-fitted: ...)`. The "only beyond twice-extended bounds" claim is never generated. `interior_go_among_run` is recorded as a boolean. Advisory: Amendment 1 (6)'s phrase "no interior GO among the points run" is not written into RESULT as text. |
| 2g | Separation only through the frozen rig | PASS | `run_all` calls only the frozen `specs_floorE`, `report_floorE`, `specs_rig` and `report_rig`, then appends the suffixes. There is no new rig code. |
| 3 | Seeds | PASS | Checked independently by building the frozen specs under the wrapper's patches: `specs_rig` emits 84 jobs on seeds 97-117, `specs_floorE` 80 jobs on 22-31, and confirmation 92-96, all inside the patched `RC.SPENT`. In a fresh process that does not import the wrapper, `SEP_SEEDS` is still 41-61, `TIER` 1 and `92 in SPENT` False. Under `out/`, 0 file names match `-s92..117` and 0 files carry a `"seed": 92..117` field (counts only). `out/rival-coupling-widebox/` does not exist. The cc run phases are checks, confirm, confirm2, factorial, fit1-3, t2confirm, t2fit1 and t2fit2. The fade-out `runs/` folder is empty. |
| 4 | Widening rule before the numbers | PASS | Rules (a)-(c) are stated before they are applied (section 1). Every BOX_W bound follows from them: GEN_B .0278/3 and .75x3; K_EPS .0667/3 and .60x3; RATE_B .10/3; KC_HALF 585x3 = 1,755, which is below the stated 2,190 limit. GEN_H, K_LEVEL and RATE_G_SD are unchanged from BOX_T2, and the key order is the same. The listed edge distances are consistent with the 5% test, by arithmetic on the positions printed in the docstring. I cannot check those positions against t2confirm.json, which I did not open. |
| 5 | Verdict reachability | PASS | No-GO gives one of 4 strings (2 bases x the transfer suffix). The selftest covers 3 of them, and the fourth (coverage failed plus not transferred) follows from the same branch. A GO gives one of the 11 frozen VERDICTS plus " (wide-box rival)", with the optional edge suffix. The selftest checks all 11. `report_rig` reaches its RIVAL-NOT-FITTABLE branch only when `chosen` is None, and on a no-GO `run_all` returns before calling it. So a no-GO can never read RIVAL-NOT-FITTABLE. On a rig refusal (INCOMPLETE or FLOOR INCOMPLETE), RESULT records `rig_refused` and no verdict. |
| 6 | Budget and hard stops | **PARTIAL FAIL** | The refit stop is 8 h (`REFIT_STOP_H`). It is counted from the `markers/start` marker, which persists, so it survives a resume. When it fires, live jobs are killed, and a killed job leaves no `.json`, so a resume re-runs it. The floor-and-rig cap of 3 h is **not persisted**: `cap = time.time() + 3 h` is recomputed on every `run_all`, so each resume grants another 3 h. Further, a job that ends in ERR leaves no `.json`, and nothing checks that a phase is complete before it is reported. `load_points` averages whatever seeds exist, so GO could be judged on fewer than 5 confirmation seeds, and the plants or round 2 could run on missing points, all silently. |
| 7 | selftest | PASS | `python3 rival_coupling_widebox.py selftest` passes and writes nothing under `out/`. An unknown command exits non-zero. |
| 8 | No leakage | PASS | `patch()` rebinds only module attributes in processes that import the wrapper (`RC.box`, `RC.SPENT`, `F.OUT`, `F.RUNS`, `F.SEP_SEEDS`, `F.FLOOR_SEEDS` and `F.rival_status`), and `RCC_TIER=3` passes only to the wrapper's own children. A fresh process is unaffected (row 3). The frozen hashes are unchanged after all my runs. The wrapper reads `out/rival-coupling-fadeout/checks.json` but never writes it. Its outputs are `t3*` files in the cc folder (declared) and `out/rival-coupling-widebox/`. |

## Mechanics (no statistic printed; the output was redirected to the working copy)

- **Dispatch.** `cjob` reaches `rival_coupling_cc.fitrun`, and `fjob` reaches `rival_coupling_fadeout.trial_design`. I confirmed both on an unspent seed (200): each fails its seed assertion at the frozen line.
- **Box corners.** At N 500, seed 0, at both BOX_W corners (all upper bounds, all lower bounds), `fitrun` gave 0 non-finite values.
- **E2 world at base constants with KC_HALF 1,755.** On spent seed 22, the E2 world was valid with 0 non-finite values.
- **E2 eligibility at high GEN_B (advisory).** At the BOX_W upper corner and at the box centre (GEN_B about 1.13), the E2 world on seed 22 was **invalid**, with 143 and 147 eligible pupils against the 158 needed. At a large GEN_B, capacity b dominates the maths screen, so the b-exclusion removes more of the bottom 20%. A GO rival in that region would therefore give `UNDETERMINED (eligibility shortfall)`. This is a reachable, registered outcome, not a code defect, but the coordinator may want it stated before the run.

## Disclosure

- The required reading shows refit statistics and earlier verdicts:
  - the fade-out study's verdict (RIVAL-NOT-FITTABLE), which the coordinator's brief also states;
  - the tier-2 direct-run points' positions and their worst misses (2.6, 4.4 and 5.3 tolerances on F4-F6, with P13 passing);
  - Amendment 1 (4)'s table of N 500 against full-size shifts and residual SDs.
- Amendment 2 states that 41-61 carry outputs on disk (work queue).
- No floor, rig, Delta_T1 or persistence statistic was seen.
- I opened no file under `out/` except my own working copy smoke outputs. The seed check printed counts only.
- I read neither paper.

## Minimum fixes

1. In `implausibility`, use the registered denominator: `np.sqrt(em[k]["err"] + targets[k]["sd"] ** 2 + BIAS[k][1] ** 2)`. That is the frozen screen's denominator plus the residual variance.
2. Persist the floor-and-rig cap: write a `markers/floor_start` time once and derive `cap` from it on every resume.
3. Before each report step (round 1 with the plants, round 2, confirmation, the floor, the rig), check that every spec of the phase has its run `.json`. If any is missing, stop with no verdict, as the frozen `floor_cell` does.

After these fixes, a re-check of that diff and of the selftest will do.

---

# Re-check: wide-box Amendment 3

Same verifier and the same blindness rules. The first review above is unchanged.

## Hashes

- Commit verified: `an earlier commit` (HEAD at the time of the check).
- sha256 `rival_coupling_widebox.py`: `a02d954b090cf90c4126f83a8f6f8f37498e7a2440aefe5112b179b77adb4bff`
- sha256 `rival_coupling_fadeout.py`: `ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc` (unchanged)
- sha256 `rival_coupling_cc.py`: `6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab` (unchanged)

Read: the diff..264d73f5b of `rival_coupling_widebox.py`.

## Checks

| Fix | Result | Evidence |
|---|---|---|
| (1) Denominator | PASS | `implausibility` now uses `sqrt(err + t["sd"]^2 + resid^2)`. Every target dict carries `sd`: the full-size base targets (P13 included) and `plant_targets`. A new selftest case checks the value. |
| (2) Cumulative 3-hour cap | PASS | `deadline_from(markers/floor_start, 3 h)` writes the start time once and reads it on every resume. The 8-hour refit stop uses the same helper on `markers/start`. The selftest shows that a later resume does not restart the clock. |
| (3) Phase completeness | PASS | `require_complete` follows `run_jobs` at all five points: round 1 with the plants, round 2, confirmation, the floor and the rig. Each check comes before that phase's report or decision. A missing `.json` writes `INCOMPLETE-<phase>.json` and exits non-zero with no verdict, so GO needs all 5 confirmation seeds. The selftest shows 4 of 5 seeds refusing and 5 of 5 passing. |
| Advisory | PASS | The GEN_B >= 1.13 eligibility outcome is stated in Amendment 3. When the chosen GO is edge-fitted with no interior GO, RESULT carries "no interior GO among the points run". |
| Rest | PASS | Every row that passed in the first review still passes, by diff inspection: the hashes, seeds, routing, verdicts and patch isolation are untouched. `selftest` passes, and nothing is written under `out/`. |

## Disclosure

Nothing new was seen.

## Verdict

**FROZEN at an earlier commit.**
