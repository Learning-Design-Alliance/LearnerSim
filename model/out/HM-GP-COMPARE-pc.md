# Emulator comparison, study pc: ridge vs GP with a seed-count nugget (exploration)

Held-out points of the newest round; 36 statistics. Trusted (held-out R² ≥ .7): ridge 23, GP 24. Median 2-SD coverage (≈ .95 is honest): ridge 1.00, GP 0.85. Median z-SD (1 is calibrated): ridge 0.63, GP 1.32.

| statistic | R² ridge | R² GP | coverage ridge | coverage GP | z-SD ridge | z-SD GP | GP noise SD | base seed SD | shortest length scales |
|---|---|---|---|---|---|---|---|---|---|
| TG_routine | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | APP_MEAN, MC_SHARE, FLOOR_FRAC |
| Z3_increase | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | GAME_BASE, AUTOMATED, MC_SHARE |
| G2_heavy | 0.82 | 0.98 | 1.00 | 1.00 | 0.51 | 0.93 | 0.0114 | 0.0142 | GAME_BASE, RHO_SELF, MC_SHARE |
| P1_gain | 0.54 | 0.65 | 1.00 | 1.00 | 0.46 | 0.82 | 0.0076 | 0.0138 | GAME_BASE, HELP_DECAY, AUTOMATED |
| LF_rt | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | AUTOMATED, G_PRACTICE, MC_SHARE |
| C4S_bottom | 0.82 | 0.91 | 1.00 | 0.75 | 0.65 | 1.47 | 0.0219 | 0.0259 | HELP_DECAY, GAME_BASE, E_INNER |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | HELP_DECAY, FAM_REC, SSB |
| M4_density | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | SOC_SD, GAME_BASE, MC_SHARE |
| C4S_gap | 0.83 | 0.88 | 1.00 | 0.80 | 0.64 | 1.31 | 0.0230 | 0.0365 | HELP_DECAY, GAME_BASE, MC_SHARE |
| P5_item_repeat | 0.88 | 0.93 | 1.00 | 0.95 | 0.46 | 1.12 | 0.0039 | 0.0034 | HELP_DECAY, E_INNER, AUTOMATED |
| KPb_before | 0.48 | 0.53 | 0.95 | 0.85 | 0.63 | 1.18 | 0.0027 | 0.0096 | MC_SHARE, E_INNER, TRAP_SHARE |
| AT3_quit | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | HELP_DECAY, RATE_B, FAM_REC |
| G1R_pav | 0.66 | 0.69 | 1.00 | 0.85 | 0.69 | 1.30 | 0.0133 | 0.0297 | HELP_DECAY, FLOOR_FRAC, FAM_REC |
| KPbT_weak_n | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | E_INNER, FLOOR_FRAC, G_PRACTICE |
| KPbT_weak_e | 0.95 | 0.97 | 1.00 | 0.90 | 0.59 | 0.96 | 0.0052 | 0.0370 | E_INNER, FLOOR_FRAC, G_PRACTICE |
| P5_rich_pt | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | AUTOMATED, G_PRACTICE, FLOOR_FRAC |
| H1_top | 0.97 | 0.98 | 1.00 | 0.90 | 0.67 | 1.11 | 0.0112 | 0.0248 | E_INNER, HELP_PROP, GAME_BASE |
| G2_share | 0.97 | 0.98 | 1.00 | 0.75 | 0.62 | 1.94 | 0.0019 | 0.0026 | GAME_BASE, G_PRACTICE, RHO_SELF |
| D1_interactivity | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | AUTOMATED, G_PRACTICE, HELP_DECAY |
| G1R_map | 0.84 | 0.86 | 1.00 | 1.00 | 0.49 | 0.98 | 0.0166 | 0.0388 | HELP_PROP, SP_G2, E_INNER |
| P2_achievement | 0.73 | 0.74 | 1.00 | 0.85 | 0.47 | 1.24 | 0.0260 | 0.0298 | HELP_DECAY, RHO_SELF, FLOOR_FRAC |
| G3_value | 0.90 | 0.91 | 1.00 | 0.95 | 0.58 | 1.14 | 0.0204 | 0.0268 | SP_G2, SSB, GAME_BASE |
| P2_self_concept | 0.95 | 0.96 | 1.00 | 0.85 | 0.57 | 1.29 | 0.0491 | 0.0732 | HELP_DECAY, RHO_SELF, SSB |
| D1_trap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | TRAP_SHARE, HELP_DECAY, FAM_REC |
| AT1_d | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | SSB, GAME_BASE, ARG |
| KPg_gap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | AUTOMATED, FLOOR_FRAC, G_PRACTICE |
| KPbT_strong | 0.95 | 0.96 | 0.90 | 0.70 | 0.79 | 1.67 | 0.0032 | 0.0266 | TRAP_SHARE, SP_G2, HELP_DECAY |
| LC_rho | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | MC_SHARE, MIS_K, RATE_B |
| KPa_intuitive | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | FLOOR_FRAC, AUTOMATED, RATE_B |
| AT2_r | 0.40 | 0.40 | 1.00 | 0.80 | 0.63 | 1.49 | 0.0250 | 0.0366 | HELP_DECAY, GAME_BASE, SP_G2 |
| P13_summer_loss | 0.92 | 0.91 | 1.00 | 0.75 | 0.63 | 1.67 | 0.0158 | 0.0294 | AUTOMATED, FLOOR_FRAC, G_PRACTICE |
| P8_pre_post | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | AUTOMATED, G_PRACTICE, FLOOR_FRAC |
| N2_overall | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | SOC_SD, MC_SHARE, APP_MEAN |
| TK_trap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | SOC_SD, MIS_K, AUTOMATED |
| B1_test | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | E_INNER, APP_MEAN, HELP_DECAY |
| P7_item_ratio | 0.36 | 0.11 | 1.00 | 0.90 | 0.57 | 1.10 | 0.0331 | 0.0145 | HELP_PROP, RHO_SELF, TRAP_SHARE |
