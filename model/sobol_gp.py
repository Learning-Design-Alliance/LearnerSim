"""
Sobol' main and total indices from a fitted GP emulator (Santner, Williams & Notz, 2014 draft, §7.4-7.5;
reviews/2026-11-05-santner-computer-experiments.md item 1). Exploration: it reads stored runs and fits, launches no
simulator run, and changes no design, report or decision.

The emulator is hm_gp.py's, unchanged: y = m(x) + f(x) + e, m the ridge quadratic of history.py, f a zero-mean ARD
squared-exponential GP on ridge's residuals, e the seed noise with variance n²/k_i at a point averaged over k_i seeds.

**The nugget is carried, not counted.** The indices are of the emulator's smooth part, m + f: its posterior mean given
the noisy training runs, with the noise in the covariance (K + diag(n²/k)) so the GP smooths seed noise instead of
interpolating it, and the noise variance never added to the variance being decomposed. That is the book's
z_sim = Y + eps_sim (7.5.25): eps_sim is held apart and Y is what is decomposed. Fitting with no nugget turns seed
noise into wiggles of f, which read as interactions and as effects of inert inputs; the floor's control shows by how
much.

Estimators: Monte Carlo over the box on the posterior mean, Saltelli et al. (2010): matrices A and B (N x d) of
independent draws from the box's input distribution, AB_i = A with column i from B;
  S_i = mean(f(B) (f(AB_i) - f(A))) / V        (main effect, first order)
  T_i = mean((f(A) - f(AB_i))²) / (2V)          (total effect, Jansen)
  V   = var(f(A) ∪ f(B))
The box's input distribution is the design's: uniform in the multiplier (log-uniform for a log box), with x the
log-multiplier, exactly as history.report samples settings.

Emulator-uncertainty bands: indices recomputed on posterior draws of f, each a random-Fourier-feature approximation
(M features) of the GP's posterior conditioned on the same noisy runs with the same nugget, so draws can be evaluated
at the N(d+2) Monte Carlo points cheaply. The ridge mean m is held at its fit (plug-in); its own uncertainty is not in
the bands. Bands are the 5th-95th percentiles over draws.

Floor before any real number (rule written first in traces/sobol_floor.md): the g-function with
a = (0, 1, 9, 99) plus an inert fifth column, 50-point maximin design, planted white noise.

    python3 sobol_gp.py floor [constant]           # traces/sobol_floor.md's rule; prints the results block
    HM_STUDY=pc WT_SFX=-pb HM_BASE=wt500-pb-base HM_SPLIT=out/history-split-pc.json HM_SEEDS=0,1,2 \\
      GP_NOISE=replicates python3 sobol_gp.py study [constant]   # out/SOBOL-GP-pc.md (demonstration; refuses until the floor passed)

One core: OMP/OpenBLAS/MKL threads are set to 1 before numpy loads. Reads no corpus and nothing unpublished.
"""
from __future__ import annotations

import json
from pathlib import Path
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

import history as H
import hm_gp as G

CHUNK = 4000


