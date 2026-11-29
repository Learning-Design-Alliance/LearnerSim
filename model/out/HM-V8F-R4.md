# v8f calibration (history matching) (40 points x 2 seeds, full size)

| Row | Band | R² (LOO) | resid SD | points in band |
|---|---|---|---|---|
| ey1_latent_value_beta | 0.59–0.85 | 0.98 | 0.008 | 27/40 |
| stab_value | 0.43–0.8 | 0.99 | 0.011 | 33/40 |
| c2_class_support_cal | 0.16–0.76 | 0.99 | 0.020 | 38/40 |
| r_P_value_within_a70 | 0.18–0.29 | 1.00 | 0.003 | 25/40 |
| ey4_within_r | 0.33–0.77 | 0.95 | 0.022 | 32/40 |
| vs6_within_ar | 0.17–0.76 | 0.82 | 0.052 | 28/40 |
| ach_to_value | 0.09–0.14 | 0.61 | 0.016 | 13/40 |
| r_sc_pre | 0.27–0.44 | 0.84 | 0.013 | 28/40 |
| bf1_ctx | -0.35–-0.1 | -0.16 | 0.032 | 40/40 |
| bf2_ratio | -0.7–-0.25 | -0.19 | 0.067 | 40/40 |
| effort_on_value_given_sc | 0.25–0.45 | 0.83 | 0.022 | 16/40 |
| re2_obs_sc_to_ach | 0.03–0.13 | 0.10 | 0.014 | 27/40 |
| r_effort_pre_noisy | 0.25–0.35 | 0.48 | 0.022 | 26/40 |
| r_value_pre_a80 | 0.06–0.32 | 0.93 | 0.019 | 30/40 |
| te1_r_effort_score | 0.05–0.3 | 0.71 | 0.046 | 15/40 |
| te3_effort_given_sc | 0.015–0.21 | 0.80 | 0.041 | 17/40 |
| pf2_value_direct | -0.1–0.06 | 0.82 | 0.013 | 40/40 |

Settings with every row within 2 emulator SDs of its band: 11.500% of the box.

Lowest-implausibility settings:

- V8F_HS 0.572, V8F_WT 0.839, V8F_WC 0.128, V8F_CP 0.205, V8F_CS 0.361, V8F_PHI_S 0.906, V8E4_AV 0.281, V8F_CA 0.295, V8F_BV 0.033, V8F_BI 0.223 (I 0.00)
- V8F_HS 0.392, V8F_WT 0.838, V8F_WC 0.018, V8F_CP 0.240, V8F_CS 0.327, V8F_PHI_S 0.939, V8E4_AV 0.387, V8F_CA 0.294, V8F_BV 0.018, V8F_BI 0.554 (I 0.00)
- V8F_HS 0.501, V8F_WT 0.747, V8F_WC 0.107, V8F_CP 0.314, V8F_CS 0.203, V8F_PHI_S 0.818, V8E4_AV 0.344, V8F_CA 0.275, V8F_BV 0.070, V8F_BI 0.174 (I 0.00)
- V8F_HS 0.326, V8F_WT 0.834, V8F_WC 0.084, V8F_CP 0.328, V8F_CS 0.234, V8F_PHI_S 0.856, V8E4_AV 0.323, V8F_CA 0.206, V8F_BV 0.035, V8F_BI 0.125 (I 0.00)
- V8F_HS 0.492, V8F_WT 0.695, V8F_WC 0.117, V8F_CP 0.326, V8F_CS 0.336, V8F_PHI_S 0.843, V8E4_AV 0.376, V8F_CA 0.255, V8F_BV 0.119, V8F_BI 0.138 (I 0.00)
