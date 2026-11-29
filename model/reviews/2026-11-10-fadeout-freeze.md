# Independent freeze check: rival_coupling_fadeout (Amendments 1-6)

Verifier: an independent agent with no part in writing the study. Date 2026-11-10.

- Commit verified: `an earlier commit` (branch a working branch; HEAD at the time of the check). The `rival_coupling_cc.py` refit commit an earlier commit is an ancestor.
- sha256 `model/rival_coupling_fadeout.py` at an earlier commit: `b97eb5867fc745c5e73fe480792abc51d3dac0838ef49fa0949b33f4f5f307f8`
- sha256 `model/rival_coupling_cc.py` at an earlier commit: `e0ccf2da24587ed7af725b5fc48bbef2e247317c6e859b78c62c4b18272a9c9d`
- What I read: the study docstring, AMENDMENT_1 to AMENDMENT_6, and all of the code from line 755 to the end. In `rival_coupling_cc.py` I read only the code: `install`, `score`, `advance`, `tutor`, `power_rule`, `SPENT`, the tier, box and confirm functions, `fit3`/`confirm2` and `main`. I read the review files `reviews/2026-11-10-adversary-rival-coupling-fadeout{,-amendment-2,-amendment-3,-amendment-5}.md`. Only four fade-out reviews exist, not five. Amendments 1, 3, 4 and 6 answer them. Amendments 2 and 5 are drafts that went to review.

## Verdict

**NOT FROZEN.** The minimum fixes are listed at the end.

## Checklist

### 1. Source-to-simulator tables

