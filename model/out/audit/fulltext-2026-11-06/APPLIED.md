# Full-text pass of 2026-11-06 applied to targets.yaml

Applied by `traces/fulltext_apply_1106.py --apply` (claude/unspecified, apply agent), from the files in this folder, onto targets.yaml on a working branch as of this commit. `python3 target_registry.py --check` passes. Rules: PLAYBOOK §4.1 and §4.4, (`target_grades.reconcile`), and the mapping convention of `out/audit/mapping-2026-11-06/APPLIED.md`. The decision that would ratify this is proposed, not logged (last section).

## 1. Grades

Two fresh blind grades per clause (`grades-b{1,2,3,4}-{A,B}.yaml`), graded from the clean excerpts (`blind_excerpts/2026-11-06c/`), PLAYBOOK §4.4 and the full papers. Every grade is blind: true, and both graders graded the same clause set on every key. 95 clauses on 48 targets.

### Agreement

- The two graders agree on **85 of 95 clauses (89%)**; contested vs hazy: hazy (never credit) 2, one step apart: the weaker 7, two steps apart, or contested vs firm/soft: contested 1.
- Pairs: soft/soft 42, firm/firm 22, hazy/hazy 20, soft/hazy 4, firm/soft 3, hazy/contested 2, contested/contested 1, soft/contested 1.
- Disagreements: DC1_near.size (A contested, B hazy -> hazy), DC1_near.no-effect (A hazy, B contested -> hazy), LB_ratio.dir (A soft, B firm -> soft), LD_low.no-effect (A soft, B hazy -> hazy), P2-SC.size (A firm, B soft -> soft), P2_achievement.size (A soft, B contested -> contested), P2_self_concept.size (A firm, B soft -> soft), PH_intrusive.dir (A soft, B hazy -> hazy), PH_supportive.dir (A soft, B hazy -> hazy), TG_ratio.size (A hazy, B soft -> hazy).

- By batch: b1 23/25, b2 21/23, b3 18/23, b4 23/24.

### Held as before

A clause either grader marked blind: false keeps its grade in force, with the new grades under `pending_fulltext`: none (every grade was blind: true). One clause is held for another reason:

- **SL1_err.dir**: in force hazy (report-only); the new pair (soft/soft) would reconcile to soft. Held because source.class is none (a modelling assumption): target_grades.check_entry refuses any role but report-only or carry-both there, and the reconciled soft grade gives fit-band. The full text (Corbett & Anderson 1995, CMU-CS-95-129) supports the direction, so whether SL1_err now has an external source is a decision to take before this grade can apply.

### Grade changes (against the grade in force)

39 of 94 applied clauses (41%) change grade: 36 stronger, 3 weaker. The grades in force are kept under `superseded` (reason "full-text pass 6 Nov"), with the prior reconciliation on the first record; nothing was deleted. A stronger grade records `upgraded_from` and `upgrade_source` (the full text both graders read; never a model pass).

