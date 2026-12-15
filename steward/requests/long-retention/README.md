# Request: re-tests 7 days to 2 years after practice, in a multi-skill tutor

**Addressed to:** McGraw Hill ALEKS (progress assessments and knowledge checks that re-test topics after they are
mastered); ASSISTments (reassessment tests sent days to months after a skill builder is mastered). Any holder of a
tutor log with the same shape is welcome. Issue label `kind:data-request`.

## The question

Most practice logs hold few answers more than a week after a skill was last practised, so two questions stay open:

1. **The forgetting law.** Over gaps of a week to two years, does accuracy fall like two exponentials (a fast and a
   slow trace) or like a power law? Over the gaps ordinary logs hold, the two are nearly indistinguishable; the
   difference shows at long gaps.
2. **Where the forgetting rate lives.** Do items with a given property (for example, the harder items) lose more with
   the gap within the same skill, or do some skills forget faster whatever the item? In ordinary logs the two are
   confounded, because the items a learner meets depend on the skill.

The shape matters: a tutor with many skills and several items per skill, with a large share of answers given a week
or more after the skill's last practice. Vocabulary review logs (one card per word) do not have this shape and, by
simulation, settle neither question.

## Size

By simulation, with half of the rows at gaps of 7 days to 2 years, on the shape of the KDD Cup 2010 Bridge to Algebra
corpus: the forgetting law at about **320,000 re-attempt rows** (90% interval 242,000 to 470,000); the cascade
against one exponential at about 890,000 (560,000 to 2.2 million); the item-property rate against a skill rate at
about 1.6 million (0.9 to 6.6 million). These are upper bounds; the floor tells you whether your data suffice. Rows
at short gaps are useful as well; send everything you can run on.

## Fields (one row per answer)

| column | meaning |
|---|---|
| `learner`, `skill`, `item`, `time`, `correct` | as in every request (`../README.md`). For ALEKS, `skill` is the topic and `item` the instance or problem; include learning-mode answers and assessment answers alike. |
| `z` (optional) | a binary item property (for example, item type). If absent, the script uses the item's first-answer accuracy (harder half = 1). |

## The statistic and the verdicts

Pairs: two exponentials (2 hours and 20 days) against the power law closest to them on your gaps (`TWO|PL`, the curve
channel); an item-property rate against a skill rate (`RATE|SEL`, the within-skill contrast between the two sides of
the item property, by gap band); the cascade against the closest single exponential (`CASC|E1`). Floor, screen and
discriminant as in `../README.md`; verdict strings in `verdicts.json`.

## Self-test

    python3 steward/requests/drq.py selftest long-retention

Three synthetic logs of 4,000 learners each, with many answers at gaps of 7 days or more. Expected
(`selftest.expected.json`), first pair:

| synthetic world | TWO\|PL floor | score [95% interval] | verdict |
|---|---|---|---|
| two exponentials | FLOOR PASS | +0.58 [+0.35, +0.82] | TWO EXPONENTIALS, NOT A POWER LAW ... |
| cascade (power law) | FLOOR PASS | -0.44 [-0.65, -0.26] | A POWER LAW, NOT TWO EXPONENTIALS ... |
| item-property rate | FLOOR PASS | +0.02 [-0.22, +0.32] | NOT SEPARATED ... |

The other pairs' expected lines are in the file. Some floors fail and some scores lie outside both worlds: that is the
floor and the verdict rules working on synthetic worlds that are neither of a pair's two.

## Run and return

    python3 steward/requests/drq.py score long-retention --input export.csv --out results.json --map <your>=<ours> ...

Return `results.json` on the issue, or in a pull request as `steward/requests/long-retention/results/<holder>.json`.
