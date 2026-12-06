# Row 423: START_RHO fitted against Simonsmeier et al. (2022), with the rival components (25 Nov 2026)

Development evidence on spent seeds. A value for David to decide: nothing adopted, no default changed. Script and
pre-registration: `diag/row423_start_rho.py` (docstring; committed alone before any run, then Amendment 1 and
Amendment 2, each committed alone before the result it affects was read, each saying what had been seen). Aggregates:
`diag/out/row423/` (`report.json`, `report.md`, `timing.json`).

## The question and the source

START_RHO (row 422's switch) sets how closely a learner's starting level follows their limit L. At 1 (today) the start
is drawn from the same factor as L, and r(theta0, L) is +.92. Simonsmeier et al. (2022) report the correlation of a
pretest with normalized gain, rNG -.059, 95% CI [-.150, .034] (69 studies, 697 effects; Table 2, pp. 40-41). The values
were checked against the research repository's own record of the paper (its whole-model source checks, read in full)
and against `diag/SOURCE-CHECKS.md`, "Row 410" (pp. 32, 34, 36, 38-39, Table S1). The paper is not in the research
repository's articles register.

The statistic is row 414's paper-style rNG (configuration P): studies of 20 learners, the same test before and after
at reliability .80, NG against the test maximum, uncorrected, pooled per seed on Fisher z by random effects. So it
carries the source's measurement. Row 420's second form (the error-free score against the source net of measurement,
widened over reliability .65-.90) is read beside it.

Base: the release base on main now (D0025, D0026, D0027). This is not row 414's base. Row 408's adopted values
(SKIP_PAV .53, Q_RUN .74) are not in it; they are read beside.

## Floor

    ROW 423 FIT FLOOR: PASS
    ROW 423 RIVAL FLOOR: PASS

- **F2a, reproduction:** the current world.py, run on row 414's base with START_RHO 1 set explicitly, reproduces row
  414's records on all 20 seeds. The final-world digest and every recorded array are identical, byte for byte.
- **F4, plants:** planted rNG +.30, 0, -.059 and -.30 were recovered on every cell's own shape:
  - error-free within .02 (within .005 at +.30);
  - the observed pipeline within .02 of the all-learner value;
  - ordered, with each gap at about 70 SE.
- **F4f, fit plant:** planted crossings at START_RHO .2, .4, .6 and .8 were recovered exactly. Each FIT interval
  contained its plant.
- **F5, deranged control:** within each study, family-matched, the control read what a derangement must read
  (about -P/19) in every cell, within .005. Its size is .200 in rNG units, against a median treatment of .146 (1.37x).
  No treatment is uncovered.
- **F5, direction:** every shift of P has the sign of its shift in the error-free T_EF. The measurement's null bias moves
  the other way: +.006 to +.021 for the START_RHO cells. So the START_RHO shifts are not produced by the measurement.
- **F6-F8 and the rival floor:**
  - reliability .80-.81;
  - no learner at ceiling;
  - 3 SE of P at most .012;
  - every switch acts;
  - G0 INERT equals REL on every readout;
  - G1: the fast-tier reference is reproduced with 0 differences (after Amendment 2);
  - G2-G4 pass, and the plant on the real targets wins with p 1.00.
- **Amendment 1.** The registered fit line would have printed "no START_RHO reaches the CI". That is false: START_RHO
  .25 and 0 fit it. Under the registered rule, no START_RHO cell would have gone to the rival test. So the levels that
  fit the CI were carried instead.
- **Amendment 2.** G1, copied from row 408 joint, compared a run with R5 on against the fast tier's reference. Since
  D0027 that reference is made with R5 off, so G1 now runs the fast tier's own configuration.

## rNG per cell (configuration P; seed SE about .003)

| cell | rNG [I3] | shift from REL | against [-.150, .034] | r(theta0, L) | T_EF |
|---|---|---|---|---|---|
| REL (START_RHO 1) | +.190 [+.179, +.200] | | ABOVE | +.922 | +.296 |
| START_RHO .75 | +.138 | -.052 | ABOVE | +.758 | +.233 |
| START_RHO .5 | +.087 | -.103 | ABOVE | +.590 | +.167 |
| START_RHO .25 | +.027 [+.019, +.035] | -.163 | FITS | +.412 | +.096 |
| START_RHO 0 | -.038 [-.046, -.031] | -.228 | FITS | +.223 | +.018 |
| K1 RATE_B 0 | +.041 [+.029, +.052] | -.149 | FITS | +.929 | +.136 |
| K3 RATE_COMMON 1 | +.044 [+.032, +.056] | -.146 | FITS | +.930 | +.148 |
| K4 LESSON_PREP 0 | +.142 | -.047 | ABOVE | +.922 | +.243 |
| K8 GAMMA_L 0 | +.113 | -.077 | ABOVE | +.926 | +.210 |
| KC (K3 + K4 + K8) | -.183 [-.192, -.173] | -.372 | BELOW | +.935 | -.128 |

On this base REL reads +.190, not row 414's +.334. The release base has changed since row 414, by D0025 and D0027.

    ROW 423 FIT: NO START_RHO IN [0, 1] REACHES THE SOURCE'S POINT -0.059 (START_RHO 0: rNG -0.038 [I3 -0.046, -0.031]);
    START_RHO <= 0.279 PUTS rNG INSIDE SIMONSMEIER'S CI; FIT 95% 0.000, 0.257 (0.66 OF REPLICATES BEYOND 0); LEVELS THAT
    FIT: SR0p25, SR0
    ROW 423 RIVALS ON rNG: K1, K3 FIT; K4 ABOVE, K8 ABOVE, KC BELOW
    ROW 423 ROW 420 FORM (beside): START_RHO 0, 0.25 (T_EF inside the source net of measurement, reliability .65-.90)

rNG falls with START_RHO, monotone and nearly linear (about .23 per unit). The source's point would need a START_RHO
just below 0, by linear extension about -.08. The switch cannot go below 0.

The CI is met for START_RHO at most .28. The FIT interval, which combines the source's uncertainty with the seeds, is
[0, .26]. Row 420's second form gives the same answer, START_RHO 0 to .25.

Beside: under row 408's adopted SKIP_PAV .53 and Q_RUN .74, REL reads +.195 and START_RHO .5 moves rNG by -.103
(-.100 on the base). Row 408's values do not interact with START_RHO.

## Side effects, guard and rival test (row 408's readouts and guard)

    ROW 423 RIVAL TEST: NO ADMISSIBLE CELL BUT REL; INADMISSIBLE: SR0p25 (EXCLUDED AT B1); K1 (EXCLUDED AT B1); K3
    (EXCLUDED AT B1); K8 (EXCLUDED AT B1); KC (EXCLUDED AT B1); SR0 (INADMISSIBLE AT P5_rich_pt [sealed] SD [[sealed], [sealed]],
    P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds)); K4 (INADMISSIBLE AT P1_gain [sealed] SD [[sealed], [sealed]], P5_rich_pt
    [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds))
    ROW 423 FOR DAVID: START_RHO 0 (THE BOUNDARY; START_RHO <= 0.279 FITS THE CI) (THE RIVAL TEST KEEPS THE RELEASE
    BASE); NOTHING ADOPTED

