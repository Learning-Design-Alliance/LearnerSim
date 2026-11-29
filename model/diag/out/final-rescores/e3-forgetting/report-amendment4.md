# E3 FORGETTING (final calibration re-score)

Registration: diag/final_rescores.py (docstring).

Base: release base 27c8636ceda0d0c5 plus the pending overrides R401_SDF 2, NOTICE_K 8, SKIP_PAV 0.53, Q_RUN 0.74, SKIP_FORM 1, SKIP_K 2, EFF_HALF 0.444141, ENG_EPISODE 1.

    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) Q1: DEFAULT ACTR NOT REJECTED (p 0.999 [0.971, 1.000], P(top) 1.000; ALTERNATIVES' TOTAL 0.001)
    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) Q2: LEADING ALTERNATIVE MCM (p 1.000 [1.000, 1.000] AMONG THE ALTERNATIVES, P(top) 1.000; CLEAR); RUNNERS-UP: RSIM 0.000 [0.000, 0.000], NONE 0.000 [0.000, 0.000]
    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) : RECOMMENDED DEFAULT ACTR (DEFAULT KEPT: NOT REJECTED); ADEQUATE; DRIVEN BY W2_gap_residual_o1 +1.88, W2_gap_residual_o0 +1.72, W2_cov80_16plus_o1 +0.95; MOVES: W0_cov80_1plus_o0, W0_cov80_1plus_o1, W1off_cov80_1plus_o0, W1off_cov80_1plus_o1, W2_cov80_16plus_o0, W2_cov80_16plus_o1, W2_cov80_1plus_o0, W2_cov80_1plus_o1, W2_gap_residual_o0, W2_gap_residual_o1; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

CAVEAT: development evidence on spent seeds; each original's caveats on its targets, mappings and widenings stand; the base carries the pending overrides (R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2, EFF_HALF .4441, ENG_EPISODE 1), not an adopted base; the skip share is not recalibrated (about .035 to .116); a recommendation is not an adoption

| family | p (Q1) [95%] | P(top) | p among alternatives (Q2) [95%] | misses (best cell) |
|---|---|---|---|---|
| ACTR | 0.999 [0.971, 1.000] | 1.000 | - | none |
| MCM | 0.001 [0.000, 0.029] | 0.000 | 1.000 [1.000, 1.000] | W2_gap_residual_o0, W2_gap_residual_o1 |
| RSIM | 0.000 [0.000, 0.000] | 0.000 | 0.000 [0.000, 0.000] | W2_cov80_1plus_o0, W2_cov80_16plus_o0, W1off_cov80_1plus_o0, W2_cov80_1plus_o1, W2_cov80_16plus_o1, W1off_cov80_1plus_o1 |
| NONE | 0.000 [0.000, 0.000] | 0.000 | 0.000 [0.000, 0.000] | W2_cov80_1plus_o0, W2_cov80_16plus_o0, W1off_cov80_1plus_o0, W2_cov80_1plus_o1, W2_cov80_16plus_o1, W1off_cov80_1plus_o1 |