| clause | registry role | in force | new pair | now | role before -> after |
|---|---|---|---|---|---|
| DC1_near.no-effect | tuned | contested | hazy/contested | **hazy** | carry-both -> report-only |
| G1R_map.dir | tuned | soft | firm/firm | **firm** | fit-band -> acceptance |
| G1R_pap.dir | tuned | soft | firm/firm | **firm** | fit-band -> acceptance |
| G1R_pav.dir | tuned | soft | firm/firm | **firm** | fit-band -> acceptance |
| G2_heavy.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| LB_ratio.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| LB_ratio_k.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| LD_low.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| M1_asymmetry.dir | diagnostic | hazy | firm/firm | **firm** | report-only -> acceptance |
| M1_asymmetry.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| M1_switch_rw.dir | diagnostic | hazy | firm/firm | **firm** | report-only -> acceptance |
| M1_switch_rw.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| M3_pairs.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| M3_right_hub.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| M3_wrong_hub.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| N1_high.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| N1_low.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| N1_low.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| N1_low.no-effect | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| N2_overall.dir | diagnostic | hazy | firm/firm | **firm** | report-only -> acceptance |
| N2_overall.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| P13_summer_loss.dir | tuned | soft | firm/firm | **firm** | fit-band -> acceptance |
| P13_summer_loss.size | tuned | hazy | soft/soft | **soft** | report-only -> fit-band |
| P2-SC.dir | tuned | soft | firm/firm | **firm** | fit-band -> fit-band |
| P2_achievement.dir | diagnostic | soft | firm/firm | **firm** | fit-band -> acceptance |
| P2_self_concept.dir | tuned | soft | firm/firm | **firm** | fit-band -> fit-band |
| P6_support.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| P9_testing.dir | diagnostic | soft | firm/firm | **firm** | fit-band -> acceptance |
| P9_testing.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| PS1_spin.dir | diagnostic | soft | firm/firm | **firm** | fit-band -> acceptance |
| PS1_spin.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| PS2_quit.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| PS2_quit.size | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| TG_ratio.dir | diagnostic | hazy | soft/soft | **soft** | report-only -> fit-band |
| V8E_stab_value.dir | tuned | soft | firm/firm | **firm** | fit-band -> acceptance |
| V8E_stab_value.size | tuned | hazy | soft/soft | **soft** | report-only -> fit-band |
| DC1_near.dir | tuned | hazy | contested/contested | **contested** | report-only -> carry-both |
| P2_achievement.size | diagnostic | hazy | soft/contested | **contested** | report-only -> carry-both |
| V8E_r_value_beta.size | tuned | firm | soft/soft | **soft** | acceptance -> fit-band |

Unchanged (55): BF1_context.dir firm, BF1_context.size soft, BF2_ratio.dir soft, BF2_ratio.size hazy, DC1_near.size hazy, DV1_r_maths_verbal.dir soft, DV1_r_maths_verbal.size soft, G1R_map.size soft, G1R_pap.size soft, G1R_pav.size soft, G1_map.dir firm, G1_map.size soft, G1_pap.dir firm, G1_pap.size soft, G1_pav.dir firm, G1_pav.size soft, G2_heavy.size hazy, G2_partial.dir soft, G2_partial.size hazy, G3_pap.no-effect hazy, IL1_d1.dir firm, IL1_d1.size soft, IL1_d1.interaction hazy, LB_ratio.dir soft, LB_ratio_k.size hazy, LD_high.dir hazy, LD_high.interaction hazy, LD_low.no-effect hazy, LF_rt.dir soft, LF_rt.size hazy, M3_pairs.size hazy, M3_wrong_hub.size hazy, N1_high.size hazy, N2_bottom.dir hazy, N2_overall.interaction hazy, P2-SC.size soft, P2_self_concept.size soft, P6_support.size hazy, PH_intrusive.dir hazy, PH_supportive.dir hazy, PS2_share.dir hazy, PS2_share.size hazy, RE1.dir firm, RE1.size soft, RE2.dir firm, RE2.size soft, RE2.ordering soft, SL1_err.size hazy, TG_ratio.size hazy, TG_routine.no-effect hazy, V8E_ach_to_value.dir soft, V8E_ach_to_value.size hazy, V8E_r_value_beta.dir firm, V8E_r_value_pre.dir firm, V8E_r_value_pre.size soft.

### Roles before and after (the applied clauses)

| | acceptance | fit-band | report-only | carry-both |
|---|---|---|---|---|
| before | 10 | 31 | 52 | 1 |
| after | 20 | 46 | 26 | 2 |

Keys (the weakest in-force band clause):

| | acceptance | fit-band | report-only | carry-both |
|---|---|---|---|---|
| before | 1 | 14 | 32 | 1 |
| after | 0 | 26 | 20 | 2 |

Keys whose role changed: LB_ratio report-only -> fit-band, M1_asymmetry report-only -> fit-band, M1_switch_rw report-only -> fit-band, M3_right_hub report-only -> fit-band, N1_low report-only -> fit-band, N2_overall report-only -> fit-band, P13_summer_loss report-only -> fit-band, P2_achievement report-only -> carry-both, P9_testing report-only -> fit-band, PS1_spin report-only -> fit-band, PS2_quit report-only -> fit-band, V8E_r_value_beta acceptance -> fit-band, V8E_stab_value report-only -> fit-band.

