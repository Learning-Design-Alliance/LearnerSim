# Row 405: E10 diagnosis (22 Nov 2026)

Development evidence on spent seeds. Script `diag/row405_e10_diagnosis.py`, pre-registered an earlier commit;
Amendment 1 (FL3b at float32 tolerance). Base `release_base.REL`, asserted in every job. 31 seeds, N 400.
Full numbers: `report.json`.

**Registered verdict:** ROW 405: FLOOR FAIL: NOT READ (FL3b): the 1e-9 bound sat below float32 storage (world.stab);
only the SD+SH cells missed it, by 1.2e-7. The report's other lines were printed and seen before the amendment.
**Amended verdict:** ROW 405: E10 GAP IS AN ENGINE ARTEFACT (storage per session: same-day repeats grow memory as
inter-day reviews do). Also qualifying, beside: E10 GAP REFLECTS EXPOSURE, NOT SPACING.

## Floor (amended: all pass)
FL1 REL reproduces row 403 A1's E10 records (digest, d, g, SDs) on 31/31 seeds. FL2 NOTICE_0 x2 bit-identical.
FL3 switches took. FL4 plant +.30 logit on spaced facts: ARM AHEAD g +.651, d shift +.0562 = expected; -.30:
REFERENCE AHEAD g -.687. FL5 the same +.30 on every fact of both arms: g shift +.0009, label unchanged. FL6 Shapley sum
identity 0 error.

## Question 1: which path (g, I3 = g +- 3 SE; REL g -.0136 [-.0144, -.0128], NO MATERIAL DIFFERENCE)
| path | one at a time | leave one out | Shapley share of REL -> ALL (g; d) |
|---|---|---|---|
| SD same-day storage in FSRS-6's form | +5.457 [+5.352, +5.563] ARM AHEAD | +.145 [+.128, +.163] ARM AHEAD | +4.228 (SE .026); d +.340 |
| FG FACT_G_STAB 15 -> 3 | -.178 [-.194, -.163] REFERENCE AHEAD | +4.170 ARM AHEAD | -1.111 (.011); d -.141 |
| SH FACT_FIX_SHOWN 1 -> 0 | -.248 [-.256, -.241] REFERENCE AHEAD | +3.441 ARM AHEAD | -1.237 (.010); d -.049 |
| QC QUIT_CURVE 2 -> 0 | -.0136, bit-identical 31/31 | +1.674 ARM AHEAD | 0 |
| CL ceiling .95 -> .999 at the delayed tests | -1.421 [-1.447, -1.394] REFERENCE AHEAD | +1.673 ARM AHEAD | -.193 (.004); d +.007 |
ALL switched: +1.674 [+1.643, +1.705] ARM AHEAD.

Exposure on REL: drill 1 session, 15.0 attempts a fact, 20/20 facts, 1 day a fact; mastery 5 sessions, 8.63 attempts
a fact (about 1.7 rounds a session), 20/20, 5 days a fact. The quitting curve does not reach the fact engine (no
quitting in run_facts), so it changes neither arm's exposure. Exposure-equated (drill at 9 attempts): g +.090
[+.087, +.093] ARM AHEAD.

## Question 2: is the drill credited with growth only spaced sessions earn? YES
On REL all of the drill's credited growth comes from same-day repeats: 6.15 log units a fact (S 6.75 -> median 3,555
days) where FSRS-6's same-day rule credits 0.00. The mastery arm gets 2.67 from each day's first retrieval and 2.25
from same-day repeats (46%).

## Question 3: retention against the source
E10 arms' mean recall at day 44 (drill / mastery, ratio): REL .684 / .683 (1.00), both at the ceiling (latent R .992 /
.987; 96% / 94% of facts at R >= .95); CL .973 / .945 (.97); SD .200 / .658 (3.29); SPLIT40 (SD + FACT_G_STAB 40)
.200 / .675 (3.38); FG .562 / .556 (.99).
KA-C08 (Cepeda et al. 2008's design on the fact engine), recall ratio gap 11 / gap 0 at RI 35, band [1.2, 2.5]
(source 1.59, d .6, p. 1099; 2006 Table 1, 8-30 days: 1.90, p. 359): REL 1.055, d +.49, BELOW THE BAND, RIGHT SIGN;
SD 1.672, d +1.66, INSIDE; SPLIT5 1.340, SPLIT40 1.845, SPLIT65 1.856 INSIDE; FG 1.112 BELOW; SH .992 NO SPACING
EFFECT; ALL 1.093 BELOW. Under SD the engine shows the source's inverted U at RI 35 (gap 0 .229, 1 .363, 11 .383, 21
.353) and RI 7 gap 1 / gap 0 1.23 (source +10%).

## Beside
SDSHORT +5.74, SDFEW +3.57 ARM AHEAD: with same-day storage in FSRS-6's form the schedule no longer turns E10 over.

## Proposed (not applied)
The fix belongs to row 401's refit: a same-day rule in FSRS-6's form for the fact engine (and the skill path),
then E10, the schedule cells and FACT_G_STAB's fit re-read. Compute: 1,333 local jobs, 4 workers, nice 10, 5 min 40 s.
