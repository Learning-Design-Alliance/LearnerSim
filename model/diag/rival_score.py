"""
BASE: none of its own; a scorer that reads the records its caller ran (the caller states the base).

Rival scoring (David 22 Nov 2026): the probability of each rival mechanism against every target it affects,
with its seed uncertainty. Written for row 55/188 (diag/row188_rivals.py) and meant for every later rival question:
says that where a mechanism question has two or more defensible answers, the research system runs each rival
with its ablations on the same base and seeds, scores each rival's probability against all affected targets, proposes
the most probable as the default and discloses the rest with their scores. This module is the scoring step only. It
runs no simulator and reads no corpus.

THE MODEL OF A RIVAL. A rival (a "family") is a mechanism with zero or more free settings. It is run at a small grid of
those settings (its "cells"), each cell on the same seeds as every other. A family's evidence is the AVERAGE of its
cells' likelihoods (a uniform prior over its grid), never its best cell: a family with a wide grid pays for its
flexibility, so a rival is not preferred merely because it was given more knobs. Families get equal priors unless the
caller states otherwise. The posterior is prior x evidence, normalised over the families scored.

THE LIKELIHOOD OF A CELL. Per target t, from the per-seed values of the cell's readout (mean m, seed SE s = SD/sqrt(n)):
    log L_t = log Normal(m; mu_t, sqrt(sigma_t^2 + s^2))
where mu_t is the target's published estimate (or a band's centre) and sigma_t its stated spread: for a known answer
the battery's sqrt(spread^2 + widening^2) (known_answers.unc's denominator, so this scale and the battery's z are the
same scale); for a band, a quarter of its width (the band read as +-2 sigma; a convention, stated by the caller); for an
estimate printed with a 95% CI, the CI's half width / 1.96. A cell's log L is the sum over the targets given, so the
targets are treated as independent given the cell (they are read on different designs; two designs scored against one
published estimate count it twice, which the caller must disclose or avoid).
A target whose value is identical in every cell contributes the same term to every cell and cancels; it is kept so the
score is over every affected target, as asks.

SEED UNCERTAINTY. A paired bootstrap over seeds: each replicate draws one index vector per seed count (targets read on
seeds 0-3 share one vector, targets read on 0-9 another), the same vector for every cell, recomputes every cell's mean
and SE, and the posteriors. Reported per family: the point posterior (all seeds), the bootstrap 2.5/50/97.5 percentiles
of the posterior, and P(top) = the share of replicates in which the family has the highest posterior.

WHICH TARGETS DRIVE IT. For the top family and the runner-up: per target, the difference in log L between each family's
best cell (the cell with the highest total log L; reported, never used for the posterior); and leave-one-target-out:
the top family's posterior with each target dropped, and whether the top family changes.

ADEQUACY. The most probable of several bad rivals is still bad. For each family's best cell, per target
z = (m - mu) / sqrt(sigma^2 + s^2); targets with |z| > 2 are listed. A proposal is ADEQUATE when the top family's best
cell has no |z| > 2; otherwise INADEQUATE AT <targets>. Adequacy does not change the ranking.

THE CLEAR RULE (the caller's verdict may use it): the top family is CLEAR when its point posterior is at least .5 and
its P(top) is at least .8; otherwise LEADING, NOT CLEAR.

KNOWN-ANSWER CHECK (`selftest`, run by `python3 diag/rival_score.py --selftest` and by any caller before it reads real
records): four synthetic families on six targets with seed noise. The planted family's cells sit on the published
values; the others miss by 1.5 sigma on two targets each, one of them with a three-cell grid whose middle cell equals the
plant on every target (so a flexible family that brackets the truth is not allowed to win outright by its best cell).
The planted family must have the top point posterior, a posterior of at least .5 and P(top) of at least .8; and a
fifth family identical to the plant must split the plant's share evenly (within .02), so equal evidence gives equal
probability. A caller adds its own plant on its real targets (`plant_family`): a family whose per-seed values are the
published values plus the real cells' seed noise, which must win against the real rivals.

    from rival_score import Target, score
    T = {"B6_novice": Target(0.789, (0.42**2 + 0.50**2) ** 0.5, "Kalyuga et al. 2001; known_answers.PUBLISHED")}
    res = score({"H0": ["rel_0"], "M1B": ["B05", "B1", "B2"]}, values, T, n_boot=2000, seed=0)
    # values[cell][target] = per-seed list, aligned by seed position across cells
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Target:
    mu: float
    sigma: float
    basis: str = ""


def band_target(lo: float, hi: float, basis: str = "") -> Target:
    """A band read as +-2 sigma around its centre (a convention; say so when used)."""
    return Target((lo + hi) / 2, (hi - lo) / 4, basis or f"band [{lo}, {hi}] read as +-2 sigma")


def ci_target(est: float, lo: float, hi: float, basis: str = "") -> Target:
    return Target(est, (hi - lo) / (2 * 1.959964), basis or f"{est} 95% CI [{lo}, {hi}]")


def _cell_stats(vals: dict, idx: dict | None):
    out = {}
    for t, v in vals.items():
        v = np.asarray(v, float)
        if idx is not None:
            v = v[idx[len(v)]]
        n = len(v)
        out[t] = (float(v.mean()), float(v.std(ddof=1) / math.sqrt(n)) if n > 1 else 0.0)
    return out


def _ll(m, s, tg: Target):
    sd = math.sqrt(tg.sigma ** 2 + s ** 2)
    return -0.5 * ((m - tg.mu) / sd) ** 2 - math.log(sd) - 0.5 * math.log(2 * math.pi)


def _logmeanexp(x):
    x = np.asarray(x, float)
    mx = x.max()
    return float(mx + np.log(np.mean(np.exp(x - mx))))


def _posterior(families, cell_ll, prior):
    ev = {f: _logmeanexp([cell_ll[c] for c in cells]) for f, cells in families.items()}
    lp = {f: ev[f] + math.log(prior[f]) for f in families}
    mx = max(lp.values())
    z = sum(math.exp(v - mx) for v in lp.values())
    return {f: math.exp(lp[f] - mx) / z for f in families}, ev


def _cell_lls(values, targets, idx):
    per = {}
    for c, vals in values.items():
        st = _cell_stats({t: vals[t] for t in targets}, idx)
        per[c] = {t: _ll(*st[t], targets[t]) for t in targets}
    return per


def score(families: dict, values: dict, targets: dict, n_boot: int = 2000, seed: int = 0, prior: dict | None = None,
          clear_post: float = 0.5, clear_top: float = 0.8) -> dict:
    """families: {family: [cell, ...]}; values: {cell: {target: per-seed list}}; targets: {target: Target}."""
    cells = sorted({c for cs in families.values() for c in cs})
    for c in cells:
        missing = set(targets) - set(values[c])
        assert not missing, f"cell {c} lacks targets {sorted(missing)}"
    prior = prior or {f: 1 / len(families) for f in families}
    assert abs(sum(prior.values()) - 1) < 1e-9 and set(prior) == set(families)
    vals = {c: values[c] for c in cells}
    per = _cell_lls(vals, targets, None)
    tot = {c: sum(per[c].values()) for c in cells}
    post, ev = _posterior(families, tot, prior)
    order = sorted(families, key=lambda f: -post[f])
    best = {f: max(families[f], key=lambda c: tot[c]) for f in families}
    st = {c: _cell_stats({t: vals[c][t] for t in targets}, None) for c in cells}
    z = {c: {t: (st[c][t][0] - targets[t].mu) / math.sqrt(targets[t].sigma ** 2 + st[c][t][1] ** 2) for t in targets}
         for c in cells}
    # bootstrap
    rng = np.random.default_rng(seed)
    lens = sorted({len(vals[c][t]) for c in cells for t in targets})
    boots = {f: [] for f in families}
    top = {f: 0 for f in families}
    for _ in range(n_boot):
        idx = {n: rng.integers(0, n, n) for n in lens}
        pb = _cell_lls(vals, targets, idx)
        pt, _ = _posterior(families, {c: sum(pb[c].values()) for c in cells}, prior)
        for f in families:
            boots[f].append(pt[f])
        top[max(pt, key=pt.get)] += 1
    fam = {}
    for f in families:
        b = np.asarray(boots[f])
        fam[f] = {"posterior": post[f], "boot_2.5": float(np.quantile(b, .025)), "boot_50": float(np.quantile(b, .5)),
                  "boot_97.5": float(np.quantile(b, .975)), "p_top": top[f] / n_boot, "log_evidence": ev[f],
                  "best_cell": best[f], "best_cell_loglik": tot[best[f]],
                  "best_cell_z": z[best[f]], "best_cell_misses": [t for t in targets if abs(z[best[f]][t]) > 2]}
    f1, f2 = order[0], (order[1] if len(order) > 1 else None)
    drivers = None
    if f2 is not None:
        drivers = {t: per[best[f1]][t] - per[best[f2]][t] for t in targets}
    loo = {}
    for t in targets:
        tt = {k: v for k, v in targets.items() if k != t}
        pt, _ = _posterior(families, {c: sum(per[c][k] for k in tt) for c in cells}, prior)
        loo[t] = {"top": max(pt, key=pt.get), f"posterior_{f1}": pt[f1]}
    clear = post[f1] >= clear_post and top[f1] / n_boot >= clear_top
    return {"order": order, "families": fam, "top": f1, "runner_up": f2, "clear": clear,
            "adequate": not fam[f1]["best_cell_misses"], "drivers_top_vs_runner_up": drivers, "leave_one_out": loo,
            "cell_loglik": per, "cell_total_loglik": tot, "cell_z": z, "n_boot": n_boot,
            "targets": {t: {"mu": v.mu, "sigma": v.sigma, "basis": v.basis} for t, v in targets.items()},
            "prior": prior}


def plant_family(values: dict, targets: dict, like_cell: str, name: str = "PLANT") -> dict:
    """A planted rival on real targets: per-seed values = the published value + the seed noise of `like_cell` (its
    per-seed deviations from its own mean), so its seed SE is a real cell's. It must win (the caller's floor)."""
    out = {}
    for t, tg in targets.items():
        v = np.asarray(values[like_cell][t], float)
        out[t] = list(tg.mu + (v - v.mean()))
    return {name: out}


def selftest(verbose: bool = False) -> dict:
    rng = np.random.default_rng(12345)
    T = {f"t{i}": Target(float(rng.normal(0, .5)), float(rng.uniform(.1, .4))) for i in range(6)}
    n = 10

    def cell(shift):
        return {t: list(tg.mu + shift.get(t, 0.0) + rng.normal(0, .04, n)) for t, tg in T.items()}

    s = 1.5
    tk = list(T)
    values = {"P": cell({}),
              "A1": cell({tk[0]: s * T[tk[0]].sigma, tk[1]: s * T[tk[1]].sigma}),
              "B1": cell({tk[2]: -s * T[tk[2]].sigma, tk[3]: s * T[tk[3]].sigma}),
              "B2": cell({}),  # the flexible family's middle cell sits on the truth
              "B3": cell({tk[2]: s * T[tk[2]].sigma, tk[3]: -s * T[tk[3]].sigma}),
              "C1": cell({tk[4]: s * T[tk[4]].sigma, tk[5]: -s * T[tk[5]].sigma})}
    fams = {"PLANT": ["P"], "A": ["A1"], "B": ["B1", "B2", "B3"], "C": ["C1"]}
    r = score(fams, values, T, n_boot=500, seed=1)
    ok1 = r["top"] == "PLANT" and r["families"]["PLANT"]["posterior"] >= .5 and r["families"]["PLANT"]["p_top"] >= .8
    values2 = dict(values, Q=values["P"])
    r2 = score(dict(fams, TWIN=["Q"]), values2, T, n_boot=200, seed=1)
    ok2 = abs(r2["families"]["PLANT"]["posterior"] - r2["families"]["TWIN"]["posterior"]) <= .02
    res = {"plant_top": r["top"], "plant_posterior": r["families"]["PLANT"]["posterior"],
           "plant_p_top": r["families"]["PLANT"]["p_top"], "flexible_family_posterior": r["families"]["B"]["posterior"],
           "twin_split": [r2["families"]["PLANT"]["posterior"], r2["families"]["TWIN"]["posterior"]],
           "pass": bool(ok1 and ok2)}
    if verbose:
        print(res)
    return res


if __name__ == "__main__":
    import sys
    if "--selftest" in sys.argv:
        r = selftest(verbose=True)
        sys.exit(0 if r["pass"] else 1)
