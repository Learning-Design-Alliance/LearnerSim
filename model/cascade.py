"""
v7s2: item memory as a multiscale cascade (PREREGISTRATION.md, v7s, v7s2; review K11, after Mozer et al. 2009).

K stores per learner and fact, with time constants tau_1 nu^(k-1) and weights proportional to
xi^(k-1). Recall reads their weighted sum. Each event adds eps * max(0, 1 - c_k) to store k, where c_k
is the weighted mean of stores 1..k. A massed review finds the fast stores full and adds little; after
a gap, the slow stores that have decayed gain. Success, study and a failure followed by the answer
differ only in eps.

    python3 cascade.py fit --draws 300     # calibration on designs with no gap (out/cascade-fit.json)
    python3 cascade.py run --seed 0        # spacing patterns with the fitted values
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

import facts as F
import world as W

MIN = 1 / 1440
P = {"K": 7, "TAU1": 0.01, "NU": 6.7, "XI": 0.88, "EPS_R": 2.97, "EPS_S": 0.89, "EPS_F": 1.41}
RANGES = {"K": (6, 8), "TAU1": (0.003, 1.0), "NU": (3.0, 8.0), "XI": (0.8, 1.0),
          "EPS_R": (1.0, 9.0), "EPS_S": (0.2, 0.95), "EPS_F": (0.2, 0.95)}  # v7s2: a learning rate < 1 cannot fill every store at once
SP_DIFF = 1.0  # mean difficulty in the spacing designs, as in facts.sp2


def scales():
    k = np.arange(int(P["K"]))
    tau = P["TAU1"] * P["NU"] ** k
    g = P["XI"] ** k
    return tau, g / g.sum()


class CFacts:
    """Drop-in for facts.Facts: same study / retrieve / p_recall interface."""

    def __init__(self, n, ability, diff_mean, rng):
        self.rng = rng
        self.diff = rng.normal(diff_mean, 0.7, size=F.N_FACTS)[None, :] - ability[:, None]
        self.tau, self.g = scales()
        self.x = np.zeros((n, F.N_FACTS, len(self.tau)))
        self.t = np.zeros((n, F.N_FACTS))
        self.seen = np.full((n, F.N_FACTS), -1e9)

    def stores(self, t):
        dt = np.maximum(t - self.t, 0)[..., None]
        return self.x * np.exp(-dt / self.tau)

    def p_recall(self, t, fast=True):
        sigma = np.clip(self.stores(t) @ self.g, 0.02, 0.95)
        boost = W.MEM_FAST * np.exp(-(t - self.seen) / W.MEM_FAST_DAYS) if fast else 0.0
        return 1 / (1 + np.exp(-(np.log(sigma / (1 - sigma)) + boost - self.diff)))

    def update(self, t, m, eps):
        xs = self.stores(t)
        c = np.cumsum(self.g * xs, -1) / np.cumsum(self.g)
        new = xs + np.asarray(eps)[..., None] * np.maximum(0, 1 - c)
        self.x = np.where(m[..., None], new, self.x)
        self.t = np.where(m, t, self.t)

    def mask(self, who):
        return who if who.ndim == 2 else who[:, None] & np.ones(self.t.shape, bool)

    def study(self, t, who, boost=1.0):
        m = self.mask(who)
        self.update(t, m, P["EPS_S"] * boost)
        self.seen = np.where(m, t, self.seen)

    def retrieve(self, t, who, fmt="cr", feedback=True, rho=1.0):
        p = self.p_recall(t)
        if fmt == "mc":
            fam = W.FAM_REC * (1 - F.LURE)
            p_ans = 0.25 + 0.75 * (p + (1 - p) * fam)
            ok = self.rng.random(p.shape) < p_ans
            recalled = ok & (self.rng.random(p.shape) < p / np.maximum(p_ans, 1e-9))
        else:
            ok = self.rng.random(p.shape) < p
            recalled = ok
        self.recalled = recalled
        fail = P["EPS_F"] * (1 + F.PI_FB * rho) if feedback else 0.0
        eps = np.where(recalled, P["EPS_R"], np.where(ok, P["EPS_S"], fail))
        m = self.mask(who)
        self.update(t, m, eps)
        if feedback or fmt == "mc":
            self.seen = np.where(m, t, self.seen)
        else:
            self.seen = np.where(m & ok, t, self.seen)
        return ok


def run_schedule(ability, seed, reviews, test_t, per_review=1):
    """Criterion training at day 0 (a study and three retrievals with the answer), then reviews at the
    given days (per_review retrievals with the answer each). Returns the facts at the end."""
    n = len(ability)
    every = np.ones(n, bool)
    f = CFacts(n, ability, SP_DIFF, np.random.default_rng(seed))
    f.study(0.0, every)
    for k in range(3):
        f.retrieve((k + 1) * MIN, every)
    for day in reviews:
        for j in range(per_review):
            f.retrieve(max(day, 4 * MIN) + j * MIN, every)
    return f


def recog(p):
    return 0.2 + 0.8 * (p + (1 - p) * W.FAM_REC * (1 - F.LURE))


def forgetting(ability, seed):
    f = run_schedule(ability, seed, [0.0], 0, per_review=2)
    return [float(f.p_recall(t).mean()) for t in (1.0, 7.0, 35.0, 70.0)]


def gap_curve(ability, seed, ri, gaps, recognition=False):
    out = []
    for g in gaps:
        f = run_schedule(ability, seed, [g], 0, per_review=2)
        p = f.p_recall(max(g, 4 * MIN) + MIN + ri)
        out.append(float((recog(p) if recognition else p).mean()))
    return out


def no_gap_stats(ability, seed):
    """The calibration statistics: TR1, KF1 (facts.py's harnesses on the cascade) and forgetting."""
    F.Facts = CFacts
    rng = np.random.default_rng(7900 + seed)
    grid = [-1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
    rows = {"nofb": [F.tr1(ability, rng, g, False) for g in grid], "fb": [F.tr1(ability, rng, g, True) for g in grid]}
    pick = lambda rs, lo, hi: float(np.mean([d for s, d in rs if lo < s <= hi] or [np.nan]))
    out = {"TR1_nofb_low": pick(rows["nofb"], 0, 0.5), "TR1_nofb_high": pick(rows["nofb"], 0.75, 1),
           "TR1_fb_low": pick(rows["fb"], 0, 0.5),
           "KF1_related": F.kf1(ability, rng, 1.0), "KF1_unrelated": F.kf1(ability, rng, 0.0)}
    out["forgetting"] = forgetting(ability, seed)
    rm = [F.rm1(ability, rng, g) for g in grid]
    out["RM1_d"] = float(np.mean([d for s, d in rm if 0.35 <= s <= 0.60] or [np.nan]))
    return out


TARGETS = [("TR1_nofb_low", 0.03, 0.15), ("TR1_nofb_high", 0.56, 0.15), ("TR1_fb_low", 0.99, 0.15),
           ("KF1_related", 0.10, 0.05), ("KF1_unrelated", 0.0, 0.03)]
FORGET = [0.98, 0.86, 0.51, 0.30]


def loss(s):
    L = sum(((s[k] - t) / tol) ** 2 if np.isfinite(s[k]) else 25.0 for k, t, tol in TARGETS)
    return float(L + sum(((a - b) / 0.05) ** 2 for a, b in zip(s["forgetting"], FORGET)))


def fit(draws):
    w = W.build(0)
    ability = F.learners(w)
    rng = np.random.default_rng(9400)
    rows = []
    for k in range(draws):
        p = {name: float(rng.uniform(lo, hi)) for name, (lo, hi) in RANGES.items()}
        p["K"] = int(rng.integers(6, 9))
        p["TAU1"] = float(np.exp(rng.uniform(np.log(0.003), np.log(1.0))))
        P.update(p)
        s = no_gap_stats(ability, 0)
        rows.append({"loss": loss(s), "params": p, "stats": s})
        if k % 25 == 0:
            b = min(rows, key=lambda r: r["loss"])
            print(k, round(b["loss"], 1), {a: (np.round(v, 3).tolist() if isinstance(v, list) else round(v, 3)) for a, v in b["stats"].items()}, flush=True)
    rows.sort(key=lambda r: r["loss"])
    Path(__file__).with_name("out").joinpath("cascade-fit-v7s2.json").write_text(json.dumps(
        {"draws": draws, "best": rows[0]["params"], "best_loss": rows[0]["loss"], "best_stats": rows[0]["stats"],
         "top10": rows[:10]}, indent=1, default=float))
    print("best", rows[0])


def d_of(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


def run(seed):
    P.update(json.loads(Path(__file__).with_name("out").joinpath("cascade-fit-v7s2.json").read_text())["best"])
    w = W.build(seed)
    ability = F.learners(w)
    cal = no_gap_stats(ability, seed)
    sd = 8800 + seed
    gaps = [0, 1, 2, 4, 7, 11, 14, 21, 35, 70, 105]
    out = {"calibration": cal, "SP2_RI": {}, "SP5": {}}
    for ri in (7, 35, 70, 350):
        for key, rec in (("SP2_RI", False), ("SP5", True)):
            c = gap_curve(ability, sd, ri, gaps, recognition=rec)
            b = int(np.argmax(c))
            out[key][ri] = {"curve": c, "best_gap": gaps[b], "ratio": c[b] / max(c[0], 1e-9)}
    c168 = gap_curve(ability, sd, 168, gaps + [168])
    b = int(np.argmax(c168))
    out["SP3"] = {"at_168_over_best": c168[-1] / c168[b], "best_gap": (gaps + [168])[b], "ratio": c168[b] / c168[0]}
    c10 = gap_curve(ability, sd, 10, gaps)
    b = int(np.argmax(c10))
    out["SP4"] = {"best_gap": gaps[b], "at_14_over_best": c10[gaps.index(14)] / c10[b]}
    eq = run_schedule(ability, sd, [1, 11, 21], 0).p_recall(28.0).mean(1)
    ex = run_schedule(ability, sd, [1, 4, 21], 0).p_recall(28.0).mean(1)
    out["SP6_d"] = d_of(eq, ex)
    sp = run_schedule(ability, sd, [1, 8, 15], 0).p_recall(22.0).mean(1)
    ms = run_schedule(ability, sd, [15, 15 + MIN, 15 + 2 * MIN], 0).p_recall(22.0).mean(1)
    out["SP7_ratio"], out["SP11_d"] = float(sp.mean() / ms.mean()), d_of(sp, ms)
    a56 = run_schedule(ability, sd, [56 * (k + 1) for k in range(13)], 0, per_review=2).p_recall(56 * 13 + 365).mean()
    a14 = run_schedule(ability, sd, [14 * (k + 1) for k in range(26)], 0, per_review=2).p_recall(14 * 26 + 365).mean()
    out["SP8_ratio"] = float(a56 / a14)
    ri = out["SP2_RI"]
    best = [ri[r]["best_gap"] for r in (7, 35, 70, 350)]
    real = {7: 1.10, 35: 1.59, 70: 2.11, 350: 1.77}
    checks = {
        "SP2": 7 <= ri[70]["best_gap"] <= 21 and ri[70]["ratio"] >= 1.5,
        "SP2-RI": all(a <= b for a, b in zip(best, best[1:])) and best[0] / 7 >= 0.2 and best[3] / 350 <= 0.12
                  and sum(abs(ri[r]["ratio"] - real[r]) <= 0.3 for r in real) >= 3,
        "SP3": 0.65 <= out["SP3"]["at_168_over_best"] <= 0.90 and 21 <= out["SP3"]["best_gap"] <= 42 and out["SP3"]["ratio"] >= 1.8,
        "SP4": 1 <= out["SP4"]["best_gap"] <= 3 and 0.80 <= out["SP4"]["at_14_over_best"] <= 1.0,
        "SP5": all(out["SP5"][r]["best_gap"] <= ri[r]["best_gap"] and out["SP5"][r]["ratio"] < ri[r]["ratio"] for r in real),
        "SP6": abs(out["SP6_d"]) <= 0.2,
        "SP7": out["SP7_ratio"] >= 2,
        "SP8": 0.80 <= out["SP8_ratio"] <= 1.25,
        "SP11": 0.5 <= out["SP11_d"] <= 1.0,
    }
    verdict = f"V7S2: {sum(checks.values())} OF 9" + (" | failed: " + ", ".join(k for k, v in checks.items() if not v) if not all(checks.values()) else "")
    Path(__file__).with_name("out").joinpath(f"cascade-v7s2-seed{seed}.json").write_text(
        json.dumps({"verdict": verdict, "checks": checks, "params": P, "stats": out}, indent=1, default=float))
    print(verdict)
    print("  calibration", {k: (np.round(v, 3).tolist() if isinstance(v, list) else round(v, 3)) for k, v in cal.items()})
    for r in (7, 35, 70, 350):
        print(f"  RI {r:3d}: recall best gap {ri[r]['best_gap']:3d} ratio {ri[r]['ratio']:.2f} | recognition {out['SP5'][r]['best_gap']:3d} {out['SP5'][r]['ratio']:.2f}")
    for k in ("SP3", "SP4", "SP6_d", "SP7_ratio", "SP11_d", "SP8_ratio"):
        print(f"  {k:10s} {out[k]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["fit", "run"])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--draws", type=int, default=300)
    a = ap.parse_args()
    fit(a.draws) if a.mode == "fit" else run(a.seed)
