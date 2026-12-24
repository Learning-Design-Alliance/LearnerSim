"""Mastery-claim readers: E3's claim read on a continuous domain curve, and LAPSE-RLC for unannounced claims.

A reader turns E3's claim-time posterior on a component's state, S ~ N(s, v) on E3's state (logit) scale, into a
mastery claim about the component's domain score. It never changes a simulated learner or E3's posterior: it reads them.

THE CLAIM POLICY (what a scoped mastery claim says; formal/README.md premises P2, P3 and P5)
  Target     the domain score f_k(S): the probability of success on a fresh task drawn from component k's aligned task
             pool, done independently. The claim is about the learner's typical day: the transient parts of the learner
             state (the day's state, engagement, daily noise) at their stationary distribution, not the claim day's.
             A simulator truth that checks a claim is defined the same way (CLAIM_TARGET).
  Rule       a claim is issued when P(D >= c) >= tau, c = CUT (.80) and tau = TAU (.95), and the component has at
             least one answer. For E3's claim D = f_k(S) and, f_k being continuous and non-decreasing, the rule
             holds exactly when f_k(q) >= c at the posterior's lower quantile q = s + sd Phi^-1(1 - tau) (formal
             ClaimQuantile). The crossing r = inf{x : f_k(x) >= c} is solved on the continuous curve; no fixed grid
             is inverted anywhere.
             A decision within REVIEW_BAND of its threshold is returned as unresolved (send it to review), never as
             issued or withheld.
  Interval   a claim leads with the domain score's central credible interval on the probability scale, at the level
             that matches tau (one-sided .95 prints the 90% central interval), so a claim is issued exactly when the
             interval's lower edge clears c. It is always a credible interval, never a confidence interval. It is
             computed from E3's posterior alone and assumes it: a normal distribution on E3's state (logit) scale. The
             uncertainty budget's other layers are reported beside a claim, not folded in here.
  Condition  every claim names its task condition. "announced": the task says which component it calls for, as a
             lesson's own exercises do. "unannounced": the learner must choose the procedure. The unannounced claim is
             the default and the goal; an announced claim is legitimate but narrower and says so. An unannounced claim
             may be read from evidence that is mostly announced only through a model that predicts unannounced
             performance and has been checked for calibration (P4) on unannounced truth: LAPSE-RLC below.

THE READERS (the switch CLAIM_READER, default "lapse-rlc" (D0075); read_claims(reader=...) overrides it per call)
  "e3"         E3's claim as flown: D = f_k(S), from every answer. Its condition is "announced": E3's posterior mixes
               the cued answers of the lesson with the rest, and nothing in it predicts a confusion of procedures.
  "lapse-rlc"  LAPSE-RLC, an unannounced claim (the default). On a cell whose component has a taught neighbour
               (nb >= 1) the learner may choose a neighbour's procedure: D = (1 - pi) f_k(S) + pi phi_k, phi_k the
               curve's floor (a confused answer scores at the floor), with a logit-normal lapse per cell independent
               of S,
                   logit pi = x' theta + sigma e,  e ~ N(0, 1),
               x = [1, nb2, NEW, OLD, LI, CI, lnu, lnn] (lapse_features), and
                   mass = E_pi P(f_k(S) >= (c - pi phi_k) / (1 - pi)),
               on LAPSE_RLC["nodes"] equal-probability nodes of e. On a cell with no taught neighbour (nb = 0) the two
               conditions are one task, and the claim is E3's own decision, byte for byte.

THE ISSUE RULE (the switch ISSUE_RULE, default "any"; read_claims(issue_rule=...) overrides it per call)
  "any"         a claim is issued at every read where the policy's rule holds. This is the reader as it was.
  "new-answer"  a claim withheld at a read is not issued at a later read until the learner answers on that component
                again. E3's evidence fades toward the population prior while its count of practice does not, so a
                learner whose estimate is below the prior mean drifts up with time alone and can cross the cut with no
                new answer. This rule refuses those claims. Nothing else about a read changes: its mass, its interval
                and every claim that has held since the last answer are the reader's own, so a refused claim can have
                an interval that clears c.
  One flag per learner and component carries the rule: set by a read that withholds the claim, cleared by the next
  answer. The caller keeps the flags between calls (read_claims returns them as "held" and takes them back). The rule
  acts only between reads, so it does nothing for a caller who reads once. Two limits. It looks at answers on the
  component itself, so a claim that rises because of answers on other components is refused too. And it can only remove
  claims, so it also refuses some that are true.

LAPSE-RLC's features (per cell, from data available at the claim: answer counts and E3's posteriors; never a truth)
  rec    days since the component stopped being taught (-1 while it is being taught). NEW = 1 when 0 <= rec <= N,
         OLD = 1 when rec > N (being taught is the reference). nb2 = 1 when both in-domain neighbours are taught.
  LI     the learner's lapse index on the claim day, pooled toward the cohort: (E_l - pbar U_l) / (U_l + m_learner),
         E_l the learner's unannounced errors on every component before the claim, U_l their unannounced answers, pbar
         the cohort's unannounced error rate that day (0 only when the whole cohort has no unannounced answer that
         day); LI is 0 for a learner with no unannounced answer. Its fitted coefficient is negative (-0.89): with the
         other inputs fixed, a learner with more unannounced errors than the cohort gets a smaller lapse. LI counts
         raw errors, so it mostly indexes a weaker learner (lower E3 skill), and the fit uses it in place of a skill
         term the model lacks. It is not a learner lapse trait: the world's own lapse rises with LI. On the fit's own
         worlds the term moves few claims, and every claim it adds meets the cut (research programme study
         claim-lapse-recency, note on LI's sign, 11 Dec 2026).
  CI     the component's confusability index on the claim day, pooled over the cohort's learners on k and its in-domain
         neighbours: (O - X) / (G + m_component), O the unannounced errors, X = sum n_u (1 - f_k(s)) the errors expected
         with no lapse, G = sum n_u max(f_k(s) - phi_k, 0), f_k(s) at each learner's posterior mean.
  lnu    log(1 + n_u), the learner's unannounced answers on k; lnn = log(1 + their unannounced answers on k's taught
         neighbours).
  The component term reads other learners' unannounced errors on the same pair, so the cohort passed in must be one
  cohort working the same components at the same time.

WHERE LAPSE-RLC COMES FROM (research programme study claim-lapse-recency, 8 Dec 2026). Fitted by maximum likelihood of
the unannounced domain truth (400 fresh unannounced tasks per cell) on simulated worlds of LearnerSim as merged at
pull request #426 (4 Dec 2026), in the mastery-claim set-up: 600 evaluation learners a world, domains of eight
components in a chain, each taught for 45 days in order, claim days 30 to 180; N chosen from {1, 15, 30, 45, 60,
90} by likelihood. Read once on fresh worlds, it held P4 on unannounced truth at tolerance .05 on first crossings, on
the first crossings with a taught neighbour and on a fixed-day read, where E3's claim read as unannounced
over-promised. That read used N = 1, picked from fits that had not converged; refitted from several starts with a
convergence check, every N converges and the likelihood picks N = 45, the fit below (11 Dec 2026; D0075's note). On
the same read worlds, re-computed (not a new reading), N = 45 also holds P4, with slightly fewer claims. It is conservative and narrow: few taught-neighbour claims, nearly all on the component being taught.
Its coefficients hold for domains shaped like the fit's (at most two in-domain neighbours, nb in {0, 1, 2});
lapse_features refuses nb > 2. A different curriculum or cohort is a new fit, and P4 is to be checked there.

    import claim_reader as CR
    dom = CR.Domain4PL(a, b, c, d)                       # component k's practice items, E3's calibrated 4PL
    r = CR.decide(dom, mean, var, n, cut=.80, tau=.95)   # E3's claim: {"mass", "issue", "unresolved", "margin", ...}
    out = CR.read_claims(cells, curves, neighbours)      # every cell, under CLAIM_READER; see read_claims

    python3 model/claim_reader.py --self-test
"""
from __future__ import annotations

