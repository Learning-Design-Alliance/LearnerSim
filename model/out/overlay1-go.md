# Staged overlay 1: spent-seed GO pass (seeds 0-4; reviewers: spent values)

harm reference harm-reference-ov1.json sha256 462dd3d5f0e453b681116c39b237225917a5194ec865ab0812b350f824cffd01

## Integrity

- I1 keys resolve: 13 named, unresolved none; runs missing a key the overlay reads: none: held
- I3 only what it names: bands changed ['IL1_d1', 'LC_rho', 'LF_rt', 'P8_pre_gain', 'V8E_ach_to_value', 'V8E_r_value_pre', 'Z3_increase']; report-only added ['AT3_quit', 'AT5_d', 'G4_map', 'KPa_intuitive', 'LA_r', 'P3_d10']; changed but not declared: none; replica disagreements: none (LA excluded, as staged_check: the stored LA verdict reads harness keys the replica does not) (a pattern outside the 11 cannot move: no band it reads changes, score.deciding_keys reads bands()): held

| arm | pattern | off (stored rule) | on (overlay) | flips |
|---|---|---|---|---|
| base-f1 | LC | PPPPP | PPPPP | 0 |
| base-f1 | LF | PPPPP | PPPPP | 0 |
| base-f1 | IL1 | ..... | PPPPP | 5 |
| base-f1 | P8 | ..... | ..... | 0 |
| base-f1 | AT3 | PPPPP | PPPPP | 0 |
| base-f1 | AT5 | ..P.P | ..P.P | 0 |
| base-f1 | Z3 | ..... | P.P.P | 3 |
| base-f1 | G4 | ..... | ..... | 0 |
| base-f1 | P3 | PPPPP | PPPPP | 0 |
| base-f1 | KP-a | ..... | ..... | 0 |
| base-f1 | LA | ..... | ..... | 0 |
| f1occ | LC | PPPPP | PPPPP | 0 |
| f1occ | LF | PPPPP | PPPPP | 0 |
| f1occ | IL1 | ..... | PPPPP | 5 |
| f1occ | P8 | ..... | ..... | 0 |
| f1occ | AT3 | PPPPP | PPPPP | 0 |
| f1occ | AT5 | P.PPP | P.PPP | 0 |
| f1occ | Z3 | ..... | PPPPP | 5 |
| f1occ | G4 | ..... | ..... | 0 |
| f1occ | P3 | PPPPP | PPPPP | 0 |
| f1occ | KP-a | ..... | ..... | 0 |
| f1occ | LA | ..... | ..... | 0 |

- I4 value-harness identity (_gc4 = 0.961085 x _exp, no draw): every run: held
- I2 machine CPU: DO-Regular (on its own branch)
- I2 f1occ seed 0: rank-split extras moved (printed, not gated): ES1_by_third (max rel 2.63e-02), ES1_gap_thirds (max rel 7.02e-02)
- I2 f1occ seed 0 re-run on a rented machine (ov1rep): 450 stored keys, 15 differ (IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive, IAFM_sd_theta_i, IAFM_sd_delta_i, IAFM_sd_fitted_intercepts, IAFM_d0_theta); largest relative difference on a gated statistic 3.60e-02 (IAFM_sd_delta_i)
- I2 f1occ seed 1: rank-split extras moved (printed, not gated): ES1_by_third (max rel 1.04e-02), ES1_gap_thirds (max rel 8.44e-03)
- I2 f1occ seed 1 re-run on a rented machine (ov1rep): 450 stored keys, 17 differ (IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive, IAFM_sd_theta_i, IAFM_sd_delta_i, IAFM_sd_fitted_intercepts, IAFM_d0_theta); largest relative difference on a gated statistic 2.18e-04 (IAFM_sd_delta_i)
- I2 base-f1 seed 0: rank-split extras moved (printed, not gated): ES1_by_third (max rel 2.40e-02), ES1_gap_thirds (max rel 1.15e-02)
- I2 base-f1 seed 0 re-run on a rented machine (ov1rep-base): 445 stored keys, 17 differ (IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive, IAFM_sd_theta_i, IAFM_sd_delta_i, IAFM_sd_fitted_intercepts, IAFM_d0_theta); largest relative difference on a gated statistic 2.46e-04 (IAFM_sd_delta_i)
- I2 base-f1 seed 1: rank-split extras moved (printed, not gated): ES1_by_third (max rel 6.35e-02), ES1_gap_thirds (max rel 2.80e-02)
- I2 base-f1 seed 1 re-run on a rented machine (ov1rep-base): 445 stored keys, 17 differ (IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive, IAFM_sd_theta_i, IAFM_sd_delta_i, IAFM_sd_fitted_intercepts, IAFM_d0_theta); largest relative difference on a gated statistic 6.24e-04 (IAFM_sd_delta_i)

## Standing scorer (harm, registry)

# overlay1 result

Carried (pooled harm reference harm-reference-ov1.json: base re-runs base-r5h 32–36, base-r6h 37–41, base-r7h 42–46, base-c1h 47–51, base-c2h 52–56, passes on >= 50% of 25 seeds; deciding harnesses): AT3, AT4, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P5, PH, PS4, S1, TF, TG, TK

Target registry (this change fitted nothing): counted none; reported, not counted: LF_rt (LF_rt: provisional mapping: estimand.population_age, estimand.reliability); IL1_d1 (IL1_d1: provisional mapping: estimand.reliability); live patterns whose deciding rows are all provisional (their harm still vetoes): AT1, AT3, B1, C4, G1, G3, H1, IL1, KP-b, KP-c, KP-g, LA, LB, LF, M4, N1, N2, NW-c, P1, P10, P13, P4, P5, PH, S1, T1, TG, TK, Z1.

