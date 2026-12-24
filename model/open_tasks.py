"""
Open and wicked tasks (v6d; V6-DESIGN.md parts N and W; review K2), run on the learners a year of
`world.py` produced.

An open task is N design choices scored against G goals; each goal depends on each choice together with
K others (an NK landscape, Levinthal 1997). A well-structured task has G = 1, K = 0; a wicked one G = 3,
K = 3, so no solution is best for every goal. A learner knows a choice with chance equal to their share
of limit on the component it draws on (two of the ten draw on another domain); known choices are judged
correctly, unknown ones with noise that falls with capacity. Each step is a local change or, with chance
set by an exploration temperature, a jump of three choices; a change is kept when it looks better.
The temperature combines a trait (one value per learner, its own random stream), mastery goals (up),
performance-avoidance (down) and entrenchment: a familiar adequate route suppresses exploration more
the better the learner knows it, except at the very top (Bilalic et al. 2008). Raters weight the goals
by Dirichlet(RATER_ALPHA) and add noise.

v7g: the number of candidates a learner generates is STEPS x exp(GEN_B x capacity) (processing speed sets
how many ideas come; K2 section 2).
"""
from __future__ import annotations

import numpy as np

import world as W

N_CHOICE, JUMP = 10, 3
EXP0, EXP_MAP, EXP_PAV, ENT = -1.5, 0.5, 0.5, 2.5
NOISE0, NOISE_B = 0.08, 0.5
RATER_ALPHA, RATER_SD = 2.0, 0.02
ACCEPT_Q = 0.80  # an acceptable solution is in the top 20% of the landscape
GEN_B = 0.3


def landscape(rng, G, K):
    nb = [[np.r_[i, rng.choice(np.delete(np.arange(N_CHOICE), i), K, replace=False)] for i in range(N_CHOICE)]
          for _ in range(G)]
    f = rng.random((G, N_CHOICE, 2 ** (K + 1)))
    return {"G": G, "K": K, "nb": nb, "f": f}


def values(land, X):
    """Value of each solution (rows of X) for each goal: (n, G)."""
    X = np.atleast_2d(X)
    out = np.zeros((len(X), land["G"]))
    pw = 2 ** np.arange(land["K"] + 1)
    for g in range(land["G"]):
        for i in range(N_CHOICE):
            out[:, g] += land["f"][g, i, X[:, land["nb"][g][i]] @ pw]
    return out / N_CHOICE


def all_values(land):
    X = (np.arange(2 ** N_CHOICE)[:, None] >> np.arange(N_CHOICE)) & 1
    return X, values(land, X).mean(1)


def learner_state(w, seed):
    n = W.N_LEARNERS
    L = w.limit()
    comp_map = np.r_[[W.comp(W.MATHS, q) for q in range(W.PER_DOMAIN)], W.comp(W.SCIENCE, 2), W.comp(W.SCIENCE, 5)]
    frac = np.clip(w.theta[:, comp_map] / L[:, comp_map], 0, 1)
    level = (w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 7) + 1] / L[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 7) + 1]).mean(1)
    z = (level - level.mean()) / level.std()
    g = W.goals(w, np.arange(n), W.MATHS)
    trait = np.random.default_rng(seed + 77).normal(size=n)
    return {"frac": frac, "z": z, "b": w.b, "g": g, "trait": trait}


def search(st, land, rng, steps=40, start=None, entrench=False, idx=None):
    """Every learner (or idx) searches the landscape. Returns final solutions, best true value found,
    distinct acceptable solutions visited, and the visited set's best flag per learner."""
    idx = np.arange(len(st["z"])) if idx is None else idx
    n = len(idx)
    know = rng.random((n, N_CHOICE)) < st["frac"][idx]
    noise = NOISE0 * np.exp(-NOISE_B * st["b"][idx])
    z = st["z"][idx]
    ent = ENT / (1 + np.exp(-2 * z)) * (1 - 1 / (1 + np.exp(-6 * (z - 1.3)))) if entrench else 0.0
    temp = 1 / (1 + np.exp(-(EXP0 + st["trait"][idx] + W.GOAL_SCALE * (EXP_MAP * st["g"][idx, W.MAP]
                                                                        - EXP_PAV * st["g"][idx, W.PAV]) - ent)))
    X = rng.integers(0, 2, size=(n, N_CHOICE)) if start is None else np.tile(start, (n, 1))
    _, allv = all_values(land)  # every solution's value: a solution's row is read off by its bits, not worked out again
    bit = 1 << np.arange(N_CHOICE)
    v = allv[X @ bit]
    best = v.copy()
    accept = np.quantile(allv, ACCEPT_Q)
    seen = [set() for _ in range(n)]
    for j in np.flatnonzero(v >= accept):
        seen[j].add(X[j].tobytes())
    my_steps = np.round(steps * np.exp(GEN_B * st["b"][idx])).astype(int)
    for t_ in range(int(my_steps.max())):
        live = t_ < my_steps
        jump = rng.random(n) < temp
        k_flip = np.where(jump, JUMP, 1)
        flips = np.zeros((n, N_CHOICE), bool)
        flips[np.repeat(np.arange(n), k_flip),
              np.concatenate([rng.choice(N_CHOICE, k, replace=False) for k in k_flip.tolist()])] = True
        Y = X ^ flips
        unknown_flipped = (flips & ~know).sum(1)
        vy = allv[Y @ bit]
        seen_better = live & (vy - v + noise * np.sqrt(unknown_flipped) * rng.normal(size=n) > 0)
        X = np.where(seen_better[:, None], Y, X)
        v = np.where(seen_better, vy, v)
        best = np.maximum(best, v)
        for j in np.flatnonzero(seen_better & (v >= accept)):
            seen[j].add(X[j].tobytes())
    return X, best, np.array([len(s) for s in seen]), v


