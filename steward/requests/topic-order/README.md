# Request: Math Garden practice where order or access was set at random

**Addressed to:** Prowise Learn (Math Garden), and the Department of Psychological Methods, University of Amsterdam (Annie M. Johansson, Alexander O. Savi, Han L. J. van der Maas and Abe D. Hofman, the last also at Prowise Learn). Issue label `kind:data-request`.

**About:** Math Garden data as used in Johansson, Savi, van der Maas & Hofman (2024), [doi:10.31234/osf.io/6tduv](https://doi.org/10.31234/osf.io/6tduv), which says that "data are available from the corresponding author upon reasonable request", and in the randomised skip-button study of Savi, Ruijs, Maris & van der Maas (2018), [doi:10.1016/j.compedu.2017.12.008](https://doi.org/10.1016/j.compedu.2017.12.008).

## The question

Does practising one arithmetic skill make a *different* skill easier to learn later, and does it matter which comes first?

## Why your data can answer it

In an ordinary log, learners reach skill B after skill A because they are ready for it, so order and ability go together. That can only be untangled where chance, not the learner, decided what came first or what was available. Math Garden has many games, frequent practice by primary-school children, and has run randomised experiments inside the platform.

## What the data would need to contain

**First choice:** any period or experiment in which the order of games or item sets, or the date a game opened, was assigned at random, by child or by class.

**Second choice:** the log around the randomised skip-button delay. It would show whether a change in effort that the child did not choose carries over to later learning.

One row per answer:

| field | meaning |
|---|---|
| child, class | pseudonymous ids |
| age or grade | in years or school group |
| game and item | ids, with the operation practised |
| time, response time | time stamp of the answer and its duration |
| correct, skipped | the outcome |
| child and item ratings | at the time of the answer, if they are stored |
| assigned condition | what was randomised, the unit it was assigned to, and the dates |

If neither kind of assignment exists, please just say so: that settles the matter.

## What we would compute

The effect of being assigned skill A first on later answers to **new** items of skill B, and the reverse, by assigned condition. For the skip-button log, the effect of the assigned delay on later answers to new items.

## Size

A few hundred children per condition would already be useful; more allows more pairs of skills.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