| Item | Result | Evidence |
|---|---|---|
| E2 eligibility | PASS, one wording error | ED623746 p. 10: grades 4-5, at or below the 20th percentile on WRAT-4 math at the start of the year. p. 11: from a *randomly selected* pool of 207, 33 were excluded for scoring below the 9th percentile on both WASI subtests. Then 2 were excluded for English proficiency, 2 for scheduling and 5 for non-specific teacher reasons, 6 moved and 1 revoked assent, leaving 158. Amendment 3 says "plus 10" for the teacher, move and assent losses. The source gives 16 (207 - 33 - 16 = 158). Discrepancy D-E2-1. |
| E2 assignment and blocking | PASS | p. 11 and p. 21: 158 randomised at the individual level, 51 / 54 / 53, with no blocking stated. The code assigns a random permutation in those counts (`assign_arms`, with `block_cls` False). |
| E2 per-arm n at each test | PASS | p. 11: posttest 142 (44 / 48 / 50). p. 12: 121 not moved (37 / 41 / 43), and 65 tested by 12 March 2020 (22 / 22 / 21). The 18 tested in spring 2021 were excluded. The code's follow-up is 22 / 22 / 21, and the contrast is 44 vs 21. The smoke test confirmed the corpus n is [44, 21]. |
| E2 follow-up timing | PASS | p. 12: follow-up began one year after the intervention ended (late February 2020). The code reads T1 at day 291, which is 180 school days after day 110. |
| E2 measures | PASS | pp. 13-15: the five measures, item counts and descriptions agree with Amendment 3. The Method does not say which measures were given at follow-up, and Amendment 3 flags this. |
| E2 session schedule | PASS, one omission | pp. 15 and 21: 3 x 40-minute sessions a week for 13 weeks, in pairs, late October to mid February, matching the 39 sessions on days 46-110 in the code (verified: (d - 46) mod 5 in {0, 2, 4}). The omission: pp. 20-21 say 61% and 60% of SSINT pupils missed 45 minutes of core maths (or another block) to receive the intervention, and control pupils had more total weekly maths time. The simulator adds tutoring on top of the full base curriculum, and the table does not mention this. Discrepancy D-E2-3. |
| E1 eligibility | PASS, with discrepancies | Follow-up paper (ED628154) p. 14, and the original trial (Powell et al. 2021, manuscript) pp. 12-13: two cohorts, 1,734 screened. Eligibility was 7 or fewer of 14 correct on Single-Digit Word Problems (about the 25th percentile). 472 were identified, and exclusions brought this to 304. One exclusion matters here: where a teacher had too many MD pupils, four per classroom were randomly selected (35 excluded). The simulator takes the lowest 304 by rank with no per-class cap. Discrepancy D-E1-4. |
| E1 assignment and blocking | PASS | p. 14 (follow-up) and p. 13 (original): student-level randomisation to three conditions, blocked by classroom teacher (allocated within teachers). |
| E1 105 / 84 / 115 randomised counts | PASS (printed in the original trial, not in the follow-up paper) | The follow-up paper's Method does not print them. Its Table 2 (p. 44, demographics only) prints Grade 3 overall N 304 and follow-up PMEQ 72, PM-alone 67, BaU 90. The original trial's Table 1 (manuscript p. 45, demographics only) prints PMEQ n = 105, PM-alone n = 84, BaU n = 115. I also re-derived the split. It is the only split consistent with follow-up 72 / 67 / 90 and the printed shares (31%, 20%, 22%, differentials 1.5% and 9.7%). Integer shares alone also admit 104 / 84 / 116. |
| E1 per-arm n at each test and the follow-up population | PASS, with discrepancies | p. 15: 229 tested at follow-up (196 + 32 + 1). The nine reasons for loss add to 75, and 229 + 75 = 304. p. 13: the follow-up targeted pupils who completed posttesting. Original trial pp. 13-14: 20 of 304 (6.7%) did not complete the intervention. Missing at posttest: BaU 1%, PM-alone 6%, PMEQ 15%. The simulator post-tests everyone and draws the follow-up from the randomised arms. Amendment 5 says posttest attrition is "if any, not modelled"; the original trial shows it exists (D-E1-3). Amendment 5 also quotes the printed shares as 31.4 / 20.2 / 21.7 and overall 24.7. The paper prints 31%, 20%, 22% and 25%; the decimals are derived (D-E1-2). |
| E1 follow-up timing | PASS | p. 18 and p. 22: follow-up from early October to late March, scheduled by school, with examiners blind to condition. The code draws one T1 day per class, uniformly from days 205-314. Fixed days 200, 260 and 310 are also read. |
| E1 measures | PASS | pp. 19-21: TWP-Brief (max 16, alpha .83 / .80), Part 1 (max 18, .84 / .81), Part 2 (max 18, .85 / .81), composite (.94 / .92), Open Equations (30 items, 6 minutes, .86 / .88), Equal-Sign Tasks (max 14, .64 / .75), and the session split at follow-up. All agree with Amendment 5. |
| E1 session schedule | PASS | p. 16 and p. 21: 45-51 one-to-one sessions, 3 a week, 30 minutes, 16 weeks from the third week of October to the third week of March. Posttest 4-6 days later, over three weeks. Original p. 14: tutoring was never given during regular maths instruction, which is consistent with "on top of the base curriculum". The code gives 48 sessions on days 46-125 with the post-test on day 130. |

### 2. The code against the text

