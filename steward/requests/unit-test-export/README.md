# Request: in-unit practice linked to later unit tests, at larger scale than EDM Cup 2023

**Addressed to:** The ASSISTments Foundation (the ASSISTments platform and E-TRIALS teams). Issue label `kind:data-request`.

**About:** the EDM Cup 2023 release ([osf.io/yrwuh](https://osf.io/yrwuh)), which links in-unit assignments to end-of-unit tests.

## The question

A learner's answers while practising with hints and feedback are used to forecast how they will do on their own. How much less do those answers say about an unaided test of the same skill than about more practice of it? This matters most for skills the learner has only just met.

## Why only your data can answer it

The question needs tutored practice and a later untutored test of the same skills by the same learners. EDM Cup 2023 is the one public release we know of with that design. An answer precise enough to use needs more classes or more school years of the same kind of export, and only ASSISTments holds them.

## What the data would need to contain

The EDM Cup 2023 tables in the same form, for classes or years that are not in that release:

| field | meaning |
|---|---|
| student, class | pseudonymous ids |
| assignment, and its link to a unit test | as in `assignment_relationships` |
| problem and skill | the problem id and its skill code (Common Core or similar) |
| action log | attempts, hints, explanations and answers shown, each with a time stamp |
| unit-test score per problem | first answer, given without help |

Better still: units that opened with an **untutored pretest** on the same skills. That would separate "practice is easier than a test" from "the learner improved in between".

Please say which school years the export covers, so that no learner is counted twice.

## What we would compute

For each skill a learner meets for the first time, how well their earlier answers on related skills forecast (a) their first practice answers and (b) their unit-test answers on it, and the difference between the two.

## Size

About 40,000 learner-and-skill pairs with both first-time practice and a later unit test, which we expect to take several times the classes in EDM Cup 2023. It is a planning figure, and a smaller export with unit pretests would also be valuable.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
