# Pre-registration: detection floor for anxiety x item demand (ANX_DEMAND)

- **Study id:** `sel-anx-demand-floor`
- **Issue:** none: a question no issue names (the SEL anxiety candidate, effort-state rival "state matters more on
  harder items"; findings.yaml F-pisa-affect)
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output)
- **Date written:** 2026-12-14

## 1. Question

Does the statistic that measured anxiety x item demand on PISA 2022 (findings.yaml F-pisa-affect, rescored: anxiety x
demand on full credit -0.0114 [-0.0159, -0.0068]; on omission +0.0009 [-0.0074, +0.0093]; anxiety main on omission
+0.0254 [+0.0095, +0.0414]), read on simulated test sittings, recover the terms the `ANX_DEMAND` switch plants, with
their signs, and read about 0 when they are 0? Mechanism `effort-state`; a pass is C2 evidence for the switch (its
mechanism, closed-form checks) and fixes the map from the constant to the statistic that a fit (wave 7) needs.

## 2. Why it is open

The switch is new (this pull request): a maths-anxiety trait read against item demand on test sittings, on the
observed credit logit and on an omission channel. A constant planted on each response's logit is not the coefficient a
logistic regression reads off observed credit: rapid guesses and confusions replace the chance it moves, and the
regression with ability measured from the other items is not collapsible. How large the read is, per unit planted, is
not known until it is measured.

## 3. Hypotheses and rivals

Default: `ANX_DEMAND` 0 (no anxiety term; the additive release). The switch on is the rival "state matters more on
harder items". This is a floor, not a rival test: it asks whether the instrument sees the switch's terms.

## 4. Design

- Unit: seed. One world per seed, `N_LEARNERS` 1,500, the release base plus `ANX_DEMAND=1`, run 170 school days. Every
  arm then sits the same 40 fixed maths forms of 40 items (forms 1001-1040; constructed response; the fresh-item
  table): 2.4 million responses per arm and seed. Arms are paired: the switch draws only from its own stream.
- Arms (`ANX_DC`, `ANX_DC2`, `ANX_O`, `ANX_DO`, `ANX_OMIT_P`):
  - NULL: 0, 0, 0, 0, .0471
  - STUDY: -0.0114, 0, +0.0254, +0.0009, .0471 (the study's printed values)
  - BIG: -0.10, 0, 0, 0, .0471 (for RATIO)
  - OMIT_DO: 0, 0, +0.0254, +0.03, .0471
  - CURVE: -0.0114, +0.0087, 0, 0, .0471 (ANX_DC2 from the follow-up's interquartile contrast, F2 below)
  - CAL: STUDY with `ANX_DC` = -0.0114 / RATIO, RATIO = BIG's read anx x bz / -0.10 on the same seed
- Seeds: 0 and 1 (development seeds, `fast_tier.SD_SEEDS`). Data: none.

## 5. Detection floor and positivity

- **Floor:** this study is the floor. NULL must read 0; the plants must read with their signs (section 7).
- **Positivity:** not applicable (every learner sits every item).
- **Power:** 2.4 million responses per arm and seed; at N 1,500 and 40 forms a timing run gave the interaction's
  standard error near 0.002 on full credit.

## 6. Measures and analysis

`floor.py` (its docstring). M1: logit P(full credit) ~ 1 + theta + bz + anx + anx x bz, omissions scored not correct.
M2: logit P(omitted) on the same terms. theta: the logit of (correct elsewhere in the sitting + .5) / 40, z-scored; bz:
each item's observed difficulty (logit of the share not credited) z-scored over the seed's 1,600 items; anx: the trait
z-scored. CURVE adds (anx^2 - 1) x bz. Standard errors clustered by class within seed; 95% intervals. Every threshold
below is signed.

Formal screen (`formal_screen.py`, SymPy), calls made now: F1 (centred) holds; F2 (c2 = D / (2 (q75 - q25)) on the
trait's scale) holds; F3 (credit, omitted and wrong partition the responses) holds; F4 (omission rises with anxiety
exactly when ANX_O + ANX_DO dz > 0) holds. Calls on the floor, with the chance each is right: NULL READS ZERO (.9);
ANSWER CHANNEL RECOVERED WITH ITS SIGN (.7); OMISSION MAIN RECOVERED WITH ITS SIGN (.85); OMISSION X DEMAND SEEN WITH
ITS SIGN (.85); CURVE NOT RECOVERED AT STUDY SIZE (.5); RATIO below 1 (.9); CALIBRATED PLANT READS IN THE STUDY'S
INTERVAL (.7).

## 7. Verdicts (fixed now), per seed; a verdict that differs between seeds is reported as SPLIT

| condition (signed) | verdict string |
|---|---|
| NULL: M1 anx x bz, M2 anx x bz and M2 anx intervals all contain 0, and abs(M1 anx x bz) < 0.005 | `NULL READS ZERO` |
| otherwise | `FLOOR FAIL: THE NULL WORLD READS A TERM` |
| STUDY: M1 anx x bz upper end < 0 | `ANSWER CHANNEL RECOVERED WITH ITS SIGN: anxiety x demand below 0` |
| otherwise | `ANSWER CHANNEL NOT RECOVERED AT STUDY SIZE` |
| STUDY: M2 anx lower end > 0 | `OMISSION MAIN RECOVERED WITH ITS SIGN: anxiety raises omission` |
| otherwise | `OMISSION MAIN NOT RECOVERED AT STUDY SIZE` |
| OMIT_DO: M2 anx x bz lower end > 0 | `OMISSION X DEMAND SEEN WITH ITS SIGN` |
| otherwise | `FLOOR FAIL: OMISSION X DEMAND NOT SEEN` |
| CURVE: M1 (anx^2 - 1) x bz lower end > 0 | `CURVE RECOVERED WITH ITS SIGN` |
| otherwise | `CURVE NOT RECOVERED AT STUDY SIZE` |
| CAL: M1 anx x bz in [-0.0159, -0.0068] | `CALIBRATED PLANT READS IN THE STUDY'S INTERVAL` |
| otherwise | `CALIBRATED PLANT READS OUTSIDE THE STUDY'S INTERVAL` |

RATIO is reported per seed. The suggested fitting box for each constant follows from the reads (README).

## 8. Compute

Measured (N 1,500, one core): building and running a world 170 school days about 30 s; one arm's 40 sittings 0.9 s
and its two fits 4.0 s; peak memory 0.65 GB. Two seeds, six arms: about 3 minutes on the local machine, under the
30-minute ceiling; `out/floor.json` is written after each seed.

## 9. What is returned

`out/floor.json`: per seed and arm, n, the omission rate and every coefficient with its interval; RATIO; the verdicts.
`out/formal-screen.json`: F1-F4.

## 10. Ethics and consent

Simulation only, no participants.
