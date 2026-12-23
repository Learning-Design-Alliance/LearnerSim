# Request: items assigned at random within a skill

**Addressed to:** ASSISTments (E-TRIALS and the ASSISTments platform team). Issue label `kind:data-request`.
Second priority among these requests (below).

## The question

Is forgetting in school mathematics practice a power law (the "cascade" form, accuracy falling as
(1 + gap / 5 minutes) to the power -1/2) or one or two exponentials? In ordinary practice logs, which item a learner
meets after a gap depends on the learner, the teacher and the system, so item difficulty rides along with the gap and
can bend the curve. Where the platform assigned the item at random within a skill (as in E-TRIALS experiments and
randomised problem sets), item choice cannot follow the gap, and the curve's shape can be read more cleanly.

By simulation, randomly assigned items separate the cascade from its closest two-exponential rival at about
**0.87 million re-attempt rows** (90% interval 0.54 to 2.2 million) on the shape of one large public K-12 mathematics
corpus, and from its closest single exponential at about **1.21 million** (0.70 to 4.4 million) on the shape of the
KDD Cup 2010 Bridge to Algebra corpus. Both cells are close to the threshold (in simulation, power on them moved
between planning and test), so this request is worth making only together with, or after, the long-retention request.

## Fields (one row per answer)

| column | meaning |
|---|---|
| `learner`, `skill`, `item`, `time`, `correct` | as in every request (`../README.md`) |
| `assigned` | 1 when the platform chose this item at random from the skill's items (or from a set of equivalent items); 0 otherwise. Only rows with 1 are analysed; all rows are used to compute gaps. |
| `z` (optional) | a binary item property (for example, item type). If absent, the script uses the item's first-answer accuracy (harder half = 1). |

## The statistic and the verdicts

The curve channel: per unit, accuracy in each gap bin minus the unit's mean accuracy. Pairs: the cascade against
the two exponentials closest to it on your gaps (`CASC|E2`), and against the closest single exponential (`CASC|E1`).
Floor, screen and discriminant as in `../README.md`; verdict strings in `verdicts.json`.

## Self-test

    python3 steward/requests/drq.py selftest assigned-items

Two synthetic logs of 4,000 learners each. Expected (`selftest.expected.json`):

| synthetic world | pair | floor | score [95% interval] | verdict |
|---|---|---|---|---|
| cascade | CASC\|E2 | FLOOR FAIL | | UNANSWERABLE AT THIS SIZE ... |
| cascade | CASC\|E1 | FLOOR PASS | +0.48 [+0.27, +0.70] | THE CASCADE (A POWER LAW), NOT ONE EXPONENTIAL |
| two exponentials | CASC\|E2 | FLOOR FAIL | | UNANSWERABLE AT THIS SIZE ... |
| two exponentials | CASC\|E1 | FLOOR FAIL | | UNANSWERABLE AT THIS SIZE ... |

The failures are the floor working: the synthetic logs are far below the sizes above.

## Run and return

    python3 steward/requests/drq.py score assigned-items --input export.csv --out results.json --map <your>=<ours> ...

Return `results.json` on the issue, or in a pull request as `steward/requests/assigned-items/results/<holder>.json`.