| Item | Result | Evidence |
|---|---|---|
| Primary statistic is Delta_T1, E2 only, z = 1.960 | PASS | `Z_975 = 1.960`. `rig_stat` sets `need = 1.960 sd_R + 0.842 sd_C` and `meets_rule = abs(mc - mr) >= need`. `report_rig` builds the verdict from `out["E2"]` only, and `"counted": d == "E2"`. |
| Matched-immediate-effect gate | PASS | `MATCH_TOL = 0.25`. The gate is `abs(mu_C - mu_R)` of `B_obs_post` <= 0.25 x the rival's SD, with the paired 95% CI reported. If it fails, the status is `"immediate effects unmatched: persistence not isolated"`. The gate sits before the Delta_T1 rule, so an unmatched cell can never read SEPARATES. The order validity -> stable gain -> simulation precision -> floor -> match -> rule -> attrition follows Amendment 6 (2). |
| Rig is decisive; NOT-SEPARABLE is reachable | PASS | E2 status DOES NOT SEPARATE gives `"NOT-SEPARABLE-AT-REALISTIC-N"`. |
| Outcome-dependent attrition, "sensitive to attrition" | PARTIAL FAIL | The weight is `exp(1.0 z)`, with z taken among each arm's randomised pupils, drawn without replacement at the per-arm counts, and the full order is applied to both corpora. The code covers only one direction: random SEPARATES with attrition not SEPARATES gives "sensitive to attrition". If random loss does NOT separate but outcome-dependent loss does (or the two scenarios disagree in any other way), the code reports the random-loss verdict. Amendment 6 (3) is silent on this case. Under the brief's reading ("a verdict that does not hold under both loss scenarios") this is a gap. The floor gate is also taken from the random-loss corpora only (`report_floorE`). |
| Eligibility shortfall invalidates the cell | PASS (wrong string) | `valid = eligible >= need` (158 for E2, 304 for E1). Any invalid world gives `"INVALID (eligibility shortfall)"`, and that string becomes the verdict. Amendment 4 (3) pre-registers the verdict `UNDETERMINED (eligibility shortfall)`. |
| p > .05 worded "not shown" | PASS (vacuous) | The rig code computes no p-value. The secondary 3-vector energy-distance and Hotelling tests (Amendment 3 (4), kept as a secondary report by Amendment 4 (2)) are not implemented, so no equivalence wording can arise. That secondary report is missing. |
| E1 secondary | PASS | E1 cells are computed and stored with `counted` False. The verdict ignores them. |
| Neighbour endpoints non-counted | PASS | `A_obs_*` and `Q7_obs_*` are computed in `_cell_status` as reported quantities only. No status branch reads them. |
| Seeds reserved; no discovery-seed reuse | PASS in this file, one item for the coordinator | Counted rig: `SEP_SEEDS = 41-61`. Floor: 22-31. `checks()`: seed 20. Seeds 10-19 appear nowhere in the fade-out counted path, and `assert seed in RC.SPENT` holds. Caveat: `rival_coupling_cc.py` also defines `SEP_SEEDS = 10-19 + 41-61` for its own separation phase (A5). I cannot check blind whether that phase ever ran; the git message of an earlier commit says the cc study stopped before refit. The coordinator should confirm that `rival_coupling_cc` has no `sep` runs on 41-61. |
| Every verdict string written in code before the run | FAIL | `report_rig` never produces `RIVAL-NOT-FITTABLE` or `INSTRUMENT FAILED`. A floor failure becomes the verdict `BELOW FLOOR`, which is not pre-registered: Amendment 3 (5) lists INSTRUMENT FAILED and Amendment 2 S5 says the floor decides. The eligibility string is wrong (above). An incomplete run passes through `INCOMPLETE` as a verdict. The unmatched gate maps to `"NOT-SEPARABLE-AT-REALISTIC-N (immediate effects unmatched: persistence not isolated)"`, but Amendment 6 states only the cell string, not the verdict. The weak-denominator failure is labelled `UNDETERMINED (no stable immediate gain)`, while Amendment 1 F1 calls it `UNDETERMINED (weak denominator)`. |
| Branch trace | see below | |

**Branch trace for `report_rig` / `_cell_status` (E2):**

- INCOMPLETE: fewer than 21 worlds for either model. Reachable, not pre-registered.
- INVALID (eligibility shortfall): reachable. In the smoke test on seed 0 the E2 eligible count was 169 against the 158 needed (a mechanical count), so an invalid world among the 42 is plausible.
- UNDETERMINED (no stable immediate gain): reachable. This branch also absorbs the weak-denominator failure.
- UNDETERMINED (simulation precision): reachable.
- BELOW FLOOR: reachable. It goes to the verdict as is.
- immediate effects unmatched: reachable. Verdict: NOT-SEPARABLE (...).
- DOES NOT SEPARATE: reachable. Verdict: NOT-SEPARABLE-AT-REALISTIC-N.
- SEPARATES + attrition SEPARATES: reachable. Verdict: SEPARABLE (B persistence Delta_T1, Fuchs 2023 design, 44 vs 21 at follow-up).
- SEPARATES + attrition not SEPARATES: reachable. Verdict: UNDETERMINED (sensitive to attrition).
- RIVAL-NOT-FITTABLE: **unreachable**. No branch exists, and `rival_cfg()` returning None makes `specs_rig` jobs fail with a TypeError.
- INSTRUMENT FAILED: **unreachable**.

**Defects that block the run** (none of them is a statistic):

