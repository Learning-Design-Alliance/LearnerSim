# Review: rule 3 (H arms must match the candidate's no-harm outcome)

David. Existing outputs only (seeds 0–4, 32–41); no simulation run; seeds 42–46 untouched.

## 1. False-alarm rate of rule 3

**Noise source.** The runs are deterministic: same-configuration tags agree on every key (seed 0: base-s2, -s2h, -s2i and base-ph, 354/354). Run-to-run noise is zero; an H arm's noise is trajectory divergence once a constant changes. Within-seed correlation of pass/fail between candidate, h30 and h78 is ρ ≈ .13 (probit ML, 14 fragile pattern-batches; 95% ≤ .38).

**Where the candidate is fragile.** Per-seed pass rates pooled over the three arms: r5 AT4 .53, G2 .80; r6 AT5 .40, G2 .73, NW-i .80.

**Estimate under a null H** (ρ .13):

| Batch | One arm differs | Either arm | Either arm, candidate unharmed |
|---|---|---|---|
| r5 | .56 | .75 | .67 |
| r6 | .61 | .79 | .83 |

Across ρ 0–.38 the last column runs .60–.86. Observed: 3 of 6 arm comparisons differed (r5, r6, screen). **Rule 3 refuses a null-H candidate about 70–80% of the time on these batches.** The cause is candidate fragility.

**Caveat.** The candidate passes more fragile cells than either arm (14:4 and 17:6, sign p ≈ .03). Mostly r6; cells cluster by seed. The other constants were co-fitted at H 42, so a small real cost away from 42 is plausible. If so, the rates above are upper bounds.

## 2. A robust replacement

**Proposal.** An H arm differs only if (a) its harm verdict on a credited pattern differs from the candidate's, **and** (b) the arm − candidate paired mean shift (5 seeds) on one of that pattern's deciding statistics or orderings (for AT5, bottom − top) exceeds **2 base SDs** in the harm's direction. Floor the denominator at the pooled within-seed arm SD: r5's AT5 bottom − top base SD is .013.

**Error rates** (statistic-level Monte Carlo):
- False alarm: r5 ≈ .00, r6 ≈ .05 (at k = 3: .00 and .01).
- Miss, for a real shift toward the edge on the most fragile statistic: .31–.51 at 2 SD; ≈ 0 at 3 SD. A 1-SD shift is flagged ≤ .05 of the time.
- Rule 3 on the same model cannot separate a 1-SD shift from the null (r6: .59 against .24).

**Report only.** None of the four observed differences passes (b). The largest shifts are AT4_r −[sealed], AT5 ordering ≤ [sealed] and G2_partial [sealed]. r5's AT4 difference also came from the old [sealed]–[sealed] band: h78's AT4_r is positive on all 5 seeds, so it passes r6's sign check.

**Rejected: excluding patterns the base passes on ≤ 3 of 5.** This removes r6's AT5 and G2 but not r5's AT4 (base 5/5, candidate .53). The fragility belongs to the candidate, not the base.

## 3. Is H's range sourced?

- **H 42 is sourced, weakly.** Design review F5 takes K40 §4.1 (Arens 2019: value's slow part ≈ .55 a year, derived, one sample) and Paschke's one-year carry-over .59 (SE .17). At 36 updates a year, H = 36 ln 2 / −ln φ ≈ 42–47.
- **30 and 78 are not sourced.** 78 is the superseded design-note judgement ("half-life 1.5 years" = 78 weeks); I found no basis for 30. They imply annual φ .44 and .73.
- **K40's derivation needs correcting.** T .33, φ .55 does not satisfy the stated form T + (1 − T)φᵏ, which predicts r(1) = .70 against .559. It is an exact three-parameter fit, T + (r₁ − T)φᵏ⁻¹. The stated two-parameter form gives φ .29 (H ≈ 20). Resampling Arens's grade intervals puts 36% of draws outside (0, 1), and the inner half of the rest spans H 17–58. Paschke ± 1 SE spans H ≈ 29–91.

**Conclusion.** 30–78 is an arbitrary bracket lying inside the source's uncertainty. The source does not support anything narrower.

## 4. Verdict

From the next registration only (r5 and r6 stand as NOT ADOPTED):
- **Replace rule 3** with the shift-gated match in §2 (k = 2 base SDs, with the SD floor).
- **Keep the H arms at 30 and 78**, relabelled as a judgement bracket inside the source's uncertainty (Paschke ± 1 SE ≈ 29–91). Do not narrow it.
- **Flag K40 §4.1's φ derivation** for correction.
