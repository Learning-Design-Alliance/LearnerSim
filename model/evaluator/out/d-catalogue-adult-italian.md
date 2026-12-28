# Catalogue: Game-Based Mastery Learning for adult Italian vocabulary

**These are the learners of a 9-year-old's school year. LearnerSim has no learners aged 25 to 55 for word lists. The course asked for is self-paced, but this ran on days fixed beforehand, the same for every learner.**

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

## What LearnerSim can't tell you here, and what the research says

### game_based_mastery against one_session_drill

LearnerSim has no rule for two things in which these designs differ. The simulated differences further down cover only the rest: the days on which learners practise; how much they practise in a session.

**The research we could read doesn't settle it: points for finishing.** `game_based_mastery` gives points; `one_session_drill` gives none.

This is about points, badges, ranking lists and other game elements together. No review was found on points for finishing alone. There is research on these two, but what we could read doesn't settle which is better. Not all of the review's studies assigned learners by chance, and it doesn't say how many of these did. Learners may still have had this in front of them during the test, and the review doesn't say. If the game elements were gone by then, this would read: lean towards them. Motivation is another matter: once a reward for finishing was no longer on offer, learners went on by themselves less than those never offered one (-0.36 SD, 20 studies).

*What you can do:* Treat it as open. If it matters to you, try both and compare.

*Figures:* 13 papers (13 with adults), 13 experiments; time on the two sides not stated; tested on tests of knowledge; searched in 2017; put together by a published review, whose numbers two AI readers read here and no person has checked. Six of the review's studies, of all ages together, assigned learners by chance; it gives no such size for adults. Another review, of badges alone, doesn't say how learners were assigned. In a trial with 82 students, all the game elements together were clearly ahead; by its own tests, neither points alone nor badges alone were. On motivation: the likely range is -0.50 to -0.22; what learners said of their interest hardly differed (-0.03, -0.18 to +0.13). Most of those rewards were money or things, and other researchers find no such harm for tasks that learners don't care for to begin with. Sources: 10.1007/s10648-019-09498-w, 10.23095/ETI.2022.23.2.207, 10.1007/s40692-025-00366-x, 10.1037/0033-2909.125.6.627, 10.1007/BF03392017.

**Too little research to say: a public leaderboard.** `game_based_mastery` has one; `one_session_drill` has none.

We looked and found no experiment on these two that we could read and count. Nearest, and not enough to go by: three experiments with college students scored the very quizzes that made the ranking, and gave no test of their own. In four others, college students were told their own rank in private, which is no leaderboard; no clear lead or loss is shown on their exams or marks. The one experiment that gave a test of its own is with third graders.

*What you can do:* Treat it as open. If it matters to you, try both and compare.

*Figures:* none; searched in 2026 by one AI reader, not yet checked by a second. Named above: 10.1007/s10639-022-10983-z, 10.4018/jgim.350465, 10.1093/ej/ueab043, 10.26300/za71-7x46, 10.1371/journal.pone.0231548, 10.1287/mnsc.2018.3131, 10.1016/j.jebo.2021.04.004.

*How to read the figures.* A line of 100: picture 100 learners in order of their score; 9 places ahead means that the learner in the middle moves up past 9 others. This is worked out from SD (standard deviation), the scale researchers use, and assumes bell-shaped scores. 0.2 SD is often called small, 0.5 middling, 0.8 large. Likely range: where the real average probably lies (a 95% interval).

Design `d-catalogue-adult-italian`; engine facts; reference arm `one_session_drill`. Run: N 400 learners, spent seeds [0, 1, 2], 4 worlds, 12 jobs, 4 CPU seconds.
Harness v1 (12 Nov 2026): lesson path curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py lesson); case_lesson is not used; checks workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table; restudy workarounds.restudy: W.restudy plus one practice item's study stability (approximation); hints off workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True. Each works around a world.py defect (hole log: worked around in evaluator, fix belongs in world.py).

**OUT OF RANGE (age, domain): every output below is an extrapolation at level 0. It shows what the machinery does, not what these learners would do.**

Distance from the calibrated range (an uncertainty, not an interval): age, 44 years above the calibrated ages 8-11 at the far end, midpoint 29 years out, 100% of the asked ages outside; domain tier 2 of 3: the fact paradigm (item memory only; not validated for this content). Interim rule (fix-queue row 107): a design outside the calibrated range is run, capped at level 0, and reports its distance from the range per axis; the distance grades the extrapolation and is not converted into an interval (no source sizes it); builds that remove it: row 48 (age), hole facts-paradigm-proxy (domain).