### Keys newly counted as tests

**0**: none.

Keys that stop counting as tests: V8E_r_value_beta (acceptance -> fit-band).

A key counts as a test only when every in-force band clause is firm on an adequate band (`target_grades.key_role`); its registry role (tuned, diagnostic, held-out) is unchanged, so a tuned key that is now an acceptance key still cannot be counted as evidence for a change fitted to it (`score.apply_target_registry`).

### Band re-derivation tasks

Opened (4): LD_low.dir (soft), M3_right_hub.dir (soft), N1_low.dir (soft), N1_low.size (soft).
Closed (an open task on a clause whose new grade needs none): none.

### In force now (every round)

- 269 clauses in force on 142 targets; by grade firm 32, soft 97, hazy 138, contested 2; by role acceptance 29, fit-band 100, report-only 138, carry-both 2.
- Keys by role: acceptance 3, fit-band 51, report-only 86, carry-both 2.
- Acceptance keys: IAFM_delta_positive, IAFM_theta_below_mastery, P8_pre_post.
- Open band re-derivations: LD_low.dir, M3_right_hub.dir, N1_low.dir, N1_low.size, P2-SC.dir, P2-SC.size, P2_self_concept.dir, P2_self_concept.size.

## 2. Mapping

From `map-b{1,2,3,4}-verified.yaml`: only values the verifier marked `confirmed` or `corrected` were written. **395 values on 43 targets; provisional 99 -> 92** (all 142 targets). Newly complete (7): BF1_context, G2_heavy, LD_high, LD_low, P6_support, P9_testing, V8E_ach_to_value.

How the values were written (the convention of `out/audit/mapping-2026-11-06/APPLIED.md`):

- Each written field has a new `mapping_locators` entry: field, locator, read_level, verifier status, the verified file, `mode` (set / append / row-set / row-append / row-add), `pass: full-text pass 6 Nov`, the verifier's note where it gave one, and `replaced` (the old value) where an established value was replaced.
- **A value saying the source is silent stays open**: "not reported in source", "not established", "the source states no ..." (and "as X (not reported in source ...)") is written `unspecified: <text>`, so the field counts as missing under until a PROCESS 24 assumption carries it.
- A corrected value is the verifier's replacement where it stands alone (corrected_value or value); where the verifier qualified the proposal ("as the map, plus ...", "Add: ...", a note only), the proposal is written with "(Verifier correction, 2026-11-06: ...)" appended. The fields of each kind are listed in the script (COMPOSE, KEEP_VALUE, custom_value).
- Offered updates to fields already established ("Wu part", "Cooper part", "Garon-Carrier part", an offered page) are appended as "Full-text update (2026-11-06, <source>): ...", so the other sources' statements are kept; where the established value was an abstract-level or secondary statement the update replaces (P2_self_concept and P2-SC locator, read level, estimator and age; TG_routine; V8E_ach_to_value; PS2 read levels; N1_high's age), it is set and the old value kept as `replaced`.
- `source.read_level` stays in the closed set; the full statement is `read_level_note`. PS1_spin stays SECONDARY (Kai 2018 FULL, Zhang 2019 not supplied: the entry carries its weakest source, as the verifier confirmed).
- Mismatch lists: a verified list replaces an `unspecified` list (`converted` -> `conversion`); rows edited by the verifier: G1_pap and G1_pav population_age (moderator qualification), M3_right_hub and M3_wrong_hub contrast ("split by the hub's initial estimate", not "post hoc"), N2_overall population_age ("required of low scorers" deleted), TG_ratio contrast (dose) harness side and estimator conversion (2.19, from 2.185 unrounded). Rows whose source is silent are `unspecified: ...`, so the comparison stays incomplete.
- Cross-references ("as G1_map", "as RE1 (Wu part)", "as TG_ratio estimand.controls") carry the referenced value.

### Per target

