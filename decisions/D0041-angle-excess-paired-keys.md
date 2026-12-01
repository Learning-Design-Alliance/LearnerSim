# D0041 Well-defined keys beside four statistics an emulator could not learn

Recorded 1 Dec 2026. Proposed and tested by the programme's structural search (an agent), from a code review of the
statistics its emulators could not predict; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Every
new key sits beside the old one, which is unchanged.

**Why, per statistic.**
- **BF2_ratio** (`explore_selfconcept.stats`): the mean context coefficient over the mean individual coefficient. The
  individual coefficient crosses 0 where `V8E4_ES` (self-concept's direct effect on performance) is below about -0.1,
  inside the range a calibration varies it over, so the ratio has a pole in the input space (individual coefficient
  negative in 7.4% of 2,310 design runs).
- **DC3_far_ratio**: a mean over four domains of per-domain ratios to the matching path, which crosses 0 for the same
  reason; one domain can send the mean anywhere.
- **P7_item_ratio**: a3 / a01 divides by the short-lag advantage, which is harness drift (about .02) when item memory
  is off, so the ratio of two artefacts swings in sign.
- **LD_high**: a between-arm difference of about 750 against 750 learners on an effect near 0, standard error about
  .052, the whole of its spread across settings.

**Decision (new keys).**
- `BF_ind` (the denominator) and `BF2_angle` = atan2(context, individual), wrapped to [-5pi/4, 3pi/4). Its tangent is
  BF2_ratio wherever the individual coefficient is positive, it is continuous where that coefficient crosses 0, and a
  ratio band (r1, r2) on a positive denominator is exactly (atan r1, atan r2) here.
- `DC3_far_angle` = atan2(mean far path, mean matching path), wrapped to [-3pi/4, 5pi/4).
- `P7_item_excess` = a3 - .20 a01: the band a3 <= .20 a01 as the linear contrast it is (the band is excess <= 0).
- `LD_high_paired` and its SE (`ld_paired`): every learner practises the component in recall on one branch and
  recognition on an identical copy; common random numbers remove most between-learner variance (SE about .011 at
  1,500 learners, .013 at the fast tier's 500).
- DC3_near_ratio gets no new key: its mechanism (`V8E2_C`) is 0 and not varied, so it is a check, not a fit target.

**Test.** The new keys use no draws from the main world (the angle and excess are arithmetic; `ld_paired` runs on
branches), so no existing statistic moves. On the 2,310 design runs of the programme's first calibration wave, the
denominator `BF_ind` is predictable from the inputs (held-out R^2 .78), where BF2_ratio was not. On two default seeds
`LD_high_paired` is -.005 and -.023: the model may fail LD_high's sign band, which the noise hid; replicates will say.

**Checks.** Fast tier, reference regenerated: three statistics added (P7_item_excess, LD_high_paired,
LD_high_paired_se), none changed or removed (the self-concept keys are a separate readout, smoke-run at 500 learners).
RULE, BASE, IDENTITY (422 of 422 exact), PLANTS, TARGETS 43 of 43 pass.
