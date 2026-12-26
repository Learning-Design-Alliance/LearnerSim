"""E3's population prior, fitted until it settles: calibrate(prior_fit="settled", prior_level=...). An option; nothing
here runs by default.

The prior says how learners differ before E3 has seen their answers. Skill k has a mean mu_k, a loading W_k on the
learner's general level and a variance of its own D_k, so learners' spread on it is W_k^2 + D_k. e3_core.fit_dense, the
default, takes 40 steps from one start. It pulls each D_k toward the median D, and that median falls as they fall, so
where answers say little of a skill the spreads can still be moving when it stops. This fit changes three things.

  LEVEL  D_k is pulled toward the centre that maximises the pull's own penalty, a harmonic mean, held in place by a few
         pseudo-skills (SHARE per real one) at a fixed variance, `level`. Every step then climbs one objective.
         `level` is a guess at how much learners differ on a skill beyond their general level. It has no default: where
         answers say little it moves the result, so whoever calls the fit chooses it, and says which.
  STOP   Steps go on until the distance left to go is under TOL, or NotSettled is raised after CAP steps. No number is
         returned that has not settled. Steps are taken in pairs and extended along their own direction (SQUAREM,
         Varadhan & Roland 2008), the extension kept only where the objective is no lower.
  PEAKS  Some skills have two answers that both hold: a large variance of their own, or a small one with a stronger
         loading. The fit runs from a low and a high start and keeps the higher objective. Every skill is then scanned
         for another peak with the others held fixed, and each promising one is climbed from with all skills free.

A skill with fewer than MIN_CELLS learners is left out of the fit and takes the others' typical values, so it cannot
move them. One general level only (r = 1).
"""
from __future__ import annotations

import numpy as np

import e3_core as GS

SHARE = 0.025                        # pseudo-skills at `level` per real skill
TOL, CAP = 1e-7, 3000                # the distance left to go at which a climb ends, and the steps it is allowed
STARTS = ((0.5, 0.25), (1.5, 2.0))   # low and high: times e3_core.prior_start's loadings and variances
GRID_D = np.linspace(np.log(GS.D_LO), np.log(GS.D_HI), 16)   # the scan's grid: log variances
GRID_W = np.linspace(-0.6, 2.4, 13)                          # and loadings
SLACK = 1.0                          # a grid point is not a peak: it may lie this far below the one it leads to
RISE, ROUNDS = 1e-6, 50              # how much higher a better peak must be, and the better peaks allowed


class NotSettled(RuntimeError):
    """The fit was still moving, or still finding better peaks, at its limit."""


def centre(D, level) -> float:
    """What each D_k is pulled toward: the harmonic mean of the skills' variances and the pseudo-skills' (level)."""
    n0 = SHARE * len(D)
    return (len(D) + n0) / (np.sum(1 / D) + n0 / level)


def objective(cl, x, level) -> float:
    """What the fit climbs: the cells' marginal log likelihood, and the pulls on W and D. x: mu, W, log D, end to end."""
    K = cl["K"]
    mu, W, D = x[:K], x[K:-K], np.exp(x[-K:])
    c = centre(D, level)
    pull = np.log(c / D).sum() - (c / D).sum() + SHARE * K * (np.log(c / level) - c / level)
    return float(GS._estep_dense(cl, W[:, None], D, mu)[2] - ((W - W.mean()) ** 2).sum() / (2 * GS.TAU_W ** 2)
                 + 0.5 * GS.D_PSEUDO * pull)


def _step(cl, x, level):
    K = cl["K"]
    mu, W, D, _ = GS.prior_step(cl, x[:K], x[K:-K][:, None], np.exp(x[-K:]), np.zeros(K, bool), lambda D: centre(D, level))
    return np.concatenate([mu, W[:, 0], np.log(D)])


def _judged(x, K):
    """What the stop is judged on: every mean, loading and log spread."""
    return np.concatenate([x[:-K], np.log(x[K:-K] ** 2 + np.exp(x[-K:]))])


def _climb(cl, x, level):
    """From x to the top of its hill: (the top, the steps taken)."""
    K, n = cl["K"], 0
    while n < CAP:
        one = _step(cl, x, level)
        two = _step(cl, one, level)
        n += 2
        d, e = one - x, two - one
        a = np.abs(_judged(one, K) - _judged(x, K)).max()
        b = np.abs(_judged(two, K) - _judged(one, K)).max()
        if b < a and b * b / (a - b) < TOL or b < 1e-10:     # the rest of a geometric series whose last terms are a, b
            return two, n
        far = min(-np.linalg.norm(d) / max(np.linalg.norm(e - d), 1e-300), -1.0)
        on = x - 2 * far * d + far ** 2 * (e - d)
        on[-K:] = np.clip(on[-K:], np.log(GS.D_LO), np.log(GS.D_HI))
        on = _step(cl, on, level)
        n += 1
        x = on if objective(cl, on, level) >= objective(cl, two, level) else two
    raise NotSettled(f"the population prior did not settle in {CAP} steps (prior_fit=None is the fixed number of steps)")


