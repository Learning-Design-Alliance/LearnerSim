# Fresh-eyes audit: OBS_B_RATIO counterfactual, levels 1–4

Saved verbatim by the main blocker agent from the auditor's report (cloud session an earlier session,
6 Nov 2026, read-only, brief with pasted inputs, PROCESS 28/36). Response and re-check: Addendum 1b of
the observation-model study and reviews/2026-11-06-obs-bratio-audit-recheck.md.

---

Auditor: a fresh-eyes agent with no part in the work (PROCESS 28). The audit was read-only: nothing was committed or edited, and no patterns.py run or arm output was opened. The only thing run was one small world build (N_LEARNERS=50, seed 0, f1occ switches) at the default, at OVERRIDE .61 and at OVERRIDE 1.25. Its scratch files are in the auditor a working copy.

## Rules, written before looking

- **L1 Target.** Each named row must have an estimand that reads item difficulty or test reliability, traced to its computation in patterns.py. Any row that does so, and that flight 1 counts under the f1 switches, must be either named or banded in the verdict. If such a row is left out of the verdict, the verdict does not answer.
- **L2 Harness.** OBS_B_RATIO, set through OVERRIDE, must reach every place an item difficulty is drawn. No difficulty draw may be a hard-coded literal. The arms must use the same standard-normal draws, so that only the scale changes. The seeds must be independent in what the reader treats as independent. The positive control's predicted sign must follow from how P8_rel_pre is computed.
- **L3 Arithmetic.** The realised SDs must match the formula at .61, .95 and 1.25. The overridden value must be a float read at call time. The SE and the 2 SE rule must be computed as registered, with the sign kept.
- **L4 Code.** The stat lookup, the in-band test, the flips, the verdict order and the gate must all do what the registration says. OBS_B_RATIO=.61 through OVERRIDE must be identical to the default. Any change to the code since the stored f1occ outputs were made must be accounted for.

## L1 Target

1. **The named rows do read item difficulty (confirmed).**
   - `D1_trap` and `D1_interactivity` (`patterns.py:488-502`) regress the empirical first-attempt logit difficulty of the build items on trap, size and MC.
   - `LC_rho` (`patterns.py:1034-1050`) is a rank correlation between item level and empirical difficulty.
   - `P8_pre_post` (`patterns.py:2326`) correlates two random-form `test_score` sittings, so it reads test reliability.
   - `P8_rel_pre` and `P8_rel_post` (`patterns.py:204-212`, `2270`, `2329`) and `P8_pre_post_dis` (`2330`) are reliability rows.
2. **Problem: LC is read on the wrong key and against the wrong band.**
   - These arms run with `patterns.HARNESS_1104=1`. Under that switch the LC verdict reads `LC_rho_cr_mid` with STAGED_OFF_AGE_1's sign band (0, inf) (`targets.yaml:7576`, `targets.py:148`, `targets.py:291`, `score_flight1.py:207`, `score_flight1.py:306`).
   - The reader reads `LC_rho` against its superseded targets.yaml band [[sealed], [sealed]].
   - `LC_rho_cr_mid` is not in targets.yaml, so the reader never reads it at all.
[sealed] **Problem: `P8_pre_post_dis` is named but has no band in the reader.**
   - Flight 1 counts P8 on `P8_pre_post_dis` against the blind band [[sealed], [sealed]] (`score_flight1.py:70`, `score_flight1.py:208-211`).
   - The reader looks up bands only in targets.yaml (`traces/obs_bratio_cf.py:105`), and `P8_pre_post_dis` is not there. So it is treated as report-only and its in-band reading can never produce `B_RATIO DEPENDS`.
   - `P8_pre_post`'s own band [[sealed], [sealed]] is the not-counted counterfactual (`score_flight1.py:287`).
   - The consequence: the counted row that depends most directly on reliability is outside the verdict. The verdict could read ROBUST while the flight-1 P8 reading flips.
