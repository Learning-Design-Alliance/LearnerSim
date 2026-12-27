# Single pack: teach then six knowledge checks per skill, one sitting (ages 9-10)

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

Design `e-single-pack-retrieval`; engine component; reference arm `pack`. Run: N 400 learners, spent seeds [0, 1, 2], 10 worlds, 30 jobs, 31 CPU seconds.
Simulated start: year 2, school day 181; target maths components [5, 6].
Harness v1 (12 Nov 2026): lesson path curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py lesson); case_lesson is not used; checks workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table; restudy workarounds.restudy: W.restudy plus one practice item's study stability (approximation); hints off workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True. Each works around a world.py defect (hole log: worked around in evaluator, fix belongs in world.py).

Assumed (defaults, each in the hole log):
- prior_attainment = mixed (the simulated cohort as built (world.build); no TIMSS/PISA/ECLS-K norm is mapped onto it yet)
- prior_spread = wide (the simulated cohort as built)
- ell_share = unknown (not represented)
- motivation_orientation = unknown (narrative: no check run when unknown (roadmap section 3))
- anxiety = unknown (not represented)
- self_efficacy = unknown (the cohort's own self-concept spread)

Decision check (from the goal horizon): **delayed_7**.

## Outputs by arm

Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute value rests on (evaluator/levels.yaml).

| output | arm | base | seed SD | range | level |
|---|---|---:|---:|---|:-:|
| immediate | pack | 0.506 | 0.072 | 0.482 to 0.555 | 1 |
| delayed_7 | pack | 0.490 | 0.068 | 0.468 to 0.533 | 1 |
| delayed_30 | pack | 0.461 | 0.061 | 0.446 to 0.498 | 1 |
| practice_accuracy | pack | 0.690 | 0.022 | 0.555 to 0.713 | 1 |
| time_on_task_min | pack | 2.5 | 0.1 | 2.0 to 3.4 | 1 |
| completion | pack | 0.772 | 0.016 | 0.688 to 0.793 | 1 |
| disengaged_share | pack | 0.111 | 0.002 | 0.108 to 0.129 | 1 |
| misconception_errors | pack | 0.477 | 0.013 | 0.430 to 0.499 | 2 |

## Comparisons with the reference arm

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign. "Unsure" beside a direction: the base world names it, and at least one other counted world doesn't share it. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|

**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is not a confidence interval. There are few versions, chosen by hand. Every design for skills is run with more and with less mental load, with skills that are less alike, and with rereading that teaches more. That is because the simulated school year before your design depends on those settings too, even when the design itself doesn't. For the first two, how far to move the setting is our judgement. For rereading, the figure was measured for something else: what learners gain from seeing the answer after they fail to remember it.

## Worlds

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes |  | world.py defaults at HEAD |
| no_retrieval_bonus | clean | yes |  | ablation-specs section 1, arm (i): retrieval-independent learning (not yet in consolidate.ABLATIONS) |
| no_item_memory | clean | yes |  | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |
| no_lesson_attachment | clean | yes |  | clean_switches.py (ENC_FLOOR 1, BETA_LAMBDA 0): every lesson encoded, every half-life KC_HALF |
| no_anchor_encoding | incomplete | yes |  | rival_coupling_cc.install AE 0 (discrimination v2): a PARTIAL lesson-attachment arm (only the between-learner variation in anchoring removed; mean kept), not a coupling ablation |
| load_low | parameter | yes |  | E_INNER / 2 (judgement) |
| load_high | parameter | yes |  | E_INNER x 2 (judgement) |
| alike_low | parameter | yes |  | D1_SIM_MAX .25, from 1 (judgement; the default is the top of its range) |
| reread_high | parameter | yes |  | FAIL_LEARN 1.3, from .5 (Kornell, Hays & Bjork 2009 and Rowland 2014, for a failed recall with the answer shown, not for rereading; the default is the bottom of its range) |
| no_quitting | sensitivity | NO |  | this evaluator's dose check: quit chance ~0 everywhere (Q0 -50), so every arm gets its planned practice (not a plausible world: shown, never counted in a range); separates a design's effect from practice lost to quitting (restudy cannot quit at all) |

## Alignment checker (principles/check_alignment.py), per arm

One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle model-check states are not shown (this evaluator reads no pass/miss record).

**pack** (pack): 3 flags; not represented: none; asks about: anxiety, prior_attainment, self_efficacy, stereotype_threat_context
- [at_risk] feedback-type / fbtype-children-ability-praise (level 1): for primary-age children praise the strategy or the work, never ability
- [at_risk] retrieval-practice / retrieval-no-delayed-check (level 1): the benefit is on a delayed test; with no delayed check it is never observed and restudy can look as good
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university

## Mapping (spec field -> simulator)

| field | value | status | how | approximation |
|---|---|---|---|---|
| population.age_years | [9, 10] | maps | the world's learners are 8.5 at the start of year 1 and 10.5 at the end of year 2 (age() = 8.5 + 2 cycle + day/180); a mean age under 9.5 starts the design in year 1 (school day 46, target maths components 2 and 3), otherwise in year 2 (day 181, components 5 and 6) |  |
| population.subject | mathematics | maps | school mathematics -> the maths domain; other school subjects -> their domain (calibrated mainly on maths targets); anything else is out of range |  |
| population.setting | class_led | approximates | class_led: the world as built (classes of CLASS_SIZE 25, weekly teacher refutation, peers) | self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) |
| population.language_of_instruction | English | hole | no language in the model; recorded only |  |
| population.prior_attainment | mixed (assumed) | approximates | novice: outputs on the bottom third of the cohort by general maths level at the design start; advanced: the top third; mixed: everyone. Every design also reports each third, so the answer's dependence on this field is shown | general maths level, not knowledge of THIS content |
| population.content_vs_grade | at | approximates | see content.difficulty_vs_population |  |
| population.prior_spread | wide (assumed) | approximates | wide: the cohort as built; narrow: outputs on the middle half by general maths level |  |
| population.cohort_size | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.ell_share | unknown (assumed) | hole |  |  |
| population.delayed_checks_planned | no | maps | sets which checks the report leads with; the simulator computes the delayed checks either way |  |
| population.sequencing_control | system | approximates | system and teacher: the harness's fixed order |  |
| population.feedback_available | immediate | maps | read with the design's feedback lever |  |
| population.motivation_orientation | unknown (assumed) | approximates | the world's learners carry achievement-goal traits (mastery-approach, performance-approach); intrinsic -> outputs also shown for the top third by mastery-approach goal in maths | goal orientation is not intrinsic motivation; nothing in the model is undermined by rewards |
| population.task_interest | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stakes | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.goal_horizon | weeks | maps | picks the decision check: immediate -> immediate; weeks -> 7 days; months -> 30 days |  |
| population.stereotype_threat_context | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.anxiety | unknown (assumed) | hole | no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry |  |
| population.self_efficacy | unknown (assumed) | approximates | maths self-concept beta; high/low -> outputs also shown for the top/bottom third by beta | self-concept is not task self-efficacy; the PISA efficacy x demand moderator (level 3) is not in the response equation |
| population.reading_level | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| content.format | mc | maps | attempt(fmt='mc'|'cr') in practice; test_score(fmt=...) at checks |  |
| content.mc_options | 4 | approximates | test_score(options=n) at checks | practice items keep the world's option layout (response.py), whatever the spec says |
| content.items_per_skill | 6 | approximates | practice draws from the world's ITEMS_PER_COMP (20) items per component | the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated |
| arms.pack.practice-pack: Teaching page | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.pack.practice-pack: Knowledge checks.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.pack.practice-pack: Knowledge checks.feedback.type | explanation | approximates | attempt(feedback='elaborated'), run as correct-answer feedback, so the two give every learner the same result by construction: read a comparison of them as unknown, not as a finding of no difference. On the practised questions themselves no difference is shown (Butler, Godbole & Marsh 2013, Exp. 1: .62 vs .66, t < 1, p. 292) | the gain on new questions has no channel. In print an explained answer teaches more: +.17 SD over 13 papers (95% interval .03 to .30), with a wide spread between results (.23). At about the same time on task it is +.33 (.13 to .53), from four papers, all with adults or college students; six of those ten experiments are one paper's. For school pupils one explanation makes the next maths problem 1 to 4 percentage points more likely to be right in three large trials by one research group; two smaller studies found no gain. Unknown: how many explanations it takes, what a set of them gives school pupils, and whether the gain lasts. An option, off by default, counts the explanation as a short worked example for ages 8 to 11 in school maths; with it on, every comparison is marked as an assumption |
| arms.pack.practice-pack: Knowledge checks.attempts_per_skill | up to 12 attempts in one session | approximates | effort is drawn once per session and falls by .05 per attempt slot, school_day's convention | school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on |

