"""E3's forgetting term as a switch: the rival laws of the E3 forgetting test (diag/e3_forgetting.py).

E3 (estimator.py) discounts each (learner, component)'s accumulated evidence (precision q and its sum s) by a factor
r in [0, 1] over the time since the component's last update: q <- r q, s <- r s (estimator.run_filter, "own" engine,
and sites_at for a claim). This module holds the rival laws for that factor. ACT-R's (actr) is E3's default
(D0016, from the rival comparison in diag/e3_forgetting.py); estimator.set_forgetting(name or law) installs another.

Every law maps what E3 observes (time since the component's last answer, the learner's answers and their correctness
on the component, the learner's clock) to r. A law with memory keeps a state per (learner, component), updated after
each answer, and records per update what a claim at a later time needs (hist_fields / claim).

Laws (constants and their sources are in diag/E3-FORGETTING.md, "Sources"):
  none     r = 1 (no forgetting; the control).
  pow      r = (1 + d / u)^-b, d in days. Wixted & Ebbesen 1991 (Exp 2, Fig 2 p. 412: f(t) = 2.7 t^-.10, days;
           footnote 1 p. 409: a(t + 1)^-b at t = 0): u = 1, b = .10; or (u, b) fitted (POW-FIT).
  exp      r = exp(-d / T); T fitted (EXP-FIT; no source prints a constant for this regime).
  actr     Pavlik & Anderson 2005, Eq 4 (p. 570) and Table 1 (p. 572, "Experiment"): m = ln sum_i age_i^-d_i,
           d_i = c e^(m_(i-1)) + a, p = 1 / (1 + exp((tau - m) / s)); a .177, c .217, tau -.704, s .255, h .025.
           Age in psychological seconds: EV_S (15 s, the simulator's judgement, world.G9_EV_S) per answer the learner
           gave earlier the same day, and h x the clock time across days. r = p(now) / p(just after the last answer).
  day-split  actr for evidence last updated earlier the same day; across days r = (1 + d / u)^-b over the whole gap,
           u = 10 days, b = .7 (this project's choice, not a published constant). An option, off by default.
  mcm      Mozer et al. 2009 (Eqs 3, 5, 6, pp. 4-5): N leaky integrators with time constants and weights from the
           inverse-gamma mixture that equals a power curve (Eq 4), here the POW-FIT curve (u, b); an answer adds
           eps (1 - s_i) to integrator i, eps = 1 after an error, r = 9 after a correct answer (p. 7); P = min(1, s_N).
           r = P(now) / P(just after the last answer). N = 33 (32 cells from 8.6 s to 270 years and a permanent
           integrator; the paper's results hold for N 50-200, p. 5); the grid reproduces the power curve to 2e-3 over
           1 minute - 3 years for the settings in selftest(), including the fitted one.
           Amendment 1 (23 Nov 2026, the proceedings copy read; diag/E3-FORGETTING.md, "Amendment 1"):
           Eq 6 is printed with a signed error, eps (1 - s_i), with no floor (MTS's Eq 4 has max(0, .); MCM's is
           the gradient step on e_i^2, Eq 7, p. 6), and the paper's only bound is P(recall) = min(1, s_N) (p. 5).
           So the error is no longer floored (the first run's reading, which saturated P at 1 and made MCM equal
           NONE). Readings the paper does not settle: P is also floored at 0 (the signed error can drive s_N below
           0, and P is a probability), and x is clipped to +-X_CLIP as a numerical guard (at eps 9 the error is
           multiplied by about -8 on each massed correct answer, so x would overflow float32); counts() reports how
           often each bound binds.
  rsim     the simulator's own component memory read through what E3 observes (world.py on the release base,
           release_base.REL): a labile share w that fades as G9 F1 (exp(-d / (T1 (1 + S)))), S growing per answer
           by AR (1 - R) after a correct answer and AS (1 - R) after an error, R = RBAR x the trace's retrievability
           (0 before the first answer), at most SESS answers a day (G9_F1_SESS, G9_F1_RTRACE, G9_R102); and a
           durable share (1 - w) that decays hyperbolically above a floor (decay_to: floor + (1 - floor) /
           (1 + d / H)), H growing on a new day's first answer by 1 + SP_G2 (1 - 1 / (1 + gap / H)) when correct and
           times SP_FAIL when not (space, v7h). Constants from world.py at REL; fitted: w and a time scale lam on both
           T1 (1 + S) and H (E3's evidence is on a different scale from the world's theta).
"""
from __future__ import annotations