- **Every cell that brings rNG into the CI fails the guard.** The binding key is P8_pre_post, r(pre, post) on
  patterns.py's own tests, a held-out row used only as a guard.
  - On the 4-seed screen, START_RHO .5 and .25 move it about +3.2 SD away from its band.
  - START_RHO 0 moves it [sealed] SD at 16 seeds, with P5_rich_pt [sealed] SD.
  - The rate ties K1 and K3 also fit rNG, but they are far out on the screen: P8_pre_post +14 SD, P5_rich_pt [sealed] SD,
    LA_diff +5 SD, D1_interactivity [sealed] SD.
  - K8 and KC move KPbT_* +5 to +7 SD; KC also moves P2_achievement +24 SD.
  - K4 is out at 16 seeds.
- **START_RHO .75** is UNRESOLVED on the screen. It does not reach the CI, so it was not carried further.
- **P8_pre_post is already out of its band on this base.** REL reads [sealed] against [[sealed], [sealed]]. Row 408 joint read
  .876-.877 on the base before D0027. Lowering START_RHO lowers it further: START_RHO 0 reads .753 and K4 .774.
  - A start less tied to the limit makes pre and post scores less rank-stable, which is why the source's rNG and this
    held-out row pull against each other in the model.
- **Side effects of START_RHO 0 on the scored targets.** These moved past 3 SE (signed, model minus source):
  - B1 +.087, toward its target;
  - B6_novice -.111, away;
  - B6_reversal +.171, away;
  - P13 +.013, away;
  - SIMON -.228, toward.
