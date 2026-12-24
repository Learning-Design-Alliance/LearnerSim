"""Notice a state estimator that reads one set of questions with the difficulties of another.

E3 learns how hard each question is from one group of learners (estimator.calibrate), then reads other learners with those
numbers. The numbers are matched by the question's index. Every simulated world draws its own questions, so question 5 in
one world is a different question, with a different difficulty, in another. Reading across worlds raises no error: the
estimates are only worse.

The check needs only what the reader already has. For each question it compares the share of answers E3 expected to be
right, before seeing each one, with the share that were. With the right difficulties the two agree question by question,
whatever the learners' level, because E3's estimate of a learner follows the learner's answers. With another set's
difficulties E3 expects too much on some questions and too little on others. item_gap is the spread of those differences
over questions, less the part that chance alone explains. A difference common to every question (learners stronger or
weaker than the first group) does not count.

To avoid the mistake, fit and read within one world: fit on some of its learners and read the rest.

run_filter runs the check on the answers given without help. item_check "warn" (the default) gives a Python warning,
"refuse" raises ItemBankMismatch, and "off" does nothing. No estimate changes under any of them.

MAX_GAP, .08, is a working limit, not a statistical test. It leaves room for questions taught between fitting and reading.
A caller whose groups had the same teaching can pass a tighter one to check. With fewer than MIN_ITEMS questions of MIN_N
answers each there is too little to tell, and the check says nothing. It cannot see two sets of questions that are about
equally hard, or a wrong discrimination alone. A small record can raise a false warning: difficulties fitted on some
tens of learners are themselves rough. Look at more answers before trusting a warning near the limit.
"""
from __future__ import annotations

import warnings

import numpy as np

MIN_N, MIN_ITEMS = 50, 3
MAX_GAP = 0.08
MODES = ("warn", "refuse", "off")


class ItemBankMismatch(ValueError):
    """The model's difficulties are not those of the questions it is reading."""


class ItemBankWarning(UserWarning):
    """The same, as a warning."""


def item_gap(item, y, P):
    """The spread (SD) over questions of observed minus expected share right, less sampling noise; None with too few
    questions to tell. item: the question of each answer; y: right (1) or wrong (0); P: the chance expected before it."""
    item, y, P = np.asarray(item), np.asarray(y, float), np.asarray(P, float)
    _, ix, n = np.unique(item, return_inverse=True, return_counts=True)
    ok = n >= MIN_N
    if ok.sum() < MIN_ITEMS:
        return None
    r = (np.bincount(ix, y - P) / n)[ok]
    noise = (np.bincount(ix, P * (1 - P)) / n ** 2)[ok]
    return float(np.sqrt(max(np.var(r, ddof=1) - noise.mean(), 0.0)))


def check(item, y, P, mode="warn", max_gap=MAX_GAP):
    """item_gap of these answers, after warning or raising (mode) when it is over max_gap."""
    if mode not in MODES:
        raise ValueError(f"item_check {mode!r}: one of {', '.join(MODES)}")
    if mode == "off":
        return None
    g = item_gap(item, y, P)
    if g is not None and g > max_gap:
        msg = (f"the expected share right is off by {g:.3f} from question to question (limit {max_gap}), as it is when "
               "the difficulties were fitted on another set of questions. Every simulated world draws its own: fit on "
               "some of a world's learners and read the rest (model/e3_item_bank.py)")
        if mode == "refuse":
            raise ItemBankMismatch(msg)
        warnings.warn(msg, ItemBankWarning, stacklevel=4)
    return g
