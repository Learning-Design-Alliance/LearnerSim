# v8e6: value–self-concept coupling at the model's age (draft, before any seed 32–36 run)

## 0. Stub
`reviews/2026-11-01-v8e6-counted-tests-stub.md`: (VS6) and amendment 1 (first-difference estimator),
each committed alone. Exploration (`v8e5_explore.py`, `hm_motivation.py`) computes calibration rows only; `v8e6_stats`
(VS6) is computed by no exploration; `value_units_explore.py` stubs it.

## Problem
v8e5 (NOT ADOPTED, 23–27): AT4 and NW-h harmed, inherited from the value series, which decoupled value from self-concept
(latent .39). The old base passed them with r(β, value) .94; K39 sizes the young coupling at latent .64–.80. Raising w_B
alone broke value stability, ach → value and r(SC, pre); each turned out to be a target or harness mismatch, corrected
before this registration and recorded as prompted by failures:
- value stability .31–.42 was ages 7–8 over two years → .43–.80 at ~10 over one year (K40);
- ach → value omitted the source's general-ability control → controlled by a readout of `b` (Garon-Carrier 2016);
- r(SC, pre) .35–.45 was a judgement → .29–.46 by the rule, set by a blind reviewer; within-class report-only;
- w_B's bound .75 came from adolescents → .85 from the age-matched K39.

## Change
No new mechanism: v8e5's configuration (V8E2 = V8E4 = VALUE_UNITS = V8E5 = 1; choice channel as v8e4) with re-fitted
constants, now world.py's defaults: **w_B .70** (was .40), **φ_I .87** (.86), **a_V .35** (.45), **w_Pu .37** (.39). The
v8e5 null restores the old four by OVERRIDE. Base = world defaults (V8E2 = 0) on the W1b base.

## Seeds and runs (`a working note not in this repository`)
Read: 0–31 (28–31 reserved by v8e5, never run, now released unspent but not used here). Calibration pool {0, 1, 2, 3, 4,
9}. Counted, carried, no-harm: **32–36** (no output exists; the job stops if any does). Re-test: none declared. Harness:
HARNESS_1101 = HARNESS_1101B = 1. Arms: `base`, `v8e6` (+ self-concept rows), `v8e5-null`.

## Calibration (history matching + six-seed confirmation; `out/HM-MOTIVATION.md`, `reviews/v8e5-calc/v8e6f-*`)
HM: 24-point Latin hypercube over w_B, φ_I, a_V, S, τ, w_Pu (seeds 0–1); 7% of the box compatible. Confirmation at the
chosen point, full size, pooled over {0, 1, 2, 3, 4, 9}: EY1 latent r(β, value) **.600** (.59–.85); ach → value | ability
**.092** (.09–.14; uncontrolled .155, reported); value stability .539 (.43–.80); r(SC, pre) **.456** (.29–.46); C2 .462;
r(P, value) within .271; SD(value) .556; BF1 −.161, BF2 −.346; effort on value | SC .290; RE2 .081 (explore) / .096
(self-concept file); r(effort, pre) .336; self-concept rows DC1 .055, DC2 −.103 / gap .158, DC3 .098 / −.175, DC4 .222,
DV1 .211, BF1 −.200, BF2 −.418, RE1 .119, RE4 .501 / .606, P2-SC .228. Every row in band.
Edges: w_B 3 steps below .85; φ_I, a_V, w_Pu interior; S .57, τ 36, λ .50 unchanged (S and λ moved no row: probed .57–.69
and .50–.60). **Disclosed risks:** EY1 (.600 vs .59), r(SC, pre) (.456 vs .46) and ach → value (.092 vs .09) sit within
about one seed SD of an edge; a replication miss makes v8e6 NOT ADOPTABLE (calibration).

## Counted test
**VS6** within-person 17-week carry-over of value (first-difference RI-AR(1)), band .17–.76, pooled mean in band and ≥ 4
of 5; null-first against the v8e5 configuration, predicted direction **up** (value tied more to self-concept's slower
drift). t = 1.

## Adoption and no-harm
`score_v8e6.py` (standard score.py, harm_mode section10 as amended by the v8e5 review). Adopt iff calibration replicates
pooled over 32–36, VS6 passes (or is dropped by the null rule), and no carried pattern is harmed. Expected: AT4 and NW-h
carried by the base and not harmed by v8e6 (the purpose); G2 fragile on the W1b base (not carried, so no veto).

## Reported
Uncontrolled ach → value, within-class r(SC, pre), EV1 (adolescent bands), choice-channel rows (v8e7), AT4_r,
G2_partial, G3_value, C4S, P8_pre_gain.
