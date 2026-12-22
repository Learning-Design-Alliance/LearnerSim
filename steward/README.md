# Steward kit (version 1)

A data steward holds learner data that the maintainers cannot or should not read. The steward runs the scorer on
their own machine and sends back only aggregates; the maintainers never receive a row. This folder is everything a
steward needs.

| file | what |
|---|---|
| `schema.json` | the data shape: five parts (dataset, learners, items, responses, conditions) |
| `run.py` | the helper: `validate`, `positivity`, `floor`, `score` (standard library only) |
| `example-synthetic.json` | a synthetic file in the shape, made by `run.py synth`: 128 learners in 16 groups, two arms by group |
| `verdicts.example.json` | an example verdicts file (the real one is written by the maintainers before you run) |
| `aggregates.example.json` | what `score` writes for the synthetic file: the only file a steward sends back |

## What every steward provides

| what | why |
|---|---|
| The data in `schema.json`'s shape, with a dictionary entry for every extra field and every null | A value that parses can still mean something else: a placeholder string where a time was removed reads as a time unless it is null with a reason |
| Who the learners are: age or grade, setting, country | Targets are read by age; off-age data counts at lowered weight |
| How each outcome is graded: by a person, a rule or a model; binary, ordered, partial credit or a score | Grading noise is part of the model, not only of the reading |
| The reliability of each outcome, or the repeated measures to estimate it | No accuracy number is read without its ceiling |
| How conditions were assigned, if any, and the unit assigned | The controls permute that unit |
| The licence, the consent basis, and whether AI processing is allowed | A platform's terms of service are not research consent |
| A promise that the data stay unread for this purpose, by the steward and by anyone else, until the run | A held-out set read early is no longer held out |

## Data requests

`requests/` holds requests to particular data holders: one script (`requests/drq.py`, standard library only) that a
holder runs on their own systems, a verdicts file per request written before any holder runs it, and a self-test on
synthetic data. The holder returns only the aggregates file. A second kind of request
asks a study's authors or a platform to share data. See `requests/README.md` (its last section, `#requests-to-share-data`).

## The steps

    python3 steward/run.py synth --out rehearsal.json          # rehearse the whole pipeline on synthetic data first
    python3 steward/run.py validate DATA.json
    python3 steward/run.py positivity DATA.json --verdicts VERDICTS.json
    python3 steward/run.py floor DATA.json --verdicts VERDICTS.json
    python3 steward/run.py score DATA.json --verdicts VERDICTS.json --out aggregates.json

1. **validate** checks the file against the schema and then what a schema cannot see: sentinel strings standing in for
   a value, times outside the collection window or in the future, attempt numbers out of time order, outcomes outside
   the scale, ids that point at nothing, and nulls with no reason. Fix every error before going on.
2. **positivity** reports the counts each registered question needs (units per arm; learners who met a dependent
   skill before its prerequisite). A count below its minimum makes the questions resting on it UNANSWERABLE, which is
   the answer, not a null.
3. **floor** reassigns the arms at random across the assigned units (so any real effect is gone), plants the
   registered effect on learner means (capped at the top of the scale, so the recovered size can be smaller than the
   planted one), and requires the statistic's interval to exclude zero with the planted sign. It also reports the
   unplanted copy, which should sit near zero. A FLOOR FAIL means the data cannot answer the question at that size:
   the run stops there and the verdict is "floor fails".
4. **score** computes each registered statistic on the real data, compares it, signed, with the model's predicted
   band, and writes the aggregates.

The synthetic example shows each outcome: one positivity count passes and one is UNANSWERABLE (its dependent skill is
always met after its prerequisite), and the floor passes.

## The aggregates format (what you send back)

One JSON object, `format: steward-aggregates-v1`:

- `verdicts_id`, `dataset` (its name only);
- `run`: SHA-256 of the input file, of the verdicts file and of `run.py`, the Python version and the time;
- `positivity`: each count with its minimum and status;
- `floor`: each plant with the recovered value, its interval, the unplanted copy and FLOOR PASS or FLOOR FAIL;
- `statistics`: one object per statistic with `value`, `interval`, `interval_type`, `n` (learners), `n_units` (the
  units the interval is computed over), `seed` and `verdict`. A statistic resting on fewer units than the verdicts
  file's `min_cell` is replaced by `suppressed` with its reason.

Nothing at row level is in it: no learner, item or response id, and no per-learner value. Read it before you send it.

## What the maintainers give each steward

The verdicts file, fixed before any run: the positivity questions and their minimums, each statistic with the model's
predicted band and the verdict string for every outcome, the floor's planted size, the seed and the smallest
reportable cell. Version 1 of `run.py` scores two statistics (`arm_difference`, `mean_outcome`); a question that needs
another adds it to `run.py` in a pull request, with its floor, before the steward runs.