import math

import numpy as np

DAY = 86400.0


def _days(dt):
    return np.nan_to_num(np.asarray(dt, float), nan=0.0) / DAY


class Law:
    """Stateless base: r depends only on the time since the last update."""
    name = "law"
    stateful = False
    hist_fields: tuple = ()

    def curve(self, d):  # d: days >= 0
        raise NotImplementedError

    def r(self, dt):
        dt = np.asarray(dt, float)
        d = _days(dt)
        return np.where(dt > 0, self.curve(np.maximum(d, 0)), 1.0)

    # stateful interface (no-ops here)
    def init(self, nl, K):
        return None

    def r_rows(self, st, l, dt, t):
        return self.r(dt)

    def r_at(self, st, l, k, tl, t):
        """r_rows at components k alone (n x slots): learners l answering at t, tl their rows of last updates."""
        return self.r_rows(st, l, t[:, None] - tl, t)[np.arange(len(l))[:, None], k]

    def update(self, st, l, k, t, y):
        pass

    def snap(self, st, l, k):
        return {}

    def claim(self, hist, pp, ok, TT):
        """Discount from each claim's last update (hist row pp) to claim time TT."""
        return self.r(TT - hist["t"][pp])

    def describe(self):
        return {"law": self.name}


class NoForget(Law):
    name = "none"

    def curve(self, d):
        return np.ones_like(d)


class Power(Law):
    name = "pow"

    def __init__(self, u=1.0, b=0.10):
        self.u, self.b = float(u), float(b)

    def curve(self, d):
        return (1.0 + d / self.u) ** (-self.b)

    def describe(self):
        return {"law": self.name, "u_days": self.u, "b": self.b}


class Expo(Law):
    name = "exp"

    def __init__(self, T=30.0):
        self.T = float(T)

    def curve(self, d):
        return np.exp(-d / self.T)

    def describe(self):
        return {"law": self.name, "T_days": self.T}