import math
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, logit
from scipy.stats import norm

# The switch: which reader read_claims uses when a call names none (D0075: LAPSE-RLC, an unannounced claim). "e3"
# gives every claim as E3 issues it, named as an announced claim.
CLAIM_READER = "lapse-rlc"
READERS = ("e3", "lapse-rlc")
CONDITION = {"e3": "announced", "lapse-rlc": "unannounced"}
CLAIM_TARGET = "domain score on a typical day (transient state at its stationary distribution), independent work"
INTERVAL_NOTE = ("central credible interval on the probability scale at level 2 tau - 1, from E3's posterior, assumed "
                 "normal on E3's state (logit) scale")
CUT, TAU = 0.80, 0.95
ISSUE_RULE = "any"                       # off: every read stands on its own. "new-answer": see THE ISSUE RULE
ISSUE_RULES = ("any", "new-answer")
REVIEW_BAND = 1e-12

# LAPSE-RLC as fitted (claim-lapse-recency; see the docstring). theta follows FEATURES.
FEATURES = ("one", "nb2", "NEW", "OLD", "LI", "CI", "lnu", "lnn")
LAPSE_RLC = {
    "N": 45,
    "theta": (-2.623819263007303, 1.3617780074288004, 0.009311053724602756, -0.610241935729853,
              -0.8870724272281741, 6.266103409234998, -0.2996862636796487, -0.25153585466864475),
    "sigma": 0.561109192991214,
    "m_learner": 10.0,
    "m_component": 30.0,
    "nodes": 100,
}


