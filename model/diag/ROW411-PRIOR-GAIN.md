# Row 411: which component makes learners who start ahead gain more on a fixed scale (24 Nov 2026)

Development evidence on 20 spent seeds (0-11, 13-20). No committed constant changed: each switch was set per job on a
frozen clone of the release base. Script and registration: `diag/row411_prior_gain.py` (docstring; committed alone
before any run; no amendment). Source reading: `diag/SOURCE-CHECKS.md`, "Row 411" (SM3). Aggregates: `diag/out/row411/`
(`report.json`, `report.md`).

The instrument is row 414's, unchanged: configuration P (studies of 20 learners, same test, reliability .80, NG against
the test maximum, uncorrected, random effects on Fisher z) as the primary reading, the error-free test score T_EF beside.

## The candidates (pre-registered, world.py at row 414's result commit)

| | component | location | switch |
|---|---|---|---|
| K1 RATEB0 | the learning rate's b loading (b also loads the limit through k_tilde) | `rate()` ll. 2266-2273; RATE_B l. 667; used ll. 2292, 2892 | RATE_B 0 |
| K2 RATEV0 | the learning rate's value loading | l. 2270; RATE_V l. 667 | RATE_V 0 |
| K3 RATECOM | all rate heterogeneity | l. 2271; RATE_COMMON l. 772 | RATE_COMMON 1 |
| K4 CURRIC | the lesson's gain toward the learner's own L, scaled by prep = L / mean L | `lessons()` ll. 2286-2292; `_lesson_targeted` ll. 2314-2321 | CURRIC_LESSON 1 (not clean: also the mean rate and the mean L as target) |
| K5 RINT0 | intrinsic growth proportional to the level | l. 3159; R_INTRINSIC l. 374 | R_INTRINSIC 0 |
| K6 NOGROW | the limit's growth coupling, L = k_tilde + theta M' | `limit()` l. 1308 | ABL_GROWTH_COUP 1 |
| K7 NOANCH | the lesson's anchoring (encoding from coupled knowledge) | `anchor_strength` l. 2347 | ABL_ANCHOR 1 |
| K8 NOLOAD | working-memory overload's cost on practice gain; capacity 3 + .8 b | l. 2892; `capacity()` l. 1311; GAMMA_L l. 381 | GAMMA_L 0 |
| K9 NOQUIT | the practice dose: quitting a sitting after a failure | `quit_chance` ll. 3710-3727, applied l. 3132; Q0 l. 749 | Q0 -30 |
| K10 START | the starting level drawn from the same k_tilde as L: theta0 = START_SCALE k_tilde exp(START_H h) | `build()` ll. 1337, 1344-1345 | none (proposal P1) |
| K11 PREP | prep alone, own rate and own headroom kept | l. 2292, l. 2321 | none (proposal P2) |

Not active on the release base: XFER, MEM_SAV, SLOPE_HET, CHUNK_1104. Considered and not a candidate: forgetting's
floor at theta0 (l. 2178) and G9's cap at L (l. 4087), which tie the floor, not the gain rate; extra assigned practice
below 55% accuracy (l. 3068), which works the other way.

## Floor: every cell passes

FS0: the REL cell's final-world digests equal row 414's on all 20 seeds, so REL reproduces row 414's +.334 exactly.
In every cell: synthetic plants (+.30, 0, -.059, -.30) recovered within .004 error-free (FS1) and within .003 of the
all-learner observed value (FS2); ordered with each gap past 3 SE (FS3); the family-matched deranged control -.005 to
-.020 (FS4; RINT0 sits at the .02 edge, -.020; the size a within-study derangement gives, about -r/19); every switch
changes every seed's world (FS5); no learner at ceiling, smallest pretest SD .051 (FS6); reliability .801-.805 (FS7);
3 SE of P .007-.013 and of the paired shift .004-.012 (FS8); took carries REL, G_UNANCHORED 1/8 and the cell's switch
with every other candidate at its default (FS9). The synthetic null reads -.135 to -.155 on these shapes (row 414's
measurement bias).

## Readings (P, primary; paired shift from REL; I3 = mean +- 3 SE)

