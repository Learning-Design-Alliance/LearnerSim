# PSTATE correction: evidence on spent seeds 0-4

## Passes by pattern (every pattern, both arms)

| Pattern | base-ps | pstate |
|---|---|---|
| AT2 | 0/5 | 0/5 |
| AT3 | 5/5 | 5/5 |
| AT4 | 5/5 | 5/5 |
| AT5 | 2/5 | 2/5 |
| B1 | 0/5 | 0/5 |
| B2r | 5/5 | 5/5 |
| C4 | 5/5 | 5/5 |
| C4m | 0/5 | 0/5 |
| D1 | 0/5 | 0/5 |
| EE1 | 5/5 | 5/5 |
| EE2 | 0/5 | 0/5 |
| EE3 | 5/5 | 5/5 |
| G1 | 0/5 | 0/5 |
| G2 | 2/5 | 2/5 |
| G3 | 4/5 | 4/5 |
| G4 | 0/5 | 0/5 |
| H1 | 0/5 | 0/5 |
| IL1 | 0/5 | 0/5 |
| IL3 | 5/5 | 5/5 |
| KP-a | 0/5 | 0/5 |
| KP-b | 5/5 | 5/5 |
| KP-c | 5/5 | 0/5 |
| KP-g | 5/5 | 5/5 |
| LA | 0/5 | 0/5 |
| LB | 0/5 | 0/5 |
| LC | 0/5 | 0/5 |
| LD | 3/5 | 3/5 |
| LE | 0/5 | 0/5 |
| LF | 5/5 | 5/5 |
| M1 | 0/5 | 0/5 |
| M2 | 4/5 | 3/5 |
| M3 | 5/5 | 5/5 |
| M4 | 0/5 | 0/5 |
| N1 | 5/5 | 5/5 |
| N2 | 4/5 | 4/5 |
| NW-a | 0/5 | 0/5 |
| NW-c | 0/5 | 0/5 |
| NW-h | 3/5 | 3/5 |
| NW-i | 1/5 | 1/5 |
| P1 | 5/5 | 5/5 |
| P10 | 0/5 | 0/5 |
| P11 | 5/5 | 5/5 |
| P12 | 0/5 | 0/5 |
| P13 | 5/5 | 5/5 |
| P2 | 0/5 | 0/5 |
| P3 | 5/5 | 5/5 |
| P4 | 0/5 | 0/5 |
| P5 | 0/5 | 0/5 |
| P6 | 5/5 | 5/5 |
| P7 | 0/5 | 0/5 |
| P8 | 0/5 | 0/5 |
| P9 | 4/5 | 4/5 |
| PH | 0/5 | 0/5 |
| PS1 | 0/5 | 0/5 |
| PS2 | 0/5 | 0/5 |
| PS4 | 5/5 | 5/5 |
| RF1 | 0/5 | 0/5 |
| RG1 | 2/5 | 2/5 |
| S1 | 5/5 | 5/5 |
| SL1 | 2/5 | 2/5 |
| SP1 | 3/5 | 3/5 |
| T1 | 0/5 | 0/5 |
| TF | 5/5 | 5/5 |
| TG | 5/5 | 5/5 |
| TK | 5/5 | 5/5 |
| W1 | 0/5 | 0/5 |
| Z1 | 0/5 | 0/5 |
| Z3 | 0/5 | 0/5 |

## Harm table (carried patterns, section10)

| Pattern | Base | Edge-sitting (base) | pstate | pstate shift (SD) | pstate verdict |
|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 5/5 | C4S_bottom +0.0 | ok |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom -0.4 | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| G3 | 4/5 | G3_value@-0.35 | 4/5 | G3_value -0.0 (edge) | ok |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 5/5 | KPbT_weak_e +0.2 | ok |
| KP-c | 5/5 | — | 0/5 | KPc_l1 +17.8 (large move: reviewer looks; report only) | **harmed (count+other statistic)** |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.0 | ok |
| N2 | 4/5 | N2_bottom@[sealed] | 4/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 3/5 | — | 3/5 | — (no banded statistic) | ok |
| P1 | 5/5 | — | 5/5 | P1_share_1101b [sealed] | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -0.0 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok |

Harmed: ['KP-c']

## Check and report rows (mean over seeds; per seed)