1. **The CLI dispatches to the pre-amendment code.** The `if __name__ == "__main__":` block is at line 1101, before `DESIGNS`, `trial_design`, the redefined `trial`, `specs_floorE`, `specs_rig`, `report_rig` and `report_floorE` (lines 1113-1422). I demonstrated this with a smoke test:
   - `run rig`, `run floorE` and `report rig` each raise `KeyError`.
   - `job '{"design":"E2",...}'` reaches the **old** `trial` at line 827, not `trial_design` (the traceback ends at line 827 on an unspent test seed).
   - `run_jobs` launches every job through `job`, so even an import-based driver would run the D1/D2/D3 trial at default N 1,500 instead of the mapped design. It would write those worlds under `runs/rig/` and `runs/floorE/`, and the resume-skip would keep them.
2. **The tier-2 rival is not the one loaded.**
   - `rival_cfg()` reads `out/rival-coupling-cc/confirm.json`. That is the tier-1 path. The tier-2 phases write `t2confirm.json` (PFX "t2") and the bound extension writes `confirm2.json`. Amendment 4 (2) requires the tier-2 refit, with KC_HALF in the box.
   - The KC_HALF range [65, 585] appears in no code. Under `RCC_TIER=2`, `box()` reads `box-t2.json` if that file exists, and otherwise falls back to `BOX`, which has no KC_HALF. The tier-2 box therefore depends on an uncommitted output file. I did not look at it.
   - Nothing checks the chosen rival's GO or the not-fittable rule before the rig.

### 3. Mechanics (smoke test; no statistic printed)

- I imported the module and called the module-level `trial` (the post-amendment dispatcher) on spent, non-counted seed 0 with `ni = 20` (`checks.json` was not read). Three runs: E2 coupling, E1 coupling, and E2 with GC 0 plus a block plant of 0.0675. All completed in 40-65 seconds.
- In each run `valid` was True, the arm sizes were exact (51 / 54 / 53 and 105 / 84 / 115), and the corpus n was [44, 21] for E2 and [67, 90] for E1, in both the random and the outcome-dependent corpora.
- The corpus, the attrition corpus and the all-pupil corpus held 0 non-finite values.
- Only counts were printed. Nothing was written under `out/`.
- I did not run the floor, the rig or the counted run.

## Discrepancies

E2 (Fuchs et al. 2023, ED623746):

- D-E2-1. The non-WASI exclusions number 16 (9 for teacher reasons, 6 moved, 1 revoked assent), not "10".
- D-E2-2. The 207 are a *random selection* from the pupils who met the 20th-percentile criterion. The simulator takes the whole bottom 20% of its world.
- D-E2-3. Missing from the table: about 60% of SSINT pupils lost 45 minutes of core maths to the intervention, and control pupils had more weekly maths time (pp. 20-21). The simulator's tutoring is purely additive.
- D-E2-4 (stated already, restated). The simulator takes the follow-up from the 158 randomised pupils. The source took it from the 121 posttested pupils who had not moved, in testing order.

E1 (Powell et al. 2022, ED628154, and the original trial, Powell et al. 2021):

- D-E1-1. 105 / 84 / 115 are not printed in the follow-up paper. They are printed in the original trial's Table 1. The derivation agrees with them.
- D-E1-2. Amendment 5 quotes 31.4 / 20.2 / 21.7 / 24.7% as "printed". The paper prints 31 / 20 / 22 / 25% plus the 1.5% and 9.7% differentials.
- D-E1-3. Posttest attrition exists (original trial: 6.7% overall; BaU 1%, PM-alone 6%, PMEQ 15%), and the follow-up targeted posttest completers. The simulator has no posttest loss.
- D-E1-4. The original eligibility rule is 7 or fewer of 14 correct, and the 304 come from 472 after exclusions. These include a cap of four MD pupils per classroom (35 excluded), which changes class composition under blocked assignment. The simulator takes a rank cut with no cap.

Code against text: see the FAIL and PARTIAL rows above. The floor truth is a further deviation. Amendment 2 S5 says truth comes from N 1,500 on seeds 22-26. `report_floorE` instead takes it from each design's own world (N 1,035 or 1,734), across all of seeds 22-31, on all randomised pupils in the contrast arms.

## Disclosure

