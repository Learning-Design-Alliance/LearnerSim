# Design spec format (evaluator v0)

A design is one YAML file: who it is for (`population`), what is taught (`content`), the designs compared (`arms`,
each a list of phases), and when it is checked (`checks`). Examples: `designs/*.yaml`. The compiler (`compile.py`)
reads the spec only through `adapt()`, which returns three dicts (population, content, arms). That is the adapter
boundary: specs for learner analysis, pack metadata and pattern artifacts, drafted outside this repository, replace the
`population`, `content` and `arms` sections by writing a new `adapt()`; nothing else changes. The fields here are kept
thin on purpose: the alignment checker's intake vocabulary (`../principles/principles.yaml` `intake_fields`) plus
the few dose fields the simulator needs. They are not a proposed learner-analysis schema.

Every field is looked up in `levers.yaml`, which says whether it **maps** to the simulator, **approximates** it (and
what is lost), or is a **hole**. `python3 compile.py <spec>` prints the mapping and the compile-time holes.

## population (one cohort; the age band is a cohort property, never per learner)

The four kinds of question of roadmap section 3. `unknown` is allowed everywhere except the required fields.

| field | kind | values | in the simulator |
|---|---|---|---|
| `age_years` | required | `[lo, hi]` | maps for 8-11 (year 1 if the mean is under 9.5, else year 2); outside, OUT-OF-RANGE, and the plan reports `range_uncertainty.age` (years below and above, the midpoint's distance, the share of asked ages outside; fix-queue row 107) |
| `subject` | required | text | school maths maps; anything else OUT-OF-RANGE, with `range_uncertainty.domain` (tier 1 another taught school subject, 2 the fact paradigm, 3 no domain the world has; a stated judgement, row 107) |
| `setting` | required | class_led, self_paced, mixed | class world only; self-paced is an approximation |
| `language_of_instruction` | required | text | not represented |
| `prior_attainment` | calibration | novice, mixed, advanced | which third of the cohort the headline reads (every third is reported) |
| `content_vs_grade` | calibration | below, at, above | knowledge of the targets scaled (approximation) |
| `cohort_size`, `ell_share`, `sequencing_control`, `feedback_available`, `delayed_checks_planned` | calibration | checker values | see levers.yaml |
| `motivation_orientation`, `task_interest`, `stakes`, `goal_horizon`, `stereotype_threat_context` | narrative | checker values | goal_horizon picks the decision check; the rest go to the checker only |
| `anxiety`, `self_efficacy`, `reading_level`, `prior_spread` | estimate | checker values | anxiety and reading are not represented |

**Unknowns.** A field with an age-band default (levers.yaml `population.<field>.default`) takes it, is marked
*assumed* in the output, and logs a DEFAULTED POPULATION FIELD hole, so every default is visible. In v0 the only
age band with defaults is 8-11, and the defaults are the simulated cohort as built: mapping it onto TIMSS, PISA or
ECLS-K norms is itself a hole. The alignment checker is given the designer's own answers, not the defaults, so it asks
about unknowns instead of guessing them.

## content

`skills` (1-3), `items_per_skill`, `content_type` (checker values; `word_lists` and `verbal_facts` run the fact
paradigm), `content_confusable`, `element_interactivity`, `format` (cr or mc), `mc_options`.

Two of these choose which plausible worlds the design is run in, whatever its arms do: `content_confusable: yes` adds `no_discrimination` (learners never mix up similar skills) and `element_interactivity: high`
adds `no_load` (mental load plays no part). They change nothing else: how alike the simulated skills are and how much load they carry are set by the simulator, not by the design.

## arms and phases

```yaml
arms:
  - name: massed_practice
    reference: true            # comparisons are against this arm (default: the first)
    phases:
      - name: Teach
        activity: lesson       # lesson | retrieval | problem_solving | restudy | worked_example | mastery_check
        sessions: [0]          # calendar days from the design's start
        skills: [1]            # which of content.skills it is on, numbered from 1; default: all of them
      - name: Practice
        principles: [retrieval-practice]   # principles.yaml ids, for the checker and the principle->lever check
        features: [timed]                  # checker features (timed, public_ranking, points_for_completion, ...)
        activity: retrieval
        sessions: [0, 2, 7, 14]
        attempts_per_skill: 3  # per session
        assist_share: [1.0, 0.5, 0.0]      # worked steps per session (fading); default 0, or 1 for worked_example
        order: blocked         # blocked | interleaved
        hints: on              # on | off
        feedback: {type: immediate_correct, timing: immediate}   # type: see "Kinds of feedback" below
        mastery: {criterion: 0.8, window: 4, max_attempts: 10}
        time_budget_min: 10
        social: {leaderboard: true, peer_discussion: false}
        difficulty_order: easy_first       # mixed (default) | easy_first | hard_first
        gap_minutes: 10                    # minutes left between tries on the same day; default 0
        sequencing_control: learner        # who chooses the practice, for this phase only; default: the population's
  - name: pattern_arm
    catalogue: "Game-Based Mastery Learning (e.g., Duolingo Pattern)"   # a catalogue pattern by name
```

`skills` lets a course teach one skill on one day and another on the next, and come back to the first. Skills are numbered from 1 to `content.skills`. A phase that names none is on all of them. Every arm is tested on all the skills, whether it taught them or not. Phases on one day run in the order written, and a learner who stops in one starts again in the next. No skill builds on another in the simulator, so it can't say that one order of skills is better because of what rests on what. Up to 3 skills fit in a design whose ages centre on 9.5 or more, and up to 6 below that.

    phases:
      - {name: Teach the first, activity: lesson, sessions: [0], skills: [1]}
      - {name: Practise it, activity: retrieval, sessions: [0], attempts_per_skill: 6, skills: [1]}
      - {name: Teach the second, activity: lesson, sessions: [2], skills: [2]}
      - {name: Practise it, activity: retrieval, sessions: [2], attempts_per_skill: 6, skills: [2]}
      - {name: Come back to the first, activity: retrieval, sessions: [2, 7], attempts_per_skill: 2, skills: [1]}

The last three fields of the first example change no run: the simulator has no rule for them, and each is logged as a hole. They let a design say what it does, so that the report can say what the research knows about it.

### Kinds of feedback

`feedback.type` says what a learner is told after a try. All but `none` are feedback. The example is 1/2 + 1/3, where a pupil writes 2/5.

| `type` | what the learner gets | example | runs as |
|---|---|---|---|
| `kr` | right or wrong, no more | "Not right." | skills: nothing said. Word lists: its own rule |
| `immediate_correct` | the right answer | "The answer is 5/6." | its own rule |
| `explanation` | the answer and why it is right, the same for everybody | "5/6. Halves and thirds are pieces of different sizes, so change both to sixths." | the right answer |
| `corrective` | what went wrong in this answer, and how to fix it | "You added the bottom numbers too. Make the pieces the same size first, then add the tops." | the right answer |
| `refutation` | the wrong idea named, shown to fail, and replaced | "2/5 is less than 1/2, and you added something to 1/2. So that way can't work." | its own rule; word lists: the right answer |
| `epistemic` | a question about the reasons for the learner's own answer | "Why did you add the bottom numbers?" | right or wrong only, so for skills nothing said |
| `feed_forward` | what to do next | "Before you add the next pair, check whether the bottom numbers match." | right or wrong only, so for skills nothing said |
| `none` | nothing | | its own rule |

- **Four of these have no rule for skills:** `kr`, `corrective`, `epistemic` and `feed_forward`. `explanation` runs as the bare answer too, with an option described in `levers.yaml`. A number for one of them is about what runs in its place. The report says so on every such side.
- **Choose by what the learner sees, not by the name.** In print, "corrective feedback" can also mean right or wrong, or the right answer. Where feedback does two things, name the one that matters most to the comparison.
- **Hints** (`hints`) help before the try is finished, and **worked steps** (`assist_share`) don't depend on what the learner wrote. Trying the same question again can't be set: LearnerSim has no rule for a second try. A design that asks for one (`tries: 2`, say) runs with one try at each question, and the report opens by saying so.

### An age, a subject or a course that LearnerSim doesn't have

The design runs, on what there is. A mean age of 9½ or more always starts the same simulated year, so 35 gives exactly the numbers of 10; word lists always run on the learners of the first year. The report says whose results these are in its first sentence and over every table, `out/<design>.json` holds the same words under `ran_instead`, and `python3 compile.py <spec>` prints them first:

- **an age** whose mean, in whole years, no simulated learner has: "These are the learners of a 10-year-old's school year. LearnerSim has no learners aged 35."
- **a subject** that is neither maths nor a word list: it ran on the maths skills.
- **`setting: self_paced`**: it ran as a class with a teacher, on days fixed beforehand. Word lists have no teacher: they ran on fixed days, the same for every learner.

The ages come from the code (`STARTS` in `compile.py`, `age()` in `world.py`), so the sentence goes away for an age once LearnerSim has learners of it. Nothing is refused: whoever is refused can type 10 and get the same numbers with no warning. This stands beside the OUT-OF-RANGE mark, which goes by the calibrated ages.

### Fields LearnerSim doesn't know

A field that isn't described here is ignored, wherever it stands. The report opens with a list of them, `out/<design>.json` holds them under `ignored`, and `python3 compile.py <spec>` prints them. For a likely misspelling the line names the field that may have been meant. Nothing stops: the rest of the design runs as written. `title`, `note`, `notes`, `comment` and `description` are free text for people and are never listed. The known fields are in `ignored.py`.

**Time limits and equal time.** `time_budget_min` stops a learner's tries on skills when their simulated time is used up. LearnerSim keeps no time for a lesson or for rereading, and none at all in word lists. A limit there does nothing, and the report opens by saying so. Two designs are run at the tries each asks for, not at equal time; where a design has word lists, worked examples or rereading, the report says so below its comparisons.

**A worked example's own time** (off by default). `run: {example_time: 0.5}` says that an example takes half as long as solving the problem. `attempts_per_skill: 4` is then the time of four problems, and a session of examples holds eight. A part left over is done by that share of the learners. The sides still don't end level in time: learners stop by item, so a session with more items loses more of its time. Each example still teaches as much as a problem with help, however many there are. That is an assumption, and if an example teaches less, a lead from fitting in more of them shrinks or goes. The time of an example and what it teaches go together. A shorter time always lets more examples fit. It puts examples further ahead than a report without this setting only if each one teaches more than its share of a problem's time. If it teaches just its share, the designs come out about as they do without the setting. No field of a design sets what an example teaches, so the report says that this part is assumed. Practice that runs until mastered is left as it is, and word lists ignore the field, since nothing takes time there. In print, learners of 15 and over took between a third and three quarters as long over an example as over the problem ([McLaren et al. 2016](https://doi.org/10.1016/j.chb.2015.08.038), [McLaren & Isotani 2011](https://doi.org/10.1007/978-3-642-21869-9_30), [van Harsel et al. 2019](https://doi.org/10.1016/j.cedpsych.2019.03.005) and [2020](https://doi.org/10.1002/acp.3649)). Only the first two set examples against problems with help, which is LearnerSim's kind of problem, and there the time is far from settled. In the van Harsel papers the examples were narrated videos, so their length largely set the time. We found no measured time for children of 8 to 11, so no time is set by default.

**Two comparisons, and how to read them.**

1. *Corrective against the right answer.* LearnerSim runs both the same way, so there is no simulated difference to read. That is not a finding that they work alike. The report says that one experiment, with adults, is too few to say which is better, and prints apart the three found on grammar in a foreign language, also too few. A result on grammar says nothing yet about fractions. So treat it as open: choose on what the messages
   cost to write, or try both.
2. *Feed forward against the right answer.* Here the report does print a difference. **If the right answer is ahead, don't read it as a loss from feed forward.** It is the right answer against nothing said, because that is what runs. The report says this beside the pair, and that no
   experiment was found that could be read and counted.

### What the simulator has no rule for

Where two arms differ in something the simulator can't feel, the report opens with what research says about it: the research can't tell them apart, there is too little of it, it shows a difference that the simulator has no
rule for, or nobody here has looked. "Too little" includes a search that found no experiment that could be read and counted, which the report says. The arms are compared by the values of the fields above, never by their names or any other free text. The entries are in `levers.yaml`, `research`; the rules they must pass are in
`dont_know.py`. Where the research comes out differently for two outcomes, such as understanding an idea and carrying out a procedure, the report prints both, each with its own advice. It does the same for two subjects, such as grammar in a foreign language and everything else, and names each. Where a published review doesn't print how many papers or learners a size is from, the report says so. One rule decides whether a published review may lead an entry and how firm the advice may be: it gets points for assigning learners by chance and loses them for what it leaves open, such as who the learners were (`trust` on the entry, `dont_know.py`). A review that prints a size for the learners assigned by chance leads with that one, and with too few points the entry is open, however large the review. What a pack use waits for (`advance_when`) is free text and isn't read, so the finding on waiting opens with the kind of waiting it is about. The findings on starting concrete, goals, points and time limits open the same way, because a design names them without saying what is shown first, what the goal is for or how long the limit is, and the research on points mixes them with badges and other game elements. So do the findings on practice that counts toward the grade (a phase with the feature `graded`, against one without it) and on a belonging message. A leaderboard has an entry for word lists only: the engine for skills has a rule for it. An AI helper is two features, `ai_answers` (it gives the answer when asked) and `ai_prompts` (it only asks or hints), because the research on them differs. `narration` is a voice instead of print, `narration_with_full_text` a voice with every word printed too, and the principle `redundancy` the opposite of that. The finding on a voice or print depends on who sets the pace, so the report prints one for each. These, and the finding on asking why (the principle `elaboration`), also open with what they are about. No field sets how hard practice is, so a design that keeps practice very easy names it with the feature `very_easy_practice`; that finding opens with what it is about too. Three features are about help that thins out: `fading_prompts` (prompts, question frames or steps for working), `fading_steps` (worked steps taken out one by one within a set of problems, where `assist_share` only gives fewer of them from session to session) and `shrinking_cues` (word cues that get shorter). `own_examples` and `own_questions` are for learners who make up examples, or write questions. On four of the five the finding depends on what the others get, so the report prints one for each. Five features are about tests and class time: `quizzes` (quizzes during the course, against none), `more_quizzes` (more or less often, with some on both sides), `cumulative_tests` (tests that go back to earlier units), `retakes` (a second try at a test) and `lessons_at_home` (new material at home, practice in class). The practice that a quiz gives can be simulated by adding it as practice; the rest has no rule. `class_activities` is class time in which learners answer, discuss or solve problems, against a lecture. Many sources don't say whether books were open in their tests. How far that can mislead is our judgement and not a measurement: one line under the figures says so for the report as a whole, and an entry with `open_books` is left out of it, because its tests were standardized (`closed`) or its range or points already allow for the doubt (`counted`). Hints have an entry for word lists only: the engine for skills has a rule for them. On each of these the report's advice is "lean towards" at most. The same content is in `out/<design>.json`, `not_simulated`.

### Packs and patterns (the base unit is one pack)

A pattern is a collection of packs in a certain order. The evaluator's base unit is a **single pack used by
the target learners** (`designs/e-single-pack-retrieval.yaml`): what the simulator predicts for that pack, and what it
cannot represent. A **pattern** is an ordered list of pack uses with the timing between them
(`designs/b-worked-examples-fading.yaml`):

```yaml
packs:
  teach-worked-faded:
    phases:                       # session days relative to the pack's own start
      - {name: Teach, activity: lesson, sessions: [0]}
      - {name: Worked to faded, activity: worked_example, sessions: [0, 1, 2, 3], assist_share: [1.0, 0.67, 0.33, 0.0]}
  mixed-practice:
    phases:
      - {name: Mixed practice, activity: retrieval, sessions: [0], order: interleaved}
arms:
  - {name: one_pack, pack: teach-worked-faded}            # a single pack use
  - name: a_pattern
    pattern:                                               # pack uses in order
      - {pack: teach-worked-faded, start_day: 0}
      - {pack: mixed-practice, start_day: 7, advance_when: "mastery of pack 1"}   # gates are logged, not run
```

`adapt()` flattens a pattern into phases tagged with their pack. Every hole carries a `scope`: **pack** (a lever inside
one pack), **pattern** (order, gaps and progression rules between packs), **population**, **output**, **world** (the
ensemble) or **code**, so pattern-level gaps are logged apart from pack-level ones. Pack metadata and a pattern
artifact from outside this repository plug in by replacing `adapt()`.

An arm given only as `catalogue:` expands each of its principles to `levers.yaml` `catalogue_defaults` (a schedule,
a dose, a mastery rule); each default is logged, because a catalogue entry names principles, not a dose. The evaluator
assumes an authoring setting with no built-in adaptive scheduler, so a schedule or mastery rule in a spec is one the
author builds into the pages.

## checks and outputs

`checks: {end_day, delayed_days: [7, 30]}`: the end-of-design check on `end_day` (default: the last session), then
the delays. `outputs:` lists what the designer wants; producible outputs are in `levers.yaml` `outputs`, the rest
(anxiety, motivation, enjoyment, transfer) log MISSING OUTPUT. `run: {n_learners, seeds}`: seeds must be spent
development seeds (0-31).

**Versions a design can ask for.** `run: {also: [no_lengthening]}` adds a version of the simulator that is otherwise not run. It is shown and never counted in a range. There is one. LearnerSim has two rules by which practice on a later day makes a skill last longer. `space_off`, which every design with several days runs, turns off the older one only. `no_lengthening` turns off both, so it is the version to look at when the question is whether spacing carries a difference.

**The version with the older rule for forgetting** (`older_memory`: `G9` at 0, nothing else changed). How learners forget isn't settled. The other versions change the slower of LearnerSim's two kinds of forgetting, and none that counts
changes the quicker one. So every design that teaches, practises or rereads skills is also run under the rule LearnerSim had before the quicker kind was added. It counts like any other version: it can make a clear answer unsure, never the
reverse. It is there because nobody has settled the rule, not because the older one is thought right (issue #761). Word lists have their own memory rule and don't get it. It is read for the whole class only. Its results by thirds of the class
are not worked out, stored or shown, and the report says so under that table. A design about part of a class (prior attainment novice or advanced, or a narrow spread) doesn't run it, and its report says that its answers were tried under one rule for forgetting only.

### What the range is

The range beside each number is the least and the most over the counted worlds that the design was run in. It is not a confidence interval, and it is likely to be too narrow: the worlds are few and chosen by hand. They switch
mental load and the likeness of skills fully off for some designs, and don't try them at other strengths; what rereading teaches is moved only together with another setting. The report says this in plain words below its comparisons.

### When an answer is unsure

A direction is named from the default (base) world, when the difference is beyond two seed standard errors. Where another counted world doesn't share it, the report prints "higher, unsure" or "lower, unsure", and
a line below the table says what the answer depends on: the other design comes out ahead if ..., neither is shown to be ahead if .... Each world's plain words are `plain` in `levers.yaml` `worlds` (`unsure.py`).
An answer without that word is one that every world this design was run in agrees on. It isn't a proof: the worlds are few, and chosen by hand.

**A least size for the three test scores** (`immediate`, `delayed_7`, `delayed_30`; `LEAST` in `unsure.py`). A world agrees only when it puts the named side ahead by at least half a percentage point, the base world included. That is a
fifth of one question on a test of 40, too little to choose a design for. Without it an answer could be clear because a difference near nothing happened to fall on the right side in every world. The other outputs have no
least size, because half a point doesn't mean the same on them; there the sign alone decides.

**How often a clear answer comes again.** We made the report ten times, three fresh seeds each with 400 learners, for each of 48 pairs of designs in school maths at ages 8 to 11, read on the check after 30 days. When one report
called a design clearly better, another called the same one clearly better 96% of the time, against 90% without the least size, and none called the other one better. The price was one clear answer in five (221 left of 280), most of
them (50 of 59) on worked examples.

- **The interval.** 91% to 99% if the pairs are taken as separate; 86% to 98% if pairs with a design in common are kept together; 85% to 98% if the ten reports are drawn again as well, because every pair ran on the same ten sets of
  classrooms. The report prints the widest.
- **The gain.** With those pairs kept together, the gain over 90% could be nothing. Nearly all of it is on worked examples; elsewhere about 96% came again with or without the least size.
- **By kind it is uneven.** Every clear answer on when to practise, and on recall against rereading, came again. On worked examples 82% did, and on hints and feedback 84%, which was 91% without the least size.
- **What it doesn't cover.** We tried it on the test 30 days later only, with 400 learners and three seeds a report. No pair set blocked against mixed practice. Only the random draws changed; other rules in the
  simulator weren't tried. It says how steady the report is, not whether it is right about learners.
