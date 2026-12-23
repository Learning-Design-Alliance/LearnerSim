# Detection floor for anxiety x item demand (ANX_DEMAND)

**Asked** (preregistration.md, committed before the run): read on simulated test sittings, does the statistic that
measured anxiety x item demand on PISA 2022 (findings.yaml F-pisa-affect, rescored) recover the terms the `ANX_DEMAND`
switch plants, with their signs, and read about 0 when they are 0?

**Run** (14 Dec 2026): `cd model && OMP_NUM_THREADS=1 python3 ../experiments/sel-anx-demand-floor/floor.py`, seeds 0
and 1, N 1,500, 2.4 million responses per arm and seed; `out/floor.json`. `formal_screen.py` -> `out/formal-screen.json`.
About 1 minute in all. Simulation only.

## Verdicts, as fixed in the plan

| verdict | seed 0 | seed 1 |
|---|---|---|
| null | `NULL READS ZERO` | `NULL READS ZERO` |
| answer channel at study size | `ANSWER CHANNEL NOT RECOVERED AT STUDY SIZE` | `ANSWER CHANNEL NOT RECOVERED AT STUDY SIZE` |
| omission main | `OMISSION MAIN RECOVERED WITH ITS SIGN: anxiety raises omission` | same |
| omission x demand | `OMISSION X DEMAND SEEN WITH ITS SIGN` | same |
| curve | `CURVE NOT RECOVERED AT STUDY SIZE` | `CURVE RECOVERED WITH ITS SIGN` (SPLIT) |
| calibrated plant | `CALIBRATED PLANT READS IN THE STUDY'S INTERVAL` | same |

## Reads (logit per SD of anxiety per SD of demand; 95% intervals clustered by class)

| arm | planted | seed 0 | seed 1 |
|---|---|---|---|
| NULL, M1 anx x bz | 0 | +0.0038 [-0.0081, +0.0157] | +0.0030 [-0.0065, +0.0124] |
| STUDY, M1 anx x bz | -0.0114 | +0.0019 [-0.0100, +0.0137] | -0.0009 [-0.0104, +0.0086] |
| BIG, M1 anx x bz | -0.10 | -0.0230 [-0.0348, -0.0111] | -0.0375 [-0.0470, -0.0281] |
| RATIO (BIG read / planted) | | 0.23 | 0.38 |
| CAL, M1 anx x bz | -0.0114 / RATIO (-0.050, -0.030) | -0.0082 [-0.0201, +0.0037] | -0.0087 [-0.0182, +0.0008] |
| STUDY, M2 anx (omission main) | +0.0254 | +0.0211 [+0.0162, +0.0259] | +0.0256 [+0.0189, +0.0323] |
| OMIT_DO, M2 anx x bz | +0.03 | +0.0150 [+0.0088, +0.0211] | +0.0248 [+0.0190, +0.0307] |
| CURVE, M1 (anx^2 - 1) x bz | +0.0087 | -0.0019 [-0.0089, +0.0052] | +0.0100 [+0.0042, +0.0158] |

- **The null reads 0** on both channels and both seeds.
- **The answer channel is seen with its sign at a large plant, not at the study's size.** The read is much smaller than
  the term planted on each cell's logit (RATIO .23 and .38): rapid guesses and confusions replace the chance the term
  moves, and the logit read with ability from 39 items is not collapsible. With 60 classes per seed the interval is
  about ±0.010, against the planted term's read of about -0.003, so one simulated cohort cannot see a study-sized term.
  PISA reads its -0.0114 with about ±0.0046 over 18,000 schools.
- **The omission channel reads close to what is planted** (main 0.83 and 1.01 of +0.0254; x demand 0.50 and 0.83 of
  +0.03), with its sign, on both seeds.
- **The curve** is seen on one seed of two.
- **RATIO is poorly fixed** (BIG's own interval spans a ratio of about .11 to .47), so the calibrated plant's reads,
  inside the study's interval, are weak support.

## Formal screen (out/formal-screen.json) and the calls

F1 (centred), F2 (c2 = D / (2 (q75 - q25)); D +0.0235 [+0.0203, +0.0266] gives c2 +0.0087 [+0.0075, +0.0099] on the
trait's N(0, 1) scale), F3 (partition) and F4 (omission monotone) all hold, as called. Floor calls: right on NULL (.9),
OMISSION MAIN (.85), OMISSION X DEMAND (.85), RATIO below 1 (.9) and CAL (.7); wrong on ANSWER (.7, called recovered);
CURVE split (.5). Brier over the seven floor calls (CURVE scored .5 either way): 0.13.

## Suggested fitting ranges (for a fit on development seeds; nothing here is a band review)

Every range holds 0, the release (switch off). Constants are on the cell logit; the statistic is what a fit should
target, read on its own simulated sittings with enough classes.

| constant | study value (statistic scale) | suggested range for the constant | basis |
|---|---|---|---|
| `ANX_DC` | -0.0114 [-0.0159, -0.0068] | [-0.07, 0] | study interval over RATIO .23-.38, and 0 |
| `ANX_DC2` | +0.0087 [+0.0075, +0.0099] (F2) | [0, +0.045] | F2's interval over RATIO .23-.38, and 0 |
| `ANX_O` | +0.0254 [+0.0095, +0.0414] | [-0.007, +0.058] | the estimate ± twice the half-interval (read about 1:1) |
| `ANX_DO` | +0.0009 [-0.0074, +0.0093] | [-0.025, +0.027] | the interval over the omission read ratio (.5-.8), widened twice |
| `ANX_OMIT_P` | .047 (PISA 2022's omission rate) | .047 fixed with the switch on, or [.03, .07] | the test format's rate, not a learner term |

**Next:** a floor with more classes (or forms of more items) to see the answer channel at study size; tie the trait to
self-concept if a fit needs anxiety's correlation with self-efficacy (the trait is independent of every other state).
