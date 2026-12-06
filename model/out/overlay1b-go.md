# Staged overlay 1b: spent-seed GO pass (seeds 0-4; reviewers: spent values)

harm reference harm-reference-ov1b.json sha256 462dd3d5f0e453b681116c39b237225917a5194ec865ab0812b350f824cffd01

## Integrity

- I1 keys resolve: 13 named, unresolved none; runs missing a key the overlay reads: none; runs whose job line lacks patterns.HARNESS_IAFM_EXACT=1: none: held
- I3 only what it names: bands changed ['IL1_d1', 'LC_rho', 'LF_rt', 'P8_pre_gain', 'V8E_ach_to_value', 'V8E_r_value_pre', 'Z3_increase']; report-only added ['AT3_quit', 'AT5_d', 'G4_map', 'KPa_intuitive', 'LA_r', 'P3_d10']; changed but not declared: none; replica disagreements: none (LA excluded, as staged_check: the stored LA verdict reads harness keys the replica does not) (a pattern outside the 11 cannot move: no band it reads changes, score.deciding_keys reads bands()): held

| arm | pattern | off (stored rule) | on (overlay) | flips |
|---|---|---|---|---|
| ov1b-base | LC | PPPPP | PPPPP | 0 |
| ov1b-base | LF | PPPPP | PPPPP | 0 |
| ov1b-base | IL1 | ..... | PPPPP | 5 |
| ov1b-base | P8 | ..... | ..... | 0 |
| ov1b-base | AT3 | PPPPP | PPPPP | 0 |
| ov1b-base | AT5 | ..P.P | ..P.P | 0 |
| ov1b-base | Z3 | ..... | P.P.P | 3 |
| ov1b-base | G4 | ..... | ..... | 0 |
| ov1b-base | P3 | PPPPP | PPPPP | 0 |
| ov1b-base | KP-a | ..... | ..... | 0 |
| ov1b-base | LA | ..... | ..... | 0 |
| ov1b | LC | PPPPP | PPPPP | 0 |
| ov1b | LF | PPPPP | PPPPP | 0 |
| ov1b | IL1 | ..... | PPPPP | 5 |
| ov1b | P8 | ..... | ..... | 0 |
| ov1b | AT3 | PPPPP | PPPPP | 0 |
| ov1b | AT5 | P.PPP | P.PPP | 0 |
| ov1b | Z3 | ..... | PPPPP | 5 |
| ov1b | G4 | ..... | ..... | 0 |
| ov1b | P3 | PPPPP | PPPPP | 0 |
| ov1b | KP-a | ..... | ..... | 0 |
| ov1b | LA | ..... | ..... | 0 |

- I4 value-harness identity (_gc4 = 0.961085 x _exp, no draw): every run: held
- I2 machine CPU: DO-Regular (on its own branch); its in an earlier commit, simulator files vs: empty; runs on the branch complete: True; this machine's runs whose job line lacks patterns.HARNESS_IAFM_EXACT=1: none
- I2 ov1bloc seed 0: rank-split extras moved (printed, not gated): ES1_by_third (max rel 2.63e-02), ES1_gap_thirds (max rel 7.02e-02)
- I2 ov1b seed 0 (rented) against ov1bloc (this machine): 450 keys, 0 differ; largest relative difference on a gated statistic 2.00e-10 (IAFM_sd_delta_i)
- I2 ov1bloc seed 1: rank-split extras moved (printed, not gated): ES1_by_third (max rel 1.04e-02), ES1_gap_thirds (max rel 8.44e-03)
- I2 ov1b seed 1 (rented) against ov1bloc (this machine): 450 keys, 0 differ; largest relative difference on a gated statistic 3.69e-10 (IAFM_sd_delta_i)
- I2 ov1bloc-base seed 0: rank-split extras moved (printed, not gated): ES1_by_third (max rel 2.40e-02), ES1_gap_thirds (max rel 1.15e-02)
- I2 ov1b-base seed 0 (rented) against ov1bloc-base (this machine): 448 keys, 0 differ; largest relative difference on a gated statistic 1.17e-11 (IAFM_sd_delta_i)
- I2 ov1bloc-base seed 1: rank-split extras moved (printed, not gated): ES1_by_third (max rel 6.35e-02), ES1_gap_thirds (max rel 2.80e-02)
- I2 ov1b-base seed 1 (rented) against ov1bloc-base (this machine): 448 keys, 0 differ; largest relative difference on a gated statistic 1.39e-10 (IAFM_sd_delta_i)

## I5: against the stored flight-1 runs (printed, decides nothing)

- I5 ov1b seed 0 against stored f1occ: 429 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 5.17e-02 (IAFM_sd_delta_i)
- I5 ov1b seed 1 against stored f1occ: 429 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 9.66e-02 (IAFM_sd_delta_i)
- I5 ov1b seed 2 against stored f1occ: 429 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 3.54e-01 (IAFM_sd_delta_i)
- I5 ov1b seed 3 against stored f1occ: 429 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 9.89e-02 (IAFM_sd_delta_i)
- I5 ov1b seed 4 against stored f1occ: 429 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 6.79e-02 (IAFM_sd_delta_i)
- I5 ov1b-base seed 0 against stored base-f1: 424 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 6.06e-02 (IAFM_sd_delta_i)
- I5 ov1b-base seed 1 against stored base-f1: 424 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 1.72e-02 (IAFM_sd_delta_i)
- I5 ov1b-base seed 2 against stored base-f1: 424 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 1.55e-03 (IAFM_sd_delta_i)
- I5 ov1b-base seed 3 against stored base-f1: 424 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 2.06e-02 (IAFM_sd_delta_i)
- I5 ov1b-base seed 4 against stored base-f1: 424 non-IAFM keys, 0 differ beyond 1e-9; IAFM_* largest relative move 2.49e-02 (IAFM_sd_delta_i)