# ------------------------------------------------------------------------------------------------ the domain curves
class Domain4PL:
    """E3's domain curve: the equally weighted mean of monotone 4PL item curves c_i + (d_i - c_i) sigmoid(a_i (x -
    b_i)), a_i >= 0, 0 <= c_i <= d_i <= 1. Its range is (low, high), the means of the lower and upper asymptotes (an
    item with a_i = 0 or d_i = c_i is a constant). A crossing is solved inside a bracket that holds in exact arithmetic:
    with p = (cut - low) / (high - low), each active item reaches the fraction p of its amplitude at
    x_i = b_i + logit(p) / a_i, so f(min x_i) <= cut <= f(max x_i)."""

    def __init__(self, a, b, c, d):
        a, b, c, d = (np.asarray(x, float).ravel() for x in (a, b, c, d))
        if (not a.size or any(x.shape != a.shape or not np.isfinite(x).all() for x in (b, c, d))
                or not np.isfinite(a).all() or (a < 0).any() or (c < 0).any() or (c > d).any() or (d > 1).any()):
            raise ValueError("Domain4PL needs a non-empty monotone 4PL pool (a >= 0, 0 <= c <= d <= 1, finite)")
        self.a, self.b, self.c, self.d = a, b, c, d
        self.active = (a > 0) & (d > c)
        mid = (c + d) / 2
        self.low = float(np.where(self.active, c, mid).mean())
        self.high = float(np.where(self.active, d, mid).mean())
        self.attains_low = False          # the lower asymptote is approached, never reached

    def score(self, x):
        x = np.asarray(x, float)
        return (self.c + (self.d - self.c) * expit(self.a * (x[..., None] - self.b))).mean(-1)

    def slope(self, x):
        x = np.asarray(x, float)
        p = expit(self.a * (x[..., None] - self.b))
        return ((self.d - self.c) * self.a * p * (1 - p)).mean(-1)

    def crossing(self, cut: float) -> float:
        if cut <= self.low:
            return -math.inf
        if cut >= self.high:
            return math.inf
        z = logit((cut - self.low) / (self.high - self.low))
        cand = self.b[self.active] + z / self.a[self.active]
        lo, hi = float(cand.min()), float(cand.max())
        if lo == hi:
            return lo
        pad = 1e-10 * max(1.0, abs(lo), abs(hi))
        return float(brentq(lambda x: float(self.score(x)) - cut, lo - pad, hi + pad, xtol=1e-14, maxiter=500))

    def crossings(self, cuts) -> np.ndarray:
        """crossing() for an array of cuts at once: safeguarded Newton inside the same bracket (a bisection step
        whenever Newton leaves it), to a step of 1e-15 relative."""
        cuts = np.asarray(cuts, float)
        out = np.where(cuts <= self.low, -np.inf, np.where(cuts >= self.high, np.inf, np.nan))
        ix = np.flatnonzero(np.isnan(out.ravel()))
        if not ix.size:
            return out
        cu = cuts.ravel()[ix]
        z = logit((cu - self.low) / (self.high - self.low))
        cand = self.b[self.active][None, :] + z[:, None] / self.a[self.active][None, :]
        lo, hi = cand.min(1), cand.max(1)
        pad = 1e-10 * np.maximum(1.0, np.maximum(np.abs(lo), np.abs(hi)))
        lo, hi = lo - pad, hi + pad
        x = (lo + hi) / 2
        live = np.ones(len(x), bool)
        for _ in range(200):
            j = np.flatnonzero(live)
            if not j.size:
                break
            fx = self.score(x[j]) - cu[j]
            below = fx < 0
            lo[j] = np.where(below, x[j], lo[j])
            hi[j] = np.where(below, hi[j], x[j])
            d = self.slope(x[j])
            with np.errstate(divide="ignore", invalid="ignore"):
                xn = x[j] - fx / d
            ok = np.isfinite(xn) & (xn > lo[j]) & (xn < hi[j])
            xn = np.where(ok, xn, (lo[j] + hi[j]) / 2)
            done = (fx == 0) | (np.abs(xn - x[j]) <= 1e-15 * np.maximum(1.0, np.abs(x[j])))
            x[j] = np.where(fx == 0, x[j], xn)
            live[j[done]] = False
        flat = out.ravel()
        flat[ix] = x
        return flat.reshape(cuts.shape)


