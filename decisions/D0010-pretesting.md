# D0010 Pretesting, scaled for age

Recorded 23 Nov 2026 (adopted 22 Nov 2026). Decided by the maintainer (David).

**Decision.** `R56_POT = 0.11248` in the release base: a failed retrieval attempt multiplies the gain of the next study
of that component on the same day by 1 + `R56_POT`.

**Sources.** 0.317 is the mean gain of Richland, Kornell & Kao (2009), *Journal of Experimental Psychology: Applied*,
15(3), 243-257, Experiments 1-5 under equal time (range 0 to 0.429). It is scaled by 0.355, the ratio for children in
St. Hilaire, Chan & Ahn (2024)'s age moderator, because every simulated learner is under 12: 0.317 x 0.355 = 0.11248.
The moderator's authors call it not robust (the child interval crosses 0), and the age cut of 12 is a judgement (any
cut from 11 to 18 sorts the simulated learners the same way). A population over 12 needs the scaled form itself,
which `world.py` does not hold.

**Evidence.** On the release base and spent seeds 0-9, the scaled value moves B7 from g .126 to .152 and B8 from -.053
to -.017 (still passing); no target changes its verdict. The unscaled 0.317 makes B8 fail.
