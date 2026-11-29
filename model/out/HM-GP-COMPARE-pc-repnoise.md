# Emulator comparison, study pc: ridge vs GP with a seed-count nugget fixed at the replicate seed variance (exploration)

Held-out points of the newest round; 36 statistics. Trusted (held-out R² ≥ .7): ridge 23, GP 24. Median 2-SD coverage (≈ .95 is honest): ridge 1.00, GP 0.95. Median z-SD (1 is calibrated): ridge 0.63, GP 1.03.

| statistic | R² ridge | R² GP | coverage ridge | coverage GP | z-SD ridge | z-SD GP | GP noise SD | base seed SD | shortest length scales |
|---|---|---|---|---|---|---|---|---|---|
| TG_routine | -0.71 | -0.35 | 1.00 | 1.00 | 0.54 | 0.72 | 0.0161 | 0.0142 | MC_SHARE, FLOOR_FRAC, SSB |
| G2_heavy | 0.82 | 0.98 | 1.00 | 1.00 | 0.51 | 0.86 | 0.0097 | 0.0142 | GAME_BASE, RHO_SELF, MC_SHARE |
| P1_gain | 0.54 | 0.67 | 1.00 | 1.00 | 0.46 | 0.80 | 0.0079 | 0.0138 | GAME_BASE, HELP_DECAY, MC_SHARE |
| Z3_increase | 0.49 | 0.61 | 1.00 | 0.90 | 0.69 | 1.22 | 0.0072 | 0.0048 | GAME_BASE, MC_SHARE, AUTOMATED |
| KPb_before | 0.48 | 0.59 | 0.95 | 1.00 | 0.63 | 0.48 | 0.0155 | 0.0096 | AUTOMATED, MIS_K, E_INNER |
| LF_rt | 0.79 | 0.88 | 1.00 | 0.70 | 0.70 | 1.27 | 0.0112 | 0.0103 | AUTOMATED, G_PRACTICE, MC_SHARE |
| LC_rho | 0.69 | 0.78 | 1.00 | 1.00 | 0.83 | 0.98 | 0.0484 | 0.0256 | MC_SHARE, GAME_BASE, FLOOR_FRAC |
| C4S_bottom | 0.82 | 0.90 | 1.00 | 0.95 | 0.65 | 1.18 | 0.0326 | 0.0259 | HELP_DECAY, GAME_BASE, E_INNER |
| AT3_beta | 0.43 | 0.50 | 1.00 | 0.85 | 0.85 | 1.30 | 0.0444 | 0.0647 | HELP_DECAY, RHO_SELF, FAM_REC |
| C4S_gap | 0.83 | 0.88 | 1.00 | 0.95 | 0.64 | 1.20 | 0.0452 | 0.0365 | HELP_DECAY, GAME_BASE, SOC_SD |
| AT3_quit | 0.65 | 0.69 | 1.00 | 0.85 | 0.59 | 1.19 | 0.0421 | 0.0419 | HELP_DECAY, GAME_BASE, RATE_B |
| P5_item_repeat | 0.88 | 0.92 | 1.00 | 0.90 | 0.46 | 0.99 | 0.0026 | 0.0034 | HELP_DECAY, E_INNER, RATE_B |
| H1_top | 0.97 | 0.98 | 1.00 | 0.90 | 0.67 | 1.06 | 0.0159 | 0.0248 | HELP_PROP, GAME_BASE, E_INNER |
| G1R_map | 0.84 | 0.86 | 1.00 | 1.00 | 0.49 | 0.66 | 0.0323 | 0.0388 | E_INNER, G_PRACTICE, HELP_DECAY |
| KPbT_weak_n | 0.94 | 0.96 | 1.00 | 1.00 | 0.56 | 0.63 | 0.0271 | 0.0335 | E_INNER, AUTOMATED, MIS_K |
| G2_share | 0.97 | 0.98 | 1.00 | 0.65 | 0.62 | 2.03 | 0.0021 | 0.0026 | GAME_BASE, MC_SHARE, ARG |
| KPbT_weak_e | 0.95 | 0.96 | 1.00 | 1.00 | 0.59 | 0.68 | 0.0281 | 0.0370 | E_INNER, AUTOMATED, MIS_K |
| P2_self_concept | 0.95 | 0.96 | 1.00 | 1.00 | 0.57 | 0.96 | 0.0855 | 0.0732 | HELP_DECAY, RHO_SELF, AUTOMATED |
| P5_rich_pt | 0.95 | 0.96 | 1.00 | 0.95 | 0.64 | 0.98 | 0.0235 | 0.0227 | AUTOMATED, G_PRACTICE, SP_G2 |
| AT1_d | 0.83 | 0.83 | 1.00 | 0.80 | 0.79 | 1.60 | 0.0642 | 0.0642 | SSB, HELP_DECAY, G_PRACTICE |
| P2_achievement | 0.73 | 0.74 | 1.00 | 0.85 | 0.47 | 1.24 | 0.0256 | 0.0298 | HELP_DECAY, RHO_SELF, FLOOR_FRAC |
| D1_interactivity | 0.96 | 0.96 | 1.00 | 1.00 | 0.74 | 1.01 | 0.0268 | 0.0192 | AUTOMATED, G_PRACTICE, E_INNER |
| M4_density | 0.66 | 0.66 | 1.00 | 1.00 | 0.65 | 0.53 | 0.0093 | 0.0072 | AUTOMATED, MC_SHARE, SOC_SD |
| D1_trap | 0.94 | 0.94 | 1.00 | 0.95 | 0.92 | 0.99 | 0.0115 | 0.0061 | HELP_DECAY, GAME_BASE, RHO_SELF |
| G1R_pav | 0.66 | 0.66 | 1.00 | 1.00 | 0.69 | 0.63 | 0.0453 | 0.0297 | HELP_DECAY, SSB, FLOOR_FRAC |
| KPbT_strong | 0.95 | 0.95 | 0.90 | 0.90 | 0.79 | 0.91 | 0.0259 | 0.0266 | AUTOMATED, GAME_BASE, FLOOR_FRAC |
| KPg_gap | 0.97 | 0.97 | 1.00 | 0.90 | 0.64 | 1.30 | 0.0086 | 0.0102 | E_INNER, MC_SHARE, AUTOMATED |
| G3_value | 0.90 | 0.90 | 1.00 | 0.95 | 0.58 | 1.14 | 0.0304 | 0.0268 | GAME_BASE, RHO_SELF, G_PRACTICE |
| P8_pre_post | 0.88 | 0.88 | 1.00 | 0.95 | 0.59 | 1.11 | 0.0117 | 0.0073 | AUTOMATED, G_PRACTICE, FLOOR_FRAC |
| KPa_intuitive | 0.88 | 0.87 | 1.00 | 0.90 | 0.72 | 1.24 | 0.0093 | 0.0053 | AUTOMATED, FLOOR_FRAC, RATE_B |
| P13_summer_loss | 0.92 | 0.91 | 1.00 | 0.80 | 0.63 | 1.50 | 0.0185 | 0.0294 | AUTOMATED, FLOOR_FRAC, G_PRACTICE |
| TK_trap | 0.84 | 0.81 | 1.00 | 0.95 | 0.52 | 0.98 | 0.0115 | 0.0067 | SOC_SD, MIS_K, FLOOR_FRAC |
| N2_overall | 0.04 | 0.01 | 1.00 | 0.85 | 0.71 | 1.21 | 0.0253 | 0.0280 | SOC_SD, MC_SHARE, APP_MEAN |
| AT2_r | 0.40 | 0.37 | 1.00 | 0.90 | 0.63 | 1.08 | 0.0368 | 0.0366 | HELP_DECAY, GAME_BASE, AUTOMATED |
| P7_item_ratio | 0.36 | 0.33 | 1.00 | 0.95 | 0.57 | 0.94 | 0.0473 | 0.0145 | HELP_PROP, RHO_SELF, TRAP_SHARE |
| B1_test | 0.57 | 0.52 | 1.00 | 0.90 | 0.60 | 1.11 | 0.0421 | 0.0290 | APP_MEAN, E_INNER, SSB |