class PiecewiseLinear:
    """A curve rebuilt from stored points: np.interp, flat beyond the outermost points, made non-decreasing; its
    crossing is exact."""

    def __init__(self, xs, ys):
        xs, ys = np.asarray(xs, float).ravel(), np.asarray(ys, float).ravel()
        ok = np.isfinite(xs) & np.isfinite(ys)
        o = np.argsort(xs[ok], kind="stable")
        self.x, self.y = xs[ok][o], np.maximum.accumulate(ys[ok][o])
        if not self.x.size:
            raise ValueError("PiecewiseLinear needs at least one finite point")
        self.low, self.high = float(self.y[0]), float(self.y[-1])
        self.attains_low = True

    def score(self, x):
        return np.interp(np.asarray(x, float), self.x, self.y)

    def crossing(self, cut: float) -> float:
        return float(self.crossings(np.array([cut]))[0])

    def crossings(self, cuts) -> np.ndarray:
        cuts = np.asarray(cuts, float)
        out = np.where(cuts <= self.low, -np.inf, np.where(cuts > self.high, np.inf, np.nan))
        m = np.isnan(out)
        if m.any():
            cu = cuts[m]
            j = np.clip(np.searchsorted(self.y, cu, side="left"), 1, len(self.y) - 1)  # first knot with y >= cut
            x0, x1, y0, y1 = self.x[j - 1], self.x[j], self.y[j - 1], self.y[j]
            with np.errstate(divide="ignore", invalid="ignore"):
                out[m] = np.where(y1 <= y0, x1, x0 + (cu - y0) / (y1 - y0) * (x1 - x0))
        return out


# ------------------------------------------------------------------------------------------------ E3's claim
def decide(curve, mean, var, n=None, *, cut: float = CUT, tau: float = TAU, band: float = REVIEW_BAND) -> dict:
    """E3's claim decisions for cells read on one curve. n (answers on the component) gates eligibility at n >= 1."""
    mean, var = np.broadcast_arrays(np.asarray(mean, float), np.asarray(var, float))
    n = np.ones_like(mean) if n is None else np.broadcast_to(np.asarray(n, float), mean.shape)
    if not (0 < cut < 1 and 0 < tau < 1) or not np.isfinite(mean).all() or not np.isfinite(var).all() \
            or (var < 0).any() or not np.isfinite(n).all() or (n < 0).any():
        raise ValueError("decide: invalid cut, tau, posterior or answer count")
    sd = np.sqrt(var)
    root = curve.crossing(cut)
    margin = curve.score(mean + sd * norm.isf(tau)) - cut
    if root == -math.inf:
        mass = np.ones_like(mean)
    elif root == math.inf:
        mass = np.zeros_like(mean)
    else:
        mass = np.where(sd > 0, norm.sf((root - mean) / np.where(sd > 0, sd, 1.0)), (mean >= root).astype(float))
    eligible = n >= 1
    certain = cut <= curve.low
    never = cut > curve.high if curve.attains_low else cut >= curve.high      # a 4PL never reaches its top
    if certain:
        issue, unresolved = eligible.copy(), np.zeros_like(eligible)
    elif never:
        issue, unresolved = np.zeros_like(eligible), np.zeros_like(eligible)
    else:
        unresolved = eligible & (np.abs(margin) <= band)
        issue = eligible & (margin > band)
    return {"mass": mass, "issue": issue, "unresolved": unresolved, "margin": margin, "crossing": root}