4. **Other rows that read difficulty or reliability are never seen**, because they are neither named nor in targets.yaml:
   - `OCC_rt_same`, `OCC_rt_week` and `OCC_retest_drop` (random-form reliability; `patterns.py:215-226`)
   - `P12_*` (`patterns.py:1924-1953`; reads `delta_item`)
   - `IAFM_theta*` and `IAFM_delta*`, which are counted under the STAGED_HELDOUT_1 bands (`score_flight1.py:198-199`)
   - Rows that are in targets.yaml and read `test_score` (P2_achievement, P8_pre_gain, P3_d10, LA_*, LB_ratio, LE_d, AT4_r, C4*) are covered by the "every row that moves or flips" sweep. That is adequate.
5. **Band source.** Every targets.yaml band equals `targets.current()` (0 mismatches over 142 entries, checked). But flight 1 counts some rows on overlay bands (STAGED_HELDOUT_1, FloorNullBand). The reader does not use those.

## L2 Harness

1. **OVERRIDE reaches every item-difficulty draw.** OBS_B_RATIO reaches:
   - the build items (`world.py:911-916`), both short items and composites;
   - `test_score` fresh items (`world.py:2510`) and fixed forms (`world.py:2517`);
   - `parallel_rel` and `occ_retest`, which call `test_score` with form=None;
   - P12, D1 and LC, which read `w.delta_item`;
   - trap items, which are a subset of the build items (`patterns.py:1294`).

   No item-difficulty draw is a literal. The 0.6 at `world.py:2525` is effort noise. The 0.7 at `facts.py:59` is the difficulty of retrieval facts in P9/SP1f, a separate construct outside OBS_2PL. That is a note, not a defect. `patterns.py:1438` and `1694` (HC1 confidence) read `delta_item` but ignore `item_a`. They are reached by the change, and are outside scope.
2. **The arms are paired: only the scale changes (verified).** Every difficulty draw is `rng.normal(scale=s)`, which consumes the same number of draws whatever `s` is. In the build check:
   - composite items at 1.25 vs .61 differ by a constant ratio of 2.04918 = 1.6/.7808;
   - within-component differences of the short items differ by 2.18019 = 1.5716/.7209;
   - `item_a`, `item_trap`, `item_mc` and `item_level` are identical across arms.

   After build, learner trajectories diverge as the model intends.
3. **The seeds are not fully independent for fixed-form rows.** Fixed forms seed from `default_rng(form)` (`world.py:2516`, `2519`, `2541`, and the RESP_PERSIST branch). That stream is the same across seeds, so the 5 seeds share one form's items. For those rows (LA, LB, LE, Z1, AT5, IL1 and others), the across-seed SE leaves out item-sampling variance. A "moved > 2 SE" flag on them speaks to that one form. The rows the verdict depends on most (P8_rel, P8, D1, LC) use per-seed or per-learner draws, so this is a note.
4. **The positive control's direction follows from the code.**
   - `parallel_rel` gives each learner their own fresh random items (form=None). Each learner's score therefore carries item-sampling variance of the mean difficulty, about σ_b²/40, which grows with σ_b. More items also sit far from ability, and under 2PL/3PL those items carry less information. Both effects lower the correlation between forms, so P8_rel_pre should fall.
   - A fixed form would share the item difficulties between its two sittings, and the prediction would be weaker. That case does not apply here.
   - Smoke check (N=50, day 200, one seed; descriptive, not a floor): r went from .511 to .451.
   - Limitation: the control certifies that the change reaches only the `test_score` path, not the build items. The build check above covers the build items.

## L3 Arithmetic

- .61 × 1.28 = .7808, and the item term is √(.7808² − .3²) = .7209.
- .95 × 1.28 = 1.216, and the item term is 1.178.
- 1.25 × 1.28 = 1.600, and the item term is √2.47 = 1.5716.
- Realised values from the build check match:
  - `obs_item_sd()` returned .72087 / .7808 at .61 and 1.57162 / 1.6 at 1.25.
  - Sample SDs were .790 and 1.601 for short items (component term included) and .771 and 1.579 for composites.