## Holes for this design (17), by scope

### pack (4)

- **[APPROXIMATED LEVER] long-session-extrapolation** (importance 3; study): session_length: school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on Where: world.py school_day (tau - 0.05 * slot); evaluator evaluate.py practice(). Remedy: within-session fatigue and quitting by attempt position from an open log (e.g. ASSISTments or Eedi sessions at ages 8-11), then a session-length rule fitted to it
- **[APPROXIMATED LEVER] lesson-path-split** (importance 2; code fix): activity.lesson: world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable Where: world.py case_lesson vs lessons; evaluator workarounds.lesson. Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, the curriculum path, used for every design lesson; recorded as harness.lesson_path). give lessons() a targeted form (components and learners as arguments) so a design's lesson runs the attachment path the curriculum uses
- **[APPROXIMATED LEVER] no-elaborated-feedback** (importance 2; study): feedback.explanation: the gain on new questions has no channel. In print an explained answer teaches more: +.17 SD over 13 papers (95% interval .03 to .30), with a wide spread between results (.23). At about the same time on task it is +.33 (.13 to .53), from four papers, all with adults or college students; six of those ten experiments are one paper's. For school pupils one explanation makes the next maths problem 1 to 4 percentage points more likely to be right in three large trials by one research group; two smaller studies found no gain. Unknown: how many explanations it takes, what a set of them gives school pupils, and whether the gain lasts. An option, off by default, counts the explanation as a short worked example for ages 8 to 11 in school maths; with it on, every comparison is marked as an assumption Where: world.py feedback_shows_answer; evaluate.py EXPLAINED_AS_STUDY (off). Remedy: a further independent study with school pupils at equal time on task, and an experiment that varies the number of explanations, tested at once and later on new questions; then a rule for the gain
- **[APPROXIMATED LEVER] items-per-skill-fixed** (importance 1; code fix): items_per_skill 6: the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated Where: world.py ITEMS_PER_COMP, short_item. Remedy: let a harness restrict short_item to the first n items of a component (draw-aligned) so item reuse can be designed