def interval_e3(curve, mean, var, tau: float = TAU):
    """E3's claim interval: (f(s - z sd), f(s + z sd)), z = Phi^-1(tau); exact for the Gaussian posterior."""
    sd = np.sqrt(np.asarray(var, float))
    zt = norm.ppf(tau)
    return curve.score(np.asarray(mean, float) - zt * sd), curve.score(np.asarray(mean, float) + zt * sd)


# ------------------------------------------------------------------------------------------------ LAPSE-RLC
def _nodes(J):
    return norm.ppf((np.arange(J) + 0.5) / J)


def lapse_features(cells: dict, curves: dict, neighbours: dict, fit: dict = LAPSE_RLC) -> dict:
    """LAPSE-RLC's design columns (FEATURES order) for one cohort's cells.

    cells: equal-length arrays per claim cell (one learner, claim day and taught component): l, day, k (ints), s, v
    (E3's claim-time posterior), n_u, x_u (the learner's unannounced answers on k before the claim and how many were
    correct), nb (taught in-domain neighbours, 0 to 2), rec (days since k stopped being taught, -1 while taught).
    curves: component -> domain curve. neighbours: component -> its in-domain neighbour components. A neighbour's
    answers count when the learner has a cell for it on the same day (it is taught)."""
    l, day, k = (np.asarray(cells[x]).astype(np.int64) for x in ("l", "day", "k"))
    s = np.asarray(cells["s"], float)
    nu, xu = np.asarray(cells["n_u"], float), np.asarray(cells["x_u"], float)
    nb, rec = np.asarray(cells["nb"]).astype(np.int64), np.asarray(cells["rec"], float)
    if (nb < 0).any() or (nb > 2).any():
        raise ValueError("LAPSE-RLC was fitted on domains with at most two in-domain neighbours (nb in 0..2)")
    if (xu < 0).any() or (xu > nu).any():
        raise ValueError("x_u must lie in [0, n_u]")
    n = len(s)
    f = np.zeros(n)
    phi = np.zeros(n)
    for kk in np.unique(k):
        ix = np.flatnonzero(k == kk)
        f[ix] = np.clip(curves[int(kk)].score(s[ix]), 0, 1)
        phi[ix] = curves[int(kk)].low
    err = nu - xu

    # LI: the learner's unannounced errors on the day, pooled toward the cohort's rate that day
    _, ild = np.unique(np.stack([l, day], 1), axis=0, return_inverse=True)
    ild = ild.ravel()
    E_l, U_l = np.bincount(ild, err), np.bincount(ild, nu)
    LI = np.zeros(n)
    for d in np.unique(day):
        m = day == d
        pbar = err[m].sum() / nu[m].sum() if nu[m].sum() > 0 else 0.0
        LI[m] = ((E_l - pbar * U_l) / (U_l + fit["m_learner"]))[ild[m]]

    # CI: the cohort's excess unannounced errors on k and its neighbours that day
    dk = {}
    for i in range(n):
        t = dk.setdefault((int(day[i]), int(k[i])), [0.0, 0.0, 0.0])
        t[0] += err[i]
        t[1] += nu[i] * (1 - f[i])
        t[2] += nu[i] * max(f[i] - phi[i], 0.0)
    ci_of = {}
    for (d, kk) in dk:
        o_ = x_ = g_ = 0.0
        for j in (kk, *neighbours.get(kk, ())):
            t = dk.get((d, int(j)))
            if t:
                o_, x_, g_ = o_ + t[0], x_ + t[1], g_ + t[2]
        ci_of[(d, kk)] = (o_ - x_) / (g_ + fit["m_component"])
    CI = np.array([ci_of[(int(day[i]), int(k[i]))] for i in range(n)])

    # lnn: the learner's unannounced answers on k's taught neighbours that day
    row = {(int(l[i]), int(day[i]), int(k[i])): nu[i] for i in range(n)}
    nn = np.array([sum(row.get((int(l[i]), int(day[i]), int(j)), 0.0) for j in neighbours.get(int(k[i]), ()))
                   for i in range(n)])
    N = fit["N"]
    cols = {"one": np.ones(n), "nb2": (nb == 2).astype(float), "NEW": ((rec >= 0) & (rec <= N)).astype(float),
            "OLD": (rec > N).astype(float), "LI": LI, "CI": CI, "lnu": np.log1p(nu), "lnn": np.log1p(nn)}
    return {"X": np.column_stack([cols[c] for c in FEATURES]), **cols}


