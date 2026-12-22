# Request: item-level quiz answers, for how much of a practice gain is left on near and far transfer problems

**Addressed to:** Dr. Jakob Schwerter, Hector Research Institute of Education Sciences and Psychology, University of Tübingen (corresponding author), with Fani Lauermann, Thomas Dimpfl and Matthew L. Bernacki. Issue label `kind:data-request`.

**About:** Schwerter, Lauermann, Dimpfl & Bernacki (2026), "Retrieval practice in higher education: Causality and content transfer effects in a gateway math course", *Journal of Educational Psychology*, [doi:10.1037/edu0001042](https://doi.org/10.1037/edu0001042). The authors' preprint says: "Data is available upon request and will be made publicly available."

## The question

When learners practise a kind of problem, how much of the gain is left on problems further and further from what they practised? And does the amount of practice change how fast the gain falls off?

## Why your data can answer it

Most transfer studies have one task at each distance, so distance cannot be told apart from whatever else is particular to that task. Others test only learners who practised, so a smaller gain cannot be told apart from a harder task. Your study has what both lack: problems assigned to practice at random, three distances (isomorphic, near, far), several problems at each distance in every quiz, and students who were not assigned a problem answering the same quiz items. We found no other study with all of these.

## What the data would need to contain

One row per student and quiz item, for all three cohorts:

| field | meaning |
|---|---|
| student | a pseudonymous id, the same across pretest, exercises, quizzes and exam |
| cohort and group | 2022/2023, 2023/2024 or 2024/2025, and the randomised group |
| quiz and item | which quiz, which item, and its position |
| distance level | isomorphic, near or far, as you classified it |
| matching practice problem | the exercise problem (or problems) the item goes with, and whether this student was assigned it |
| answer | correct or not, with "not attempted" kept apart from "wrong" |
| timing | when the quiz was taken, and time on the item if it was logged |

One row per student and weekly exercise problem: assigned or not, completed or not, correct or not, time stamp and duration. This is what lets the **amount** of practice be read.

Useful as well: pretest scores, the item-level final exam with its date, and the supplementary table that maps items to distance levels.

## What we would compute

The effect of assigned practice on each quiz item, then how those effects change with distance, treating items as a sample of the problems that could have been set at that distance. The same again by amount of practice. Assignment is the main comparison; participation comes second.

## Size

Everything you have: 636, 584 and 571 students in the three cohorts. If only one cohort can be shared, 2023/2024 or 2024/2025 would help most, since each quiz in those years held 9 near and 9 far items.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
