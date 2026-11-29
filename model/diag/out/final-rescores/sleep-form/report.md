# SLEEP FORM (final calibration re-score)

Registration: diag/final_rescores.py (docstring).

Base: release base 27c8636ceda0d0c5 plus the pending overrides R401_SDF 2, NOTICE_K 8, SKIP_PAV 0.53, Q_RUN 0.74, SKIP_FORM 1, SKIP_K 2, EFF_HALF 0.444141, ENG_EPISODE 1.

    SLEEP FORM Q1: DEFAULT C3-ND NOT REJECTED (p 0.540 [0.519, 0.560], P(top) 1.000; ALTERNATIVES' TOTAL 0.460)
    SLEEP FORM Q2: LEADING ALTERNATIVE C1 (p 0.378 [0.372, 0.384] AMONG THE ALTERNATIVES, P(top) 1.000; NOT CLEAR); RUNNERS-UP: C2-NB 0.309 [0.306, 0.313], C1-NI 0.293 [0.288, 0.298], C5 0.020 [0.017, 0.022], CLK 0.000 [0.000, 0.000]
    SLEEP FORM: RECOMMENDED DEFAULT C3-ND (DEFAULT KEPT: NOT REJECTED); INADEQUATE AT TXS (+3.42); DRIVEN BY DAY1 +0.76, GAP24 +0.70, DAY3 -0.45; MOVES: DAY1, DAY3, GAP24, NIGHT12, PERS7, TXS, WAKE12; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

CAVEAT: development evidence on spent seeds; each original's caveats on its targets, mappings and widenings stand; the base carries the pending overrides (R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2, EFF_HALF .4441, ENG_EPISODE 1), not an adopted base; the skip share is not recalibrated (about .035 to .116); a recommendation is not an adoption

| family | p (Q1) [95%] | P(top) | p among alternatives (Q2) [95%] | misses (best cell) |
|---|---|---|---|---|
| C3-ND | 0.540 [0.519, 0.560] | 1.000 | - | TXS |
| C1 | 0.174 [0.169, 0.179] | 0.000 | 0.378 [0.372, 0.384] | TXS |
| C2-NB | 0.142 [0.135, 0.151] | 0.000 | 0.309 [0.306, 0.313] | TXS |
| C1-NI | 0.135 [0.127, 0.143] | 0.000 | 0.293 [0.288, 0.298] | TXS |
| C5 | 0.009 [0.008, 0.010] | 0.000 | 0.020 [0.017, 0.022] | GAP24, TXS |
| CLK | 0.000 [0.000, 0.000] | 0.000 | 0.000 [0.000, 0.000] | NIGHT12, GAP24, TXS |