def _lapse_tail(curve, s, sd, p, x):
    """P(D >= x) for D = (1 - pi) f(S) + pi phi, per row: s, sd, x (n,), p (n, J) the lapse nodes."""
    cut = (x[:, None] - p * curve.low) / (1 - p)
    r = curve.crossings(cut)
    s_, sd_ = s[:, None], sd[:, None]
    with np.errstate(invalid="ignore"):
        pr = np.where(sd_ > 0, norm.sf((r - s_) / np.where(sd_ > 0, sd_, 1.0)), (s_ >= r).astype(float))
    return pr.mean(1)


def lapse_mass(cells: dict, curves: dict, X: np.ndarray, fit: dict = LAPSE_RLC, cut: float = CUT):
    """(mass, nodes): P(D >= cut) per cell under LAPSE-RLC, and each cell's lapse nodes pi_j (n, J)."""
    k = np.asarray(cells["k"]).astype(np.int64)
    s = np.asarray(cells["s"], float)
    sd = np.sqrt(np.asarray(cells["v"], float))
    p = expit((X @ np.asarray(fit["theta"]))[:, None] + fit["sigma"] * _nodes(fit["nodes"])[None, :])
    mass = np.zeros(len(s))
    for kk in np.unique(k):
        ix = np.flatnonzero(k == kk)
        mass[ix] = _lapse_tail(curves[int(kk)], s[ix], sd[ix], p[ix], np.full(len(ix), cut))
    return mass, p


def interval_lapse(curve, s, sd, p, tau: float = TAU, it: int = 60):
    """The central (2 tau - 1) credible interval of D under the lapse, by bisection on P(D >= x) in [low, high]."""
    out = []
    for target in (tau, 1 - tau):
        lo, hi = np.full(len(s), curve.low), np.full(len(s), curve.high)
        for _ in range(it):
            mid = (lo + hi) / 2
            up = _lapse_tail(curve, s, sd, p, mid) >= target
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        out.append((lo + hi) / 2)
    return out[0], out[1]


# ------------------------------------------------------------------------------------------------ the issue rule
def refuse_unanswered(issue, unresolved, l, day, k, n, held: dict | None = None):
    """The issue rule "new-answer" on one reader's decisions: (issue, unresolved, refused, held).

    issue, unresolved: the reader's decisions per cell. l, day, k: each cell's learner, day and component, at most one
    cell for the three together; the days are read in order whatever order the cells come in. n: the learner's answers
    on the component before the read. held: what the last call returned (None at the start), {(l, k): (day, n, flag)},
    flag True when the claim has been withheld since the last answer; it is not changed, a new one is returned.

    A cell whose flag stands is refused: neither issued nor sent to review. refused marks the cells this changed. A
    read sent to review leaves the flag as it is. A day before the last one read, or a count that has fallen, raises
    ValueError: the reads are then not one learner's history."""
    issue, unresolved = np.array(issue, bool), np.array(unresolved, bool)
    n = np.asarray(n, float)
    l, day, k = (np.asarray(x).astype(np.int64) for x in (l, day, k))
    if not issue.shape == unresolved.shape == l.shape == day.shape == k.shape == n.shape:
        raise ValueError("refuse_unanswered: one value per cell in every array")
    held = dict(held or {})
    refused = np.zeros(len(issue), bool)
    seen = set()
    for i in np.argsort(day, kind="stable"):
        cell, d, a = (int(l[i]), int(k[i])), int(day[i]), float(n[i])
        if (cell, d) in seen:
            raise ValueError(f"learner {cell[0]}, component {cell[1]}: two reads on day {d} in one call")
        seen.add((cell, d))
        d0, a0, flag = held.get(cell, (d, a, False))
        if d < d0 or a < a0:
            raise ValueError(f"learner {cell[0]}, component {cell[1]}: day {d} with {a:g} answers, read after day {d0} "
                             f"with {a0:g}")
        flag = flag and a == a0
        if flag:
            refused[i] = issue[i] or unresolved[i]
            issue[i] = unresolved[i] = False
        held[cell] = (d, a, bool(flag or not (issue[i] or unresolved[i])))
    return issue, unresolved, refused, held


