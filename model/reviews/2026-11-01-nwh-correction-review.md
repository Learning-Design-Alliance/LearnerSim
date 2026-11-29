# NW-h harness correction: combined stub + evidence review (PROCESS §10 "Review scaled to risk")

**Reviewer:** independent, blind to the drafting. **Reviewed:** stub, evidence 
(`out/NWH-CORRECTION.md`, `traces/nwh_correction_evidence.py`), audit and its PREREGISTRATION entry
, PREREGISTRATION l. 273–277, v8e5 result, v8f screen; K2 §2.5, §13 and the candidate-pattern list (l. 340, 377);
`open_tasks.py` NW-h block, `patterns.py` l. 2178, `score.passes`, `consolidate.diagnosticity`. A read-only probe of the
stored keys (scratch, uncommitted; same files and exclusions as the evidence script, all seeds < 28) checked the factor.
No run, no code edit, nothing under the programme's private research folder, no seed ≥ 32 (none exists in `out/`).

**Verdict: ADOPT WITH CHANGES.**

## Rulings

**(1) Reading of "not behind at round 30 on K = 0".** The defect is real. K2 (l. 377) predicts "the reverse or no
difference on K = 0 tasks", from general NK knowledge (single peak that local search finds; K2 caveats l. 353–355), not
from Lazer & Friedman's data, which was read at abstract level. In the harness both networks share the landscape and
start, so the K = 0 difference is zero plus noise: base (20 seeds) flat_late +.0001 ± .0006, against wicked_late
−.0082 ± .0029. `≥ 0` turned "no difference" into a sign test on noise (old base 12/20).
- The ½ is a constant, but not a tuned one. It has a reading that should be recorded: the midpoint between the two
  outcomes the row distinguishes ("no difference", 0, and "the rugged deficit", wicked_late), so the check asks which one
  the K = 0 difference is nearer. It is also inert: on the base, the current ablations, v8e5, v8e5-q0 and both screens,
  every verdict is the same for any factor in [.3, 1]. Below .3 the first changes appear (at .25: v8e4 and v8e4-es0
  seed 17, v8e5-q0 seed 27, base-prev8e/prev8e2 seed 0). Between .5 and 1 only two one-seed sensitivity arms change.
- A seed-noise equivalence margin is worse. Calibrated on the noise that is the whole signal, it fails about α of
  seeds by construction, a weighted coin. At 2 base SDs (.00125) it would fail base seed 1 (−.00126).
- "Both networks reach the optimum" is the most direct form of the source's reason, but it is not in the stored keys
  and needs a harness change and new runs. The relative rule gives the same verdicts, so it is not required.

**(2) Symmetry.** Where wicked_late < 0, the new rule is strictly weaker than the old (`fl ≥ 0` implies `fl > wl/2`), so
a pass→fail change is impossible by construction. The one-way table is a logical consequence, not a sign of selective
reporting, and every committed full-size arm (487 tags) was recomputed. That is symmetric scrutiny. The honest cost is that
**NW-h becomes insensitive.** Under the new rule it fails in 17 of 721 runs, all one-seed sensitivity arms plus
no_state-prestep3 seed 1. Every failure comes from the wicked half: either a wicked sign fails, or wicked_late is within
.0015 of 0, where the ½ rule shrinks back to a sign test. Base 5/5 and every current ablation 2/2 give the label
"insensitive" in `consolidate.diagnosticity`. NW-h's "diagnostic" moves (space_v7f−, no_coupling−, no_known−,
no_attribution−) were all from the coin flip. What is left is the wicked half, which is "close to built in"
(PREREGISTRATION l. 276): a plumbing veto like N1. **Yes: STATUS and the diagnosticity count must call it insensitive.**
The credited-and-diagnostic count drops from 2 to 1 (G3).

**(3) §10 and v8f.** The correction does not breach "corrections prompted by a candidate do not serve that candidate",
for four reasons:
- It came from the standing audit's reading of the base and ablations. The audit disclosed its prompt and ruled on
  all 23 patterns.
- The rule cannot have been tuned to v8f, because v8f's screen passes 5/5 for any factor in [.3, 1].
- v8f is already being redrafted on a new base (after C4's error model), which makes it the next registration.
- It changes no verdict: v8e5 stays NOT ADOPTED (AT4, inherited), and the v8f screen stays NO-GO as recorded.

It does serve v8f in effect, though. With C4 and KP-b not credited and NW-h corrected, **none of the screen's three
harms vetoes any longer**, and §10 says "a candidate whose adoptability depends on corrections made after its
exploration began is redrafted, and its registration states the counterfactual verdict under the old rows". So v8f's
re-review must carry the disclosures in B3.

## Blocking

- **B1. Record the factor.** The PREREGISTRATION correction entry states the ½ with its midpoint reading and the
  invariance result above. It also states the date, that the audit prompted it, that it applies prospectively, and that
  the earlier verdicts stand.
- **B2. One place, and the label follows.** NW-h is re-scored from stored keys in the single function that
  `score.passes`, `consolidate.diagnosticity` (which reads the stored check strings, not `score.passes`) and `status.py`
  all use. `patterns.py` l. 2178 is changed for new runs. Without this, regenerated STATUS keeps "diagnostic". Then
  STATUS and DIAGNOSTICITY.md are regenerated: NW-h becomes insensitive and credited-and-diagnostic becomes G3 only.
  Add a selftest that reproduces the evidence counts (base 20/20; 403 changes).
- **B3. v8f re-review disclosure.**
  - NW-h is reported under both rules. The counterfactual verdict under the old rule is stated.
  - Each of C4, KP-b and NW-h, its earlier harm, and the decision that removed its veto are named.
  - All three decisions loosened the screen in the value series' direction.
  - v8f's NW-h pass counts as no evidence.
  - v8f-screen NW-h keys were read before the stub.
- **B4. Fix the record.** says flat_late is "within ±.001 of 0 … in the v8e5/v8f screens". That is false:
  screen-v8f seed 2 is −.0018, screen-v8e5 seed 4 is +.0014, and the same sentence gives base −.0013.
  Restate it as "|flat_late| ≤ .0027 in every committed run (≈ 3 base SDs)".

## Non-blocking

- N1. Add a `seed < 32` guard to the evidence script's glob before 32–36 exist.
- N2. When NW-h fails with wicked_late within noise, report the cause as the wicked half, not the K = 0 half.
- N3. Same-family scrutiny of the wicked sub-checks: they are also sign tests, but resolvable (late −.0082 ± .0029,
  early +.0117 ± .0038, about 3 SD). They pass in every base, ablation and decision run. No change.
- N4. If the harness is touched again, store each network's share of classes at the K = 0 optimum (the direct form).
- N5. Every audit outcome so far loosens the value series' screen. Each one stands on its own evidence, but the
  phase plan's discriminating targets (strategy notes) are now what keeps the screen from being empty.
