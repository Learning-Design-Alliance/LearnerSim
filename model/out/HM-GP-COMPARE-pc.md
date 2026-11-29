# Emulator comparison, study pc: ridge vs GP with a seed-count nugget (exploration)

Held-out points of the newest round; 36 statistics. Trusted (held-out R² ≥ .7): ridge 23, GP 24. Median 2-SD coverage (≈ .95 is honest): ridge 1.00, GP 0.85. Median z-SD (1 is calibrated): ridge 0.63, GP 1.32.

| statistic | R² ridge | R² GP | coverage ridge | coverage GP | z-SD ridge | z-SD GP | GP noise SD | base seed SD | shortest length scales |
|---|---|---|---|---|---|---|---|---|---|
| TG_routine | -0.71 | -0.51 | 1.00 | 0.85 | 0.54 | 0.92 | 0.0126 | 0.0142 | APP_MEAN, MC_SHARE, FLOOR_FRAC |
| Z3_increase | 0.49 | 0.67 | 1.00 | 0.65 | 0.69 | 1.66 | 0.0041 | 0.0048 | GAME_BASE, AUTOMATED, MC_SHARE |
| G2_heavy | 0.82 | 0.98 | 1.00 | 1.00 | 0.51 | 0.93 | 0.0114 | 0.0142 | GAME_BASE, RHO_SELF, MC_SHARE |
| P1_gain | 0.54 | 0.65 | 1.00 | 1.00 | 0.46 | 0.82 | 0.0076 | 0.0138 | GAME_BASE, HELP_DECAY, AUTOMATED |
| LF_rt | 0.79 | 0.89 | 1.00 | 0.80 | 0.70 | 1.19 | 0.0089 | 0.0103 | AUTOMATED, G_PRACTICE, MC_SHARE |
| C4S_bottom | 0.82 | 0.91 | 1.00 | 0.75 | 0.65 | 1.47 | 0.0219 | 0.0259 | HELP_DECAY, GAME_BASE, E_INNER |
| AT3_beta | 0.43 | 0.51 | 1.00 | 0.80 | 0.85 | 1.47 | 0.0374 | 0.0647 | HELP_DECAY, FAM_REC, SSB |
| M4_density | 0.66 | 0.74 | 1.00 | 0.70 | 0.65 | 1.38 | 0.0027 | 0.0072 | SOC_SD, GAME_BASE, MC_SHARE |
| C4S_gap | 0.83 | 0.88 | 1.00 | 0.80 | 0.64 | 1.31 | 0.0230 | 0.0365 | HELP_DECAY, GAME_BASE, MC_SHARE |
| P5_item_repeat | 0.88 | 0.93 | 1.00 | 0.95 | 0.46 | 1.12 | 0.0039 | 0.0034 | HELP_DECAY, E_INNER, AUTOMATED |
| KPb_before | 0.48 | 0.53 | 0.95 | 0.85 | 0.63 | 1.18 | 0.0027 | 0.0096 | MC_SHARE, E_INNER, TRAP_SHARE |
| AT3_quit | 0.65 | 0.68 | 1.00 | 0.75 | 0.59 | 1.43 | 0.0355 | 0.0419 | HELP_DECAY, RATE_B, FAM_REC |
| G1R_pav | 0.66 | 0.69 | 1.00 | 0.85 | 0.69 | 1.30 | 0.0133 | 0.0297 | HELP_DECAY, FLOOR_FRAC, FAM_REC |
| KPbT_weak_n | 0.94 | 0.96 | 1.00 | 0.85 | 0.56 | 0.92 | 0.0054 | 0.0335 | E_INNER, FLOOR_FRAC, G_PRACTICE |
| KPbT_weak_e | 0.95 | 0.97 | 1.00 | 0.90 | 0.59 | 0.96 | 0.0052 | 0.0370 | E_INNER, FLOOR_FRAC, G_PRACTICE |
| P5_rich_pt | 0.95 | 0.96 | 1.00 | 0.95 | 0.64 | 1.33 | 0.0087 | 0.0227 | AUTOMATED, G_PRACTICE, FLOOR_FRAC |
| H1_top | 0.97 | 0.98 | 1.00 | 0.90 | 0.67 | 1.11 | 0.0112 | 0.0248 | E_INNER, HELP_PROP, GAME_BASE |
| G2_share | 0.97 | 0.98 | 1.00 | 0.75 | 0.62 | 1.94 | 0.0019 | 0.0026 | GAME_BASE, G_PRACTICE, RHO_SELF |
| D1_interactivity | 0.96 | 0.97 | 1.00 | 0.90 | 0.74 | 1.33 | 0.0007 | 0.0192 | AUTOMATED, G_PRACTICE, HELP_DECAY |
| G1R_map | 0.84 | 0.86 | 1.00 | 1.00 | 0.49 | 0.98 | 0.0166 | 0.0388 | HELP_PROP, SP_G2, E_INNER |
| P2_achievement | 0.73 | 0.74 | 1.00 | 0.85 | 0.47 | 1.24 | 0.0260 | 0.0298 | HELP_DECAY, RHO_SELF, FLOOR_FRAC |
| G3_value | 0.90 | 0.91 | 1.00 | 0.95 | 0.58 | 1.14 | 0.0204 | 0.0268 | SP_G2, SSB, GAME_BASE |
| P2_self_concept | 0.95 | 0.96 | 1.00 | 0.85 | 0.57 | 1.29 | 0.0491 | 0.0732 | HELP_DECAY, RHO_SELF, SSB |
| D1_trap | 0.94 | 0.95 | 1.00 | 0.75 | 0.92 | 1.57 | 0.0030 | 0.0061 | TRAP_SHARE, HELP_DECAY, FAM_REC |
| AT1_d | 0.83 | 0.83 | 1.00 | 0.65 | 0.79 | 1.86 | 0.0543 | 0.0642 | SSB, GAME_BASE, ARG |
| KPg_gap | 0.97 | 0.98 | 1.00 | 0.80 | 0.64 | 1.69 | 0.0050 | 0.0102 | AUTOMATED, FLOOR_FRAC, G_PRACTICE |
| KPbT_strong | 0.95 | 0.96 | 0.90 | 0.70 | 0.79 | 1.67 | 0.0032 | 0.0266 | TRAP_SHARE, SP_G2, HELP_DECAY |
| LC_rho | 0.69 | 0.69 | 1.00 | 0.80 | 0.83 | 1.53 | 0.0004 | 0.0256 | MC_SHARE, MIS_K, RATE_B |
| KPa_intuitive | 0.88 | 0.87 | 1.00 | 0.70 | 0.72 | 1.77 | 0.0056 | 0.0053 | FLOOR_FRAC, AUTOMATED, RATE_B |
| AT2_r | 0.40 | 0.40 | 1.00 | 0.80 | 0.63 | 1.49 | 0.0250 | 0.0366 | HELP_DECAY, GAME_BASE, SP_G2 |
| P13_summer_loss | 0.92 | 0.91 | 1.00 | 0.75 | 0.63 | 1.67 | 0.0158 | 0.0294 | AUTOMATED, FLOOR_FRAC, G_PRACTICE |
| P8_pre_post | 0.88 | 0.87 | 1.00 | 0.90 | 0.59 | 1.42 | 0.0085 | 0.0073 | AUTOMATED, G_PRACTICE, FLOOR_FRAC |
| N2_overall | 0.04 | 0.01 | 1.00 | 0.85 | 0.71 | 1.36 | 0.0218 | 0.0280 | SOC_SD, MC_SHARE, APP_MEAN |
| TK_trap | 0.84 | 0.79 | 1.00 | 0.80 | 0.52 | 1.08 | 0.0094 | 0.0067 | SOC_SD, MIS_K, AUTOMATED |
| B1_test | 0.57 | 0.47 | 1.00 | 0.85 | 0.60 | 1.18 | 0.0366 | 0.0290 | E_INNER, APP_MEAN, HELP_DECAY |
| P7_item_ratio | 0.36 | 0.11 | 1.00 | 0.90 | 0.57 | 1.10 | 0.0331 | 0.0145 | HELP_PROP, RHO_SELF, TRAP_SHARE |