- The required reading carries prior results.
  - The docstring repeats the cc factorial: growth coupling moved the statistic by -0.003 SD (paired z -1.19). The unrefitted latent d_BB was .385-.401 with coupling and .317-.329 without. P13 was .18-.19 with coupling and .26-.27 without, unrefitted.
  - Amendment 4's prior says "tier 1 found no GO".
  - The `git log` subject of an earlier commit repeats the factorial result.
  - The subject of an earlier commit gives another study's ladder-search status.
  - The in an earlier commit subject says "E1 countable for B persistence after review".
- E2 source, pp. 10-21 (Method; I stopped at "Data Analysis and Results"):
  - Screening means and SDs by condition for the posttest and follow-up samples.
  - The attrition test: follow-up loss χ²(2) = 0.60, p = .74, and no significant pre- or posttest differences between pupils tested and not tested at follow-up.
  - Fidelity percentages.
  - Instructional-time statistics: ES 0.35, 0.24 and 0.10 for maths time.
  - No outcome result.
- E1 follow-up paper:
  - Pages read: 13-22 (Method; I stopped at "Results"), 40 (references), 42 and 44.
  - p. 42 is Table 1, *other studies'* posttest and follow-up effect sizes and persistence rates (Dyson 2013, 2015 and 2020; Barbieri 2020; Hallstedt 2018). I saw it while locating Table 2.
  - p. 44 is Table 2 (demographics, n 304 / 229 / 72 / 67 / 90).
  - p. 13 states the original trial's PMEQ mediation finding, already disclosed by the study agent.
- Original trial (Powell et al. 2021 manuscript), PDF pages 13-15, 42, 45 and 46:
  - Pages 13-15 (Participants, Random Assignment and Attrition, intervention) show the posttest attrition rates by arm.
  - They also show baseline equivalence: Hedges' g 0.01-0.11, p .25-.97.
  - Pages 42 and 45 are references. Page 46 is Table 1, demographics with n 105 / 84 / 115.
  - I did not read the abstract, the Results or any outcome table.
- Smoke test: I saw only eligible counts (E2 169 on seed 0, E1 304), arm sizes, corpus n and non-finite counts.
- Nothing else: I did not open `out/rival-coupling-fadeout/`, `out/rival-coupling-cc/`, `out/ledger/`, `out/discrimination.json`, [`PREREGISTRATION.md`](../PREREGISTRATION.md), `traces/` or anything under the programme's private research folder. I did not text-search either PDF.

## Minimum fixes before a freeze (through the coordinator; I did not edit the study code)

1. Move the `__main__` block to the end of the file, so that `job`, `run` and `report` reach `trial_design`, `specs_rig`, `specs_floorE`, `report_rig` and `report_floorE`. Re-run the job-dispatch smoke check.
2. Make `rival_cfg()` load the pre-stated tier-2 rival explicitly (`t2confirm.json`, or the documented order of tier 2 and the bound extension). Assert that the cfg carries GC 0, AE 1 and a fitted KC_HALF. Put the tier-2 box (KC_HALF [65, 585]) in committed code, not in an output file.
3. Code the pre-registered verdicts:
   - RIVAL-NOT-FITTABLE, when there is no GO rival, checked first;
   - INSTRUMENT FAILED, when the E2 floor fails, in place of BELOW FLOOR;
   - UNDETERMINED (eligibility shortfall);
   - UNDETERMINED (weak denominator), kept separate from the stable-gain failure.
   Add a one-line amendment that fixes the verdict string for the unmatched-gate case, and make INCOMPLETE refuse to write a verdict.
4. Decide the attrition rule in one amendment line: either any disagreement between the two loss scenarios gives UNDETERMINED (sensitive to attrition), or the asymmetric rule is stated explicitly. Make the code match.
5. Correct the source tables: D-E2-1, D-E2-3 and D-E1-2 in the text, and note D-E1-3 and D-E1-4 as mismatches. E1 is secondary, so these do not change the primary.
6. The coordinator should confirm that `rival_coupling_cc`'s own separation phase never ran on seeds 41-61.

After fixes 1-4, a re-check covers only the diff, these four rows, and the job-dispatch smoke test.

---

# Re-check: Amendment 7

Same verifier, same blindness rules, same checklist. The first review above is unchanged.