### population (6)

- **[DEFAULTED POPULATION FIELD] default-prior-attainment** (importance 2; external data): population.prior_attainment unknown; defaulted to 'mixed' (the simulated cohort as built (world.build); no TIMSS/PISA/ECLS-K norm is mapped onto it yet), marked assumed Where: evaluator/levers.yaml population. Remedy: map the cohort's level distribution onto age-band norms (TIMSS G4, ECLS-K:2011) so 'unknown' means a sourced distribution with a width
- **[DEFAULTED POPULATION FIELD] default-anxiety** (importance 1; external data): population.anxiety unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-ell-share** (importance 1; external data): population.ell_share unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-motivation** (importance 1; study): population.motivation_orientation unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: only matters with extrinsic features (leaderboards, points); measure the moderator first (board moderator-motivation, level 1)
- **[DEFAULTED POPULATION FIELD] default-prior-spread** (importance 1; external data): population.prior_spread unknown; defaulted to 'wide' (the simulated cohort as built), marked assumed Where: evaluator/levers.yaml population. Remedy: class-level spread norms by age band (e.g. TIMSS G4 within-class SD)
- **[DEFAULTED POPULATION FIELD] default-self-efficacy** (importance 1; external data): population.self_efficacy unknown; filled with 'unknown' (the cohort's own self-concept spread); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator

### output (5)

- **[WEAK MECHANISM] weak:mech-effort-state** (importance 3; study): mech-effort-state (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a firmer effort target and rivals
- **[WEAK MECHANISM] weak:mech-memory-forgetting** (importance 3; study): mech-memory-forgetting (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a target separating memory-forgetting from spacing (flight 2 retention, half B)
- **[WEAK MECHANISM] weak:mech-observation-measurement** (importance 3; study): mech-observation-measurement (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation; TIMSS G4 item-response study
- **[WEAK MECHANISM] weak:mech-response-and-within-task-learning** (importance 3; study): mech-response-and-within-task-learning (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and rivals (xes3g5m study)
- **[WEAK MECHANISM] weak:synth-completion** (importance 3; study): synth-completion (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1

### code (2)

- **[CODE DEFECT] case-lesson-half-life** (importance 2; code fix): case_lesson (and refutation_lesson) leave a component's half-life at its build value KC_HALF, while lessons() sets KC_HALF exp(BETA_LAMBDA (A - ENC_MID)); a component taught through a harness forgets at a different base rate than one taught by the curriculum Where: world.py case_lesson vs lessons (w.half). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, lessons()'s body targeted (bit-identical to W.lessons), used for every design lesson). one lesson path with the attachment and half-life rule (see lesson-path-split)
- **[CODE DEFECT] test-score-ignores-item-table** (importance 2; code fix): test_score draws fresh item difficulties (0.3 component + .6 item SD) and never reads delta_item, so a check's difficulty cannot be set and practice items and check items come from different difficulty tables Where: world.py test_score (delta drawn inside). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.test_score_items: test_score's fixed form with each item's difficulty from the world's item table (delta_item), plus an offset argument; used for every check). a difficulty offset (or an item table) argument on test_score, draw-aligned at 0