def routine(land, rng):
    """A familiar adequate route: greedy local search from a fixed start, stopping at the first optimum."""
    x = np.zeros(N_CHOICE, int)
    while True:
        cands = np.tile(x, (N_CHOICE, 1))
        cands[np.arange(N_CHOICE), np.arange(N_CHOICE)] ^= 1
        cv = values(land, cands).mean(1)
        if cv.max() <= values(land, x).mean(1)[0]:
            return x
        x = cands[cv.argmax()]


def logistic_fit(x, y, iters=50):
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.zeros(2)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ beta))
        Wd = p * (1 - p) + 1e-9
        beta += np.linalg.solve(X.T @ (X * Wd[:, None]) + 1e-6 * np.eye(2), X.T @ (y - p))
    return beta


def rater_components(scores):
    """(ms_e, var_p) of a learners x raters score matrix (one facet, crossed): the pieces raters_needed divides."""
    n, r = scores.shape
    pm, rm, gm = scores.mean(1), scores.mean(0), scores.mean()
    ms_p = r * ((pm - gm) ** 2).sum() / (n - 1)
    resid = scores - pm[:, None] - rm[None, :] + gm
    ms_e = (resid ** 2).sum() / ((n - 1) * (r - 1))
    return ms_e, (ms_p - ms_e) / r


def raters_needed(scores):
    """Raters needed for G >= .80 from a learners x raters score matrix (one facet, crossed)."""
    n, r = scores.shape
    pm, rm, gm = scores.mean(1), scores.mean(0), scores.mean()
    ms_p = r * ((pm - gm) ** 2).sum() / (n - 1)
    resid = scores - pm[:, None] - rm[None, :] + gm
    ms_e = (resid ** 2).sum() / ((n - 1) * (r - 1))
    var_p = max((ms_p - ms_e) / r, 1e-12)
    return float(4 * ms_e / var_p)


def wicked_pooled(finals, seed):
    """NWi_wicked_pooled: raters needed for G >= .8, over 50 ten-rater panels on each (landscape, final solutions) pair, as the
    ratio of the summed components. NaN when learners' scores do not differ beyond the raters' error."""
    prng = np.random.default_rng(seed + 6499)
    se_, vp_ = 0.0, 0.0
    for land_, X_ in finals:
        v_ = values(land_, X_)
        for _ in range(50):
            rt_ = prng.dirichlet(np.full(3, RATER_ALPHA), size=10)
            e_, p_ = rater_components(v_ @ rt_.T + prng.normal(scale=RATER_SD, size=(len(X_), 10)))
            se_, vp_ = se_ + e_, vp_ + p_
    return float(4 * se_ / vp_) if vp_ > 1e-12 else float("nan")