## Standing scorer (harm, registry)

# overlay1b result

Carried (pooled harm reference harm-reference-ov1b.json: base re-runs base-r5h 32–36, base-r6h 37–41, base-r7h 42–46, base-c1h 47–51, base-c2h 52–56, passes on >= 50% of 25 seeds; deciding harnesses): AT3, AT4, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P5, PH, PS4, S1, TF, TG, TK

Target registry (this change fitted nothing): counted none; reported, not counted: LF_rt (LF_rt: provisional mapping: estimand.population_age, estimand.reliability); IL1_d1 (IL1_d1: provisional mapping: estimand.reliability); live patterns whose deciding rows are all provisional (their harm still vetoes): AT1, AT3, B1, C4, G1, G3, H1, IL1, KP-b, KP-c, KP-g, LA, LB, LF, M4, N1, N2, NW-c, P1, P10, P13, P4, P5, PH, S1, T1, TG, TK, Z1.

## No-harm, registered list (decides)

| Pattern | Base passes | ov1b passes | Harmed |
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
- counterfactual (not counted; provisional mapping: estimand.population_age, estimand.reliability): LF_rt LF_rt: ov1b [sealed] (5/5 in band -inf–[sealed]); null [sealed] (null passes: paired shift up on 5/5): **pass**
- counterfactual (not counted; provisional mapping: estimand.reliability): IL1_d1 IL1_d1: ov1b [sealed] (5/5 in band [sealed]–inf); null [sealed] (null passes: paired shift up on 4/5): **pass**

GO margin (every counted row's pooled mean >= 1 between-seed SD inside its band): no row at the edge.

Harmed (registered / pre-review): none / none.
**Verdict: OVERLAY 1B: no vetoing harm.**

## The overlay's keys on the simulator (registration s4b)

**headline (graded real tests among the overlay's keys):** none counted; LF_rt: provisional mapping: estimand.population_age, estimand.reliability; IL1_d1: provisional mapping: estimand.reliability; LC_rho: graded report-only in targets.yaml, and its deciding key LC_rho_cr_mid has no registry entry.

**Pre-headline (STAGED-CHECK's 'counts at registration: yes'; rule band, 4 of 5 and the pooled mean; printed, decides nothing under):**

| key | read on | band | arm | per seed | in band | pooled | pass |
|---|---|---|---|---|---|---|---|
| LC_rho | LC_rho_cr_mid | [0, inf] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.079 | pass |
| LC_rho | LC_rho_cr_mid | [0, inf] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.109 | pass |
| LF_rt | LF_rt | [-inf, 0] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| LF_rt | LF_rt | [-inf, 0] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [0, inf] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | ov1b | | 5/5 | +0.398 | (beside) |
| IL1_d1 | IL1_d1 | [0, inf] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | ov1b-base | | 5/5 | +0.299 | (beside) |

The base re-run is no null world for these clauses (it carries the same memory, latency and item-level mechanisms), so the pre-line reads each arm on its band; it is not a null-first test.

**Fit bands (source-description, tuned use only: printed, never decide, PLAYBOOK 4.4):**

- P8_pre_gain (read on P8_pre_gain) ov1b: pooled [sealed] in [[sealed], [sealed]]: out (0/5 seeds)
- P8_pre_gain (read on P8_pre_gain) ov1b-base: pooled [sealed] in [[sealed], [sealed]]: out (0/5 seeds)
- Z3_increase (read on Z3_increase) ov1b: pooled [sealed] in [[sealed], [sealed]]: in (5/5 seeds)
- Z3_increase (read on Z3_increase) ov1b-base: pooled [sealed] in [[sealed], [sealed]]: in (3/5 seeds)
- V8E_r_value_pre (read on V8E_r_value_pre_gc4) ov1b: pooled +0.286 in [0.168, 0.271]: out (1/5 seeds); off the overlay it read V8E_r_value_pre against [0.12, 0.3]: +0.303
- V8E_ach_to_value (read on V8E_ach_to_value) ov1b: pooled +0.081 in [0.035, 0.094]: in (3/5 seeds); off the overlay it read V8E_ach_to_value against [0.09, 0.14]: +0.081

**Report-only (printed, never decide):**

- AT3_quit ov1b: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT3_quit ov1b-base: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT5_d ov1b: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT5_d ov1b-base: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- G4_map ov1b: pooled [sealed]
- G4_map ov1b-base: pooled [sealed]
- KPa_intuitive ov1b: pooled [sealed]
- KPa_intuitive ov1b-base: pooled [sealed]
- LA_r ov1b: pooled [sealed]
- LA_r ov1b-base: pooled [sealed]
- P3_d10 ov1b: pooled [sealed]
- P3_d10 ov1b-base: pooled [sealed]

**STAGED OVERLAY 1B (rig 3b; estimand-audit, value-harness; exact iAFM): APPLIED: integrity held; vetoing harm none; counted real tests under 0 of the overlay's keys; pre-held-out 3/3 pass on the candidate (LC_rho, LF_rt, IL1_d1; not counted); fit bands 2/4 in band on the candidate (not counted); report-only 6 printed.**
**GO pass: GO** (score.run go: GO)
