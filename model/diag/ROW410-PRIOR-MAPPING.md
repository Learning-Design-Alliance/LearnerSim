# Row 410: the prior-knowledge mapping for G_UNANCHORED, and its rival re-score (24 Nov 2026)

Development evidence on spent seeds (0-9; targets readout 0-3). A proposal, not an adoption: no default, pinned file or
patterns.py statistic changed. Script and pre-registration: `diag/row410_prior_mapping.py` (docstring; registered alone,
then Amendment 1 and Amendment 2, each committed alone before the result it affects was read). Source reading:
`diag/SOURCE-CHECKS.md`, "Row 410". Aggregates: `diag/out/row410/` (`report.json`, `report.md`, `floor.json`; the
registered run's failed floor is `floor-registered.json`, Amendment 1's first floor `floor-amendment1-first.json`).

## The mapping, from the source

Simonsmeier et al. (2022) measured prior knowledge as an objective score on a domain-specific knowledge test (p. 36,
inclusion criterion 1; prior knowledge defined p. 32) and gain as NG = (post - pre) / (scale maximum - pre) (p. 34;
pp. 38-39 for group designs), the test's own maximum; correlations corrected for unreliability only where a study
reported it (p. 39). Table S1: the same test before and after in 61 of the rNG studies, a different test in 19.

    ROW 410 MAPPING (FROM THE SOURCE): PRIOR = THE PRETEST SCORE ON THE TEST'S OWN FIXED SCALE (ABSOLUTE, ONE SCALE FOR
    EVERY LEARNER); GAIN = (POST - PRE) / (SCALE MAXIMUM - PRE), THE TEST'S MAXIMUM, NOT THE LEARNER'S LIMIT; NOT
    RESIDUAL, NOT RELATIVE TO THE LEARNER'S CEILING

So of row 26b's readings, theta / L (relative, the one inside the source's CI) is not the source's prior, and NG with
the learner's own L as maximum is not the source's gain. The mapped statistic is read on the model's own test of the
taught component: proportion correct before its curriculum lesson and at the end of its 45-day block, same form, NG with
maximum 1. Primary S_rel uses a well-measured score (the mean of 64 sittings of a 20-item form).

## Floor

- Registered run: **FLOOR FAIL (FL2)**. With 8 sittings (160 answers) the shared pretest error biased the reading: on
  synthetic plants shaped like the model's pretests, r_true +.30 / 0 / -.06 / -.30 read +.20 / -.05 / -.11 / -.32.
  Amendment 1 raised the sittings to 64; nothing else changed.
- Amendment 1 (and again under Amendment 2's fresh clone): **FLOOR PASS**. FL1 the capture is inert (10 of 10 digests
  equal row 26b's world readout); FL2 synthetic plants read +.287 / -.004 / -.064 / -.301 against r_true +.301 / +.003 /
  -.058 / -.298; FL3 in-world plants (latent NG +.30 / 0 / -.30) read +.018 / -.012 / -.049, ordered, each gap past
  3 SE, signs right; FL4 deranged control +.001; FL6 no learner at ceiling, smallest pretest SD .053; FL7 3 SE .013;
  FL8 a plant on the real targets wins (p 1.00).
- Finding, whatever follows: with a single 20-item sitting, a world with no relation reads rNG about **-.25** (synthetic
  null), near the source's lower bound. An observed-score rNG depends on the test's reliability, and the source corrects
  only where a study printed one.
- FL3's small in-world readings show that a planted latent relation at the lesson is diluted on the test scale by the
  end of the block (practice and forgetting over 45 days); the test scale, not the latent one, is what the source reads.

## Readings (S_rel, mapped)

| G_UNANCHORED | S_rel [I3] | S_obs (20 items) | latent, L max | latent, common max | latent, theta / L |
|---|---|---|---|---|---|
| 1/15 | +.397 [+.386, +.409] | +.226 | +.156 | +.343 | -.079 |
| 1/8 (current) | +.398 [+.385, +.411] | +.228 | +.176 | +.378 | -.081 |
| .25 | +.395 [+.383, +.408] | +.228 | +.205 | +.436 | -.096 |
| .5 | +.397 [+.387, +.407] | +.232 | +.276 | +.545 | -.114 |
| 1 | +.396 [+.384, +.408] | +.230 | +.326 | +.609 | -.131 |

    ROW 410 G_UNANCHORED (mapped, against Simonsmeier et al. 2022 rNG -.059): ABOVE AT 0.0666667, 0.125, 0.25, 0.5, 1;
    r NOT MONOTONE IN G_UNANCHORED

Under the source's mapping the model reads about +.40, far above the CI [-.150, .034] (z +9.7), and **G_UNANCHORED does
not move it** (largest shift -.002, SE .001). The latent readings reproduce row 408's to three decimals. Even the
single-sitting S_obs, which carries a null bias near -.25, reads +.23.

## Rival re-score (row 408's method and code)

    ROW 410 G_UNANCHORED: CURRENT 0.125 KEPT (p 0.534 [0.383, 0.686], P(top) 0.65); LEADING, NOT CLEAR; ADEQUATE
    (MISSES ON TARGETS IT DOES NOT MOVE: QRUN (-2.71), NOTICE (+2.60), SCHW (+3.21), SIMON (+9.69)); DRIVEN BY
    B6_reversal +0.09, B1 +0.07, SCHW -0.04; RIVALS: 0.0666667 p 0.466 [0.314, 0.617]; INADMISSIBLE: 0.25 (A3 (G1R_map)),
    0.5 (A3 (G1R_map)), 1 (A3 (G1R_map)); MOVES: HALFORD, B1, B5, B6_reversal, SA1

    ROW 410: NO G_UNANCHORED LEVEL REACHES SIMONSMEIER UNDER THE MAPPING; THE GAP IS ANOTHER COMPONENT'S (A MODEL CHANGE,
    PROPOSED NOT MADE)

Sensitivities (beside): S_obs or a different-form posttest as SIMON, the primary-education stratum (.091 [-.043, .221]),
SIMON alone, or without SIMON: the top is 1/8 or 1/15, each p about .50-.54. Between 1/15 and 1/8 nothing separates.

Caveats: A3 is read on four targets-readout seeds, the guard that a later check with 31 seeds found too noisy for
G1R_map; so .25-1 being inadmissible is not settled, though they lose nothing on the score that matters here (SIMON is
flat in G_UNANCHORED). No advice was read. The posttest sits at the end of the component's block; a test right after the
lesson was not read (its observable belongs to a held-out target).

## Proposal (not made)

G_UNANCHORED is not the lever for this target: under the source's mapping the prior-gain correlation is about +.40 at
every level. The positive correlation comes from what the test sees after a block of practice: the gain rate rising with
prior level (row 26b's inference; the queued prior-gain correlation item, learning rate first) is the candidate, to be
tested against rivals there. The mapping itself would also need the main session's patterns.py readout if this target
is to be scored routinely.