# ---------------------------------------------------------------------------------------------------------------- emulator
class Emulator:
    """Ridge quadratic mean plus residual GP, fitted exactly as hm_gp.compare fits it, on coordinates x."""

    def __init__(self, x, y, k, n2_fixed=None, rng=None, restarts=3, seed=0, mean="ridge"):
        self.x, self.k = np.asarray(x, float), np.asarray(k, float)
        rng = rng or np.random.default_rng(1)
        F = H.features(np.exp(self.x))  # history.features takes multipliers and logs them; x is already log-scale
        if mean == "ridge":  # hm_gp.py's mean, as fitted
            self.coef, _, _ = H.emulate(F, y, rng)
        else:  # "constant": a GP with a constant mean (floor amendment 1; the ridge mean leaked into inert inputs)
            self.coef = np.zeros(F.shape[1])
            self.coef[0] = float(np.mean(y))
        self.r = y - F @ self.coef
        self.ls, self.s2, self.n2 = G.gp_fit(self.x, self.r, self.k, restarts=restarts, seed=seed, n2_fixed=n2_fixed)
        K = G._k(self.x, self.x, self.ls, self.s2) + np.diag(self.n2 / self.k + 1e-8)  # the nugget: seed noise per point
        self.L = np.linalg.cholesky(K)
        self.alpha = np.linalg.solve(self.L.T, np.linalg.solve(self.L, self.r))

    def mean(self, xs):
        """Posterior mean of m + f (no noise term: a new run's seed noise is not part of the function)."""
        out = np.empty(len(xs))
        for i in range(0, len(xs), CHUNK):
            c = xs[i:i + CHUNK]
            out[i:i + CHUNK] = H.features(np.exp(c)) @ self.coef + G._k(c, self.x, self.ls, self.s2) @ self.alpha
        return out

    def predict(self, xs):
        """Posterior mean and variance of m + f (variance of f only; ridge is plug-in)."""
        Ks = G._k(xs, self.x, self.ls, self.s2)
        v = np.linalg.solve(self.L, Ks.T)
        return self.mean(xs), np.maximum(self.s2 - (v ** 2).sum(0), 1e-12)

    def draws(self, n_draws, m_feat=1000, seed=0):
        """Posterior draws of f by random Fourier features, conditioned on the runs with the same nugget. Returns a
        function xs -> (len(xs), n_draws) array of m + f draws."""
        rng = np.random.default_rng(seed)
        d = self.x.shape[1]
        om = rng.normal(size=(m_feat, d)) / self.ls
        b = rng.uniform(0, 2 * np.pi, m_feat)
        sc = np.sqrt(2 * self.s2 / m_feat)
        phi = lambda z: sc * np.cos(z @ om.T + b)
        P = phi(self.x)
        w_noise = self.k / self.n2  # precision of each training mean
        A = P.T @ (P * w_noise[:, None]) + np.eye(m_feat)
        La = np.linalg.cholesky(A)
        mu = np.linalg.solve(La.T, np.linalg.solve(La, P.T @ (w_noise * self.r)))
        W = mu[:, None] + np.linalg.solve(La.T, rng.normal(size=(m_feat, n_draws)))  # cov A^-1

        def f(xs):
            out = np.empty((len(xs), n_draws))
            for i in range(0, len(xs), CHUNK):
                c = xs[i:i + CHUNK]
                out[i:i + CHUNK] = (H.features(np.exp(c)) @ self.coef)[:, None] + phi(c) @ W
            return out
        return f


# ---------------------------------------------------------------------------------------------------------------- indices
def saltelli_points(sample, d, n, rng):
    """A, B and the d AB_i matrices stacked: (n (d + 2), d). sample(u) maps unit-cube draws to emulator inputs."""
    A, B = rng.random((n, d)), rng.random((n, d))
    blocks = [A, B]
    for i in range(d):
        ab = A.copy()
        ab[:, i] = B[:, i]
        blocks.append(ab)
    return sample(np.vstack(blocks))


def indices_from(fv, n, d):
    """S_i, T_i, V from function values at saltelli_points (fv: (n (d + 2),) or (n (d + 2), draws))."""
    fA, fB = fv[:n], fv[n:2 * n]
    V = np.var(np.concatenate([fA, fB]), axis=0)
    S, T = [], []
    for i in range(d):
        fAB = fv[(2 + i) * n:(3 + i) * n]
        S.append(np.mean(fB * (fAB - fA), axis=0) / V)
        T.append(0.5 * np.mean((fA - fAB) ** 2, axis=0) / V)
    return np.array(S), np.array(T), V


