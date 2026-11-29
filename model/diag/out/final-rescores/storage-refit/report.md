# STORAGE REFIT (final calibration re-score)

Registration: diag/final_rescores.py (docstring).

Base: release base 27c8636ceda0d0c5 plus the pending overrides R401_SDF 2, NOTICE_K 8, SKIP_PAV 0.53, Q_RUN 0.74, SKIP_FORM 1, SKIP_K 2, EFF_HALF 0.444141, ENG_EPISODE 1.

    STORAGE REFIT Q1: DEFAULT S16T2 NOT REJECTED (p 0.168 [0.145, 0.195], P(top) 0.702; ALTERNATIVES' TOTAL 0.832)
    STORAGE REFIT Q2: LEADING ALTERNATIVE S16 (p 0.183 [0.152, 0.220] AMONG THE ALTERNATIVES, P(top) 0.524; NOT CLEAR); RUNNERS-UP: S0 0.175 [0.161, 0.189], T2 0.173 [0.150, 0.195], K2 0.168 [0.147, 0.190], T4 0.099 [0.087, 0.110], S16T4 0.076 [0.059, 0.092], K4 0.067 [0.051, 0.087], OLD267 0.059 [0.049, 0.072]
    STORAGE REFIT: RECOMMENDED DEFAULT S16T2 (DEFAULT KEPT: NOT REJECTED); ADEQUATE; DRIVEN BY B1 +0.35, P13 -0.26, B2 +0.03; MOVES: B1, P13; INADMISSIBLE: none; UNRESOLVED (ADMITTED): OLD267 (G1R_map,G1R_pap), S16 (G1R_map), S0 (G1R_map,H1_bottom), T2 (G1R_pav,H1_bottom), T4 (H1_bottom), K2 (G1R_pap,G1R_pav,H1_bottom)

CAVEAT: development evidence on spent seeds; each original's caveats on its targets, mappings and widenings stand; the base carries the pending overrides (R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2, EFF_HALF .4441, ENG_EPISODE 1), not an adopted base; the skip share is not recalibrated (about .035 to .116); a recommendation is not an adoption

| family | p (Q1) [95%] | P(top) | p among alternatives (Q2) [95%] | misses (best cell) |
|---|---|---|---|---|
| S16T2 | 0.168 [0.145, 0.195] | 0.702 | - | none |
| S16 | 0.152 [0.124, 0.186] | 0.246 | 0.183 [0.152, 0.220] | none |
| S0 | 0.146 [0.135, 0.156] | 0.004 | 0.175 [0.161, 0.189] | none |
| T2 | 0.144 [0.125, 0.163] | 0.048 | 0.173 [0.150, 0.195] | none |
| K2 | 0.139 [0.124, 0.156] | 0.001 | 0.168 [0.147, 0.190] | none |
| T4 | 0.082 [0.071, 0.093] | 0.000 | 0.099 [0.087, 0.110] | none |
| S16T4 | 0.063 [0.049, 0.078] | 0.000 | 0.076 [0.059, 0.092] | none |
| K4 | 0.056 [0.043, 0.073] | 0.000 | 0.067 [0.051, 0.087] | none |
| OLD267 | 0.049 [0.040, 0.060] | 0.000 | 0.059 [0.049, 0.072] | none |