- Commit verified: `an earlier commit` (HEAD at the time of the check).
- sha256 `rival_coupling_fadeout.py` at an earlier commit: `fad38264d8c06f9e0364fa99443401135fa101193d038372fbecfef803406d1d`
- sha256 `rival_coupling_cc.py` at an earlier commit: `6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab`
- What I read: the full diff..266996ab of both files (AMENDMENT_7, `BOX_T2`, `rival_status`/`rival_cfg`, `post_loss`, `_cell_status`, `energy_signflip`, `VERDICTS`, `report_rig`, `selftest` and `__main__`), plus `report_floorE`, which did not change.

## Verdict

**NOT FROZEN** at an earlier commit. Only one small fix remains (see the end). Every first-review blocker is fixed.

## Checklist

| Item | Result | Evidence |
|---|---|---|
| (1) Dispatch | PASS | `__main__` is now at the end of the module. `selftest` passes. A CLI `job` with a design spec on an unspent seed (99) now fails its seed assertion inside `trial_design` (line 1272, reached through the dispatcher at line 1363); before the fix it failed in the old `trial` at line 827. An unknown command exits non-zero. `run`/`report` look up `specs_*`/`report_*` after every definition. |
| (2) Tier-2 rival wiring | PASS | `rival_status()` reads `RC.OUT/t2confirm.json`. Tested by pointing `RC.OUT` and `OUT` at a scratch folder holding synthetic files (no real output was read): a missing file raises `FileNotFoundError` in both `rival_status` and `rival_cfg`; `chosen: null` gives NOT-FITTABLE, `rival_cfg` raises, and `report_rig` writes `RIVAL-NOT-FITTABLE` before it reads any run; a cfg without KC_HALF fails its assertion. Under `RCC_TIER=2`, `box()` returns `BOX_T2`, which includes KC_HALF (65, 585). `BOX_T2` equals the existing `box-t2.json`, key order included. That check printed one boolean only; I did not read the file's values. `t2confirm.json` does not exist yet, so the rig cannot start until the tier-2 refit finishes, which is what Amendment 4 requires. |
| (3) Verdict reachability | PASS, one gap | I stubbed `_cell_status`, `energy_signflip` and the run files (synthetic) and checked every branch. Every one of the 11 `VERDICTS` was reached, `RIVAL-NOT-FITTABLE` included. The unmatched-gate verdict `NOT-SEPARABLE-AT-REALISTIC-N (immediate effects unmatched: persistence not isolated)` is listed. INCOMPLETE refuses: it exits non-zero and writes `verdict: null`. INVALID maps to `UNDETERMINED (eligibility shortfall)`. BELOW FLOOR maps to `INSTRUMENT FAILED (plant)` when latent truth P does not rise, and to `(floor)` otherwise. An `assert v in VERDICTS` guards the write. **Gap:** a missing or incomplete floor still produces a verdict (fix below). |
| (4) Attrition in both directions | PASS | `(rnd == SEPARATES) != (att == SEPARATES)` gives `UNDETERMINED (sensitive to attrition)`. I checked both directions: random separates and attrition does not, and random does not separate and attrition does. |
| (5) Corrected tables | PASS | E2: 16 non-WASI exclusions (207 - 33 - 16 = 158), the random-pool mismatch, the additive-tutoring mismatch and the follow-up population are all stated. E1: 105 / 84 / 115 are cited to the original trial's Table 1, and the printed shares are corrected to 31 / 20 / 22 / 25%. Post-test attrition is modelled as 16 / 5 / 1 (15%, 6% and 1% of 105 / 84 / 115, rounded). The follow-up is drawn from completers through `avail`, in both loss scenarios. The 4-per-class cap is stated as a mismatch; the reason holds, since `world.CLASS_SIZE = 25` gives about 70 classes and 70 x 4 = 280 < 304. The floor-truth deviation is now recorded. |
| Seeds 41-61 unspent | PASS | Checked from run manifests by directory and file name only. `out/rival-coupling-cc/runs/` has the phases checks, confirm, confirm2, factorial, fit1, fit2, fit3, t2fit1 and t2fit2, with no `sep` and no `floor`. No run file in any phase is named for a seed 41-61 (0 of 1,048). `out/rival-coupling-fadeout/runs/` is empty. No fade-out counted path uses 10-19. |
| Earlier rows | PASS | 1.960 on E2's Delta_T1, the 0.25 SD_R gate, E1 secondary and neighbours non-counted are unchanged. The weak-denominator state is now separate from the stable-gain state. The secondary 3-vector test is implemented with "difference shown / not shown at 21 worlds" wording (scipy 1.17.1 is present). |
| Mechanics | PASS | Seed 0, `ni` 20, through the module-level dispatcher. E1: eligible 304; arms 105 / 84 / 115; post-test completers 282; corpus [67, 90] in both scenarios; 0 non-finite values. E2: eligible 169; arms 51 / 54 / 53; completers 158; corpus [44, 21]; 0 non-finite values. Only counts were printed. |

