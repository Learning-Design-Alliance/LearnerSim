# Spaced retrieval vs massed practice (ages 8-11, maths)

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

Design `a-spaced-retrieval`; engine component; reference arm `massed_practice`. Run: N 400 learners, spent seeds [0, 1, 2], 14 worlds, 42 jobs, 637 CPU seconds.
Simulated start: year 2, school day 181; target maths components [5, 6].
Harness v1 (12 Nov 2026): lesson path curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py lesson); case_lesson is not used; checks workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table; restudy workarounds.restudy: W.restudy plus one practice item's study stability (approximation); hints off workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True. Each works around a world.py defect (hole log: worked around in evaluator, fix belongs in world.py).

Assumed (defaults, each in the hole log):
- prior_spread = wide (the simulated cohort as built)
- ell_share = unknown (not represented)
- motivation_orientation = unknown (narrative: no check run when unknown (roadmap section 3))
- anxiety = unknown (not represented)
- self_efficacy = unknown (the cohort's own self-concept spread)

Decision check (from the goal horizon): **delayed_30**.

## Outputs by arm

Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute value rests on (evaluator/levels.yaml).

| output | arm | base | seed SD | range | level |
|---|---|---:|---:|---|:-:|
| immediate | massed_practice | 0.205 | 0.070 | 0.198 to 0.242 | 1 |
| immediate | spaced_retrieval | 0.260 | 0.087 | 0.256 to 0.299 | 1 |
| immediate | massed_restudy | 0.116 | 0.038 | 0.115 to 0.288 | 1 |
| delayed_7 | massed_practice | 0.188 | 0.066 | 0.182 to 0.238 | 1 |
| delayed_7 | spaced_retrieval | 0.247 | 0.084 | 0.241 to 0.285 | 1 |
| delayed_7 | massed_restudy | 0.116 | 0.038 | 0.115 to 0.283 | 1 |
| delayed_30 | massed_practice | 0.157 | 0.056 | 0.150 to 0.228 | 1 |
| delayed_30 | spaced_retrieval | 0.213 | 0.073 | 0.204 to 0.248 | 1 |
| delayed_30 | massed_restudy | 0.115 | 0.038 | 0.114 to 0.271 | 1 |
| practice_accuracy | massed_practice | 0.610 | 0.030 | 0.578 to 0.632 | 1 |
| practice_accuracy | spaced_retrieval | 0.656 | 0.025 | 0.649 to 0.692 | 1 |
| practice_accuracy | massed_restudy | n/a | n/a | n/a to n/a | 1 |
| time_on_task_min | massed_practice | 4.2 | 0.2 | 4.0 to 4.2 | 1 |
| time_on_task_min | spaced_retrieval | 5.3 | 0.1 | 5.2 to 5.4 | 1 |
| time_on_task_min | massed_restudy | n/a | n/a | n/a to n/a | 1 |
| completion | massed_practice | 0.531 | 0.048 | 0.497 to 0.547 | 1 |
| completion | spaced_retrieval | 0.851 | 0.022 | 0.841 to 0.862 | 1 |
| completion | massed_restudy | n/a | n/a | n/a to n/a | 1 |
| disengaged_share | massed_practice | 0.140 | 0.010 | 0.125 to 0.141 | 1 |
| disengaged_share | spaced_retrieval | 0.112 | 0.005 | 0.106 to 0.115 | 1 |
| disengaged_share | massed_restudy | n/a | n/a | n/a to n/a | 1 |
| misconception_errors | massed_practice | 0.437 | 0.010 | 0.400 to 0.447 | 2 |
| misconception_errors | spaced_retrieval | 0.448 | 0.024 | 0.401 to 0.448 | 2 |
| misconception_errors | massed_restudy | n/a | n/a | n/a to n/a | 2 |

## Comparisons with the reference arm

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign and, on the three test scores, is at least half a percentage point (0.005). "Unsure" beside a direction: the base world names it, and at least one counted world doesn't share it by that rule. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|
| immediate | spaced_retrieval vs massed_practice | +0.055 | higher | +0.023 to +0.071 | 100% | 1 |
| immediate | massed_restudy vs massed_practice | -0.089 | lower, unsure (see below) | -0.109 to +0.046 | 92% | 1 |
| delayed_7 | spaced_retrieval vs massed_practice | +0.059 | higher | +0.022 to +0.077 | 100% | 1 |
| delayed_7 | massed_restudy vs massed_practice | -0.073 | lower, unsure (see below) | -0.089 to +0.045 | 92% | 1 |
| delayed_30 | spaced_retrieval vs massed_practice | +0.056 | higher | +0.020 to +0.078 | 100% | 1 |
| delayed_30 | massed_restudy vs massed_practice | -0.042 | lower, unsure (see below) | -0.050 to +0.042 | 92% | 1 |
| practice_accuracy | spaced_retrieval vs massed_practice | +0.046 | higher | +0.046 to +0.073 | 100% | 1 |
| practice_accuracy | massed_restudy vs massed_practice | n/a | unclear (within 2 seed SE) | n/a to n/a | n/a | 1 |
| time_on_task_min | spaced_retrieval vs massed_practice | +1.1 | higher | +1.1 to +1.3 | 100% | 1 |
| time_on_task_min | massed_restudy vs massed_practice | n/a | unclear (within 2 seed SE) | n/a to n/a | n/a | 1 |
| completion | spaced_retrieval vs massed_practice | +0.320 | higher | +0.309 to +0.354 | 100% | 1 |
| completion | massed_restudy vs massed_practice | n/a | unclear (within 2 seed SE) | n/a to n/a | n/a | 1 |
| disengaged_share | spaced_retrieval vs massed_practice | -0.028 | lower | -0.029 to -0.016 | 100% | 1 |
| disengaged_share | massed_restudy vs massed_practice | n/a | unclear (within 2 seed SE) | n/a to n/a | n/a | 1 |
| misconception_errors | spaced_retrieval vs massed_practice | +0.012 | unclear (within 2 seed SE) | -0.018 to +0.012 | 50% | 2 |
| misconception_errors | massed_restudy vs massed_practice | n/a | unclear (within 2 seed SE) | n/a to n/a | n/a | 2 |

**What the unsure answers depend on.** The simulator's default version names each direction, and not every version that we ran bears it out:

- massed_restudy vs massed_practice (immediate, delayed_7, delayed_30): lower by default. The other design comes out ahead if learners forget by the older rule.

**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is not a confidence interval, and it is **likely to be too narrow**: there are few versions, chosen by hand, and settings we didn't try could give a smaller or a larger difference. For example, we don't try mental load at half or at twice its usual weight, skills that are less alike, or rereading that teaches more. When we did, on many designs like these, most ranges came out wider. So use a range as a rough guide to how big a difference is, not as its limits.

**How learners forget isn't settled.** So one version uses LearnerSim's older rule for it, which has one kind of forgetting where today's has two. An answer that is clear here holds under both rules. Running the older rule doesn't mean that we think it is right.

**These designs aren't compared at equal time.** Each side does the tries it asks for. In this report rereading takes no time. Real learners may need more time for one than for the other, so don't read a lead here as a lead for the same minutes of study.

**When a test score isn't marked unsure.** Every version that we ran then puts the same design ahead by at least half a percentage point. That is a fifth of one question on a test of 40; a smaller difference is no reason to choose a design. The other numbers have no such least size: there every version only has to point the same way. **Would the same answer come again?** With other random draws, a clear answer came again 96% of the time (95% interval 85% to 98%), and never the other way. On worked examples it was 82% and on hints and feedback 84%, both from few clear answers. We tried this on 48 pairs of designs in school maths at ages 8 to 11, on the test 30 days later only, never on blocked against mixed practice, and before the version with the older rule for forgetting was added. Only the random draws changed; other rules in the simulator weren't tried. It tells you how steady the report is, not whether it is right about real learners.

### By prior attainment third (general maths level at the start)

Base difference arm minus reference, and range across counted worlds. Shown for every design so the answer's dependence on prior attainment is visible (roadmap section 3, rule 2).

| output | arm | bottom third | middle third | top third |
|---|---|---|---|---|
| immediate | spaced_retrieval | +0.044 (+0.032 to +0.048) | +0.061 (+0.061 to +0.079) | +0.059 (+0.059 to +0.088) |
| immediate | massed_restudy | -0.031 (-0.047 to -0.029) | -0.082 (-0.105 to -0.073) | -0.155 (-0.176 to -0.134) |
| delayed_7 | spaced_retrieval | +0.042 (+0.031 to +0.047) | +0.063 (+0.063 to +0.086) | +0.071 (+0.071 to +0.098) |
| delayed_7 | massed_restudy | -0.023 (-0.038 to -0.023) | -0.066 (-0.083 to -0.056) | -0.129 (-0.147 to -0.110) |
| delayed_30 | spaced_retrieval | +0.033 (+0.024 to +0.042) | +0.056 (+0.056 to +0.084) | +0.079 (+0.078 to +0.112) |
| delayed_30 | massed_restudy | -0.010 (-0.020 to -0.009) | -0.038 (-0.047 to -0.029) | -0.078 (-0.086 to -0.064) |

The version with the older rule for forgetting is not in this table: it is run for the whole class only.

## Worlds

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes | spaced_retrieval: +0.056; massed_restudy: -0.042 | world.py defaults at HEAD |
| space_off | clean | yes | spaced_retrieval: +0.059; massed_restudy: -0.041 | consolidate.ABLATIONS; half-lives frozen at teaching (interacts with forgetting). It turns off the older rule only, for the slow kind of forgetting. The main memory rule (G9, form 5) stays on: a right answer still makes a skill last longer, the more so the more had been forgotten, and a try on a later day still brings back what was forgotten. So a lead of spread practice that survives this can still be spacing: no_lengthening turns off both |
| space_v7f | clean | yes | spaced_retrieval: +0.064; massed_restudy: -0.041 | the v7f rival spacing rule (consolidate.ABLATIONS) |
| kc_half_short | parameter | yes | spaced_retrieval: +0.054; massed_restudy: -0.036 | KC_HALF / 2. constants.yaml flags KC_HALF wrong-quantity, abstract-only, off-population; the halving is a judgement, not a range from a source |
| kc_half_long | parameter | yes | spaced_retrieval: +0.066; massed_restudy: -0.042 | KC_HALF x 2 (same caveat) |
| sp_g2_low | parameter | yes | spaced_retrieval: +0.060; massed_restudy: -0.037 | SP_G2 is unsourced (constants.yaml: judgement, citation NONE); 1 and 3 bracket the default 2 by judgement |
| sp_g2_high | parameter | yes | spaced_retrieval: +0.059; massed_restudy: -0.038 | as sp_g2_low |
| older_memory | rival | yes | spaced_retrieval: +0.020; massed_restudy: +0.042 | LearnerSim's memory rule before the quicker kind of forgetting was added (G9 0, nothing else changed): one kind of forgetting, and what a lesson or rereading taught doesn't fade quickly until it is recalled. Run because how learners forget isn't settled, not because this rule is thought right. For the whole class only: its results by thirds of the class are not worked out, stored or shown, and a design about part of the class doesn't run it |
| no_forgetting | broken | NO | spaced_retrieval: +0.072; massed_restudy: -0.048 | ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range |
| no_retrieval_bonus | clean | yes | spaced_retrieval: +0.078; massed_restudy: -0.049 | ablation-specs section 1, arm (i): retrieval-independent learning (not yet in consolidate.ABLATIONS) |
| no_item_memory | clean | yes | spaced_retrieval: +0.064; massed_restudy: -0.035 | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |
| no_lesson_attachment | clean | yes | spaced_retrieval: +0.078; massed_restudy: -0.050 | clean_switches.py (ENC_FLOOR 1, BETA_LAMBDA 0): every lesson encoded, every half-life KC_HALF |
| no_anchor_encoding | incomplete | yes | spaced_retrieval: +0.060; massed_restudy: -0.040 | rival_coupling_cc.install AE 0 (discrimination v2): a PARTIAL lesson-attachment arm (only the between-learner variation in anchoring removed; mean kept), not a coupling ablation |
| no_quitting | sensitivity | NO | spaced_retrieval: +0.057; massed_restudy: -0.052 | this evaluator's dose check: quit chance ~0 everywhere (Q0 -50), so every arm gets its planned practice (not a plausible world: shown, never counted in a range); separates a design's effect from practice lost to quitting (restudy cannot quit at all) |

## Alignment checker (principles/check_alignment.py), per arm

One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle model-check states are not shown (this evaluator reads no pass/miss record).

**massed_practice** (massed_practice): 1 flags; not represented: none; asks about: anxiety
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university

**spaced_retrieval** (spaced_retrieval): 1 flags; not represented: none; asks about: anxiety
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university

**massed_restudy** (massed_restudy): 0 flags; not represented: none; asks about: nothing

## Mapping (spec field -> simulator)

| field | value | status | how | approximation |
|---|---|---|---|---|
| population.age_years | [8, 11] | maps | the world's learners are 8.5 at the start of year 1 and 10.5 at the end of year 2 (age() = 8.5 + 2 cycle + day/180); a mean age under 9.5 starts the design in year 1 (school day 46, target maths components 2 and 3), otherwise in year 2 (day 181, components 5 and 6) |  |
| population.subject | mathematics | maps | school mathematics -> the maths domain; other school subjects -> their domain (calibrated mainly on maths targets); anything else is out of range |  |
| population.setting | class_led | approximates | class_led: the world as built (classes of CLASS_SIZE 25, weekly teacher refutation, peers) | self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) |
| population.language_of_instruction | English | hole | no language in the model; recorded only |  |
| population.prior_attainment | mixed | approximates | novice: outputs on the bottom third of the cohort by general maths level at the design start; advanced: the top third; mixed: everyone. Every design also reports each third, so the answer's dependence on this field is shown | general maths level, not knowledge of THIS content |
| population.content_vs_grade | at | approximates | see content.difficulty_vs_population |  |
| population.prior_spread | wide (assumed) | approximates | wide: the cohort as built; narrow: outputs on the middle half by general maths level |  |
| population.cohort_size | large | approximates | fixed: CLASS_SIZE 25 (an infrastructure constant read at build and by board_chance) |  |
| population.ell_share | unknown (assumed) | hole |  |  |
| population.delayed_checks_planned | yes | maps | sets which checks the report leads with; the simulator computes the delayed checks either way |  |
| population.sequencing_control | system | approximates | system and teacher: the harness's fixed order |  |
| population.feedback_available | immediate | maps | read with the design's feedback lever |  |
| population.motivation_orientation | unknown (assumed) | approximates | the world's learners carry achievement-goal traits (mastery-approach, performance-approach); intrinsic -> outputs also shown for the top third by mastery-approach goal in maths | goal orientation is not intrinsic motivation; nothing in the model is undermined by rewards |
| population.task_interest | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stakes | low | hole | recorded for the checker; test effort in the world reads class incentive, not the design's stakes |  |
| population.goal_horizon | months | maps | picks the decision check: immediate -> immediate; weeks -> 7 days; months -> 30 days |  |
| population.stereotype_threat_context | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.anxiety | unknown (assumed) | hole | no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry |  |
| population.self_efficacy | unknown (assumed) | approximates | maths self-concept beta; high/low -> outputs also shown for the top/bottom third by beta | self-concept is not task self-efficacy; the PISA efficacy x demand moderator (level 3) is not in the response equation |
| population.reading_level | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| content.format | cr | maps | attempt(fmt='mc'|'cr') in practice; test_score(fmt=...) at checks |  |
| content.items_per_skill | 20 | approximates | practice draws from the world's ITEMS_PER_COMP (20) items per component | the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated |
| content.element_interactivity | low | approximates | not set: the components' own element counts (E_INNER) stand; recorded for the alignment checker | element interactivity is a property of the world's components, not settable per design |
| content.confusable | no | approximates | not set: neighbouring components' similarity (sim, up to SIM_MAX) stands; recorded for the checker | how confusable two skills are is drawn at build, not designed |
| arms.massed_practice.Teach | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.massed_practice.Block practice.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.massed_practice.Block practice.attempts_per_skill | up to 24 attempts in one session | approximates | effort is drawn once per session and falls by .05 per attempt slot, school_day's convention | school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on |
| arms.spaced_retrieval.Teach | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.spaced_retrieval.Spaced retrieval.sessions | days [0, 2, 7, 14] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.spaced_retrieval.Spaced retrieval.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.massed_restudy.Teach | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.massed_restudy.Block restudy.activity | restudy | approximates | evaluator workarounds.restudy: W.restudy on the target component (FAIL_LEARN x G_PRACTICE x ROLE_GAIN_FAIL of the gain, familiarity), plus W.update_stability(study=True) and last_seen on one practice item per learner, as p9_testing pairs them (W.restudy alone writes no item stability: code finding restudy-split) | restudy has no response time, no effort, no quitting and no attribution: its time on task and completion cannot be simulated. APPROXIMATION of the item store: which item is restudied (drawn as practice draws one) and that one restudy touches one item are the harness's choices, not a world rule |

