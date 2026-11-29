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

ROW 423 RIVAL TEST: NO ADMISSIBLE CELL BUT REL; INADMISSIBLE: SR0p25 (EXCLUDED AT B1); K1 (EXCLUDED AT B1); K3 (EXCLUDED AT B1); K8 (EXCLUDED AT B1); KC (EXCLUDED AT B1); SR0 (INADMISSIBLE AT P5_rich_pt +1.92 SD [+1.57, +2.28], P8_pre_post +4.57 SD [+3.76, +5.38] (16 seeds)); K4 (INADMISSIBLE AT P1_gain +2.00 SD [+1.46, +2.53], P5_rich_pt +1.58 SD [+1.21, +1.95], P8_pre_post +2.15 SD [+1.47, +2.83] (16 seeds))

## Guard

- ROW 423 A3 SR0p75: UNRESOLVED AT G4_skip +0.29 SD [-0.64, +1.22], LA_diff +0.19 SD [-0.65, +1.02], LB_ratio_k -0.13 SD [-1.65, +1.40], N2_bottom +0.28 SD [-1.74, +2.30], NWa_r +0.46 SD [-1.19, +2.10], NWc_gap_sd -0.49 SD [-3.18, +2.20], P10_spurt +1.67 SD [-0.04, +3.37], P4_novice +0.09 SD [-2.63, +2.81], P7_level_ratio +0.35 SD [-2.19, +2.90], P8_pre_post +1.70 SD [-0.82, +4.21], RF1_d +0.26 SD [-0.62, +1.14], T1_dip_share -0.30 SD [-3.13, +2.54], Z1_answer_test -0.09 SD [-2.39, +2.21] (4 seeds) (B1 screen)
- ROW 423 A3 SR0p5: EXCLUDED AT B1: INADMISSIBLE AT P8_pre_post +3.24 SD [+1.19, +5.29] (4 seeds)
- ROW 423 A3 SR0p25: EXCLUDED AT B1: INADMISSIBLE AT P8_pre_post +3.18 SD [+1.33, +5.02] (4 seeds)
- ROW 423 A3 SR0: UNRESOLVED AT G1R_map +0.06 SD [-1.45, +1.57], H1_bottom +0.27 SD [-0.78, +1.31], KPbT_weak_n +0.60 SD [+0.18, +1.02], LA_diff +0.89 SD [-0.27, +2.06], LB_ratio_k +0.38 SD [-1.38, +2.13], N2_bottom -0.24 SD [-1.93, +1.45], NWa_r +0.65 SD [-2.43, +3.73], P10_spurt +0.75 SD [-0.98, +2.48], P4_novice +0.44 SD [-2.70, +3.59], P8_pre_post +4.04 SD [+0.65, +7.42], PH_intrusive -0.33 SD [-1.85, +1.20], T1_dip_share +0.73 SD [-1.56, +3.03], Z1_answer_test -0.59 SD [-3.38, +2.20] (4 seeds) (B1 screen)
- ROW 423 A3 K1: EXCLUDED AT B1: INADMISSIBLE AT D1_interactivity +3.50 SD [+2.98, +4.01], LA_diff +5.20 SD [+3.29, +7.11], P5_rich_pt +7.51 SD [+5.53, +9.49], P8_pre_gain +2.83 SD [+2.21, +3.46], P8_pre_post +14.40 SD [+10.32, +18.47] (4 seeds)
- ROW 423 A3 K3: EXCLUDED AT B1: INADMISSIBLE AT D1_interactivity +3.60 SD [+2.89, +4.32], KPbT_weak_e +1.93 SD [+1.65, +2.20], KPbT_weak_n +2.08 SD [+1.76, +2.39], LA_diff +5.53 SD [+4.91, +6.14], P1_gain +2.11 SD [+1.69, +2.54], P5_rich_pt +7.88 SD [+6.09, +9.68], P8_pre_gain +2.93 SD [+2.20, +3.67], P8_pre_post +13.78 SD [+10.38, +17.17] (4 seeds)
- ROW 423 A3 K4: UNRESOLVED AT D1_interactivity +0.81 SD [+0.33, +1.28], G1R_map +0.21 SD [-0.71, +1.12], G1R_pap -0.38 SD [-2.69, +1.92], KPbT_weak_n +0.44 SD [-0.25, +1.12], LA_diff +0.87 SD [-0.03, +1.78], LB_ratio_k -0.65 SD [-2.56, +1.25], N2_bottom -0.60 SD [-3.10, +1.90], NWa_r +0.63 SD [-0.51, +1.77], P10_spurt +1.29 SD [-1.05, +3.63], P1_gain +1.69 SD [-0.67, +4.05], P1_share +1.25 SD [-1.34, +3.83], P4_novice -0.41 SD [-4.00, +3.18], P7_level_ratio -0.14 SD [-1.55, +1.26], P8_pre_post +2.97 SD [+0.74, +5.19], PH_intrusive -0.60 SD [-2.88, +1.68], T1_dip_share +0.18 SD [-2.55, +2.92] (4 seeds) (B1 screen)
- ROW 423 A3 K8: EXCLUDED AT B1: INADMISSIBLE AT KPbT_strong +5.22 SD [+4.64, +5.79], KPbT_weak_e +4.93 SD [+4.49, +5.36], KPbT_weak_n +5.25 SD [+4.71, +5.79], P8_pre_post +6.98 SD [+3.60, +10.36] (4 seeds)
- ROW 423 A3 KC: EXCLUDED AT B1: INADMISSIBLE AT KPbT_strong +7.41 SD [+6.81, +8.00], KPbT_weak_e +7.10 SD [+6.57, +7.62], KPbT_weak_n +7.46 SD [+6.80, +8.12], LA_diff +4.21 SD [+3.55, +4.88], N2_bottom +2.94 SD [+1.39, +4.49], NWa_r +3.14 SD [+1.24, +5.04], P1_gain +2.93 SD [+1.10, +4.76], P2_achievement +24.48 SD [+20.13, +28.84], P5_rich_pt +9.91 SD [+7.73, +12.10], P8_pre_gain +3.59 SD [+2.80, +4.38], P8_pre_post +26.75 SD [+22.23, +31.27] (4 seeds)
- ROW 423 A3 SR0: INADMISSIBLE AT P5_rich_pt +1.92 SD [+1.57, +2.28], P8_pre_post +4.57 SD [+3.76, +5.38] (16 seeds)
- ROW 423 A3 K4: INADMISSIBLE AT P1_gain +2.00 SD [+1.46, +2.53], P5_rich_pt +1.58 SD [+1.21, +1.95], P8_pre_post +2.15 SD [+1.47, +2.83] (16 seeds)

