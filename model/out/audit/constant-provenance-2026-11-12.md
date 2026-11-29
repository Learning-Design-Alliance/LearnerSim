# Constant provenance: which simulator and evaluator settings rest on published work or judgement (12 Nov 2026)

Read-only audit. Nothing private was opened. No model file, constant or pinned file was edited. The
machine-readable list (`out/audit/constant-provenance.json`, one record per constant) and the script that writes and
checks it (`constant_provenance.py`) are not in this repository.

**The question.** A setting may be used outside research only if it rests on published research or on
judgement. A value estimated from a corpus whose terms are research-only, non-commercial or no-model-training must be
published in a lifted release first. Which settings qualify today?

**The answer.** 435 of the 444 audited settings qualify today. The other 9 are dataset-derived, and they come from three
studies, none of them published:

- `exposure`: 2 constants, both on by default;
- `observation-model`: 4 constants, all behind a switch that is off;
- `value-age-trend`: 3 constants, all behind a switch that is off.

At world.py's defaults and on the current stacks (v8f r7 and v8g c1), only two dataset-derived constants are read:
`MEM_FAST` and `MEM_FAST_DAYS`, the item-memory short boost. Both were sized on XES3G5M.

"Usable" means only that the setting's *provenance* allows use outside research. It does not mean the value is right. Most of
the 262 judgement constants have never been audited, and several literature constants carry `wrong-quantity` or
`off-age` flags (section 6).

## 1. What was audited

| set | records | where |
|---|---|---|
| world.py module constants | 381 | `constants.yaml` (`constants_registry.py --check`: 381 entries, 0 problems) |
| world.py in-function literals | 6 | `constants.yaml` `literals` |
| world.py function defaults that carry a number | 9 | AST scan of world.py signatures (`choose`, `test_score`, `practice_game`, `build`, `p_of`, `mis_set`) |
| evaluator defaults | 22 | `evaluator/levers.yaml` (catalogue defaults, plausible-world brackets, population defaults), `compile.py`, `evaluate.py` |
| spec default categories | 26 | `a working note not in this repository` `default` (never numbers: `check_specs.py` refuses one) |
| **total** | **444** | |

The mechanism owner of each constant comes from `mechanism_map.yaml`. A constant shared between mechanisms is
counted once for each of them in section 3.

## 2. Counts by class

| class | world.py module constants | literals and function defaults | evaluator | spec defaults | all | usable today |
|---|---|---|---|---|---|---|
| LITERATURE | 12 | 0 | 0 | 0 | 12 | yes |
| LITERATURE-CALIBRATED (every fitted row published) | 23 | 0 | 0 | 0 | 23 | yes |
| JUDGEMENT | 262 | 10 | 18 | 26 | 316 | yes |
| INFRASTRUCTURE | 75 | 5 | 4 | 0 | 84 | yes |
| DATASET-DERIVED | 9 | 0 | 0 | 0 | 9 | **no** |
| **total** | **381** | **15** | **22** | **26** | **444** | 435 yes, 9 no, 0 unclear |

The module constants actually read in each configuration:

| configuration | LITERATURE | LIT-CALIBRATED | JUDGEMENT | INFRASTRUCTURE | DATASET-DERIVED |
|---|---|---|---|---|---|
| base (world.py defaults) | 5 | 1 | 150 | 54 | 2 (MEM_FAST, MEM_FAST_DAYS) |
| v8f r7 / v8g c1 stack | 9 | 10 | 153 | 57 | 2 (the same) |

How each class was assigned:

- **LITERATURE (12).** Ten constants the registry marks `sourced`:
  - `FSRS_C`, `FSRS_F`, `S_EXP`, `R_EFF` and `MS_S`, from the FSRS algorithm specification;
  - `V8E_PHI_U` and `V8E_ICC`, from Lazarides, Gaspard & Dicke 2019, Tables 1 and 2;
  - `V8E5_QV` and `V8E5_QS`, from K35 PE1/PE2 (an odds ratio of .84);
  - `OCC_SD`, from four published sources.

  Two more are marked `fitted` in the registry but have never been fitted, so they are the published value used as is:
  - `KC_HALF` = 6.5 months, from Tatel & Ackerman 2025 (doi 10.1037/bul0000481). Its fit is "TO BE SET"
    (rederivation-1 s1).
  - `V8F_H` = 42 weeks, converted from Arens, Schmidt & Preckel 2019, Table 2 (doi 10.1037/edu0000313). It is held,
    not fitted.
