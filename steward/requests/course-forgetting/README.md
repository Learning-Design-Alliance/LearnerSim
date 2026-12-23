# Request: how course knowledge fades over several delays, for the same students

**Addressed to:** the medical schools that run the Dutch Progress Test of Medicine together (first); any university, school system or platform that tests the same students on a course's content at several delays after it ends (also welcome). Issue label `kind:data-request`.

**About:** the test described in Tio et al. (2016), "The progress test of medicine: the Dutch experience", *Perspectives on Medical Education*, [doi:10.1007/s40037-015-0237-1](https://doi.org/10.1007/s40037-015-0237-1).

## The question

After a course ends, what students learned fades. How fast, over one month, three months, six months and a year? And what protects it: that study was spread over more days, that it was recalled more often, or that it was relearned after being partly forgotten?

## Why your data can help

Most logs stop when the course does, and studies of what is kept often re-use the course's own questions. A question seen before can be answered from memory of that question. To see what is left of the knowledge itself, the later questions have to be **new to the student**.

A progress test comes close to the ideal: the same students sit it four times a year for years, on content whose teaching dates are known to the school, so each student meets each topic at many delays after it was taught.

## What we ask

One row per student and test question:

| field | meaning |
|---|---|
| student | a pseudonymous id, the same across test dates |
| test date | the day of the test |
| question | an id, so that a repeated question can be recognised |
| correct | 1, 0, or "don't know" if that was an option |
| topic | the finest level you hold |
| question seen before | whether the student had met this question, if it is known |

And, per school or cohort:

| field | meaning |
|---|---|
| when the topic was taught | start and end of the course or block that covered it |
| when it came back | any later course or exam that covered it again |

**Most useful of all, if you hold it:** for some of the students, what they did while the course ran (the days they studied or were quizzed on each topic, and whether each answer was right). Without this we can read how fast knowledge fades, but not what protects it.

If you test at only two or three delays, or hold only part of this, please tell us: it may still answer the first question.

## What we would compute

The share of end-of-course knowledge still shown on new questions at each delay, against the same students' results on topics not yet taught, so that growth, guessing and test difficulty are not read as memory. Where study records exist, whether that share goes with the number of days studied, the number of successful recalls, or relearning after a lapse, among topics with equal results when the course ended. Where nobody assigned the study pattern, this would be reported as an association.

## Size

At least three delays after teaching for the same students, one of them six months or more, with questions new to the student at each. Our rough guide is 500 students or more; it is not a calculation. Say what you hold, and we will work out what it can answer before asking for anything.

## How this differs from `long-retention`

[`long-retention`](../long-retention/README.md) asks tutoring platforms to run a script on practice logs, to tell two shapes of the forgetting curve apart. This request is about course content taught at a known time and tested later with new questions, and about what protects it.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
