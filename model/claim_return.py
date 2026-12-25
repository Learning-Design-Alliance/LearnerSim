"""What a group of mastery claims promises for a later day. Off: nothing in LearnerSim calls it.

A mastery claim can be read in two ways. "Mastered as of today" is what E3's claim says (claim_reader.py), and this module
does not change it. "Expected on return after d days" is the share of learners who would show the skill if they came back
then. The claim's own state does not say that: evidence that fades makes E3 less sure, but hardly lowers its estimate. E3
fits a term for the days away (estimator.gap_offset) that its forecasts read and its claims do not. This module reads it.

    from claim_return import on_return
    r = on_return(curves, s, v, k, days, model.meta["gap"], claimed)
    r["expected"], r["claims"]          # the average over the claims, and how many there were

s and v are E3's state and variance on component k at the time of the return, with the evidence faded to then; days is the
time since the learner's last answer on that component; claimed says which rows were claims when practice stopped. curves
maps a component to its domain curve (claim_reader.Domain4PL).

THE NUMBER. For each claim, the expected domain score at s - h(days), over E3's Gaussian with variance v; then the average.
h is the fitted term, so it is 0 less than an hour after the last answer. It need not grow with the days away. It is
fitted to how far forecasts missed after each length of absence, and learners who come back the next day may be other
learners, or on other work, than those who come back a week later. So it can take more off after one day than after seven,
and the same claims then promise more for a week away than for a day. Look at estimator.gap_at over the days you ask about
before you show two of them side by side.

ONE NUMBER FOR A GROUP, NEVER FOR A CLAIM. An average can be right while its parts are not. The module gives no value for a
single claim, and refuses a group of fewer than LEAST claims. Do not show the average beside one learner as their chance.

LIMITS. Fit the term on your own learners (calibrate(gap_term="step+dose") or the fading read's calibration): it describes
who comes back, when and to what on one platform, and need not hold on another. Check the average against your own learners'
returns before you quote it. It says nothing of learners who never come back. It changes with time alone, with no new
answer: that is what it is for, and why it is kept apart from the claim. A group picked by how sure its claims
are, or by one length of absence, can be further off than all claims together. Check that group's own returns. LEAST is a choice, not a measured
number: when about 85% of returns are right, 500 of them still leave the share uncertain by about .03 either way (95%, from
chance alone, more if learners return several times), so with fewer you could not tell a good average from a poor one. An AI
model wrote this module; no person has checked it.

    python3 checks/test_claim_return.py
"""
from __future__ import annotations

import numpy as np

import estimator as ES

LEAST = 500
_X, _W = np.polynomial.hermite_e.hermegauss(41)
_W = _W / _W.sum()


def _expected(curves, s, v, k):
    out = np.empty(len(s))
    for c in np.unique(k):
        ix = np.flatnonzero(k == c)
        x = s[ix][:, None] + np.sqrt(v[ix])[:, None] * _X
        out[ix] = curves[int(c)].score(x.ravel()).reshape(x.shape) @ _W
    return out


def on_return(curves: dict, s, v, k, days, gap, claimed) -> dict:
    """The average expected domain score on return over the claimed rows, and their number."""
    if gap is None:
        raise ValueError("no time-away term: calibrate with gap_term='step+dose' on your own learners")
    s, v, days = (np.asarray(x, float) for x in (s, v, days))
    k, claimed = np.asarray(k), np.asarray(claimed)
    if claimed.dtype != bool:
        raise ValueError("claimed needs True or False a row")
    if s.ndim != 1 or not all(x.shape == s.shape for x in (v, k, days, claimed)):
        raise ValueError("s, v, k, days and claimed need one value a row")
    if not all(np.isfinite(x).all() for x in (s, v, days)) or (v < 0).any() or (days < 0).any():
        raise ValueError("a row has a state, variance or number of days that cannot be read")
    n = int(claimed.sum())
    if n < LEAST:
        raise ValueError(f"{n} claims: the average needs {LEAST} or more, and is not a number for one claim")
    h = ES.gap_offset(gap, days[claimed])
    return {"expected": float(_expected(curves, s[claimed] - h, v[claimed], k[claimed]).mean()), "claims": n}