def sobol(em, sample, d, n=20000, n_draws=0, n_draw_pts=2000, seed=0):
    """Point estimates from the posterior mean; with n_draws, 5th-95th percentile bands from posterior draws."""
    rng = np.random.default_rng(seed)
    X = saltelli_points(sample, d, n, rng)
    S, T, V = indices_from(em.mean(X), n, d)
    out = {"S": S, "T": T, "V": float(V)}
    if n_draws:
        Xd = saltelli_points(sample, d, n_draw_pts, rng)
        Sd, Td, _ = indices_from(em.draws(n_draws, seed=seed + 1)(Xd), n_draw_pts, d)
        out.update(S_band=np.percentile(Sd, [5, 95], axis=1).T, T_band=np.percentile(Td, [5, 95], axis=1).T)
    return out


def main_effect(em, sample, d, i, grid=21, n=400, seed=0):
    """u_i(t) = E[f | u_i = t] - E[f] on a grid of the unit coordinate (Santner et al. p. 171)."""
    rng = np.random.default_rng(seed)
    U = rng.random((n, d))
    ts = np.linspace(0, 1, grid)
    vals = []
    for t in ts:
        Ui = U.copy()
        Ui[:, i] = t
        vals.append(em.mean(sample(Ui)).mean())
    vals = np.array(vals)
    return ts, vals - vals.mean()


# ---------------------------------------------------------------------------------------------------------------- floor
G_A = (0.0, 1.0, 9.0, 99.0)
FLOOR_RATIOS = (0.10, 0.30)
FLOOR_REPS = 3
FLOOR_TOL, DUMMY_MAX = 0.10, 0.05


def g_function(u, a=G_A):
    return np.prod([(np.abs(4 * u[:, i] - 2) + ai) / (1 + ai) for i, ai in enumerate(a)], axis=0)


def g_analytic(a=G_A):
    Vi = np.array([1 / (3 * (1 + ai) ** 2) for ai in a])
    V = np.prod(1 + Vi) - 1
    S = Vi / V
    T = np.array([Vi[i] * np.prod(np.delete(1 + Vi, i)) / V for i in range(len(a))])
    return S, T, V


def floor(mean="ridge"):
    """traces/sobol_floor.md: written before this ran. Prints a markdown results block and writes the verdict.
    mean="constant" is amendment 1's variant (rule unchanged; written before the variant ran)."""
    S0, T0, Vg = g_analytic()
    d = len(G_A) + 1  # four g inputs and an inert dummy
    n_pts = 10 * d
    ident = lambda u: u  # the emulator works on the unit coordinates directly
    lines = ["| ratio | rep | nugget | S (x1..x4, dummy) | T (x1..x4, dummy) | max abs error S | max abs error T | "
             "T dummy | order T1>T2>rest | pass |", "|---|---|---|---|---|---|---|---|---|---|"]
    verdict, extra = True, []
    for ratio in FLOOR_RATIOS:
        for rep in range(FLOOR_REPS):
            u, meta = H.maximin_lhd(np.random.default_rng([H.DESIGN_SEED, 500 + rep]), n_pts, d)
            noise_v = ratio * Vg
            y = g_function(u) + np.random.default_rng([31, rep, int(ratio * 100)]).normal(0, np.sqrt(noise_v), n_pts)
            k = np.ones(n_pts)
            for mode, n2 in (("fixed at planted", noise_v), ("fitted", None), ("near zero (control)", 1e-4 * np.var(y))):
                em = Emulator(u, y, k, n2_fixed=n2, seed=rep, mean=mean)
                res = sobol(em, ident, d, n=20000, n_draws=40 if mode == "fixed at planted" else 0, seed=rep)
                S, T = res["S"], res["T"]
                eS, eT = np.max(np.abs(S[:4] - S0)), np.max(np.abs(T[:4] - T0))
                order = T[0] > T[1] > max(T[2], T[3], T[4])
                ok = bool(eS <= FLOOR_TOL and eT <= FLOOR_TOL and T[4] < DUMMY_MAX and order)
                gating = mode == "fixed at planted"
                if gating:
                    verdict &= ok
                    inside = [bool(lo - 1e-9 <= t0 <= hi + 1e-9) for t0, (lo, hi) in zip(T0, res["T_band"][:4])]
                    extra.append(f"ratio {ratio:.2f} rep {rep}: design min distance {meta['min_dist']:.3f} (median random "
                                 f"{meta['median_random_min_dist']:.3f}); analytic T inside the 5-95% posterior band for "
                                 f"{sum(inside)} of 4 inputs; T bands " + ", ".join(f"[{a:.2f}, {b:.2f}]" for a, b in res["T_band"]))
                lines.append(f"| {ratio:.2f} | {rep} | {mode}{'' if gating else ' (reported)'} | "
                             + ", ".join(f"{v:.3f}" for v in S) + " | " + ", ".join(f"{v:.3f}" for v in T)
                             + f" | {eS:.3f} | {eT:.3f} | {T[4]:.3f} | {'yes' if order else 'no'} | "
                             + ("**yes**" if ok else "no") + (" " if gating else " (not gating)") + " |")
                print(lines[-1], file=sys.stderr, flush=True)
    head = [f"Emulator mean: {mean}.", "", f"Analytic (a = 0, 1, 9, 99): S = " + ", ".join(f"{v:.4f}" for v in S0) + "; T = "
            + ", ".join(f"{v:.4f}" for v in T0) + f"; V = {Vg:.4f}. Dummy: S = T = 0.", ""]
    tail = ["", "Posterior-draw bands (40 random-Fourier-feature draws, 1000 features; reported, not gating):", ""]
    tail += [f"- {e}" for e in extra]
    tail += ["", f"**Floor verdict: {'PASSES' if verdict else 'FAILS'}** (every gating fit, {len(FLOOR_RATIOS)} noise "
             f"ratios x {FLOOR_REPS} replicates, within ±{FLOOR_TOL:.2f} on S and T, dummy T < {DUMMY_MAX:.2f}, "
             f"T1 > T2 > the rest)."]
    print("\n".join(head + lines + tail))
    path = H.OUT / "sobol-floor.json"
    rec = json.loads(path.read_text()) if path.exists() else {}
    rec[mean] = {"passes": verdict, "rule": "traces/sobol_floor.md"}
    path.write_text(json.dumps(rec) + "\n")
    return verdict


