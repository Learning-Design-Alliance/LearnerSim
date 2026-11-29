# WORKED-EXAMPLE LOAD (final calibration re-score)

Registration: diag/final_rescores.py (docstring).

Base: release base 27c8636ceda0d0c5 plus the pending overrides R401_SDF 2, NOTICE_K 8, SKIP_PAV 0.53, Q_RUN 0.74, SKIP_FORM 1, SKIP_K 2, EFF_HALF 0.444141, ENG_EPISODE 1.

    WORKED-EXAMPLE LOAD Q1: DEFAULT KS32 NOT REJECTED (p 0.405 [0.301, 0.510], P(top) 0.893; ALTERNATIVES' TOTAL 0.595)
    WORKED-EXAMPLE LOAD Q2: LEADING ALTERNATIVE KS16 (p 0.468 [0.346, 0.587] AMONG THE ALTERNATIVES, P(top) 0.667; NOT CLEAR); RUNNERS-UP: KS64 0.409 [0.275, 0.547], H2-THR 0.065 [0.043, 0.097], H2-EI 0.043 [0.031, 0.060], H2-MAX 0.015 [0.010, 0.024]
    WORKED-EXAMPLE LOAD: RECOMMENDED DEFAULT KS32 (DEFAULT KEPT: NOT REJECTED); INADEQUATE AT P4_novice (-2.33); DRIVEN BY P4_expert +0.89, P4_novice -0.39, SA1 -0.06; MOVES: B6SRC_novice, B6SRC_reversal, B6_novice, B6_reversal, P4_expert, P4_novice, SA1; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

CAVEAT: development evidence on spent seeds; each original's caveats on its targets, mappings and widenings stand; the base carries the pending overrides (R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2, EFF_HALF .4441, ENG_EPISODE 1), not an adopted base; the skip share is not recalibrated (about .035 to .116); a recommendation is not an adoption

| family | p (Q1) [95%] | P(top) | p among alternatives (Q2) [95%] | misses (best cell) |
|---|---|---|---|---|
| KS32 | 0.405 [0.301, 0.510] | 0.893 | - | P4_novice |
| KS16 | 0.278 [0.193, 0.378] | 0.085 | 0.468 [0.346, 0.587] | P4_novice |
| KS64 | 0.243 [0.159, 0.333] | 0.022 | 0.409 [0.275, 0.547] | P4_novice |
| H2-THR | 0.038 [0.026, 0.057] | 0.000 | 0.065 [0.043, 0.097] | P4_novice |
| H2-EI | 0.026 [0.018, 0.037] | 0.000 | 0.043 [0.031, 0.060] | P4_novice |
| H2-MAX | 0.009 [0.006, 0.014] | 0.000 | 0.015 [0.010, 0.024] | P4_novice |
