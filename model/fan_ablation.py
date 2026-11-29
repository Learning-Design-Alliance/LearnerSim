"""
Fan ablation (K21; exploration, seed 0 only, nothing registered): which gain multiplier that rises with prior
level carries P8b's positive r(pre, gain)? Each arm neutralises one multiplier from the registered pre-test
(day 180, after the summer break) to the post-test (day 360), so the pre world is the baseline's and only the
year's gains differ. world.py is not edited: the arms are monkeypatches.

  rate       rate(): exp(RATE_B b + RATE_V value + engage + drift) -> its population mean (all uses)
  prep       lessons(): prep = L / mean L -> 1
  anchor     lessons(): encoding chance sigmoid(A) -> its population mean per component (half-life keeps A)
  anchorhalf anchor, and the lesson's forgetting half-life uses the population mean of A
  limit      World.limit(): k_tilde + M theta -> k_tilde + population mean of M theta (tests keep the true L)
  intrinsic  school_day(): R_INTRINSIC theta (1 - theta/L) -> R_INTRINSIC mean(theta) (1 - theta/L)
  curric     lessons(): gain = G r max(0, 1 - theta / mean L), prep dropped (K21 stage 1, target = mean L)
  all        rate, prep, anchor, limit, intrinsic
  restated   no change, through the restated lessons() (must reproduce base)
Step 0b (on top of all):
  vol        practice volume: each day's assigned-minus-skipped and optional counts are permuted across learners
             (same distribution, no learner link) and quit_chance() is its mean over the failed learners
  vol2       as vol, but no quitting (quit_chance() = 0), so daily volume is fully permuted
  effort     effort() (tau in practice): each call's values permuted across learners
  nodecay    decay_to(): no forgetting of theta in the measured year (bounds what forgetting can carry)
  halfmean   decay_to(): the forgetting half-life is its population mean per component
  floorpeak  decay_to(): floor = FLOOR_FRAC peak (theta0 term dropped)
  floor0     decay_to(): floor = theta0 (FLOOR_FRAC = 0)
  testeffort test_score(): value, pi and class incentive at their population means (pre and post tests)

    OVERRIDE=N_LEARNERS=500 OMP_NUM_THREADS=1 python3 fan_ablation.py --seed 0 --arm prep
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import sys

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--arm", default="base")
args = ap.parse_args()
os.environ["TAG"] = "tmp-fanabl-" + args.arm.replace(",", "+")

import numpy as np  # noqa: E402

import patterns as P  # noqa: E402
import world as W  # noqa: E402

ARMS = set(args.arm.split(","))
if "all" in ARMS:
    ARMS |= {"rate", "prep", "anchor", "limit", "intrinsic"}
if "rest" in ARMS:
    ARMS |= {"vol", "effort", "nodecay", "testeffort"}
if "rest2" in ARMS:
    ARMS |= {"vol2", "effort", "halfmean", "testeffort"}
S = {"active": False, "in_test": False, "main": None, "lesson_gain": None}

_rate, _limit, _lessons, _score, _build = W.rate, W.World.limit, W.lessons, W.test_score, W.build
_effort, _quit, _decay = W.effort, W.quit_chance, W.decay_to
PERM = np.random.default_rng(90210)  # own stream, so the main stream's draws are unchanged


def on(arm):
    return S["active"] and arm in ARMS


class RngProxy:
    """Wraps a world's rng; with vol on, school_day's skip (binomial) and optional (poisson) counts are permuted
    across learners after drawing them."""

    def __init__(self, g):
        self.__dict__["g"] = g

    def __getattr__(self, name):
        return getattr(self.__dict__["g"], name)

    def __deepcopy__(self, memo):
        import copy
        return RngProxy(copy.deepcopy(self.__dict__["g"], memo))

    def binomial(self, n, p, *a, **k):
        r = self.g.binomial(n, p, *a, **k)
        if (on("vol") or on("vol2")) and np.shape(r) == (W.N_LEARNERS,):
            r = n - (n - r)[PERM.permutation(len(r))]  # own attempts permuted; skip can go negative
        return r

    def poisson(self, lam, *a, **k):
        r = self.g.poisson(lam, *a, **k)
        if (on("vol") or on("vol2")) and np.shape(r) == (W.N_LEARNERS,):
            r = r[PERM.permutation(len(r))]
        return r


def quit_chance(w, idx, d):
    q = _quit(w, idx, d)
    if on("vol2"):
        return np.zeros_like(q)
    return np.full_like(q, q.mean()) if on("vol") and len(q) else q


def effort(w, idx, d):
    t = _effort(w, idx, d)
    return t[PERM.permutation(len(t))] if on("effort") else t


def decay_to(w, cal):
    if on("nodecay"):
        w.decay_cal = max(w.decay_cal, cal)
        return
    if on("floorpeak") or on("floor0"):  # floor = max(theta0, FLOOR_FRAC peak): drop one of the two terms
        keep = (w.theta0, W.FLOOR_FRAC)
        if on("floorpeak"):
            w.theta0 = np.zeros_like(w.theta0)
        else:
            W.FLOOR_FRAC = 0.0
        try:
            return _decay(w, cal)
        finally:
            w.theta0, W.FLOOR_FRAC = keep
    if on("halfmean"):
        h = w.half
        w.half = np.broadcast_to(h.mean(0), h.shape).copy()
        try:
            return _decay(w, cal)
        finally:
            w.half = h
    return _decay(w, cal)


def rate(w, idx=None):
    r = _rate(w)
    if S["active"] and "rate" in ARMS:
        r = np.full_like(r, r.mean())
    return r if idx is None else r[idx]


def limit(self):
    if S["active"] and "limit" in ARMS and not S["in_test"]:
        return self.k_tilde + (self.theta @ self.M.T).mean(0, keepdims=True)
    return _limit(self)


class Intrinsic:
    """Stands in for R_INTRINSIC in school_day's `R_INTRINSIC * w.theta * gap`."""

    def __init__(self, r):
        self.r = r

    def __mul__(self, theta):
        if S["active"] and "intrinsic" in ARMS:
            return self.r * theta.mean(0, keepdims=True)
        return self.r * theta

    __rmul__ = __mul__

    def __float__(self):
        return float(self.r)