Assumed (defaults, each in the hole log):
- content_vs_grade = unknown (assumed at grade when not given)
- prior_spread = unknown (the simulated cohort as built)
- ell_share = unknown (not represented)
- anxiety = unknown (not represented)

Decision check (from the goal horizon): **delayed_30**.

## Outputs by arm

**These are the learners of a 9-year-old's school year. LearnerSim has no learners aged 25 to 55 for word lists. The course asked for is self-paced, but this ran on days fixed beforehand, the same for every learner.**

Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute value rests on (evaluator/levels.yaml).

| output | arm | base | seed SD | range | level |
|---|---|---:|---:|---|:-:|
| immediate | one_session_drill | 0.319 | 0.001 | 0.205 to 0.373 | 0 |
| immediate | game_based_mastery | 0.869 | 0.001 | 0.686 to 0.869 | 0 |
| delayed_7 | one_session_drill | 0.261 | 0.001 | 0.169 to 0.309 | 0 |
| delayed_7 | game_based_mastery | 0.679 | 0.001 | 0.458 to 0.683 | 0 |
| delayed_30 | one_session_drill | 0.175 | 0.001 | 0.116 to 0.210 | 0 |
| delayed_30 | game_based_mastery | 0.655 | 0.000 | 0.402 to 0.672 | 0 |
| practice_accuracy | one_session_drill | 0.869 | 0.001 | 0.687 to 0.869 | 0 |
| practice_accuracy | game_based_mastery | 0.800 | 0.000 | 0.677 to 0.800 | 0 |

## Comparisons with the reference arm

**These are the learners of a 9-year-old's school year. LearnerSim has no learners aged 25 to 55 for word lists. The course asked for is self-paced, but this ran on days fixed beforehand, the same for every learner.**

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign and, on the three test scores, is at least half a percentage point (0.005). "Unsure" beside a direction: the base world names it, and at least one counted world doesn't share it by that rule. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|
| immediate | game_based_mastery vs one_session_drill | +0.550 | higher | +0.482 to +0.583 | 100% | 0 |
| delayed_7 | game_based_mastery vs one_session_drill | +0.418 | higher | +0.290 to +0.440 | 100% | 0 |
| delayed_30 | game_based_mastery vs one_session_drill | +0.480 | higher | +0.286 to +0.480 | 100% | 0 |
| practice_accuracy | game_based_mastery vs one_session_drill | -0.070 | lower | -0.071 to -0.010 | 100% | 0 |

**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is not a confidence interval, and it is **likely to be too narrow**: there are few versions, chosen by hand, and settings we didn't try could give a smaller or a larger difference.

**These designs aren't compared at equal time.** Each side does the tries it asks for. In this report in word lists nothing takes time, neither recall nor rereading. Real learners may need more time for one than for the other, so don't read a lead here as a lead for the same minutes of study.

**When a test score isn't marked unsure.** Every version that we ran then puts the same design ahead by at least half a percentage point. That is a fifth of one question on a test of 40; a smaller difference is no reason to choose a design. The other numbers have no such least size: there every version only has to point the same way.

## Worlds