| key | fields written | still missing | provisional before | after |
|---|---|---|---|---|
| BF1_context | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[4].source, harness.mismatches[6].source | none | true | false |
| BF2_ratio | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[2].source, estimand.instrument, harness.mismatches row population_age source | estimand.reliability | true | true |
| DV1_r_maths_verbal | estimand.reliability, estimand.timing_lag, source.locator | estimand.reliability | true | true |
| G1R_map | estimand.reliability, estimand.timing_lag | estimand.reliability, estimand.timing_lag | true | true |
| G1R_pap | estimand.reliability, estimand.timing_lag | estimand.reliability, estimand.timing_lag | true | true |
| G1R_pav | estimand.reliability, estimand.timing_lag | estimand.reliability, estimand.timing_lag | true | true |
| G1_map | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, harness.mismatches[3].source | true | true |
| G1_pap | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, harness.mismatches[3].source | true | true |
| G1_pav | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability, estimand.timing_lag, harness.mismatches[3].source | true | true |
| G2_heavy | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| G3_pap | estimand.reliability | estimand.reliability | true | true |
| IL1_d1 | estimand.contrast, estimand.estimator, estimand.population_age, source.locator | none | false | false |
| LB_ratio | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| LB_ratio_k | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| LD_high | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches, uncertainty.source_se | none | true | false |
| LD_low | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches, uncertainty.source_se | none | true | false |
| M1_asymmetry | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| M1_switch_rw | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| M3_pairs | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| M3_right_hub | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| M3_wrong_hub | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.function, harness.mismatches, uncertainty.source_se | estimand.reliability | true | true |
| N1_high | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, estimand.population_age | estimand.population_age, estimand.reliability | true | true |
| N1_low | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| N2_bottom | estimand.reliability | estimand.reliability | true | true |
| N2_overall | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| P13_summer_loss | estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator, harness.mismatches row instrument source, harness.mismatches row population_age source | none | false | false |
| P2-SC | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[0].source, source.locator, source.read_level, estimand.estimator, estimand.population_age | estimand.reliability | true | true |
| P2_achievement | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| P2_self_concept | estimand.reliability, estimand.timing_lag, estimand.observed_or_latent, harness.mismatches[0].source, source.locator, source.read_level, estimand.estimator, estimand.population_age | estimand.reliability | true | true |
| P6_support | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| P9_testing | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | none | true | false |
| PH_intrusive | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| PH_supportive | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| PS1_spin | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, source.read_level, source.locator | estimand.reliability | true | true |
| PS2_quit | estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches, source.read_level, source.locator | estimand.reliability | true | true |
| PS2_share | estimand.unit, estimand.controls, estimand.estimator, harness.statistic, harness.mismatches, source.read_level, source.locator, estimand.population_age, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.observed_or_latent | estimand.reliability | true | true |
| RE1 | source.locator, estimand.population_age, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.controls, estimand.estimator, estimand.observed_or_latent, uncertainty.source_se | none | false | false |
| RE2 | source.locator, estimand.timing_lag, estimand.observed_or_latent, estimand.estimator, estimand.population_age, estimand.reliability | none | false | false |
| SL1_err | source.read_level, estimand.population_age, estimand.unit, estimand.instrument, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| TG_ratio | source.locator, source.read_level, estimand.unit, estimand.reliability, estimand.timing_lag, estimand.contrast, estimand.controls, estimand.estimator, estimand.observed_or_latent, harness.statistic, harness.mismatches | estimand.reliability | true | true |
| TG_routine | harness.mismatches[3].source, source.locator, source.read_level, estimand.controls, estimand.estimator, estimand.instrument, estimand.reliability, estimand.timing_lag, uncertainty.source_se, harness.function | estimand.reliability | true | true |
| V8E_ach_to_value | estimand.controls, source.locator, estimand.estimator, estimand.observed_or_latent, estimand.population_age, estimand.reliability, estimand.timing_lag, harness.mismatches +row controls | none | true | false |
| V8E_r_value_pre | source.locator, estimand.population_age, estimand.reliability, estimand.observed_or_latent, estimand.timing_lag | none | false | false |

