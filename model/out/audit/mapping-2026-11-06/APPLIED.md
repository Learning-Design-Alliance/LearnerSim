# Mapping fill applied to targets.yaml, 2026-11-06

Applied by claude/unspecified (apply agent), from `batch1-verified.yaml` ... `batch8-verified.yaml` in this folder, onto targets.yaml on a working branch as of this commit. Only values the verifier marked `confirmed` or `corrected` were written (a corrected value in its corrected form); no `rejected` value was written. `python3 target_registry.py --check` passes (142 entries, 0 problems).

**Result:** 60 targets touched; provisional 123 -> 99. 24 targets are no longer provisional; held-out targets with a complete mapping 17 -> 21 (G4_map, IL1_d1, KPg_gap, TK_trap).

## How the values were written

- Each written field has an entry in the target's new `mapping_locators` list: field, locator, read_level, verifier status and the verified batch file. A corrected locator (`corrected_locator` / `correct_locator`) replaces the proposed one.
- **A value saying the source is silent stays open.** A value beginning "not reported in source", "not established" or "UNRESOLVED" was written as `unspecified: <the verified text>`, the registry's existing convention (`_unset` reads it as unspecified). Under a field the source does not state counts only through a PROCESS 24 assumption, so writing these as plain values would have marked mappings complete that are not. The same applies to the source side of mismatch rows.
- `source.read_level` must be one of FULL / ABSTRACT / SECONDARY / NONE. Where the verified value named several sources, the first-named (primary) source's level is the field and the full statement is in `source.read_level_note` (as AT5_d and IL1_d1 already do).
- Mismatch rows: `handling` must be `declared` or `conversion`. "declared mismatch: <reason>" became `handling: declared` with the reason in `handling_note`; "conversion: <how>" became `handling: conversion` with `conversion`; "conversion available ... not applied in the code" and "no conversion needed" became `declared` with the text in `handling_note`. Rows whose handling was "matches" / "none needed" (the field was compared and does not differ) were left out of the list, since the list holds mismatches only. Rows the verifier called "not established" (a part of the source not read) are kept with `source: unspecified: ...`, so the comparison stays incomplete. Each row carries `verified`.
- Three corrections were stated as edits to the proposal and were composed by hand: TK_trap `estimand.controls` (proposal plus the omitted interaction reading/maths x SMK&KOSM by item), P13_summer_loss mismatches (instrument and population_age source sides replaced), V8E_stab_value mismatches (timing_lag row rewritten: Paschke W1-W4 and W4-W7 are 12-month lags).
- Fields already filled that a verified value replaced: TK_trap: estimand.population_age, timing_lag, unit, contrast (abstract-level values replaced by the full-text corrections the verifier confirmed); BF1_context: estimand.instrument (catalogue code); H1_bottom: estimand.population_age (corrected by the verifier); RE1: estimand.population_age; RE4_r: estimand.population_age, estimand.instrument; S1_harvesters: estimand.population_age; V8E2_r_sc_pre: estimand.instrument; V8E4_PF2_value_direct: estimand.instrument; V8E5_effort_on_value_given_sc: estimand.instrument, estimand.population_age; V8E6_VS6_within_ar: estimand.population_age, estimand.instrument. `source.read_level` of TK_trap, N2_bottom and P4_expert was not raised to FULL (the verifiers note the full texts were read, but no read_level value was proposed and verified).

## Per target

