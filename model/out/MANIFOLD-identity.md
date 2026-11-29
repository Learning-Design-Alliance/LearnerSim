# System diagnosis (rounds 1–1; 30 live statistics with trusted emulators, 29 constants)

## 1. Each statistic as a function of attainment (SIG_routine; runs span 0.13–0.74, base 0.32)

| Statistic | Status | R² on attainment | Attainment where in band |
|---|---|---|---|
| AT1_d | fails | 0.00 | none in the runs' range |
| C4S_bottom | passes | 0.29 | 0.19–0.74 |
| C4S_gap | passes | 0.31 | 0.32–0.74 |
| C4S_top | passes | 0.02 | 0.50–0.74 |
| D1_interactivity | fails | 0.32 | 0.39–0.74 |
| D1_trap | passes | 0.12 | 0.13–0.74 |
| G1_map | fails | 0.87 | 0.13–0.18 |
| G1_pav | fails | 0.69 | none in the runs' range |
| G4_skip | fails | 0.77 | 0.13–0.29 |
| H1_bottom | passes | 0.06 | 0.13–0.74 |
| H1_top | passes | 0.03 | 0.13–0.74 |
| KPb_strong | fails | 0.92 | 0.55–0.74 |
| KPb_weak_e | fails | 0.93 | 0.47–0.68 |
| KPb_weak_n | passes | 0.78 | 0.21–0.52 |
| KPg_gap | passes | 0.12 | 0.13–0.74 |
| LA_diff | passes | 0.85 | 0.32–0.74 |
| LB_ratio | fails | 0.93 | 0.13–0.30 |
| LC_rho | fails | 0.01 | none in the runs' range |
| M4_density | passes | 0.56 | 0.13–0.74 |
| M4_reciprocity | fails | 0.62 | none in the runs' range |
| NWa_r | fails | 0.11 | none in the runs' range |
| P2_achievement | passes | 0.26 | 0.13–0.65 |
| P2_self_concept | fails | 0.03 | none in the runs' range |
| P5_item_repeat | passes | 0.13 | 0.13–0.74 |
| P5_rich_pt | fails | 0.58 | 0.13–0.28 |
| PS1_spin | fails | 0.49 | 0.57–0.74 |
| PS2_quit | fails | 0.41 | 0.38–0.74 |
| PS2_share | fails | 0.56 | 0.13–0.30 |
| SL1_err | passes | 0.02 | 0.13–0.74 |
| TK_trap | passes | 0.28 | 0.13–0.74 |

Highest lower limit: PS1_spin needs attainment ≥ 0.57; lowest upper limit: G1_map needs ≤ 0.18. **These do not overlap: while the statistics follow attainment this closely, no setting meets both.**

## 2. Best compromise within the box

Summed squared distance outside the bands, seed-SD units: 83.8. Setting: AUTOMATED×0.50, MC_SHARE×1.50, MIS_K×0.50, RATE_B×1.50, GAME_BASE×1.26, G_PRACTICE×0.50, ARG×1.50, SSB×0.73, FLOOR_FRAC×1.23, SOC_SD×0.50, HARV_PAP×0.50, TRAP_SHARE×1.50, APP_MEAN×1.50, E_INNER×0.52, HELP_DECAY×1.23, HELP_PROP×0.50, HARV_BASE×0.54, RHO_SELF×1.50, FAM_REC×0.50, SP_G2×0.50, ROLE_AUTO_KNOW×0.93, ROLE_AUTO_LOAD×0.54, ROLE_AUTO_BEHAV×0.50, ROLE_FLOOR_FAM×1.50, ROLE_GAIN_SOCIAL×0.50, ROLE_GAIN_FAIL×1.50, open_tasks.GEN_B×0.50, SC_MAX×1.50, SC_REF×1.50.

Still out (distance in seed SD): G1_pav 5.8, G1_map 3.6, KPb_strong 3.2, P5_rich_pt 3.2, H1_top 2.9, PS1_spin 1.4, LB_ratio 1.4, M4_reciprocity 1.1, D1_interactivity 0.9, PS2_share 0.8, PS2_quit 0.6, P2_achievement 0.5.

## 3. Clashing pairs

Singular values (mean Jacobian, SD per log unit): 82.4, 48.5, 38.3, 31.8, 24.9, 23.0, 16.9, 16.2 …

| Pair | Cosine | Cosine with the attainment direction (SIG_routine) removed |
|---|---|---|
| KPb_strong vs LB_ratio | -0.95 | -0.13 |
| KPb_weak_e vs LB_ratio | -0.95 | -0.12 |
| PS2_quit vs PS2_share | -0.94 | -0.91 |
| G1_map vs KPb_weak_e | -0.94 | -0.20 |
| G1_map vs KPb_strong | -0.93 | -0.16 |
| G4_skip vs KPb_weak_e | -0.92 | -0.30 |
| G4_skip vs KPb_strong | -0.92 | -0.28 |
| G1_pav vs PS1_spin | -0.90 | -0.82 |
| G1_pav vs KPb_weak_e | -0.87 | -0.31 |
| G1_pav vs KPb_strong | -0.86 | -0.26 |
| KPb_weak_e vs P5_rich_pt | -0.85 | -0.44 |
| G4_skip vs PS1_spin | -0.83 | -0.67 |
| KPb_strong vs P5_rich_pt | -0.83 | -0.30 |
| G1_map vs PS1_spin | -0.82 | -0.74 |
| M4_reciprocity vs PS2_share | -0.80 | -0.40 |