## Holes for this design (19), by scope

### pack (3)

- **[APPROXIMATED LEVER] long-session-extrapolation** (importance 3; study): session_length: school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on Where: world.py school_day (tau - 0.05 * slot); evaluator evaluate.py practice(). Remedy: within-session fatigue and quitting by attempt position from an open log (e.g. ASSISTments or Eedi sessions at ages 8-11), then a session-length rule fitted to it
- **[APPROXIMATED LEVER] lesson-path-split** (importance 2; code fix): activity.lesson: world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable Where: world.py case_lesson vs lessons; evaluator workarounds.lesson. Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, the curriculum path, used for every design lesson; recorded as harness.lesson_path). give lessons() a targeted form (components and learners as arguments) so a design's lesson runs the attachment path the curriculum uses
- **[MISSING OUTPUT] restudy-no-time** (importance 2; code fix): activity.restudy: restudy has no response time, no effort, no quitting and no attribution: its time on task and completion cannot be simulated. APPROXIMATION of the item store: which item is restudied (drawn as practice draws one) and that one restudy touches one item are the harness's choices, not a world rule Where: world.py restudy (no rt, no tau). Remedy: give restudy a duration and an effort draw (as attempt has) so retrieval-vs-restudy designs can be compared on time and completion

### population (5)

- **[DEFAULTED POPULATION FIELD] default-anxiety** (importance 1; external data): population.anxiety unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-ell-share** (importance 1; external data): population.ell_share unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-motivation** (importance 1; study): population.motivation_orientation unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: only matters with extrinsic features (leaderboards, points); measure the moderator first (board moderator-motivation, level 1)
- **[DEFAULTED POPULATION FIELD] default-prior-spread** (importance 1; external data): population.prior_spread unknown; defaulted to 'wide' (the simulated cohort as built), marked assumed Where: evaluator/levers.yaml population. Remedy: class-level spread norms by age band (e.g. TIMSS G4 within-class SD)
- **[DEFAULTED POPULATION FIELD] default-self-efficacy** (importance 1; external data): population.self_efficacy unknown; filled with 'unknown' (the cohort's own self-concept spread); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator

### output (6)

- **[WEAK MECHANISM] comparison-not-carried-by-its-lever** (importance 3; study): design a-spaced-retrieval: differences survive switching off the mechanism their evidence level is read from, so something else in the world carries them: immediate 'spaced_retrieval' vs 'massed_practice' under space_off (the older of two spacing rules off, the main one on): +0.060 against +0.055; immediate 'spaced_retrieval' vs 'massed_practice' under space_v7f (spacing off): +0.059 against +0.055; immediate 'massed_restudy' vs 'massed_practice' under no_retrieval_bonus (response-and-within-task-learning off): -0.106 against -0.089; immediate 'massed_restudy' vs 'massed_practice' under no_item_memory (item-memory off): -0.082 against -0.089; delayed_30 'spaced_retrieval' vs 'massed_practice' under space_off (the older of two spacing rules off, the main one on): +0.059 against +0.056; delayed_30 'spaced_retrieval' vs 'massed_practice' under space_v7f (spacing off): +0.064 against +0.056; delayed_30 'massed_restudy' vs 'massed_practice' under no_retrieval_bonus (response-and-within-task-learning off): -0.049 against -0.042; delayed_30 'massed_restudy' vs 'massed_practice' under no_item_memory (item-memory off): -0.035 against -0.042 Where: evaluator levers.yaml worlds. Remedy: decompose the difference (dose, effort, item memory, the lever's mechanism) before quoting its level; then test the carrying path, not the named one
- **[WEAK MECHANISM] weak:mech-effort-state** (importance 3; study): mech-effort-state (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a firmer effort target and rivals
- **[WEAK MECHANISM] weak:mech-memory-forgetting** (importance 3; study): mech-memory-forgetting (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a target separating memory-forgetting from spacing (flight 2 retention, half B)
- **[WEAK MECHANISM] weak:mech-observation-measurement** (importance 3; study): mech-observation-measurement (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation; TIMSS G4 item-response study
- **[WEAK MECHANISM] weak:mech-response-and-within-task-learning** (importance 3; study): mech-response-and-within-task-learning (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and rivals (xes3g5m study)
- **[WEAK MECHANISM] weak:synth-completion** (importance 3; study): synth-completion (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1

### world (2)

- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): world 'no_forgetting' (broken): ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range Where: consolidate.ABLATIONS / out/audit/ablation-specs-2026-11-11.md. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)
- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): observed in this design: under no_forgetting the arm 'massed_practice' still loses 0.048 proportion correct between the end-of-design check and 30 days later Where: world.py space (HALF_MAX cap), decay_to. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)

### code (3)

- **[CODE DEFECT] case-lesson-half-life** (importance 2; code fix): case_lesson (and refutation_lesson) leave a component's half-life at its build value KC_HALF, while lessons() sets KC_HALF exp(BETA_LAMBDA (A - ENC_MID)); a component taught through a harness forgets at a different base rate than one taught by the curriculum Where: world.py case_lesson vs lessons (w.half). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, lessons()'s body targeted (bit-identical to W.lessons), used for every design lesson). one lesson path with the attachment and half-life rule (see lesson-path-split)
- **[CODE DEFECT] test-score-ignores-item-table** (importance 2; code fix): test_score draws fresh item difficulties (0.3 component + .6 item SD) and never reads delta_item, so a check's difficulty cannot be set and practice items and check items come from different difficulty tables Where: world.py test_score (delta drawn inside). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.test_score_items: test_score's fixed form with each item's difficulty from the world's item table (delta_item), plus an offset argument; used for every check). a difficulty offset (or an item table) argument on test_score, draw-aligned at 0
- **[CODE DEFECT] restudy-split** (importance 1; code fix): restudy() trains the component and familiarity but not item stability; a harness must also call update_stability(study=True) (as p9_testing does) or restudied items carry no item memory Where: world.py restudy, update_stability. Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.restudy: W.restudy plus study stability on one practice item; an approximation (which item, one per restudy)). one restudy call that updates both stores