| key | batch | fields filled | still missing | provisional before | after |
|---|---|---|---|---|---|
| AT1_d | 1 | estimand.reliability, estimand.timing_lag, estimand.controls, estimand.observed_or_latent, harness.mismatches[4].source | estimand.reliability, estimand.timing_lag, estimand.controls, estimand.observed_or_latent, harness.mismatches[4].source | true | true |
| AT3_beta | 1 | estimand.timing_lag | estimand.timing_lag | true | true |
| AT3_quit | 1 | estimand.timing_lag, harness.mismatches[3].source | estimand.timing_lag, harness.mismatches[3].source | true | true |
| AT5_d | 1 | estimand.reliability | estimand.reliability | true | true |
| B1_test | 1 | estimand.reliability | estimand.reliability | true | true |
| G3_pap | 1 | estimand.reliability, estimand.timing_lag | estimand.reliability | true | true |
| G4_map | 1 | estimand.timing_lag | none | true | false |
| G4_skip | 1 | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[2].source | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[2].source | true | true |
| H1_bottom_1101b | 2 | estimand.reliability | estimand.reliability | true | true |
| H1_top_1101b | 2 | estimand.reliability | estimand.reliability | true | true |
| IL1_d1 | 2 | estimand.reliability | none | true | false |
| KPa_intuitive | 2 | estimand.reliability | estimand.reliability | true | true |
| KPg_gap | 2 | estimand.unit, estimand.reliability, estimand.controls, estimand.estimator | none | true | false |
| LA_diff | 2 | estimand.reliability | estimand.reliability | true | true |
| M4_density | 3 | estimand.reliability | estimand.reliability | true | true |
| N2_bottom | 3 | estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator | estimand.reliability | true | true |
| P10_spurt | 3 | estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator | estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator | true | true |
| P10_var_ratio | 3 | estimand.unit, estimand.reliability, estimand.controls, estimand.estimator | estimand.unit, estimand.reliability, estimand.controls, estimand.estimator | true | true |
| P1_gain_1101b | 3 | estimand.reliability | estimand.reliability | true | true |
| P1_share_1101b | 3 | estimand.reliability | estimand.reliability | true | true |
| P3_d10 | 3 | estimand.reliability, estimand.timing_lag | estimand.reliability | true | true |
| P4_expert | 3 | estimand.reliability, estimand.timing_lag | estimand.reliability, estimand.timing_lag | true | true |
| BF1_context | 4 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, estimand.instrument, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[4].source, harness.mismatches[6].source | true | true |
| BF2_ratio | 4 | estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[2].source | true | true |
| DC1_near | 4 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| DC2_far | 4 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator, estimand.observed_or_latent, estimand.contrast, harness.statistic, harness.mismatches | none | true | false |
| DC2_gap | 4 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.observed_or_latent, estimand.contrast, estimand.estimator, harness.statistic, harness.mismatches | none | true | false |
| P4_novice | 4 | estimand.reliability, estimand.timing_lag, harness.mismatches (+1 rows) | estimand.reliability, estimand.timing_lag, harness.mismatches[3].source | true | true |
| TK_trap | 4 | estimand.reliability, estimand.controls, estimand.estimator, estimand.observed_or_latent, estimand.population_age, estimand.timing_lag, estimand.unit, estimand.contrast, harness.mismatches (+1 rows) | none | true | false |
| DC3_far_ratio | 5 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| DC3_near_ratio | 5 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| DC4_near_minus_far | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| DV1_r_maths_verbal | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag | true | true |
| G1R_map | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches | estimand.reliability, estimand.timing_lag | true | true |
| G1R_pap | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches | estimand.reliability, estimand.timing_lag | true | true |
| G1R_pav | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches | estimand.reliability, estimand.timing_lag | true | true |
| G2_share | 5 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| H1_bottom | 6 | source.locator, source.read_level, estimand.population_age, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| H1_top | 6 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| P13_summer_loss | 6 | estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | none | true | false |
| P2-SC | 6 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.mismatches | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[0].source | true | true |
| P2_self_concept | 6 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[0].source | true | true |
| RE1 | 6 | source.locator, source.read_level, estimand.population_age, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | none | true | false |
| RE2 | 6 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.mismatches, uncertainty.source_se | none | true | false |
| RE4_coef | 6 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | none | true | false |
| RE4_r | 7 | source.locator, source.read_level, estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| S1_harvesters | 7 | source.locator, source.read_level, estimand.unit, estimand.population_age, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| V8E2_r_sc_pre | 7 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | harness.mismatches[3].source | true | true |
| V8E4_PF2_value_direct | 7 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | harness.mismatches[4].source | true | true |
| V8E5_effort_on_value_given_sc | 7 | source.locator, source.read_level, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, estimand.population_age, harness.statistic, harness.mismatches | none | true | false |
| V8E6_VS6_within_ar | 7 | source.locator, source.read_level, estimand.unit, estimand.population_age, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| V8E_C2_class_support | 7 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, harness.statistic, harness.mismatches | estimand.unit, estimand.reliability, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.mismatches[3].source | true | true |
| V8E_ach_to_value | 7 | estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, harness.mismatches (+1 rows) | estimand.controls | true | true |
| V8E_r_P_value_within_a70 | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| V8E_r_effort_pre | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, harness.mismatches[1].source | true | true |
| V8E_r_value_beta | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| V8E_stab_value | 8 | estimand.reliability, estimand.controls, estimand.estimator, harness.mismatches | none | true | false |
| V8F_EY4_within_r | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| V8F_TE1_r_effort_score | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| V8F_TE3_effort_given_sc | 8 | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| LA_r | 2 | none (every proposed value rejected) | estimand.population_age, estimand.timing_lag, harness.mismatches[2].source | true | true |
| LF_rt | 2 | none (every proposed value rejected) | estimand.population_age, estimand.reliability | true | true |
| TG_routine | 4 | none (every proposed value rejected) | harness.mismatches[3].source | true | true |

## Written as unspecified (the source checked is silent, or the text was not reached)

