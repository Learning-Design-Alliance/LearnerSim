# Band review: V8E_PHI_U .975 to .976 (D0076)

Written 16 Dec 2026 for the pull request that corrects `V8E_PHI_U`. It changes no band, target, plant or check. It does
regenerate the fast tier's reference and seed SDs, because a release-base output moves, so it is reviewed as a change
that could move a target.

## The change

| constant | before | after | basis |
|---|---|---|---|
| `V8E_PHI_U` | .975 | .976 | Lazarides et al. 2019 Table 2, within-class support G5 to G6, r .41; .41^(1/36) = .97554, rounded once |

## What the review checked

1. **The value against its source.** r .41 is in the learning-wiki record `lazarides-2019/support-g5-g6-r-student`
   (Table 2). 36 weeks is the school year the v8e registration used. .41^(1/36) = .975539, which rounds to .976 at
   three decimals. The earlier .975 was a second rounding of .9755.
2. **The release base.** `fast_tier.py --update-reference`: BASE c6e49e9e1f3fa037 (unchanged), IDENTITY 468 scalars,
   PLANTS found, TARGETS 16 of 16. `fast_tier.py --measure-sd` was rerun over 16 spent seeds, and the means and SDs
   in `checks/fast-targets-sd.json` were written from it.
3. **Fast targets.** Every fast target stays in band. The three CONFIRMED OUT targets are unchanged: C4S_gap, C4S_top
   and M4N_isolates. C4S_bottom now sits inside its band on the reference. The largest moves in the 16-seed means:
   - P9_testing: .391 to .352
   - NWi_wicked: 1.530 to 1.730
   - H1_top: .413 to .391
   - P2_achievement: .773 to .768
4. **Other release-base outputs (seed 0).**
   - P2_self_concept: .155 to .138, below its current band (.15 to .60). The emergent-pattern check P2 therefore fails, and the verdict reads 0 of 4 patterns, where it read 1 of 4. P2 is not a fast target. The move is on one seed of 500 learners, and its 16-seed mean was not measured. The next monthly validation reads it on its own seeds.
   - NWi_wicked: 1.205 to 2.340.
   - AT2_r: .370 to .407.
   - AT5_bottom: .116 to -.015.
   - V8E_C2_class_support: .632 to .614.
   - V8E_stab_value: .658 to .653.
   - v5b's H1 and v5d's W1 now pass.
   - v5c's M1 is now reported as sealed.
5. **Identity tests.** Four tests compare a switch's off setting with code written before this change, so with
   V8E_PHI_U at .976 they failed although the switches are unchanged: MNEMONIC, ANX_DEMAND, ATL_GROWTH and POS_DRIFT.
   As D0029 did for its keys, `checks/earlier_defaults.py` now holds `BEFORE_D0076` (V8E_PHI_U .975), and these four
   tests set it on the current module before their identity legs. "Off" then means the switch's own change only. All
   four pass, as does every other test in `.github/workflows/ci.yml`, run locally. No threshold or comparison changes.
6. **Held-out values.** No sealed key's value was read. `check_sealed_values.py` and `seal_bands.py --check` pass.

## Verdict

The correction follows the source. No band is set or changed to make the model pass. The change to P2 is reported, not
corrected. The change goes out with the next release, 1.3.0.