## No-harm, registered list (decides)

| Pattern | Base passes | f1occ passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 4 | 4 |  |
| G3 | 4 | 5 |  | G3_value edge-sitting, shift toward edge -4.8 SD;
| IL3 | 5 | 5 |  |
| KP-b | 5 | 5 | **yes** |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 4 | 3 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 5 | 5 |  |
| NW-i | 5 | 5 |  | NWi_wicked edge-sitting, shift toward edge -0.1 SD;
| P1 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P5 | 4 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 5 | 5 |  | PH_style_intrusive_r edge-sitting, shift toward edge -0.4 SD;
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

graded scoring: harmed (vetoing) none; under the old rule none. Not counted (harm reported only): AT1 (fit-band), AT3 (fit-band), AT4 (fit-band), B1 (fit-band), D1 (report-only), G2 (report-only), G3 (report-only), G4 (report-only), H1 (report-only), IL1 (fit-band), KP-g (report-only), LA (fit-band), LC (report-only), LF (report-only), M4 (report-only), N2 (report-only), NW-a (fit-band), P1 (fit-band), P10 (report-only), P4 (fit-band), P7 (report-only), P8 (acceptance-reduced), RF1 (fit-band), TF (report-only), TG (report-only), TK (report-only), Z3 (fit-band).
- counterfactual (not counted; provisional mapping: estimand.population_age, estimand.reliability): LF_rt LF_rt: f1occ [sealed] (5/5 in band -inf–[sealed]); null [sealed] (null passes: paired shift up on 5/5): **pass**
- counterfactual (not counted; provisional mapping: estimand.reliability): IL1_d1 IL1_d1: f1occ [sealed] (5/5 in band [sealed]–inf); null [sealed] (null passes: paired shift up on 4/5): **pass**

GO margin (every counted row's pooled mean >= 1 between-seed SD inside its band): no row at the edge.

Harmed (registered / pre-review): none / none.
**Verdict: OVERLAY 1: no vetoing harm.**

## The overlay's keys on the simulator (registration s4b)

**headline (graded real tests among the overlay's keys):** none counted; LF_rt: provisional mapping: estimand.population_age, estimand.reliability; IL1_d1: provisional mapping: estimand.reliability; LC_rho: graded report-only in targets.yaml, and its deciding key LC_rho_cr_mid has no registry entry.

**Pre-headline (STAGED-CHECK's 'counts at registration: yes'; rule band, 4 of 5 and the pooled mean; printed, decides nothing under):**

| key | read on | band | arm | per seed | in band | pooled | pass |
|---|---|---|---|---|---|---|---|
| LC_rho | LC_rho_cr_mid | [0, inf] | f1occ | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.079 | pass |
| LC_rho | LC_rho_cr_mid | [0, inf] | base-f1 | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.109 | pass |
| LF_rt | LF_rt | [-inf, 0] | f1occ | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| LF_rt | LF_rt | [-inf, 0] | base-f1 | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [0, inf] | f1occ | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | f1occ | | 5/5 | +0.398 | (beside) |
| IL1_d1 | IL1_d1 | [0, inf] | base-f1 | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | base-f1 | | 5/5 | +0.299 | (beside) |

The base re-run is no null world for these clauses (it carries the same memory, latency and item-level mechanisms), so the pre-line reads each arm on its band; it is not a null-first test.

**Fit bands (source-description, tuned use only: printed, never decide, PLAYBOOK 4.4):**

- P8_pre_gain (read on P8_pre_gain) f1occ: pooled [sealed] in [[sealed], [sealed]]: out (0/5 seeds)
- P8_pre_gain (read on P8_pre_gain) base-f1: pooled [sealed] in [[sealed], [sealed]]: out (0/5 seeds)
- Z3_increase (read on Z3_increase) f1occ: pooled [sealed] in [[sealed], [sealed]]: in (5/5 seeds)
- Z3_increase (read on Z3_increase) base-f1: pooled [sealed] in [[sealed], [sealed]]: in (3/5 seeds)
- V8E_r_value_pre (read on V8E_r_value_pre_gc4) f1occ: pooled +0.286 in [0.168, 0.271]: out (1/5 seeds); off the overlay it read V8E_r_value_pre against [0.12, 0.3]: +0.303
- V8E_ach_to_value (read on V8E_ach_to_value) f1occ: pooled +0.081 in [0.035, 0.094]: in (3/5 seeds); off the overlay it read V8E_ach_to_value against [0.09, 0.14]: +0.081

**Report-only (printed, never decide):**

- AT3_quit f1occ: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT3_quit base-f1: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT5_d f1occ: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT5_d base-f1: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- G4_map f1occ: pooled [sealed]
- G4_map base-f1: pooled [sealed]
- KPa_intuitive f1occ: pooled [sealed]
- KPa_intuitive base-f1: pooled [sealed]
- LA_r f1occ: pooled [sealed]
- LA_r base-f1: pooled [sealed]
- P3_d10 f1occ: pooled [sealed]
- P3_d10 base-f1: pooled [sealed]

**STAGED OVERLAY 1 (rig 3b; estimand-audit, value-harness): NOT APPLIED: integrity BROKEN; vetoing harm none; counted real tests under 0 of the overlay's keys; pre-held-out 3/3 pass on the candidate (LC_rho, LF_rt, IL1_d1; not counted); fit bands 2/4 in band on the candidate (not counted); report-only 6 printed.**
**GO pass: NO-GO** (score.run go: GO)
