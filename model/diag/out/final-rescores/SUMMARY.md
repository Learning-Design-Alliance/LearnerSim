# The final calibration's rival re-scores (25 Nov 2026)

Registration and amendments: `diag/final_rescores.py` (docstring); placement: `PLACEMENT.md`. DEVELOPMENT EVIDENCE ON SPENT SEEDS. Settings only: no default, band, target, check or reference changed; the calibration pass adopts what is decided.

Base for every re-score: the release base 27c8636ceda0d0c5 plus, as overrides, R401_SDF 2, NOTICE_K 8, SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2.0 (row 412 records no base-rate recalibration: SKIP_BASE stays -3.5 and the skip share rises from about .035 to .116), EFF_HALF .4441 (ln .5 / ln .21) with ENG_EPISODE 1, and the reviewed bands as targets.bands() holds them.

Q1: the default is REJECTED when its posterior against the admissible sourced alternatives is at most .05 and its bootstrap 97.5% bound at most .20. Q2: the leading alternative among the alternatives alone. A rejected default is replaced by the leader; runners-up disclosed.

## ROW 408 CONSTANTS (row408-constants)

    ROW 408 CONSTANTS Q1: DEFAULT B0 NOT REJECTED (p 1.000 [1.000, 1.000], P(top) 1.000; ALTERNATIVES' TOTAL 0.000)
    ROW 408 CONSTANTS Q2: NO ADMISSIBLE ALTERNATIVE
    ROW 408 CONSTANTS: RECOMMENDED DEFAULT B0 (DEFAULT KEPT: NOT REJECTED); ADEQUATE (MISSES ON TARGETS NOTHING HERE MOVES: NOTICE ([sealed])); DRIVEN BY n/a; MOVES: QRUN, SCHW; INADMISSIBLE: Q81 (A3 UNRESOLVED P10_var_ratio,P4_novice,PH_intrusive,Z1_answer_test), OLD408 (A3 UNRESOLVED P10_spurt,P10_var_ratio); UNRESOLVED (ADMITTED): none

- Default B0: p 1.000 [1.000, 1.000], P(top) 1.000: NOT REJECTED.
- No admissible alternative.
- Top of Q1: B0 against None; deciding targets (log-lik of the best cells): n/a.
- Recommended default: B0.

## PK0 (pk0-mixture)

    PK0 Q1: DEFAULT B0 NOT REJECTED (p 1.000 [1.000, 1.000], P(top) 1.000; ALTERNATIVES' TOTAL 0.000)
    PK0 Q2: NO ADMISSIBLE ALTERNATIVE
    PK0: RECOMMENDED DEFAULT B0 (DEFAULT KEPT: NOT REJECTED); ADEQUATE (MISSES ON TARGETS NOTHING HERE MOVES: NOTICE (+2.60)); DRIVEN BY n/a; MOVES: HALFORD, PKMIX; INADMISSIBLE: PK22 (A3 UNRESOLVED P10_spurt,P10_var_ratio,P1_share), PK32 (A3 UNRESOLVED P10_var_ratio,T1_dip_share,Z1_answer_test), PK42 (A3 UNRESOLVED P1_share); UNRESOLVED (ADMITTED): none

- Default B0: p 1.000 [1.000, 1.000], P(top) 1.000: NOT REJECTED.
- No admissible alternative.
- Top of Q1: B0 against None; deciding targets (log-lik of the best cells): n/a.
- Recommended default: B0.

## R407_NEW (r407-new)

    R407_NEW: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); DEFAULT B0 STAYS

## E3 FORGETTING (e3-forgetting)

    E3 FORGETTING: FLOOR FAIL: NOT READ (F4 W2_bias_16plus_o0,W2_ece_minus_oracle_o0,W2_bias_16plus_o1,W2_ece_minus_oracle_o1)

## WORKED-EXAMPLE LOAD (worked-example)

    WORKED-EXAMPLE LOAD Q1: DEFAULT KS32 NOT REJECTED (p 0.405 [0.301, 0.510], P(top) 0.893; ALTERNATIVES' TOTAL 0.595)
    WORKED-EXAMPLE LOAD Q2: LEADING ALTERNATIVE KS16 (p 0.468 [0.346, 0.587] AMONG THE ALTERNATIVES, P(top) 0.667; NOT CLEAR); RUNNERS-UP: KS64 0.409 [0.275, 0.547], H2-THR 0.065 [0.043, 0.097], H2-EI 0.043 [0.031, 0.060], H2-MAX 0.015 [0.010, 0.024]
    WORKED-EXAMPLE LOAD: RECOMMENDED DEFAULT KS32 (DEFAULT KEPT: NOT REJECTED); INADEQUATE AT P4_novice ([sealed]); DRIVEN BY P4_expert [sealed], P4_novice [sealed], SA1 [sealed]; MOVES: B6SRC_novice, B6SRC_reversal, B6_novice, B6_reversal, P4_expert, P4_novice, SA1; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

- Default KS32: p 0.405 [0.301, 0.510], P(top) 0.893: NOT REJECTED.
- Leader among the alternatives: KS16 p 0.468 [0.346, 0.587], P(top) 0.667.
- Top of Q1: KS32 against KS16; deciding targets (log-lik of the best cells): P4_expert [sealed], P4_novice [sealed], SA1 [sealed].
- Recommended default: KS32.

## SLEEP FORM (sleep-form)

    SLEEP FORM Q1: DEFAULT C3-ND NOT REJECTED (p 0.540 [0.519, 0.560], P(top) 1.000; ALTERNATIVES' TOTAL 0.460)
    SLEEP FORM Q2: LEADING ALTERNATIVE C1 (p 0.378 [0.372, 0.384] AMONG THE ALTERNATIVES, P(top) 1.000; NOT CLEAR); RUNNERS-UP: C2-NB 0.309 [0.306, 0.313], C1-NI 0.293 [0.288, 0.298], C5 0.020 [0.017, 0.022], CLK 0.000 [0.000, 0.000]
    SLEEP FORM: RECOMMENDED DEFAULT C3-ND (DEFAULT KEPT: NOT REJECTED); INADEQUATE AT TXS (+3.42); DRIVEN BY DAY1 +0.76, GAP24 +0.70, DAY3 -0.45; MOVES: DAY1, DAY3, GAP24, NIGHT12, PERS7, TXS, WAKE12; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

- Default C3-ND: p 0.540 [0.519, 0.560], P(top) 1.000: NOT REJECTED.
- Leader among the alternatives: C1 p 0.378 [0.372, 0.384], P(top) 1.000.
- Top of Q1: C3-ND against C1; deciding targets (log-lik of the best cells): DAY1 +0.76, GAP24 +0.70, DAY3 -0.45.
- Recommended default: C3-ND.

## STORAGE REFIT (storage-refit)

    STORAGE REFIT Q1: DEFAULT S16T2 NOT REJECTED (p 0.168 [0.145, 0.195], P(top) 0.702; ALTERNATIVES' TOTAL 0.832)
    STORAGE REFIT Q2: LEADING ALTERNATIVE S16 (p 0.183 [0.152, 0.220] AMONG THE ALTERNATIVES, P(top) 0.524; NOT CLEAR); RUNNERS-UP: S0 0.175 [0.161, 0.189], T2 0.173 [0.150, 0.195], K2 0.168 [0.147, 0.190], T4 0.099 [0.087, 0.110], S16T4 0.076 [0.059, 0.092], K4 0.067 [0.051, 0.087], OLD267 0.059 [0.049, 0.072]
    STORAGE REFIT: RECOMMENDED DEFAULT S16T2 (DEFAULT KEPT: NOT REJECTED); ADEQUATE; DRIVEN BY B1 +0.35, P13 -0.26, B2 +0.03; MOVES: B1, P13; INADMISSIBLE: none; UNRESOLVED (ADMITTED): OLD267 (G1R_map,G1R_pap), S16 (G1R_map), S0 (G1R_map,H1_bottom), T2 (G1R_pav,H1_bottom), T4 (H1_bottom), K2 (G1R_pap,G1R_pav,H1_bottom)

- Default S16T2: p 0.168 [0.145, 0.195], P(top) 0.702: NOT REJECTED.
- Leader among the alternatives: S16 p 0.183 [0.152, 0.220], P(top) 0.524.
- Top of Q1: S16T2 against S16; deciding targets (log-lik of the best cells): B1 +0.35, P13 -0.26, B2 +0.03.
- Recommended default: S16T2.

## Table

| re-score | default | Q1 | default p [95%] | Q2 leader (p among alternatives) | recommended |
|---|---|---|---|---|---|
| ROW 408 CONSTANTS | B0 | not rejected | 1.000 [1.000, 1.000] | none | B0 |
| PK0 | B0 | not rejected | 1.000 [1.000, 1.000] | none | B0 |
| R407_NEW | B0 | not read | - | - | B0 (stays) |
| E3 FORGETTING | ACTR | not read | - | - | ACTR (stays) |
| WORKED-EXAMPLE LOAD | KS32 | not rejected | 0.405 [0.301, 0.510] | KS16 0.468 | KS32 |
| SLEEP FORM | C3-ND | not rejected | 0.540 [0.519, 0.560] | C1 0.378 | C3-ND |
| STORAGE REFIT | S16T2 | not rejected | 0.168 [0.145, 0.195] | S16 0.183 | S16T2 |

## E3 forgetting, Amendment 4 (beside the registered FLOOR FAIL)

Amendment 4: read without W2_bias_16plus_o0, W2_ece_minus_oracle_o0, W2_bias_16plus_o1, W2_ece_minus_oracle_o1 (registered F4 failed on them; only the floor's numbers had been seen).

    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) Q1: DEFAULT ACTR NOT REJECTED (p 0.999 [0.971, 1.000], P(top) 1.000; ALTERNATIVES' TOTAL 0.001)
    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) Q2: LEADING ALTERNATIVE MCM (p 1.000 [1.000, 1.000] AMONG THE ALTERNATIVES, P(top) 1.000; CLEAR); RUNNERS-UP: RSIM 0.000 [0.000, 0.000], NONE 0.000 [0.000, 0.000]
    E3 FORGETTING (AMENDMENT 4, F4-UNRESOLVED TARGETS DROPPED) : RECOMMENDED DEFAULT ACTR (DEFAULT KEPT: NOT REJECTED); ADEQUATE; DRIVEN BY W2_gap_residual_o1 +1.88, W2_gap_residual_o0 +1.72, W2_cov80_16plus_o1 +0.95; MOVES: W0_cov80_1plus_o0, W0_cov80_1plus_o1, W1off_cov80_1plus_o0, W1off_cov80_1plus_o1, W2_cov80_16plus_o0, W2_cov80_16plus_o1, W2_cov80_1plus_o0, W2_cov80_1plus_o1, W2_gap_residual_o0, W2_gap_residual_o1; INADMISSIBLE: none; UNRESOLVED (ADMITTED): none

## Beside, deciding nothing

- ROW 408 CONSTANTS, every cell admitted (the guard's UNRESOLVED and INADMISSIBLE cells included): B0 0.520 [0.474, 0.569]; Q81 0.465 [0.418, 0.511]; OLD408 0.014 [0.012, 0.017].
- The guard's named keys on PAT (N 1500, 16 seeds, motivation settings on), per cell: B0: TG_ratio [sealed] (in), AT5_d [sealed] (in), P8_pre_post [sealed] (OUT); Q81: TG_ratio [sealed] (in), AT5_d [sealed] (in), P8_pre_post [sealed] (OUT); OLD408: TG_ratio [sealed] (in), AT5_d [sealed] (in), P8_pre_post [sealed] (OUT).
- PK0, every cell admitted (the guard's UNRESOLVED and INADMISSIBLE cells included): PK32 0.410 [0.361, 0.457]; PK22 0.349 [0.303, 0.395]; PK42 0.150 [0.122, 0.187]; B0 0.090 [0.077, 0.104].
- R407_NEW, every cell admitted (the guard's UNRESOLVED and INADMISSIBLE cells included): B0 0.553 [0.508, 0.599]; R407 0.447 [0.401, 0.492].

Row 412's skip form: no re-read needed (neither PK0 nor R407_NEW is recommended to change).

## Reused, not re-run

- Row 412's skip form (independent causes I at SKIP_K 2): its read already sits on this base except the PK0 mixture and R407_NEW; it is re-read only if either is recommended above.
- Pretesting's R56_POT .11248: a validity test (B8 reads -.059, PASS, on the current base).
- E3's fitted laws POW-FIT, EXP-FIT, POW-WE (100 or more nats behind); their constants were also reused, not refitted, for MCM and RSIM.
- Sleep arms C2, C3, C4, C1-NS, C4-NG; storage arms RK, PR, CAP8, NF (far behind in their tests).
- Row 422's START_RHO and LESSON_PREP: not scored here (another study owns that question).

## Compute

Local only, $0 rented. Lab jobs: 45.1 core-hours over 1720 jobs.

| readout | jobs | median s | max s | core-hours |
|---|---|---|---|---|
| carry-SA1-none | 71 | 35 | 46 | 0.72 |
| carry-SA1-override | 231 | 33 | 49 | 2.18 |
| g26e-world | 71 | 48 | 112 | 1.18 |
| ka-b6src-n400 | 151 | 20 | 34 | 0.92 |
| ka-n400 | 341 | 28 | 40 | 2.73 |
| p4-n1500 | 301 | 75 | 152 | 6.62 |
| pat-n1500 | 188 | 390 | 799 | 21.34 |
| row30-n400 | 121 | 25 | 40 | 0.87 |
| slp-final-n1500 | 61 | 42 | 43 | 0.70 |
| targets-n1500 | 113 | 209 | 408 | 6.87 |
| world-y1 | 71 | 42 | 85 | 0.99 |

E3 scoring jobs: 3.4 core-hours (world caches beside).