# ------------------------------------------------------------------------------------------------ every cell
def read_claims(cells: dict, curves: dict, neighbours: dict | None = None, reader: str | None = None, *,
                cut: float = CUT, tau: float = TAU, band: float = REVIEW_BAND, interval: bool = True,
                fit: dict = LAPSE_RLC, issue_rule: str | None = None, held: dict | None = None) -> dict:
    """Claims for every cell of one cohort under a reader (default CLAIM_READER).

    cells: arrays s, v, n, k for every reader; for "lapse-rlc" also l, day, n_u, x_u, nb, rec (lapse_features).
    Returns: reader, condition ("announced" or "unannounced"), target (CLAIM_TARGET); per cell mass, issue,
    unresolved; with interval=True lo and hi, the claim's credible interval on the probability scale (level 2 tau - 1,
    interval_note says what it assumes), filled on eligible cells (n >= 1) and NaN elsewhere.
    issue_rule (default ISSUE_RULE, "any": off, and nothing below is returned): "new-answer" applies refuse_unanswered
    to the reader's decisions and needs l and day for every reader. It adds issue_rule, refused (the cells it changed)
    and held, which the caller passes back at the next call."""
    rule = ISSUE_RULE if issue_rule is None else issue_rule
    if rule not in ISSUE_RULES:
        raise ValueError(f"unknown issue rule {rule!r}; one of {ISSUE_RULES}")
    if rule == "any" and held is not None:
        raise ValueError("held is read by the issue rule 'new-answer' only")
    reader =CLAIM_READER if reader is None else reader
    if reader not in READERS:
        raise ValueError(f"unknown claim reader {reader!r}; one of {READERS}")
    k = np.asarray(cells["k"]).astype(np.int64)
    s, v, n = (np.asarray(cells[x], float) for x in ("s", "v", "n"))
    mass, issue, unres = np.zeros(len(s)), np.zeros(len(s), bool), np.zeros(len(s), bool)
    lo, hi = np.full(len(s), np.nan), np.full(len(s), np.nan)
    for kk in np.unique(k):
        ix = np.flatnonzero(k == kk)
        r = decide(curves[int(kk)], s[ix], v[ix], n[ix], cut=cut, tau=tau, band=band)
        mass[ix], issue[ix], unres[ix] = r["mass"], r["issue"], r["unresolved"]
        if interval:
            el = ix[n[ix] >= 1]
            lo[el], hi[el] = interval_e3(curves[int(kk)], s[el], v[el], tau)
    out = {"reader": reader, "condition": CONDITION[reader], "target": CLAIM_TARGET, "interval_note": INTERVAL_NOTE,
           "cut": cut, "tau": tau}
    if reader == "lapse-rlc":
        if neighbours is None:
            raise ValueError("lapse-rlc needs each component's in-domain neighbours")
        F = lapse_features(cells, curves, neighbours, fit)
        nb = np.asarray(cells["nb"]).astype(np.int64)
        m = nb >= 1                                        # nb = 0 keeps E3's decision: the two conditions are one task
        if m.any():
            sub = {key: np.asarray(val)[m] for key, val in cells.items()}
            mm, p = lapse_mass(sub, curves, F["X"][m], fit, cut)
            el = n[m] >= 1
            mass[m] = mm
            issue[m] = el & (mm - tau > band)
            unres[m] = el & (np.abs(mm - tau) <= band)
            if interval:
                ixm = np.flatnonzero(m)
                sd = np.sqrt(v[m])
                for kk in np.unique(k[m]):
                    j = np.flatnonzero((k[m] == kk) & el)
                    if j.size:
                        a, b = interval_lapse(curves[int(kk)], s[m][j], sd[j], p[j], tau)
                        lo[ixm[j]], hi[ixm[j]] = a, b
        out["features"] = F
    if rule == "new-answer":
        issue, unres, refused, held = refuse_unanswered(issue, unres, cells["l"], cells["day"], k, n, held)
        out.update(issue_rule=rule, refused=refused, held=held)
    out.update(mass=mass, issue=issue, unresolved=unres)
    if interval:
        out.update(lo=lo, hi=hi)
    return out


