# Row 423: START_RHO fitted against Simonsmeier et al. (2022), with rivals

Clone frozen at the pre-registration commit (the lab's metadata; not printed: the name check refuses hashes). DEVELOPMENT EVIDENCE ON SPENT SEEDS; a value for David, nothing adopted, no default changed.

## Fit floor

ROW 423 FIT FLOOR: PASS

```
{"F0": true, "F1": true, "F2a": true, "F3": true, "F4": true, "F4f": true, "F5": true, "F5_size": true, "F6": true, "F7": true}
```

## rNG per cell (configuration P)

- ROW 423 REL (release base): rNG +0.190 [I3 +0.179, +0.200]: ABOVE SIMONSMEIER'S CI; r(theta0, L) +0.922
- ROW 423 SR0p75 (START_RHO 0.75): rNG +0.138 [I3 +0.127, +0.148]; SHIFT -0.052 [I3 -0.058, -0.046]: ABOVE SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.758
- ROW 423 SR0p5 (START_RHO 0.5): rNG +0.087 [I3 +0.077, +0.097]; SHIFT -0.103 [I3 -0.112, -0.093]: ABOVE SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.590
- ROW 423 SR0p25 (START_RHO 0.25): rNG +0.027 [I3 +0.019, +0.035]; SHIFT -0.163 [I3 -0.174, -0.152]: FITS SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.412
- ROW 423 SR0 (START_RHO 0): rNG -0.038 [I3 -0.046, -0.031]; SHIFT -0.228 [I3 -0.238, -0.218]: FITS SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.223
- ROW 423 K1 (RATE_B 0): rNG +0.041 [I3 +0.029, +0.052]; SHIFT -0.149 [I3 -0.160, -0.139]: FITS SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.929
- ROW 423 K3 (RATE_COMMON 1): rNG +0.044 [I3 +0.032, +0.056]; SHIFT -0.146 [I3 -0.154, -0.137]: FITS SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.930
- ROW 423 K4 (LESSON_PREP 0): rNG +0.142 [I3 +0.131, +0.154]; SHIFT -0.047 [I3 -0.053, -0.042]: ABOVE SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.922
- ROW 423 K8 (GAMMA_L 0): rNG +0.113 [I3 +0.103, +0.123]; SHIFT -0.077 [I3 -0.083, -0.070]: ABOVE SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.926
- ROW 423 KC (RATE_COMMON 1, LESSON_PREP 0, GAMMA_L 0): rNG -0.183 [I3 -0.192, -0.173]; SHIFT -0.372 [I3 -0.384, -0.361]: BELOW SIMONSMEIER'S CI; MOVES rNG DOWN; r(theta0, L) +0.935

## The fit

ROW 423 FIT: NO START_RHO IN [0, 1] REACHES THE SOURCE'S POINT -0.059 (START_RHO 0: rNG -0.038 [I3 -0.046, -0.031]); START_RHO <= 0.279 PUTS rNG INSIDE SIMONSMEIER'S CI; FIT 95% 0.000, 0.257 (0.66 OF REPLICATES BEYOND 0); LEVELS THAT FIT: SR0p25, SR0

ROW 423 RIVALS ON rNG: K1, K3 FIT; K4 ABOVE, K8 ABOVE, KC BELOW

ROW 423 ROW 420 FORM (beside): START_RHO 0, 0.25 (T_EF inside the source net of measurement, reliability .65-.90)

B408 beside: {"B408_SR1": 0.19486879828997614, "B408_SR0p5": 0.09147300660100609, "REL_on_S8": {"mean": 0.19427430397545592, "se": 0.004047788325435253, "ci95": [0.18470280553581758, 0.20384580241509426], "I3": [0.18213093899915017, 0.20641766895176167], "n": 8}, "SR0p5_on_S8": {"mean": 0.09465823651301414, "se": 0.006121199522746613, "ci95": [0.08018389967268932, 0.10913257335333895], "I3": [0.0762946379447743, 0.11302183508125398], "n": 8}, "shift_SR0p5_base": -0.09961606746244178, "shift_SR0p5_b408": -0.10339579168897005}

## Rival floor

ROW 423 RIVAL FLOOR: PASS

```
{"G0": true, "G1": true, "G2": true, "G3": true, "G4": true}
```

## Rival test

ROW 423 RIVAL TEST: NO ADMISSIBLE CELL BUT REL; INADMISSIBLE: SR0p25 (EXCLUDED AT B1); K1 (EXCLUDED AT B1); K3 (EXCLUDED AT B1); K8 (EXCLUDED AT B1); KC (EXCLUDED AT B1); SR0 (INADMISSIBLE AT P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds)); K4 (INADMISSIBLE AT P1_gain [sealed] SD [[sealed], [sealed]], P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds))

## Guard

