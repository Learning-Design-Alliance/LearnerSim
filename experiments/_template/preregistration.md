# Pre-registration: <study title>

Commit this file on its own, before any run of the study's counted analysis. Fill every section; where a section does
not apply, say why in one line. Delete these instructions.

- **Study id:** `<study-id>` (the folder name)
- **Issue:** #<number> (or "none: a question no issue names")
- **Authors and coders:** who ran it; for every coded construct, the coder (a person, a rule set, or a model with its
  prompt version) and the reference it was checked against (a blind second coder, an objective criterion, or none)
- **Date written:**

## 1. Question

One sentence. Which mechanism, target or rival does it bear on (ids from `model/mechanisms.yaml`,
`model/targets.yaml`)? Which rung would a pass support (C1-C6, CONTRIBUTING.md)?

## 2. Why it is open

What the literature and this repository already show, with sources (author, year, table or page). What result would
change the model.

## 3. Hypotheses and rivals

The current form, each rival form, and what each predicts for the statistic in section 6. For a rival test, the two
questions, both answered:

- Q1: is the default rejected against the family?
- Q2: which alternative leads?

## 4. Design

- Unit of assignment (learner, class, school, item, seed), arms, dose, duration.
- Simulator settings: the release base (`model/release_base.py`) plus the switches each arm sets, exactly as
  `OVERRIDE=` strings. A new mechanism is a switch that is off by default and byte-identical when off.
- Seeds: development seeds only. Never the held-out seeds or sealed corpora (CONTRIBUTING.md).
- Data (if any): the corpus id in `data/data-sources.json`, its licence, and the rows used.

## 5. Detection floor and positivity

- **Floor:** the effect planted (where, how large: the size the rival forms disagree by), the world or synthetic data
  it is planted in (shaped like the real data, including any stratum structure the statistic is sensitive to), and
  the result the instrument must give. A null from an instrument that cannot see its own plant is not a finding.
- **Positivity:** the counts each question needs (for example, learners who met the dependent skill without its
  prerequisite). If a count is zero the verdict is "unanswerable", not "null".
- **Power:** N, from a simulator power run at the planted size, with the run that produced it.

## 6. Measures and analysis

- The statistic, its sign convention, and the code that computes it.
- Reliability of each outcome measure (the ceiling): reported, estimated or bounded; how grading noise (human or
  model graders; binary, ordered, partial credit) is carried into the verdict.
- Controls: family-matched and deranged, not permuted; permutation of the unit the treatment was assigned to; a
  control the size of what it controls for; for a slope, one slope per stratum.
- Direction: every threshold is signed. A verdict built from an absolute value is not a verdict.

## 7. Verdicts (fixed now)

| condition (signed) | verdict string |
|---|---|
| floor fails | `FLOOR FAIL: <...>` |
| positivity count below <n> | `UNANSWERABLE: <...>` |
| <statistic> > <threshold> | `<...>` |
| otherwise | `<...>` |

## 8. Compute

The placement table (`contributing/TEST-TIERS.md`): each job, its measured time and peak memory on each device it
could run on, the measurement's file, the chosen device, and the limit it must fit under.

## 9. What is returned

The aggregate files in `out/`, one JSON object per statistic (value, interval, n, seed). No row-level data.

## 10. Ethics and consent

For simulator-only work: "simulation only, no participants". For any data about people: the licence and consent
basis, whether AI processing is allowed, and who approved the protocol. A study run with learners inside an edtech
platform needs its own research protocol and consent mechanism; a platform's terms of service are not research
consent.