# ---------------------------------------------------------------------------------------------------------------- study
def study(mean="ridge", n=8192, n_draws=40):
    """Indices for every statistic of a finished study whose GP passes hm_gp's held-out gate (R² >= .7 and 2-SD coverage
    .80-1.0), fitted as hm_gp.compare fits it (mean="ridge") or with a constant mean (amendment 1). Demonstration: it
    reads no band and decides nothing. Refuses unless the floor passed for the same emulator mean."""
    fl = H.OUT / "sobol-floor.json"
    assert fl.exists() and json.loads(fl.read_text()).get(mean, {}).get("passes"), \
        f"the floor has not passed for the {mean}-mean emulator: no real index is read"
    STUDY_MEAN[0] = mean
    upto = H.rounds()
    names, hi_box, fx, fs, vx, vs = H.load(upto)
    kf, kv = G.seeds_per_point(upto)
    bands, mean, sd = H.base_stats()
    lo, _, log = H.box(names)
    d = len(names)
    sample = lambda u: np.log(H.in_box(lo, hi_box, u, log))
    X, Xv = np.log(np.array(fx)), np.log(np.array(vx))
    rows = []
    for key in sorted(bands):
        y = np.array([r.get(key, np.nan) for r in fs], float)
        yv = np.array([r.get(key, np.nan) for r in vs], float)
        ok, okv = np.isfinite(y), np.isfinite(yv)
        if ok.sum() < 0.8 * len(y) or okv.sum() < 10 or np.var(yv[okv]) == 0 or np.var(y[ok]) == 0:
            continue
        n2_rep = G.replicate_var(upto, key) if G.FIXED_NOISE else None
        em = Emulator(X[ok], y[ok], kf[ok], n2_fixed=n2_rep, rng=np.random.default_rng(1), mean=mean)
        mu, var = em.predict(Xv[okv])
        res = yv[okv] - mu
        r2 = 1 - float(np.mean(res ** 2)) / float(np.var(yv[okv]))
        cov = float(np.mean(np.abs(res / np.sqrt(var + em.n2 / kv[okv])) <= 2))
        row = {"key": key, "r2": r2, "coverage": cov, "noise_to_signal": float(em.n2 / np.var(y[ok])),
               "gate": bool(r2 >= 0.7 and 0.80 <= cov <= 1.0)}
        if row["gate"]:
            s = sobol(em, sample, d, n=n, n_draws=n_draws, n_draw_pts=1000, seed=0)
            row.update(S=s["S"].tolist(), T=s["T"].tolist(), T_band=s["T_band"].tolist(), S_band=s["S_band"].tolist())
            top = int(np.argmax(s["S"]))
            ts, me = main_effect(em, sample, d, top)
            row.update(top_main=names[top], main_effect=me.tolist(), main_effect_range=float(me.max() - me.min()),
                       seed_sd=float(sd.get(key, np.nan)))
        rows.append(row)
        print(f"{key}: R² {r2:.2f} cov {cov:.2f} {'gate' if row['gate'] else 'fails gate'}", file=sys.stderr, flush=True)
    write_study(names, rows)