### Written as unspecified (the source checked is silent)

- BF2_ratio: estimand.reliability
- DV1_r_maths_verbal: estimand.reliability
- G1R_map: estimand.reliability, estimand.timing_lag
- G1R_pap: estimand.reliability, estimand.timing_lag
- G1R_pav: estimand.reliability, estimand.timing_lag
- G1_map: estimand.reliability, estimand.timing_lag
- G1_pap: estimand.reliability, estimand.timing_lag
- G1_pav: estimand.reliability, estimand.timing_lag
- G3_pap: estimand.reliability
- LB_ratio: estimand.reliability
- LB_ratio_k: estimand.reliability
- M1_asymmetry: estimand.reliability
- M1_switch_rw: estimand.reliability
- M3_pairs: estimand.reliability
- M3_right_hub: estimand.reliability
- M3_wrong_hub: estimand.reliability
- N1_high: estimand.reliability, estimand.population_age
- N1_low: estimand.reliability
- N2_bottom: estimand.reliability
- N2_overall: estimand.reliability
- P2-SC: estimand.reliability
- P2_achievement: estimand.reliability
- P2_self_concept: estimand.reliability
- PH_intrusive: estimand.reliability
- PH_supportive: estimand.reliability
- PS1_spin: estimand.reliability
- PS2_quit: estimand.reliability
- PS2_share: estimand.reliability
- SL1_err: estimand.reliability
- TG_ratio: estimand.reliability
- TG_routine: estimand.reliability

### Established values replaced (old value kept as `replaced` in mapping_locators)

N1_high estimand.population_age, P2_self_concept source.locator, P2_self_concept source.read_level, P2_self_concept estimand.estimator, P2_self_concept estimand.population_age, PS1_spin source.read_level, PS2_quit source.read_level, PS2_share source.read_level, TG_routine source.locator, TG_routine source.read_level, TG_routine estimand.controls, TG_routine estimand.estimator, TG_routine estimand.instrument, TG_routine estimand.reliability, TG_routine estimand.timing_lag, TG_routine uncertainty.source_se, TG_routine harness.function, V8E_ach_to_value source.locator, V8E_ach_to_value estimand.estimator, V8E_ach_to_value estimand.observed_or_latent, V8E_ach_to_value estimand.population_age, V8E_ach_to_value estimand.reliability, V8E_ach_to_value estimand.timing_lag, P2-SC source.locator, P2-SC source.read_level, P2-SC estimand.estimator, P2-SC estimand.population_age

### Appended to established values

BF2_ratio estimand.instrument, DV1_r_maths_verbal source.locator, IL1_d1 estimand.contrast, IL1_d1 estimand.estimator, IL1_d1 estimand.population_age, IL1_d1 source.locator, P13_summer_loss estimand.unit, P13_summer_loss estimand.reliability, P13_summer_loss estimand.timing_lag, P13_summer_loss estimand.controls, P13_summer_loss estimand.estimator, P13_summer_loss harness.mismatches row instrument source, P13_summer_loss harness.mismatches row population_age source, PS1_spin source.locator, PS2_quit source.locator, PS2_share source.locator, RE1 source.locator, RE1 estimand.population_age, RE1 estimand.unit, RE1 estimand.reliability, RE1 estimand.timing_lag, RE1 estimand.controls, RE1 estimand.estimator, RE1 estimand.observed_or_latent, RE1 uncertainty.source_se, RE2 source.locator, RE2 estimand.timing_lag, RE2 estimand.observed_or_latent, RE2 estimand.estimator, RE2 estimand.population_age, RE2 estimand.reliability, V8E_r_value_pre source.locator, V8E_r_value_pre estimand.population_age, V8E_r_value_pre estimand.reliability, V8E_r_value_pre estimand.observed_or_latent, V8E_r_value_pre estimand.timing_lag, LB_ratio uncertainty.source_se, LB_ratio_k uncertainty.source_se, LD_high uncertainty.source_se, LD_low uncertainty.source_se, M1_asymmetry uncertainty.source_se, M1_switch_rw uncertainty.source_se, M3_pairs uncertainty.source_se, M3_right_hub uncertainty.source_se, M3_wrong_hub uncertainty.source_se