**These are the learners of a 9-year-old's school year. LearnerSim has no learners aged 25 to 55 for word lists. The course asked for is self-paced, but this ran on days fixed beforehand, the same for every learner.**

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes | game_based_mastery: +0.480 | world.py defaults at HEAD |
| g_stab_low | parameter | yes | game_based_mastery: +0.437 | FACT_G_STAB / 2 (judgement; the fact engine's success growth scale) |
| g_stab_high | parameter | yes | game_based_mastery: +0.462 | FACT_G_STAB x 2 (judgement; the fact engine's success growth scale) |
| no_item_memory | clean | yes | game_based_mastery: +0.286 | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |

## Alignment checker (principles/check_alignment.py), per arm

One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle model-check states are not shown (this evaluator reads no pass/miss record).

**one_session_drill** (one_session_drill): 2 flags; not represented: none; asks about: anxiety
- [at_risk] retrieval-practice / retrieval-learner-order (level 1): left alone most learners reread rather than test themselves; quizzes must be built in
- [at_risk] retrieval-practice / retrieval-novice-fail (level 1): learners who fail most recall attempts gain little; give a brief study pass or cues first so most attempts succeed

**game_based_mastery** (game_based_mastery): 7 flags; not represented: feedback-timing; asks about: anxiety
- [violated] competition-leaderboards / lb-intrinsic (level 1): expected rewards for doing an interesting task undermine later free-choice motivation (d about -0.28 to -0.40 by contingency)
- [at_risk] mastery-learning / mastery-self-paced (level 1): self-paced mastery lowers completion; add deadlines or pacing support
- [at_risk] retrieval-practice / retrieval-learner-order (level 1): left alone most learners reread rather than test themselves; quizzes must be built in
- [at_risk] retrieval-practice / retrieval-novice-fail (level 1): learners who fail most recall attempts gain little; give a brief study pass or cues first so most attempts succeed
- [at_risk] spacing / spacing-learner-order (level 1): left to choose, learners mass their study and judge massing better; the spacing has to be scheduled by the course or software
- [at_risk] competition-leaderboards / lb-intrinsic-ranking (level 0): an extrinsic, comparative feature on a self-motivated population (roadmap narrative check); the wiki holds no claim comparing a public leaderboard with private progress
- [at_risk] mastery-learning / mastery-not-cumulative (level 0): the relationship is stated for cumulative units where later units depend on earlier ones; independent facts gain less from gating
- tension mastery-learning vs spacing (level 0): mastery gates advance until a criterion is met, concentrating practice in the current unit (massing); spacing wants the same practice spread across later sessions. Both compete for a fixed practice budget (roadmap section 9).

## Mapping (spec field -> simulator)

| field | value | status | how | approximation |
|---|---|---|---|---|
| population.age_years | [25, 55] | maps | the world's learners are 8.5 at the start of year 1 and 10.5 at the end of year 2 (age() = 8.5 + 2 cycle + day/180); a mean age under 9.5 starts the design in year 1 (school day 46, target maths components 2 and 3), otherwise in year 2 (day 181, components 5 and 6) |  |
| population.subject | Italian vocabulary (second language) | maps | school mathematics -> the maths domain; other school subjects -> their domain (calibrated mainly on maths targets); anything else is out of range |  |
| population.setting | self_paced | approximates | class_led: the world as built (classes of CLASS_SIZE 25, weekly teacher refutation, peers) | self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) |
| population.language_of_instruction | Italian | hole | no language in the model; recorded only |  |
| population.prior_attainment | novice | approximates | novice: outputs on the bottom third of the cohort by general maths level at the design start; advanced: the top third; mixed: everyone. Every design also reports each third, so the answer's dependence on this field is shown | general maths level, not knowledge of THIS content |
| population.content_vs_grade | unknown (assumed) | approximates | see content.difficulty_vs_population |  |
| population.prior_spread | unknown (assumed) | approximates | wide: the cohort as built; narrow: outputs on the middle half by general maths level |  |
| population.cohort_size | one_to_one | approximates | fixed: CLASS_SIZE 25 (an infrastructure constant read at build and by board_chance) |  |
| population.ell_share | unknown (assumed) | hole |  |  |
| population.delayed_checks_planned | yes | maps | sets which checks the report leads with; the simulator computes the delayed checks either way |  |
| population.sequencing_control | learner | approximates | system and teacher: the harness's fixed order |  |
| population.feedback_available | immediate | maps | read with the design's feedback lever |  |
| population.motivation_orientation | intrinsic | approximates | the world's learners carry achievement-goal traits (mastery-approach, performance-approach); intrinsic -> outputs also shown for the top third by mastery-approach goal in maths | goal orientation is not intrinsic motivation; nothing in the model is undermined by rewards |
| population.task_interest | interesting | hole | recorded for the checker |  |
| population.stakes | low | hole | recorded for the checker; test effort in the world reads class incentive, not the design's stakes |  |
| population.goal_horizon | months | maps | picks the decision check: immediate -> immediate; weeks -> 7 days; months -> 30 days |  |
| population.stereotype_threat_context | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.anxiety | unknown (assumed) | hole | no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry |  |
| population.self_efficacy | high | approximates | maths self-concept beta; high/low -> outputs also shown for the top/bottom third by beta | self-concept is not task self-efficacy; the PISA efficacy x demand moderator (level 3) is not in the response equation |
| population.reading_level | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| content.content_type | word_lists | approximates | word lists and verbal facts run in the fact paradigm (patterns._facts: recall from item memory only, FSRS stability; a TYPING component's 20 items as facts) | facts are not school maths components: no schedule-level spacing rule, no response time, no quitting, no affect |
| content.format | cr | maps | attempt(fmt='mc'|'cr') in practice; test_score(fmt=...) at checks |  |
| content.items_per_skill | 20 | approximates | practice draws from the world's ITEMS_PER_COMP (20) items per component | the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated |
| content.confusable | no | approximates | not set: neighbouring components' similarity (sim, up to SIM_MAX) stands; recorded for the checker | how confusable two skills are is drawn at build, not designed |
| arms.game_based_mastery.Game-Based Mastery Learning (e.g., Duolingo Pattern) (catalogue defaults).sessions | days [0, 1, 3, 7, 14] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.game_based_mastery.Game-Based Mastery Learning (e.g., Duolingo Pattern) (catalogue defaults).features.points_for_completion | True | hole |  |  |
| arms.game_based_mastery.Game-Based Mastery Learning (e.g., Duolingo Pattern) (catalogue defaults).social.leaderboard | True | approximates | World.board = True on the branch for the design window | the board acts only on OPTIONAL curriculum practice volume, through the class's peer norm (VIS_COST x hide x chance of being on the board, VIS_PAP for performance-approach learners off it); it ranks all-subject accuracy, not the design's items; it has no self-concept, anxiety, competition or reward channel, so it cannot move the design's own outcomes except through coupling |

## Holes for this design (19), by scope

### pack (3)

- **[UNMAPPED LEVER] no-reward-contingency** (importance 2; study): social.points_for_completion = True: no lever in the simulator Where: no code (principles.yaml competition-leaderboards: no contingency, no undermining). Remedy: points, badges and streaks need a reward-contingency lever (and undermining for intrinsic learners); source first, a field A/B test second
- **[APPROXIMATED LEVER] leaderboard-volume-only** (importance 3; study): social.leaderboard: the board acts only on OPTIONAL curriculum practice volume, through the class's peer norm (VIS_COST x hide x chance of being on the board, VIS_PAP for performance-approach learners off it); it ranks all-subject accuracy, not the design's items; it has no self-concept, anxiety, competition or reward channel, so it cannot move the design's own outcomes except through coupling Where: world.py school_day (w.board), board_chance. Remedy: a randomised leaderboard trial at ages 8-11 with achievement, self-concept and anxiety outcomes; then a comparison channel from the board into self-concept
- **[APPROXIMATED LEVER] facts-paradigm-proxy** (importance 2; code fix): word-list content runs in the fact paradigm (item memory only): the schedule acts through FSRS stability (item-memory), not the component spacing rule; nothing in it times, quits or feels Where: patterns.py _facts, _retrieve; world.py update_stability. Remedy: a vocabulary/fact domain with response times, effort and quitting, calibrated on an open spaced-repetition log (e.g. Duolingo half-life regression data) at the target ages

### pattern (1)

- **[APPROXIMATED LEVER] catalogue-defaults** (importance 2; study): arm 'game_based_mastery' is the catalogue pattern 'Game-Based Mastery Learning (e.g., Duolingo Pattern)', which names principles, not a schedule or dose; defaults used: mastery-learning->mastery={'criterion': 0.8, 'window': 4, 'max_attempts': 12}; retrieval-practice->activity=retrieval; spacing->sessions=[0, 1, 3, 7, 14]; competition-leaderboards->social={'leaderboard': True}; competition-leaderboards->features=['public_ranking', 'points_for_completion']; feedback-timing->feedback={'type': 'immediate_correct', 'timing': 'immediate'}; attempts_per_skill=3 (no principle sets it) Where: evaluator/levers.yaml catalogue_defaults. Remedy: give each catalogue pattern a default dose and schedule from its sources (or from existing packs), so a pattern compiles without guessed parameters

### population (12)

- **[UNMAPPED LEVER] anxiety-moderator-missing** (importance 3; code fix): the design uses public_ranking, which population.anxiety moderates; no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry Where: world.py (no state). Remedy: add an anxiety state with the measured PISA anxiety x demand and omission moderators (level 3, one source), and an anxiety output
- **[UNMAPPED LEVER] learner-sequencing-not-represented** (importance 2; code fix): population.sequencing_control = learner: system and teacher: the harness's fixed order Where: evaluator/levers.yaml population. Remedy: learner-chosen order (choice.py, v7q5) registered as a mechanism
- **[UNMAPPED LEVER] population-settings-not-read-by-fact-engine** (importance 2; code fix): population settings {'subset': 'bottom_third'} (from prior_attainment, content_vs_grade or prior_spread) on a fact-engine design: run_facts reads the whole class on items new to every learner and scales no maths knowledge, so outputs are on everyone, not the subset asked for Where: evaluator/evaluate.py run_facts. Remedy: a fact or vocabulary domain with learner-level prior knowledge of the items (hole facts-paradigm-proxy; fix-queue row 107)
- **[UNMAPPED LEVER] language-not-represented** (importance 1; external data): population.language_of_instruction = Italian: no language in the model; recorded only Where: evaluator/levers.yaml population. Remedy: language of instruction has no channel; ELL and reading-load effects need a measured moderator first (board: moderator-reading-language, level 1)
- **[APPROXIMATED LEVER] self-paced-not-represented** (importance 2; code fix): population.setting = self_paced: self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) Where: evaluator/levers.yaml population. Remedy: register choice.py's learner-choice model as a mechanism and give the world a no-class setting
- **[APPROXIMATED LEVER] class-size-fixed** (importance 1; code fix): population.cohort_size = one_to_one: fixed: CLASS_SIZE 25 (an infrastructure constant read at build and by board_chance) Where: evaluator/levers.yaml population. Remedy: run small classes as a build-time setting and check board_chance and class norms still mean what they say
- **[DEFAULTED POPULATION FIELD] default-content-level** (importance 2; study): population.content_vs_grade unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: ask; the evaluator cannot bound it
- **[DEFAULTED POPULATION FIELD] default-anxiety** (importance 1; external data): population.anxiety unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-ell-share** (importance 1; external data): population.ell_share unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-prior-spread** (importance 1; external data): population.prior_spread unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: class-level spread norms by age band (e.g. TIMSS G4 within-class SD)
- **[OUT-OF-RANGE] out-of-range-age** (importance 3; code fix): ages 25-55 lie outside the simulator's calibrated range 8-11 (44 years above the calibrated ages 8-11 at the far end, midpoint 29 years out, 100% of the asked ages outside; reported as range_uncertainty.age) Where: world.py age(); mechanisms.yaml age-development (level 1). Remedy: build an age within the grade, then the sources' own ages (fix-queue row 48, gap G7; dossier: age-development, rank 29); until then the design runs capped at level 0 and reports its distance from ages 8-11 as range_uncertainty.age (row 107)
- **[OUT-OF-RANGE] out-of-range-domain** (importance 3; code fix): subject 'Italian vocabulary (second language)' is not school maths (domain tier 2 of 3: the fact paradigm (item memory only; not validated for this content); reported as range_uncertainty.domain) Where: world.py domains (maths, science, verbal, history taught; chess, typing isolated). Remedy: build a fact or vocabulary domain with response times, effort and quitting, calibrated on an open spaced-repetition log at the target ages (hole facts-paradigm-proxy; fix-queue row 107); until then the fact-memory proxy (patterns._facts) runs, capped at level 0, and the design reports its domain tier as range_uncertainty.domain

### output (3)

- **[MISSING OUTPUT] no-completion-output** (importance 2; code fix): output 'completion' was asked for and the simulator cannot produce it in the fact paradigm Where: patterns.py _facts. Remedy: the fact paradigm has no response time, effort or quitting
- **[MISSING OUTPUT] no-motivation-output** (importance 2; study): output 'motivation' was asked for and the simulator cannot produce it Where: world.py (no state for it). Remedy: value and expectancy forms are screened, not adopted (board synth-motivation, level 1); value-achievement needs an ablation and a held-out row
- **[MISSING OUTPUT] no-time_on_task_min-output** (importance 2; code fix): output 'time_on_task_min' was asked for and the simulator cannot produce it in the fact paradigm Where: patterns.py _facts. Remedy: the fact paradigm has no response time, effort or quitting

