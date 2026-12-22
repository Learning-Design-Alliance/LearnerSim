"""
BASE: release base (release_base.REL) for every simulated world: the world caches are estimator_recovery.py --cache run
with OVERRIDE = release_base.REL_OVERRIDE (the recovery checks of Part J/L ran on world defaults, before REL existed;
R-SIM is built from REL's memory, so the comparison is read where that memory is on).

E3's forgetting law by rival comparison (23 Nov 2026; scoring with diag/rival_score.py, D0003). E3 discounts each
component's accumulated evidence by r(time since its last update) (estimator.run_filter, sites_at); the law is chosen
here among sourced rivals, and the most probable is E3's default (D0016: ACT-R). Registration, amendments, results and
how to re-run or amend: diag/E3-FORGETTING.md. Rival laws: e3_forgetting_laws.py; the switch:
estimator.set_forgetting (default: ACT-R).
Reads no corpus: the simulator's worlds only, on spent seeds (fit 2-3, scored 0, 1, 39, 40; holdout.yaml spent 0-31,
32-61). Raw rows and models stay in $EF_SCRATCH (RAM-backed); out/e3-forgetting/ holds aggregates only.

    python3 diag/e3_forgetting.py --selftest           # laws' arithmetic + rival_score's known-answer check
    python3 diag/e3_forgetting.py --fitmodel SEED OBS  # the no-forgetting calibration a fit world's fit reads
    python3 diag/e3_forgetting.py --fit FAMILY         # POW-FIT, EXP-FIT, RSIM on the fit worlds -> out/.../fit-*.json
    python3 diag/e3_forgetting.py --floor PLANT        # F1: a planted forgetting law (pow, exp, rsim, null)
    python3 diag/e3_forgetting.py --score FAMILY SEED OBS   # one scoring job -> out/.../jobs/
    python3 diag/e3_forgetting.py --report             # F2, F3, rival_score, the verdict -> out/.../result.json
    python3 diag/e3_forgetting.py --all [--lanes N]    # every step above in order, skipping outputs on disk
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import os
import pickle
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("W1_INDEP_SITTING", "1")
SCR = Path(os.environ.get("EF_SCRATCH", "/dev/shm/e3forget"))
os.environ.setdefault("EST_SCRATCH", str(SCR / "rel"))

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
sys.path.insert(0, str(HERE))
import estimator_recovery as R  # noqa: E402
import estimator as E  # noqa: E402
import e3_forgetting_laws as L  # noqa: E402
import rival_score as RS  # noqa: E402

OUT = Path(os.environ.get("EF_OUT", HERE / "out" / "e3-forgetting"))   # EF_OUT: smoke runs only
FIT_WORLDS = ((2, 0), (3, 1))
SCORE_SEEDS = (0, 1, 39, 40)
FLOWN = dict(decay_read=True, engine="own", first_encounter=3, mc_floor=None, ref_cr_only=True, item_pool=("eb", 1),
             gap_term="step+dose@all", loadings_tau=None, nest=None)   # the flown E3 (the "accept" variant of estimator_recovery.py), as Part L
FAMILIES = ("NONE", "POW-WE", "POW-FIT", "EXP-FIT", "ACTR", "MCM", "RSIM")
CANDIDATES = FAMILIES
FIT_LAWS = {"POW-FIT": ("pow", ("u", "b"), (np.log(1.0), np.log(0.10))),
            "EXP-FIT": ("exp", ("T",), (np.log(30.0),)),
            "RSIM": ("rsim", ("w", "lam"), (0.0, 0.0))}
PLANTS = {"pow": ("pow", {"u": 2.0, "b": 0.5}), "exp": ("exp", {"T": 14.0}), "rsim": ("rsim", {"w": 0.6, "lam": 0.05}),
          "null": ("none", {})}
FLOOR_FITS = {"pow": ("POW-FIT", "EXP-FIT"), "exp": ("EXP-FIT", "POW-FIT"), "rsim": ("RSIM",),
              "null": ("POW-FIT", "EXP-FIT")}
CHECK_DAYS = (1.0, 7.0, 28.0)
FLOOR_TOL, NULL_MIN = {"1.0": 0.05, "7.0": 0.05, "28.0": 0.10}, 0.90
SENS_DELTA, SENS_K = 0.02, 2


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def dump(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, default=lambda o: o.tolist() if isinstance(o, np.ndarray) else float(o)))


# ---------------------------------------------------------------- laws per family
def _params(fam, x):
    law, names, _ = FIT_LAWS[fam]
    if fam == "RSIM":
        return {"w": float(1 / (1 + np.exp(-x[0]))), "lam": float(np.exp(x[1]))}
    return {n: float(np.exp(v)) for n, v in zip(names, x)}


def fitted(fam):
    return json.loads((OUT / f"fit-{fam}.json").read_text())["params"]


def law_of(fam):
    if fam == "NONE":
        return L.make("none")
    if fam == "POW-WE":
        return L.make("pow", u=1.0, b=0.10)
    if fam in ("POW-FIT", "EXP-FIT", "RSIM"):
        return L.make(FIT_LAWS[fam][0], **fitted(fam))
    if fam == "ACTR":
        return L.make("actr")
    if fam == "MCM":
        p = fitted("POW-FIT")
        return L.make("mcm", u=p["u"], b=p["b"])
    if fam.startswith("SENS-EXP1"):
        return L.make("exp", T=1.0)
    raise ValueError(fam)


# ---------------------------------------------------------------- worlds and calibration
def world(seed, obs):
    with open(R.cache_path(seed, obs, None), "rb") as f:
        C = pickle.load(f)
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=False)
    del C["log"]
    return C, ob.subset(ob.l >= R.N_CAL), ob.subset(ob.l < R.N_CAL)


def calibrate(co, C, law):
    E.set_forgetting(law)
    return E.calibrate(co, C["item_comp"], C["item_mc"], C["K"], log=lambda *a: None, **FLOWN)


def nll_sum(at, m, law):
    E.set_forgetting(law)
    o = E.run_filter(at, m, adf=True, decay_read=True, engine="own")
    P = np.clip(o["P"], 1e-9, 1 - 1e-9)
    y = at.y
    return float(-(y * np.log(P) + (1 - y) * np.log(1 - P)).sum()), o


def fitmodel(seed, obs):
    C, ev, co = world(seed, obs)
    m = calibrate(co, C, L.make("none"))
    with open(SCR / f"fitmodel-seed{seed}-obs{obs}.pkl", "wb") as f:
        pickle.dump(m, f, protocol=4)
    log(f"fit model seed {seed} obs {obs} done")


def _fit(fam, ats, models, x0, tag):
    from scipy.optimize import minimize
    trace = []

    def f(x):
        x = np.asarray(x, float)
        if np.any(np.abs(x) > 12):
            return 1e30
        law = L.make(FIT_LAWS[fam][0], **_params(fam, x))
        v = sum(nll_sum(at, m, law)[0] for at, m in zip(ats, models))
        trace.append([x.tolist(), v])
        return v
    starts = [np.asarray(x0, float)]
    if fam == "POW-FIT":
        starts.append(np.array([np.log(0.1), np.log(0.5)]))
    elif fam == "EXP-FIT":
        starts.append(np.array([np.log(3.0)]))
    elif fam == "RSIM":
        starts.append(np.array([2.0, np.log(0.1)]))
    best = None
    for s0 in starts:
        simplex = np.vstack([s0, s0 + 0.5 * np.eye(len(s0))])   # steps of .5 on the log / logit scale
        r = minimize(f, s0, method="Nelder-Mead", options={"xatol": 0.02, "fatol": 1.0, "maxiter": 80 * len(s0),
                                                         "initial_simplex": simplex})
        if best is None or r.fun < best.fun:
            best = r
        log(f"{tag} {fam} start {np.round(s0, 3).tolist()} -> {np.round(r.x, 3).tolist()} nll {r.fun:.1f}")
    return best, trace


def fit(fam):
    """Fit a family's free settings to the no-forgetting calibration's evaluation-cohort answers on the fit worlds
    (next-answer log likelihood, summed over the worlds)."""
    ats, models, n = [], [], 0
    for s, o in FIT_WORLDS:
        C, ev, co = world(s, o)
        with open(SCR / f"fitmodel-seed{s}-obs{o}.pkl", "rb") as f:
            models.append(pickle.load(f))
        ats.append(E.Att(ev))
        n += ats[-1].n
        del C, co
    best, trace = _fit(fam, ats, models, FIT_LAWS[fam][2], "fit")
    p = _params(fam, best.x)
    law = L.make(FIT_LAWS[fam][0], **p)
    dump(OUT / f"fit-{fam}.json", {"family": fam, "params": p, "law": law.describe(), "worlds": FIT_WORLDS,
                                   "answers": n, "nll_per_answer": best.fun / n, "converged": bool(best.success),
                                   "evaluations": len(trace),
                                   "curve": {str(d): float(np.mean(curve_of(law, d))) for d in CHECK_DAYS}})
    E.set_forgetting(None)


def curve_of(law, days):
    """r after `days` since a single answer (stateful laws: one correct answer, then the gap)."""
    if not law.stateful:
        return law.r(np.array([days * L.DAY]))
    st = law.init(1, 1)
    l, k = np.array([0]), np.array([0])
    t0 = 10 * L.DAY + 3600.0
    law.update(st, l, k, np.array([t0]), np.array([1.0]))
    t1 = t0 + days * L.DAY
    return law.r_rows(st, l, np.array([[days * L.DAY]]), np.array([t1]))[0]


# ---------------------------------------------------------------- the detection floor (F1)
def native_world(at, m, plant, seed):
    """Answers on `at`'s schedule drawn from E3's own sequential predictive under the planted law: run_filter with
    the planted law installed, each step's answers drawn from the step's predictive P before the update reads them
    (e3_core.step wrapped). The planted law is then the exact forgetting term of the data's own predictive, so a fit
    of its family must recover it (the known answer)."""
    import e3_core as GS
    law = L.make(PLANTS[plant][0], **PLANTS[plant][1])
    rng = np.random.default_rng([seed, 7700, len(plant)])
    steps = iter(at.steps)
    orig = E.F.step

    def step(a, b, c, d, sx, v, y, adf):
        idx = next(steps)
        P = GS._probit_P(a, b, c, d, sx, v)
        yy = (rng.random(len(P)) < P).astype(float)
        at.y[idx] = yy
        return orig(a, b, c, d, sx, v, yy, adf)
    E.set_forgetting(law)
    E.F.step = step
    try:
        E.run_filter(at, m, adf=True, decay_read=True, engine="own")
    finally:
        E.F.step = orig
        E.set_forgetting(None)
    return at


def floor(plant):
    s, o = FIT_WORLDS[0]
    C, ev, co = world(s, o)
    del C, co
    with open(SCR / f"fitmodel-seed{s}-obs{o}.pkl", "rb") as f:
        m = pickle.load(f)
    # the law alone: no gap term, point items (the predictive the answers are drawn from is the filter's own)
    m = dataclasses.replace(m, meta={k: v for k, v in m.meta.items() if k != "gap"}, item_var=None)
    at = native_world(E.Att(ev), m, plant, s)
    res = {"plant": plant, "planted": PLANTS[plant], "world": [s, o], "answers": int(at.n),
           "mean_y": float(at.y.mean()), "fits": {}}
    pl = L.make(PLANTS[plant][0], **PLANTS[plant][1])
    res["planted_curve"] = {str(d): float(np.mean(curve_of(pl, d))) for d in CHECK_DAYS}
    for fam in FLOOR_FITS[plant]:
        best, trace = _fit(fam, [at], [m], FIT_LAWS[fam][2], f"floor-{plant}")
        p = _params(fam, best.x)
        law = L.make(FIT_LAWS[fam][0], **p)
        res["fits"][fam] = {"params": p, "nll_per_answer": best.fun / at.n,
                            "curve": {str(d): float(np.mean(curve_of(law, d))) for d in CHECK_DAYS}}
    for nm, law in (("NONE", L.make("none")), ("PLANTED", pl)):
        res["fits"][nm] = {"nll_per_answer": nll_sum(at, m, law)[0] / at.n}
    match = {"pow": "POW-FIT", "exp": "EXP-FIT", "rsim": "RSIM"}.get(plant)
    if match:
        errs = {d: abs(res["fits"][match]["curve"][d] - res["planted_curve"][d]) for d in res["planted_curve"]}
        res["pass"] = all(e <= FLOOR_TOL[d] for d, e in errs.items())
        res["errors"] = errs
    else:
        res["pass"] = all(res["fits"][f]["curve"]["28.0"] >= NULL_MIN for f in FLOOR_FITS[plant])
    E.set_forgetting(None)
    dump(OUT / f"floor-{plant}.json", res)
    log(f"floor {plant}: pass {res['pass']}")


# ---------------------------------------------------------------- scoring
def claims(at, m, o, snaps, cut):
    K = m.K
    out = {k: [] for k in ("n", "s_star", "mean", "lo80", "hi80", "P", "crit30", "oracle30")}
    for s in snaps:
        comps = np.asarray(s["comps"])
        learners = s["learners"]
        li = np.searchsorted(at.learners, learners)
        present = (li < at.nl) & (at.learners[np.minimum(li, at.nl - 1)] == learners)
        li = np.where(present, li, 0)
        T = np.full(len(learners), float(s["T"]))
        nq = len(learners)
        kk = np.broadcast_to(comps, (nq, len(comps)))
        Q, Sv, N = E.sites_at(o, li, T, K, read=E.CLAIM_READ_EARLIER)
        Q[~present], Sv[~present], N[~present] = 0, 0, 0
        post = E.posterior(m.prior, Q, Sv)
        bx = m.beta * np.log1p(N)
        sm = E.gauss_summary(m, (post["m"] + bx)[:, comps], post["v"][:, comps], kk, cut)
        for f in ("mean", "lo80", "hi80", "P"):
            out[f].append(np.asarray(sm[f]).ravel())
        out["n"].append(N[:, comps].ravel())
        out["s_star"].append(np.asarray(s["s_star"]).ravel())
        for f in ("crit30", "oracle30"):
            out[f].append(np.asarray(s[f]).ravel().astype(float) if f in s else np.full(nq * len(comps), np.nan))
    return {k: np.concatenate(v) for k, v in out.items()}


def readouts(D, with_fm):
    s = D["s_star"]
    cov = (D["lo80"] <= s) & (s <= D["hi80"])
    a1, a16 = D["n"] >= 1, D["n"] >= 16
    r = {"cov80_1plus": float(cov[a1].mean()), "cov80_16plus": float(cov[a16].mean()) if a16.any() else None,
         "bias_16plus": float((D["mean"] - s)[a16].mean()) if a16.any() else None,
         "n_1plus": int(a1.sum()), "n_16plus": int(a16.sum())}
    if with_fm:   # A.6.1 (ECE against the 30-day criterion less the oracle's) and A.6.2 (false mastery, reported)
        y = D["crit30"]
        ok = ~np.isnan(y)
        r["ece_minus_oracle"] = float(R.ece(D["P"][ok], y[ok]) - R.ece(D["oracle30"][ok], y[ok]))
        hi = ok & (D["P"] >= 0.95)
        r["n_hi"] = int(hi.sum())
        r["false_mastery"] = float((y[hi] == 0).mean()) if hi.sum() >= 30 else None
    return r


def gap_rows(at, K):
    """Answers that return to a component after 1-28 days without an answer on it (the dry flight's gap rows)."""
    key = at.l.astype(np.int64) * K + at.k
    oo = np.lexsort((at.t, key))
    ks, ts = key[oo], at.t[oo]
    same = np.r_[False, ks[1:] == ks[:-1]]
    gap = np.full(len(ks), np.nan)
    gap[same] = (ts[same] - ts[np.flatnonzero(same) - 1]) / E.DAY
    g = np.full(len(ks), np.nan)
    g[oo] = gap
    return (g >= 1) & (g <= 28)


def score(fam, seed, obs):
    tag = f"{fam}-seed{seed}-obs{obs}"
    path = OUT / "jobs" / f"{tag}.json"
    if path.exists():
        log(f"{tag}: have it")
        return
    t0 = time.time()
    law = law_of(fam)
    C, ev, co = world(seed, obs)
    m = calibrate(co, C, law)
    del co
    cut = C["cut"]
    res = {"family": fam, "seed": seed, "obs2pl": obs, "law": law.describe() if law else None, "base": "release_base.REL",
           "model": {"beta": m.beta, "gap_theta": (m.meta.get("gap_fit") or {}).get("theta")}}
    at = E.Att(ev)
    nll, o = nll_sum(at, m, law)
    P = o["P"]
    gr = gap_rows(at, m.K)
    res["W2"] = {**readouts(claims(at, m, o, C["snaps"], cut), True), "nll_per_answer": nll / at.n,
                 "gap_residual": float((at.y[gr] - P[gr]).mean()), "n_gap_rows": int(gr.sum()),
                 "clipped": o["clipped"], "answers": int(at.n)}
    del o, P, at, ev
    m_off = dataclasses.replace(m, beta=0.0)
    at1 = E.Att(C["w1"][0])
    o1 = E.run_filter(at1, m_off, adf=True, decay_read=True, engine="own")
    res["W1off"] = {**readouts(claims(at1, m_off, o1, [C["w1"][1]], cut), False), "clipped": o1["clipped"]}
    del o1, at1
    E.set_forgetting(law)
    w0_ob, w0_snap = R.native_w0(E, m, C["w1"][0], C["w1"][1], seed)
    at0 = E.Att(w0_ob)
    o0 = E.run_filter(at0, m, adf=True, decay_read=True, engine="own")
    res["W0"] = {**readouts(claims(at0, m, o0, [w0_snap], cut), False), "clipped": o0["clipped"]}
    res["seconds"] = time.time() - t0
    if hasattr(law, "counts"):   # MCM's bounds (Amendment 1; reporting only)
        res["law_counts"] = law.counts()
    E.set_forgetting(None)
    dump(path, res)
    log(f"{tag}: done in {res['seconds']:.0f}s")


# ---------------------------------------------------------------- report
def targets():
    """The scored targets, per OBS_2PL setting (registration, diag/E3-FORGETTING.md)."""
    T = {}
    for o in (0, 1):
        T[f"W2_cov80_1plus_o{o}"] = RS.band_target(0.75, 0.85, "A.4.1 80% band .75-.85 read as +-2 sigma")
        T[f"W2_cov80_16plus_o{o}"] = RS.band_target(0.75, 0.85, "A.4.1 80% band .75-.85 read as +-2 sigma")
        T[f"W2_bias_16plus_o{o}"] = RS.band_target(-0.10, 0.10, "Part L's BIASED limit |bias| .10 read as +-2 sigma")
        T[f"W2_ece_minus_oracle_o{o}"] = RS.band_target(-0.03, 0.03, "A.6.1: ECE within .03 of the oracle's, read "
                                                        "as a +-.03 band, +-2 sigma")
        T[f"W2_gap_residual_o{o}"] = RS.band_target(-0.03, 0.03, "dry flight R1, |gap residual| <= .03, read as +-2 sigma")
        T[f"W1off_cov80_1plus_o{o}"] = RS.band_target(0.75, 0.85, "A.4.1 80% band")
        T[f"W0_cov80_1plus_o{o}"] = RS.band_target(0.75, 0.85, "A.4.1 80% band")
    return T


READ = {"W2_cov80_1plus": ("W2", "cov80_1plus"), "W2_cov80_16plus": ("W2", "cov80_16plus"),
        "W2_bias_16plus": ("W2", "bias_16plus"), "W2_ece_minus_oracle": ("W2", "ece_minus_oracle"),
        "W2_gap_residual": ("W2", "gap_residual"), "W1off_cov80_1plus": ("W1off", "cov80_1plus"),
        "W0_cov80_1plus": ("W0", "cov80_1plus")}


def values_of(fam, seeds=SCORE_SEEDS):
    v = {}
    for o in (0, 1):
        J = [json.loads((OUT / "jobs" / f"{fam}-seed{s}-obs{o}.json").read_text()) for s in seeds]
        for t, (w, f) in READ.items():
            v[f"{t}_o{o}"] = [j[w][f] for j in J]
    return v


def report():
    res = {"registration": "diag/E3-FORGETTING.md", "selftest": selftest()}
    res["floor"] = {p: json.loads((OUT / f"floor-{p}.json").read_text()) for p in PLANTS}
    floor_ok = all(res["floor"][p]["pass"] for p in PLANTS) and res["selftest"]["pass"]
    sens = {f: json.loads((OUT / "jobs" / f"{f}-seed2-obs0.json").read_text()) for f in ("NONE", "SENS-EXP1")}
    dl = {t: abs(sens["SENS-EXP1"][w][f] - sens["NONE"][w][f]) for t, (w, f) in READ.items() if w == "W2"}
    res["F3_sensitivity"] = {"abs_delta": dl, "pass": sum(d > SENS_DELTA for d in dl.values()) >= SENS_K}
    T = targets()
    values = {f: values_of(f) for f in FAMILIES}
    res["values"] = values
    plant = RS.plant_family(values, T, "NONE")   # plumbing fix 23 Nov (was values["NONE"]: a KeyError)
    vv = dict(values, **plant)
    pr = RS.score(dict({f: [f] for f in CANDIDATES}, PLANT=["PLANT"]), vv, T, n_boot=2000, seed=0)
    res["F2_plant"] = {"top": pr["top"], "posterior": pr["families"]["PLANT"]["posterior"],
                       "p_top": pr["families"]["PLANT"]["p_top"], "pass": pr["top"] == "PLANT"}
    cand = RS.score({f: [f] for f in CANDIDATES}, values, T, n_boot=2000, seed=0)
    res["score_candidates"] = cand
    res["fits"] = {f: json.loads((OUT / f"fit-{f}.json").read_text()) for f in FIT_LAWS}
    if not (floor_ok and res["F2_plant"]["pass"]):
        verdict = "E3 FORGETTING: FLOOR FAILED; no default proposed"
    elif not res["F3_sensitivity"]["pass"]:
        verdict = "E3 FORGETTING: TARGETS BLIND TO THE LAW; no default proposed"
    else:
        top = cand["top"]
        verdict = f"E3 FORGETTING: {top} " + ("CLEAR" if cand["clear"] else "LEADING, NOT CLEAR")
        verdict += "; ADEQUATE" if cand["adequate"] else \
            f"; INADEQUATE AT {', '.join(cand['families'][top]['best_cell_misses'])}"
    res["verdict"] = verdict
    dump(OUT / "result.json", res)
    print(verdict)
    for f in cand["order"]:
        c = cand["families"][f]
        print(f"{f:8s} post {c['posterior']:.3f} [{c['boot_2.5']:.3f}, {c['boot_97.5']:.3f}] P(top) {c['p_top']:.3f} "
              f"misses {c['best_cell_misses']}")


def table():
    """Markdown summary of result.json (reporting only)."""
    r = json.loads((OUT / "result.json").read_text())
    c = r["score_candidates"]
    T = list(c["targets"])
    print("| family | P [95%] | P(top) | " + " | ".join(t.replace("_o", " o") for t in T) + " |")
    print("|---" * (3 + len(T)) + "|")
    for f in c["order"]:
        fx = c["families"][f]
        means = [float(np.mean(r["values"][f][t])) for t in T]
        print(f"| {f} | {fx['posterior']:.3f} [{fx['boot_2.5']:.3f}, {fx['boot_97.5']:.3f}] | {fx['p_top']:.2f} | "
              + " | ".join(f"{m:+.3f} ({fx['best_cell_z'][t]:+.1f})" for m, t in zip(means, T)) + " |")


def run_all(lanes=2):
    """The whole comparison in order, each step a subprocess, `lanes` at a time, skipping any output already on disk
    (restartable): world caches (release base), the fit worlds' no-forgetting calibrations, the fits, the floor
    plants, every scoring job, then the report. World caches and fit models go to EST_SCRATCH / EF_SCRATCH."""
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    import release_base as RB
    os.environ.setdefault("OVERRIDE", ",".join(RB.REL_OVERRIDE))
    os.environ.setdefault("W1_INDEP_SITTING", "1")
    me = [sys.executable, str(Path(__file__).resolve())]

    def phase(name, cmds):
        cmds = [c for c in cmds if c is not None]
        log(f"{name}: {len(cmds)} to run")

        def one(c):
            p = subprocess.run(c, cwd=WM)
            if p.returncode:
                raise SystemExit(f"{name}: {' '.join(c[1:])} failed (exit {p.returncode})")
        with ThreadPoolExecutor(max(1, lanes)) as ex:
            list(ex.map(one, cmds))
    worlds = list(FIT_WORLDS) + [(s, o) for s in SCORE_SEEDS for o in (0, 1)]
    phase("world caches", [None if R.cache_path(s, o, None).exists() else
                           [sys.executable, str(WM / "estimator_recovery.py"), "--cache", str(s), str(o)]
                           for s, o in worlds])
    phase("fit models", [None if (SCR / f"fitmodel-seed{s}-obs{o}.pkl").exists() else me + ["--fitmodel", str(s), str(o)]
                         for s, o in FIT_WORLDS])
    phase("fits", [None if (OUT / f"fit-{f}.json").exists() else me + ["--fit", f] for f in FIT_LAWS])
    phase("floor", [None if (OUT / f"floor-{p}.json").exists() else me + ["--floor", p] for p in PLANTS])
    jobs = [(f, s, o) for f in FAMILIES for s in SCORE_SEEDS for o in (0, 1)] + [("NONE", 2, 0), ("SENS-EXP1", 2, 0)]
    phase("scoring", [None if (OUT / "jobs" / f"{f}-seed{s}-obs{o}.json").exists() else me + ["--score", f, str(s), str(o)]
                      for f, s, o in jobs])
    report()


def selftest():
    return {"laws": L.selftest(), "rival_score": RS.selftest(), "pass": L.selftest()["pass"] and RS.selftest()["pass"]}


def digest(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(Path(p).read_bytes())
    return h.hexdigest()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--fitmodel", nargs=2, type=int)
    ap.add_argument("--fit")
    ap.add_argument("--floor")
    ap.add_argument("--score", nargs=3)
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--lanes", type=int, default=2)
    a = ap.parse_args()
    if a.selftest:
        r = selftest()
        print(r)
        sys.exit(0 if r["pass"] else 1)
    if a.fitmodel:
        fitmodel(*a.fitmodel)
    if a.fit:
        fit(a.fit)
    if a.floor:
        floor(a.floor)
    if a.score:
        score(a.score[0], int(a.score[1]), int(a.score[2]))
    if a.report:
        report()
    if a.table:
        table()
    if a.all:
        run_all(a.lanes)
