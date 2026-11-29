"""
v7p5: judgements of learning on the fact harness (PREREGISTRATION.md, v7p to v7p5; review K8).

Item recall carries a per-item accessibility that drifts slowly (facts.U_SD, Estes' stimulus
fluctuation), so two tests minutes apart mostly agree. A judgement of learning is preceded by a covert
attempt to recall: trivial while the item is in working memory, informative afterwards. That is why
delayed judgements resolve better than immediate ones, with no parameter for delay. Fluency cues read
memory strength, item difficulty and ENC of the accessibility state as encoded; only an attempt reveals
the rest.

v7p4 fits the layer's seven parameters (srl_fit.py, written to out/srl-fit.json) and reads them here.
v7p5: most recall noise is the persistent state; each attempt adds Logistic(0, S_RET).

    python3 srl.py --seed 0
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.stats import norm

import facts as F
import world as W

F.U_SD = 3.0       # v7p3: calibrated to Estes' RTT in main()
F.REENCODE = True  # v7p3
MIN = 1 / 1440
BIAS_MU, BIAS_SD = 0.4, 0.6    # general better-than-average shift, logits (K8 4.7); v7p3: mean calibrated
PHI0, PHI_B = 0.6, 0.3         # weight on present fluency, falling with level (K8 4.2)
K_O, J_SD, ANCHOR = 2.0, 0.8, 0.5   # v7p2: K_O from 0.5
ENC = 0.3                            # v7p2
GRID = np.arange(-1.0, 10.01, 0.5)  # v7p4: widened


def logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def sig(x):
    return 1 / (1 + np.exp(-x))


class Judge:
    def __init__(self, ability, rng):
        self.u_enc = None
        self.bias = rng.normal(BIAS_MU, BIAS_SD, len(ability))
        self.phi = np.clip(PHI0 - PHI_B * ability, 0.2, 0.9)
        self.rng = rng

    def cue(self, f, t):
        """Fluency: memory strength, difficulty and ENC of the accessibility state at the last study."""
        seen = ENC * (f.u_study if hasattr(f, "u_study") else 0.0)
        now = sig(f.state(t) + seen)
        dur = sig(f.state(t, fast=False) + seen)
        return self.phi[:, None] * now + (1 - self.phi[:, None]) * dur

    def jol(self, f, t, who, wm=False, last=None):
        cue = self.cue(f, t)
        signal = 0.0 if wm else K_O * (2 * f.retrieve(t, who, feedback=False) - 1)  # nothing to retrieve from working memory
        j = sig(self.bias[:, None] + logit(cue) + signal + self.rng.normal(0, J_SD, cue.shape))
        return j if last is None else (1 - ANCHOR) * j + ANCHOR * last


def gamma(j, y):
    """Mean within-learner Goodman-Kruskal gamma of judgements j against binary outcomes y."""
    dj = np.sign(j[:, :, None] - j[:, None, :])
    dy = np.sign(y[:, :, None].astype(float) - y[:, None, :])
    c, d = ((dj * dy) > 0).sum((1, 2)), ((dj * dy) < 0).sum((1, 2))
    ok = (c + d) > 0
    return float(np.mean((c[ok] - d[ok]) / (c[ok] + d[ok])))


def d_of(a, b):
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


def calibrate(ability, seed, lag):
    """Harness rule: the mean difficulty whose cued recall at `lag` after one study is nearest .45."""
    best = None
    for dm in GRID:
        f = F.Facts(len(ability), ability, dm, np.random.default_rng(seed + 31))
        every = np.ones(len(ability), bool)
        f.study(0.0, every)
        r = f.retrieve(lag, every, feedback=False).mean()
        if best is None or abs(r - 0.45) < best[1]:
            best = (float(dm), abs(r - 0.45))
    return best[0]


def tc1(ability, rng, dm):
    n = len(ability)
    every = np.ones(n, bool)
    f = F.Facts(n, ability, dm, rng)
    f.study(0.0, every)
    o1 = f.retrieve(2 * MIN, every, feedback=False)
    o2 = f.retrieve(5 * MIN, every, feedback=False)
    return float(o2[o1].mean()), float(o2[~o1].mean()), float(o1.mean())


def j1(ability, rng, dm):
    n = len(ability)
    every = np.ones(n, bool)
    delayed = rng.random(n) < 0.5
    f = F.Facts(n, ability, dm, rng)
    J = Judge(ability, rng)
    f.study(0.0, every)
    j_imm = J.jol(f, 0.1 * MIN, ~delayed, wm=True)
    j_del = J.jol(f, 5 * MIN, delayed)
    final = f.retrieve(15 * MIN, every, feedback=False)
    rec = final.mean(1)
    return gamma(j_imm[~delayed], final[~delayed]), gamma(j_del[delayed], final[delayed]), d_of(rec[delayed], rec[~delayed])


def j2(ability, rng, dm):
    n = len(ability)
    every = np.ones(n, bool)
    f = F.Facts(n, ability, dm, rng)
    J = Judge(ability, rng)
    f.study(0.0, every)
    ja = J.jol(f, 0.1 * MIN, every, wm=True)
    ta = f.retrieve(10 * MIN, every, feedback=False)
    f.study(12 * MIN, every)
    jb = J.jol(f, 12.1 * MIN, every, wm=True, last=ta.astype(float))
    tb = f.retrieve(22 * MIN, every, feedback=False)
    return float(ja.mean() - ta.mean()), float(jb.mean() - tb.mean()), gamma(jb, tb) - gamma(ja, ta)


def self_assessment(ability, rng, dm, w):
    """Multiple-choice test a day after one study; each learner judges their percentile afterwards."""
    n = len(ability)
    every = np.ones(n, bool)
    f = F.Facts(n, ability, dm, rng)
    J = Judge(ability, rng)
    f.study(0.0, every)
    t = 1.0
    cue = J.cue(f, t)
    ok = f.retrieve(t, every, "mc", feedback=False)
    post = 0.25 + 0.75 * sig(J.bias[:, None] + logit(cue) + K_O * f.recalled + rng.normal(0, J_SD, cue.shape))
    score = ok.mean(1)
    mu, sd = score.mean(), score.std()
    actual = 100 * (np.argsort(np.argsort(score + 1e-6 * rng.random(n))) + 0.5) / n
    selfp = 100 * norm.cdf((post.mean(1) - mu) / sd)
    world_self = 100 * norm.cdf((W.judged(w, np.arange(n), W.MATHS, score) - mu) / sd)
    out = {"J3_mean": float(selfp.mean())}
    for name, s in (("", selfp), ("_world", world_self)):
        q = np.digitize(actual, [25, 50, 75])
        out[f"J3_by_quartile{name}"] = [[float(actual[q == k].mean()), float(s[q == k].mean())] for k in range(4)]
        res = s - np.polyval(np.polyfit(actual, s, 1), actual)
        out[f"J4_beta{name}"] = float(np.corrcoef(np.abs(res), actual)[0, 1])
        out[f"J3_r{name}"] = float(np.corrcoef(actual, s)[0, 1])
    return out


FITTED = ("S_RET", "K_O", "ENC", "ANCHOR", "BIAS_MU", "BIAS_SD", "J_SD")


def set_params(p):
    for k, v in p.items():
        if k == "S_RET":
            F.S_RET, F.U_SD = v, 1.81 * np.sqrt(1 - v ** 2)
        else:
            globals()[k] = v


def judgement_stats(ability, w, seed):
    rng = np.random.default_rng(8100 + seed)
    out = {}
    dm = {"TC1": calibrate(ability, seed, 2 * MIN), "J1": calibrate(ability, seed, 15 * MIN),
          "J2": calibrate(ability, seed, 10 * MIN), "J3": calibrate(ability, seed, 1.0)}
    out["difficulty"] = dm
    out["TC1_c_given_c"], out["TC1_c_given_e"], out["TC1_first"] = tc1(ability, rng, dm["TC1"])
    out["J1_gamma_imm"], out["J1_gamma_del"], out["J1_recall_d"] = j1(ability, rng, dm["J1"])
    out["J2_over_c1"], out["J2_over_c2"], out["J2_gamma_gain"] = j2(ability, rng, dm["J2"])
    out.update(self_assessment(ability, rng, dm["J3"], w))
    return out


def bands(out):
    jq = out["J3_by_quartile"]
    return {
        "TC1": out["TC1_c_given_c"] >= 0.65 and out["TC1_c_given_e"] <= 0.20,
        "J1": 0.15 <= out["J1_gamma_imm"] <= 0.55 and out["J1_gamma_del"] >= 0.60
              and out["J1_gamma_del"] - out["J1_gamma_imm"] >= 0.20 and -0.10 <= out["J1_recall_d"] <= 0.25,
        "J2": 0 <= out["J2_over_c1"] <= 0.20 and -0.25 <= out["J2_over_c2"] <= -0.03 and out["J2_gamma_gain"] > 0,
        "J3": 50 <= jq[0][1] <= 72 and 62 <= jq[3][1] <= 82,
        "J4": abs(out["J4_beta"]) <= 0.15,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    fit = json.loads(Path(__file__).with_name("out").joinpath("srl-fit-v7p5.json").read_text())
    set_params(fit["best"])
    w = W.build(args.seed)
    ability = F.learners(w)
    out = judgement_stats(ability, w, args.seed)
    out["params"] = fit["best"]
    fp, fchecks = F.fact_patterns(ability, np.random.default_rng(7900 + args.seed))
    out["facts"] = {k: v for k, v in fp.items() if not k.endswith("_grid")}
    checks = bands(out)
    role = "fitted" if args.seed == fit["seed"] else "out of sample"
    verdict = f"V7P5 ({role}): {sum(checks.values())} OF 5 in v7p bands" + (" | outside: " + ", ".join(k for k, v in checks.items() if not v) if not all(checks.values()) else "")
    res = {"verdict": verdict, "checks": checks, "fact_checks": fchecks, "stats": out}
    Path(__file__).with_name("out").joinpath(f"srl-v7p5-seed{args.seed}.json").write_text(json.dumps(res, indent=1, default=float))
    print(verdict, "| facts:", fchecks)
    for k, v in out.items():
        print(f"  {k:20s} {v}")


if __name__ == "__main__":
    main()