- **LITERATURE-CALIBRATED (23).** These are fitted constants whose every fit row is a tuned row in `targets.yaml`
  with a published citation:
  - `V8E2_LAM`, `V8E2_SIGMA`, `V8E2_TAU`, `V8E2_PHI` and `V8E4_ES` (self-concept; Fang 2018, Marsh 2024, Wu 2021,
    Putwain 2019, Möller 2009, Wan 2021);
  - `V8F_HS`, `V8F_WT`, `V8F_CS`, `V8F_CA` and `V8F_CA95` (value; Paschke 2025, Garon-Carrier 2016, Lepper 2005,
    TIMSS 2019 Methods ch. 16 App. 16A);
  - `STAMINA`, fitted against TIMSS 2019's **published** item-block tables (`K50-calc/timss.py` reads a text export of
    the published table, not the database);
  - the off-stack v8e and v8e2 fits: `V8E_WB`, `V8E_WP`, `V8E_PHI_I`, `V8E2_WB`, `V8E2_WPC`, `V8E2_WPU`, `V8E2_PHI_I`,
    `V8E2_AS`, `V8E2_KB` and `V8E4_AV`;
  - `OPT0` and `OPT_SLOPE`. The world.py docstring says "a calibration on Scherrer & Preckel 2019", but there is no fit
    record, so this is unverified (section 6).
- **JUDGEMENT (262 module constants).** This class covers four groups:
  - the 240 registry `judgement` entries, less `OPT0`, `OPT_SLOPE` and `V8F_CA_MAX`;
  - the nine constants already flagged: `V8E2_A`, `V8E2_PSI`, `V8F_BV`, `V8F_BI`, `V8F_AV`, `V8F_PHI_S`, `V8F_WC`,
    `V8F_CP` and `GAME_BASE`. Eight are registry-`fitted`, but every row they were fitted to is a hazy or contested
    literature row (`out/audit/tuned-hazy-bands-2026-11-10.md` section 5). Either way they are usable;
  - `US_RATE` and `US_G`, which are placeholders and off;
  - 12 structural counts that encode a modelling choice: `N_SETTINGS`, `N_TASK_CLASSES`, `MIS_PER_DOMAIN`,
    `HINT_REMOVES`, `N_FRIENDS`, `F_MAX`, `MEMORY`, `BOARD_TOP`, `N_PRIM`, `PRIM_OF_Q`, `FAMILY` and `V8E_SIG0`.

  `GOAL_SCALE` is registry judgement, and was checked only against literature rows (G1R_*, G2_share, H1, S1).
- **INFRASTRUCTURE (75 module constants).** These are:
  - sizes, codes, the calendar and curriculum scaffolding;
  - code-path switches, which carry no number (`V8E`, `V8F`, `OBS_2PL`, `FRAG`, the `ROLE_*` identity multipliers at
    1.0, `SPACE_RULE` and the like);
  - unit conversions measured on the simulator itself: `OBS_ABILITY_SD`, `VU_MU`, `VU_SD`, `V8E5_R0`, and `V8E2_S`,
    which is fitted to the model's own SD(beta).

  A switch's own class does not say whether the mechanism it turns on is usable. That depends on the constants the
  switch makes live. For example, `OBS_2PL = 1` would make the four dataset-derived `OBS_*` constants live.

## 3. Counts by mechanism (world.py module constants; a shared constant counts in each of its mechanisms)

| mechanism | LIT | LIT-CAL | JUDG | INFRA | DATASET | entirely usable today? |
|---|---|---|---|---|---|---|
| age-development | 0 | 2 | 16 | 0 | 0 | yes |
| attribution-persistence | 0 | 0 | 24 | 3 | 0 | yes |
| belonging-identity | 0 | 0 | 17 | 1 | 0 | yes |
| chunking | 0 | 0 | 10 | 1 | 0 | yes |
| cognitive-load | 0 | 0 | 7 | 2 | 0 | yes |
| coupling | 0 | 0 | 5 | 1 | 0 | yes |
| discrimination | 0 | 0 | 3 | 0 | 0 | yes |
| discussion-persuasion | 0 | 0 | 7 | 1 | 0 | yes |
| effort-state | 0 | 4 | 17 | 5 | 0 | yes |
| familiarity-recognition | 0 | 0 | 3 | 0 | 0 | yes |
| goals-behaviour | 0 | 0 | 19 | 5 | 0 | yes |
| help-seeking-gaming | 0 | 0 | 15 | 0 | 0 | yes |
| **item-memory** | 4 | 0 | 6 | 0 | **2** | **no** (MEM_FAST, MEM_FAST_DAYS; read at defaults) |
| known-state | 0 | 0 | 3 | 2 | 0 | yes |
| lesson-attachment | 0 | 0 | 7 | 1 | 0 | yes |
| memory-forgetting | 1 | 0 | 12 | 2 | 0 | yes |
| misconceptions | 0 | 0 | 21 | 2 | 0 | yes |
| **observation-measurement** | 1 | 0 | 5 | 8 | **4** | **no**; yes at defaults (OBS_2PL off) |
| option-elimination | 0 | 0 | 0 | 1 | 0 | yes |
| parental-help | 0 | 0 | 1 | 0 | 0 | yes |
| peer-help-networks | 0 | 0 | 14 | 2 | 0 | yes |
| response-and-within-task-learning | 0 | 0 | 9 | 3 | 0 | yes |
| **self-concept-comparison** | 1 | 5 | 16 | 7 | **1** | **no**; yes at defaults (V8F_SIG_NU read only under V8F_AF 4) |
| spacing | 1 | 0 | 6 | 3 | 0 | yes |
| summer-break | 0 | 0 | 5 | 2 | 0 | yes |
| task-class-rich-tasks | 0 | 0 | 5 | 0 | 0 | yes |
| transfer-span | 0 | 0 | 10 | 1 | 0 | yes |
| **value-achievement** | 4 | 12 | 10 | 9 | **3** | **no**; yes at defaults (V8F_CA_K, V8F_CA_MAX, V8F_SIG_NU read only under V8F_AF 1 or 4) |
| infra:* (7 areas) | 0 | 0 | 0 | 28 | 0 | yes |

