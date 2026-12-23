# Band review: FAM_HALF_X 3 to 1 (D0087)

Written 23 Dec 2026 for the pull request that sets familiarity to fade at the same speed as recall. It changes no band,
target, plant or threshold. It moves release-base outputs, so the fast tier's reference and seed SDs are remade, and it is
reviewed as a change that could move a target.

## The change

| constant | before | after | basis |
|---|---|---|---|
| `FAM_HALF_X` | 3 (judgement, no source) | 1 | the maintainer's decision; Yonelinas 2002, pp. 462-464: comparable forgetting up to about a week, contested over months |

## What the review checked

1. **Full size.** 1,500 learners, spent seeds 0-7, paired, 61 banded targets, on a rule committed before the runs
   (`model/diag/fam_half_1.py`). No target leaves its band. `G1R_pav` comes in by a hair. Four statistics are left out by name in
   the script, and no held-out statistic is stored.
2. **The near miss.** `P13_summer_loss` reads .3515 on the fast tier's one seed, against an upper edge of .35. At full size it
   is .316 at 3 and .317 at 1, in band (D0023). Its 16-seed mean in the fast world goes from .342 to .339.
3. **The release base.** `fast_tier.py --measure-sd` on the 16 spent seeds, then `--update-reference`. The digest,
   155fbc8a8add00ba, does not move: the constant is not in the switch set (as D0076). Every plant is found; 15 of 16 fast
   targets are in band with the one near miss; the CONFIRMED OUT targets read as before.
4. **Known answers and the evaluator's designs.** In D0087. No known answer differs between 1 and 3 on the ten later seeds;
   two small ones did on the first six.
5. **Tests.** No comparison or tolerance is loosened. Where 1 would have hidden a dropped constant, the checks run at 1 and at 3.
   Ten identity tests give their earlier code today's value.

## Verdict

No band is set or changed to make the model pass. The change goes out with a release after 1.2.0.