def lessons(w):
    """W.lessons restated with the arms' switches; identical draws, so it reproduces W.lessons when off."""
    if not S["active"] or not ARMS & {"prep", "anchor", "anchorhalf", "curric", "restated"}:
        return _lessons(w)
    if w.day % W.DAYS_PER_COMP or w.day // W.DAYS_PER_COMP >= W.PER_DOMAIN:
        return
    q = w.day // W.DAYS_PER_COMP
    L = w.limit()
    ks = [W.comp(d, q) for d in W.TAUGHT]
    prep = L[:, ks] / L[:, ks].mean(0)
    if "prep" in ARMS or "curric" in ARMS:
        prep = np.ones_like(prep)
    A = W.anchor_strength(w, ks, L)
    p_enc = W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))
    if ARMS & {"anchor", "anchorhalf"}:
        p_enc = np.broadcast_to(p_enc.mean(0), p_enc.shape)
    encoded = w.rng.random(A.shape) < p_enc
    Lg = np.broadcast_to(L[:, ks].mean(0), (len(L), len(ks))) if "curric" in ARMS else L[:, ks]
    gain = W.G_LESSON * W.rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / Lg)
    gain = np.where(encoded, gain, W.G_UNANCHORED * gain)
    every = np.arange(W.N_LEARNERS)
    mu = np.column_stack([W.mis_get(w, every, k, 0) for k in ks])
    hybrid = (mu > A) & (w.rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))
    for c, k in enumerate(ks):
        h = every[hybrid[:, c]]
        W.mis_set(w, h, k, 0, mu[hybrid[:, c], c] + W.MIS_GROW * (1 - mu[hybrid[:, c], c]))
    w.theta[:, ks] += np.where(hybrid, 0.5 * gain, gain)
    Ah = np.broadcast_to(A.mean(0), A.shape) if "anchorhalf" in ARMS else A
    w.half[:, ks] = W.KC_HALF * np.exp(W.BETA_LAMBDA * (Ah - W.ENC_MID))
    w.last_prac[:, ks] = W.calendar(w.day)
    w.fam[:, ks] += W.FAM_LESSON * (1 - w.fam[:, ks])
    w.fam_peak[:, ks] = np.maximum(w.fam_peak[:, ks], w.fam[:, ks])
    w.span[:, ks] += W.SPAN_CASE * (1 - w.span[:, ks])


def lessons_logged(w):
    """Accumulates the main world's lesson gains on maths over the measured year."""
    before = w.theta[:, :W.PER_DOMAIN].copy() if w is S["main"] and S["active"] else None
    lessons(w)
    if before is not None:
        S["lesson_gain"] += (w.theta[:, :W.PER_DOMAIN] - before).sum(1)