**Entirely usable today: 24 of 28 mechanisms.** They are age-development, attribution-persistence,
belonging-identity, chunking, cognitive-load, coupling, discrimination, discussion-persuasion, effort-state,
familiarity-recognition, goals-behaviour, help-seeking-gaming, known-state, lesson-attachment, memory-forgetting,
misconceptions, option-elimination, parental-help, peer-help-networks, response-and-within-task-learning, spacing,
summer-break, task-class-rich-tasks and transfer-span. Every evaluator default and every spec default category is
also usable.

**Usable at world.py's defaults and on the current stacks: 27 of 28.** Only item-memory is blocked. The
dataset-derived constants of observation-measurement, value-achievement and self-concept-comparison sit behind
switches that are off (`OBS_2PL = 0`, `V8F_AF = 0`). Those mechanisms can be applied as configured today, but not with
the 2PL observation model or the age-graded value rivals P and R3 switched on.

## 4. Dataset-derived constants, grouped by the study that would have to be published first

None of these studies has a release file. Two releases are lifted, according to the git history this repository
records:

- `ai-grader-reliability-2026` (Paper VI);
- `learning-graph-budget-2026` (Paper II).

Neither covers these studies. The rows below are ranked by how much a
release would unlock.

| rank | study (row in an earlier inventory of the programme's studies, not in this repository) | constants it unlocks | mechanism(s) unlocked | corpus and licence term | read at defaults? | release blockers recorded |
|---|---|---|---|---|---|---|
| 1 | the exposure study, rows C4 and E2 | `MEM_FAST` 1.2 logits and `MEM_FAST_DAYS` 1.2 days. Source: "+1 to +1.7 logits within half an hour, nothing after three days", world.py docstring v4 and `H1-repo-forgetting.md` 1a | **item-memory**, the only mechanism blocked on the default and stack configurations | XES3G5M: "data licence unstated -- treated as research use, non-redistributable". ASSISTments 2012-13: "treated as non-commercial research use with no redistribution" | **yes**, base and both stacks | XES3G5M's licence is unstated, so publication may also need the provider's position |
| 2 | the observation-model study, row E7 | `OBS_B_RATIO` .61, `OBS_LOGA_SD` .31, `OBS_LOGA_SD_CR` .25, `OBS_C_MC` .18 | **observation-measurement** under OBS_2PL | TIMSS 2019 International Database: IEA, "for non-commercial, educational, and research purposes only"; "Commercial exploitation ... prohibited unless written permission has been provided by IEA". Eedi (replication of `OBS_LOGA_SD` and `OBS_C_MC`): "research use ...; no redistribution" | no (OBS_2PL off; candidate) | none specific (inventory) |
| 3 | the value-age-trend study, row E8 | `V8F_CA_K` .152 and `V8F_SIG_NU` .036 (latent age slopes +.020 and +.013 a year from TIMSS 2019 microdata), and `V8F_CA_MAX` .30 (a judgement cap set from that study's Grade 8 value) | **value-achievement**, and **self-concept-comparison** through V8F_SIG_NU, under V8F_AF 1 or 4 | TIMSS 2019 International Database (as above) | no (V8F_AF 0; P and R3 are rivals, not adopted) | none specific; its code would have to be packaged apart from whole-model |

**Possible routes that avoid publishing.** These are not decisions:

- The observation-model and value-age-trend constants come from the IEA database, not from a published table. If IEA
  prints the same item parameters or correlations in a technical report, those printed numbers could be cited
  directly. This audit did not check.
- If item-memory is wanted outside research before the exposure study is published, `MEM_FAST` and `MEM_FAST_DAYS`
  could be re-set by judgement or from a published item-repetition source. The value would then change, so it would
  have to be re-checked against P7_item_ratio and P1.

**One staged candidate to watch.** `STATE_HL_SHORT` is a switch and is off, so it is infrastructure today. Its
candidate value comes from the effort-persistence study on ASSISTments 2012-13. If it were adopted, it
would become a dataset-derived constant of effort-state and would need that study published first.

## 5. Calibrations that touch our own data studies

- **No tuned target's band comes from one of our data studies.** All 37 tuned rows in `targets.yaml` cite published
  sources: meta-analyses, panel studies, Baker 2004, Wood & Wood 1999, Van Yperen 2014, the TIMSS 2019 Methods
  appendix and NWEA reports. So no literature-calibrated constant is dataset-derived through its fit rows.
- **The internal rows are diagnostic or held-out.** These are C4/C4S (Eedi), D1_* (XES3G5M), P1_* (XES3G5M,
  ASSISTments, Eedi), P5_item_repeat and P7_*. They reach fits in only two ways:
  - **Harm-screen guards.** Adoption rules such as "no pattern harmed" include them. By the registry's convention
    (`targets.yaml` header) a guard is not a use to choose a value.
  - **History-matching explorations.** `history.py` builds its bands from `T.bands()`. Rounds pb, pc and pd were run,
    and none was adopted: PREREGISTRATION 'HM pc: no adoptable setting' and 'HM pd: ... nothing registered'.

  No adopted constant was chosen to fit an internal row.
- **Constants that drive internal-data patterns without being set from them** (flagged in the JSON `notes`):
  - `C_COUPLING`;
  - the chunking core (`CHUNK_LEVEL`, `CHUNK_COUNT`, `DISC_H0`, `DISC_K`, `IMPASSE`, `TAKEOVER`, `PK0`, `PROF0`,
    `PROF_RATE`, `RT_CHUNK`);
  - `AUTOMATED`, `SP_FAIL`, `RG0` and `RG_K`;
  - the FSRS constants.

  Each drives P1, P5, P7, C4 or D1, and each was set before any run, by judgement or from FSRS. If any of them is ever
  re-fitted on those rows, it becomes dataset-derived.
- **Several tuned rows are hazy or contested.** These are DC*, RE4_coef, the V8F calibration rows, G2_share and H1.
  Their constants are literature-based in provenance, but they carry no more weight than judgement
  (tuned-hazy-bands audit). For use outside research that changes nothing, since judgement is allowed.

## 6. What could not be traced, or rests on less than it seems

- **177 judgement and 62 infrastructure constants are unaudited registry defaults.** Their notes read "default entry
  generated from world.py ... not yet audited", and their source search went no further than world.py,
  PREREGISTRATION.md, reviews/ and out/audit/. They are classified as judgement because no source was found. Any of
  them could turn out to have been read off a corpus in a study note this audit did not find. A full search of
  the programme's study notes per constant was not done.
- **`OPT0` and `OPT_SLOPE`** are said to be "a calibration on Scherrer & Preckel 2019" in the world.py docstring. No
  fit record exists, so they are classified literature-calibrated but unverified. They are usable either way.
- **`MEM_FAST` and `MEM_FAST_DAYS`.** The registry read the exposure study at SECONDARY level, through world.py, and the
  study itself was not opened for those entries. That they came from XES3G5M is clear from the world.py docstring and
  from `H1-repo-forgetting.md`. Exactly which run produced 1.2 is not recorded.
- **Literature constants whose quantity does not match.** The class records only where a value came from, not whether
  it is apt:
  - `KC_HALF`: wrong-quantity, off-population, abstract-only;
  - `V8F_H`: the conversion assumes white input;
  - `V8E5_QV` and `V8E5_QS`: university dropout used as a daily quit;
  - the FSRS constants: adult flashcard users;
  - `STAMINA`: an 18-minute block read as 10 items.
- **Evaluator defaults.** The catalogue schedules (spacing sessions 0, 1, 3, 7 and 14; mastery .8 over 4 attempts with
  at most 12; fading 1, .5, 0) record no source, so they are judgement. If a catalogue entry already cites a
  source for its default, that source would upgrade them to literature. This audit did not look for one.

## 7. How to use this list

- **To use a setting outside research:** take any record the list marks usable today. Its class says what
  citation or judgement note it carries.
- **To unlock item-memory as configured:** publish the exposure study (rank 1), or replace `MEM_FAST` and
  `MEM_FAST_DAYS` by judgement or by a published source.
- **To unlock the 2PL observation model or the age-graded value rivals:** publish observation-model or value-age-trend.
  The other option is to check whether IEA's printed documentation gives the same numbers, so that they can be cited as
  literature.
- **To keep the list current:** re-run the provenance audit after any change to `constants.yaml`. A newly fitted constant is literature-calibrated only if every fit row is a published band. Check this
  against `targets.yaml` before relying on its default class.