# ------------------------------------------------------------------------------------------------ self-test
def bisect_crossing(curve, cut: float, lo: float = -80.0, hi: float = 80.0, it: int = 200) -> float:
    """A plain bisection on [lo, hi], independent of the bracket, brentq and Newton: the infimum x with f(x) >= c."""
    if float(curve.score(lo)) >= cut:
        return -math.inf
    if float(curve.score(hi)) < cut:
        return math.inf
    for _ in range(it):
        m = (lo + hi) / 2
        if float(curve.score(m)) >= cut:
            hi = m
        else:
            lo = m
    return hi


def self_test() -> list:
    bad = []
    d = Domain4PL([1.2, 0.7, 2.0], [-1.0, 0.5, 2.0], [0.1, 0.0, 0.2], [0.95, 0.99, 0.9])
    for cut in (0.3, 0.5, 0.7, 0.8):
        r1, r2, r3 = d.crossing(cut), bisect_crossing(d, cut), float(d.crossings(np.array([cut]))[0])
        if abs(r1 - r2) > 1e-9 or abs(r3 - r2) > 1e-9:
            bad.append(f"crossing {cut}: brentq {r1} newton {r3} bisection {r2}")
    cuts = np.array([d.low - 0.01, d.low, 0.5, d.high, d.high + 0.01])
    rr = d.crossings(cuts)
    if not (rr[0] == -np.inf and rr[1] == -np.inf and rr[3] == np.inf and rr[4] == np.inf and np.isfinite(rr[2])):
        bad.append(f"crossings outside the range: {rr}")
    if decide(d, 0.0, 1.0, 1, cut=d.high + 1e-3 if d.high < 0.999 else 0.999, tau=0.95)["issue"].any():
        bad.append("a cut above the upper asymptote issued")
    if not decide(d, -50.0, 1.0, 1, cut=d.low * 0.5, tau=0.95)["issue"].all():
        bad.append("a cut below the lower asymptote withheld")
    if decide(d, 5.0, 0.1, 0, cut=0.8, tau=0.95)["issue"].any():
        bad.append("a cell with no answers issued")
    tie = Domain4PL([1.0], [0.0], [0.0], [1.0])
    q = tie.crossing(0.8)
    if not decide(tie, q - norm.isf(0.95) * 0.5, 0.25, 1, cut=0.8, tau=0.95, band=1e-9)["unresolved"].all():
        bad.append("an exact tie was not sent to review")
    pl = PiecewiseLinear([-1.0, 0.0, 1.0], [0.5, 0.8, 0.9])
    if abs(pl.crossing(0.65) - (-0.5)) > 1e-12 or pl.crossing(0.95) != math.inf or pl.crossing(0.4) != -math.inf:
        bad.append("PiecewiseLinear crossing")
    lo, hi = interval_e3(d, np.array([1.0]), np.array([0.3]))
    q = 1.0 - norm.ppf(0.95) * math.sqrt(0.3)
    if abs(lo[0] - float(d.score(q))) > 1e-15 or not hi[0] > lo[0]:
        bad.append("E3 interval")
    try:
        Domain4PL([1.0], [0.0], [0.5], [0.4])
        bad.append("a non-monotone pool (c > d) was accepted")
    except ValueError:
        pass
    return bad


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        b = self_test()
        print("claim_reader self-test:", "PASS" if not b else "FAIL")
        for x in b:
            print("  ", x)
        sys.exit(1 if b else 0)
