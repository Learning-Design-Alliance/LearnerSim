# Request: the scheduler's prediction at serving (offer log)

**Addressed to:** Riiid (the Santa TOEIC app; the EdNet datasets). Issue label `kind:data-request`.

## The question

In EdNet, learners answer some questions in parts they chose themselves and others that the system served. Right
after an exposure, a question met in a learner-chosen part is answered correctly more often than one the system served,
and the difference fades within minutes to hours. Two explanations fit the released data equally well:

- **A boost from choosing (world A).** Choosing what to study gives a short-lived boost to recall, about 0.21 on the
  log-odds scale, fading with a time constant of about 10 minutes.
- **Selection in what is served (world B).** Choosing does nothing. The scheduler re-serves soon the items it
  predicts a learner is weak on, so served items at short gaps are harder, and the difference is a property of which
  items were served.

The released EdNet files cannot separate these at any size, because they do not record what the scheduler predicted
when it served each item. With the scheduler's own prediction at the moment of serving, the comparison can be made
within strata of that prediction: selection disappears inside the strata, a boost does not. Only Riiid holds that
prediction.

## Fields (one row per answer)

| column | meaning |
|---|---|
| `learner` | a pseudonymous learner id (never sent anywhere) |
| `skill` | the tag or skill the question practises (the first tag when there are several) |
| `item` | the question id |
| `time` | when the answer was submitted (seconds since 1970, or ISO 8601) |
| `correct` | 1 correct, 0 incorrect |
| `chosen` | 1 when the learner chose the part or set the question came from; 0 when the system served it |
| `prediction` | the scheduler's predicted probability (or logit) that the learner answers this question correctly, **as computed when the question was served or presented**, for every row, chosen rows included. The exact value the scheduler used matters: a recomputed or noisier copy needs far more rows (below). Rows without it are left out and counted. |

## The statistic and the verdicts

Per unit (a group of learners holding about 5,000 re-attempt rows) and gap group (1-3 min, 3-10 min, 10-32 min,
32 min-17 h, 17 h-69 d): the chosen-minus-served difference in the learner-centred outcome, within 20 strata of
`prediction` (the channel `chp`; the same without strata, `ch`, is reported for comparison). Worlds A and B are
planted on your design, the identifiability screen (version 2) is the floor, and your data are scored on the
discriminant between them (+0.5 = world A, -0.5 = world B). Verdict strings: `verdicts.json`.

## Size

By simulation, about **1.28 million re-attempt rows** (90% interval 0.75 to 4.2 million) with the exact prediction;
EdNet already holds more than that. With a noisy copy of the prediction (error sd 0.5 on the log-odds scale) about
2.2 million (1.1 to 137 million). These are upper bounds; the floor tells you whether your data suffice.

## Self-test

    python3 steward/requests/drq.py selftest offer-log

Two synthetic logs of 1,000 learners each. The self-test plants a stronger boost (0.6 log
odds) than the registered 0.21, because a log this small cannot show 0.21. Expected (`selftest.expected.json`):

| synthetic world | floor | score [95% interval] | verdict |
|---|---|---|---|
| boost from choosing | FLOOR PASS | +0.34 [+0.18, +0.49] | A SHORT CHOSEN-EXPOSURE BOOST ... |
| selection in what is served | FLOOR PASS | -0.42 [-0.59, -0.24] | SELECTION IN WHAT THE SYSTEM SERVES ... |

## Run and return

    python3 steward/requests/drq.py score offer-log --input export.csv --out results.json --map <your>=<ours> ...

Return `results.json` on the issue, or in a pull request as `steward/requests/offer-log/results/riiid.json`.
