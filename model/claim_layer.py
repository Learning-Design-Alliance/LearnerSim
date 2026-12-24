"""A claim's chance of later success, fitted on a course's own later answers. Off: nothing in LearnerSim calls it.

E3's claim prints the expected domain score. What a course acts on is narrower: will this learner be right, on their own, on
a new item of this skill on a later day? This layer answers that from E3's print and a plain summary of the practice log. It
never changes a simulated learner, E3's posterior or whether a claim is issued.

A READ is one learner's last answer on one skill before a break of half a day or more. Its outcome is the first answer after
the break, right without help at the first try, kept only when that item is new to the learner. Everything in a read comes
from answers up to the break; `gap` is the length of the break (to print a claim, the number of days ahead you ask about).

    from claim_layer import FIELDS, ClaimLayer, skill_rate
    rate = skill_rate(skill, outcome, n_skills)       # from OTHER learners' reads: not those scored, nor those fitted on
    layer = ClaimLayer(reads, outcomes)               # reads: {field: array} with every name in FIELDS
    p = layer(new_reads)                              # the chance of a right answer on a new item after `gap` days

THE LAW. logit p = b0 + b . z, z the nine features below, standardised on the fitted reads, with a ridge penalty of 1 on
every weight but b0. g is the fitted reads' share right.
    logit(e3), claimed, ln(1 + n), ln(1 + gap), (last3 + g) / (min(n, 3) + 1), logit((right + 2 g) / (n + 2)),
    logit(skill), logit((all_right + 5 g) / (all_n + 5)), helped / n

LIMITS. Fit it on learners other than the ones it is used for, and check it on a third group before a claim quotes it. It
learns from learners who came back to the skill; it says nothing of those who never did. It needs MIN_READS reads. An AI
model (Claude Opus 5.6) wrote this module; no person has checked it.

    python3 checks/test_claim_layer.py
"""
from __future__ import annotations

import numpy as np

FIELDS = {
    "e3": "E3's expected domain score at the return, 0 to 1",
    "claimed": "whether E3 claims mastery when the day's work on the skill ends",
    "n": "answers on the skill so far (1 or more)",
    "right": "how many of those were right without help",
    "last3": "how many of the last three (or fewer) were right without help",
    "helped": "how many of the answers on the skill used help",
    "gap": "days until the later answer",
    "skill": "the skill's share right on later answers among other learners (skill_rate)",
    "all_n": "answers on every skill so far",
    "all_right": "how many of those were right without help",
}
MIN_READS = 100


def _logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def _expit(x):
    return 1 / (1 + np.exp(-np.clip(x, -35, 35)))


def skill_rate(skill, outcome, n_skills: int):
    """Each skill's share right on later answers, drawn toward the overall share by five answers' weight."""
    skill, y = np.asarray(skill), np.asarray(outcome, float)
    return (np.bincount(skill, y, n_skills) + 5 * y.mean()) / (np.bincount(skill, minlength=n_skills) + 5)


def features(reads: dict, g: float) -> np.ndarray:
    d = {k: np.asarray(reads[k], float) for k in FIELDS}
    bad = [k for k, v in d.items() if v.ndim != 1 or len(v) != len(d["n"]) or not np.isfinite(v).all()]
    if bad:
        raise ValueError(f"these fields need one finite number a read: {bad}")
    n = d["n"]
    if (n < 1).any() or (d["gap"] < 0).any() or (d["right"] > n).any() or (d["helped"] > n).any() or (d["last3"] > np.minimum(n, 3)).any() or (d["all_right"] > d["all_n"]).any():
        raise ValueError("a read has no answer, a negative break, or more right or helped answers than answers")
    return np.column_stack([_logit(d["e3"]), d["claimed"], np.log1p(n), np.log1p(d["gap"]), (d["last3"] + g) / (np.minimum(n, 3) + 1), _logit((d["right"] + 2 * g) / (n + 2)),
                            _logit(d["skill"]), _logit((d["all_right"] + 5 * g) / (d["all_n"] + 5)), d["helped"] / n])


class ClaimLayer:
    """Fitted by Newton's method; raises when it has not settled in `steps` steps."""

    def __init__(self, reads: dict, outcomes, steps: int = 50):
        y = np.asarray(outcomes, float)
        if len(y) < MIN_READS or not np.isin(y, (0, 1)).all() or y.min() == y.max():
            raise ValueError(f"the layer needs {MIN_READS} later answers or more, each 0 or 1, some of each")
        self.g = float(y.mean())
        X = features(reads, self.g)
        if len(X) != len(y):
            raise ValueError("one outcome a read")
        sd = X.std(0)
        self.mu, self.sd = X.mean(0), np.where(sd > 1e-9, sd, 1.0)
        Z, ridge = np.c_[np.ones(len(X)), (X - self.mu) / self.sd], np.r_[0.0, np.ones(X.shape[1])]
        self.b = np.zeros(Z.shape[1])
        for _ in range(steps):
            p = _expit(Z @ self.b)
            step = np.linalg.solve((Z * (p * (1 - p))[:, None]).T @ Z + np.diag(ridge + 1e-10), Z.T @ (y - p) - ridge * self.b)
            self.b += step * min(1.0, 4.0 / max(np.abs(step).max(), 1e-12))
            if np.abs(step).max() < 1e-7:
                return
        raise RuntimeError(f"the fit did not settle in {steps} steps")

    def __call__(self, reads: dict) -> np.ndarray:
        return _expit(self.b[0] + (features(reads, self.g) - self.mu) / self.sd @ self.b[1:])
