# Request: what a learner was shown after a wrong answer, with a later attempt a week or more on

**Addressed to:** Eedi, first (the full platform logs); Riiid, second (Santa and EdNet), where a short statement alone would help. Issue label `kind:data-request`.

## The question

A learner gets a question wrong and is shown the right answer. A week or more later they meet the same skill again. Does having seen the answer still help, or has the gain gone?

## Why only your data can answer it

Public logs record that an answer was wrong. They rarely record, in order, **what the learner then saw**: whether the correct option was marked, whether a worked explanation or video was opened, and when. Without that, "was shown the answer and forgot it" cannot be told apart from "never saw it".

- **Eedi:** we found no record of what was shown after an answer in the public NeurIPS 2020 release. The platform's own logs may hold it.
- **Riiid:** EdNet KT3 and KT4 record when an explanation is opened and closed, but we found nothing in their documentation on what the result screen or the explanation shows after a wrong answer.

## What we ask of Eedi

One row per event, in time order:

| field | meaning |
|---|---|
| student | a pseudonymous id |
| question and topic | ids, with the topic at the finest level you hold |
| time | of every attempt, to the second, with **every** attempt kept, not only the latest |
| option chosen, correct or not | as in the public release |
| what was shown next | correct option marked, explanation or video opened, tutor chat, or nothing, with its time |
| who set the question | the teacher, the platform or the student, if it is recorded |

## What we ask of Riiid

No data. Two answers would do: after a wrong submission in Santa, does the result screen mark the correct option? And does the explanation state the correct option?

## What we would compute

Among learners who got a question wrong, accuracy on the same topic 7 days or more later, for those who were shown the answer against those who were not, comparing like with like on prior accuracy, topic and gap. Where opening an explanation was the learner's choice, this would be reported as an association.

## Size

At least 500 learners with a wrong answer, a logged display, and a later attempt on the topic after 7 days or more. More is better.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
