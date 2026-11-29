# v8f calibration (history matching) (30 points x 2 seeds, full size)

| Row | Band | R² (LOO) | resid SD | points in band |
|---|---|---|---|---|
| ey1_latent_value_beta | 0.59–0.85 | 0.99 | 0.014 | 21/30 |
| stab_value | 0.43–0.8 | 0.91 | 0.034 | 26/30 |
| c2_class_support_cal | 0.16–0.76 | 0.96 | 0.035 | 19/30 |
| r_P_value_within_a70 | 0.18–0.29 | 1.00 | 0.005 | 8/30 |
| ey4_within_r | 0.33–0.77 | 0.96 | 0.031 | 25/30 |
| vs6_within_ar | 0.17–0.76 | 0.83 | 0.108 | 21/30 |
| ach_to_value | 0.09–0.14 | 0.21 | 0.029 | 14/30 |
| r_sc_pre | 0.27–0.44 | 0.75 | 0.015 | 1/30 |
| bf1_ctx | -0.35–-0.1 | -1.63 | 0.051 | 30/30 |
| bf2_ratio | -0.7–-0.25 | -1.89 | 0.093 | 30/30 |
| effort_on_value_given_sc | 0.25–0.45 | 0.82 | 0.027 | 17/30 |
| re2_obs_sc_to_ach | 0.03–0.13 | 0.25 | 0.019 | 15/30 |
| r_effort_pre_noisy | 0.25–0.35 | 0.74 | 0.020 | 23/30 |
| r_value_pre_a80 | 0.06–0.32 | 0.96 | 0.014 | 1/30 |

Settings with every row within 2 emulator SDs of its band: 0.005% of the box.

Lowest-implausibility settings:

- V8F_HS 0.366, V8F_WT 0.730, V8F_WC 0.115, V8F_CP 0.208, V8F_CS 0.255, V8F_PHI_S 0.860, V8E4_AV 0.242, V8F_CA 0.126 (I 1.86)
- V8F_HS 0.502, V8F_WT 0.566, V8F_WC 0.246, V8F_CP 0.205, V8F_CS 0.308, V8F_PHI_S 0.944, V8E4_AV 0.265, V8F_CA 0.088 (I 1.90)
- V8F_HS 0.307, V8F_WT 0.652, V8F_WC 0.109, V8F_CP 0.191, V8F_CS 0.329, V8F_PHI_S 0.857, V8E4_AV 0.278, V8F_CA 0.126 (I 1.91)
- V8F_HS 0.405, V8F_WT 0.635, V8F_WC 0.024, V8F_CP 0.305, V8F_CS 0.303, V8F_PHI_S 0.826, V8E4_AV 0.224, V8F_CA 0.102 (I 1.92)
- V8F_HS 0.317, V8F_WT 0.688, V8F_WC 0.020, V8F_CP 0.272, V8F_CS 0.286, V8F_PHI_S 0.934, V8E4_AV 0.288, V8F_CA 0.118 (I 1.94)
