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

## arms and phases

```yaml
arms:
  - name: massed_practice
    reference: true            # comparisons are against this arm (default: the first)
    phases:
      - name: Teach
        activity: lesson       # lesson | retrieval | problem_solving | restudy | worked_example | mastery_check
        sessions: [0]          # calendar days from the design's start
      - name: Practice
        principles: [retrieval-practice]   # principles.yaml ids, for the checker and the principle->lever check
        features: [timed]                  # checker features (timed, public_ranking, points_for_completion, ...)
        activity: retrieval
        sessions: [0, 2, 7, 14]
        attempts_per_skill: 3  # per session
        assist_share: [1.0, 0.5, 0.0]      # worked steps per session (fading); default 0, or 1 for worked_example
        order: blocked         # blocked | interleaved
        hints: on              # on | off
        feedback: {type: immediate_correct, timing: immediate}   # type: immediate_correct | refutation | explanation | none
        mastery: {criterion: 0.8, window: 4, max_attempts: 10}
        time_budget_min: 10
        social: {leaderboard: true, peer_discussion: false}
        difficulty_order: easy_first       # mixed (default) | easy_first | hard_first
        gap_minutes: 10                    # minutes left between tries on the same day; default 0
        sequencing_control: learner        # who chooses the practice, for this phase only; default: the population's
  - name: pattern_arm
    catalogue: "Game-Based Mastery Learning (e.g., Duolingo Pattern)"   # a catalogue pattern by name
```

The last three change no run: the simulator has no rule for them, and each is logged as a hole. They let a design say what it does, so that the report can say what the research knows about it.

### What the simulator has no rule for

Where two arms differ in something the simulator can't feel, the report opens with what research says about it: the research can't tell them apart, there is too little of it, it shows a difference that the simulator has no
rule for, or nobody here has looked. The arms are compared by the values of the fields above, never by their names or any other free text. The entries are in `levers.yaml`, `research`; the rules they must pass are in
`dont_know.py`. Where the research comes out differently for two outcomes, such as understanding an idea and carrying out a procedure, the report prints both, each with its own advice. The same content is in `out/<design>.json`, `not_simulated`.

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