- ROW 423 A3 SR0p75: UNRESOLVED AT G4_skip [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], LB_ratio_k [sealed] SD [[sealed], [sealed]], N2_bottom [sealed] SD [[sealed], [sealed]], NWa_r [sealed] SD [[sealed], [sealed]], NWc_gap_sd [sealed] SD [[sealed], [sealed]], P10_spurt [sealed] SD [[sealed], [sealed]], P4_novice [sealed] SD [[sealed], [sealed]], P7_level_ratio [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]], RF1_d [sealed] SD [[sealed], [sealed]], T1_dip_share [sealed] SD [[sealed], [sealed]], Z1_answer_test [sealed] SD [[sealed], [sealed]] (4 seeds) (B1 screen)
- ROW 423 A3 SR0p5: EXCLUDED AT B1: INADMISSIBLE AT P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 SR0p25: EXCLUDED AT B1: INADMISSIBLE AT P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 SR0: UNRESOLVED AT G1R_map [sealed] SD [[sealed], [sealed]], H1_bottom [sealed] SD [[sealed], [sealed]], KPbT_weak_n [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], LB_ratio_k [sealed] SD [[sealed], [sealed]], N2_bottom [sealed] SD [[sealed], [sealed]], NWa_r [sealed] SD [[sealed], [sealed]], P10_spurt [sealed] SD [[sealed], [sealed]], P4_novice [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]], PH_intrusive [sealed] SD [[sealed], [sealed]], T1_dip_share [sealed] SD [[sealed], [sealed]], Z1_answer_test [sealed] SD [[sealed], [sealed]] (4 seeds) (B1 screen)
- ROW 423 A3 K1: EXCLUDED AT B1: INADMISSIBLE AT D1_interactivity [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_gain [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 K3: EXCLUDED AT B1: INADMISSIBLE AT D1_interactivity [sealed] SD [[sealed], [sealed]], KPbT_weak_e [sealed] SD [[sealed], [sealed]], KPbT_weak_n [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], P1_gain [sealed] SD [[sealed], [sealed]], P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_gain [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 K4: UNRESOLVED AT D1_interactivity [sealed] SD [[sealed], [sealed]], G1R_map [sealed] SD [[sealed], [sealed]], G1R_pap [sealed] SD [[sealed], [sealed]], KPbT_weak_n [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], LB_ratio_k [sealed] SD [[sealed], [sealed]], N2_bottom [sealed] SD [[sealed], [sealed]], NWa_r [sealed] SD [[sealed], [sealed]], P10_spurt [sealed] SD [[sealed], [sealed]], P1_gain [sealed] SD [[sealed], [sealed]], P1_share [sealed] SD [[sealed], [sealed]], P4_novice [sealed] SD [[sealed], [sealed]], P7_level_ratio [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]], PH_intrusive [sealed] SD [[sealed], [sealed]], T1_dip_share [sealed] SD [-2.55, +2.92] (4 seeds) (B1 screen)
- ROW 423 A3 K8: EXCLUDED AT B1: INADMISSIBLE AT KPbT_strong [sealed] SD [[sealed], [sealed]], KPbT_weak_e [sealed] SD [[sealed], [sealed]], KPbT_weak_n [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 KC: EXCLUDED AT B1: INADMISSIBLE AT KPbT_strong [sealed] SD [[sealed], [sealed]], KPbT_weak_e [sealed] SD [[sealed], [sealed]], KPbT_weak_n [sealed] SD [[sealed], [sealed]], LA_diff [sealed] SD [[sealed], [sealed]], N2_bottom [sealed] SD [[sealed], [sealed]], NWa_r [sealed] SD [[sealed], [sealed]], P1_gain [sealed] SD [[sealed], [sealed]], P2_achievement [sealed] SD [[sealed], [sealed]], P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_gain [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (4 seeds)
- ROW 423 A3 SR0: INADMISSIBLE AT P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds)
- ROW 423 A3 K4: INADMISSIBLE AT P1_gain [sealed] SD [[sealed], [sealed]], P5_rich_pt [sealed] SD [[sealed], [sealed]], P8_pre_post [sealed] SD [[sealed], [sealed]] (16 seeds)

## Side effects

- ROW 423 SIDE EFFECTS SR0: MOVES HALFORD -0.002 (AWAY), B1 +0.087 (TOWARD), B6_novice -0.111 (AWAY), B6_reversal +0.171 (AWAY), P13 +0.013 (AWAY), SIMON -0.228 (TOWARD)
- ROW 423 SIDE EFFECTS K4: MOVES HALFORD -0.002 (AWAY), SIMON -0.047 (TOWARD)

- ROW 423 NAMED (beside): REL TG_ratio [sealed] (in) AT5_d [sealed] (in) P8_pre_post [sealed] (out)
- ROW 423 NAMED (beside): SR0 TG_ratio [sealed] (in) AT5_d [sealed] (in) P8_pre_post [sealed] (out)
- ROW 423 NAMED (beside): K4 TG_ratio [sealed] (in) AT5_d [sealed] (in) P8_pre_post [sealed] (out)

Sensitivities: {"S1_no_widening": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S2_without_SIMON": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S3_row420_form": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S7_unresolved_admitted": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}}

## For David

ROW 423 FOR DAVID: START_RHO 0 (THE BOUNDARY; START_RHO <= 0.279 FITS THE CI) (THE RIVAL TEST KEEPS THE RELEASE BASE); NOTHING ADOPTED

## Advice

ROW 423 ADVICE: NOT RUN (THE PROPOSAL IS THE CURRENT BASE)

Caveat: development evidence on spent seeds; row 414's instrument (the model's test of one component stands for the source's tests; reliability .80 justified from the source, not printed in it); the model's studies are homogeneous, so the source's I2 is not reproduced; row 408's caveats on targets, mappings and the guard (a convention, one REL seed SD); a switch at an off value proposes no value; nothing is adopted: a default changes only by David's decision, in the final calibration pass