### Not written

- Not verified (rejected, not_verifiable, or no verdict): LF_rt estimand.population_age (not_verifiable), LF_rt estimand.reliability (not_verifiable).
- DV1_r_maths_verbal's offered new mismatch row (contrast: Moller 2020's .23 pools all subject pairs) is verified on its source side but the proposal gives no harness side, and a row needs one; left for the next mapping pass.
- Offered without a verdict: V8E_r_value_pre source.read_level, V8E_ach_to_value source.read_level, RE2 uncertainty.source_se (Wu part; the verifier's `estimand.other_Wu_fields` covers estimand fields only), V8E_stab_value locator and read_level, IL1_d1's mismatch half of the d-denominator offer (written to estimand.estimator only).
- Notes, not mapping fields (left in the verified files): every `note`, `still_open`, `harness_comparison`, `source.table_values`, `note_on_age`; SL1_err `record_locator_not_in_version` and `caveat_p15` (the latter is kept as the verifier_note of SL1_err's source.read_level entry).

### Verifier findings that bear on the record beyond the fields

- BF1_context, BF2_ratio: Marsh & Hau 2003 was in the papers folder; the mapper's "not read" was stale. Its self-concept alpha (.76) is written.
- P2-SC, P2_self_concept: the mapper's "intercoder agreement was perfect, p. 1138" is not in the paper (the passage is p. 1139: disagreements resolved by a third person); the corrected text is written.
- P9_testing: "random assignment" is not in Roediger & Karpicke 2006 (the word does not occur); controls written as assignment method not stated.
- V8E_r_value_pre: the record's Garon-Carrier interval [.17, .27] is not printed in the source (derived elsewhere); the field text now says so. P13_summer_loss: "SES" in Cooper et al. is the Sustaining Effects Study, not socioeconomic status.
- SL1_err: the technical-report version of Corbett & Anderson prints no slip value; p. 15's error figures are not slip values.

### A registry reading this pass exposed (not changed here)

- TG_routine (held-out) carried `unspecified (not quoted in K3)` in estimand.controls, reliability and timing_lag. `target_registry._unset()` reads a value as unspecified only when it is the bare word or starts `unspecified:` (colon), so those three counted as established and the entry was missing only harness.mismatches[3].source. The verified text fills controls and timing_lag, and writes reliability as `unspecified: not reported in source as test reliability; coder agreement > [sealed] ...`, so TG_routine is now missing estimand.reliability. Whether coder agreement on a coded score is the instrument's reliability is a mapping question for the next pass, not settled here.
- Nine other values in the registry start `unspecified` without the colon and so count as established: AT1_d harness.mismatches[2].source, IL1_d1 harness.mismatches[2].source ("unspecified in what was read"; IL1_d1 is a held-out target counted as complete), P4_expert and P4_novice estimand.controls, P7_level_ratio estimand.reliability, P8_pre_gain estimand.timing_lag and harness.mismatches[3].source, RF1_d estimand.reliability, Z3_increase estimand.reliability. Outside this pass's inputs, so left as they are.

### Against the prior

`out/ledger/prior-fulltext-1106.json` (committed in an earlier commit before the apply script was written; no grade component, because the grade comparison had been printed while the inputs were checked): P(provisional drops by >= 10) .55: no (99 -> 92); P(--check passes on the first apply) .30: yes (0 problems); P(at least one held-out key newly complete) .35: no.

## 3. Proposed decision (not logged)

Put the full-text blind grades of 2026-11-06 in force under (94 clauses, 84/94 agree; 36 stronger, 3 weaker than the grades they supersede, which are kept), hold SL1_err.dir until its source class is decided, accept a full reading of the cited source by two blind graders as the `upgrade_source` for the stronger grades, and write the verified mapping values (provisional 99 -> 92; 0 keys newly acceptance tests: none).