def run(w, seed):
    rng = np.random.default_rng(seed + 6400)
    st = learner_state(w, seed)
    out = {}
    # NW-a and NW-i: wicked tasks from random starts
    hits, finals_w, finals_s, finals_all = [], [], [], []
    for t in range(4):
        land = landscape(rng, 3, 3)
        X, best, nh, _ = search(st, land, rng)
        hits.append(nh)
        finals_all.append((land, X))
        if t == 0:
            finals_w = (land, X)
    h = np.mean(hits, 0)
    out["NWa_r"] = float(np.corrcoef(st["b"], h)[0, 1])
    out["NWa_hits"] = float(h.mean())
    raters = rng.dirichlet(np.full(3, RATER_ALPHA), size=10)
    land, X = finals_w
    sc = values(land, X) @ raters.T + rng.normal(scale=RATER_SD, size=(len(X), 10))
    out["NWi_wicked"] = raters_needed(sc)
    # D0039: the same quantity pooled over all four wicked landscapes already searched and 50 ten-rater panels each,
    # as the ratio of summed components, on its own stream so no other key moves. NWi_wicked reads one landscape and
    # one panel, which set most of its run-to-run variance (untrusted-emulator investigation, 1 Dec 2026).
    out["NWi_wicked_pooled"] = wicked_pooled(finals_all, seed)
    land1 = landscape(rng, 1, 0)
    X1, _, _, _ = search(st, land1, rng)
    sc1 = values(land1, X1) @ np.ones((1, 10)) + rng.normal(scale=RATER_SD, size=(len(X1), 10))
    out["NWi_structured"] = raters_needed(sc1)
    # NW-c: Einstellung, familiar route present vs absent (half the learners each), over landscapes
    found = {True: [], False: []}
    zs = {True: [], False: []}
    for t in range(4):
        land = landscape(rng, 3, 3)
        Xall, allv = all_values(land)
        top = allv.max()
        r0 = routine(land, rng)
        half = rng.random(len(st["z"])) < 0.5
        for present in (True, False):
            idx = np.flatnonzero(half == present)
            # same position either way; only familiarity with the route differs (harness decision taken
            # after a smoke test, before any registered run: a random start for "absent" confounded
            # position with entrenchment)
            _, best, _, _ = search(st, land, rng, start=r0, entrench=present, idx=idx)
            found[present].append(best >= top - 1e-12)
            zs[present].append(st["z"][idx])
    fp, fa = np.concatenate(found[True]).astype(float), np.concatenate(found[False]).astype(float)
    zp, za = np.concatenate(zs[True]), np.concatenate(zs[False])
    bp, ba = logistic_fit(zp, fp), logistic_fit(za, fa)
    # Undefined, not infinite, when the entrenched arm's logistic slope is not positive: the gap is read in units of that
    # slope (SD of z per logit), so a flat or reversed slope gives no scale. It was inf in 868 of 2,328 wave-1 runs (37%),
    # the only statistic ever infinite there; NaN is how every other statistic says "undefined", and the emulators drop it.
    out["NWc_gap_sd"] = float((ba[0] - bp[0]) / bp[1]) if bp[1] > 1e-6 else float("nan")
    out["NWc_find_present"], out["NWc_find_absent"] = float(fp.mean()), float(fa.mean())
    topp, topa = zp >= np.quantile(zp, 0.9), za >= np.quantile(za, 0.9)
    out["NWc_ratio_all"] = float(fp.mean() / max(fa.mean(), 1e-9))
    out["NWc_ratio_top"] = float(fp[topp].mean() / max(fa[topa].mean(), 1e-9))
    # NW-h: networks of copying within classes
    for name, (G, K) in (("wicked", (3, 3)), ("flat", (1, 0))):
        res = {"full": [], "groups": []}
        for c in np.unique(w.cls)[:30]:
            land = landscape(rng, G, K)
            m = np.flatnonzero(w.cls == c)
            for net in ("full", "groups"):
                r_ = np.random.default_rng(seed * 1000 + int(c))
                X = r_.integers(0, 2, size=(len(m), N_CHOICE))
                v = values(land, X).mean(1)
                know = r_.random((len(m), N_CHOICE)) < st["frac"][m]
                noise = NOISE0 * np.exp(-NOISE_B * st["b"][m])
                group = np.arange(len(m)) % 5
                traj = []
                for rnd in range(30):
                    if net == "groups" and rnd % 5 == 4:
                        group = r_.permutation(group)
                    for j in range(len(m)):
                        peers = np.arange(len(m)) if net == "full" else np.flatnonzero(group == group[j])
                        bj = peers[v[peers].argmax()]
                        if v[bj] > v[j] and r_.random() < 0.8:
                            X[j], v[j] = X[bj].copy(), v[bj]
                        else:
                            y = X[j].copy()
                            bit = r_.integers(N_CHOICE)
                            y[bit] ^= 1
                            vy = values(land, y).mean(1)[0]
                            if vy - v[j] + noise[j] * (not know[j, bit]) * r_.normal() > 0:
                                X[j], v[j] = y, vy
                    traj.append(v.mean())
                res[net].append(traj)
        full, grp = np.mean(res["full"], 0), np.mean(res["groups"], 0)
        out[f"NWh_{name}_early"] = float(full[4] - grp[4])
        out[f"NWh_{name}_late"] = float(full[29] - grp[29])
    return out


W.apply_overrides(globals(), "open_tasks")