- `apply_overrides` (`world.py:2670-2681`) casts to `type(old)`, which is float for OBS_B_RATIO. It runs at import (`world.py:2739`), before `build()`. `obs_item_sd` reads the module global at call time.
- The SE is `std(d, ddof=1)/√5` on paired differences (`traces/obs_bratio_cf.py:110`). The control test is signed: `mean < −2 SE` (line 129). That matches the registration.
- Note: 2 SE at df=4 is a loose threshold (t₀.₉₇₅ = 2.78), and "moved" is flagged across about 140 rows × 2 arms without correction. "Moved" should be read as a screen, not as findings.

## L4 Code

1. **Stat lookup is correct.** `stat()` (`traces/obs_bratio_cf.py:69-76`) reads `d["stats"]`, which is where patterns.py writes them (`patterns.py:2484`).
   - Note: a NaN passes `isinstance` as a float. A banded row that is NaN in one arm only would register a spurious in→out flip and could produce DEPENDS. NaN should be reported, not banded.
2. **The in-band test may not be flight 1's rule.** The test is "5-seed mean inside the band" (`traces/obs_bratio_cf.py:112-113`), while flight 1 counts on 4 of 5 seeds in band (`score_flight1.py:209`, `219`, rule band, k=4). The registration's phrase "in-band reading" does not say which is meant. It needs to be stated.
3. **Verdict order is correct.** NOT REACHED is decided first and blocks any DEPENDS read. DEPENDS and ROBUST are then decided only on `obsb125` flips, as registered.
4. **Gate weaknesses (notes).**
   - `tracked()` uses `git ls-files --error-unmatch` (line 32), which passes for a file that is staged but not yet committed.
   - The gate also reads the working-tree copy of the audit, not the committed one.
   - `re.search(^AUDIT VERDICT:)` takes the first matching line, so the saved audit must contain exactly one such line. This report does.
5. **.61 through OVERRIDE is identical to the default (verified).** Over the build's `delta_item`, `item_a`, `item_trap`, `item_mc` and `item_level`, the bytes are identical, and the parallel r is identical (.5114).
6. **Code changed after the f1occ outputs were committed, harmlessly.** The stored f1occ outputs were committed in an earlier commit (6 Nov 12:46). The only later change to world.py, patterns.py, response.py, open_tasks.py or iafm.py is, which adds `HARNESS_IL3Q` (default 0, draws nothing new). The integrity check should therefore return True unless the code changed before an earlier commit without being recorded, or the iAFM fit is not deterministic (traces/iafm_determinism.md). If it does mismatch:
   - the paired contrast is not invalidated, because all 15 arm runs are fresh and paired with each other, provided they run from one commit (the jobs file pins no commit, so record it);
   - only the claim "obsb061 is the scored f1occ" is lost;
   - a mismatch confined to the IAFM_* keys should be put down to before anything else is suspected.

## What must change before any arm is read

This is a change to the reading rule only. No arm needs to rerun, because every statistic involved is already in the outputs under these switches. It has to be written as an addendum before any arm is read:

[sealed] Band `P8_pre_post_dis` on [[sealed], [sealed]].
[sealed] Read LC on `LC_rho_cr_mid` with the band (0, inf), keeping `LC_rho` as report-only.
3. Add `IAFM_*` with their STAGED_HELDOUT_1 bands, and `OCC_rt_*` as report-only.
4. State whether the in-band reading is the 5-seed mean or flight 1's 4-of-5 rule.
5. Report a NaN in any arm instead of counting it as a flip.

AUDIT VERDICT: BLOCKING - reading rule only (no arm reruns): the verdict omits flight 1's counted difficulty/reliability rows — P8_pre_post_dis has no band (needs [[sealed], [sealed]]) and LC is read on LC_rho_cr_mid with band (0, inf) instead of LC_rho's superseded band; also add IAFM_* (STAGED_HELDOUT_1 bands), say whether in-band means the 5-seed mean or flight 1's 4-of-5 rule, and treat NaN as not read; register all of this as an addendum before any arm is read
Bears on: observation-model;
