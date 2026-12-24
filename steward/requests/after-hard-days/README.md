# Request: how a run of failures affects a learner's work over the next few days

**Addressed to:** ASSISTments (E-TRIALS), and any tutor or research group that has set how hard a session is at random. Issue label `kind:data-request`.

## The question

After a session, or several days, in which a learner fails most questions, do they do worse on things they already know? If so, how much of that is still there on the next school day, and on the two after it?

## Why published work does not answer it

The one study we found that follows people after unsolvable problems is Young & Allin (1986), "Persistence of learned helplessness in humans", *The Journal of General Psychology*, [doi:10.1080/00221309.1986.9710544](https://doi.org/10.1080/00221309.1986.9710544). It tested 50 college students once each, up to six hours later. We found nobody tested the next day, no children, and no study of several hard days in a row.

In ordinary logs, learners who fail a lot also differ in what they know and in what they are given next. So the difficulty has to have been set by chance.

## What we ask

One row per answer:

| field | meaning |
|---|---|
| learner | a pseudonymous id |
| skill, question | ids |
| time | of every answer, to the second |
| correct or not | on the first try, before any hint |
| condition | hard or ordinary, as assigned at random; or how the difficulty was drawn |
| days in the condition | one, or how many in a row |
| help used | hints or answers shown, if recorded |

The data can answer the question if:

- **the difficulty was assigned at random,** by learner or by session;
- **a skill the learner already knew was checked afterwards,** with ordinary questions, the same day and on at least one later day (three is better);
- **that skill was not practised or taught in between,** or the log shows when it was.

Several hard days in a row for some learners would help most. So would a test of the same skill before the hard session, and learners of school age.

## What we would compute

The difference in accuracy on the known skill between learners given the hard and the ordinary sessions, on the same day and on each later day, and the share of the first difference that is left each day. If the number of hard days varies, also whether the effect builds up.

## Size

Whatever you hold. If you can tell us the number of learners and questions in each condition, we will work out first whether they are enough, and say so if they are not.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
