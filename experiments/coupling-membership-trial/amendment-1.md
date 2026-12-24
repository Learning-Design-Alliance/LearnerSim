# Amendment 1 (2026-12-24): the matched arm gets a second lever

Written after the matching runs of section 4 (seeds 14 and 15, worlds stopped at day 135) and before any run on a
study seed (0-9). No statistic of section 6 has been read on any arm: the matching runs' files hold them, and only
their R and mean scores were opened.

## What the matching runs showed

R (the mean correlation among the four subjects' scores, `out/match-stage1.json`):

| world | R |
|---|---|
| COUPLED | .629 |
| COMMON, c = 0.5 | .586 |
| COMMON, c = 0.561 | .582 |
| COMMON, c = 1.0 | .588 |
| COMMON, c = 1.25 | .579 |
| COMMON, c = 1.5 | .546 |

Multiplying CEIL_B and CEIL_H does not raise R: it is flat below c = 1 and falls above it. The fitted line slopes down,
so section 4's rule walked to the lower clip, c = 0.5, and still missed by .043 (tolerance .01). Followed to the
letter, the "matched" arm would be a common cause made weaker and not matched. That is not the rival the study set
out to test (a common cause raised until the correlations match).

## What changes

- The ceilings' loadings stay at the base (c = 1). The common cause is raised through its other route in `world.py`:
  RATE_B, the loading of capacity b on the learning rate (`rate()`: every lesson and practice gain is multiplied by
  exp(RATE_B b + ...)). This is the registry's common-cause rival in its own words ("a learner factor (a learning rate
  or g) raises growth on every component").
- MATCHED becomes `ABL_GROWTH_COUP=1,ABL_ANCHOR=1,CEIL_B=0.25,CEIL_H=0.15,RATE_B=<.3 r>`. PLANT1 and PLANT4 are built
  on it as before. COMMON is unchanged.
- The rule for r, on the same seeds and the same R: R is read at r = 1.5, 2.0 and 3.0 (r = 1.0 is COMMON at c = 1,
  already run). r is where the straight line between the two grid points that bracket COUPLED's R meets it; if no
  grid point reaches COUPLED's R, the line through the two highest r is used. r is clipped to [1, 4] and rounded to 3
  places. A check run at that r must give |R - R_COUPLED| <= .01; if not, one secant step and a second check. If R
  does not rise with r between the two points used, r is the grid point whose R is nearest COUPLED's. If the last r
  still misses, the arm is run there and the README says the rival is not matched, with the gap.
- Everything else stands: statistics, seeds, floor, thresholds, verdict strings. The mean scores of the matched world
  are reported beside R, as before.

## What this does not fix

Only the mean correlation is matched, and only with one lever at a time. A rival that also matched mean level and
spread would need a search over several constants (`model/rival_coupling_cc.py` planned one and stopped before it).
For T this matters little: a common cause of any strength gives T = 0 by randomisation. For B it matters more.