- **Side effects of K4:** SIMON -.047, toward.
- **The named guard targets for START_RHO 0:** TG_ratio [sealed] and AT5_d [sealed] are in band; P8_pre_post [sealed] is out.
- **Beside, deciding nothing:** the unconstrained likelihood over REL, START_RHO 0 and K4 is START_RHO 0 .9998, K4
  .0002, REL < .001. SIMON drives it: z +5.29 at REL, +.44 at START_RHO 0 and +4.28 at K4. START_RHO 0 has no other
  |z| > 2, apart from QRUN, NOTICE and SCHW, which no cell moves.
- **Advice:** not run (the proposal is the current base).

## What goes to David, and how it should enter the final calibration pass

1. **Value.** The source's rNG asks for START_RHO at its boundary, 0. Any START_RHO up to .28 is inside the CI
   (FIT 95% [0, .26]).
   - START_RHO is the only single form that does this within its range while leaving L's other ties in place.
   - K1 and K3 fit too, but they break the guard far more widely.
   - No START_RHO below 1 is admissible against row 408's guard on this base. By the pre-registered rule the current
     START_RHO 1 stays.
2. **Form for the calibration pass.** Carry START_RHO as a free setting on [0, 1] with prior mass on [0, .28]. Score
   SIMON with the paper-style statistic (configuration P, sigma .0469), not the error-free value: the error-free value
   overstates the gap by about [sealed]. Fit it jointly with whatever sets P8_pre_post and P5_rich_pt, because those two
   rows bind.
   - P8_pre_post is already out of band at the current base. That should be diagnosed before or within the pass (it
     moved with D0027). Otherwise START_RHO is judged against a guard the base itself fails.
   - If the joint pass cannot keep P8_pre_post admissible with START_RHO at or below [sealed], START_RHO stays [sealed] SIMON is
     then disclosed as a miss: z +5.3, rNG +.19 against -.059.
3. **Rivals.** Do not carry K1, K3, K8 or KC as rivals into the pass in their off forms. Each is inadmissible by
   several SD on keys START_RHO does not touch. K4 (LESSON_PREP 0) is inadmissible and moves rNG only -.047.
4. **Row 408's values** (entering in the same pass) do not change START_RHO's effect on rNG.

## Caveats

- Development evidence on spent seeds.
- Row 414's instrument: the model's test of one component stands for the source's tests, and the reliability .80 is
  justified from the source, not printed in it. The model's studies are homogeneous.
- The guard is a convention (one REL seed SD). P8_pre_post and P5_rich_pt are held-out rows read only as guards.
- Stage B1 excluded cells on 4 seeds (it can exclude, never admit).
- Two amendments, each disclosed above.
- The rivals are switches at their off values: they propose no value.

## Priors against outcomes

- **REL:** P +.190, against a prior of +.30 [+.20, +.40]. Just below the band, because the base changed.
- **START_RHO levels:** P fell less steeply than expected. START_RHO 0 read -.038 against a prior of -.30.
- **The fit:** expected r* .55. The CI is met only at START_RHO .28 or below, and the point is beyond 0.
- **Rivals:** K1 and K3 fit, against a prior of P .1. KC is below the CI.
- **Guard:** the START_RHO fit cell was inadmissible, against P .45.
- **Rival test:** REL kept, against P .25.

## Compute

Local only, nothing rented: 459 jobs, 11.3 core-hours (`timing.json`). 1 worker while another session held 3 cores,
then 3.
