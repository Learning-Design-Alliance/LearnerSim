"""
v7l: item memory after review K7, and the fact paradigms it is tested on (PREREGISTRATION.md, v7l).

The rules replace v7k's floor; the paradigms are the lab designs they come from (Rowland 2014; Smith &
Karpicke 2014; Kornell, Hays & Bjork 2009; Cepeda et al. 2008), run on facts with differences between
learners (each learner's facts easier by their standardised level, 1 logit per SD). They use world.py's
item-memory constants; until the consolidation pass ends they live here, not in world.py.

    python3 facts.py --seed 0
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

import world as W

PI_FB = 0.35       # boost to a study that follows a failed attempt, for related material (K7)
LURE = 0.7         # multiple-choice lures are plausible: familiarity helps against 30% of them
N_FACTS = 20
FLOOR = True       # v7m (never binds; kept for the record)
RET0 = 0.5         # v7n
U_SD, U_TAU = 0.0, 1.0  # v7p: per-item accessibility that drifts (Estes); 0 leaves v7n unchanged
S_RET = 1.0             # v7p5: scale of the fresh noise in each attempt; the rest is u
REENCODE = False        # v7p3: a study, or the answer after a failure, re-encodes: u <- max(u, fresh draw)


def grow(S, p):
    """v7n: a base benefit of retrieving (RET0) beside the effort term."""
    return 1 + W.G_STAB * np.maximum(S, 1e-6) ** -W.S_EXP * (RET0 + np.exp(W.R_EFF * (1 - p)) - 1)


def after_success(S, p_rec):
    """v7m: never less than a study would give (an easy success is not worse than restudy)."""
    succ = np.where(S > 0, S * grow(S, p_rec), W.S0)
    return np.maximum(succ, after_study(S, p_rec)) if FLOOR else succ


def after_study(S, p_rec, boost=1.0):
    return np.where(S > 0, S * (1 + W.STUDY_FRAC * (grow(S, p_rec) - 1) * boost), W.STUDY_FRAC * W.S0 * boost)


def after_failure(S, p_rec, feedback, rho):
    halved = S * W.FAIL_FRAC
    if not feedback:
        return halved
    boosted = after_study(halved, p_rec, 1 + PI_FB * rho)
    return np.minimum(boosted, after_success(S, p_rec))


class Facts:
    """n learners x N_FACTS facts, with stability S, last review and last exposure (days)."""

    def __init__(self, n, ability, diff_mean, rng):
        self.rng = rng
        self.diff = rng.normal(diff_mean, 0.7, size=N_FACTS)[None, :] - ability[:, None]
        self.S = np.zeros((n, N_FACTS))
        self.rev = np.zeros((n, N_FACTS))
        self.seen = np.full((n, N_FACTS), -1e9)
        self.u = rng.normal(0, U_SD, size=(n, N_FACTS)) if U_SD > 0 else np.zeros((n, N_FACTS))
        self.u_t = 0.0

    def drift(self, t):
        """Move the accessibility state to time t; it never runs backwards."""
        if U_SD > 0 and t > self.u_t:
            rho = np.exp(-(t - self.u_t) / U_TAU)
            self.u = rho * self.u + np.sqrt(1 - rho ** 2) * self.rng.normal(0, U_SD, size=self.u.shape)
            self.u_t = t

    def reencode(self, m):
        if REENCODE and U_SD > 0:
            self.u = np.where(m, np.maximum(self.u, self.rng.normal(0, U_SD, size=self.u.shape)), self.u)

    def state(self, t, fast=True):
        """The item's logit without the accessibility state."""
        self.drift(t)
        R = np.where(self.S > 0, np.clip(W.retrievability(self.S, t - self.rev), 0.02, 0.95), 0.02)
        boost = W.MEM_FAST * np.exp(-(t - self.seen) / W.MEM_FAST_DAYS) if fast else 0.0
        return np.log(R / (1 - R)) + boost - self.diff

    def p_recall(self, t, fast=True):
        return 1 / (1 + np.exp(-(self.state(t, fast) + self.u) / S_RET))

    def mask(self, who):
        """Learners (n,) or learner-item pairs (n, N_FACTS) as an (n, N_FACTS) mask."""
        return who if who.ndim == 2 else who[:, None] & np.ones(self.S.shape, bool)

    def study(self, t, who, boost=1.0):
        p = self.p_recall(t)
        m = self.mask(who)
        self.reencode(m)
        self.u_study = np.where(m, self.u, getattr(self, "u_study", self.u))
        self.S[m] = after_study(self.S, p, boost)[m]
        self.rev[m], self.seen[m] = t, t

    def retrieve(self, t, who, fmt="cr", feedback=True, rho=1.0):
        """One retrieval attempt per fact for learners in `who` (bool mask over learners). Returns success."""
        p = self.p_recall(t)
        if fmt == "mc":
            fam = W.FAM_REC * (1 - LURE)
            p_ans = 0.25 + 0.75 * (p + (1 - p) * fam)
            ok = self.rng.random(p.shape) < p_ans
            recalled = ok & (self.rng.random(p.shape) < p / np.maximum(p_ans, 1e-9))
        else:
            ok = self.rng.random(p.shape) < p
            recalled = ok
        self.recalled = recalled
        new = np.where(recalled, after_success(self.S, p),
                       np.where(ok, after_study(self.S, p), after_failure(self.S, p, feedback, rho)))
        m = self.mask(who)
        if feedback:
            self.reencode(m & ~recalled)
        self.S = np.where(m, new, self.S)
        self.rev = np.where(m, t, self.rev)
        if feedback or fmt == "mc":
            self.seen = np.where(m, t, self.seen)
        else:
            self.seen = np.where(m & ok, t, self.seen)
        return ok


