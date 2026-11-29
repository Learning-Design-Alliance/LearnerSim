# Untested-in-isolation spread (flight 2 proxies, bundle setting)

D = DEPENDS (|z| > 2, or unknown). Report only: a DEPENDS never blocks, suffixes or changes a verdict (A1.6 Q6).

| Mechanism | Null | IL1_d1 delta (z) | P9_testing delta (z) | LF_rt delta (z) | KPg_gap delta (z) |
|---|---|---|---|---|---|
| effort-state | no_state | -0.016 (-0.2) | +0.031 (z n/a) **D** | -0.013 (-0.8) | +0.006 (+1.0) |
| familiarity-recognition | no_familiarity | -0.028 (-0.3) | -0.037 (z n/a) **D** | +0.028 (+1.7) | +0.004 (+0.7) |
| coupling | no_coupling | -0.028 (-0.3) | -0.023 (z n/a) **D** | +0.055 (+3.3) **D** | -0.039 (-7.2) **D** (hazy clause, report only) |
| cognitive-load | GAMMA_L=0, GAMMA_R=0 | +0.018 (+0.2) | +0.033 (z n/a) **D** | -0.004 (-0.3) | -0.065 (-12.0) **D** (hazy clause, report only) |
| memory-forgetting | FLOOR_FRAC=1.0 | +0.026 (+0.3) | -0.003 (z n/a) **D** | -0.082 (-5.0) **D** | -0.172 (-31.8) **D** (hazy clause, report only) |
| spacing | SP_G2=0.0, SP_FAIL=1.0 | -0.004 (-0.0) | +0.096 (z n/a) **D** | -0.018 (-1.1) | -0.075 (-14.0) **D** (hazy clause, report only) |
| lesson-attachment | ENC_FLOOR=1 (partial) | -0.029 (-0.3) | +0.028 (z n/a) **D** | +0.004 (+0.2) | -0.013 (-2.4) **D** (hazy clause, report only) |
| summer-break | SUMMER_DAYS=0 | -0.016 (-0.2) | +0.019 (z n/a) **D** | -0.002 (-0.1) | -0.002 (-0.4) |
| state-estimator-overconfidence | real-data predictive spread on half B (score_flight2 s4.8: T at k = 1, 1.5, 2; DEPENDS if |dT(k = 2)| > .0025), not a simulator null | see s4.8 | see s4.8 | see s4.8 | see s4.8 |
