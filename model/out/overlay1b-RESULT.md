# Staged overlay 1b: counted result (seeds 72-76)

harm reference harm-reference-ov1b.json sha256 462dd3d5f0e453b681116c39b237225917a5194ec865ab0812b350f824cffd01

## Provenance of the counted runs (review condition 4)

targets.py / targets.yaml sha256 at scoring: bbc617e29e2d26a4f9dcae57b51387879e0f33629609a9abe2ea4bfb1de7b2c3 / fc84905df5d2bba682f7b3aef80526ecc26c3bd2944c06524748a30d4e15b0fe (equal to the review's)

- the first counted machine's branch: in an earlier commit, CPU DO-Regular, simulator files vs an earlier commit: empty; runs patterns-v7k-ee-ov1b-seed72.json, patterns-v7k-ee-ov1b-seed73.json, patterns-v7k-ee-ov1b-seed74.json, patterns-v7k-ee-ov1b-seed75.json, patterns-v7k-ee-ov1b-seed76.json
- the second counted machine's branch: in an earlier commit, CPU DO-Regular, simulator files vs an earlier commit: empty; runs patterns-v7k-ee-ov1b-base-seed72.json, patterns-v7k-ee-ov1b-base-seed73.json, patterns-v7k-ee-ov1b-base-seed74.json, patterns-v7k-ee-ov1b-base-seed75.json, patterns-v7k-ee-ov1b-base-seed76.json

## Integrity

- I1 keys resolve: 13 named, unresolved none; runs missing a key the overlay reads: none; runs whose job line lacks patterns.HARNESS_IAFM_EXACT=1: none: held
- I3 only what it names: bands changed ['IL1_d1', 'LC_rho', 'LF_rt', 'P8_pre_gain', 'V8E_ach_to_value', 'V8E_r_value_pre', 'Z3_increase']; report-only added ['AT3_quit', 'AT5_d', 'G4_map', 'KPa_intuitive', 'LA_r', 'P3_d10']; changed but not declared: none; replica disagreements: none (LA excluded, as staged_check: the stored LA verdict reads harness keys the replica does not) (a pattern outside the 11 cannot move: no band it reads changes, score.deciding_keys reads bands()): held

| arm | pattern | off (stored rule) | on (overlay) | flips |
|---|---|---|---|---|
| ov1b-base | LC | .P.PP | PPPPP | 2 |
| ov1b-base | LF | PPPPP | PPPPP | 0 |
| ov1b-base | IL1 | ..P.. | PPPPP | 4 |
| ov1b-base | P8 | ..... | ..... | 0 |
| ov1b-base | AT3 | PPPPP | PPPPP | 0 |
| ov1b-base | AT5 | PP.PP | PP.PP | 0 |
| ov1b-base | Z3 | ..... | .P..P | 2 |
| ov1b-base | G4 | P..PP | P..PP | 0 |
| ov1b-base | P3 | PPPPP | PPPPP | 0 |
| ov1b-base | KP-a | ..... | ..... | 0 |
| ov1b-base | LA | ..... | ..... | 0 |
| ov1b | LC | PP.PP | PPPPP | 1 |
| ov1b | LF | PPPPP | PPPPP | 0 |
| ov1b | IL1 | ..... | PPPPP | 5 |
| ov1b | P8 | ..... | ..... | 0 |
| ov1b | AT3 | PPPPP | PPPPP | 0 |
| ov1b | AT5 | PP.P. | PP.P. | 0 |
| ov1b | Z3 | .P... | PPPPP | 4 |
| ov1b | G4 | ..... | ..... | 0 |
| ov1b | P3 | PPPPP | PPPPP | 0 |
| ov1b | KP-a | ..... | ..... | 0 |
| ov1b | LA | ..... | ..... | 0 |

- I4 value-harness identity (_gc4 = 0.961085 x _exp, no draw): every run: held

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
| G3 | 3 | 5 |  | G3_value edge-sitting, shift toward edge -4.4 SD;
| IL3 | 3 | 5 |  |
| KP-b | 5 | 3 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 2 | 3 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 5 | 5 |  |
| NW-i | 2 | 4 |  | NWi_wicked edge-sitting, shift toward edge +0.3 SD;
| P1 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P5 | 2 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 5 | 5 |  | PH_style_intrusive_r edge-sitting, shift toward edge -1.9 SD;
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

graded scoring: harmed (vetoing) none; under the old rule none. Not counted (harm reported only): AT1 (fit-band), AT3 (fit-band), AT4 (fit-band), B1 (fit-band), D1 (report-only), G2 (report-only), G3 (report-only), G4 (report-only), H1 (report-only), IL1 (fit-band), KP-g (report-only), LA (fit-band), LC (report-only), LF (report-only), M4 (report-only), N2 (report-only), NW-a (fit-band), P1 (fit-band), P10 (report-only), P4 (fit-band), P7 (report-only), P8 (acceptance-reduced), RF1 (fit-band), TF (report-only), TG (report-only), TK (report-only), Z3 (fit-band).
- counterfactual (not counted; provisional mapping: estimand.population_age, estimand.reliability): LF_rt LF_rt: ov1b [sealed] (5/5 in band -inf–[sealed]); null [sealed] (null passes: paired shift up on 5/5): **pass**
- counterfactual (not counted; provisional mapping: estimand.reliability): IL1_d1 IL1_d1: ov1b [sealed] (5/5 in band [sealed]–inf); null [sealed] (null passes: paired shift up on 5/5): **pass**

GO margin (every counted row's pooled mean >= 1 between-seed SD inside its band): no row at the edge.

Harmed (registered / pre-review): none / none.
**Verdict: OVERLAY 1B: no vetoing harm.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 72–76. Gated rule: harmed if, on any statistic its pass rule reads (bands, orderings and thresholds), the paired shift toward a finite band edge exceeds 1.5 SDs (max of the pooled reference base SD and the paired-difference SD) and the arm's pooled mean ends within 1 reference SD of that edge or past it (a statistic with reference SD 0: the arm's pooled mean past the edge); a pattern with no gate statistic (P11) is harmed by count (base > 2 and arm <= 2 of 5). Carried and edge-sitting (base) from the pooled reference. Shift: the largest shift toward any edge.

| Pattern | Base | Edge-sitting (base) | ov1b | ov1b shift (SD) | ov1b verdict |
|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok |
| B2r | 5/5 | — | 5/5 | B2r_peer +0.6 | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +9.2 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +5.0 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | EE3_popular-EE3_other -2.6 | ok |
| G2 | 4/5 | — | 4/5 | G2_share +9.1 (large move: reviewer looks; report only) | ok |
| G3 | 3/5 | G3_value@-0.35 | 5/5 | G3_value -4.4 (edge) | ok |
| IL3 | 3/5 | — | 5/5 | IL3_high-IL3_low -0.5 | ok |
| KP-b | 5/5 | — | 3/5 | KPbT_strong +2.6 | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low -0.1 | ok |
| N2 | 2/5 | N2_bottom@[sealed] | 3/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 5/5 | — | 5/5 | NWh_wicked_late +0.2 | ok |
| NW-i | 2/5 | NWi_wicked@1 | 4/5 | NWi_wicked +0.3 (edge) | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss +4.1 | ok |
| P5 | 2/5 | P5_rich_pt@[sealed] | 5/5 | P5_rich_pt [sealed] (edge) | ok |
| PH | 5/5 | PH_style_intrusive_r@0 | 5/5 | PH_style_intrusive_r -1.9 (edge) | ok |
| PS4 | 5/5 | — | 5/5 | PS4_other-PS4_helpless -0.8 | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters +1.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap-TK_other [sealed] | ok |

Near-null zero arms (PROCESS §10): none; compared by verdict.

Report-only (pooled means; not counted):

| Statistic | ov1b-base | ov1b |
|---|---|---|
| LC_rho_cr_mid | +0.181 | +0.143 |
| LF_rt | [sealed] | [sealed] |
| IL1_d1 | [sealed] | [sealed] |
| IL1_d30 | +0.348 | +0.459 |
| P8_pre_gain | [sealed] | [sealed] |
| Z3_increase | [sealed] | [sealed] |
| V8E_r_value_pre_gc4 | +0.686 | +0.288 |
| V8E_r_value_pre_exp | +0.714 | +0.299 |
| V8E_ach_to_value | +0.101 | +0.103 |
| AT3_quit | [sealed] | [sealed] |
| AT5_d | [sealed] | [sealed] |
| G4_map | [sealed] | [sealed] |
| KPa_intuitive | [sealed] | [sealed] |
| LA_r | [sealed] | [sealed] |
| P3_d10 | [sealed] | [sealed] |

## The overlay's keys on the simulator (registration s4b)

**headline (graded real tests among the overlay's keys):** none counted; LF_rt: provisional mapping: estimand.population_age, estimand.reliability; IL1_d1: provisional mapping: estimand.reliability; LC_rho: graded report-only in targets.yaml, and its deciding key LC_rho_cr_mid has no registry entry.

**Pre-headline (STAGED-CHECK's 'counts at registration: yes'; rule band, 4 of 5 and the pooled mean; printed, decides nothing under):**

| key | read on | band | arm | per seed | in band | pooled | pass |
|---|---|---|---|---|---|---|---|
| LC_rho | LC_rho_cr_mid | [0, inf] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.143 | pass |
| LC_rho | LC_rho_cr_mid | [0, inf] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | +0.181 | pass |
| LF_rt | LF_rt | [-inf, 0] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| LF_rt | LF_rt | [-inf, 0] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [0, inf] | ov1b | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | ov1b | | 5/5 | +0.481 | (beside) |
| IL1_d1 | IL1_d1 | [0, inf] | ov1b-base | [sealed] [sealed] [sealed] [sealed] [sealed] | 5/5 | [sealed] | pass |
| IL1_d1 | IL1_d1 | [[sealed], [sealed]] (re-derived band (flight 1 applied it; not this overlay)) | ov1b-base | | 5/5 | +0.359 | (beside) |

The base re-run is no null world for these clauses (it carries the same memory, latency and item-level mechanisms), so the pre-line reads each arm on its band; it is not a null-first test.

**Fit bands (source-description, tuned use only: printed, never decide, PLAYBOOK 4.4):**

- P8_pre_gain (read on P8_pre_gain) ov1b: pooled [sealed] in [[sealed], [sealed]]: out (2/5 seeds)
- P8_pre_gain (read on P8_pre_gain) ov1b-base: pooled [sealed] in [[sealed], [sealed]]: out (0/5 seeds)
- Z3_increase (read on Z3_increase) ov1b: pooled [sealed] in [[sealed], [sealed]]: in (5/5 seeds)
- Z3_increase (read on Z3_increase) ov1b-base: pooled [sealed] in [[sealed], [sealed]]: in (2/5 seeds)
- V8E_r_value_pre (read on V8E_r_value_pre_gc4) ov1b: pooled +0.288 in [0.168, 0.271]: out (2/5 seeds); off the overlay it read V8E_r_value_pre against [0.12, 0.3]: +0.292
- V8E_ach_to_value (read on V8E_ach_to_value) ov1b: pooled +0.103 in [0.035, 0.094]: out (1/5 seeds); off the overlay it read V8E_ach_to_value against [0.09, 0.14]: +0.103

**Report-only (printed, never decide):**

- AT3_quit ov1b: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT3_quit ov1b-base: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: out
- AT5_d ov1b: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: in
- AT5_d ov1b-base: pooled [sealed]; counterfactual on its staged gate [[sealed], [sealed]] once the harness is built: in
- G4_map ov1b: pooled [sealed]
- G4_map ov1b-base: pooled [sealed]
- KPa_intuitive ov1b: pooled [sealed]
- KPa_intuitive ov1b-base: pooled [sealed]
- LA_r ov1b: pooled [sealed]
- LA_r ov1b-base: pooled [sealed]
- P3_d10 ov1b: pooled [sealed]
- P3_d10 ov1b-base: pooled [sealed]

**STAGED OVERLAY 1B (rig 3b; estimand-audit, value-harness; exact iAFM): APPLIED: integrity held; vetoing harm none; counted real tests under 0 of the overlay's keys; pre-held-out 3/3 pass on the candidate (LC_rho, LF_rt, IL1_d1; not counted); fit bands 1/4 in band on the candidate (not counted); report-only 6 printed.**

## How to read this result (review condition 6)

- (a) The pre-held-out clause is not counted under: it is printed, and decides nothing.
- (b) The harm check is f1occ against base-f1 (here ov1b against ov1b-base). None of the 11 patterns the overlay touches can veto, so the overlay can neither cause nor hide a vetoing harm; a veto would be a flight-1 finding (re-open), not a defect of the overlay.
- (c) APPLIED certifies that the overlay was implemented as registered (I1, I3, I4), not that the corrections are true or that the model passes anything.
- (d) The base also passes the sign bands: they do not tell the candidate from the base.
- (e) The IL1 and Z3 flips are changes to the rules and bands, not to the model. On 72-76 IL1's off column is the stored full rule, so an IL1 flip mixes clause change with this overlay's band change.
- (f) IL1_d1's band in force after APPLIED: (0, inf) (STAGED_MAPPING_1), beside flight 1's re-derived [0.07, 0.77], which stays the band of flight 1's statement.
- (g) Seeds 62-66 (flight 1) and 72-76 are two batches on one model, not independent confirmations. That the exact iAFM fit changes no learner was shown on spent seeds 0-4 by I5 (0 non-IAFM differences against the stored flight-1 runs), not on 72-76; none of the overlay's keys is an IAFM key.
- (h) The entry credits only the criteria this overlay moves (the two items' STAGED -> APPLIED), not f1occ's no-harm again.
- Overlay 1b review condition 4 (wording only, added at write-up): this file and its .json are the only source of the counted verdict; the APPLIED string in out/overlay1b-go.* is the spent-seed rehearsal's and is never quoted as the verdict.
- Overlay 1b review condition 3: corrects; every stored flight-1 IAFM_* value (counted 62-66 included) comes from an unconverged fit, its between-learner SDs are not to be quoted, and no C1/C2 verdict changes (no verdict, target or band reads IAFM_sd_*).