## Side effects

- ROW 423 SIDE EFFECTS SR0: MOVES HALFORD -0.002 (AWAY), B1 +0.087 (TOWARD), B6_novice -0.111 (AWAY), B6_reversal +0.171 (AWAY), P13 +0.013 (AWAY), SIMON -0.228 (TOWARD)
- ROW 423 SIDE EFFECTS K4: MOVES HALFORD -0.002 (AWAY), SIMON -0.047 (TOWARD)

- ROW 423 NAMED (beside): REL TG_ratio +2.5193 (in) AT5_d +0.0165 (in) P8_pre_post +0.7919 (out)
- ROW 423 NAMED (beside): SR0 TG_ratio +2.6013 (in) AT5_d +0.0175 (in) P8_pre_post +0.7533 (out)
- ROW 423 NAMED (beside): K4 TG_ratio +2.5232 (in) AT5_d +0.0147 (in) P8_pre_post +0.7738 (out)

Sensitivities: {"S1_no_widening": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S2_without_SIMON": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S3_row420_form": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}, "S7_unresolved_admitted": {"top": "REL", "p": 1.0, "order": {"REL": 1.0}}}

## For David

ROW 423 FOR DAVID: START_RHO 0 (THE BOUNDARY; START_RHO <= 0.279 FITS THE CI) (THE RIVAL TEST KEEPS THE RELEASE BASE); NOTHING ADOPTED

## Advice

ROW 423 ADVICE: NOT RUN (THE PROPOSAL IS THE CURRENT BASE)

Caveat: development evidence on spent seeds; row 414's instrument (the model's test of one component stands for the source's tests; reliability .80 justified from the source, not printed in it); the model's studies are homogeneous, so the source's I2 is not reproduced; row 408's caveats on targets, mappings and the guard (a convention, one REL seed SD); a switch at an off value proposes no value; nothing is adopted: a default changes only by David's decision, in the final calibration pass
