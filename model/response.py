"""
How an item's format turns the chance of producing the answer into the chance of an observed correct
answer. Every path that scores an answer (practice in `attempt`, tests in `test_score`, single answers in
`answer_short` and `answer_kind`) calls these; checks.py fails if a format formula appears in world.py or
patterns.py again. Written once because it was written four times and one copy gave constructed response
the multiple-choice guessing floor (PREREGISTRATION, "Bug fix: the guessing floor").

Multiple choice: a learner who cannot produce the answer may recognise it (familiarity, weakened by a
plausible lure) and otherwise guesses evenly over the options, so chance is keyed/options (`keyed`: how many
options score right). A wrong multiple-choice answer lands on a lure option with chance `lure_pick`.
Constructed response has neither recognition nor guessing. The defaults (four options, one keyed, one lure)
are the model's practice items; a harness that reads its source's instrument passes an `Instrument`
(PREREGISTRATION, "Instrument per harness (2c)").
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

CHANCE_MC = 0.25  # one of four options
# Lower asymptote on multiple choice by (options, keyed), in place of keyed/options: empty by default; world.build sets
# {(4, 1): OBS_C_MC} under OBS_2PL (TIMSS 2019 G4 3PL median c). Only `observed` reads it: a disengaged guess
# (`floor`) stays a uniform pick, and harness corrections that call `chance` keep their source's formula.
GUESS: dict = {}


@dataclass(frozen=True)
class Instrument:
    """How a harness's items are answered: format, options, options scored right, lure options among the rest."""
    mc: bool
    options: int = 4
    keyed: int = 1
    lures: int = 1


CR, MC4, MC5 = Instrument(False), Instrument(True), Instrument(True, 5)
# The FCI force-motion cluster, Q5, 9, 18, 22, 28: options mapped to models, expert (keyed) / naive (lures) / null
# = 1/3/1, 2/2/1, 1/2/2, 2/3/0, 1/3/1 (Bao & Redish 2006, Table 1). A blind guess lands .28 / .52 / .20.
FCI_FM = (Instrument(True, 5, 1, 3), Instrument(True, 5, 2, 2), Instrument(True, 5, 1, 2),
          Instrument(True, 5, 2, 3), Instrument(True, 5, 1, 3))


def chance(options=4, keyed=1):
    return keyed / options


def observed(q, mc, *recognition, options=4, keyed=1):
    """P(correct) given q = P(producing the answer). On multiple choice, when production fails the answer is
    recognised with chance equal to the product of `recognition` (e.g. FAM_REC, familiarity, 1 - lure), and
    otherwise guessed (chance keyed/options). The factors multiply in the order given, left to right, after (1 - q)."""
    c = GUESS.get((options, keyed), chance(options, keyed)) if GUESS else chance(options, keyed)
    rec = 0.0
    if recognition:
        rec = 1 - q
        for f in recognition:
            rec = rec * f
    return np.where(mc, c + (1 - c) * (q + rec), q)


def floor(mc, options=4, keyed=1):
    """P(correct) when no knowledge is used (a disengaged guess, a confused component): chance on multiple
    choice, none on constructed response."""
    return np.where(mc, chance(options, keyed), 0.0)


def lure_pick(frac, options=4, keyed=1, lures=1):
    """P(a wrong multiple-choice answer is a lure option), frac = level relative to the limit in [0, 1]: a
    uniform pick among the unkeyed options at frac 0, a lure for certain at frac 1 (elimination, USE_ELIM).
    Recognition targets the keyed answer only, so `1 - lure[item]` stays one scalar per item whatever `lures` is."""
    n = options - keyed
    return lures / n + (n - lures) / n * frac