- PSTATE_repeat: base 0.198 → pstate 0.020 (per seed 0.019, 0.020, 0.017, 0.021, 0.020)
- ES1_HA: base 0.278 → pstate 0.089 (per seed 0.067, 0.111, 0.102, 0.105, 0.061)
- ES1_LA: base 0.100 → pstate 0.032 (per seed 0.028, 0.027, 0.018, 0.064, 0.023)
- ES1_gap: base -0.178 → pstate -0.057 (per seed -0.039, -0.084, -0.084, -0.041, -0.038)
- ES3_LA: base 1.000 → pstate 1.000 (per seed 1.000, 1.000, 1.000, 1.000, 1.000)
- ES3_HA: base 1.000 → pstate 1.000 (per seed 1.000, 1.000, 1.000, 1.000, 1.000)
- KPc_l1: base 0.744 → pstate 0.641 (per seed 0.645, 0.638, 0.641, 0.648, 0.631)
- KPc_ratio: base 3.422 → pstate 1.990 (per seed 2.021, 1.950, 1.998, 2.064, 1.918)
- KPb_before: base 0.760 → pstate 0.760 (per seed 0.749, 0.752, 0.769, 0.774, 0.758)
- KPbT_strong: base 0.617 → pstate 0.615 (per seed 0.623, 0.631, 0.599, 0.598, 0.624)
- KPbT_weak_e: base 0.536 → pstate 0.537 (per seed 0.546, 0.536, 0.522, 0.541, 0.542)
- KPbT_weak_n: base [sealed] → pstate [sealed] (per seed [sealed], [sealed], [sealed], [sealed], [sealed])
- KPg_gap: base [sealed] → pstate [sealed] (per seed [sealed], [sealed], [sealed], [sealed], [sealed])
- EE1_top_over_bottom: base 0.183 → pstate 0.175 (per seed 0.170, 0.144, 0.183, 0.218, 0.159)
- EE1_peak_decile: base 1.000 → pstate 1.000 (per seed 1.000, 1.000, 1.000, 1.000, 1.000)
- RF1_d: base [sealed] → pstate [sealed] (per seed [sealed], [sealed], [sealed], [sealed], [sealed])
- HC1_high: base 0.070 → pstate 0.069 (per seed 0.069, 0.074, 0.074, 0.055, 0.075)
- HC1_low: base 0.001 → pstate 0.001 (per seed 0.001, 0.000, 0.001, 0.001, 0.000)
- KPa_diff: base -0.076 → pstate -0.076 (per seed -0.064, -0.082, -0.082, -0.068, -0.084)

## Every moved key (48)

| key | base | pstate |
|---|---|---|
| EE1_top_over_bottom | 0.1834 | 0.1751 |
| EE1_top_over_bottom_h0 | 0.2345 | 0.2396 |
| EE3_correct | 1.926 | 1.912 |
| EE3_other | -1.993 | -1.968 |
| EE3_popular | -1.355 | -1.36 |
| ES1_HA | 0.2783 | 0.08912 |
| ES1_LA | 0.1003 | 0.03181 |
| ES1_gap | -0.178 | -0.05732 |
| ES1_gap_thirds | -0.1856 | -0.05755 |
| ES2_HA | 0.6796 | 0.2881 |
| ES2_LA | 0.3107 | 0.1159 |
| HC1_high | 0.06979 | 0.06927 |
| HC1_low | 0.0005857 | 0.000633 |
| KPa_diff | -0.07573 | -0.07593 |
| KPa_intuitive | [sealed] | [sealed] |
| KPbT_strong | 0.6169 | 0.6151 |
| KPbT_weak_e | 0.5364 | 0.5374 |
| KPbT_weak_n | [sealed] | [sealed] |
| KPb_before | 0.7598 | 0.7604 |
| KPb_strong | 0.4969 | 0.4989 |
| KPb_weak_e | 0.386 | 0.385 |
| KPb_weak_n | [sealed] | [sealed] |
| KPc_l1 | 0.7437 | 0.6405 |
| KPc_ratio | 3.422 | 1.99 |
| M1_asymmetry | 2.333 | 2.343 |
| M1_gain_high | 0.08171 | 0.08753 |
| M1_gain_low | 0.08049 | 0.08345 |
| M1_gain_mid | 0.1015 | 0.1013 |
| M1_n_high | 25 | 29.8 |
| M1_n_low | 238 | 240.4 |
| M1_n_mid | 739 | 731.8 |
| M1_neither_gain | [sealed] | [sealed] |
| M1_switch_rw | 0.07515 | 0.07488 |
| M1_switch_wr | 0.1752 | 0.1754 |
| M2_ratio | 0.6237 | 0.6045 |
| M2_rw | 1929 | 1888 |
| M2_wr | 3090 | 3123 |
| M3_pairs | -0.1754 | -0.1736 |
| M3_right_hub | -0.7615 | -0.7617 |
| M3_wrong_hub | [sealed] | [sealed] |
| PS4_helpless | -0.01307 | -0.005094 |
| PS4_other | 0.01121 | 0.006613 |
| PSTATE_repeat | 0.1984 | 0.01956 |
| RF1_d | [sealed] | [sealed] |
| RF1_d_cr | 0.05742 | 0.04069 |
| RF1_d_mc4 | 0.09991 | 0.07885 |
| TK_other | 0.001858 | 0.0008117 |
| TK_trap | [sealed] | [sealed] |

**Check ES1_HA in .062-.158 pooled: 0.089 → PASS**
