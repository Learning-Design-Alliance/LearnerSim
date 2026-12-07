# D0054 N1_low_mean: the low-C game shares averaged over more games

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, from the search's investigation of the
statistics no emulator could fit; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys
beside N1_low, which is unchanged.

**Why.** N1_low asks whether a committed minority at or below 20% leaves a class convention standing (Centola et al.
2018). It is the largest of three single games' final shares (C .10, .15, .20), one game each, so it is a maximum of
noisy draws: over the search's spent seeds about half of its variance (.51) was the seed's, and its emulator could not
separate the constants' effect from that noise.

**What changes.** `patterns.n1_tipping` also returns (`n1_low_mean`):
- `N1_low_mean`: the mean of the low-C final shares over the three original games and N1_REPS = 8 further games per C,
  each on its own stream `[5403, C x 100, rep]` (27 games);
- `N1_low_mean_1game`: the mean over the three original games alone (the definition's change without the replication);
- `N1_low_games`: the number of games averaged.

`world.practice_game` reads the world and writes nothing, so the further games move no other key; the original games
keep their stream. The further games add about 2.4 seconds a run at N 1500.

**Rival, not adopted: more learners in one game.** A game over a larger population would need learners the world does
not have; further games over the same learners average the game's own noise, which is the part a maximum inflates.

**What does not change.** N1_low and N1_high keep their definitions, target entries and bands. No band, target, fast
target or plant is edited; the band restated on the mean (with N1_low's off-age widening kept) comes with its own band
review, written by a reader who has seen no simulated value of these keys. The fast tier's reference gains the three
keys and changes none.

**Test.** `checks/test_n1_low_mean.py`, 7 of 7 on a built world (N 500, 30 days): the keys' definitions against
recomputed games, the readout leaving every world array and the main stream unchanged, N1_low unchanged, and over 24
independent repetitions of the readout on the same world the game-to-game variance of N1_low_mean under a third of
N1_low's. Every existing key bit-identical on a second spent seed (seed 3, N 500).