def d_of(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


def tr1(ability, rng, diff_mean, feedback):
    n = len(ability)
    arm = rng.random(n) < 0.5  # True: testing
    f = Facts(n, ability, diff_mean, rng)
    f.study(0.0, np.ones(n, bool))
    first = f.retrieve(0.01, arm, feedback=feedback)
    f.retrieve(0.02, arm, feedback=feedback)
    f.study(0.01, ~arm)
    f.study(0.02, ~arm)
    final = f.p_recall(7.0).mean(1)
    return float(first[arm].mean()), d_of(final[arm], final[~arm])


def rm1(ability, rng, diff_mean):
    n = len(ability)
    arm = rng.random(n) < 0.5  # True: recall practice
    f = Facts(n, ability, diff_mean, rng)
    f.study(0.0, np.ones(n, bool))
    s1 = f.retrieve(0.01, arm, "cr")
    f.retrieve(0.02, arm, "cr")
    f.retrieve(0.01, ~arm, "mc")
    f.retrieve(0.02, ~arm, "mc")
    final = f.p_recall(7.0).mean(1)
    return float(s1[arm].mean()), d_of(final[arm], final[~arm])


def kf1(ability, rng, rho):
    n = len(ability)
    arm = rng.random(n) < 0.5  # True: attempt first, then the answer
    f = Facts(n, ability, 4.0, rng)  # unstudied, so attempts nearly always fail
    f.retrieve(0.0, arm, feedback=True, rho=rho)
    f.study(0.0, ~arm)
    final = f.p_recall(1.0).mean(1)
    return float(final[arm].mean() - final[~arm].mean())


def sp2(ability, rng):
    n = len(ability)
    gaps = [0, 1, 3, 7, 14, 21, 28, 56]
    arm = rng.integers(0, len(gaps), size=n)
    f = Facts(n, ability, 1.0, rng)
    every = np.ones(n, bool)
    f.study(0.0, every)
    done = np.zeros((n, N_FACTS), bool)
    for k in range(3):  # to criterion: retrieve with the answer until one succeeds
        ok = f.retrieve(0.01 * (k + 1), every)
        done |= ok
    means = []
    for j, g in enumerate(gaps):
        who = arm == j
        f.retrieve(g + 0.05, who)
        means.append(float(f.p_recall(g + 0.05 + 70)[who].mean()))
    best = int(np.argmax(means))
    return {"SP2_means": means, "SP2_best_gap": gaps[best], "SP2_ratio": means[best] / max(means[0], 1e-9)}


def learners(w):
    L = w.limit()
    lvl = (w.theta / L).mean(1)
    return (lvl - lvl.mean()) / lvl.std()


def fact_patterns(ability, rng):
    out = {}
    grid = [-1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
    rows = {"nofb": [tr1(ability, rng, g, False) for g in grid], "fb": [tr1(ability, rng, g, True) for g in grid]}
    out["TR1_grid"] = {k: [[round(a, 3), round(b, 3)] for a, b in v] for k, v in rows.items()}
    pick = lambda rs, lo, hi: [d for s, d in rs if lo < s <= hi]
    out["TR1_nofb_low"] = float(np.mean(pick(rows["nofb"], 0, 0.5) or [np.nan]))
    out["TR1_nofb_high"] = float(np.mean(pick(rows["nofb"], 0.75, 1) or [np.nan]))
    out["TR1_fb_low"] = float(np.mean(pick(rows["fb"], 0, 0.5) or [np.nan]))
    rm = [rm1(ability, rng, g) for g in grid]
    out["RM1_grid"] = [[round(a, 3), round(b, 3)] for a, b in rm]
    out["RM1_d"] = float(np.mean([d for s, d in rm if 0.35 <= s <= 0.60] or [np.nan]))
    out["KF1_related"], out["KF1_unrelated"] = kf1(ability, rng, 1.0), kf1(ability, rng, 0.0)
    out.update(sp2(ability, rng))
    checks = {
        "TR1": (-0.15 <= out["TR1_nofb_low"] <= 0.20) and (0.30 <= out["TR1_nofb_high"] <= 0.90) and (0.40 <= out["TR1_fb_low"] <= 1.30),
        "RM1": abs(out["RM1_d"]) <= 0.30,
        "KF1": (0.03 <= out["KF1_related"] <= 0.20) and abs(out["KF1_unrelated"]) <= 0.05,
        "SP2": (7 <= out["SP2_best_gap"] <= 21) and out["SP2_ratio"] >= 1.5,
    }
    return out, checks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    w = W.build(args.seed)
    out, checks = fact_patterns(learners(w), np.random.default_rng(7900 + args.seed))
    verdict = f"V7N: {sum(checks.values())} OF 4" + (" | failed: " + ", ".join(k for k, v in checks.items() if not v) if not all(checks.values()) else "")
    Path(__file__).with_name("out").joinpath(f"facts-v7n-seed{args.seed}.json").write_text(json.dumps({"verdict": verdict, "checks": checks, "stats": out}, indent=1, default=float))
    print(verdict)
    for k, v in out.items():
        print(f"  {k:16s} {v}")


if __name__ == "__main__":
    main()
