# Band review: R401_SDF 2 to 3 (D0082)

Written 22 Dec 2026 for the pull request that adopts the same-day failure rule's third form. It changes no band,
target, plant or threshold. It changes the release base's switch set, so the base digest, the fast tier's base file
and the seed SDs are regenerated, and it is reviewed as a change that could move a target.

## The change

| switch | before | after | basis |
|---|---|---|---|
| `R401_SDF` | 2 (D0029) | 3 | `diag/row401sdf3_shown.py`, registered before it ran; Pashler et al. 2005 Fig. 2's order as a known answer |

## What the review checked

1. **The rule against its sources.** FSRS-6's same-day Again rule (py-fsrs 6.3.3 scheduler.py l. 269-284, 697-714) is
   kept as the rule for a failure with the answer shown; only its floor is new: the engine's own failure without the
   answer (S x FAIL_FRAC). The floor's direction is Pashler et al. (2005) Fig. 2 (correct-answer feedback after an error
   beats no feedback at one week); no number is taken from the paper.
2. **The registered test.** NULL and FLOOR pass; P9_testing in band on 6 of 6 seeds with its plumbing; KA-C08 inside
   its source band; no known-answer verdict changes; no banded target leaves its band; non-inferiority holds in every
   stratum; Pashler's order holds on every seed; the hole's route is closed on every seed
   (`model/diag/out/sameday-failure-shown/report.md`).
3. **The release base.** Every full-world statistic is identical to the release form's on six seeds.
   `fast_tier.py --update-reference`: the reference file is byte for byte unchanged (IDENTITY 468 scalars exact,
   PLANTS found, TARGETS 16 of 16); only `checks/reference/base.json` changes, with the digest. `fast_tier.py
   --measure-sd` was rerun on the 16 spent seeds for the new digest: every seed's fast targets equal the earlier
   values exactly, so `checks/fast-targets-sd.json` changes only its digest. `fast_tier.py` then passes on the new base.
   `mechanism_map.yaml` gains `_r401_sdf` among FAIL_FRAC's readers (form 3 reads it), and the explorer is rebuilt.
4. **Tests.** `checks/test_feedback_type.py` passes with I6b and I8 turned to the new base and form 2's reversal kept as
   a leg; the hole `feedback-same-day-reversal` is removed from `model/evaluator/levers.yaml`.
5. **Held-out values.** No held-out statistic was read or written: the diag's job records stayed in scratch, its report
   skips the held-out keys, and `tools/check_sealed_values.py` passes.

## Verdict

The change follows the registered rule and its sources. No band is set or changed to make the model pass. It goes
out with the next release.
