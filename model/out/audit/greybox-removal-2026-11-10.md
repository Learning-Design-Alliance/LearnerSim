# Grey-box removal batch, 10 Nov 2026

**REMOVAL BATCH: R_INTRINSIC=SURPLUS, RATE_COMMON=SURPLUS, DRIFT_SD=NOT RUN, ITEM_MEMORY=SURPLUS**

Registration, rule and priors: `greybox_removal.py` docstring and `out/ledger/prior-greybox-removal.json`, committed
before any run. Runs: `a working note not in this repository`. Aggregate: `out/greybox-removal-2026-11-10.json`.
Base: world defaults with flight 1's base harness flags. The harness flags change no learner. Full size (N 1,500), spent seeds 0–4,
20 runs. The switches were set from outside `world.py` through `OVERRIDE`, and `world.py` was not edited.

## The rule

A term is SURPLUS when its arm keeps every held-out, graded target that the base carries within band. The test is
the standing harm rule, both parts of it:
- the edge part: `score.gate_rule`, which fires when the paired shift toward an edge is more than 1.5 SD and the arm
  ends within 1 reference SD of that edge;
- the margin and count part: the arm's pooled mean stays in band, and the arm is in band on at least 3 of 5 seeds.

The deciding set is every row in `targets.yaml` that has the role held-out, counts as a real test under, and is
carried by this base under flight 1's staged overlay.

## Checks before reading

- **Base.** The re-run equals the 5 Nov base-f1 runs on every shared statistic, on all five seeds. The world did not
  change, and the base carries both rows of the deciding set, so the stop rule did not fire.
- **Switches.** Each switch was checked with one quick run (seed 0, N 500) against the base.
  - The three arms that were run each changed 412–415 of 448 statistics.
  - DRIFT_SD 0 changed none. The drift enters `world.py` only when RIVAL contains "C", and no base sets RIVAL; v7a's
    rival C was never adopted. So there is no drift term in the base to remove.

## Deciding rows: mean ± between-seed SD, paired shift with 95% t interval (df 4)

| Arm | IAFM_delta_positive (band > [sealed]) | IAFM_theta_below_mastery (band < [sealed]) | Verdict |
|---|---|---|---|
| base | .0427 ± .0021 | −.589 ± .036 | |
| R_INTRINSIC 0 | .0428 ± .0008; shift +.0001 [−.0029, +.0030] | −.666 ± .036; shift −.077 [−.091, −.062] | SURPLUS |
| RATE_COMMON 1 | .0418 ± .0017; shift −.0009 [−.0030, +.0012] | −.630 ± .037; shift −.040 [−.048, −.033] | SURPLUS |
| item memory off | .0372 ± .0015; shift −.0055 [−.0084, −.0026] | −.615 ± .039; shift −.026 [−.045, −.006] | SURPLUS |

No arm comes near an edge. The smallest distance is 15.5 reference SDs, for item memory off on C2. Removing item
memory lowers C2, the learning per opportunity, by 13% (gate shift 2.4 SD toward the lower edge). The rule does not
fire, because the arm ends far from that edge.

## Read beside the verdict, registered as report-only

The deciding set is thin: two rows from one harness. A SURPLUS here means no held-out graded test can see the
term. It does not mean the term does nothing.

- **Wide set: 19 held-out rows of any grade that the base carries.**
  - R_INTRINSIC 0: no row left its band.
  - RATE_COMMON 1: N2_bottom fell from −[sealed] ± [sealed] to −[sealed] ± [sealed], in band on 2 of 5 seeds (harmed by count). The
    shift interval [−.114, +.051] includes 0, and the base itself sits near the −.05 edge.
  - Item memory off: Z3_increase fell from [sealed] ± [sealed] to [sealed] ± [sealed] [−[sealed], −[sealed]]. That is out of band, in
    band on 2 of 5 seeds. The base sits on the .013 edge, in band on 3 of 5.
  - Both rows are report-only grades, and both were edge-sitting in the base.
- **Standing gated harm on every carried pattern (harm-reference-f1).**
  - R_INTRINSIC 0 and item memory off harm no pattern.
  - RATE_COMMON 1 harms three patterns, none of which can veto:
    - EE1 (EE1_top_over_bottom +5.9 SD, passes 2 of 5);
    - G3 (G3_value +1.6 SD, passes 0 of 5);
    - KP-b (KPbT_weak_n [sealed] SD).
  - All three are in the no-veto set: EE1 and KP-b are not credited, and G3 is graded report-only. So the common
    rate does show on the attainment-spread patterns. That is what a per-learner rate exists to produce, but no
    graded test reads it.

## Priors against outcomes

| | prior | outcome |
|---|---|---|
| R_INTRINSIC SURPLUS | .80 | SURPLUS. C2 unchanged; the prediction that C2 would fall was wrong |
| RATE_COMMON SURPLUS | .85 | SURPLUS |
| ITEM_MEMORY SURPLUS | .70 | SURPLUS. C2 fell most here, as predicted |
| DRIFT_SD NOT RUN; quick check unchanged | 1.0; .97 | NOT RUN; 0 of 448 statistics changed |
| batch string as observed | .50 | observed |
| wide row harmed: R_INTRINSIC / RATE_COMMON / ITEM_MEMORY | [sealed] / [sealed] / [sealed] | none / N2_bottom / Z3_increase |
| base re-run identical to base-f1 | .75 | identical |

## What it decides, and what it does not

- **R_INTRINSIC, RATE_COMMON and item memory** go to the normal adoption path as candidates for removal. This batch
  ran on spent seeds, so the result is a screen at rig 3, not a counted registration.
- **Thin deciding set.** Removal of each term rests on a deciding set of two iAFM rows. The registration would need a
  wider graded set, or the counted seeds, before any of these terms is taken out of the simulator.
- **RATE_COMMON's spread harm.** The harm on EE1, G3 and KP-b goes with the proposal; it is not hidden by the no-veto
  rule.
- **DRIFT_SD.** counts the rate drift among the terms the simulator keeps, but it is not in the base. The record
  needs a correction, not a removal.