## Remaining defect

`report_rig` sets `floor_ok = fl.get("E2", {}).get("floor_pass", False)`. A missing `floorE.json`, a floor reported from too few worlds, or an E2 floor cell marked INVALID all become BELOW FLOOR. That state then maps to the counted verdict **INSTRUMENT FAILED (floor)**; I tested the missing-file case. `report_floorE` does not check the world count: it averages whatever runs exist. An INVALID floor should read `UNDETERMINED (eligibility shortfall)`, not INSTRUMENT FAILED. Running `report rig` before the floor is complete would therefore write a false counted verdict.

## Advisory (not blocking)

E2, the primary, has no post-test loss, although the source lost 7 / 6 / 3 before posttest. E1 now models its post-test loss. This is stated as a mismatch (D-E2-4).

## Disclosure (re-check)

- Nothing new from either paper. I opened neither PDF again.
- The manifest names show that the tier-2 refit has started (t2fit1, t2fit2) and has not been confirmed.
- One boolean showed that `box-t2.json` equals `BOX_T2`.
- Amendment 7 mentions a CLI job reporting 282 completers. That is a count, and my smoke test reproduced it.
- I did not open any result value, `out/` JSON, [`PREREGISTRATION.md`](../PREREGISTRATION.md), `traces/` or the programme's private research folder.

## Minimum fix

In `report_rig`, refuse to write a verdict (exit non-zero, as for INCOMPLETE) unless `floorE.json` exists and its E2 cell carries `floor_pass`. Map an INVALID floor cell to `UNDETERMINED (eligibility shortfall)`. In `report_floorE`, mark a design INCOMPLETE unless every plant has all 10 floor seeds.

After that fix, a re-check of that diff alone will do.

---

# Second re-check: Amendment 8

Same verifier and the same blindness rules. The two sections above are unchanged.

- Commit verified: `an earlier commit`. The study files are identical at HEAD.
- sha256 `rival_coupling_fadeout.py`: `ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc`
- sha256 `rival_coupling_cc.py`: `6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab` (unchanged since an earlier commit)
- Read: the diff..dee74aad2 of `rival_coupling_fadeout.py` (AMENDMENT_8, `floor_cell`, `floor_gate`, `report_rig`, `report_floorE`, `selftest`).

## Checks

| Item | Result | Evidence |
|---|---|---|
| Missing floor | PASS | Gate REFUSE. `rig.json` records `verdict: null` and the exit is non-zero. Shown with synthetic stubs. |
| INCOMPLETE floor | PASS | `floor_cell` requires all 10 FLOOR_SEEDS for every plant, so a 9-seed plant reads INCOMPLETE. The gate refuses as above. |
| INVALID floor | PASS | Gives `UNDETERMINED (eligibility shortfall)`. |
| Complete failing floor | PASS | Gives `INSTRUMENT FAILED (floor)`. With latent truth not rising it gives `INSTRUMENT FAILED (plant)`. These are the only routes to INSTRUMENT FAILED. |
| Verdict branches | PASS | All 11 VERDICTS were reached again, and the attrition rule still works in both directions. |
| selftest | PASS | Covers every floor state, including the 9-seed case. |
| D-E2-4 | PASS | E2's lack of post-test loss (142 of 158 post-tested) is now stated as a mismatch. |
| Earlier rows | PASS | Dispatch, tier-2 wiring, the gate, the 1.960 rule and the seeds are unchanged and still pass. |

## Disclosure

- Nothing new was seen. No paper, output or result value was opened.

## Verdict

**FROZEN: the counted run may start from an earlier commit.** The rig refuses to write a verdict until `t2confirm.json` and a COMPLETE E2 floor exist.
