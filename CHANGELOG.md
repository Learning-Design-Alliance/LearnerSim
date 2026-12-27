# LearnerSim changelog

Versions follow VERSIONING.md. Newest first. Each tagged version records the simulator commit, the release base's
digest, the fast tier's reference digest, the target registry's hash and the paper's release version and DOI.

## Unreleased

- **Patch: a design can say that its feedback is corrective, epistemic or feed forward** (`feedback.type` in `model/evaluator/compile.py`, `model/evaluator/evaluate.py`, `model/evaluator/dont_know.py`, `model/evaluator/levers.yaml`, `model/evaluator/SPEC.md`, `checks/test_dont_know.py`; no value, simulated number, band or target moves). Corrective says what went wrong and how to fix it, epistemic asks for the learner's reasons, feed forward says what to do next. LearnerSim has no rule for any of them. Corrective runs as the right answer, the other two as right or wrong only; each is logged as a hole, and the report says on every such side what runs in its place. It also says what research was found: one experiment on corrective feedback against the right answer, two against right or wrong only, and none on the other two kinds. An entry can now say that a search found no experiment.
- **Patch: the evaluator says what published research found on four more choices** (`research` in `model/evaluator/levers.yaml`, `model/evaluator/dont_know.py`, `model/evaluator/SPEC.md`, `checks/test_dont_know.py`; no value, simulated number, band or target moves). Told only right or wrong against shown the right answer; a problem before the teaching or the teaching first; a growth-mindset message or none; and, in word lists, kinds of words mixed or one kind at a time. They were reported as not looked up. An entry can now name its outcome, so that two outcomes stand side by side; a large review that doesn't say what rests on one paper gets no firm advice; and a shown difference whose whole likely range is within .20 standard deviations is called small, with advice to choose on other grounds. Being told right or wrong is feedback: for skills LearnerSim has no rule yet for what learners gain from it and runs it as if nothing were said, and the report now says so.
- **Patch: the evaluator says which kind of "don't know" it is** (new `model/evaluator/dont_know.py`, `research` in `model/evaluator/levers.yaml`, `model/evaluator/compile.py`, `model/evaluator/evaluate.py`, `model/evaluator/report.py`, `model/evaluator/SPEC.md`, the example reports in `model/evaluator/out/`, `model/lab/clone_lab.py`, new `checks/test_dont_know.py`; no value, simulated number, band or target moves). Where two designs differ in something LearnerSim has no rule for, the report now opens with what research says about it: the research can't tell them apart, there is too little of it, it shows a difference that is in none of the simulated numbers, or nobody here has looked, which is what everything without an entry gets. Each entry gives its size, range, papers and learners, and is refused when its numbers don't bear out its kind. First entries: feedback at once or later, explained or bare answers, right-or-wrong against nothing for skills, asking learners to explain, learners choosing, easy tasks first, and gaps of minutes. A design can now say the last three for a phase (`sequencing_control`, `difficulty_order`, `gap_minutes`); they change no run and are logged as holes.
- **Patch: an explained answer can be counted as a short worked example, off** (`EXPLAINED_AS_STUDY` in `model/evaluator/evaluate.py`, `model/evaluator/report.py`, `feedback.explanation` in `model/evaluator/levers.yaml`, new `checks/test_explained_as_study.py`; no value, model output, band or target moves). With `EVALUATOR_EXPLAINED_AS_STUDY=1`, a learner who reads an explanation also gets the gain LearnerSim already gives for studying without trying, and its time. No new number. Only for ages 8 to 11 in school maths; for adults and word lists nothing changes and the comparison can't be made. Every comparison made with it is marked as an assumption, at evidence level 0. It gives made-up pupils about 2.4 points on the next problem, where three large trials measured 1 to 4. A stricter reading would not build it yet: the pupils' trials come from two research groups, and two smaller ones found no gain. The rival, a new setting for each set of explained answers, is not built: no value fits both adults and pupils.
- **Patch: what is known about explained answers against bare answers is stated with its size and its gaps** (`feedback.explanation` in `model/evaluator/levers.yaml`; no value, model output, band or target moves). The text named one paper. It now gives the size over 13 papers, the size at the same time on task, what is known for school pupils and what is unknown. There is still no rule for it: the two kinds of feedback give the same result by construction, so a comparison of them is unknown.
- **Patch: the evaluator no longer prints a difference of 0 when two designs give every learner the same result** (new `model/evaluator/ties.py`, `model/evaluator/evaluate.py`, `model/evaluator/report.py`, `model/lab/clone_lab.py`, new `checks/test_ties.py`; no value, simulated number, band or target moves). An exact tie means that nothing in the model responds to what differs, or that the check cannot see it, and "+0.000" reads as a finding that the designs work equally well. The report now prints no size and no winner there, and says which of the two it is. Not caught: designs that nothing meaningful tells apart but that differ by a trace, through the clock or because skills of one subject lift each other (two topics in either order). They still get a size near 0.
- **Patch: "told only right or wrong" is no longer described as shown to be no better than nothing for skills** (comments in `model/world.py`, `feedback.kr` in `model/evaluator/levers.yaml`, the text of I2 in `checks/test_feedback_type.py`; no value, model output, band or target moves). The source is on recalled facts. For skills no size is known, so the two get the same result by construction, and a comparison of them is unknown.
- **Patch: added recall is also tested within one day** (`checks/test_fact_add.py`; no value, model output, band or target moves). With the switch `FACT_ADD` on, rereading a fact never adds more than recalling it the same day. If guessing adds nothing (`FACT_ADD_GUESS` 0), the two add the same once the fact has been tried that day and its memory strength is above about two days. Six more studies after six add .16 log-odds at the defaults, at most .20 while `FACT_ADD_RATIO` is .58 or less, and 3.1 at the top of both published ranges.
- **Fix: the theory notes no longer say that class differences are mostly who is in the class** (`model/page/theory.md`; no value, model output, band or target moves). The open data do not settle how much of the difference between classes is who is in them, and the two passages now say so.
- **Patch: the check on the flights' feature encoder is written from the feature definitions** (`model/flights/kt_check.py`, new `checks/test_kt_encoder.py`; no value, model output, band or target moves). `encode_by_counting` counts one learner's earlier answers one at a time, by skill, by item and in total, and must give the numbers `encode` gives. `encode` is unchanged.
- **Patch: what a group of mastery claims promises for a later day, off** (new `model/claim_return.py`, `checks/test_claim_return.py`; no value, model output, band or target moves). A claim says a skill is mastered as of today. `on_return` adds the average expected success if those learners came back after a given number of days, from the term for time away that E3 already fits and only its forecasts read. It answers for a group of 500 claims or more and gives no number for a single claim: an average can be right while its parts are not. Fit the term on your own learners, and check the average against their returns before quoting it. The term is fitted to how far forecasts missed after each length of absence, so it need not grow with the days away, and the average can be higher for a week than for a day. With fewer than 500 returns, chance alone leaves the share right uncertain by more than about .03, too much to check the average. Which claims are made does not change, and no model code calls it.
- **Fix: three descriptions of supporting proofs said more than the proofs show** (`formal/supports/README.md` sections 27 and 28, and comments in `ObservationTies.lean` and `RouteProvenance.lean`; two theorems added to `ObservationTies.lean`, no existing theorem or proof, value, model output, band or target moves). Section 27 said that reads of pairs of skills cannot certify that a skill needs either one of two prerequisites. That holds, and is proved, when some learners have mastered none of the three skills and some have mastered each combination of exactly two; if one of those four groups is empty, the pairs do certify it (also proved: `or_clause_pairwise_certified`). The two other corrections add conditions: the lag-one lemmas do not show that the matching autoregression's shock matrix is a covariance, and the ends of the interval for success with a scaffold but not without are proved attained only under stated conditions.
- **Fix: `R30_LAB_DAYS` is refused beside the default memory rule, because together they take the same gain away twice** (`model/world.py` `_check_memory_config`, new `checks/test_reread_never_harms.py`; no default, value, model output, band or target moves). The switch, off by default, makes what rereading teaches fade unless the skill is later recalled. The default rule (`G9`) already does that. With both on, a learner who reread a new skill and never recalled it ended .10 to .20 below where they began, after a gain of about .10. Such a world is now refused when it is built, with an error that says why. **If you turned the switch on, in any version, run it again without it.** Still open: with `G9` 0 the switch counts part of ordinary forgetting twice and leaves some learners .001 to .022 below their start, or up to .063 with a `DUR_FORM`. The new check runs rereading alone under every pair of forgetting switches; it names those cases as an open failure and finds no others. Diagnostics that set the switch on the default rule (`model/diag/row30_restudy.py`, parts of `model/diag/known_answers.py`) now stop with the error.
- **Patch: E3's filter works out fading only for the components being answered** (`model/estimator.py`, `model/e3_forgetting_laws.py`, `checks/test_e3_speed.py`; no value, model output, band or target moves). By default evidence fades at a component's next update, but the filter worked out the fade of every component a learner had practised, at every answer. On 600,000 made-up answers a read takes 1.5 s, down from 10, and a fit 43 s, down from 61. Every array is byte-identical.
- **Patch: each commit is tested once** (`.github/workflows/`; no value, model output, band or target moves). The tests ran twice for every commit of a pull request, once for the push and once for the pull request, and went on running after a newer commit replaced it. They now run on pull requests and on pushes to `dev` and `main`, and a newer commit on a pull request cancels the older one's run. Nothing on `dev` or `main` is cancelled, and every check keeps its name.
- **Patch: E3 says when it reads questions with the difficulties of others** (new `model/e3_item_bank.py`, `checks/test_e3_item_bank.py`; `run_filter(item_check=...)` in `model/estimator.py`; no value, model output, band or target moves). E3 learns how hard each question is from one group of learners and matches the numbers by the question's index. Every simulated world draws its own questions, so a model fitted in one world and used in another reads each question with some other question's difficulty, and nothing failed. `run_filter` now compares, question by question, the share of answers it expected to be right with the share that were, on answers given without help. If the spread is over .08 it warns; `item_check="refuse"` stops with an error and `"off"` skips the check. On made-up answers the spread is at most .05 with the right difficulties, also for learners one SD stronger, and at least .15 with another set's (20 seeds). To avoid the mistake, fit on some of a world's learners and read the rest.
- **Patch: the pattern run does less repeated work** (`model/world.py`, `model/open_tasks.py`, new `checks/test_world_speed.py`; no value, model output, band or target moves). A copy of the classroom copies each list of logged answers in one step, an answer's logit keeps the part that help and load do not move, index grids are built once, and the open-task search reads a solution's value from the table of all 1,024 that it already builds. A full run takes about 6% less time. Every output is byte-identical.
- **Patch: a pattern run can leave out the side experiments nobody asked for** (new `model/patterns_keep.py`, `checks/test_patterns_keep.py`; no value, model output, band or target moves). Fourteen of a run's experiments, each on its own copy of the classroom, are most of the days it simulates. Name the statistics you need and the experiments that write none of them are not run: about 40% of a full run's time when none of the fourteen is needed. Every other statistic equals the full run's exactly. `patterns.py` is unchanged.
- **Patch: a claim's chance of later success, fitted on a course's own later answers, off** (new `model/claim_layer.py`, `checks/test_claim_layer.py`; no value, model output, band or target moves). E3 prints the expected domain score. `ClaimLayer` prints the chance that the learner is right on a new item of the skill after a given number of days, from E3's print and a plain summary of the practice log, fitted on other learners' later answers. No model code uses it, and which claims are issued does not change. It is to be fitted and checked on each course's own learners; no ready-made weights come with it.
- **Patch: designs that start from the same classroom share it** (new `model/evaluator/start_worlds.py`, `model/evaluator/evaluate.py`, new `checks/test_start_worlds.py`; no value, model output, band or target moves). Most of an evaluator job is the school days before the design starts, and every design in one world, seed and size lived through the same ones again. `evaluate.py run` now simulates them once; a single job does so when `EVALUATOR_WORLDS` names a folder. A 400-learner job of three arms takes about 4.5 s on a shared classroom against 19 s. Every outcome of every learner is the same.
- **Patch: a reading of how much of a new skill is left some weeks after practice** (new `model/week_kept.py`, `checks/test_week_kept.py`; D0094; band review `model/reviews/2026-12-24-band-review-week-kept.md`). `KW_change` compares new questions five weeks and one week after practice for learners tested once, as Rohrer, Dedrick & Stershic 2015, Ebersbach & Barzagar Nazari 2020 and Rohrer & Taylor 2006 did; `KW_change_same` compares six weeks and one for the same learners tested twice without feedback, as Barzagar Nazari & Ebersbach 2019 did. Report-only: no default, output, registry band or target changes, and the pattern run does not call it.
- **Patch: E3 takes a third or more off a fit and two fifths or more off a read, with the same numbers** (`model/e3_core.py`, `model/e3_forgetting_laws.py`, new `checks/test_e3_speed.py`; no value, model output, band or target moves). The logistic function takes one exponential for a whole array, the ability step keeps the terms it has just worked out, the item fits form each shared product once, and ACT-R's forgetting looks only at components a learner has practised. Every array a calibration and a filter run return is byte-identical to the earlier code's under the defaults and eight options, on 24 made-up logs each. `python3 checks/test_e3_speed.py --bench` times both.
- **Patch: a constant's main source can be recorded as read in part** (`model/constants_registry.py`, `model/constants.yaml`, new `checks/test_constants_read_level.py`; no value, range, model output, band or target moves). The registry's check accepted `PARTIAL` only for the sources of a range, so three constants of added recall, `FACT_ADD_STUDY`, `FACT_ADD_RATIO` and `FACT_ADD_GUESS`, had to say `FULL` with a note that only the methods and results were read. They now say `PARTIAL`, and so does `KC_HALF`, whose entry already said that only the listed pages were read. Any word outside the five levels is still refused.
- **Patch: rereading a fact, or guessing it before the answer, can help recall, off** (`FACT_ADD`, default 0; `FACT_ADD_STUDY`, `FACT_ADD_RATIO`, `FACT_ADD_GUESS`; new `checks/test_fact_add.py`). By default, a second study of a fact on the same day changes nothing, and a wrong guess before the answer teaches no more than reading it. On, each time a fact's answer is in mind after the first (a study, a recall, or a failure with the answer shown), its recall gains log-odds, less each time; trying first gains more. The gain is on recall, not on how slowly the fact is forgotten, because one more study adds about the same after 30 seconds, a day and a week (Hopper & Huber 2019, https://doi.org/10.3758/s13421-019-00903-x; Butler & Roediger 2008, https://doi.org/10.3758/MC.36.3.604). `FACT_ADD_STUDY` is .86, range [.63, 1.13], with second graders at both ends (Toppino 1991, https://doi.org/10.3758/BF03197112). `FACT_ADD_RATIO` is .6, range [.3, .9], from one adult laboratory (Racsmány et al. 2020, https://doi.org/10.3758/s13421-020-01041-5). `FACT_ADD_GUESS` is .45, range [0, .9], from adults (Kornell, Hays & Bjork 2009, https://doi.org/10.1037/a0015729; Grimaldi & Karpicke 2012, https://doi.org/10.3758/s13421-011-0174-0): it holds for related material with the answer shown at once, and is 0 for unrelated pairs or a delayed answer. That a recall earns both gains is a modelling choice, not a measured size; without it a restudy could overtake a recall. No source read follows the gains past a week. Not fitted; no default, model output, band or target moves.
- **Patch: five doors for people outside the project** (`CONTRIBUTING.md`, `contributing/`, the issue and pull request forms, the site's Take part page; no value, model output, band or target moves). Question a mechanism, check the math, add a paper, add data or a summary, suggest an experiment: each has a form that needs no code, a worked example and a file to copy. `tools/check_my_change.py` runs only the checks the changed files need and says how to fix what fails. `tools/check_entries.py` checks the added files, each DOI against its registry included. `steward/summarize.py` makes a summary of private data that leaves out small groups. On a fork's pull request the name check covers file sizes and says so, since GitHub gives forks no secret; `contributing/TRIAGE.md` says how a maintainer finishes it. CI runs both tools and their tests (`checks/test_contributing.py`).
- **Patch: a short list of open issues, and tables for the rest** (new `contributing/backlog.yaml`, `contributing/BACKLOG.md`, `contributing/constant-order.txt`, `tools/backlog.py`, `checks/test_backlog.py`, `.github/workflows/backlog.yml`; `tools/issue_list.py`, `tools/load_issues.py`, the explorer and site pages; no value, model output, band or target moves). An issue stays open only when somebody could act on it now and acting would change a prediction, a decision or a contributor's way in. Each says why it matters, what done looks like, its size and where to start. Everything else the registries lack is a row in `contributing/open-issues.md`, where a constant's row now says what would source it and the constants the results lean on most come first. `tools/load_issues.py` opens only what the short list names and refuses a near-duplicate.
- **Target change: four tuned targets that repeat a held-out test are no longer scored** (`G1R_map`, `H1_bottom`, `H1_top`, `P1_gain`; `model/targets.yaml`, `model/targets-2.yaml`, `model/target_registry.py`, `model/score.py`, `model/diag/final_calibration.py`, `checks/fast-targets.yaml`, new `checks/test_repeats.py`; D0092; band review `model/reviews/2026-12-24-band-review-repeats-held-out.md`; no band, default or model output moves). They keep the role `tuned`, because constants were fitted to them, and are marked: not scored, and may not choose, size or refuse anything. Version 1.2.0's count of tuned findings inside their bands, 26 of 32, stands; without the three of these rows it holds it is 23 of 29. From 1.3.0 both are given. Three of the rows leave the fast tier, which now gates 13 targets.
- **Patch: the findings register, the theory notes and three review records state only what a published release states** (`model/findings.yaml`, `model/page/theory.md`, three files in `model/reviews/`; no value, model output, band or target moves). Each entry whose study is not yet published says so in place of its result, or beside the part that is published. What each entry bears on and what is to be done with it are kept.
- **Patch: a target whose study is not published says what is measured, not which way it came out** (`model/plain_names.yaml`, `model/targets-3.yaml`, `model/plain_names.py`, `checks/test_plain_names.py`; no value, model output, band or target moves). The plain entries of the open targets whose source is withheld are neutral, the explorer shows those entries, and four draft rows no longer quote estimates or verdicts; `plain_names.py --check` holds them to it, with planted faults. Also: CI fails on a stale component appendix; `model/OVERVIEW.md` no longer credits the pre-commit hook with checks it does not run; the three stale entries of `model/page/doc-sync.json` are read against the code again and refreshed.
- **Patch: a source search recorded for eighteen more constants, and one wider range** (`model/constants.yaml`; no value, model output, band or target moves). `BEL_SKIP`'s range is widened from .4-1.6 to .4-2.6 from two studies of truancy. `S0` and `RATE_B` gain a candidate range, kept as a rival. For the other fifteen the search is recorded and the range stays. Also a data request, `steward/requests/weekly-support`.
- **Patch: first or wider sources for the ranges of nine constants of goals, friends, help and value** (`model/constants.yaml`; no value, model output, band or target moves). Ranges changed: `GOAL_FAIL`, `GOAL_DECAY`, `GOAL_DOMAIN_SD`, `GOAL_CLIMATE`, `WA_SPREAD`, `PEER_SHARE`, `SOC_SD`, `PARENT_HELP` and `V8E5_OV`. `WA_SPREAD`'s value, .05, is above its new range [.003, .04] and is flagged. For twelve more the search is recorded and the range stays. For two of them what is measured is a joint limit, kept as a rival range: `AFF_SD` (4% to 11% of the differences in belonging lie between classes, 21% at most) and `SC_MAX` with `MIS_K` (experts still give 2% to 19% intuitive wrong answers). `VALUE_SD_G` and `VALUE_SD_D` are sourced as a ratio only. An AI model read the sources; another, which had not seen the values, set the ranges.
- **Patch: a slope inside each block of a test, and questions that share a stem, both off** (`BLOCK_SLOPE`, default 0, with `BLOCK_SLOPE_SD` and `BLOCK_ITEMS`, a rival of `effort-state`; `STEM_DEP`, default 0, with `STEM_VAR` and `STEM_VAR_BY_SUBJECT`, a rival of `observation-measurement`). With `BLOCK_SLOPE` on, some learners do better and others worse towards the end of each block of a test, and this starts again at the next block; each block's mean logit is unchanged. No published study gives the size of a slope that starts again, so `BLOCK_SLOPE_SD` stays 0 and none is recommended. With `STEM_DEP` on, questions that a caller says share a passage or stem, `test_score(stems=...)`, carry one effect per learner. Its variance `STEM_VAR` is .5, a judgement inside [.2, 1.2], the averages of published tests in maths and science (Brandt 2012, Table 1; Ayan & Baris Pekmezci 2021, Tables B2 and B6, https://doi.org/10.21449/ijate.948734). The sources were reviewed without sight of a proposal or a simulated value (`model/reviews/2026-12-23-range-review-block-terms.md`). The evaluator's copy of the scoring takes both. Not fitted; no default, model output, band or target moves (`checks/test_block_terms.py`).
- **Patch: the website links to the learning-design wiki for design guidance** (`tools/site/src/`, `site/`, README, CONTRIBUTING, one issue form; no model output, base value, band or target moves). The table of design advice on the Methods page is replaced by links to the wiki's pages on the same designs. Version 1.0.0's comparisons stay in its research release.
- **Patch: the held-out budget's check passes in a clean checkout, and CI runs it** (`shared/holdout.py`, `model/holdout.yaml`, new `checks/test_holdout.py`; #656; no value, model output, band or target moves). Records this repository does not hold are marked in the registry; `--check` counts them and still fails on an unmarked path or source that does not exist, on overlapping seed ranges, unknown states and duplicate ids, each planted in the test. The equation audit and the theory page name the maintainer by role.
- **Patch: the site counts targets from the registry and describes every one it may** (`tools/site/`, `tools/build_explorer.py`, `tools/explorer_template.html`, new `checks/test_site_targets.py`; no value, model output, band or target moves). The home page's target counts and bar are read at build time and match the explorer's lists; version 1.2.0's counts stay fixed beside them. Eleven targets with no description take theirs from `model/plain_names.yaml`. A held-out target says that its description is withheld until its test.
- **Patch: two rival rules for how a slow loss is split between the short-lived and the lasting part of a skill, off** (`G9_GFIX` 2 and 3; D0089; new `checks/test_g9_split_laws.py`). By default (`G9_GFIX` 1, unchanged) the slow step can take more from the short-lived part than the skill loses, so the lasting part can rise while a learner is idle; the skill itself never rises. With 2 the short-lived part loses no more than the skill does. With 3 it keeps the same share of the gain as the skill. Neither came nearer the published retention ranges overall, so the default stays. The comment on `G9_GFIX` in `model/world.py` is corrected.
- **Patch: the evidence claims say when a direction is an interaction, and their lost minus signs are back** (`model/ontology/`, `checks/test_ontology.py`; #624; no value, model output, band or target moves). A claim may carry `effect: interaction` with its `moderator`; four do, among them Kalyuga et al. 2003, whose "-" means that the advantage of worked examples shrinks as expertise grows, not that they harm. Eleven claims and seven side effects had a "-" overwritten by a placeholder when the repository was made; each is restored, and every claim direction restored agrees with the sign of its recorded size. Four lines that called a checked source unchecked are corrected. The checker refuses each of these faults, and CI now runs it. It cannot compare the claims' 21 references to rival ids, whose list is not in this repository, and says so.

- **Patch: less effort on a test that does not count, off** (`LOW_STAKES`, default 0; `LOW_STOP`, `LOW_EASE`; a rival of `effort-state`). By default a learner tries equally on every test. On, a test the caller marks as not counting, `test_score(counts=False)`, is taken with less effort: a share `LOW_STOP` of learners barely try and score at chance, and everybody else's effort falls by `LOW_EASE`. `LOW_STOP` is .10, range [.05, .12]: 7% to 12% of graduate school applicants barely tried on a section that did not count (Attali 2016, p. 1051 and Table 2; https://doi.org/10.1177/0013164416634789). No range is supported at school ages, where one sample gives 5% (Lindner et al. 2019, Fig. 1; https://doi.org/10.3389/fpsyg.2019.01533). `LOW_EASE` is 0: a smaller loss among the rest is seen too, but no source gives it in the units of effort. The sources were reviewed without sight of a proposal or a simulated value (`model/reviews/2026-12-23-range-review-low-stakes.md`). Copying by stakes stays separate (`COPY`). The evaluator's copy of the scoring takes the same argument; its design files do not set it yet, and the fact engine reads no test effort. Not fitted; no default, model output, band or target moves (`checks/test_low_stakes.py`).
- **Patch: a rise in retrievability reads the growth limit only where the limit could stop it** (`model/world.py` `_g9_set_ret`, new `World.below_limit`; #371; no value, model output, band or target moves). The limit is a product over every learner and component, and it was built at each practice event to cap a few cells. Now the rising cells alone are checked first, and the limit is built only if one might reach it. Every output is byte-identical (`checks/test_limit_read.py`).
- **Patch: a reading of how much being right helps a learner keep their answer in a pair** (new `model/pair_keep.py`, `checks/test_pair_keep.py`; D0088; band review `model/reviews/2026-12-23-band-review-keep-right.md`). `M3_keep_right` is the log odds of keeping one's own answer for being right, with both partners' confidence held, among pairs who first disagreed. It is fitted as Tullis & Goldstone 2020 (https://doi.org/10.1186/s41235-020-00218-5) fitted it, with random intercepts for question, student and class. Report-only: the source is one study of college students. The defaults read 2.05 against 1.50 [.67, 2.33]; with arguments off (`ARG` 0) .09. It runs on its own (`python3 model/pair_keep.py`); the pattern run does not call it yet. No default, band, target, reference or output moves.
- **Patch: a read-out of the gain passed to an untaught neighbour** (new `model/near_transfer.py`, `checks/test_near_transfer.py`; #375). `K55a_near_ratio_dm` had a band and no code that computes it. The world is branched into three arms: 48 extra sessions on one maths skill, the same on its neighbour, or none. All three then answer tasks that need both skills, and the gain of the first arm is divided by the gain of the second. Skills taught together in a task pass gains on even with coupling off, so the reading is meant to be read beside a run with `C_COUPLING` 0. Report-only: it runs on its own (`python3 model/near_transfer.py`), the row stays a draft, and the pattern run does not call it. No default, band, target, reference or output moves.
- **Patch: full references for three sources of copying** (`model/constants.yaml`; no value, range, model output, band or target moves). `COPY_HS` and `COPY_EXAM` gain DOIs for Christensen Hughes & McCabe 2006 and Finelli et al. 2007. Stiles et al. 2017 (`COPY_QUIZ`) has no DOI registered; its ERIC number, EJ1178415, is recorded.
- **Patch: 43 constants gain registry entries, and CI checks the registry** (`model/constants.yaml`, `model/constants_registry.py`, `.github/workflows/ci.yml`; no value, model output, band or target moves). `world.py` set 43 constants that the registry did not list. Each now has its role, source and range, taken from its comment in `world.py`, the pull request that added it or its detection-floor record. Twelve numbers have no range on record and their entries say so. `constants_registry.py --check` now runs in CI. It fails on a missing constant or a changed value; a line number that has moved is counted and no longer fails, because any edit above a constant moves it.

- **Patch: the issue list asks only for target fields that are still open, and CI checks that each target names its source** (`tools/issue_list.py`, `contributing/`, new `checks/test_target_sources.py`; #368; no value, model output, band or target moves). A field recorded as not reported in a source read in full was still listed as missing, and so were the fields of held-out rows, which are kept privately. Both leave the list: 25 grouped targets have a field still open, down from 72. The new check fails when a row says what its source measured and names no source or no place in it, or gives an age match with no age. Twelve rows fail today; they are named in the check, and the list can only shrink.
- **Patch: a plain name and definition for every id** (new `model/plain_names.yaml`, `model/plain_names.py`, `checks/test_plain_names.py`, `checks/test_plain_name_directions.py`; no value, model output, band or target moves). Each constant, switch, target, mechanism, known-answer test and estimator has a name of 2 to 6 plain words and a short definition for a teacher or designer. An AI model wrote them from the registry entries and the code; no person has checked them. A held-out target has no entry and always reads "Held-out finding". CI now fails when a registry, or `world.py`, gains an id with no entry, and runs the 474 directions the definitions state ("Higher means ...") on a small simulated world.

- **Release-base change: six default values move into their sources' ranges** (`model/world.py`, `model/constants.yaml`, `model/release_base.py`; D0085; band review `model/reviews/2026-12-23-band-review-d0085-d0086.md`). `GAMMA_R` .5 to .7, `G_STAB` 3 to 9, `PROF0` .6 to .8, `TAKEOVER` .12 to .08, `SOC_SD` .7 to .5, `STATE_SD` .45 to .3, each to the nearest edge of its range. `ZETA` keeps its value; its search range becomes .2 to 1.7 (was .2 to .8 on judgement), from Dirk & Schmiedek 2016 (https://doi.org/10.1037/edu0000076). New property tests: `checks/test_base_six_values.py`.
- **Target change: `KPc_ratio` is restated as `KPc_second_ord`** (`model/patterns.py`, `model/targets.py`, `model/targets.yaml`; D0086; same band review). The second eigenvalue over the first, among learners whose class teacher does not know the misconception, against `KPc_ratio`'s band inverted (.20 to .77). The ratio had a pole and pooled classes the source did not have. `KPc_ratio` is still computed.
- **Patch: stopping a sitting after a correct answer, off** (`QUIT_SUCC`, default 0; the rival `quit-after-success` of `attribution-persistence`, #427). On, each correct answer in a sitting also ends it for the day with this chance, the same for every learner, item and position; by default a learner stops assigned practice only after an error. Its size has no source: logs show how often sittings end after a correct answer, but not whether the work was finished. The skill-builder readout behind `PS2_share` draws its own stops and does not read the switch yet. Not fitted; no default, model output, band or target moves (`checks/test_quit_after_success.py`).
- **Release-base change: familiarity fades at the same speed as recall** (`FAM_HALF_X` 3 to 1, D0087; band review `model/reviews/2026-12-23-band-review-fam-half-1.md`). The maintainer's decision, replacing two earlier ones to keep 3. The 3 had no source. Yonelinas 2002 (pp. 462-464) supports comparable forgetting of familiarity and recollection for delays up to about a week, and is contested over months. The simulator's scored results do not tell the two apart. No target leaves its band at full size (`model/diag/fam_half_1.py`). 3 stays as a labelled rival (`OVERRIDE=FAM_HALF_X=3`). The base digest does not move, since the constant is not in the switch set, but outputs do: the fast-tier reference and the seed SDs are remade.

- **Patch: E3's stage-1 ability step is checked, so it settles for every learner** (`model/e3_core.py` `settle_theta`, `theta_terms`; `static_items`, its grading-likelihood form and `e3_mml.theta_at` use it). The step took a fixed number of full scoring steps clipped to +-2. With steep items and answers all on one side of a learner, those steps can jump between two points and never reach the maximum. A step is now halved while it lowers that learner's log posterior, and a learner still moving by .01 or more after the usual steps goes on; one that never settles raises an error. A learner whose steps already rose and settled keeps the same estimate, bit for bit. CI runs `checks/test_e3_theta_settles.py`. No default, constant, band or target moves; a calibration changes only where a learner's steps overshot or had not settled.
- **Patch: wider labelled ranges for two constants of copying, `COPY_HS` and `COPY_LEARN`** (`model/world.py` comments; no value, default, model output, band or target moves). `COPY_HS` stays .8; its range is [-.4, 2.3] (was [-.4, 1.4]). Jensen et al. 2002 asked high school and college students about the same past year: 89% against 60% had copied homework (p. 222; https://doi.org/10.1006/ceps.2001.1088), which gives up to 2.3 if both groups had the same amount of work. `COPY_LEARN` stays 0, a judgement; its range is [0, .6] (was [0, .3]): third graders who read multiplication answers gained .33 to .56 per problem of what working them out gave (Rittle-Johnson & Kmicikewycz 2008, Fig. 1; https://doi.org/10.1016/j.jecp.2008.03.001), an upper bound for copying. The notes now say that one steady readiness to copy per learner is a simplification.

- **Patch: answers copied from a person or the web, off** (`COPY`, default 0; `COPY_SCHOOL`, `COPY_BASE`, `COPY_DISP_SD`, `COPY_HS`, `COPY_QUIZ`, `COPY_EXAM`, `COPY_RIGHT`, `COPY_LEARN`; the rival `answer-copying` of `help-seeking-gaming`). By default an answer can be harvested from the system, which is scored wrong, but not copied. On, a practice attempt made without help may be copied: usually right, quick, no retrieval, and teaching nothing unless `COPY_LEARN` says so. The chance differs between learners and by school level (university or high school, set by the user) and stakes (homework, quiz, exam). A test is copied on only when the caller names its stakes. The base chance is from undergraduates' online homework (Palazzo et al. 2010); the level and stakes terms are labelled ranges from self-reports; no source sizes any of it for younger children. Not fitted; no default, model output, band or target moves (`checks/test_copy.py`).

- **Correction: D0084's evidence on form within a day is restated** (`decisions/D0084-within-day-form-term.md`, a comment in `model/estimator.py`). The term was read again with each set of answers that share a timestamp forecast from its start. It passed on both corpora, with a smaller gain on the one that has such sets. Callers whose answers arrive in sets are told to forecast from the rows before the set. No default, value or output moves.
- **Patch: a source read for the two harvesting ranges; both ranges stay** (`model/constants.yaml`; no value, range, model output, band or target moves). Palazzo et al. 2010 measured homework copying by undergraduates. `HARV_BASE` keeps [-7.5, -4.5]: the work was graded, and a copied answer is nearly always right where a harvested one is scored wrong. Wider tops at -2.2 and -2.9 are recorded as rivals. The paper's erratum and editorial note were read: they disclose the authors' financial connection with the homework system studied and change no number. `HARV_DISP_SD` keeps [0.75, 3]: the same source gives 1.65, inside it.
- **Patch: a claim withheld is not issued again without a new answer, off by default** (`claim_reader.ISSUE_RULE`, `read_claims(issue_rule="new-answer", held=...)`, `refuse_unanswered`; new `checks/test_claim_issue_rule.py`). E3's evidence fades toward the population prior and its count of practice does not, so a learner below the prior mean can gain a mastery claim from time alone. With the rule on, a claim withheld at one read stays withheld at later reads until the learner answers on that component again. It only ever removes claims, some of them true, and it acts only for a caller who reads the same learners more than once. Off, the reader is the code as it was, bit for bit. No default, claim, model output, band or target moves.
- **Patch: a half-life for E3's practice count, off by default** (`estimator.calibrate(practice=..., practice_half_life=...)`; `practice_fade`, `Obs.ph`; `practice_obs` and `practice_count` take it too). The count that `practice` keeps on nodes of its own never fades. With a half-life in days, an earlier answer on a node counts 2^(-gap / half-life) in place of 1, so x is log(1 + the sum of those). Off (infinite, the default) it is the count as it was, bit for bit; any other value is the user's. A model calibrated with one refuses answers that carry another. The invariants are property tests, with the count checked against exact arithmetic within a derived rounding bound and 22 planted faults that each fail (`checks/test_e3_practice_half_life.py`). No default, model output, band or target moves.
- **Patch: a named E3 configuration for corpora of XES3G5M's grain** (`estimator.e3_item_count(n_items)`, `E3_ITEM_COUNT_DAYS`; new `checks/test_e3_item_count_config.py`). It returns settings to pass to `calibrate`: practice counted on the questions themselves, an earlier answer's share halving every 2 days, with the nested learner level on. It is for a corpus with many questions on each component, where questions come back within the day and days later. It rests on one pre-registered development reading on that corpus; on a second (Junyi 2015) the halving was not shown to help. Every option in it existed already. No default, model output, band or target moves.
- **Patch: first sources for the search ranges of four attribution weights** (`model/constants.yaml`; no value, model output, band or target moves). `MS_W` [0.1, 1.2] (bottom was 0.3), from Song, Kim & Bong 2020 and Hong et al. 1999, neither of which excludes zero; `AB0` [-4, -0.5] (bottom was -2) and `EX0` [-4, -0.25] (bottom was -1), from the causes pupils give for failing (Boruchovitch 2004; Williams et al. 2004; Frieze & Snyder 1980), solved together; `STAB_W` [1, 5.2] (top was 4), from paired comparisons of causes after expected and unexpected outcomes (McMahan 1973). Each earlier range stays as a rival. For `TASK_W` and `CLIM_W` a search found no source; what it looked for is recorded and their ranges stay.
- **Patch: one learner's correction no longer caps every learner's cue** (`model/world.py` `correct_error`, new `cue_after`). After a corrected trap error the cap `SC_MAX` was applied to the right idea's cue of all learners on all components. It now acts on the corrected learners' cues on that component only: a cue rises toward `SC_MAX` and stops there, and one already above `SC_MAX` stays where it is. The defaults never put a cue above the cap (cues start at 1 and `CUE_EVERY` .7; `SC_MAX` is 1.6), so they are byte-identical; only a run with `CUE_EVERY` above `SC_MAX`, or `SC_MAX` below 1, changes. The rival, not taken: a corrected cue above the cap drops to it, which would make a correction weaken the right idea. Weekly teaching and the refutation lesson are unchanged and still draw a cue above `SC_MAX` down toward it. Property tests with seven planted faults (`checks/test_cue_cap.py`). No default, band or target moves.

- **Correction: withdrawn TIMSS 2019 slope SDs taken out of the notes on `FAT_SD_BY_SUBJECT` and `POS_DRIFT`** (`model/world.py` comments, `model/constants.yaml`, `model/diag/FATIGUE-RIVAL.md`). The split halves they were read from inflated the slope variances. Both switches stay off; no value, range, band, target or model output changes.

- **Patch: a wrong idea that needs some knowledge before it can pull, off** (`MIS_RISE`, default 0; `MIS_RISE_R0`, `MIS_RISE_AT`; the rival `needs-some-knowledge` of `misconceptions`, #147). On, the chance that the intuitive fragment answers a trap item is multiplied by a gate that climbs from `MIS_RISE_R0` at no knowledge to 1 at a share of limit `MIS_RISE_AT`, so the wrong option is chosen more often before it fades; by default it only fades. Sadler 1998 (Figs 1 and 2) finds this shape on two astronomy items in Grades 8 to 12 and older, so the size is a labelled range. Not fitted; no default, model output, band or target moves (`checks/test_mis_rise.py`).

- **Patch: a stable difference between learners in how readily they ask for help, off** (`HELP_DISP_SD`, default 0; #131, #132, #133). By default asking varies between learners only with their goals and their need. On, each learner keeps a readiness score for the run, and `HELP_DISP_SD` is the SD it gives the log chance of asking. The average chance is held on every attempt, with the cap at 1 allowed for, so the switch spreads asking and does not raise it. Two sizes, both derived here from published tables: 1.75 from Carlson et al. 2013 (https://doi.org/10.1184/r1/6492731; Table 1: 290 pupils in grades 4-5, hints per problem, less the spread of errors) and .8 from Huet et al. 2011 (https://doi.org/10.1016/j.chb.2010.09.003; Table 2: 49 undergraduates, need not taken out). Both include counting noise, and neither paper shows that the spread is stable. The score is independent of need, goals and level, a simplification. Off, the run is byte-identical to the code before it; its invariants are property tests (`checks/test_help_disp.py`). Not fitted; no default, band or target moves.
- **Patch: a random weekly change in goals, off** (`GOAL_SHOCK`, default 0; `GOAL_SHOCK_SHARE`; the rival `goal-drift` of `goals-behaviour`). On, every goal state gains a random amount each week with SD `GOAL_SHOCK`, where the default moves goals only by failure, decay, class climate and the spread of work avoidance, so a learner's goals hardly change. Fryer & Elliot 2007 (https://doi.org/10.1037/0022-0663.99.4.700; Tables 1, 4 and 7): retests of one goal, corrected for reliability and averaged over ten goals, are .854 at 5 weeks and .761 at 10, which for a stable trait plus a decaying state implies a weekly SD of about 0.3 to 0.4. The evidence is weak: undergraduates, goals named for one exam, and three of the ten goals give no usable value alone. `GOAL_SHOCK_SHARE`, the part common to all subjects, has no source and copies the goal trait's own. Draws come from the switch's own stream. Off, the run is byte-identical to the code before it; its invariants are property tests (`checks/test_goal_shock.py`). Not fitted; no default, band or target moves.
- **Patch: the slow tests run once a week, and the "spacing only" rival has an arm for the release base** (new `.github/workflows/weekly.yml`; `model/emulator/ensemble_switches.py`, `model/checks.py`, `model/e3_core.py`, `checks/README.md`, `model/world.py` comments; the component appendix and explorer rebuilt; no model output, base value, band or target moves). Twenty tests too slow for every pull request run weekly on `dev`, one job each; `checks/README.md` lists them, and the few that cannot run here with the reason. New arm `disc_spacing_only_d1`: `D1_G` and `D2_G` 0 together, so that neither juxtaposition nor a same-kind run changes discrimination and only spacing is left. The older `disc_spacing_only` sets `DISC_G`, which the release base stopped reading at D0063; it is now refused there, and results of the two arms are marked never to be pooled. New test: an attempt or a restudy stamps the item with the day and the clock time, a fault nothing caught before. Fitting items under a grading likelihood is about three times faster with identical results: the information was computed at every step and thrown away. Sixteen comments in `world.py` that still called an adopted switch "default 0" or "not adopted" say what the default is.
- **Patch: `STYLE_DOM`'s search range reaches lower** (`model/constants.yaml`; no value, model output, band or target moves). `STYLE_DOM` [0.2, 2.2] (was [0.4, 2.2]): in the sample that set the top, blaming failure on ability lasts only partly from grade 7 to grade 9 (Clem et al. 2018). How far the bottom falls is judgement. `HINT_GEN` keeps [0.4, 1] and gains a source on children, whose three methods disagree on whether help helps (Beck et al. 2008). `STYLE_GEN` keeps [0.15, 0.6], now with a first source that reads low (Bong 2004).
- **Patch: the search note on `C_COUPLING` is corrected** (`model/constants.yaml`; no value, range, model output, band or target moves). It said that fitting a latent change score model to two waves of simulated scores would bound the constant. It does not: learners with no coupling and one steady common trait can give the same two-wave paths.
- **Patch: `RHO_SELF`'s search range reaches 1** (`model/constants.yaml`; no value, model output, band or target moves). [0.025, 1] log, was [0.025, 0.3], whose top was judgement. Source: Niepel et al. 2022, Figure 1, the carry of self-concept from one maths lesson to the next. The earlier range stays as a rival.
- **Patch: first sources for the search ranges of two stopping weights** (`model/constants.yaml`; no value, model output, band or target moves). `Q_PI` [0.05, 1] (bottom was 0.25), from Ventura & Shute 2013 and Porter et al. 2020; `Q_AB` [0.05, 2] (bottom was 0.5), from Bennett-Pierre et al. 2024, one weak study. `Q_CLIM` and `Q_MAP` keep their ranges and record a search that found no source.
- **Patch: a sourced search range for `SUPPORT`** (`model/constants.yaml`; no value, model output, band or target moves). [0, 2.8] linear, was [0.4, 1.6] log on judgement; the value 0.8 stays. From five comparisons of what learners produce on a task with support and without it, chiefly Lazonder & Harmsen 2016 (https://doi.org/10.3102/0034654315627366, Table 4: d 0.71, 95% CI 0.52 to 0.90). The earlier range and the pooled estimate's own range, [0.03, 1.72], stay as rivals. `G_TASK` was searched too: no source, range kept.
- **Patch: first sources for the search ranges of three constants** (`model/constants.yaml`; no value, model output, band or target moves). `APT_S` [0, 0.35] (was [0, 0.5]) from correlations among subjects in two state test programmes, for its maths-and-science half. `STYLE_DOM` [0.4, 2.2] (top was 1.6), an upper reading from students' rankings of causes of failure (Palosaari 2014). `HINT_GEN` keeps [0.4, 1], now with sources (Carpenter & DeLosh 2006; Fiechter & Benjamin 2018), both on adults. For `STYLE_GEN`, `SC_ERR`, `CHUNK_LEVEL`, `ID_REC` and `IDC` a search found no source; what it looked for is recorded and their ranges stay.
- **Patch: peer help from outside the friend list, off** (`WHO_KNOWS`, default 0; `WHO_FORM`, `WHO_REP`; the rival `who-knows` of `peer-help-networks`, #336). On, a share `WHO_KNOWS` of peer requests goes to a classmate who is not on the asker's friend list, where the default sends every one to a friend. Kilday & Ryan 2023 (https://doi.org/10.1177/02724316221124784; grades 5-6): about 20% of pupils who named a helper named such a classmate (p. 762), and those helpers stood 1.07 class SDs above the mean in academic reputation (p. 764). They named one helper each, which does not say how a pupil's requests spread, so there are two forms: "tie", where that share of learners takes every request to one classmate, and "ask", where each request goes to one with that chance. A learner with no friends, who otherwise asks the teacher, can ask a classmate. Draws come from the switch's own stream. Off, the run is byte-identical to the code before it; its invariants are property tests (`checks/test_who_knows.py`). Not fitted; no default, band or target moves.
- **Patch: search ranges of seven constants follow their latest records** (`model/constants.yaml`; no value, model output, band or target moves). From the papers' tables in place of their abstracts: `STATE_SD` [0.07, 0.3] (top was 0.26) and `DAILY_SD` [0.15, 0.75] (top was 0.6), Martin et al. 2015 and Martin, Mansour & Malmberg 2020. A first source, weak and off age: `GOAL_DECAY` [0.02, 0.15] (was judgement, [0.05, 0.2]), Fryer & Elliot 2007. To hold the fit of D0064: `G_LESSON` [0.1, 0.7] (was [0.175, 0.7], which left out its fitted value) and `G_PRACTICE` [0.012, 0.12] (was [0.02, 0.12]). Each earlier range stays as a rival. For `HELP_PROP` and `GOAL_FAIL` only the scale of the rival range changes, to linear and to log.
- **Patch: E3's practice counted on nodes of its own, an option off by default** (`estimator.calibrate(practice=...)`; `practice_nodes`, `practice_obs`, `practice_count`, `Obs.px`). E3's practice term counts a learner's earlier answers on the components its state is kept on, so a coarse state also got a coarse count. With `practice`, each item names the nodes its practice is counted on (a finer tagging, or the item itself) while the state, its prior and its forgetting stay on the components. A pre-registered research study found the separate count better where the state is kept coarse, on two public corpora (development evidence); the best node differs by corpus, so none is the default. An item count also carries memory for the question, and it does not fade. A model calibrated with practice nodes refuses answers that do not carry them. Off, nothing changes. Eight invariants as property tests (`checks/test_e3_practice_nodes.py`). No default, band or target moves.
- **Patch: CI runs the simulator's own checks, and five switch-identity tests have a reference again** (new `checks/test_model_checks.py`, `checks/without_switch.py`; `.github/workflows/ci.yml`, new job `model-checks`; no model output, band or target moves). 32 of the 189 tests in `model/checks.py` failed and no job ran them. None was a fault of the simulator: 24 assumed a default since changed by a decision (the value stack, D0027; the 1101 and 1104 harnesses, D0038; juxtaposition, D0063; attribution and help, D0064; the occasion SD, D0026; the clock, D0012), one a line that has since gained a log column, five need the private held-out bands and two a file of the earlier history. The first 25 now state the default as it is and set the earlier value where the test is about it. `test_model_checks.py` runs the whole file and names the seven tests that cannot run here; one that passes or stops for another reason fails the job. `test_effort_identity.py`, `test_grading_identity.py`, `test_grading_lik_identity.py`, `test_r422_identity.py` and `test_v1_switches_identity.py` compared a switch at off with the code before it, which this repository's history does not hold; the reference is now the current file with the switch's own steps undone, checked once against the earlier history.
- **Patch: a day-split forgetting law for E3, off** (`e3_forgetting_laws.DaySplit`, `estimator.set_forgetting("day-split")`; no model output, band or target moves). Evidence last updated earlier the same day is discounted by ACT-R's law, as now; across days it is discounted by one curve of the whole gap, `(1 + d / 10)^-.7` by default, or any stateless law passed as `across`. A claim reads the discount an answer at its time would have. ACT-R stays the default. `checks/test_e3_day_split.py` tests the split against ACT-R's and the curve's own code, the claim against the answer path, and each test against broken versions.
- **Correction: the registry's discrimination entry describes the form the release base runs** (`model/mechanisms.yaml`; `model/page/theory.md`, `theory-head.md`; the component appendix and explorer rebuilt; no model output, band or target moves). Since D0063 (`IL_D1` 1) discrimination grows only on an uncued choice that follows an attempt on a different component the same day, by `D1_G`, and similarity is drawn on [0, `D1_SIM_MAX`]. The entry still gave the 1.0 form (`DISC_G` on every uncued choice, `SIM_MAX`), which the base no longer runs. The equation now gives the base's form, with the 1.0 form named as `IL_D1` 0. The entry's constant list still names the 1.0 form's constants: adding the base's three moves `effort-state` to another block of the module graph, which rests in part on held-out statistics (D0069), so that is left for a rebuild with the private bands.
- **Patch: the principles table's fading conditions follow the pace of the fade** (`model/principles/principles.yaml`, read from Reisslein, Sullivan & Reisslein 2007). `fade-advanced` now says that a slow fade is the risk for learners near mastery (slow minus fast fading, g -0.63, 95% CI -1.24 to -0.02) and cites the study in place of a review's report of it. New: the pattern feature `fast_fade` (worked steps withdrawn at about one per problem or faster) and the condition `fade-fast-novice` (at risk, level 1; slow minus fast, g 1.48, 0.77 to 2.19). No catalogue entry, example or design here declares the feature. No model output, band or target moves.
- **Patch: the memory tests check floats as floats, and the durable-trace shares have tests of their own** (`checks/test_spec_properties.py`, new `checks/test_g9_durable_laws.py` in CI's spec job; no model output, band or target moves). (1) Every 1e-9 to 1e-12 tolerance in the spec's property tests is now an exact inequality, or a stated number of roundings at the working scale, printed with how many were used; the claim readers' comparisons stay at the root solver's precision, named `ROOT`. (2) `test_decay_bounds` holds theta, theta0, ret, G and familiarity at zero tolerance and states the condition that needs (theta at or below its running maximum and `FLOOR_FRAC` at least 1/2); `test_peaks_hold_across_steps` shows that condition is kept by practice, days' ends and decay. `test_familiarity_decay_law` pins familiarity's half-life and floor, which only bounds covered. (3) ret > 0 is true of real numbers only: past an exponent of about 745 it underflows to 0. The tests now draw that edge, fail if they do not reach it, and allow 0 there alone; `Memory.lean` says so beside `ret_pos`. (4) The share of a fall that CHAIN (`G9_TT` 1), DOL and CHAINC (`G9_CONS` 3, 4) turn into durable gain, and the share SPLIT keeps out of the labile part, are compared with the documented laws in extended precision. Until now only one-sided claims were tested, which a wrong share passes. All these rules are off in the release.
- **Patch: the limit on knowledge is a limit in floating point too** (`model/world.py`: `_g9_set_ret`, `_g9_cons_move`, and the savings gain's stop at the old peak in `_mem_gain`, off by default). A capped rise was written `theta + min(d, L - theta)`; where theta is below half the limit the subtraction rounds, and theta could end one rounding above L. It is now `min(theta + d, max(L, theta))`, the same function of real numbers, so the Lean spec stands. `checks/test_spec_properties.py` `test_rises_stop_at_the_limit` states the invariant at zero tolerance and failed on the code before. The fast tier's reference is reproduced exactly. No band or target moves.
- **Patch: CI runs 18 quick tests that no job ran, and the same-day failure rule's identity test has a reference again** (`.github/workflows/ci.yml`, job `unit-tests`; no model output, band or target moves). `checks/test_r401sdf_identity.py` failed because it took the code before the switch from git history: this repository starts at 1.0.0, which already has the switch, so the test compared the current defaults with the switch off. Its reference is now code without the switch (1.0.0's and the current one's, with the switch's two steps taken out); off is byte-identical to both, and forms 1 and 2 to 1.0.0's. `checks/test_grading_lik_quadrature.py` now exits 1 when it fails; it printed FAIL and exited 0. `checks/README.md` lists the tests CI still leaves out, with the time and the reason of each.
- **Patch: three boundary conditions of the principles table follow their sources** (`model/principles/principles.yaml`, read from the papers). `interleave-word-lists` now fires only on words whose kinds are easy to tell apart, the case Brunmair & Richter 2019 pooled (g -0.39); look-alike words get `interleave-word-lists-confusable` (at risk, level 0: untested) and prose gets `interleave-prose` (at risk, no reliable effect: g 0.21, 95% CI -0.06 to 0.47), where both were "violated, reverses". `we-expertise-reversal` says that it covers full worked examples and sends brief, quickly faded ones to `fading`; when it fires does not change. A design aid only: no model output, band or target moves.
- **Patch: eight requests to share data** (`steward/requests/`: `transfer-distance`, `unit-test-export`, `answer-exposure`, `topic-order`, `arrival-label`, `work-progress`, `homework-help`, `self-explanation-logs`). Each asks a study's authors or a platform for data that would answer one question; what is offered and how the data are protected is in `steward/requests/README.md`. No model output, band or target moves.
- **Release-base change: the same-day failure rule's third form** (`R401_SDF` 3, D0082; band review `model/reviews/2026-12-22-band-review-r401sdf-3.md`). A same-day failure on a fact with the answer shown takes FSRS-6's Again rule floored at the engine's failure without the answer, so showing the answer never leaves less stability and the order of Pashler et al. 2005 Fig. 2 holds at any dose; the evaluator hole `feedback-same-day-reversal` is closed. Registered and read in `model/diag/row401sdf3_shown.py` under row 401's pass rule with Pashler's order and the hole's route added; form 1 was read beside it and fails. No full-world statistic moves and the fast tier's reference is unchanged; the base digest moves to 155fbc8a8add00ba and the seed SDs are remeasured.
- **Minor: the cold-unit combiner reads form within a day by default, and the COVAR-neighbourhood term is off again** (D0084, which replaces D0083's default; ships in the release after 1.2.0, not in 1.2.0). `covar_features` also returns `FORM20` and `FORMU`, how the learner has just been doing, 0 on a day's first answer, and `covar_design` adds them unless `form=False`; the COVAR score is added only with `covar=True`. D0083's design is `covar_design(..., **COMBINER_D0083)`, byte for byte. No other function calls `covar_design`: no `run_filter` forecast, claim or stored result moves. `checks/test_covar_term.py` gains FORM. No band or target moves.
- **Minor: the COVAR-neighbourhood term is on by default in the cold-unit combiner** (D0083; ships in the release after 1.2.0, not in 1.2.0). `estimator.COVAR_TERM` is `True`, so `covar_design` adds the neighbourhood score and its indicator unless `covar=False` (`COVAR_TERM_EARLIER`, the design before, byte for byte). No other function calls `covar_design`: no `run_filter` forecast, claim or stored result moves. `checks/test_covar_term.py` gains DEFAULT and tests OFF at the earlier default. No band or target moves.
- **Patch: `NWi_wicked_pooled` and `RE4_*` are computed by functions of their own** (`open_tasks.wicked_pooled`, `explore_selfconcept.reciprocal_latent`; no value moves). They were statements inside `run()` and `main()`. `NWi_wicked_pooled` gets a definition test, and `RE4_*` is now tested by calling its function. The fault tool follows a scored key written by `out[key].append(...)`.
- **Patch: independent tests of 14 more scored statistics' definitions** (`checks/test_scored_statistics.py`; no model output, band or target moves). These keys had only worked examples. Each now runs on constructed inputs against a second computation written another way, with its edges (an empty log, a value exactly at a cut) counted: the case fails if an edge is never reached, and `--list` prints what the cases assume. `tools/mutation_statistics.py` covers functions outside `patterns.py` too and tries twelve inputs a fault: 329 of 373 planted faults are caught over all cases, and the other 44 are read one by one in the file. Six keys (`H_*`, `KPbT_*`) still have only worked examples: their cases wait on two fixes named in the test's docstring.
- **Patch: property tests of 23 scored statistics' definitions** (`checks/test_scored_statistics.py`, CI's spec job; no model output, band or target moves). Each statistic's own code runs on constructed inputs and is compared with an independent computation: equality for counts and shares, a stated number of ulps for correlations and slopes. Until now these keys had only the fast tier's IDENTITY, which shows that a value did not change, not that it is right. `tools/mutation_statistics.py` plants small faults in the covered lines: 197 of 219 are caught, the other 22 are read one by one in the file, and a new one fails CI. Found on the way: `KPc_ratio` is infinite when every learner answers from one model; the test records it, and the statistic is unchanged.

- **Correction: a claim within a school day reads ACT-R's clock as an answer does** (ships with D0081). `e3_forgetting_laws.ACTR.claim` put a claim at h x its clock time, counting the hours since midnight, while an answer (`r_rows`, D0016) is at h x the whole days plus 15 s per answer the learner gave earlier that day. So a claim made just after an answer was discounted by the time of day, and a claim and an answer at the same moment read different evidence. The claim now takes the clock an answer at its time would have (`_claim_clock`). Claims at a day boundary are byte-identical, and so is every stored result here, all read at day boundaries; claims within a day change, most on a day with practice, where they keep more evidence. The other forgetting laws were not affected. `model/checks.py` `StateEstimator.test_decay_before_read`, which found it, keeps its 1e-8 tolerance, gains claim times on a practice day and at a day boundary, and now runs in CI. `checks/test_claim_clock.py` (new, in CI) checks the clock itself on random logs: equal to an answer's with no tolerance, and failing on seven deliberately broken clocks, the one before this correction among them. The study behind D0081 had read its claims on the old clock; read again on this one, its rule gives the same decision.
- **Patch: the evaluator's fact engine executes restudy, and its two parameter worlds are read** (no release-base, band or target change). Found by a design search over the three worked briefs. (1) `evaluate.run_facts` ran every practice op as graded retrieval with the answer shown, so a restudy arm was the retrieval arm to every digit; a restudy op now studies every fact once per round as `p9_testing`'s restudy arm does (`FACT_ACTIVITY`; False is the code before), records no attempts, and refuses a mastery rule; any other activity on a fact-engine design is logged as the hole `activity-not-read-by-fact-engine`. (2) The worlds `g_stab_low` and `g_stab_high` set `G_STAB`, which the fact engine has not read since `FACT_FIX_GROWTH` 1 became the base, so both were the base world; they now set `FACT_G_STAB` 7.5 and 30 (x0.5, x2 around 15). Tests: `checks/test_fact_engine_levers.py` (in CI; five of its six legs fail on the code before). Evaluator outputs for fact-engine designs with restudy arms, and for the two worlds, change.
- **Patch: the feedback-type lever** (`attempt(feedback=)`, the fact engine's feedback flag: none, kr, correct_answer, elaborated; Pashler et al. 2005, Butler, Godbole & Marsh 2013). The default is the code before, byte for byte (`checks/test_feedback_type.py` I1-I7). I6b and I8 record a model property found with it: in the fact engine a same-day failure with the answer shown takes FSRS-6's Again rule (R401_SDF 2, D0029) and one without keeps the halving rule, so after a day's first graded attempt showing the answer leaves less stability, and over two or more graded rounds a day 30-day recall with the answer is below recall without it, against Pashler et al. 2005 Fig. 2. It is the evaluator hole `feedback-same-day-reversal`, with its route; the tests pin it so that a rule change closing it is seen.

- **Minor: E3's claim read decays the evidence to the claim time by default** (D0081; ships with D0080 in the release after 1.2.0, not in 1.2.0). `estimator.sites_at` (`CLAIM_READ` "decayed") applies the forgetting law's discount (`FORGET.claim`) from each component's last update to the claim time, whatever the filter did between answers; before, a run filtered without `decay_read` was read as last updated. The filter, its predictive and its evidence history are unchanged, a run with `decay_read` reads as before, and NEST's shared level and the random-effect effects are added as stored. A pre-registered research study on simulated worlds with known claim truth found the lazy read over-promised claims under premise P4 where the learner state moves and forgets, and the decayed read held P4 on both of its worlds, with fewer claims. **The earlier read is `sites_at(..., read="filter")`** (`CLAIM_READ_EARLIER`), byte for byte; `estimator_recovery.py`, `diag/e3_forgetting.py` and the lazy-read checks in `model/checks.py` pass it, so stored results, the fast tier and the smoke test are unchanged. Six tests (`checks/test_e3_claim_read.py`: EARLIER, DEFAULT, DECAY-RUN, SHRINK, LATER as Hypothesis properties, GUARD). No band, target, fast target, plant or reference moves; no specified function changes.

- **Minor: E3's fading read starts from learners' first answers, and E3 says when it does not fade or may claim too much** (D0090; `model/estimator.py`, `checks/test_e3_fading.py`). `calibrate(fade_select=...)` now fits the starting point on each learner's first three answers on a component (`first_encounter` 3), the setting the read was tested with; without the fading read it is 0, as before, and a number you pass wins. It ships as the fallback fixed in advance, not because it won: against 0 it forecasts a learner's first answer on a component better and answers overall a little worse. **Its mastery claims are still being studied.** In simulated learners who practise several skills and forget very little, they are more cautious than 1.2.0's: almost none are wrong, and many more that would have been right are withheld. In the logs of two real courses they were not always more cautious; they promised a little less too much than 1.2.0's. Every version promises more than learners show when they come back to a skill, and more so after a long break. **A known limit of the fit:** E3's estimate of how much learners differ stops at a fixed 40 steps and does not show that it has settled; no rule chose the number, and a better fit is being worked on. When `calibrate` gets no selection learners, `m.meta["calibrate_defaults"]` now says that old evidence does not fade. It also warns when learners practise one component each and `first_encounter` is 0. **A limit of the released 1.2.0:** E3's mastery claims can be too confident when learners practise only one skill. The estimate of how much learners differ then shrinks towards zero, and in simulated learners claims follow the number of attempts more than the answers. In simulated learners with one skill, first claims promised clearly more than they kept; with two or more skills they did not. If your data has one skill per learner, calibrate with `first_encounter=3`. No simulator value, band, target or fast-tier check moves.

- **Minor: E3 fades old evidence by default when it is given selection learners, and its nested learner level is off by default** (D0090, which replaces D0080's default; no release has had the level on). `calibrate(fade_select=...)` now fits the fading read (`estimator.FADING_FIT`: the evidence fades before each forecast, and the gap term) and chooses its rate on those learners from `FADE_RATES`; `run_filter(fade_rate=...)` raises the forgetting law's retention to it, and claims fade at the same rate. `calibrate()` without selection learners keeps the lazy read, byte for byte. `nest="default"` is now off (`E3_NEST` None); `nest="on"` gives D0080's calibration byte for byte (`E3_WITH_NEST`), and a caller that passed `nest_select` and relied on the default must now pass it. In pre-registered development readings on four public corpora, with one repeated on more learners after a stratum came out too noisy, the fading read was better overall on all four and passed the adoption rule; the level was better overall and worse on a learner's first answer on a component on two of the four. The cost: without selection learners the default forecasts a little worse over all answers than with the level. No fast-tier, band or target change (new `checks/test_e3_fading.py`; `checks/test_e3_nest_default.py`).

- **Minor: E3's nested learner level on by default, with the shared-level claim rule** (D0080; ships in the release after 1.2.0, not in 1.2.0). `estimator.calibrate(nest="default")` sets NEST on the calibrated model: its variances chosen by `select_nest` on selection learners passed as `nest_select`, else `NEST_DEFAULT` (su2 .1, sd2 .025). Items and prior are unchanged. `claim_level` (rule `CLAIM_LEVEL` "shared") adds the shared level to claims (`nest_claim`); "component" reads the component posterior alone. The default resolves to off, with a note, beside the graph prior, K16, item variances, a grading likelihood or the gap term, and at run time beside the format offset or the random-effect option (`out["nest_off"]`). The earlier behaviour is `calibrate(nest=None)` (in `E3_EARLIER`, `E3_POOL_K16P` and the new `E3_BEFORE_NEST`), `run_filter(nest=NEST_OFF)` and `claim_level(rule="component")`, byte for byte (`checks/test_e3_nest_default.py`); stored-result scripts pass `nest=None`. Fast tier, smoke test, bands and targets unchanged.

- **Patch: a nested learner level inside E3, off** (`estimator.run_filter(nest={"su2", "sd2"})`, `set_nest`, `select_nest`, `pick_nest`, `nest_claim`, `NEST_GRID_U`, `NEST_GRID_D`). Each learner carries a shared level u ~ N(0, su2) and one deviation per answer format, d_MC and d_CR ~ N(0, sd2); an answer in format f has the offset u + d_f on its linear predictor. The three are one Gaussian per learner, stepped jointly with E3's component states as the random-effect option's joint mode is, so E3 stores each component's evidence net of the learner's offset. Its corners are E3 (both 0), the single learner level (sd2 0: the joint random-effect mode with no day effect) and the learner-by-format offset (su2 0); with every answer in one format it is the single level at su2 + sd2. Claims read the component posterior alone; `nest_claim` gives the shared level's mean and variance for a caller that adds it. Both variances are chosen per corpus on training learners from the product of the grids, ties to the smaller su2 + sd2, then the smaller sd2. Built so that a research study can compare the nested level with its two corners under the programme's adoption rule; no default changes. Built on E3's default path only: with the graph prior, K16's loadings, the random-effect option or the format offset it raises. Off (no `nest` in `m.meta`, the default) or at (0, 0), E3's outputs are unchanged byte for byte. Ten tests (`checks/test_e3_nest.py`: OFF, META, CORNER-ONE, CORNER-FO, ONE-LABEL and SHRINK as Hypothesis properties, SHRINK (joint), CLAIMS, SELECT, GUARDS). No default, band or target moves; no specified function changes (run_filter marked unchanged for the spec).

- **Patch: a learner-by-format offset inside E3, off** (`estimator.run_filter(format_offset=...)`, `set_format_offset`, `select_format_offset`, `FORMAT_OFFSET_GRID`). Each learner carries two levels, one per answer format (selected or constructed, `Obs.mc`), on the linear predictor of their answers in that format, filtered jointly with E3's component states: the random-effect option's joint step with its learner level indexed by (learner, format) and no day effect. Because the offset shares each answer's site, E3 stores each component's evidence net of the learner's format level, so the one-step forecast and E3-issued claims both change; claims read the component posterior alone. The variance sf2 is chosen per corpus on training learners from the grid (0, .0125, .025, .05, .1, .2), ties to the smaller (0 is E3). A research study (a pre-registered development reading on a public corpus with both answer formats on the same learners, the format set by the item's author) adopted it as an option under the programme's adoption rule, beyond a format-shuffled control and no worse in any declared stratum; whether it becomes a default waits on a second corpus. Built on E3's default path only: with the graph prior, K16's loadings or the random-effect option it raises. Off (no `format_offset` in `m.meta`, the default) or at sf2 0, E3's outputs are unchanged byte for byte. Eight invariants as tests (`checks/test_e3_format_offset.py`: OFF, META, ZERO, SHRINK (Hypothesis), UNSEEN, CLAIMS, SELECT, GUARDS). No default, band or target moves; no specified function changes.
- **Patch: E3's population prior by marginal maximum likelihood, an option off by default** (`estimator.calibrate(stage2="mml", cycles=1|2, mml_workers=1)`; `model/e3_mml.py`: `prior_mml`, `fit`, `prepare`, `theta_at`). With `stage2="mml"`, calibrate's stage 2 fits the prior (mu_k, lambda_k, D_k) by marginal maximum likelihood with the items held, E3's bifactor state integrated by adaptive Gauss-Hermite quadrature (Gibbons & Hedeker 1992; Pinheiro & Bates 1995; Rabe-Hesketh, Skrondal & Pickles 2005), started from the default stage 2's prior and with fit_dense's own regularisers, in place of the cells linearised at stage 1's theta. `cycles=2` runs one more cycle: the calibration again from the first cycle's stage-3 items, beta and asymptotes (theta re-estimated at them), the MML prior refitted there, then stage 3 again. `m.meta["stage2"]` records it. On static data drawn from E3's stated form with the true items given, the default stage 2 under-reads the general and local shares and the MML prior recovers them. Documented as a per-corpus calibration for corpora whose structure is close to E3's model (few items per component, many repeated answers per learner and component), where it recovers its own generator; not recommended where that recovery check fails (for example many sparse items per component, where the bias enters through the items, which the option holds). Off (`stage2="cells"`, `cycles=1`, the defaults) calibrate is unchanged byte for byte and `m.meta` gains no key. Tests (`checks/test_e3_mml.py`): OFF (Hypothesis over random worlds, byte-identical to the code before the option), RECOVERY (the synthetic static check, within .03, and the default cells miss it), PARITY (cycles 1 and 2 against the reference implementation on a fixed simulated input, `checks/e3-mml-parity.json`), INVARIANTS (Hypothesis), WORKERS, SCOPE. No default, band, target, fast target, plant or reference moves; no specified function changes.

- **Contributor registry** (`CONTRIBUTORS.yaml`). Contributors opt in to be named as authors of the daily versions and milestone releases that ship their merged work, by adding their own entry (GitHub login, name as cited, optional affiliation and ORCID) from their own account; removing it opts out from the next version on. The maintainer is the first entry. No code, default, band or target changes.

- **Patch: composability, a learner's structure state for a skill family, off** (`model/composability.py`: `Config`, `and_gate`, `response_p`, `transition`, `simulate`). A candidate mechanism for learning as representational restructuring: besides each skill's mastery a learner carries a state z for a skill family. Composable (z = 1), a multi-skill item is answered from its parts by the conjunctive gate inside the slip-and-guess envelope, so a never-practised combination is answered as a practised one with the same component masteries; associative (z = 0), each combination is learned only by practising it, as an item, so a never-practised combination is answered at the association trace's start whatever the components. z moves from 0 to 1 at a count of distinct combinations met, with a hazard rising in that count, or on an instruction event that names the structure, and never returns. `simulate` draws answer logs from seven floor worlds on one layout (W1 associative matched to W2 on every practised combination, W1t associative traced, W2 compose-only, W3 switch at a count, W4 learning-rate change, W5 strong general factor, W6 rising discrimination), for a pre-registered test of whether answers on unseen combinations separate the two structures. Off (`COMPOSABILITY_ENABLED = False`), every combination is answered by the AND gate and nothing in `world.py` calls the module, so no output changes; wiring it into `world.py`'s hyperedge items is a separate change. Eight invariants as property tests (`checks/test_composability.py`: OFF, MONO, RANGE, SEEN, INDEP, W1W2, NSTAR, PROBES). No default, band or target moves; no specified function changes.

- **Minor: E3's K16 loading fit off by default again; EB item pooling stays the default** (D0078, replacing D0077's K16 default; ships in the same release as D0077). `estimator.calibrate`'s `loadings_tau` "default" now resolves to `E3_LOADINGS_TAU = None` (no K16); `item_pool` still defaults to `("eb", 1)`. D0077's K16P stays an option: `loadings_tau=E3_K16P_TAU` (.15), or `E3_POOL_K16P` for D0077's whole default calibration, bit for bit what `calibrate()` did under D0077. The research programme's pre-registered replication of D0077 on two more corpora read pooling better overall where components hold several items, and K16P not: worse overall than pooling alone on one corpus, and withdrawn on the other after its detection floor failed; under the programme's adoption rule (better overall on each corpus, no worse than a stated margin in any stratum) it is not a default. `checks/test_e3_pool_k16p.py` now pins the pooling-only default (DEFAULT, RESOLVE) and runs COMPOSE, SPARSE and BCENTRE on `E3_POOL_K16P`. `E3_EARLIER` and every stored-result script are unchanged, so the fast tier and the state-estimator smoke test are unchanged. No band, target, fast target, plant or reference moves; no specified function changes.

- **Minor: E3's calibration defaults, EB item pooling and K16 at TAU .15 on the pooled items** (D0077; ships in a release, not before; its K16 default is replaced by D0078 above). `estimator.calibrate` now defaults to `item_pool ("eb", 1)` (`E3_ITEM_POOL`: stage 3 pools every item toward its component centre by empirical Bayes) and `loadings_tau .15` (`E3_LOADINGS_TAU`: K16's loadings fitted after the pooled stage 3, each item's b refitted jointly with them on every item with 30+ calibration rows, b's prior centred on the pooled b; items under 30 rows keep their pooled (a, b) and N1). The graph prior stays the caller's input. A default not built with the other options resolves to off and `m.meta["calibrate_defaults"]` says so (a grading likelihood skips stage 3; K16 is not built with the gap term or item variances); an explicit request there still raises. Research studies e3-item-pool, e3-pool-k16, e3-k16-bfix and e3-k16-bhybrid (development readings on XES3G5M's training learners, with the model-coded LLM graph prior at w .75) found pooling and K16 add: +.00312 [+.00295, +.00328] nats per held-out answer over the earlier default items (+.00240 pooling, +.00072 K16 on the pooled items), with K16's joint b refit kept over loadings-only K16; one corpus so far, and a replication on two more is to read before the release that carries it. **The earlier calibration is `E3_EARLIER`** (`item_pool="centre"` or None, `loadings_tau=None`), byte for byte what `calibrate` did before; every script here that produced a stored result (the flights, `estimator_recovery.py` and its callers, `preflight2.py`, `estimator_spread.py`, `flight2.py`, `diag/e3_forgetting.py`, `diag/missing_switches.py`) and the existing tests now pass it explicitly, so the fast tier and the state-estimator smoke test are unchanged. Nine invariants as property tests (`checks/test_e3_pool_k16p.py`: WIDTHS (EB widths in [.05, 3], both bounds reached), NOROW, S0 (s -> 0 the centre), SINF (s -> inf the unpooled fit), DEFAULT, COMPOSE (the default is `fit_loadings` on the pooled stage 3, bit for bit), SPARSE, BCENTRE (b's prior centred on the pooled b), RESOLVE). No band, target, fast target, plant or reference moves; no specified function changes.
- **Patch: four checks that catch faults of kinds found before at run time** (new `checks/test_step_invariance.py`, `checks/test_locality.py`, `tools/check_settles.py`, `checks/test_check_settles.py`, `checks/test_ci_wiring.py`, `.github/workflows/ci.yml`; no value, model output, band or target moves). (1) An idle gap taken in one call, in two or day by day must leave the same state, in every built memory form. #665 is listed as a strict known failure at the default, only for learners whose short-lived loss crosses the floor: the test fails if it spreads, and fails if it is fixed and still listed. It also found that seven memory switches that are off by default (`G9_GFIX` 0, 2 and 3; `G9_CONS` 1, 3 and 4; `R30_LAB_DAYS`) depend on how a gap is cut above the floor too. (2) An event must leave every learner who took no part unchanged, byte for byte (the fault of #612). (3) A changed function that gains a loop or a scipy fit that does not say whether it settled is refused on a pull request (the fault of #621). (4) A test file or test function that no workflow runs is refused. The `spec` job is split in two, so the estimator's tests run beside it.
- **Patch: a stricter check that no held-out number is written beside its name in a comment** (`tools/check_sealed_values.py`; no value, model output, band or target moves). In a comment the distance on the line no longer matters, the comment lines directly above and below count, and units and fractions are read as numbers. A pull request that adds such a hit fails. Hits already in the repository are counted in a notice that does not fail, until a reader has gone through them.
- **Patch: E3's population prior can be fitted until it settles, off** (new `model/e3_prior.py`, `checks/test_e3_settled_prior.py`; `calibrate(prior_fit="settled", prior_level=...)`; no default, value, model output, band or target moves). The prior says how learners differ before E3 has seen their answers. By default its fit takes 40 steps from one start, and where answers say little of a skill it can still be moving when it stops. The option goes on until the distance left to go is under 1e-7, and raises an error if 3,000 steps are not enough. Some skills have two answers that both hold, so it starts from a low and a high place, looks for better peaks, and keeps the highest. A few made-up skills at a variance you give, `prior_level`, stop all the spreads from shrinking together. That number has no default: where answers say little it moves the result. The option takes about twice as long as the default fit: 3.3 s against 1.6 on 240,000 made-up learner-skill pairs, and more where it has other peaks to try. `fit_dense`'s start and step are now functions of their own (`prior_start`, `prior_step`), which both fits use. Not built with `stage2="mml"`. Whether it should be the default is not settled here.

## 1.2.0 (tagged v1.2.0; minor, research release learning-model-2026 1.2.0)

A minor release (VERSIONING.md): LAPSE-RLC becomes the default claim reader (D0075, held back from 1.1.1), which changes
what a mastery claim says by default but not the simulated learners; and one release-base correction, `V8E_PHI_U` .975
to .976 (D0076, a value rounded twice), which moves the default outputs of the v8 value stack. 1.2.0 takes every change
merged into `dev` before the release (maintainer, 16 Dec 2026: a version takes every correction found before its
release), so it also carries the sourced-figure corrections of #540, the wiki references of #536 to #539 and #542, the
data requests (#525) and four estimator options that are off by default (#523, #524, #535, #537). Every change other
than D0076 and the claim reader is a switch or option that is off by default, a record, a check, the Lean specification
or the site, and leaves the release base's outputs unchanged. The research release that reports 1.2.0 is
learning-model-2026 1.2.0 (a new version of 1.1.0, [10.5281/zenodo.24987476](https://doi.org/10.5281/zenodo.24987476);
its own DOI is [10.5281/zenodo.25579774](https://doi.org/10.5281/zenodo.25579774)).

- Simulator commit: the release merge into `main` carrying this entry, tagged `v1.2.0`; its code is that of `dev` at
  8c8c713b642a5a71e47ab7ad2091da3760fee571 with this entry, the Lean specification's cut-over and the component
  appendix rebuilt from the registry (`model/out/release/component-appendix.md`). The code was first frozen at
  8bef95a9104643c1dfe4b8758a165d7018cd47c6 (the merge of #522); the merge of `dev` into the release branch brought in
  every later change.
- Release base digest: `c6e49e9e1f3fa037`, unchanged since 1.1.0 (`checks/reference/base.json`, checked by the fast
  tier's BASE check): the digest covers the base's switch set, which D0076 does not change.
- Fast tier reference, regenerated for D0076 and for the evaluator's day end: `checks/reference/release-base-n500-seed0.json`, SHA-256
  538c55b3d2899e190690beb2f2cce46fbb660e50bf472820fa2970a59075a1f0 (D0076 alone: 41dff6536cd75c1dfce357576a4c1f4bba33c0c54c657c62fafd318236cce032; 1.1.0 and 1.1.1:
  3ece7e15370a2a6cd542460cce43144a8671339ab34f4c6f00a328284f52aea6); `checks/reference/base.json`, SHA-256
  30a10f88dc7e0e9e9a659e438b418e9a7b66286a3eef9d8cdd591e36f705f323, unchanged. The 16-seed SDs
  (`checks/fast-targets-sd.json`) are regenerated too.
- Target registry: SHA-256 of the listing `<sha256>  <path>` of the three files, sorted by path,
  29752ac091c93bbc3119f5c5d9db0243e9365923e4d1d4fcd27ed56c61d068f8 (1.1.1:
  d8e18dbdf25a88912b127450e4ab14c816e61cfa593beda2249b061f315d53c2); only sources and wiki references changed, no band.
- Lean specification: spec of version 1.2.0 (`formal/supports/LearnerSimSpec/SPEC.json`, `simulator_commit` 8bef95a9104643c1dfe4b8758a165d7018cd47c6);
  the 1.1.0 spec plus `DecayGap.lean` and `ClaimReader.lean`; six function hashes re-recorded (`school_day`,
  `_g9_m1_event`, `attempt`, `rate`, `attribute`, `run_filter`), each carried by an `unchanged` record kept as history.
- Default model output: changed by D0076 (`V8E_PHI_U` .976): 496 of the 739 seed-0 scalars of the fast tier's reference
  move; every fast target stays in band; on seed 0 P2_self_concept falls to .138, below its band [.15, .60], so the P2
  pattern check fails there (band review `model/reviews/2026-12-16-band-review-v8e-phi-u.md`). The claims a mastery claim
  issues also change by default (`CLAIM_READER` `"lapse-rlc"`).
- Errata: none. Settings registry: 624 entries (1.1.0: 583), every added one behind a switch or option that is off.

Corrections in 1.2.0 (each a value or a source found wrong before the release):

- **A delayed check ends the day of the last practice** (code fix). `evaluate.run_arm` and
  `patterns.il_interleaving` jumped to a delayed check straight after the last practice session, so that day's end
  (the forgetting floor's peak, helplessness, chunks, the two-store day end) was never applied and its gain was missing
  from the floor `decay_to` forgets toward. The new `world.end_of_day` applies those updates, in `school_day`'s order,
  without moving the clock or drawing a random number, and both now call it before `decay_to`
  (D0079; `checks/test_end_of_day.py`; band review `model/reviews/2026-12-19-band-review-evaluator-dayend.md`). Delayed
  evaluator readings rise slightly; on the fast tier's reference five IL statistics move (IL1_d1 .41266 to .41325,
  IL1_d30 .23421 to .25924), and no fast target or band changes.
- **Release-base correction: `V8E_PHI_U` .975 to .976** (D0076). The weekly AR(1) coefficient of within-class perceived
  support is the source's r .41 (Lazarides et al. 2019 Table 2, grade 5 to 6) taken to the 1/36 power, .97554, rounded
  once. .975 was a second rounding of .9755. Four identity tests compare at .975, the value their pre-switch code reads
  (`checks/earlier_defaults.py`, `BEFORE_D0076`).
- **Sourced figures re-read** (#540; no figure, band or release-base value changes): `P9_testing`'s band [.20, .90] is
  kept and its source note names Rowland (2014) and Adesope et al. (2017) beside Roediger & Karpicke (2006);
  `OCC_PT_SD`'s .508 is cited to Shavelson, Baxter & Gao (1993), TR 361 Table 3, p. 13; `G9_T1`'s role is fitted (D0006,
  row 267's S16T2), not sourced; `R56_POT` stays sourced (.317 x .22 / .62, D0010) and now cites St. Hilaire, Chan & Ahn
  (2024) beside the ten Richland et al. (2009) means.

Changes merged since 1.1.1 that had no line below when the release was cut (added here):

- **Lean supports: observation ties, route bounds and coarse grains** (formal/supports only; no simulator code, default,
  band or target changes). Six files added to `LearnerSimSupports` from `dev` with their README sections and axiom-audit
  entries: `ObservationTies.lean`, `MergeExactness.lean` and `ProjectionBound.lean` (README section 27: which knowledge
  structures an observation channel can and cannot tell apart, when a conjunctive merge is exact, and the n - k
  projection bound); `RouteProvenance.lean` and the attained upper Frechet bound in `MultipleClaims.lean` (section 28 and
  section 8: sharp bounds on unaided success when some correct answers came by another route, and the joint claim a set
  of marginal claims entails); and `Lumpability.lean` (section 29: claim sufficiency and strong lumpability of coarse
  grains). Brought onto the release branch by cherry-picking the `formal/`-only commits of #548, #549 and #550 from `dev`;
  every file outside `formal/` except this changelog is byte-identical to the release branch before it.

- **Wiki references: pooled sources linked** (D0028 form; no model output, band or target moves). The pending `wiki:` references for sources that now have learning-wiki observation records point at them: Shavelson 1993 and St. Hilaire 2024 (`derived_in`), Levin 1993, Wu 2021, Custers 2010, Pyc 2009 exp 2, Loibl 2017, Sabella 1999, Zhang 2019, Heathcote 2000, van der Maas 2006, Ocumpaugh 2013, Steinle & Stacey 2003, Kalyuga 2003, Putwain 2019 Table 3 and TIMSS 2019 Grade 4 (Yin & Fishbein 2020), as pooled references; Snell 2007 Fig. 2 ages 9, 10, 12 and 13 as figure references that match. Three entries' citations gain the DOI or author-year their record is matched on (Levin 1993, Ocumpaugh 2013, Yin & Fishbein 2020). `tools/check_wiki_refs.py` accepts a pooled or figure reference to a record with no study DOI when the entry's source text names the record's first author and year (three new cases in `checks/test_check_wiki_refs.py`). Of the references in list form, one pending remains: TIMSS 2015/2011 Grade 4 in V8E2_r_sc_pre, whose entry names no table or value.

- **Release-base correction: `V8E_PHI_U` .975 to .976** (D0076; listed above under Corrections). The weekly AR(1) coefficient of within-class perceived support is the source's r .41 (Lazarides et al. 2019 Table 2, grade 5 to 6) taken to the 1/36 power, .97554, rounded once. .975 was a second rounding of .9755. The release base's switch set and digest are unchanged, but the v8 value stack reads the constant on the base, so outputs move: the fast-tier reference and the 16-seed SDs are regenerated. Every fast target stays in band. On seed 0, P2_self_concept falls to .138, below its band, so the P2 pattern check fails there (band review `model/reviews/2026-12-16-band-review-v8e-phi-u.md`). The constants registry entry now lists `base` among its configurations and points its `wiki:` reference at `lazarides-2019/support-g5-g6-r-student`.

- **Patch: the COVAR-neighbourhood term for cold units, off** (`estimator.covar_map`, `covar_view`, `covar_knn`, `covar_hops`, `covar_item_logit`, `covar_targets`, `covar_features`, `covar_design`, `fit_combiner`, `combiner_forecast`, `combiner_ll`, `COVAR_TERM`). A learner's first answer on a never-met unit is forecast by a logistic model on g's terms (a running residual level g, the item's logit on the MAP learners, log earlier answers, log earlier answers that day) and the estimator's own one-step forecast (E3, with K16's loadings and the graph prior when set); on, it adds the hop-1 COVAR score: the mean deviation from g over units met at hop 1 from the target unit on a co-variation map built from MAP learners only, and its indicator. A research study (the transfer battery, a pre-registered development reading on XES3G5M's training learners) found that the score adds to g's terms and E3 with K16 and the LLM graph prior together, +.00040 [+.00029, +.00052] nats per cold-unit target over 200 family-matched derangements, no worse in either pre-declared stratum; its decision was this term, off by default. Off (`COVAR_TERM = False`, the default) the design is the base's and reads no score; no existing function changes. Seven invariants as property tests (`checks/test_covar_term.py`: OFF, ZERO (a zero score leaves the forecast unchanged), NOREAD (the target row and later rows are never read), MAPONLY, BRUTE, ON, GUARDS). No default, band or target moves; no specified function changes.

- **Patch: EB with its day variance scaled per corpus, off** (`estimator.re_day_scaled`, `pick_day_scale`, `select_re_day_scale`, `RE_DAY_SCALE_GRID`). `re_day_scaled(rec, factor)` is a random-effect setting (an arm's name or a dict) with its day variance sw2 multiplied by factor >= 0; `select_re_day_scale` chooses the factor on a selection set of training learners from the grid (1, 0, .25, .5, 2, 4) by mean per-answer log loss of the random-effect forecast, ties to the factor nearer 1. A research study (e3-session-error) adopted this rival (DAYF) over EB as shipped under the rival rule on both spent corpora it read: the day effect, which on those corpora is almost exactly a session effect, is smaller for E3-A12 than RE_ARMS' simulated fit, and the factors chosen were below 1. The same study found that a separate session offset filtered jointly with E3 beside EB's parallel day effect adds nothing (its selection kept the offset's variance at 0), so no session site is added. Nothing here is a default: `RE_ARMS`, `RE_DEFAULT_ARM` and every existing path are unchanged. Seven invariants as property tests (`checks/test_e3_re_day_scale.py`: NESTS (factor 1 is EB bit for bit), ZERO-W, E3-KEEPS, SCALES, WIDENS, PICK, GUARDS). No default, band or target moves; no specified function changes.

- **Contributor kit: data requests** (`steward/requests/`). Four requests to outside data holders, each with a
  standard-library script (`drq.py`) that the holder runs on its own systems and that returns aggregates only, in the
  steward kit's `steward-aggregates-v1` shape: `offer-log` (the scheduler's logged prediction at serving),
  `assigned-items` (items assigned at random within a skill), `long-retention` (re-tests 7 days to 2 years after
  practice) and `eedi-human-codes` (a human reference for a rule-coded misconception proxy). Each plants both worlds
  of its question on the holder's own design, applies the identifiability screen (version 2) at the holder's size as
  its floor, and scores the real data on the discriminant between the two planted worlds. A synthetic self-test per
  request reproduces `selftest.expected.json` (run in CI). No model code, default, band or target changes.

- **Patch: E3's unit level in the flat form, off** (`calibrate(units=...)`; `estimator.unit_level`, `units_obs`, `units_item_comp`, `module_posterior`). On, each item is tagged with its units (parts of exactly one module) in place of its modules, and E3 runs at unit grain with the units and the general factor and no module node; a module's state is read as the mean of its units' (`module_posterior`, closed form from the posterior's loadings). A research study found the unit level adds to the module model on XES3G5M held-out answers in a static model of E3's measurement form, and the nested form (units and modules both) not shown better than the flat one; the nested form is the named rival and is not built. Practice is counted on the units. Off, `calibrate` is byte-identical to before. Six invariants as property tests (`checks/test_e3_unit_level.py`: OFF, FLAT1 (one unit per module is the module model: items, prior, forecasts and module reads, 1e-9; the identity labelling bit for bit), AGG (the module read against the brute-force joint posterior), TAGS, REACHES, GUARDS). No default, band or target moves; no specified function changes.

- **Patch: E3's graph prior and K16's loading fit, both off** (`run_filter(graph=...)`, `m.meta["graph"]`; `calibrate(graph=..., loadings_tau=...)`; `estimator.band_kernel`, `graph_prior`, `run_filter_graph`, `run_filter_rank`, `fit_loadings`, `k16_fit_items`). The graph prior correlates the components' own parts along a graph and keeps every marginal variance (u ~ N(0, D^1/2 [I - w diag(BB^T) + w BB^T] D^1/2), B the band kernel of the graph's normalised Laplacian), so the filter runs at rank 1 + R; with K16's free loadings it keeps a message on (g, c_k) per learner and component, as `run_filter_loadings` does at rank 1. The loading fit is a stage after stage 3: per item (b, eg, eu) by penalised Fisher scoring on the rank-r filter's recorded predictive moments, two passes, the loadings' prior N(N1, TAU^2) on K16's standardised scale. Together, at w .75 with a model-coded LLM similarity graph and TAU .25, they are the estimator a research study adopted on XES3G5M (a development reading on a spent corpus); nothing here is a default, and the graph itself is the caller's input. Off, `run_filter` and `calibrate` are byte-identical to before (the only added lines are the dispatch and the guarded stage). Twelve invariants as property tests (`checks/test_e3_graph_prior.py`: OFF, W0 (w 0 is E3, and with loadings `run_filter_loadings`, to 1e-9), PRIOR, KERNEL, ROTATION, FIRST, MOMENTS, SCORE, TAU0 (TAU -> 0 keeps N1), REACHES, GUARDS, CALIBRATE). Built for the default path and decay_read only (the gap term, random effects, spare_general and item variances are refused; no claim-time history). `run_filter` marked unchanged for the spec.

- **Patch: a provided mnemonic as a constructed anchor, off** (`MNEMONIC`, default 0; #511). On, a lesson on a component
  whose mnemonic is given rescues unencoded items with a chance set by `MN_A`, and a rescued item carries a trace
  `MN_C (1 + t / MN_HALF)^-1` beside item memory. Its constants were calibrated on Atkinson & Raugh (1975) (#513) and
  recalibrated after an audit (#515: `MN_C` 3.38, `MN_HALF` 14.5 days); the switch stays off. Not a node of the knowledge
  map; no default, band or target moves.
- **Record: PISA 2022 affect moderators rescored** (#514). The source study had scored 15 two-digit-coded PISA 2022
  maths items wrongly; scored by the OECD codebook, anxiety x item demand is -0.011 [-0.016, -0.007] (was -0.022) and
  self-efficacy x demand +0.005 [+0.000, +0.010] (was +0.036), both still supported. Text only in `findings.yaml`,
  `mechanisms.yaml` and `principles.yaml`; no setting reads them. The process-model appendix was regenerated from the
  registry for these values, with cells naming a held-out statistic withheld (#517).
- **Patch: a per-subject fatigue spread, off** (`FAT_SD_BY_SUBJECT`, default `()`; #516). Within `FATIGUE`, a
  per-subject lognormal spread of the fatigue slope; off, or every entry equal to `FAT_SD`, byte-identical; invariants
  in `checks/test_fatigue_subject.py`.
- **Patch: a per-learner position drift of the response logit, off** (`POS_DRIFT`, default 0; #522). A symmetric drift
  of the logit with item position, per subject, with a cross-subject correlation, from its own stream; off, or on with
  every spread 0, byte-identical; invariants in `checks/test_pos_drift.py`. Settings 621 -> 624.

- **Patch: INFL, an interval layer for E3's weeks-out accuracy, off** (`e3_intervals.INFL`, default 0; `accuracy_interval`, `shared_tau2`, `crossfit_tau2`, `inflation_factor`, `interval_score`; constants in `model/e3_infl.json`). On, the interval for a learner's accuracy over n answers after a gap of 7 days or more widens E3's independence interval pbar +- z sqrt(v) by an additive shared-error variance estimated from E3's own forecast errors: pbar +- z sqrt(v + (pbar (1 - pbar))^2 tau2), tau2 = max(mean over learners with n >= 5 of (e^2 - v) / (pbar (1 - pbar))^2, 0). Adopted by the research programme's e3-assimilation dispersion study (ADOPT-INFL: IS(RAW) - IS(INFL) assist17 +0.031 [+0.023, +0.040], bridge06 +0.007 [+0.001, +0.013]; no n band's lower end at or below -.05; 90% coverage .805 -> .883 and .874 -> .906); every constant and both corpora's tau2 (.046, .039) copied by script from the study, none typed. A layer only: E3's state update and forecasts are unchanged (the module imports nothing of the estimator; no specified function changes, so the spec is untouched). Seven invariants as property tests (`checks/test_e3_infl.py`: FACTOR, NESTS, POINT, RAW-AT-ZERO, BOUNDS, ESTIMATOR, CONSTANTS) and REPRODUCES, which recomputes the study's interval scores to 1e-12 from its input aggregates when `E3_INFL_AGG` names them (they derive from licensed corpora and are never committed here, so CI skips it). Off by default under the switch rule; no default, band or target moves.

- **Patch: K16 free item loadings in E3's filter, off** (`run_filter(loadings=...)`, `m.meta["loadings"]`; `estimator.run_filter_loadings`, `k16_identity`, `k16_std`, `k16_from_std`). On, each item's weight on the general level and on each of its components' own parts is free (multipliers eg, eu on E3's coefficients), and the filter keeps a message on (g, u_k) per learner and component in place of E3's scalar message on s_k, so an item can load on both. At zero departure it is E3 to 1e-9; off, run_filter is byte-identical (the only added line is the dispatch); built for the default path and decay_read (the gap term, random effects, spare_general and item variances are refused; no claim-time history). Six invariants as property tests (`checks/test_e3_loadings.py`: OFF, NESTS, SCALE (the scale step to K16's standardised loadings and its rescale invariance), G-ONLY, REACHES, GUARDS); `run_filter` marked unchanged for the spec. Nothing is fitted here and no default, band or target moves; the loadings are fitted by a separate study.

- **Patch: approaches to learning on growth, off** (`ATL_GROWTH`, default 0; `ATL_G`). On, `rate()` (every lesson,
  practice and task gain) is multiplied by exp(ATL_G z(pi)), pi's behavioural side scaling the learning rate beyond
  its routes through effort, optional practice and quitting. The evidence is UNDECIDED (ECLS-K:2011 grades 4 to 5:
  +0.036 [+0.021, +0.051] SD of next-year maths per SD of teacher-rated approaches to learning, under the 0.05 margin),
  so this is test-first and a fit keeps 0 in range. `ATL_G` 0.05 is a placeholder; not fitted, no band. Off, and on
  with ATL_G 0, byte-identical (`checks/test_atl_growth_identity.py`); seven invariants as property tests
  (`checks/test_atl_growth.py`); `rate` marked unchanged for the spec; floor in `experiments/sel-atl-growth-floor`.
  No default, band or target moves.

- **Patch: anxiety x item demand on test sittings, off** (`ANX_DEMAND`, default 0; `ANX_DC`, `ANX_DC2`, `ANX_DO`,
  `ANX_O`, `ANX_OMIT_P`). On, every learner carries a maths-anxiety trait (N(0, 1), its own stream, independent of
  every other state), and `test_score` reads it against each item's demand (difficulty less the cohort's mean ability
  on the item's component, standardised over the sitting). Answer channel: the observed credit logit gains
  (ANX_DC a + ANX_DC2 (a^2 - 1)) dz, centred so a sitting's mean logit is unchanged. Omission channel (ANX_OMIT_P > 0):
  an item is omitted, scored not correct, with chance logistic(logit(ANX_OMIT_P) + ANX_O a + ANX_DO a dz). The
  constants hold PISA 2022's printed values (findings.yaml F-pisa-affect, rescored) as placeholders; nothing is fitted
  and there is no band. Off, and on with every strength at 0, the run is byte-identical to the code before it
  (`checks/test_anx_demand_identity.py`); eight invariants are property tests (`checks/test_anx_demand.py`); the
  detection floor reads the study's own statistic on simulated sittings (`experiments/sel-anx-demand-floor`). Practice
  attempts are unchanged. No default, band or target moves.

- **LAPSE-RLC refitted: N = 45** (D0075's note of 11 Dec 2026; `model/claim_reader.py`, `LAPSE_RLC`). The 1.2.0
  default claim reader's recency window was chosen from fits that had not converged (one cold start per N); refitted
  from several starts with a convergence check, the registered rule (largest training likelihood) picks N = 45, and
  `LAPSE_RLC` takes that fit's N, theta and sigma (theta -2.624, 1.362, .009, -.610, -.887, 6.266, -.300, -.252; sigma
  .561; was N = 1). `checks/claim-reader-parity.json` regenerated from the reference implementation (E3's digest
  unchanged). Re-computed on the worlds it was read on, N = 45 holds P4 as N = 1 did, with slightly fewer claims. Only
  LAPSE-RLC's claims move; E3's claim (`reader="e3"`), every simulated learner, the release base, the fast tier and
  every target are unchanged (band review `model/reviews/2026-12-11-band-review-lapse-rlc-n45.md`).

- **Spec: the claim readers, E3's claim and LAPSE-RLC** (`formal/supports/LearnerSimSpec/ClaimReader.lean`, spec of
  version 1.2.0; no code change). Lean definitions of `decide`, `_lapse_tail`, `lapse_mass`, `lapse_features` and
  `read_claims` with every constant a symbol, and 59 theorems, standard axioms only: bounds (masses, lapses, `LI`), the
  sign of each input (posterior mean, each design input against its coefficient's sign, the lapse, a learner's and a
  pair's errors), exactly when a claim is issued, sent to review or withheld, where LAPSE-RLC keeps E3's decision (no
  taught neighbour), its fixed points (no lapse, a floor at the cut), and the rival pair with E3's claim: LAPSE-RLC's
  mass is never above E3's, so where it issues E3 issues or reviews. `ClaimQuantile.claim_via_lower_quantile` is
  restated on the new definitions. Property tests `test_claim_lapse_threshold`, `test_claim_lapse_mass`,
  `test_claim_lapse_features` and `test_claim_reader_verdicts` run the same statements on the Python; `SPEC.json`
  hashes the six functions and records `CLAIM_READER`, and the drift guard now also reads `abbrev` and `inductive`
  definitions. Found and reported, not fixed: the docstring's `pbar` "0 for a learner with no unannounced answer" (it
  is `LI` that is 0), and `LI`'s fitted coefficient is negative. No default, band or target moves.

- **Spec: a constant log gap across delays means equal decay rates; the drift guard checks named tests**
  (`formal/supports/LearnerSimSpec/DecayGap.lean`, no code change). Proved, standard axioms only: under an exponential
  or a power decay law, two learners' log recall differs by the same amount at two distinct delays exactly when their
  decay rates are equal, and the gap is then their starting-level difference; on the spec's memory definitions, the
  labile term `G ret` (equal stabilities) and the durable excess over the floor (equal half-lives). Property tests
  `test_labile_log_gap` and `test_durable_log_gap` run the same on `_g9_m1_ret` and `decay_to`. The drift guard now
  fails when `SPEC.json` names a property test that does not exist or is not run; it found `test_school_day_calls`
  (decay_to once per school day, at the day's time, before lessons and attempts) named and never written, now written.
  No default, band or target moves.

- **Patch: M1 can give a failure with the answer shown a retrieval-sized stability gain, off** (`G9_M1_FB`, default 0).
  Off (the release), a failed retrieval followed by the answer adds a study-sized increment to M1's stability
  (`G9_T1 x G9_R102_AS x (1 - R)`, about .11 day on a fresh trace), where a success sets it to at least 33.6 days and then
  multiplies it. On (> 0), the failure multiplies the stability by `1 + (G9_M1_FB - 1)(1 - R) / (1 - e^-1)`, as a success
  does with `G9_M1_M`; lessons and restudy keep the study increment. Built as a rival to M1's corrected-error rule (a
  reading on Duolingo HLR block data finds the release's corrected-error gap widening where the data's holds constant).
  Not fitted, no band. Off, every output is byte-identical (the fast tier's IDENTITY, and `checks/test_g9_m1_fb.py`,
  which also carries the switch's invariants as Hypothesis property tests). No default, band or target moves.

- **Patch: E3's forecast can spare the general factor from forgetting, off** (`run_filter(spare_general=True)` or
  `m.meta["spare_general"]`, default off). On, the forecast reads the general factor's posterior from a second evidence
  store that receives the same sites but never decays, and each component's own part from the decayed store, so
  forgetting reaches only the component-specific part of the learner's state. Sites, history and claims read the
  decayed store as before. Built for a decay-rivals study (its SPARE arm). Off, every
  output is byte-identical; with no time elapsed, or with forgetting "none", on equals off bit for bit
  (`checks/test_e3_spare_general.py`). No default, band or target moves.

- **Patch: helplessness lasts its school day, off** (`HELP_DAY`, default 0). Off (the release), learned helplessness
  decays by `HELP_DECAY` (.7) a school day with no bound, so on solvable practice its per-learner spread grows like a
  random walk in the number of ability-attributed failures and lowers the mean accuracy of any later topic in the
  domain: the order-baseline study found it is what makes teaching A before B lower B's
  practice accuracy at the release. On (1), helplessness is cleared at the end of the school day it arises in: Diener &
  Dweck 1978 observe the deterioration within one session of unsolvable problems and report nothing across days or
  topics, and `HELP_TAU`, `EFF_TAU` and `HELP_DECAY` are registered unsourced. Not fitted, no band, not registered.
  Off, every run is byte-identical (the fast tier's IDENTITY, and `checks/test_help_day.py`, which also carries the
  switch's invariants as Hypothesis property tests). No fast-tier statistic, band or target moves.

- **Patch: a prerequisite order for the lesson's encoding gate, off** (`PREREQ_GATE`, default 0). Three forms the
  methods review of a prerequisite order put to test, behind one switch: 1 P1r (the anchor over a component's direct
  prerequisites, read at current recallability), 2 P2 (a conjunctive gate: a soft minimum over them), 3 P1 (P1r without
  recallability, a rival). The directed graph is data: `set_prereq_graph(w, links, components)` takes a course's links,
  each with an evidence status and a state (`a>b`, `b>a`, `either`, `exists`), and a KC-to-component map, which is how
  a teaching order is passed; else `PREREQ_GRAPH` (a JSON file), else curriculum position. Not fitted, no band, not
  registered. Off, every run is byte-identical (the fast tier's IDENTITY, and `checks/test_prereq_gate.py`, which also
  carries the closed forms' invariants as Hypothesis property tests). No fast-tier statistic, band or target moves.

- **Minor (1.2.0): LAPSE-RLC is the default claim reader** (D0075). `CLAIM_READER` moves from `"e3"` to
  `"lapse-rlc"`, so a mastery claim read with no reader named is an unannounced claim: where the component has a taught
  neighbour it allows for the learner choosing the neighbour's procedure, and elsewhere it is E3's decision unchanged.
  It changes what a mastery claim says, not the simulated learners, the release base or E3's posterior; no fast-tier
  statistic, band or target moves. E3's claim as flown stays available as `reader="e3"`, named as an announced claim,
  byte-identical (`checks/test_claim_reader.py`).

## 1.1.1 (tagged v1.1.1; patch on 1.1.0, research release learning-model-2026 1.1.0 unchanged)

A patch (VERSIONING.md): every change since 1.1.0 that leaves the release base, the fast tier's reference and every
number the research release prints unchanged. The one minor change made since 1.1.0, LAPSE-RLC as the default claim
reader (D0075), is held back for 1.2.0 (above): in 1.1.1 `CLAIM_READER` stays `"e3"`, with LAPSE-RLC available by
name. The research release read by 1.1.0 and 1.1.1 alike is learning-model-2026 1.1.0, DOI
[10.5281/zenodo.24987476](https://doi.org/10.5281/zenodo.24987476) (published 8 Dec 2026).

- Simulator commit: the release merge into `main` carrying this entry, tagged `v1.1.1`.
- Release base digest: `c6e49e9e1f3fa037`, unchanged (`checks/reference/base.json`, checked by the fast tier's BASE
  check).
- Fast tier reference, unchanged: `checks/reference/release-base-n500-seed0.json`, SHA-256
  3ece7e15370a2a6cd542460cce43144a8671339ab34f4c6f00a328284f52aea6; `checks/reference/base.json`, SHA-256
  30a10f88dc7e0e9e9a659e438b418e9a7b66286a3eef9d8cdd591e36f705f323.
- Target registry (`model/targets.yaml` and its parts): SHA-256 of the listing `<sha256>  <path>` of the three files,
  sorted by path, d8e18dbdf25a88912b127450e4ab14c816e61cfa593beda2249b061f315d53c2 (1.1.0:
  b72c183a550f14570a9a6b77a5a5460793d1edf074ea9df8dc2ab532ca78a731). It changed in three ways. The held-out targets' `discriminating` fields were rewritten (#483, band
  reviewed). Nine rows that D0064's practice-observation fit already used in 1.1.0 are now recorded as tuned, with
  their `fitted_by` filled (#494, band reviewed): a correction of the record, since the fit itself, its constants and
  `score.NOT_CREDITED` are unchanged, and the eight provisional rows stay report-only or fit-band. Two post-error targets were registered before any value was read (#468). VERSIONING.md lists new
  targets under minor. These two ship in a patch because they are registered only: neither is answerable on data held
  or open, neither is scored, and no count or number in the research release includes them.
- Errata: none. No published number, verdict or figure changes.

- `FATIGUE` (default 0, no model output changes; #499): the stamina rival, per-learner test fatigue on top of
  `STAMINA`, owned by effort-state. Its terms are a mean-one multiplier per learner and subject correlated `FAT_RHO`
  across subjects, expertise (`FAT_EXP`), training by practice days in the subject or every subject (`FAT_TRAIN`,
  `FAT_TRAIN_SCOPE`), and recovery over a break between parts (`FAT_BREAK`, `FAT_RECOVER`). It is byte-identical off,
  and on with every term at 0; it draws from its own stream (`checks.py` `Lemmas.test_fatigue_rival_switch`). Each
  arm's readout is in `model/diag/FATIGUE-RIVAL.md`: raw accuracy slopes correlate across subjects through shared
  ability alone, so a data test must estimate the slopes as latent parameters.
- `model/claim_reader.py`, the mastery-claim readers, behind the switch `CLAIM_READER` (default `"e3"`, no model
  output changes). `"e3"` is E3's claim as flown, read on the continuous domain curve (the crossing solved on the
  curve, never on a fixed grid; a decision within 1e-12 of its threshold goes to review) and named as an announced
  claim. `"lapse-rlc"` is LAPSE-RLC, an unannounced claim: on a cell whose component has a taught neighbour, a
  logit-normal lapse to a neighbour's procedure with recency, learner, component and practice terms, fitted on
  simulated worlds of LearnerSim at #426 (research programme study claim-lapse-recency); with no taught neighbour it is
  E3's decision. Every claim states its condition and target (the domain score on a typical day) and leads with its
  central credible interval at the level matching tau. `checks/test_claim_reader.py` (in CI): at the default every
  decision is byte-identical to E3's, and LAPSE-RLC reproduces the implementation it was ported from.
- `NO_AGE_INPUT` (default 0, no model output changes): the age-development rival "no age dependence beyond capacity"
  (#342) built behind a switch. 1 drops the cycle from `age()`, so puberty, peer weight, the optimism that fades with
  age and the sleep window's age table read the cycle-0 ages at every cycle, while capacity keeps growing. Within
  cycle 0 (every run at `AGE_CYCLES` 0) it changes nothing; property tests in `checks/test_no_age_input.py` (CI's
  `spec` job). It is scored by a separate study.
- The post-error target (#458) is registered as two targets before any value is read
  (`experiments/post-error-split`): misconception-trap items, where the current form allows a positive gap
  (`correct_error`), and other items in cued practice, where it allows at most zero. Uncued items are left out: a
  confusion trains discrimination more than a correct choice, so the gap there has no fixed sign. Neither target is
  answerable on data held or open (no corpus tags misconception-trap items). No model output changes.
- E3's `decay_read` (decaying the evidence to the answer's time before the forecast) stated and tested, no model output
  change: with one component the decayed predictive mean equals the lazy one at zero gap and is never above it when the
  evidence sits at or above the prior mean (`E3.predictive_mean_decay_one`, `predictive_mean_decay_le`, `mk_one`;
  property test `test_e3_decay_read_forecast`). Held-out answers did not decide between the reads (better on KDD Cup
  Bridge to Algebra 2006-07, worse on ASSISTments 2017), so the default stays lazy.
- `formal/supports/LearnerSimSpec/`, the Lean spec of the code at version 1.1.0 (no model output changes). Memory and
  forgetting, the practice gain, the observation model, the school day's call structure and E3's state update are
  Lean definitions with symbolic constants, 90 theorems proved of them (bounds, signs, fixed points, the call
  structure), existing `formal/supports` results restated against them. Each definition names the functions it
  specifies with their source hashes (`SPEC.json`); `tools/check_spec_drift.py` fails when one changes and its spec is
  neither updated nor marked unchanged with a reason, and `checks/test_spec_properties.py` tests the invariants on the
  real code path (both in CI's `spec` job). Findings: the post-error change within a sitting is not signed (a
  misconception correction can switch the fragment off), which corrects the within-sitting reading of
  `RivalBacklog.postErrorShift`; splitting a gap into several `decay_to` calls keeps more where the labile fall crosses
  the floor; E3 predicts an answer from evidence not decayed to its time.
- `DUR_FORM` (default 0, no model output changes; #440): rival forms of durable forgetting behind a switch (1 a power
  law, 2 two-rate; 0 the hyperbolic form of the release base), byte-identical when off (`checks/test_dur_form.py`), and
  the pre-registered study `experiments/context-forgetting-durable-form/`. Every arm returned `FLOOR FAIL: REVIEW30
  CANNOT SEE A HALVED HALF-LIFE` (after a lesson the taught gain sits almost wholly in G9's labile trace, which the
  durable form never acts on), so the release base keeps the hyperbolic form. `KC_HALF`'s registry entry records a
  full-text read of Tatel & Ackerman (2025); its value and role are unchanged and its judgement range is [60, 400] days.
- `G9_CONS` 3 (DOL), off by default (#446): its share is now the degree of learning reached at the last G9 event or
  gain, held until the next, rather than theta at the start of each decay step, so what moves to the durable part no
  longer depends on how often `decay_to` is called (per gap and per day agree to 1e-6 in `checks/test_g9_cons.py`).
  The default path is unchanged.
- A `no_board` arm in `clean_switches.SWITCHES` (#476): peer-help-networks with `VIS_COST` and `VIS_PAP` at 0, so the
  discrimination run has an arm that removes the leaderboard. Off at the defaults (`checks/test_no_board_arm.py`).
- Three literals named as module constants at their values (#477): `AB_SUCC` 0.5 in `attribute`, `ASSIST_STEPS` 2 and
  `ASSIST_ETA` 0.5 in `attempt`. Runs are byte-identical (`checks/test_named_literals.py`), and the ability
  attribution's success bias can now be set to its null by a constant. The settings count goes from 611 to 612.
- discrimination_v2 Amendment 5 (#478, #479, #482): all 29 ablation arms, `no_board` included, re-run on the current
  base with the statistic, threshold, floor and decision rule unchanged, held-out values sealed at write time. The run
  is split by machine (each part runs the base seeds and its own arms; `merge` combines the parts), and a part's z map
  and base values withhold every sealed key, not only the held-out ones (`checks/test_disc_v2_sealing.py`).
- Each held-out target's `discriminating` {value, basis} rewritten from the Amendment 5 result (#483; band review
  `model/reviews/2026-12-10-band-review-discriminating-v5.md`); two held-out targets that had no block gain one. Of the
  45 held-out rows, 29 read yes, 12 no and 4 are not computable, and 17 changed; `no_board` moves no held-out
  statistic. No band, role, type or clause changes; no model output changes.
- Rival backlog (#456, #469): six screened rivals recorded as settled in `model/mechanisms.yaml` (`repo_evidence`,
  each with the theorem or code it rests on) and the age-dependent comparison rival (#293) as pruned; the issue list
  regenerated. attribution-persistence's post-error-adjustment stays open, and the post-error statistic is added as a
  target (registered by #468, above).
- `formal/supports`, no simulator code, band, target or output changes: Lean checks for the rival pairs, memory reach,
  tacit and polymotive, uncertainty, parent claims and dissonance (#453) and a second round of rival pairs (#454); a
  screen of the open rival issues (`RivalBacklog.lean`, #455); the open proofs of 8 Dec (`OpenProofs*.lean`, #464);
  and six batches of target fingerprints (#461, #463, #465, #466, #471, #475; `TargetFingerprints*.lean` and
  `formal/supports/tests/test_fingerprints5.py`, `test_fingerprints6.py`; README sections 20 to 26). The targets'
  `discriminating` fields were left to the band-reviewed change above.
- Mechanism cards (#481): state-estimation's known gaps (E3's state is pairwise, so conjunctive prerequisites among
  three components are not represented; the lazy read may overstate the state after long gaps) and the tests run on
  state-estimation and coupling. No model change.
- Site (#398, #449, #451, #459, #460): a Progress page built from the registries at each site build replaces the
  status page (`status.html` redirects, keeping its anchors; `tools/site/progress_gen.py`); a favicon on every page; a
  shorter home page whose dated figures come from the Progress page's generator; a Proofs page on the Lean work. The
  explorer withholds held-out targets' V1 results and passes record text through `checks/sealed_keys.redact`, and is
  rebuilt after the rival registry changed.
- Two crashes fixed (#429, #430); no output of a run that did not crash changes. `patterns.density` returns NaN for a
  group with no learner, so `kp_end` at `TEACHER_KNOWS` 0 or 1 (where every teacher knows a misconception, or none
  does) reports the empty group's KP-b keys as NaN instead of stopping the run on `eigvalsh`. `patterns.fit_logistic`
  takes a least-squares Newton step when its Hessian is singular, which happens when every fitted probability on a
  fold saturates at 0 or 1 (the unpenalised intercept's weights underflow); the P7 level gain then reads a finite
  log-loss instead of stopping the run. Both are tested against the functions as they stood, bitwise where nothing is
  degenerate, in `checks/test_crash_fixes.py`, which now runs in CI with the earlier #373 fix.
- Checks that failed on a fresh clone now run (no model output changes): `mechanisms_registry.py --check` and
  `graph_analysis.py` export `model/out/ledger/subsystems.json` when it is missing (`subsystems.load()`; it is generated
  and never committed), where the first reported every mechanism as a problem and the second stopped;
  `graph_analysis.py` skips the held-out targets whose harness is read from the private file (D0068) and lists them as
  `targets_harness_sealed`, where it stopped on the first; and the clause grades in `target_registry.py --check` no
  longer read a sealed band as a band of zero width (one clause failed so), checking it only with
  `LEARNERSIM_SEALED_BANDS` set. CI now runs `graph_analysis.py`, `tools/site/build.py --check` and
  `tools/build_explorer.py --check` on every push and pull request, so a registry change that leaves the explorer stale
  fails its own pull request rather than the next pages deploy.

## 1.1.0 (tagged v1.1.0, with research release learning-model-2026 1.1.0)

V1.1, the version the research release *An Open, Bottom-Up Simulator of Learning* (learning-model-2026 1.1.0) reads:
its tuned targets and known-answer battery are read on the 1.1.0 release base (D0063, D0064; record D0074).

- Simulator commit: 650ff54dfa67c250977b18bcda8c8f59339015c1, tagged `v1.1.0`.
- Release base digest: `c6e49e9e1f3fa037` (`checks/reference/base.json`, checked by the fast tier's BASE check).
- Fast tier reference: `checks/reference/release-base-n500-seed0.json`, SHA-256
  3ece7e15370a2a6cd542460cce43144a8671339ab34f4c6f00a328284f52aea6; `checks/reference/base.json`, SHA-256
  30a10f88dc7e0e9e9a659e438b418e9a7b66286a3eef9d8cdd591e36f705f323.
- Target registry (`model/targets.yaml` and its parts): SHA-256 of the file listing
  b72c183a550f14570a9a6b77a5a5460793d1edf074ea9df8dc2ab532ca78a731, as the release file records it.
- Research release: learning-model-2026 1.1.0, DOI [10.5281/zenodo.24987476](https://doi.org/10.5281/zenodo.24987476)
  (published 8 Dec 2026).
- Known limitations of the 1.1.0 base, stated in the research release and in D0074 rather than repaired: forgetting
  over gaps of six months or more is too fast for a taught course, while on a skill in review it is too slow after 60
  days or more (MF_longgap_drop, outside its band; D0072); the known-answer battery's B2 (spacing at equal dose) and B8 (productive
  failure) fail; and accuracy falls more from a one-day to a seven- or fourteen-day gap than four tutor corpora show.
  The candidate repair `G9_CONS` and E3's learner level and day effect (E3-A12+RE) are off by default.

### Added

- Consolidation rules for G9's memory (`G9_CONS`) and the two-trace switches they build on (`G9_TT`, `G9_DL`), all
  off by default (#445). `G9_CONS` moves a share of each fall of the labile trace into the durable part with the
  strength conserved; it is a candidate repair for the 1.1.0 base's long-gap forgetting and is under test. The default
  path is byte-identical (the fast tier's IDENTITY exact); checks `checks/test_g9_cons.py`, `test_g9_config.py`,
  `test_g9_dl.py`.
- E3-A12+RE, a learner level and a day effect in E3's state filter, off by default (`estimator.run_filter(re=...)`,
  `set_re`, `re_claim`, `fit_re`, `RE_ARMS`). Each answer's linear predictor gains a static learner level u and an AR(1)
  day effect w; `"EB"` (mode `parallel`, empirical Bayes on E3's innovations, no feedback into E3; the arm E3-A12+RE
  names) and `"RE-J"` (mode `joint`, u and w filtered jointly with E3's component states) carry variance components
  fitted from the answers alone on simulated release-base worlds (lower bounds). `re_claim` gives the shift and the
  added variance of a claim-time state. Off, every E3 output is unchanged (byte-identical locally; the smoke test's
  reference unchanged); `checks/test_e3_re.py` (in CI) checks that and the option's parity with the implementation it
  was ported from on a fixed constructed world.
- `formal/`, a Lean 4 project (Lean 4.19.0, no dependencies) built in CI with warnings as errors and an axiom
  audit that allows only Lean's standard axioms (`.github/workflows/formal.yml`). Its top-level result,
  `ScopedMasteryClaim.scoped_mastery_claim`, proves the scoped mastery claim **conditional on six named premises**: if
  they hold, a claim (a versioned task pool with weights, a context, a horizon, a domain-score cut and an issuance
  threshold τ) is true for at least τ − ε of the learners it is issued to. Lean checks only that the conclusion follows;
  it does not check that any premise holds for LearnerSim's code or data. `formal/README.md` lists each premise with
  its status (a modelling choice, proved in Lean, tested numerically in LearnerSim's code, an empirical premise checked by studies with
  the result reported with the research release, or not yet supported), and gives for each a counterexample in which
  dropping it breaks the conclusion. Retention and transfer forecasts are covered when the claim's scope names the
  horizon and context and P4 is checked there; a competency that needs every component to pass is not covered (P2
  fails), and `ConjunctiveCompetency` bounds it instead. The folder also holds the
  whole-model connection audit (`formal/AUDIT.md`): five connections from learner state to a receiving readiness
  decision, each with a Lean counterexample or small lemma (two of them trivial, and labelled so) and, where public
  code reaches it, a synthetic replay on LearnerSim's own functions (`formal/replay/`). These smaller results are not
  a proof of the model. The audit files were drafted with OpenAI's ChatGPT and ported and checked by Claude Code; the
  top-level theorem was written by Claude Code. Supporting results, in a separate Mathlib package `formal/supports/`
  (built and axiom-audited in CI), give sufficient conditions for P2 and P3, show why P4 is stated on the issuing tail
  and that it survives a first-crossing rule for an exact posterior but can fail for a misspecified one, bound how far
  precision carries to another population (by δ over the claimed share, not δ), and bound the chance that every claim
  on a credential holds.
  No model output changed.
- Three fitting rows from KDD Cup 2010 Bridge to Algebra 2008-09, one learner half already read by another analysis,
  so development targets, never confirmatory (D0072; `model/reviews/2026-12-07-band-review-gap-carry-rows.md`):
  `MF_longgap_drop` [-0.17, -0.072] and `MF_longgap_vs_short` [-0.12, -0.049] (accuracy change over gaps of 60+
  calendar days, and its difference from 1-6 days, on maths attempts) and `ES_day_carry_r` [0.17, 0.40] (item-centred
  day accuracy carried to the next practice day, net of a permutation baseline; a statistic, not a measure of effort).
  New `model/gap_carry.py`, reported by `patterns.main` with positivity counts; no draw. Role tuned, age OFF. On spent
  seeds the simulator's long-gap drop is about half the tutor's. The fast tier's reference gains 10 keys and changes
  none (`checks/test_gap_carry.py`, in CI).
- `N1_low_takeovers` and a precision sub-run for BF1_context (D0066; `model/reviews/2026-12-06-band-review-w5-statistic-changes.md`):
  the number of the 27 low-C tipping games in which the minority's practice took over (final share above .5), beside
  N1_low_mean; and `model/precision_subrun.py`, one world of 4,500 learners run to the summer wave that reads
  BF1_context, BF_ind and BF2_angle through the registered functions (`*_sub` keys), for a per-run noise ceiling of
  about .87 at 18% more time per run. `patterns.ld_paired` takes an optional `stream` (default unchanged). Report-only;
  the fast tier's reference gains one key and changes none. Bands are requested from a fitting-blind reader.
- Report-only diagnostics for two subsystem tests (#422, D0065): `bel_next_ach_beta` (belonging at the end of year 1
  on maths at the end of year 2, controlling for year-1 maths; within-class z-scores, pooled), `bel_resid_stability_1y`
  and `bel_raw_stability_1y` (year-apart stability of belonging, residualised on each year's class-relative standing),
  and `sitting_rapid_acc_coupling` (within-learner r across sittings of rapid share and unrushed accuracy) under NT10,
  with an NT30 variant and positivity counts. Nothing is drawn and no existing statistic moved; the fast tier's
  reference gains 11 keys (`checks/test_r422_diagnostics.py`).
- Practice-observation switches, off by default (D0064; `model/reviews/2026-12-05-band-review-practice-observation-fit.md`):
  `ATT_ETA0` (an intercept on the attempt logit), `ATT_ETA0_OBS` (screen only), `C4S_DIAG` and `C4_ETA0` (C4S read on a
  draw-free diagnostic outcome, its source's instrument; reports `C4S_diag_acc`) and `ASK_DT` (the help-ask threshold).
  A jointly fitted candidate, confirmed on fresh seeds, is recorded for the release session (since adopted: see
  Changed). `checks/test_practice_switches.py` checks the defaults and that `C4S_DIAG` is draw-free.
- Band records for six report-only rows (D0059; `model/reviews/2026-12-04-band-review-w5-blind-bands.md`): M3_qw,
  the three DC4 pair readings, V8_lag_Q_angle, N1_low_mean, the PS_rel rows (kept as set) and KPbT_strong as a proxy
  with a transport variance, each with its source location, interval type and variance components, set by a reader who
  had seen no simulated value of them. No registry entry, band edge, role or reference changed.
- Closed-form checks for spacing and familiarity-recognition (`model/checks.py` `SpacingClosedForm`,
  `FamiliarityClosedForm`): the half-life update 1 + SP_G2 gap/(gap + h) on success, SP_FAIL on failure and no change
  within a day; observed() on multiple choice and constructed response at planted q, f and lure; one attempt's
  familiarity gain FAM_G (1 - f) with theta unchanged on a copied answer; the floor at half the peak and the threefold
  half-life. Each check fails on a mutant of the code. Both mechanisms move from C1 to C2 in `model/mechanisms.yaml`.
  No model output changed.
- Estimands filled for three targets on the T1 backlog: the reliability field of `G2_heavy_ts` (read from the
  source's Method) and of `T2b_item_value_lrr`, and every open field of `P1_share` (read from the two internal studies'
  READMEs), each with an `estimand_audit` block naming its reader and locator. No band, value or harness changed;
  `G2_heavy_ts` and `T2b_item_value_lrr` now have complete mappings, so their provisional flags are cleared, as the
  registry check requires. `P5_item_repeat` is left open: its registered source does not report the estimand.

- Corrected and new statistic keys beside fourteen statistics that did not compute what their source measured (D0042):
  five behind switches that are off by default (`HARNESS_SUFIX`, `HARNESS_SU4R`, `HARNESS_A3`, `HARNESS_Z3CV`,
  `HARNESS_P10FIX`), and 18 report-only keys, among them `G2_share_time` (issue #374), `M1_prevail_ratio` and the C4G
  route check. No existing statistic changed; the fast tier's reference gains the 18 keys
  (`checks/test_statistic_fix_keys.py`).
- Report-only readouts for six rival families (D0043): where help requests go (`H_peer_share`, `H_r_ask_*`), the
  explanation gap under `EXPLAIN_LOG` (`EX_*`), weekly engagement (`AE_*`), value's lag (`V8_lag_Q`, `V8_lag_Q_end`),
  stopping after an easy or a hard error (`PS_stop_*`, with positivity counts) and perceived support's stability
  (`V8_P_stab_13w`, `V8_r_P_ae_t1`). The simulator's log gains a draw-free `ask` column. No existing statistic changed;
  the fast tier's reference gains 21 keys (`checks/test_readouts.py`).
- A plausible range with its basis for each of the 253 unsourced constants that had none (issue #370), and the
  sources read for 57 of them, in a new optional `range` block in `model/constants.yaml` (low, high, scale, kind, basis,
  sources, rival ranges not adopted, and the earlier range a source replaced); `constants_registry.py --check` now
  checks each block. No constant's value or role changed. Seven values sit outside their sourced range and carry the
  flag `value-outside-sourced-range`: GAMMA_R, G_STAB, PROF0, SOC_SD, SP_FAIL, STATE_SD and TAKEOVER. KN_K joins the
  group of unsourced constants that move no fitting target (issue #140).
- Closed-form checks of the known state (issue #28): `known()` and `respond()` are computed exactly at planted
  constants, with hand-derived anchors, and `answer_kind` and `answer_short` end to end at planted values
  (`model/checks.py`, `KnownRespondClosedForm`); each check fails on a mutant of the line it guards. No model output
  changed.

- A new G9 form, M1 multiplicative stability (`G9 = 5`, D0062; the release keeps `G9 = 1`): a success stores in
  proportion to how far its trace has fallen, which gives the review-gap effect on `G9_GFIX` 1. Closed form in
  `checks/test_g9_m1.py`. No model output changed.

- A defect fix under a switch, off by default and byte-identical when off (D0060): `G9_GFIX` makes the component
  decay shrink G9's stored labile gain by the factor it applies to theta, so the labile part is lost once, not twice
  (`checks/test_g9_gfix.py`). No model output changed.

- Two switches for practice accuracy, off by default and byte-identical when off (D0057): `PRAC_SEL` targets each
  short practice item to a predicted success of `PRAC_P` (.80) and `COMP_READY` assigns composites only on finished
  components (`checks/test_prac_sel.py`). No model output changed.

- A draw-free log column `quit` under a new switch `QUIT_LOG`, off by default and byte-identical when off (D0049):
  True on a failed attempt whose quit draw ended the domain's sitting while planned slots remained, so a reader can
  tell a quit from a forced end (the school-day budget). No model output changed (`checks/test_quit_log.py`).

- Report-only keys `M3_qw`, `M3_qw_settled`, `M3_p_mixed`, `M3_coconstruct` and `M3_n_mixed` beside M3_pairs (D0050):
  the share of mixed pairs settling on the wrong answer, read from the pairs' answers with no draw (the matched readout
  of M3_pairs' source). No existing output changed (`checks/test_m3_qw.py`); the reference gains the five keys.

- Report-only keys `DC4_vh_near`, `DC4_vh_far`, `DC4_vh_out`, `SC_r_ms` and `SC_r_vh` in every block of
  `explore_selfconcept.stats` (D0051): DC4 once per reading of whether verbal-history is a near pair, on the domains'
  names. No existing output changed (`checks/test_dc4_readings.py`).

- Report-only keys `M1_prevail_share` (right / (right + wrong)) and `M1_prevail_logratio` (log((right + .5) /
  (wrong + .5))) beside M1_prevail_ratio, the same comparison without its pole (D0052). No existing output changed
  (`checks/test_m1_prevail_bounded.py`); the reference gains the two keys.

- Report-only keys `V8_lag_Q_angle` (atan2(r1, r0), no pole), `V8_lag_r1` and `V8_lag_r0` beside V8_lag_Q (D0053).
  No existing output changed (`checks/test_v8_lag_angle.py`); the reference gains the three keys.

- Report-only keys `N1_low_mean`, `N1_low_mean_1game` and `N1_low_games` beside N1_low (D0054): the low-C game shares
  averaged over 27 games on their own streams, in place of a maximum over three. No existing output changed
  (`checks/test_n1_low_mean.py`); the reference gains the three keys.

- Report-only PS_rel keys (D0055): error-run quitting at the model-relative cut (item p's 80th and 20th percentiles),
  mathematics only, with forced ends out when the log carries `quit` (QUIT_LOG 1); the literal and all-domain readings
  beside. No existing output changed (`checks/test_ps_rel.py`); the reference gains the keys present at QUIT_LOG 0.

- Design contrasts at a run's own constants (D0056; `model/evaluator/design_contrast.py`): paired arms on branches of
  one warm world (practice spacing, retrieval against restudy, mastery-gated correctives, worked examples), each beside
  its ablation worlds, run after a unit's main run in processes of their own at the unit's OVERRIDE and seed, with the
  paired standardised difference as keys. The interleaving contrast is refused (a held-out statistic's estimand).
  Nothing in the main run, the fast tier's reference or any band changes (`checks/test_design_contrast.py`).

- The target registry's optional `proxy:` block (D0058; `model/target_registry.py`): a target kept as the closest
  measure of a construct that no source measures directly states its construct, what the source measured, the search
  that found nothing closer (with its date and reader), how the simulator produces the analogue, why the contrast
  should transport and the study wanted. `--check` refuses a block with any field unfilled; `--ladder` labels proxies.
  KPb_strong (read as KPbT_strong) is the first. No output, band or role changes (`checks/test_proxy_block.py`).

### Changed

- `T2b_item_value_lrr` gains a third source (D0073): one learner half of KDD Cup 2010 Bridge to Algebra 2008-09,
  already read by another analysis, so development evidence, never confirmatory; +.2289 [+.2073, +.2506]. It lies
  inside the hull of the first two corpora's intervals, so the band [.087, .323] does not move. The source is read at
  about 140 follow-ups per item a half against the conversion's 65 (declared; projected +.12, also inside). Registry
  record only (`model/targets-3.yaml`); no band, role, code or reference change.
- M4_isolates restated as M4N_isolates (D0071; `model/reviews/2026-12-07-band-review-d0071-m4n-isolates.md`), on the
  maintainer's decision to score the statistics that compute what their sources measured: the M4 verdict and
  `targets.bands()` read the nomination-like isolate share on M4_isolates's band [.02, .10], unchanged; the registry
  gains its entry (diagnostic, provisional) and M4_isolates reads retired. M4N_isolates reads .197 at full size (0 of
  12 spent seeds in band) and is confirmed out in the fast tier, not gated; M4_isolates leaves the gated fast targets
  and the seed SDs. The C4 (C4S_*), KP-b (KPbT_*) and HARNESS_1101/1104 parts of the decision were already in effect.
  No simulator output changed; the reference is unchanged.
- Held-out ablation z sealed, and IL1_d1 a calibration target (D0069; `model/reviews/2026-12-06-band-review-held-out-z-il1.md`):
  the 1,265 held-out entries of `model/out/discrimination-v2/result-fixed.json`'s `z` map and the four held-out rows of
  `model/out/NOCHUNKS-R5.txt` are read from the private file; `mechanisms_registry.py --check` checks each isolation
  block's `block_without_held_out` and reads seven blocks `SEALED` without the file; `seal_bands.py --check` refuses a
  held-out z. IL1_d1 leaves `checks/sealed-keys.json` by the maintainer's decision of 4 Dec 2026 (`role: tuned`); its
  band is back in the code (`seal_bands.py --unseal`) and the fast tier's reference reads its checks.
- Held-out bands, target values and registry records are read from a private file (D0068;
  `model/reviews/2026-12-06-band-review-sealed-bands.md`): `model/sealed_bands.py` reads the file named by
  `LEARNERSIM_SEALED_BANDS`; without it a held-out band is absent and a check on it reads `SEALED` (no verdict), counted
  apart in each verdict line. 1,044 Python entries, 110 registry records and 123 code literals left 52 files; other
  files' held-out values are masked in place. `tools/seal_bands.py --check` joins the contributor checks; the
  `check_sealed_values.py` baseline shrinks from 8,920 hits to 1,323. The fast tier's reference changes only its
  verdict lines. Every held-out band was public here from 29 Nov 2026 until this change (disclosed, not replaced).
- Bands re-derived as prediction intervals for fourteen rows (D0067;
  `model/reviews/2026-12-06-band-review-prediction-intervals.md`): BF1_context, G1R_map, G1R_pap, G1R_pav, G1_pap,
  G1_pav, LD_low, RE1, RE2, PH_intrusive, PH_supportive, P2_achievement and V8E_r_effort_pre take the source's
  prediction interval, centred on its printed estimate; LD_high becomes report-only; PH_intrusive, PH_supportive and
  LD_high change from sign to scalar bands. Direction clauses whose band now admits zero move from acceptance to fit
  band. The fast-tier reference is regenerated: two stored pattern verdicts move, no statistic.
- The state estimator's claim is restated (`model/mechanisms.yaml`, `model/page/theory.md`, `theory-head.md`): it
  claims the domain score, the expected probability of a correct answer on the competency's item population, unaided,
  with no item memory, at a stated horizon. Next-answer correctness is a required check, and the recovery test is on the
  same scale. P(s^ > c | y) on the reference success logit is no longer the claim. Wording only; no code, output or
  reference changed.
- **The practice-observation fit adopted into the 1.1.0 base (D0064).** Seven defaults change on top of D0063, and every
  model output with them: an intercept on the attempt logit (`ATT_ETA0` 3.40), C4S read on its source's diagnostic
  instrument (`C4S_DIAG` 1, `C4_ETA0` 1.34), the help-ask shift (`ASK_DT` .22), and the learning constants refitted
  with them (`G_LESSON` .160 from .35, flagged below its registered range; `G_PRACTICE` .0417 from .04; `G9_M1_S1` 33.6
  from 30). Practice accuracy .789 (was .504) on fresh seeds. Disclosed in D0064: first-attempt accuracy .576 stays
  below its band, C4S_gap is the binding target, C4S_top leaves its band while C4S_bottom and P1_gain enter, and help
  asked after an error roughly doubles. The fast tier's reference and seed SDs are remade on the new base (band review
  `model/reviews/2026-12-05-band-review-practice-observation-fit.md`); the base before D0064 stays reachable as
  `PRACTICE_OFF` in `checks/fast_tier.py`, and `FORMS_OFF` includes it.

- **The 1.1.0 release base (D0063).** Four defaults change, and every model output with them: interleaving's strategy
  choice separated from execution (`IL_D1` 1) with sequential attention (`IL_D2` 1); G9's labile part decays once
  (`G9_GFIX` 1, D0060); and G9 form 5, M1 multiplicative stability (`G9` 5, `G9_M1_S1` 30, `G9_M1_M` 5, D0062). Each
  form was confirmed alone on fresh seeds, and the combination on fresh seeds with every component's pattern held and
  no guard worse than under each form alone. `G9_R102_AS`, `G9_T1` and `KC_HALF` are carried from fits made under F1;
  `G9_R102_AR` is inert under M1. `D2_G` and `D2_B` are unsourced and flagged. The fast tier's reference and seed SDs
  are remade on the new base (band review `model/reviews/2026-12-04-band-review-release-base-1-1-0.md`); the 1.0 forms
  stay reachable as `FORMS_OFF` in `checks/fast_tier.py`.

- On-age bands for 39 existing target rows (D0044; band review `model/reviews/2026-12-04-band-review-existing-rows.md`,
  written from the sources by reviewers who saw no model value): bands move on 29 rows and `age_status` on 17, in the
  registry and in `targets.py`; M3_right_hub's sign band, which could not fail, becomes a magnitude band; clause texts
  that described a quantity the code does not compute are corrected; grades stay as reconciled. The C4S bands are
  aggregates of the Eedi NeurIPS 2020 data (Wang et al., 2020; CC BY-NC-ND 4.0, not redistributed). No statistic
  changed; the reference's stored pattern verdicts against these bands do (D0044). Shipped under the maintainer's
  waiver of 4 Dec 2026, as D0038.
- Further bands, new targets and roles (D0045; band review `model/reviews/2026-12-04-band-review-further-rows.md`,
  written from the sources by reviewers who saw no model value of the rows): KPa_diff, PS2_quit, PS2_share,
  M1_switch_rw and M3_pairs get bands from sources in the simulator's context; G2_share_time, SM_slope and
  M1_prevail_ratio become targets, persistence_1y a draft; KPa_diff, PS2_* and AT2_r leave STAT_IN_DOUBT; P2-SC is
  recorded as a duplicate of P2_self_concept (#251). `model/ps_shares.py` computes the PS2 bands from the ASSISTments
  2015 skill-builder data (we acknowledge the ASSISTments TestBed; Heffernan & Heffernan, 2014; research use only, no
  commercial use, data not redistributed). No statistic changed; the reference's stored KP-a verdicts against the new
  band do (D0045). Shipped under the maintainer's waiver of 4 Dec 2026, as D0038.
- Bands restricted to the simulator's context (D0046; band review `model/reviews/2026-12-04-band-review-context-rows.md`,
  written from the sources by a reviewer who saw no model value of the rows): RE1 [.12, .22], RE2 [.03, .13],
  V8E_ach_to_value [−.01, .15], V8E_stab_value [.43, .80], V8E_r_effort_pre [−.02, .22] and BF2_ratio [−.90, −.45] come
  from the sources that share the simulator's age, measure and time order; D0044's unions across contexts are the
  rivals. TG_ratio goes report-only (no on-age source shares the simulator's design) and leaves the fast targets. No
  statistic changed. Shipped under the maintainer's waiver of 4 Dec 2026, as D0038.
- Held-out statistics out of the fast tier (D0047; band review
  `model/reviews/2026-12-04-band-review-held-out-fast-targets.md`). The held-out set is listed in plaintext
  (`checks/sealed-keys.json`, `checks/sealed_keys.py`). The fast tier's reference drops 101 held-out entries, and
  `checks/fast-targets.yaml` and `checks/fast-targets-sd.json` drop 21 held-out statistics each
  (`tools/seal_reference.py`); IDENTITY, RULE and TARGETS skip held-out keys and print only how many; the plant moves
  to `SIG_retest_r`, a fitting statistic with the same mechanism. A new CI check refuses any new held-out value
  (`tools/check_sealed_values.py`, baseline `checks/sealed-baseline.json`). No model output, statistic or band
  changed; the band registry is unchanged; the removed values remain in git history.
- KPbT_weak_n joins the held-out set (D0048; band review
  `model/reviews/2026-12-04-band-review-kpbt-weak-n-held-out.md`): it restates the held-out KPb_weak_n, so it is held
  out with it. `checks/sealed-keys.json` is re-exported (98 names, three prefixes); `tools/seal_reference.py` drops it
  from the fast tier's reference, seed SDs and fast targets (20 remain); `checks/sealed-baseline.json` gains its 53
  pre-existing rows. No model output, statistic or band changed.
- The fast tier reads the release base as it ships, the motivation stack R5 on (D0061; band review
  `model/reviews/2026-12-04-band-review-fast-tier-r5-on.md`): its reference and seed SDs are remade on the shipped base
  (digest `ee7be3200aeb46cd`); from D0027 it had set R5 off. P6_support's reviewed band [0.45, 1.50] (Lamborn, Fischer &
  Pipp 1994), held back by D0044, is applied. C4S_gap and C4S_bottom are outside their bands on the shipped base on
  every spent seed at full size (.106 and .514): a finding about the model, recorded under the fast tier's new
  `confirmed_out` (printed on every run, not gated); their bands do not move, and C4 stays not credited. `--measure-sd`
  is restart-safe. No world setting or model output changed. Shipped under the maintainer's waiver of 4 Dec 2026, as
  D0038.

### Fixed

- Memory code under G9 (#445): a memory rival built on the one-store decay is refused at build with G9 on (it raised
  at its first lesson); the two-trace chain's double count is recorded, with the conserving form to use; the
  consolidation rules' kept share no longer rises with the gap or depends on how often a readout reads memory; and a
  calendar day is always whole. Off-by-default paths only: the release base is unchanged.
- The clone lab's frozen file list (`model/lab/clone_lab.py` DEFAULT_FILES) lacked `gap_carry.py`, which
  `patterns.py` has imported since D0072, so every targets and patterns job failed in a cloned lab
  (ModuleNotFoundError). It now also holds the other model modules its files import (`layout.py`, `targets_files.py`
  and the registry's parts, and the three `evaluate.py` imports inside functions), and `freeze()` skips a listed file
  absent at an older frozen commit, recording it in `lab.json` (`absent_at_commit`). `checks/test_clone_lab_files.py`
  (in CI) fails if any model module a listed file imports is missing from the list, and plants the missing
  `gap_carry.py` to show it can fail. No model output changes.
- Two statistics no longer crash the run. `kp_before` skips a component on which the world drew no trap item, as
  `kp_end` does (NaN only when no domain has one; issue #373). `z3_assistance` leaves out learners with no year-2
  maths attempt (NaN when fewer than ten remain). Only runs that crashed change: the fast tier is byte-identical
  (`checks/test_crash_fixes.py`).

## 1.0.0 (tagged 30 Nov 2026)

V1, the version the research release *An Open, Bottom-Up Simulator of Learning* (learning-model-2026 1.0.0) specifies.

- Simulator commit: `v1.0.0` = 0119d088b9b604b673006324bdaa7539025006d8.
- Release base digest: `edaf43761f67e507` (`checks/reference/base.json`, checked by the fast tier's BASE check).
- Fast tier reference: `checks/reference/release-base-n500-seed0.json`, SHA-256
  051a3828d5c05c7fa5d6dcee57dfabff83d52db73bb2429803dcb25c9947b573; `checks/reference/base.json`, SHA-256
  8653d2964815d0a86cfd0b68eb0d80b96a4d8133848820ea82db76b83d2fdf3e.
- Target registry (`model/targets.yaml` and its parts): SHA-256 of the file listing
  3d59b6e963f07d8743049039f78cf24642566bc9c216309d4a6fde3bbc0c52cc, as the release file records it.
- Research release: learning-model-2026 1.0.0, DOI [10.5281/zenodo.24693808](https://doi.org/10.5281/zenodo.24693808).

### Included in 1.0.0 (listed under Unreleased when it was tagged)

#### Added

- The contributor kit (D0028): `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue and pull request templates per kind and
  per rung (`.github/`), `CODEOWNERS`, the open issue list generated from the registries (`tools/issue_list.py`,
  `contributing/open-issues.md`), the study template (`experiments/`), the test-tier and compute guide and its runner
  (`contributing/`), the steward kit (`steward/`), and this file and `VERSIONING.md`.
- Three CI checks: a study's pre-registration is committed before its results (`tools/check_prereg.py`); a band,
  target, fast target, plant or reference edit needs the `band-review` label (`tools/check_band_review.py`); the
  figures the parameter files cite are reported against learning-wiki (`tools/check_wiki_refs.py`, report-only until
  the reference field lands).
- Two switches, off by default and byte-identical when off (`checks/test_v1_switches_identity.py`): carry-over of
  past learning conditions (`COND_LEVEL`, `CARRY_KAPPA`, `CARRY_TAU`; D0036) and missed school days (`ABSENT_DAYS`;
  D0037), each checked against the wrapper it was screened as (`checks/v1_switch_equivalence.py`). No model output
  changed.
- The test flights' scripts (`model/flights/`): flight 1's run and analysis, the re-flight's driver and scorer, the
  floor rule version 3 that flight 2's scorer calls, and the scoring of flight 2's secondary rivals, copied from the
  scripts that flew, with E3 read from `model/estimator.py` with the
  forgetting term that flew (`flown_forgetting.py`). Flight 1 and the re-flight can be rerun from the KDD Cup 2010
  files; `compare_aggregate.py` checks a rerun against the published aggregates. Flight 2's driver and scorer now find
  these files (`layout.need`), and its pinned file lists name them. No model output changed.

#### Changed

- The name check's rule file is no longer in the repository. `tools/namecheck.py` reads it from the file named by
  `NAMECHECK_PATTERNS` (CI writes the repository secret of that name to a temporary file); CI fails without rules, a
  local run without them checks the size limit only. The rules are unchanged.
- The flights' E0, the prior-only arm of E3's model, is computed again as it flew in flight 1, the re-flight and flight
  2's primary reading (`flight1_bridge06.run_e3`, `dry_flight.job_est`, `preflight2.run_e3` and the scorers' fill
  lists). On synthetic answer logs the restored E0 equals the flown one bit for bit. Flight 2's secondaries leave out
  the two rivals the release does not publish (`model/flights/README.md`).
- Licences: text (the component records, documentation and the rest of the non-code files) is under CC BY 4.0
  (`LICENSE-CC-BY-4.0`); code stays MIT.
- The E3 smoke check is named by its role: `checks/estimator_smoke.py`, reading the current estimator from
  `checks/state-estimator.yaml`. `checks/e3_smoke.py` still runs it, with the same output. No model output changed.