def _scan(cl, x, level):
    """Each skill's best other place, all other skills held where they are. A learner has one cell a skill, so given the
    learner's level as the OTHER skills tell it, a skill's part of the objective is a sum over its own cells. Returns the
    gain of the best grid point whose variance is at least e times larger or smaller, and that point (mu, W, log D)."""
    K, k, l, v = cl["K"], cl["k"], cl["l"], 1 / cl["J"]
    mu, W, D = x[:K], x[K:-K], np.exp(x[-K:])
    om = 1 / (D[k] + v)
    prec = 1 + np.bincount(l, W[k] ** 2 * om, cl["nl"])
    h = np.bincount(l, W[k] * om * (cl["y"] - mu[k]), cl["nl"])
    P = 1 / (prec[l] - W[k] ** 2 * om)                       # the general level without this skill
    m = P * (h[l] - W[k] * om * (cl["y"] - mu[k]))
    c, wbar = centre(D, level), W.mean()

    def part(w, d, mean=None):
        s = d[k] + v + w[k] ** 2 * P
        r = cl["y"] - w[k] * m
        u = np.bincount(k, r / s, K) / np.maximum(np.bincount(k, 1 / s, K), 1e-300) if mean is None else mean
        return (-0.5 * np.bincount(k, np.log(s) + (r - u[k]) ** 2 / s, K) - (w - wbar) ** 2 / (2 * GS.TAU_W ** 2)
                - 0.5 * GS.D_PSEUDO * (np.log(d) + c / d)), u
    now, best, where = part(W, D, mu)[0], np.full(K, -np.inf), np.zeros((3, K))
    for ld in GRID_D:
        far = np.abs(ld - x[-K:]) >= 1
        for w in GRID_W:
            q, u = part(np.full(K, w), np.full(K, np.exp(ld)))
            on = far & (q > best)
            best[on], where[:, on] = q[on], np.stack([u, np.full(K, w), np.full(K, ld)])[:, on]
    return best - now, where


def _fit(cl, level, starts):
    """The highest peak found, and what it took."""
    K, tops, steps, tried, better = cl["K"], [], 0, 0, 0
    mu, W, D = GS.prior_start(cl, 1, np.zeros(K, bool))
    for w, d in starts:
        top, n = _climb(cl, np.concatenate([mu, w * W[:, 0], np.log(np.clip(d * D, GS.D_LO, GS.D_HI))]), level)
        tops.append(top)
        steps += n
    best = max(tops, key=lambda x: objective(cl, x, level))
    while True:
        gain, where = _scan(cl, best, level)
        for j in [j for j in np.argsort(-gain) if gain[j] > -SLACK]:
            y = best.copy()
            y[[j, K + j, 2 * K + j]] = where[:, j]
            y, n = _climb(cl, y, level)
            steps, tried = steps + n, tried + 1
            if objective(cl, y, level) > objective(cl, best, level) + RISE:
                best, better = y, better + 1
                break
        else:
            return best, {"steps": steps, "peaks_tried": tried, "better_peaks": better,
                          "objective": objective(cl, best, level)}
        if better >= ROUNDS:
            raise NotSettled(f"the population prior was still finding a better peak after {ROUNDS} of them")


def settled_prior(cl, level, starts=STARTS, log=None):
    """The population prior on cells (e3_core.cells), fitted until it settles: (Prior, what it did). level: the
    pseudo-skills' variance (above), from D_LO to D_HI. starts: (loading,
    variance) factors on e3_core.prior_start's values, each a number or one per fitted skill; the answer should not
    depend on them (checks/test_e3_settled_prior.py)."""
    if not (isinstance(level, (int, float, np.number)) and GS.D_LO <= level <= GS.D_HI):
        raise ValueError(f"prior level {level!r}: a variance from {GS.D_LO} to {GS.D_HI}")
    K, k = cl["K"], cl["k"]
    fitted = np.bincount(k, None, K) >= GS.MIN_CELLS
    if not fitted.any():                                     # every skill is thin: fit them all
        fitted[:] = True
    on, new, n = fitted[k], np.cumsum(fitted) - 1, int(fitted.sum())
    x, did = _fit({**cl, **{f: cl[f][on] for f in ("l", "y", "J")}, "k": new[k[on]], "K": n}, level, starts)
    mu, W, D = x[:n], x[n:-n], np.exp(x[-n:])
    out = np.full(K, np.median(mu)), np.full(K, W.mean()), np.full(K, centre(D, level))
    for a, b in zip(out, (mu, W, D)):
        a[fitted] = b
    if log:
        log(f"  population prior: settled at level {level} in {did['steps']} steps; {did['peaks_tried']} other peaks tried, "
            f"{did['better_peaks']} better")
    return GS.Prior("dense", out[0], out[2], W=out[1][:, None], name="dense r=1"), did
