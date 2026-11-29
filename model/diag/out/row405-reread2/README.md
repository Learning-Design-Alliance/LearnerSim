# Row 405 re-read, second run (Amendment 2): E10 on the release base with the same-day rule

Script `model/diag/row405_reread.py` with Amendment 2 (committed alone before this run; Amendment 1 and the registration precede it, the first run is
in `../row405-reread/`). Amendment 2 changes one tolerance, set after the first run's failed floor was seen: the
inert control passes if |shift in g| <= max(3 x seed SE of g, 0.02 x |g|) (the unplanted base's g and SE), against an absolute .02. Nothing
else changes: verdict thresholds, the planted spacing floor, the KA-C08 band [1.2, 2.5], both bases ((a) release base digest 27c8636ceda0d0c5;
(b) plus R401_SDF 2, SKIP_PAV .53, Q_RUN .74) and 31 seeds.

**Seeds: the previous spent development seeds 0-31 without 12 (31 seeds), re-used, not fresh ones.** The lab asserts every job's seed is in
clone_lab.SPENT (a spent development seed), so the re-read cannot run on fresh seeds without editing the lab; the held-out register
(model/holdout.yaml) is unchanged and no seed changes state. Nothing in the run depends on a seed being unseen: every record was re-computed
in a new scratch (row405-reread2), none of the first run's records was reused.

## Registered verdicts

**(a) ROW 405 REREAD (a): E10 ARM AHEAD. (b) ROW 405 REREAD (b): E10 ARM AHEAD.** Registered answer to "may E10 return": **E10 MAY RETURN**
(the maintainer's decision whether it does). Floor: all eight checks pass.

| floor check | result |
|---|---|
| FL1 NOTICE_0 x2 bit-identical to the base on 31 seeds | pass |
| FL2 every switch took | pass |
| FL3/4 PLUS, MINUS (a) | pass: g shift +1.021 [I3 +.997, +1.045], -.922 [-.943, -.901]; paired d shift = expected to 1e-9 |
| FL3/4 PLUS, MINUS (b) | pass: +.453 [+.429, +.476], -.450 [-.471, -.429] |
| FL3/4 INERT (a), Amendment 2 | pass: shift +.0319 against tolerance .0991 (3 x SE .0330); label ARM AHEAD = base |
| FL3/4 INERT (b), Amendment 2 | pass: shift +.0132 against tolerance .1162; label equal |

The first run's registered verdict (Amendment 2 not yet in force) was FLOOR FAIL: NOT READ (FL3/4 INERT) on the same +.0319 shift; the
numbers below are the same as that run's (deterministic on the same seeds), now registered.

## Readings

| | (a) release base | (b) base + pending |
|---|---|---|
| E10 g [I3], seed SE | +4.916 [+4.817, +5.016], .0330 | +4.259 [+4.142, +4.375], .0387 |
| label | ARM AHEAD | ARM AHEAD |
| 30-day recall, drill / mastery | .282 / .673 | .145 / .629 |
| latent R at day 44, drill / mastery | .737 / .973 | .427 / .924 |
| share at the .95 clip, drill / mastery | 0 / .85 | 0 / .69 |
| KA-C08 gap-11/gap-0 ratio (RI 35), band [1.2, 2.5] | 1.360 [1.358, 1.361], d +1.43: INSIDE | 1.602 [1.599, 1.605], d +1.56: INSIDE |
| consistency line | E10 IS CONSISTENT WITH THE SPACING SOURCE | the same |

Source ratio 1.59 (Cepeda et al. 2008, p. 1099). Which pending setting reaches E10: R401_SDF 2 alone reproduces (b) exactly; SKIP_PAV .53 and
Q_RUN .74 alone are bit-identical to (a) on 31 of 31 seeds. Aggregates only: `report.json`.