STUDY_MEAN = ["ridge"]


def write_study(names, rows):
    tag = H.STUDY or "default"
    (H.OUT / f"sobol-gp-{tag}.json").write_text(json.dumps({"params": names, "rows": rows}) + "\n")
    g = [r for r in rows if r["gate"]]
    L = [f"# Sobol' indices from the GP emulator, study {tag} (demonstration only)", "",
         f"Emulator: {'hm_gp.py' + chr(39) + 's ridge mean' if STUDY_MEAN[0] == 'ridge' else 'a constant mean (floor amendment 1; not hm_gp.py' + chr(39) + 's ridge mean)'} plus ARD GP{' with the nugget fixed at the replicate seed variance' if G.FIXED_NOISE else ''}, "
         f"fitted on every run except the newest round's held-out points. Indices over the round-1 box, uniform in the "
         f"multiplier, from the posterior mean (Saltelli/Jansen Monte Carlo); bands are 5-95% over 40 posterior draws "
         f"(random Fourier features; ridge mean plug-in). Floor passed first (traces/sobol_floor.md). **No band, decision "
         f"or design reads this file.**", "",
         f"Gate (hm_gp's held-out measures: R² ≥ .7 and 2-SD coverage .80-1.0): {len(g)} of {len(rows)} statistics pass. "
         f"Statistics with noise-to-signal above the floor's highest tested ratio (.30) are marked †.", "",
         "| statistic | R² | coverage | sum S | top T (5-95%) | inert (T < .05) | main-effect range of top S / base seed SD |",
         "|---|---|---|---|---|---|---|"]
    for r in sorted(g, key=lambda r: r["key"]):
        T, band = np.array(r["T"]), np.array(r["T_band"])
        top = np.argsort(-T)[:3]
        L.append(f"| {r['key']}{' †' if r['noise_to_signal'] > 0.30 else ''} | {r['r2']:.2f} | {r['coverage']:.2f} | "
                 f"{sum(r['S']):.2f} | " + "; ".join(f"{names[i]} {T[i]:.2f} [{band[i][0]:.2f}, {band[i][1]:.2f}]" for i in top)
                 + f" | {int(np.sum(T < 0.05))} of {len(T)} | {r['top_main']}: "
                 f"{r['main_effect_range'] / r['seed_sd'] if r['seed_sd'] else float('nan'):.1f} |")
    L += ["", "Not gated (indices not computed): " + ", ".join(f"{r['key']} (R² {r['r2']:.2f}, coverage {r['coverage']:.2f})"
                                                          for r in rows if not r["gate"])]
    # form sign (b), demonstration: two rows whose main effects in one knob are nearly collinear with S >= .7 each
    pairs = []
    for i, a in enumerate(g):
        for b in g[i + 1:]:
            if a["top_main"] == b["top_main"]:
                j = names.index(a["top_main"])
                if a["S"][j] >= 0.7 and b["S"][j] >= 0.7:
                    c = float(np.corrcoef(a["main_effect"], b["main_effect"])[0, 1])
                    pairs.append(f"{a['key']} and {b['key']} on {a['top_main']} (S {a['S'][j]:.2f}, {b['S'][j]:.2f}; "
                                 f"main-effect r {c:+.2f})")
    L += ["", "Pairs sharing a knob with S ≥ .7 each (the 'one knob moves two rows in a fixed ratio' sign, if their "
          "main effects correlate ≥ .95 in absolute value): " + ("; ".join(pairs) or "none") + "."]
    (H.OUT / f"SOBOL-GP-{tag}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


ISH_A, ISH_B = 7.0, 0.1
ISH_RATIOS = (0.05, 0.10)


def ishigami_analytic(a=ISH_A, b=ISH_B):
    pi = np.pi
    V1 = 0.5 * (1 + b * pi**4 / 5) ** 2
    V2 = a**2 / 8
    V13 = b**2 * pi**8 * (1 / 18 - 1 / 50)
    V = V1 + V2 + V13
    return np.array([V1, V2, 0.0]) / V, np.array([V1 + V13, V2, V13]) / V, V


def ishigami(u, a=ISH_A, b=ISH_B):
    x = -np.pi + 2 * np.pi * u[:, :3]
    return np.sin(x[:, 0]) + a * np.sin(x[:, 1]) ** 2 + b * x[:, 2] ** 4 * np.sin(x[:, 0])


def ishigami_floor():
    """traces/sobol_floor.md, section 'Re-test on the Ishigami function': written before this ran."""
    S0, T0, V = ishigami_analytic()
    d, n_pts = 4, 40
    ident = lambda u: u
    lines = ["| ratio | rep | nugget | S (x1..x3) | T (x1..x3, dummy) | max abs error S | max abs error T | T dummy | pass |",
             "|---|---|---|---|---|---|---|---|---|"]
    n_pass = 0
    for ratio in ISH_RATIOS:
        for rep in range(3):
            u, meta = H.maximin_lhd(np.random.default_rng([H.DESIGN_SEED, 900 + rep]), n_pts, d)
            nv = ratio * V
            y = ishigami(u) + np.random.default_rng([47, rep, int(ratio * 100)]).normal(0, np.sqrt(nv), n_pts)
            k = np.ones(n_pts)
            for mode, n2 in (("fixed at planted", nv), ("fitted", None), ("near zero (control)", 1e-4 * np.var(y))):
                em = Emulator(u, y, k, n2_fixed=n2, seed=rep, mean="constant")
                res = sobol(em, ident, d, n=20000, n_draws=0, seed=rep)
                S, T = res["S"], res["T"]
                eS, eT = np.max(np.abs(S[:3] - S0)), np.max(np.abs(T[:3] - T0))
                ok = bool(eS <= FLOOR_TOL and eT <= FLOOR_TOL and T[3] < DUMMY_MAX)
                gating = mode == "fixed at planted"
                n_pass += ok and gating
                lines.append(f"| {ratio:.2f} | {rep} | {mode}{'' if gating else ' (reported)'} | "
                             + ", ".join(f"{v:.3f}" for v in S[:3]) + " | " + ", ".join(f"{v:.3f}" for v in T[:4])
                             + f" | {eS:.3f} | {eT:.3f} | {T[3]:.3f} | {'yes' if ok else 'no'} |")
    verdict = n_pass >= 5
    lines.append(f"\nGating fits passed: {n_pass} of 6 (rule: at least 5). **Floor {'PASSES' if verdict else 'FAILS'}.**")
    (Path(__file__).resolve().parent / "out" / "sobol-floor-ishigami.json").write_text(json.dumps({"passed": n_pass, "of": 6, "verdict": verdict}))
    print("\n".join(lines))


if __name__ == "__main__":
    {"floor": floor, "study": study, "ishigami": ishigami_floor}[sys.argv[1]](*sys.argv[2:3])
