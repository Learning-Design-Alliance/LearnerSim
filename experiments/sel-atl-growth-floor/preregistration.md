# Pre-registration: detection floor for approaches to learning on growth (ATL_GROWTH)

- **Study id:** `sel-atl-growth-floor`
- **Issue:** none: a question no issue names (the SEL approaches-to-learning candidate; response-and-within-task-learning
  rival "approaches to learning raise growth beyond effort")
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output; the
  simulated teacher rating is pi through a stated error)
- **Date written:** 2026-12-14

## 1. Question

Does the statistic that measured approaches to learning on growth (ECLS-K:2011, grades 4 to 5 maths: +0.036 [+0.021,
+0.051] SD of next-year maths per SD of teacher-rated approaches to learning, beyond prior maths and working memory;
UNDECIDED against its 0.05 margin), read on simulated cohorts, move with the planted `ATL_G` with its sign? Where does
the release (`ATL_G` 0) already read, and which `ATL_G` reads the study's value? A pass is C2 evidence for the switch and
gives the map a fit needs.

## 2. Why it is open

The switch is new (this pull request). The release already ties conscientiousness pi to growth through effort,
optional practice and quitting, so the statistic is not 0 at `ATL_G` 0, and how far `ATL_G` moves it is unknown until
measured. The evidence itself is undecided, so this is test-first: the switch must be fittable with 0 in range.

## 3. Hypotheses and rivals

Default: `ATL_GROWTH` 0 (pi acts on growth only through its existing routes). Rival: the switch on. A floor, not a
rival test.

## 4. Design

- Unit: seed. Per seed and arm a world of `N_LEARNERS` 1,500, the release base plus `ATL_GROWTH=1` at the arm's
  `ATL_G`, run 350 school days; the same fixed maths form (form 2001, 60 items over all eight maths components) sat at
  school day 170 (pre) and 350 (post).
- Arms (`ATL_G`): NULL 0, G05 0.05, G10 0.10, G20 0.20, NEG10 -0.10; then CAL at the `ATL_G` the line through the five
  arms' reads gives for +0.036.
- Seeds: 0-3 (development seeds, `fast_tier.SD_SEEDS`). Data: none.

## 5. Detection floor and positivity

- **Floor:** this study is the floor: the statistic must rise with `ATL_G` and read a planted G10 and NEG10 with their
  signs against NULL.
- **Positivity:** not applicable.
- **Power:** 6,000 learners pooled (the study: 5,049); a smoke run (N 300, 2 seeds) read a +0.2 plant's difference
  with an interval about ±0.05, so at N 6,000 about ±0.015.

## 6. Measures and analysis

`floor.py` (its docstring). The study's ATL arm: an errors-in-variables regression of z(post) on z(pre), z(NR) and
z(AtL). AtL_obs = sqrt(.653) z(pi) + sqrt(.347) e (the rating's reliability), NR_obs = sqrt(.687) z(b) + sqrt(.313) e
(Numbers Reversed's), both from a stream keyed on the seed and so the same in every arm of a seed. Controls corrected
for error variance (pre by its split-half Spearman-Brown reliability on the form, NR by .313), AtL not. Seeds pooled,
each standardised within itself. Intervals: class-cluster bootstrap within seed, 1,000 draws; an arm's difference from
NULL uses the same drawn classes in both (paired). Thresholds signed.

Formal screen (`formal_screen.py`, SymPy), calls made now: G1 (centred log multiplier), G2 (gradient g, ratio
exp(g (z_i - z_j))), G3 (first-order gain change G r (1 - theta / L) g z) and G4 (mean multiplier exp(g^2 / 2)) hold.
Floor calls, with the chance each is right: ATL PLANT RECOVERED WITH ITS SIGN (.8); NEGATIVE PLANT READ WITH ITS SIGN
(.8); THE STATISTIC RISES WITH ATL_G (.95); RELEASE NOT SEPARATED FROM THE STUDY'S INTERVAL (.4); CALIBRATED PLANT READS
IN THE STUDY'S INTERVAL (.6).

## 7. Verdicts (fixed now)

| condition (signed) | verdict string |
|---|---|
| G10 minus NULL, lower end > 0 | `ATL PLANT RECOVERED WITH ITS SIGN` |
| otherwise | `ATL PLANT NOT RECOVERED AT ATL_G 0.10` |
| NEG10 minus NULL, upper end < 0 | `NEGATIVE PLANT READ WITH ITS SIGN` |
| otherwise | `NEGATIVE PLANT NOT READ AT ATL_G -0.10` |
| slope of the five reads on ATL_G > 0 | `THE STATISTIC RISES WITH ATL_G` |
| otherwise | `FLOOR FAIL: THE STATISTIC DOES NOT RISE WITH ATL_G` |
| NULL upper end < 0.021 | `RELEASE READS BELOW THE STUDY'S INTERVAL` |
| NULL lower end > 0.051 | `RELEASE READS ABOVE THE STUDY'S INTERVAL` |
| otherwise | `RELEASE NOT SEPARATED FROM THE STUDY'S INTERVAL` |
| CAL estimate in [0.021, 0.051] | `CALIBRATED PLANT READS IN THE STUDY'S INTERVAL` |
| otherwise | `CALIBRATED PLANT READS OUTSIDE THE STUDY'S INTERVAL` |

The suggested fitting range for `ATL_G` is the `ATL_G` interval the line gives for [0.021, 0.051], widened to hold 0.

## 8. Compute

Measured: a world of 1,500 run 170 school days takes about 30 s on one core, so 350 days about 65 s; 24 runs on 4
cores about 7 minutes, then the bootstrap (about 2 minutes); peak memory under 1 GB a process. Each run is written to
`out/runs/` as it ends and skipped on a restart. Under the 30-minute ceiling.

## 9. What is returned

`out/floor.json`: per arm the estimate, interval and difference from NULL; the pre-test reliabilities; the line and the
calibrated `ATL_G`; the verdicts. `out/formal-screen.json`. The per-run files in `out/runs/` are simulator output used
only to compute these and are not committed.

## 10. Ethics and consent

Simulation only, no participants.
