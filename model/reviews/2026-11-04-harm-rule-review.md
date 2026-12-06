# Harm rule: independent review (3 Nov 2026, Denver)

Existing outputs only (seeds 32–56: five base re-runs, five candidates, their arms); `traces/harm_rule_review2.py`,
`traces/harm_rule_review3.py`. Recomputed pass rules reproduce the stored verdicts on all 25 base seeds.

## 1. The current rule

**Only seven patterns can false-alarm**: LC (.48 pooled pass rate), AT5 (.56), N2 (.56), G3 (.72), G2 (.80), NW-i (.84), IL3 (.88).

**The unpaired null is biased upward, by about 2×.** Same-seed arms track each other (median within-batch r +.66
base vs candidate, +.76/+.80 candidate vs h30/h78; pass φ +.33 to +.54). Resampling 5 + 5 of the 25 base seeds unpaired
gives P(any credited harm | no effect) = **.49** (orchestrator 9/20). Paired null (candidate seed = ρ × its base
seed's deviation + √(1−ρ²) × an independent seed's, one mix for all statistics):

| ρ | current | (b) base ≥ 4/5 | k 1.5 | k 2 | k 2.5 | k 2 + proximity gate | (c) 10 seeds, counts |
|---|---|---|---|---|---|---|---|
| 0 | .48 | .28 | .30 | .12 | .06 | .05 | .28 |
| .50 | .33 | .14 | .14 | .07 | .05 | .05 | .11 |
| .66 | **.26** | .10 | .10 | .05 | .04 | **.04** | .07 |
| .80 | .19 | .05 | .06 | .05 | .04 | .04 | .04 |

At ρ ≈ .66 a no-effect candidate is vetoed about one batch in four; over five batches P(≥ 1 false veto) ≈ .78.

**Power** (shift planted toward the edge in the fragile statistic, ρ .66, P(harmed | carried)): AT5 .44 / .67 / .96
at 1 / 2 / 3 SD; LC .90 / 1.00 / 1.00; G2 .14 / .59 / .96; NW-i .27 / .67 / .96.

**A scorer bug that inflates the null.** LC's verdict reads `LC_rho_cr_mid` under HARNESS_1104 (on for every counted
batch), but `deciding_keys("LC")` returns `LC_rho`, which sits 17 SD outside the band. LC is never edge-sitting,
though on its real statistic it sits 0.25 SD from its edge. LC gives 6 of the 10 unpaired alarms. `unit_key` fixed
Z1 only; `_gate_stats` has the same fault. No past verdict turned on it.

## 2. The proposed continuous rule

**As proposed it vetoes every candidate.** On the past five, P1 (+3.9 to +12.8 SD) and P13 (+3.7 to +5.5 SD) exceed k
2.5 in every batch, and G3, G2, N2 or AT3 in most. All pass 5/5 deep in band: a between-seed SD measures change, not
harm (G3 shifted 3 SD still passes 1.00; flagged .93).

**With a proximity gate it works**: harmed if the paired shift toward an edge exceeds k SDs (floor = SD of paired
differences) **and** the candidate's pooled mean ends within one base SD of that edge, or past it. Paired null at k 2: .04–.05 (the floor is the count fallback). Power at
ρ .66: AT5 .08 / .56 / .96, LC .04 / .51 / .96, G2 .03 / .41 / .96, NW-i .04 / .52 / .97 at 1 / 2 / 3 SD; N2, G3 correctly 0.

**Orderings and patterns with no band.** ORDERINGS are gated (edge 0); IL3 is missing from ORDERINGS;
NW-h, P11, B2r, PS4 have no gate statistic, so counts still decide them.

**Gameable as written.** G2's verdict reads `G2_heavy`, which is in doubt and gated nowhere, so a candidate can move
G2_share away from its edge and break G2 through G2_heavy undetected.

**Past verdicts (information only; they stand).** Gated at k 2: no harm in r5, r6, r7, c1 or c2. c2 would not have failed on harm. At k 1.5, c2 fails on AT5 and G2.

## 3. Alternatives

- **(b) veto only at base ≥ 4/5:** null .10 at ρ .66, with no extra runs. It drops fragile patterns rather than
  judging them (3-SD power: AT5 .38, LC .26).
- **(c) 10 seeds:** counts null .07, power about the current rule's (AT5 .25 / .66 / 1.00). Cost: twice the runs and seeds per batch.
- **(d):** .26 per batch.

## 4. Other problems

- **The carried list and edge-sitting status are themselves seed noise.** LC is carried in 2 of 5 batches and AT5 in 4.
  On the pooled base AT5_d sits [sealed] SD from its edge, so it is edge-sitting; on c2's own base (SD [sealed]) it was not,
  so the count decided. Pooled, c2's AT5 (+1.6 < 2) would not
  have vetoed. Fix list, classification and base SD (4 df) from the pooled base re-runs.
- **Multiple comparisons.** About 20–22 carried patterns are judged, not 40, but only the seven above can fire. Size k on the family rate, as above.
- **Correlated patterns.** One fragile statistic (AT5_d with AT4, G2 with G3) can trip two vetoes. The family null keeps the joint structure.

## Verdict

Adopt the **continuous rule with the proximity gate, at k = 2**, from the next registration. It needs:

1. LC read on `LC_rho_cr_mid`, in `deciding_keys` and in `_gate_stats`, and IL3 added as an ordering.
2. Every statistic a pass rule reads gated (G2_heavy), or a pooled-outside-band veto on each one.
3. A count fallback for NW-h, P11, B2r and PS4.
4. The carried list, the edge-sitting classification and the base SDs fixed from the pooled base re-runs.

Do not use k 1.5: it doubles the false alarm (.10 ungated) for about 0.3 power at 2 SD. Re-check: selftest cases
for the gated rule (direction, away-from-edge, ordering flip, G2_heavy); this null re-run with the fixes in.

**What it will not fix.** Power at a 1 SD shift is ≤ .08, so several small moves toward edges pass unnoticed. It does
not touch calibration rows (c1 failed on TE1) or the H-match rule (r5, r6). Five seeds remain the binding limit.

**§10.** This change is prompted by c2, so it does not serve c2. The verdicts of r5–c2 stand, including c2's NOT ADOPTED
on seeds 52–56. k is sized on base re-runs alone, robust for ρ .5–.8. The c2 stack can come back only as a redraft on fresh seeds, and its registration must state the counterfactual
verdict under the old rule.
