# System diagnosis (rounds 1–2; 32 live statistics with trusted emulators, 20 constants)

## 1. Each statistic as a function of attainment (SIG_routine; runs span 0.12–0.70, base 0.34)

| Statistic | Status | R² on attainment | Attainment where in band |
|---|---|---|---|
| AT1_d | fails | 0.11 | none in the runs' range |
| C4S_bottom | passes | 0.24 | 0.20–0.57 |
| C4S_gap | passes | 0.19 | 0.29–0.70 |
| C4S_top | passes | 0.03 | 0.29–0.50 |
| D1_interactivity | fails | 0.69 | 0.36–0.70 |
| D1_trap | passes | 0.07 | 0.12–0.70 |
| G1_map | fails | 0.79 | 0.12–0.22 |
| G1_pav | fails | 0.65 | 0.12–0.16 |
| G4_skip | fails | 0.62 | 0.12–0.34 |
| H1_bottom | passes | 0.01 | 0.12–0.70 |
| H1_top | passes | 0.01 | 0.12–0.70 |
| KPb_strong | fails | 0.92 | 0.55–0.70 |
| KPb_weak_e | fails | 0.93 | 0.48–0.68 |
| KPb_weak_n | passes | 0.75 | 0.21–0.53 |
| KPc_l1 | fails | 0.27 | 0.12–0.70 |
| KPc_ratio | passes | 0.39 | 0.12–0.70 |
| KPg_gap | passes | 0.14 | 0.12–0.70 |
| LA_diff | passes | 0.71 | 0.34–0.65 |
| LB_ratio | fails | 0.90 | 0.12–0.29 |
| LC_rho | fails | 0.04 | none in the runs' range |
| LF_rt | passes | 0.07 | 0.19–0.57 |
| M4_density | passes | 0.24 | 0.12–0.70 |
| M4_reciprocity | fails | 0.33 | none in the runs' range |
| P13_summer_loss | passes | 0.07 | 0.12–0.70 |
| P2_achievement | fails | 0.23 | 0.12–0.70 |
| P2_self_concept | fails | 0.05 | none in the runs' range |
| P5_item_repeat | passes | 0.08 | 0.12–0.70 |
| P5_rich_pt | fails | 0.64 | 0.12–0.31 |
| PS1_spin | fails | 0.35 | none in the runs' range |
| PS2_share | fails | 0.42 | 0.12–0.25 |
| SL1_err | passes | 0.08 | 0.12–0.53 |
| Z3_increase | fails | 0.08 | 0.12–0.22 |

Highest lower limit: KPb_strong needs attainment ≥ 0.55; lowest upper limit: G1_pav needs ≤ 0.16. **These do not overlap: while the statistics follow attainment this closely, no setting meets both.**

## 2. Best compromise within the box

Summed squared distance outside the bands, seed-SD units: 160.8. Setting: AUTOMATED×1.00, MC_SHARE×1.50, MIS_K×0.75, RATE_B×1.42, GAME_BASE×0.76, G_PRACTICE×1.50, ARG×1.50, SSB×0.75, FLOOR_FRAC×1.01, SOC_SD×1.50, HARV_PAP×0.50, TRAP_SHARE×1.50, APP_MEAN×1.50, E_INNER×0.50, HELP_DECAY×0.78, HELP_PROP×0.50, HARV_BASE×1.50, RHO_SELF×1.50, FAM_REC×1.50, SP_G2×0.50.

Still out (distance in seed SD): P5_rich_pt 6.7, G1_pav 5.4, PS2_share 5.2, LB_ratio 4.5, G1_map 4.3, KPb_strong 2.7, M4_reciprocity 2.4, G4_skip 1.2, PS1_spin 1.1, KPb_weak_e 1.1, AT1_d 1.0, C4S_top 1.0, LA_diff 0.9.

## 3. Clashing pairs

Singular values (mean Jacobian, SD per log unit): 169.8, 74.5, 45.0, 42.6, 28.6, 20.7, 16.1, 13.9 …

| Pair | Cosine | Cosine with the attainment direction (SIG_routine) removed |
|---|---|---|
| KPb_weak_e vs LB_ratio | -0.97 | -0.26 |
| KPb_strong vs LB_ratio | -0.97 | -0.20 |
| G1_map vs KPb_weak_e | -0.96 | +0.01 |
| G1_map vs KPb_strong | -0.96 | +0.03 |
| G4_skip vs KPb_weak_e | -0.93 | +0.02 |
| D1_interactivity vs G1_map | -0.93 | +0.05 |
| G4_skip vs KPb_strong | -0.92 | +0.02 |
| D1_interactivity vs LB_ratio | -0.92 | +0.20 |
| G1_pav vs KPb_weak_e | -0.91 | +0.03 |
| G1_pav vs KPb_strong | -0.91 | +0.02 |
| KPb_strong vs P5_rich_pt | -0.87 | +0.28 |
| D1_interactivity vs P5_rich_pt | -0.87 | -0.06 |
| KPb_weak_e vs P5_rich_pt | -0.87 | +0.38 |
| D1_interactivity vs G4_skip | -0.87 | +0.25 |
| P2_achievement vs P2_self_concept | -0.84 | -0.84 |