- AT1_d: estimand.reliability, estimand.timing_lag, estimand.controls, estimand.observed_or_latent, harness.mismatches[4].source
- AT3_beta: estimand.timing_lag
- AT3_quit: estimand.timing_lag, harness.mismatches[3].source
- AT5_d: estimand.reliability
- B1_test: estimand.reliability
- G3_pap: estimand.reliability
- G4_skip: estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[2].source
- H1_bottom_1101b: estimand.reliability
- H1_top_1101b: estimand.reliability
- KPa_intuitive: estimand.reliability
- LA_diff: estimand.reliability
- M4_density: estimand.reliability
- N2_bottom: estimand.reliability
- P10_spurt: estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator
- P10_var_ratio: estimand.unit, estimand.reliability, estimand.controls, estimand.estimator
- P1_gain_1101b: estimand.reliability
- P1_share_1101b: estimand.reliability
- P3_d10: estimand.reliability
- P4_expert: estimand.reliability, estimand.timing_lag
- P4_novice: estimand.reliability, estimand.timing_lag, harness.mismatches row 'timing_lag' source
- BF1_context: estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches row 'observed_or_latent' source, harness.mismatches row 'timing_lag' source
- BF2_ratio: estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches row 'observed_or_latent' source
- DV1_r_maths_verbal: estimand.reliability, estimand.timing_lag
- G1R_map: estimand.reliability, estimand.timing_lag
- G1R_pap: estimand.reliability, estimand.timing_lag
- G1R_pav: estimand.reliability, estimand.timing_lag
- H1_bottom: estimand.reliability, uncertainty.source_se
- H1_top: estimand.reliability, uncertainty.source_se
- P2_self_concept: estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches row 'observed_or_latent' source
- P2-SC: estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches row 'observed_or_latent' source
- RE4_coef: uncertainty.source_se
- S1_harvesters: estimand.reliability
- V8E2_r_sc_pre: harness.mismatches row 'source coverage' source
- V8E4_PF2_value_direct: harness.mismatches row 'source coverage' source
- V8E_C2_class_support: estimand.unit, estimand.reliability, estimand.controls, harness.mismatches row 'source coverage' source
- V8E_ach_to_value: estimand.controls
- V8E_r_effort_pre: estimand.reliability, estimand.timing_lag, harness.mismatches row 'reliability' source

## Not written

- Rejected (stay missing): LA_r estimand.population_age; LA_r estimand.timing_lag; LA_r harness.mismatches[2].source; LF_rt estimand.population_age; LF_rt estimand.reliability; TG_routine harness.mismatches[3].source; V8E_C2_class_support estimand.estimator; V8E_C2_class_support estimand.observed_or_latent.
- Compared and matching, so not mismatch rows: DC3_far_ratio controls; DC3_near_ratio controls; DC4_near_minus_far timing_lag; DC4_near_minus_far controls; DV1_r_maths_verbal timing_lag; DV1_r_maths_verbal controls; G1R_map observed_or_latent; G1R_map controls; G1R_pap controls; G1R_pav controls; G2_share controls; V8E6_VS6_within_ar observed_or_latent.
- Notes, not mapping fields (left in the verified files): AT1_d still_open; AT1_d still_open_status; G4_skip still_open; G4_skip still_open_status; N2_bottom note; P1_share_1101b note; P3_d10 note; P4_expert note; P4_novice notes[0] (d [sealed] etc.); P4_novice notes[1] (harness d); TG_routine harness side; P2_self_concept still_open; P2-SC harness.statistic_check; P2-SC still_open; RE2 harness.statistic_check; V8E_C2_class_support estimand.population_age_note; V8E_ach_to_value harness_note; V8E_r_P_value_within_a70 population_note; V8E_r_effort_pre population_note; V8E_stab_value locator_check; V8F_TE1_r_effort_score population_note; V8F_TE3_effort_given_sc population_note.

## Articles the open fields need (from the verified `still_open` fields)

- AT1_d: Mezulis, Abramson, Hyde & Hankin (2004), Psychol Bull 130(5) 711-747, doi:10.1037/0033-2909.130.5.711.
- G4_skip: Schwinger, Wirthwein, Lemmer & Steinmayr (2014), J Educ Psychol 106(3) 744-761, doi:10.1037/a0035832.
- P2_self_concept, P2-SC: Moller, Pohlmann, Koller & Marsh (2009), Review of Educational Research 79(3), 1129-1167, doi:10.3102/0034654309337522.
- TG_routine: Schwartz, Chase, Oppezzo & Chin (2011), JEP 103(4), 759-775 (Method of Experiments 1 and 2). Commit records it as received; batch 4 could not read it, so this field is the next to fill from it.
- Others are listed per field in the verified files (LA_r, LF_rt, V8E_C2_class_support, KPa_intuitive and the abstract-only sources above).
