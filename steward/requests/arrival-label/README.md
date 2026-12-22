# Request: whether the learner or the platform picked each exercise, recorded before the answer

**Addressed to:** Junyi Academy Foundation, Taiwan (the team that holds the practice logs). Issue label `kind:data-request`.

**About:** the Junyi Academy Math Practicing Log to January 2015, released with Chang, Hsu & Chen, "Modeling Exercise Relationships in E-Learning: A Unified Approach" (EDM 2015).

## The question

After a mistake, do learners behave differently on an exercise they picked themselves than on one the platform suggested? Do they try again, ask for a hint, or leave?

## Why only your data can answer it

The public log's README describes its `suggested` field as "Whether the exercise is suggested by the system according to prerequisite relationships on the knowledge map". To compare what learners do after a mistake, that label has to be fixed **when the exercise is opened** and must not change with the answer. Only Junyi can say when the field is written, or export it as it stood at opening.

## What we ask

1. **A short answer first:** at what moment is `suggested` written, and can it change after the learner answers?
2. **If the label at opening is stored,** an export with one row per event, in time order:

| field | meaning |
|---|---|
| student | a pseudonymous id |
| exercise and visit | the exercise, and an id for each time it was opened |
| how the learner arrived | chosen from the map, suggested by the platform, or assigned by a teacher, **as recorded at opening** |
| what else was on offer | the exercises suggested at that moment, if stored |
| events in order | each attempt, hint and exit, with time stamp and correctness |

Any recent period would do; it need not be the 2012-2015 one.

## What we would compute

What learners do next after a first mistake, by how they arrived at the exercise, comparing each learner with themselves. Learners pick what they feel ready for, so this describes what happens; it does not show that choosing causes it. If suggestions were ever switched on or off at random, that period could answer the causal question, and we would ask for it first.

## Size

About 500 learners or more with first mistakes on both kinds of exercise.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