# ---------------------------------------------------------------- ACT-R (Pavlik & Anderson 2005)
class ACTR(Law):
    name = "actr"
    stateful = True
    NMAX = 24  # traces kept per (learner, component), as world.G9_NMAX (an approximation stated there)
    hist_fields = ("psi", "dec", "plast")

    def __init__(self, a=0.177, c=0.217, tau=-0.704, s=0.255, h=0.025, ev_s=15.0):
        self.a, self.c, self.tau, self.s, self.h, self.ev = a, c, tau, s, h, ev_s

    def describe(self):
        return {"law": self.name, "a": self.a, "c": self.c, "tau": self.tau, "s": self.s, "h": self.h, "ev_s": self.ev}

    def p(self, m):
        return 1.0 / (1.0 + np.exp(np.clip((self.tau - m) / self.s, -50, 50)))

    def init(self, nl, K):
        return {"tp": np.full((nl, K, self.NMAX), np.nan), "td": np.zeros((nl, K, self.NMAX)),
                "plast": np.ones((nl, K)), "day": np.full(nl, -1, np.int64), "cnt": np.zeros(nl), "K": K}

    def psi(self, st, l, t):
        """Psychological seconds of an answer at t by learners l (advances their within-day count)."""
        day = np.floor(t / DAY).astype(np.int64)
        new = st["day"][l] != day
        st["cnt"][l[new]] = 0
        st["day"][l] = day
        out = self.h * DAY * day + self.ev * st["cnt"][l]
        return out

    def _m(self, tp, td, now):
        age = now[..., None] - tp
        ok = ~np.isnan(tp) & (age > 0)
        terms = np.zeros(ok.shape)          # a power for each kept trace only: most slots are empty
        terms[ok] = np.maximum(age[ok], 1e-9) ** (-np.broadcast_to(td, ok.shape)[ok])
        tot = terms.sum(-1)
        return np.where(tot > 0, np.log(np.maximum(tot, 1e-300)), -np.inf)

    def r_rows(self, st, l, dt, t):
        out = np.ones((len(l), st["K"]))        # 1 where the learner has no trace on the component: most of the grid
        i, k = np.nonzero(~np.isnan(st["tp"][l, :, -1]))
        out[i, k] = self._r_cells(st, l, i, k, np.asarray(dt)[i, k], t)
        return out

    def r_at(self, st, l, k, tl, t):            # the sums of these cells and no others
        if getattr(self.r_rows, "__func__", None) is not ACTR.r_rows:
            return super().r_at(st, l, k, tl, t)  # a law that changes r_rows alone is read through its own r_rows
        out = np.ones(k.shape)
        i, j = np.nonzero(~np.isnan(st["tp"][l[:, None], k, -1]))
        out[i, j] = self._r_cells(st, l, i, k[i, j], t[i] - tl[i, k[i, j]], t)
        return out

    def _r_cells(self, st, l, i, k, dt, t):
        """The discount of component k[c] for answer i[c]'s learner, dt[c] since its last update (l, t: all the answers')."""
        # the clock of these answers: the learners' next psi (not advanced here; update advances it)
        day = np.floor(t / DAY).astype(np.int64)
        cnt = np.where(st["day"][l] == day, st["cnt"][l], 0)
        now = self.h * DAY * day + self.ev * cnt
        m = self._m(st["tp"][l[i], k], st["td"][l[i], k], now[i])
        r = self.p(m) / np.maximum(st["plast"][l[i], k], 1e-300)
        return np.where(np.isfinite(m) & (dt > 0), np.minimum(r, 1.0), 1.0)

    def update(self, st, l, k, t, y):
        now = self.psi(st, l, t)
        tp, td = st["tp"][l, k], st["td"][l, k]
        m0 = self._m(tp, td, now)
        d = np.where(np.isfinite(m0), self.c * np.exp(np.minimum(m0, 50)) + self.a, self.a)
        tp = np.concatenate([tp[:, 1:], now[:, None]], 1)
        td = np.concatenate([td[:, 1:], d[:, None]], 1)
        st["tp"][l, k], st["td"][l, k] = tp, td
        st["plast"][l, k] = self.p(self._m(tp, td, now + self.ev))
        st["_snap"] = (now, d, st["plast"][l, k].copy())
        st["cnt"][l] += 1

    def snap(self, st, l, k):
        now, d, pl = st["_snap"]
        return {"psi": now, "dec": d, "plast": pl}

    def _claim_clock(self, hist, pp, ok, TT):
        """Psychological seconds at claim times TT: what r_rows gives an answer at TT, h x the whole days plus EV_S per
        answer the learner gave earlier that day, on any component. An answer's psi counts the answers before it, so
        the count is read off the learner's last answer that day: its psi + EV_S. At a day boundary this is h x TT."""
        day = np.floor(TT / DAY)
        now = self.h * (day * DAY)
        K = hist["K"]
        q = np.flatnonzero(ok & (TT > day * DAY))           # at a day boundary no answer of that day is before TT
        if not len(q):
            return now
        lt, inv = np.unique(np.stack([(hist["key"][pp[q]] // K).astype(float), TT[q]], 1), axis=0, return_inverse=True)
        keys = (lt[:, :1].astype(np.int64) * K + np.arange(K)[None, :]).ravel()
        T = np.repeat(lt[:, 1], K)
        comb = hist["key"].astype(np.float64) * 1e9 + hist["t"]
        pos = np.searchsorted(comb, keys.astype(np.float64) * 1e9 + T, side="left") - 1
        pc = np.maximum(pos, 0)
        same = (pos >= 0) & (hist["key"][pc] == keys) & (np.floor(hist["t"][pc] / DAY) == np.floor(T / DAY))
        last = np.where(same, hist["psi"][pc], -np.inf).reshape(-1, K).max(1)[inv.reshape(-1)]
        now[q] = np.where(np.isfinite(last), last + self.ev, now[q])
        return now

    def claim(self, hist, pp, ok, TT):
        """m at the claim, on the clock an answer at the claim's time would have (_claim_clock), from the claim's last
        NMAX rows of its key."""
        now = self._claim_clock(hist, pp, ok, TT)
        tot = np.zeros(len(pp))
        key = hist["key"]
        for back in range(self.NMAX):
            q = pp - back
            v = ok & (q >= 0)
            v[v] = key[q[v]] == key[pp[v]]
            if not v.any():
                break
            age = now[v] - hist["psi"][q[v]]
            g = age > 0
            idx = np.flatnonzero(v)[g]
            tot[idx] += age[g] ** (-hist["dec"][q[v]][g])
        m = np.where(tot > 0, np.log(np.maximum(tot, 1e-300)), -np.inf)
        r = self.p(m) / np.maximum(hist["plast"][pp], 1e-300)
        return np.where(ok & np.isfinite(m), np.minimum(r, 1.0), 1.0)


# ---------------------------------------------------------------- ACT-R within the day, one curve across days
class DaySplit(Law):
    """ACT-R for evidence last updated earlier the same day, and `across`, a stateless law of the whole gap, otherwise.
    The day is ACTR.psi's, floor(t / 86400): shift the log's times to local time if days should turn at midnight there.
    ACT-R's traces are updated on every answer, as under actr. Used with decay_read (evidence decays before it is read)."""
    name = "day-split"
    stateful = True

    def __init__(self, across=None):
        self.across = Power(u=10.0, b=0.7) if across is None else across
        if self.across.stateful:
            raise ValueError("DaySplit's across-day law must be stateless")
        self.actr = ACTR()
        self.hist_fields = self.actr.hist_fields

    def describe(self):
        return {"law": self.name, "within_day": self.actr.describe(), "across_days": self.across.describe()}

    @staticmethod
    def same_day(t0, t):
        """Whether t0 and t fall on one day; False where t0 is NaN (no earlier update)."""
        with np.errstate(invalid="ignore"):
            return np.floor(np.asarray(t0, float) / DAY) == np.floor(np.asarray(t, float) / DAY)

    def init(self, nl, K):
        return self.actr.init(nl, K)

    def r_rows(self, st, l, dt, t):
        now = np.asarray(t, float)[:, None]
        return np.where(self.same_day(now - dt, now), self.actr.r_rows(st, l, dt, t), self.across.r(dt))

    def update(self, st, l, k, t, y):
        self.actr.update(st, l, k, t, y)

    def snap(self, st, l, k):
        return self.actr.snap(st, l, k)

    def claim(self, hist, pp, ok, TT):
        """The discount an answer at the claim's time would have: r_rows's rule on the claim's last update."""
        r = np.where(self.same_day(hist["t"][pp], TT), self.actr.claim(hist, pp, ok, TT),
                     self.across.claim(hist, pp, ok, TT))
        return np.where(ok, r, 1.0)


# ---------------------------------------------------------------- MCM (Mozer et al. 2009)
def invgamma_mixture(u, b, n=32, tmin=1e-4, tmax=1e5):
    """Time constants (days) and weights whose mixture of exponentials is (1 + d / u)^-b (Mozer et al. 2009 Eq 4:
    rate 1 / tau ~ Gamma(b, 1), times u). n cells geometric in tau over [tmin, tmax] days (Eq 5's tau_i = mu nu^i),
    weights from the gamma density on each cell, plus one permanent integrator (tau = inf) for the rates below the
    grid; rates above it join the fastest cell. The grid is set by the time range, not by u (registered as u-relative;
    changed on 23 Nov before any MCM job ran, when the fitted u of 6e-6 days put most weight outside a u-relative grid)."""
    from scipy.stats import gamma as G
    edges = np.geomspace(u / tmax, u / tmin, n + 1)
    w = np.diff(G.cdf(edges, b))
    w[-1] += G.sf(edges[-1], b)
    lam = np.sqrt(edges[:-1] * edges[1:])
    tau = np.r_[np.inf, u / lam]
    w = np.r_[G.cdf(edges[0], b), w]
    return tau, w / w.sum()


class MCM(Law):
    name = "mcm"
    stateful = True

    def __init__(self, u=1.0, b=0.10, r_ok=9.0, n=32):
        self.u, self.b, self.r_ok, self.n = float(u), float(b), float(r_ok), int(n)
        self.tau, self.gam = invgamma_mixture(self.u, self.b, int(n))
        o = np.argsort(self.tau)                    # integrators from the shortest time constant to the longest
        self.tau, self.gam = self.tau[o], self.gam[o]
        self.n = len(self.tau)                      # the n cells and the permanent integrator
        self.G = np.cumsum(self.gam)
        self.hist_fields = tuple(f"x{i}" for i in range(self.n)) + ("plast",)
        self._n = {"updates": 0, "sN_above_1": 0, "sN_below_0": 0, "x_clipped": 0}

    def describe(self):
        return {"law": self.name, "u_days": self.u, "b": self.b, "r_ok": self.r_ok, "n": self.n,
                "reading": "amendment-1: signed error (Eq 6 as printed), P in [0, 1], x clipped at 1e30"}

    def counts(self):
        """How often each bound bound, summed over every update since the law was made (reporting only)."""
        return dict(self._n)

    X_CLIP = 1e30   # numerical guard only (float32 storage); Amendment 1

    def P(self, x):
        return np.clip((x * self.gam).sum(-1) / self.G[-1], 0.0, 1.0)   # min(1, s_N) (p. 5), and >= 0 (Amendment 1)

    def init(self, nl, K):
        return {"x": np.zeros((nl, K, self.n), np.float32), "tl": np.full((nl, K), np.nan), "plast": np.ones((nl, K))}

    def r_rows(self, st, l, dt, t):
        d = _days(dt)
        x = st["x"][l] * np.exp(-d[..., None] / self.tau)
        r = self.P(x) / np.maximum(st["plast"][l], 1e-300)
        return np.where(np.asarray(dt) > 0, np.minimum(r, 1.0), 1.0)

    def update(self, st, l, k, t, y):
        tl = st["tl"][l, k]
        d = np.where(np.isnan(tl), 0.0, (t - tl) / DAY)
        x = st["x"][l, k].astype(float) * np.exp(-np.maximum(d, 0)[:, None] / self.tau)
        si = np.cumsum(x * self.gam, 1) / self.G
        eps = np.where(np.asarray(y) > 0.5, self.r_ok, 1.0)
        x = x + eps[:, None] * (1.0 - si)   # Eq 6 as printed: the signed error (Amendment 1)
        sN = (x * self.gam).sum(-1) / self.G[-1]
        self._n["updates"] += len(sN)
        self._n["sN_above_1"] += int((sN > 1).sum())
        self._n["sN_below_0"] += int((sN < 0).sum())
        self._n["x_clipped"] += int((np.abs(x) > self.X_CLIP).any(-1).sum())
        x = np.clip(x, -self.X_CLIP, self.X_CLIP)
        st["x"][l, k] = x
        st["tl"][l, k] = t
        st["plast"][l, k] = self.P(x)
        st["_snap"] = (x.astype(np.float32), st["plast"][l, k].copy())

    def snap(self, st, l, k):
        x, pl = st["_snap"]
        out = {f"x{i}": x[:, i] for i in range(self.n)}
        out["plast"] = pl
        return out

    def claim(self, hist, pp, ok, TT):
        d = np.maximum(TT - hist["t"][pp], 0) / DAY
        x = np.stack([hist[f"x{i}"][pp] for i in range(self.n)], 1).astype(float) * np.exp(-d[:, None] / self.tau)
        r = self.P(x) / np.maximum(hist["plast"][pp], 1e-300)
        return np.where(ok, np.minimum(r, 1.0), 1.0)


# ---------------------------------------------------------------- R-SIM (the simulator's memory, observed)
class RSim(Law):
    name = "rsim"
    stateful = True
    hist_fields = ("S", "H")

    def __init__(self, w=0.5, lam=1.0, const=None):
        self.w, self.lam = float(w), float(lam)
        self.k = dict(const or rsim_constants())

    def describe(self):
        return {"law": self.name, "w": self.w, "lam": self.lam, "constants": self.k}

    def curve2(self, d, S, H):
        k = self.k
        lab = np.exp(-d / (self.lam * k["T1"] * (1.0 + S)))
        dur = k["FLOOR"] + (1 - k["FLOOR"]) / (1.0 + d / (self.lam * H))
        return self.w * lab + (1 - self.w) * dur

    def init(self, nl, K):
        k = self.k
        return {"S": np.zeros((nl, K)), "H": np.full((nl, K), k["KC_HALF"]), "tev": np.full((nl, K), np.nan),
                "dday": np.full((nl, K), -1, np.int64), "nday": np.zeros((nl, K))}

    def r_rows(self, st, l, dt, t):
        d = _days(dt)
        r = self.curve2(np.maximum(d, 0), st["S"][l], st["H"][l])
        return np.where(np.asarray(dt) > 0, r, 1.0)

    def update(self, st, l, k_, t, y):
        k = self.k
        ok = np.asarray(y) > 0.5
        day = np.floor(t / DAY).astype(np.int64)
        tev = st["tev"][l, k_]
        seen = ~np.isnan(tev)
        S, H = st["S"][l, k_], st["H"][l, k_]
        gap_d = np.where(seen, (t - np.nan_to_num(tev)) / DAY, 0.0)
        # v7h spacing: a new day's first answer after an earlier day's
        lastday = np.where(seen, np.floor(np.nan_to_num(tev) / DAY), -1).astype(np.int64)
        newday = seen & (day > lastday)
        gapday = (day - lastday).astype(float)
        Rh = 1.0 / (1.0 + gapday / H)
        H = np.where(newday, np.minimum(k["HALF_MAX"], H * np.where(ok, 1 + k["SP_G2"] * (1 - Rh), k["SP_FAIL"])), H)
        # G9 F1 with RTRACE and the daily cap
        ret = np.exp(-gap_d / (k["T1"] * (1.0 + S)))
        R = np.where(seen, k["RBAR"] * ret, 0.0)
        nd = np.where(st["dday"][l, k_] == day, st["nday"][l, k_], 0.0)
        wt = (nd < k["SESS"]).astype(float) if k["SESS"] else 1.0
        S = S + wt * np.where(ok, k["AR"], k["AS"]) * np.clip(1 - R, 0, 1)
        st["S"][l, k_], st["H"][l, k_] = S, H
        st["dday"][l, k_], st["nday"][l, k_] = day, nd + 1
        st["tev"][l, k_] = t
        st["_snap"] = (S.copy(), H.copy())

    def snap(self, st, l, k):
        S, H = st["_snap"]
        return {"S": S, "H": H}

    def claim(self, hist, pp, ok, TT):
        d = np.maximum(TT - hist["t"][pp], 0) / DAY
        r = self.curve2(d, hist["S"][pp], hist["H"][pp])
        return np.where(ok, r, 1.0)


def rsim_constants():
    """world.py's memory constants on the release base (REL overrides world defaults where it sets them)."""
    import release_base as RB
    import world as W
    g = lambda n: RB.REL.get(n, getattr(W, n))  # noqa: E731
    r102 = bool(g("G9_R102"))
    return {"T1": float(g("G9_T1")), "AR": float(W.G9_R102_AR if r102 else W.G9_AR),
            "AS": float(g("G9_R102_AS") if r102 else W.G9_AS), "RBAR": float(W.G9_F1_RBAR),
            "SESS": int(g("G9_F1_SESS")), "KC_HALF": float(W.KC_HALF), "SP_G2": float(W.SP_G2),
            "SP_FAIL": float(W.SP_FAIL), "HALF_MAX": float(W.HALF_MAX), "FLOOR": float(W.FLOOR_FRAC)}


def make(name, **kw):
    return {"none": NoForget, "pow": Power, "exp": Expo, "actr": ACTR, "mcm": MCM, "rsim": RSim,
            "day-split": DaySplit}[name](**kw)


def selftest():
    """Arithmetic checks: the MCM mixture reproduces its power curve; stateless laws at t = 0 are 1."""
    out = {}
    d = np.geomspace(1 / 1440, 3 * 365, 200)
    worst = 0.0
    for u, b in ((1.0, 0.1), (0.5, 0.5), (5.0, 0.3), (0.05, 1.0), (6.23e-6, 0.00504), (1e-3, 0.02), (2.0, 0.05)):
        tau, gam = invgamma_mixture(u, b, 32)
        approx = (gam[None, :] * np.exp(-d[:, None] / tau[None, :])).sum(1)
        worst = max(worst, float(np.abs(approx - (1 + d / u) ** -b).max()))
    out["mcm_mixture_max_abs_err"] = worst
    out["mcm_ok"] = worst < 2e-3
    out["zero_gap_ok"] = all(float(make(n).r(np.array([0.0]))[0]) == 1.0 for n in ("none", "pow", "exp"))
    out["pass"] = bool(out["mcm_ok"] and out["zero_gap_ok"])
    return out