def score_plain(w, d, *a, **k):
    S["in_test"] = True
    keep = (w.value.copy(), w.pi.copy(), w.incentive.copy()) if "testeffort" in ARMS else None
    if keep:
        w.value[:] = w.value.mean(0)
        w.pi[:] = w.pi.mean()
        w.incentive[:] = w.incentive.mean()
    try:
        return _score(w, d, *a, **k)
    finally:
        S["in_test"] = False
        if keep:
            w.value[:], w.pi[:], w.incentive[:] = keep


cap = []


def score_hook(w, d, *a, **k):
    if S["main"] is not None and w is S["main"] and d == W.MATHS and not a and not k:
        cap.append((w.day, W.branch(w)))
    out = score_plain(w, d, *a, **k)
    if len(cap) == 1 and not S["active"]:  # the registered pre-test (day 180): arms on from here
        S["active"] = True
        S["lesson_gain"] = np.zeros(W.N_LEARNERS)
    return out


def build_hook(seed):
    w = _build(seed)
    w.rng = RngProxy(w.rng)
    if S["main"] is None:
        S["main"] = w
    return w


W.rate, W.World.limit, W.lessons, W.test_score, W.build = rate, limit, lessons_logged, score_hook, build_hook
W.R_INTRINSIC = Intrinsic(W.R_INTRINSIC)
W.effort, W.quit_chance, W.decay_to = effort, quit_chance, decay_to


def main():
    sys.argv = [sys.argv[0], "--seed", str(args.seed)]
    with contextlib.redirect_stdout(io.StringIO()):
        P.main()
    f = f"out/patterns-{P.VERSION}-seed{args.seed}.json"
    reg = json.load(open(f))["stats"]
    os.remove(f)
    (d_pre, pre_w), (d_post, post_w) = cap[0], cap[-1]
    assert (d_pre, d_post) == (180, 360), (d_pre, d_post)
    res = {"arm": args.arm, "P8_pre_gain_reg": reg["P8_pre_gain"], "P8_pre_post_reg": reg["P8_pre_post"]}
    pre_r = score_plain(W.branch(pre_w), W.MATHS)
    pre7 = score_plain(W.branch(pre_w), W.MATHS, upto=7)
    post = score_plain(W.branch(post_w), W.MATHS)  # default pool at day 360 is 0-7
    g7 = post - pre7
    res.update(rerun_reg=P.corr(pre_r, post - pre_r), matched=P.corr(pre7, g7),
               norm=P.corr(pre7, g7 / np.maximum(1 - pre7, 1e-3)),
               pre7_mean=pre7.mean(), pre7_sd=pre7.std(ddof=1), post_mean=post.mean(), post_sd=post.std(ddof=1),
               gain7_mean=g7.mean())
    th0, th1 = pre_w.theta[:, :8].mean(1), post_w.theta[:, :8].mean(1)
    lg = S["lesson_gain"]
    res.update(theta_r=P.corr(th0, th1 - th0), theta_gain=(th1 - th0).mean(), lesson_share=lg.mean() / (th1 - th0).mean(),
               theta_r_lesson=P.corr(th0, lg), theta_r_other=P.corr(th0, th1 - th0 - lg))
    v0 = th0.var()  # slopes of each gain source on pre theta: they add up to the total's
    res.update(slope_total=np.cov(th0, th1 - th0, bias=True)[0, 1] / v0, slope_lesson=np.cov(th0, lg, bias=True)[0, 1] / v0,
               slope_other=np.cov(th0, th1 - th0 - lg, bias=True)[0, 1] / v0)
    att = (post_w.prac_n[:, :8] - pre_w.prac_n[:, :8]).sum(1)
    res.update(attempts_mean=att.mean(), r_pre_attempts=P.corr(th0, att))
    for name, comps in (("new", [4, 5, 6, 7]), ("old", [0, 1, 2, 3])):  # untaught at pre / taught in year 1
        a = score_plain(W.branch(pre_w), W.MATHS, comps=comps)
        b = score_plain(W.branch(post_w), W.MATHS, comps=comps)
        t0, t1 = pre_w.theta[:, comps].mean(1), post_w.theta[:, comps].mean(1)
        res.update({f"{name}_r": P.corr(a, b - a), f"{name}_norm": P.corr(a, (b - a) / np.maximum(1 - a, 1e-3)),
                    f"{name}_pre": a.mean(), f"{name}_post": b.mean(), f"{name}_pre_sd": a.std(ddof=1),
                    f"{name}_prepost": P.corr(a, b), f"{name}_theta_r": P.corr(t0, t1 - t0)})
    res = {k: (float(v) if not isinstance(v, str) else v) for k, v in res.items()}
    print(json.dumps(res))
    with open(f"out/fan-ablation-{args.arm.replace(',', '+')}-seed{args.seed}.json", "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