| cell | rNG P [I3] | shift [I3] | against [-.150, .034] | T_EF | shift of T_EF |
|---|---|---|---|---|---|
| REL | +.334 [+.326, +.342] | | ABOVE | +.455 | |
| K1 RATEB0 | +.240 [+.231, +.249] | **-.094** [-.101, -.088] | ABOVE | +.355 | -.100 |
| K2 RATEV0 | +.313 [+.304, +.322] | -.021 [-.025, -.017] | ABOVE | +.433 | -.022 |
| K3 RATECOM | +.235 [+.226, +.243] | **-.100** [-.106, -.093] | ABOVE | +.364 | -.091 |
| K4 CURRIC | +.266 [+.260, +.273] | -.068 [-.074, -.062] | ABOVE | +.382 | -.073 |
| K5 RINT0 | +.337 [+.330, +.345] | +.003 [-.002, +.008] | ABOVE | +.448 | -.007 |
| K6 NOGROW | +.318 [+.309, +.326] | -.017 [-.021, -.012] | ABOVE | +.428 | -.027 |
| K7 NOANCH | +.334 [+.326, +.342] | +.000 [-.004, +.004] | ABOVE | +.454 | -.001 |
| K8 NOLOAD | +.288 [+.279, +.296] | -.047 [-.051, -.042] | ABOVE | +.402 | -.053 |
| K9 NOQUIT | +.338 [+.331, +.346] | +.004 [+.000, +.008] | ABOVE | +.454 | -.000 |
| ALL K1-K9 (beside) | +.043 [+.030, +.056] | -.292 [-.304, -.280] | **FITS** | +.120 | -.335 |

    ROW 411: NO SINGLE SWITCHABLE CANDIDATE BRINGS rNG INTO SIMONSMEIER'S CI; LARGEST DOWNWARD SHIFT RATECOM -0.100;
    ALL K1-K9 TOGETHER +0.043 (FITS)

Per-cell lines are in `out/row411/report.md`. Directions were read signed: every shift that separates from zero is
down, except NOQUIT (+.004, I3 lower bound +.000, not a meaningful move).

- **The learning rate tied to prior is the largest single component** (K1 -.094; all rate heterogeneity K3 -.100), but
  it removes under a third of the gap (the CI's upper bound is .30 below REL).
- Then the lesson toward the learner's own limit (K4 -.068; not clean) and overload against a b-scaled capacity
  (K8 -.047). Value in the rate (K2) and the limit's growth coupling (K6) are small; intrinsic growth (K5), anchoring
  (K7) and quitting (K9) do nothing.
- **Together, K1-K9 reach the source** (+.043, I3 overlapping the CI's upper bound .034). Their shifts are close to
  additive (K3 + K4 + K6 + K8 = -.232; ALL -.292). On the error-free scale ALL reads +.120, against row 414's estimate
  of the source net of measurement, +.061 [-.030, +.154]: inside.
- **The relation runs through L.** r(theta0, L) is +.91 to +.93 in every cell (D2), and partialling log L leaves +.03
  at REL (D1). So most of rNG on a fixed scale comes from learners with a higher limit both starting higher and gaining
  more. Under ALL the partial rises to +.43 while T_EF falls to +.12: with the rate and lesson ties removed, the
  remaining L-linked gain runs the other way and what is left is the prior's own (h-linked) part. K10, the shared draw
  of start and limit, is the root; it has no switch.

SM3's group-design form (beside): +.724 at REL, +.202 under ALL; d-based r from a median split runs far above the
individual r, as the source's group-design and correlational strata do not (Table S1: -.036 and -.051), so this form
is reported and not used.

## Rival test and side effects

Not run. The registered stage B runs only when a single candidate fits, and none does. ALL is a combination registered
as a beside reading that decides nothing; its side effects on the targets readout were not read. Reading them would need
a new clone (this one lacks row 408's SA1 files) and an amendment; it is proposal 3.

## Proposals (not made; model changes are David's decisions)

1. **P1 START_RHO (K10), the switch the main session would build.** In `build()`, after l. 1344:
   theta0 = START_SCALE exp(START_RHO log k_tilde + sqrt(1 - START_RHO^2) u) exp(START_H h), u an independent draw with
   log k_tilde's per-component mean and SD, on its own stream [seed, 4111]; START_RHO 1 is the code as it stands
   (byte-identical, no draw), 0 a starting level independent of the limit with the same marginal. It would test
   whether the root alone closes the gap.
2. **P2 LESSON_PREP (K11).** In `lessons()` l. 2292 and `_lesson_targeted` l. 2321, prep -> prep ** LESSON_PREP (1 as
   it stands, 0 no L scaling with the own rate and own headroom kept), so K4 can be read clean.
3. **If David wants the combination considered,** read its side effects with row 408's readouts and targets on a new
   clone (stage B's code, as an amendment), and run K1/K3, K4 and K8 as rivals scored on one base and seeds (David's rival rule) once P1 and P2
   exist, since several partial components share the gap.

## Priors against outcomes

Verdict NO SINGLE CANDIDATE: prior P .70, held. Shifts against prior bands: K1 -.094 (prior -.08 [-.15, -.02]), K2
-.021 (-.01 [-.03, +.01]), K3 -.100 (-.05 [-.15, +.03]), K4 -.068 (-.20 [-.40, -.05]; smaller than expected), K5 +.003
(-.01 [-.03, 0]; just outside, above), K6 -.017 (-.05 [-.15, +.02]), K7 .000 (0), K8 -.047 (-.04 [-.10, 0]), K9 +.004
(-.02 [-.06, +.01]), ALL -.292 (-.30 [-.50, -.10]). D2 above .9 held; D1 near 0 at REL held.

## Caveats

Development evidence on spent seeds. Row 414's instrument: the model's test of one component stands for the source's
tests; reliability .80 justified from the source, not printed in it. One switch at a time on the release base; CURRIC
bundles three changes. A switch removes a component; it proposes no value.
