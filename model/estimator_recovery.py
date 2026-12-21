"""State-estimator recovery test: W0 (native), W1 (planted static states), W2 (moving states), with the external
criterion of Amendment 1. Rules written before any run: traces/estimator_recovery.md Part A. Design:
the state-estimator design note of 4 Nov 2026 (sections 1-10, Amendment 1 governs). Reads no corpus.

    python3 estimator_recovery.py --cutoff                 # A.8: the frozen cut-off c, from the world only
    python3 estimator_recovery.py --cache SEED OBS2PL [PROBE]          # world, truth, criterion, oracle -> scratch
    python3 estimator_recovery.py --est SEED OBS2PL VARIANT [PROBE]    # estimator variant on a cached world
    python3 estimator_recovery.py --report                 # Part B pooled metrics -> out/estimator/recovery.json
    python3 estimator_recovery.py --triage-report          # Part C -> out/estimator/triage.json
    python3 estimator_recovery.py --partj SEED OBS2PL [--item-pool eb:1] [--gap-term step+dose@all]
                                                           # Part J; Part L (10 Nov): the flown E3's two options

Part L (out/audit/flown-e3-recovery-registration-2026-11-10.md; the E3 that flies in flight 2, preflight2.run_e3): --item-pool RULE:S passes
item_pool=(RULE, S) and --gap-term FORM passes gap_term=FORM to estimator.calibrate in --partj only. Both default off,
and off is byte-identical to the code before them (the calibrate call, W0, the output paths and the job json are
unchanged). On, the job json and rows carry a tag naming the options, so they never overwrite Part J's, and W0 draws
its answers with the fitted gap offset (E3's own generative model now includes it).

This file is the only one that reads the world's true state (truth s*, the criterion and its oracle). The estimator
(estimator.py) is called with observable arrays only. world.py's defaults are not changed: N_LEARNERS and OBS_2PL are
set on the imported module for this run alone.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "estimator"
SCRATCH = Path(os.environ.get("EST_SCRATCH", "/tmp/estimator-recovery"))
N_TOTAL, N_CAL = 4000, 2000
W1_DAY = 90
LAST_DAY = 180
CLAIM_DAYS = (2, 5, 12, 30, 46, 48, 52, 60, 75, 91, 93, 97, 105, 120, 136, 140, 150, 180)
BINS = ((0, 0), (1, 1), (2, 3), (4, 7), (8, 15), (16, 31), (32, 10 ** 9))
BIN_NAMES = ("0", "1", "2-3", "4-7", "8-15", "16-31", "32+")
W1_BIN_MAX = 48
# Part E harness fix, APPLIED from Part I on (default 1; set W1_INDEP_SITTING=0 to reproduce Parts B-D): under PSTATE every answer_short of a learner on component k in
# one sitting reads one shared uniform, so W1's up-to-48 answers per cell were near-copies of one draw (dispersion 22x
# the independent value at 16+). 1: plant_w1 starts a new probe sitting before each answer round, so each W1 answer
# draws its own U, as practice answers (attempt) do. Applied from Part I on.
W1_INDEP_SITTING = int(os.environ.get("W1_INDEP_SITTING", "1"))
ORACLE_REPS = 200
CRIT_ITEMS, CRIT_PASS = 10, 8
COVER = {50: (0.45, 0.55), 80: (0.75, 0.85), 95: (0.92, 0.97)}
GAUSS_ARMS = ("E3", "E3-L", "E3-0", "E0", "E2")
ALL_ARMS = GAUSS_ARMS + ("E1",)
if os.environ.get("EST_SMOKE"):  # a small run that exercises every path; its output is never reported
    N_TOTAL, N_CAL, W1_DAY, LAST_DAY, CLAIM_DAYS, ORACLE_REPS = 400, 200, 47, 50, (2, 12, 46, 48, 50), 5
    OUT = Path(os.environ.get("EST_SCRATCH", "/tmp/estimator-recovery")) / "smoke-out"


def load_world(obs):
    import world as W
    W.N_LEARNERS = N_TOTAL
    W.OBS_2PL = int(obs)
    return W


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ---------------------------------------------------------------- truth (reads the world)

def tau_ref(W, w, draws=20):
    wb = W.branch(w)
    out = np.zeros((W.N_LEARNERS, W.N_DOMAINS))
    idx = np.arange(W.N_LEARNERS)
    for d in W.TAUGHT:
        out[:, d] = np.mean([W.effort(wb, idx, d) for _ in range(draws)], 0)
    return out


def delta_ref(W, w):
    return np.array([w.delta_item[w.practice_items[k, :w.practice_n[k]]].mean() for k in range(W.K)])


def s_star(W, theta, L, tau, dref, comps):
    """The design note's s* (Part A.1) for components `comps` (columns)."""
    th = theta[:, comps]
    kap = W.known(th / L[:, comps])
    eta = W.ability(th) - dref[comps][None, :] + W.ZETA * tau[:, np.asarray(comps) // W.PER_DOMAIN]
    return np.log(W.respond(W.logistic_resp(eta), kap) / (1 - W.respond(W.logistic_resp(eta), kap)))


def taught(W, day):
    q_hi = (day - 1) // W.DAYS_PER_COMP
    return [W.comp(d, q) for d in W.TAUGHT for q in range(min(q_hi, W.PER_DOMAIN - 1) + 1)]


def criterion(W, w, seed, day, comps, reps, horizon, tag=0):
    """Pass (>= 8 of 10) on fresh CR items per component after `horizon` days without practice; reps replicates,
    each on its own stream. Returns (N, len(comps), len(reps)) bool."""
    wb = W.branch(w)
    W.decay_to(wb, W.calendar(wb.day) + horizon)
    out = np.zeros((W.N_LEARNERS, len(comps), len(reps)), bool)
    for j, k in enumerate(comps):
        for r_i, r in enumerate(reps):
            wb.rng = np.random.default_rng([seed, 9100, day, k, r, horizon, tag])
            if W.OBS_2PL:
                wb.obs_rng = np.random.default_rng([seed, 9101, day, k, r, horizon, tag])
            y, _ = W.test_score(wb, k // W.PER_DOMAIN, n_items=CRIT_ITEMS, fmt="cr", dist=0.0, comps=[k],
                                select=False, raw=True)
            out[:, j, r_i] = y.sum(1) >= CRIT_PASS
    return out


def snapshot(W, w, seed, day, comps, learners, oracle=True):
    tau = tau_ref(W, w)
    dref = delta_ref(W, w)
    L = w.limit()
    rec = {"day": day, "comps": np.array(comps), "learners": learners,
           "s_star": s_star(W, w.theta, L, tau, dref, comps)[learners],
           "tau": tau[learners][:, np.asarray(comps) // W.PER_DOMAIN],
           "crit30": criterion(W, w, seed, day, comps, [1000], 30)[learners, :, 0],
           "crit7": criterion(W, w, seed, day, comps, [1000], 7)[learners, :, 0]}
    if oracle:
        rec["oracle30"] = criterion(W, w, seed, day, comps, range(ORACLE_REPS), 30)[learners].mean(-1)
    return rec


# ---------------------------------------------------------------- the cut-off (A.8)

def cutoff(obs, seed=0):
    W = load_world(obs)
    w = W.build(seed)
    for _ in range(W1_DAY):
        W.school_day(w)
    comps = taught(W, W1_DAY)
    cal = np.arange(N_CAL)
    tau = tau_ref(W, w)[cal][:, np.asarray(comps) // W.PER_DOMAIN]
    th = w.theta[cal][:, comps]
    dref = delta_ref(W, w)[comps]
    eta = W.ability(np.median(th)) - np.median(dref) + W.ZETA * np.median(tau)
    p = W.respond(W.logistic_resp(eta), W.known(W.auto_at(W.ROLE_AUTO_KNOW)))
    return {"obs2pl": obs, "seed": seed, "day": W1_DAY, "median_theta": float(np.median(th)),
            "median_delta_ref": float(np.median(dref)), "median_tau_ref": float(np.median(tau)),
            "c": float(np.log(p / (1 - p)))}


def frozen_cut(obs):
    d = json.loads((OUT / "cutoff.json").read_text())
    return d[str(obs)]["c"]


# ---------------------------------------------------------------- one job

def plant_w1(W, w, seed, cut, oracle=True):
    """W1: branch at W1_DAY, plant one taught component per evaluation learner, answer with answer_short."""
    rng = np.random.default_rng([seed, 9200])
    wp = W.branch(w)
    comps = taught(W, W1_DAY)
    ev = np.arange(N_CAL, N_TOTAL)
    tau = tau_ref(W, wp)
    dref = delta_ref(W, wp)
    L = wp.limit()
    kp = rng.choice(comps, size=len(ev))
    near = rng.random(len(ev)) < 0.5
    target = cut + np.where(near, rng.uniform(-0.5, 0.5, len(ev)), rng.uniform(-2, 2, len(ev)))
    Lk = L[ev, kp]
    lo, hi = np.full(len(ev), np.log(1e-3)), np.log(Lk)

    def s_of(th):
        tt = wp.theta.copy()
        tt[ev, kp] = th
        return s_star(W, tt, L, tau, dref, list(range(W.K)))[ev, kp]

    s_lo, s_hi = s_of(np.exp(lo)), s_of(np.exp(hi))
    for _ in range(50):
        mid = (lo + hi) / 2
        up = s_of(np.exp(mid)) < target
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    th = np.exp((lo + hi) / 2)
    clipped = (target > s_hi) | (target < s_lo)
    wp.theta[ev, kp] = th
    wp.peak = np.maximum(wp.peak, wp.theta)
    # counts per (learner, component): a bin uniformly, then a count uniformly within it
    nb = rng.integers(0, len(BINS), size=(len(ev), len(comps)))
    lo_b = np.array([b[0] for b in BINS])[nb]
    hi_b = np.minimum(np.array([b[1] for b in BINS])[nb], W1_BIN_MAX)
    cnt = lo_b + (rng.random(nb.shape) * (hi_b - lo_b + 1)).astype(int)
    rows = {k: [] for k in ("l", "i", "y")}
    sparse = bool(getattr(W, "SPARSE_ITEMS", 0))
    vrng = np.random.default_rng([seed, 9201]) if sparse else None
    for r in range(int(cnt.max())):
        if W1_INDEP_SITTING:
            W.new_sitting(wp)  # no draw: only probe_u's key changes, so w.rng stays aligned
        for j, k in enumerate(comps):
            who = np.flatnonzero(cnt[:, j] > r)
            if not len(who):
                continue
            items = wp.practice_items[k, rng.integers(0, wp.practice_n[k], size=len(who))]
            if sparse:  # SPARSE_ITEMS: a variant per answer (own stream), answered on its base item
                var = W.sparse_variant(wp, np.full(len(who), k), vrng)
                items = wp.var_base[var]
            for it in np.unique(items):
                sel = items == it
                sub = ev[who[sel]]
                if sparse:
                    y, _ = W.answer_short(wp, sub, k // W.PER_DOMAIN, int(it), var=var[sel])
                    rows["i"].append(var[sel])
                else:
                    y, _ = W.answer_short(wp, sub, k // W.PER_DOMAIN, int(it))
                    rows["i"].append(np.full(len(sub), it))
                rows["l"].append(sub)
                rows["y"].append(y.astype(float))
    l = np.concatenate(rows["l"])
    it = np.concatenate(rows["i"]).astype(np.int64)
    n = len(l)
    cal90 = W.calendar(W1_DAY)
    from estimator import Obs, DAY
    if sparse:
        ob = Obs(l, it, it // W.SPARSE_V, np.concatenate(rows["y"]), cal90 * DAY + 0.9 * DAY * np.arange(n) / n,
                 wp.item_mc[wp.var_base[it]].astype(bool), np.zeros(n, np.int8))
    else:
        ob = Obs(l, it, it // W.ITEMS_PER_COMP, np.concatenate(rows["y"]), cal90 * DAY + 0.9 * DAY * np.arange(n) / n,
                 wp.item_mc[it].astype(bool), np.zeros(n, np.int8))
    snap = snapshot(W, wp, seed, W1_DAY, comps, ev, oracle=oracle)
    snap["planted"] = (np.asarray(comps)[None, :] == kp[:, None])
    snap["clipped"] = int(clipped.sum())
    snap["T"] = (cal90 + 1) * DAY
    return ob, snap


PROBES = {"base": {}, "memory": {"MEM_FAST": 0.0, "MEM_DUR": 0.0}, "load": {"GAMMA_R": 0.0}, "idio": {"IDIO_SD": 0.0},
          "effort": {"DAILY_SD": 0.0, "STATE_SD": 0.0}, "mc": {"MC_SHARE": 0.0}, "learning": {"G_PRACTICE": 0.0},
          "assistance": {"HELP_PROP": 0.0, "PARENT_HELP": 0.0},
          # step 4 (C.4b)
          "known": {"USE_KNOWN": 0}, "traps": {"TRAP_SHARE": 0.0},
          # C.5(2): all nuisance terms off at once (A), and with the known-state switch off too (B)
          "alloffA": {"MEM_FAST": 0.0, "MEM_DUR": 0.0, "GAMMA_R": 0.0, "IDIO_SD": 0.0, "DAILY_SD": 0.0, "STATE_SD": 0.0,
                      "MC_SHARE": 0.0, "HELP_PROP": 0.0, "PARENT_HELP": 0.0, "TRAP_SHARE": 0.0},
          "alloffB": {"MEM_FAST": 0.0, "MEM_DUR": 0.0, "GAMMA_R": 0.0, "IDIO_SD": 0.0, "DAILY_SD": 0.0, "STATE_SD": 0.0,
                      "MC_SHARE": 0.0, "HELP_PROP": 0.0, "PARENT_HELP": 0.0, "TRAP_SHARE": 0.0, "USE_KNOWN": 0},
          # Part E.4: world B and the probe base with W1's right/wrong draws independent (PSTATE off). probe_u always
          # makes its main-stream draw and PSTATE is out of attempt's scope, so only W1's answers change.
          "alloffB-indep": {"MEM_FAST": 0.0, "MEM_DUR": 0.0, "GAMMA_R": 0.0, "IDIO_SD": 0.0, "DAILY_SD": 0.0,
                            "STATE_SD": 0.0, "MC_SHARE": 0.0, "HELP_PROP": 0.0, "PARENT_HELP": 0.0, "TRAP_SHARE": 0.0,
                            "USE_KNOWN": 0, "PSTATE": 0},
          "base-indep": {"PSTATE": 0}}
# lazy-single and lazy-single-fe name the first build's engine ("fstep"), which is not in this repository:
# estimator.run_filter stops on them with a message. Every other variant runs on E3's own engine.
VARIANTS = {"lazy-single": dict(composites=False, decay_read=False, engine="fstep"),
            "read-single": dict(composites=False, decay_read=True, engine="own"),
            "lazy-comp": dict(composites=True, decay_read=False, engine="own"),
            "read-comp": dict(composites=True, decay_read=True, engine="own"),
            # step 3 (C.3): the first-encounter prior, on each step-1 estimator
            "lazy-single-fe": dict(composites=False, decay_read=False, engine="fstep", first_encounter=3),
            "read-comp-fe": dict(composites=True, decay_read=True, engine="own", first_encounter=3),
            # step 4 (C.4a): W0 and W1 only
            "read-single-fe": dict(composites=False, decay_read=True, engine="own", first_encounter=3, no_w2=True),
            "read-single-fe-mc": dict(composites=False, decay_read=True, engine="own", first_encounter=3, no_w2=True,
                                      mc_floor=0.18),
            # C.4d: the reference item from CR items only
            "read-single-fe-cr": dict(composites=False, decay_read=True, engine="own", first_encounter=3, no_w2=True,
                                      ref_cr_only=True),
            "read-comp-cr": dict(composites=True, decay_read=True, engine="own", ref_cr_only=True),
            # Part I: the acceptance configuration. Decay before read, single-component answers, first-encounter
            # prior, CR-only reference, no MC term; run with W1_INDEP_SITTING=1. W0, W1 and W2.
            "accept": dict(composites=False, decay_read=True, engine="own", first_encounter=3, ref_cr_only=True)}


def world_tag():
    """Part M (10 Nov; out/ledger/prior-sim-gap-sparse.json): the world switches that are on, from OVERRIDE (world.py's
    own mechanism, read here so the tag is known before world is imported). Empty when all are off: every path is then
    unchanged."""
    on = {p.split("=")[0]: p.split("=")[1] for p in filter(None, os.environ.get("OVERRIDE", "").split(","))}
    t = "".join(f"-w{n.lower().replace('_', '')}" for n in ("GAP_DROP", "SPARSE_ITEMS", "SLOPE_HET")
                if on.get(n, "0") not in ("0", ""))
    if t and "GAP_STEP" in on:  # the report-only real-size drop arm (its eta step named in the tag)
        t += f"-step{on['GAP_STEP']}"
    return t


def cache_path(seed, obs, probe):
    return SCRATCH / f"world-{probe or 'full'}{'-w1indep' if W1_INDEP_SITTING else ''}{world_tag()}-seed{seed}-obs{obs}.pkl"


def build_cache(seed, obs, probe=None):
    """The world run, truth, criterion and oracle, once (Part B's procedure); probes stop at W1_DAY."""
    import pickle
    import estimator as E
    W = load_world(obs)
    for k_, v_ in (PROBES[probe] if probe else {}).items():
        setattr(W, k_, type(getattr(W, k_))(v_))
    cut = frozen_cut(obs)
    t0 = time.time()
    w = W.build(seed)
    snaps, w1 = [], None
    last = W1_DAY if probe else LAST_DAY
    for day in range(last + 1):
        if day in CLAIM_DAYS and not probe:
            s = snapshot(W, w, seed, day, taught(W, day), np.arange(N_CAL, N_TOTAL))
            s["T"] = W.calendar(day) * E.DAY
            snaps.append(s)
        if day == W1_DAY:
            w1 = plant_w1(W, w, seed, cut, oracle=not probe)
            log(f"seed {seed} obs {obs} {probe or 'full'}: W1 planted ({len(w1[0])} answers, {w1[1]['clipped']} clipped)")
        if day < last:
            W.school_day(w)
    n_short = W.K * W.ITEMS_PER_COMP
    item_comp = np.r_[np.arange(n_short) // W.ITEMS_PER_COMP, np.full(len(w.delta_item) - n_short, -1)]
    comp_items = {n_short + e * W.COMPOSITE_ITEMS + j: list(comps) for e, (_, comps) in enumerate(w.hyper)
                  for j in range(W.COMPOSITE_ITEMS)}
    tabs = W.logged_items(w) if getattr(W, "SPARSE_ITEMS", 0) else None
    if tabs:  # Part M, SPARSE_ITEMS: the logged ids are variants; composites shifted after them
        item_comp = tabs["item_comp"]
        comp_items = {i + tabs["shift"]: c for i, c in comp_items.items()}
    lg = W.logs(w)
    keep = ("learner", "day", "item", "comp", "correct", "help")
    cache = {"seed": seed, "obs": obs, "probe": probe, "cut": cut, "K": W.K, "item_comp": item_comp,
             "item_comps": E.item_components(item_comp, comp_items), "item_mc": w.item_mc.copy(),
             "cal": np.array([W.calendar(d_) for d_ in range(last + 1)]), "log": {k_: lg[k_] for k_ in keep},
             "snaps": snaps, "w1": w1, "delta_item": w.delta_item.copy(),
             "item_a": None if w.item_a is None else w.item_a.copy()}
    if tabs:
        cache.update({"item_comps": E.item_components(item_comp, comp_items), "item_mc": tabs["item_mc"],
                      "delta_item": tabs["delta_item"], "item_a": tabs["item_a"], "var_z": w.var_z.copy()})
    if getattr(W, "GAP_DROP", 0):
        cache["gap_drop_stats"] = w.gap_drop_stats.tolist()   # short answers, those with the drop, summed drop
    SCRATCH.mkdir(parents=True, exist_ok=True)
    with open(cache_path(seed, obs, probe), "wb") as f:
        pickle.dump(cache, f, protocol=4)
    log(f"seed {seed} obs {obs} {probe or 'full'}: world cached in {time.time() - t0:.0f}s")


def run_est(seed, obs, variant, probe=None):
    import pickle
    import estimator as E
    with open(cache_path(seed, obs, probe), "rb") as f:
        C = pickle.load(f)
    V = VARIANTS[variant]
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)  # COMPOSITE_CR (world default 1): composite items are CR
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=V["composites"])
    del C["log"]  # memory: three jobs share 15 GB with other agents' runs
    ev_ob = ob.subset(ob.l >= N_CAL)
    cal_ob = ob.subset(ob.l < N_CAL)
    del ob
    model = E.calibrate(cal_ob, C["item_comp"], C["item_mc"], C["K"], log=log,
                        decay_read=V["decay_read"], engine=V["engine"], first_encounter=V.get("first_encounter", 0),
                        mc_floor=V.get("mc_floor"), ref_cr_only=V.get("ref_cr_only", False), **E.E3_EARLIER)
    del cal_ob
    import gc
    gc.collect()
    cut = C["cut"]
    res = {"seed": seed, "obs2pl": obs, "variant": variant, "probe": probe, "cut": cut,
           "model": model_summary(model, C)}
    worlds = []
    if not probe and not V.get("no_w2"):
        res["W2"] = evaluate(E, model, ev_ob, C["snaps"], cut, None, None, world="W2", seed=seed,
                             engine=V["engine"])
        worlds.append("W2")
    res["W1"] = evaluate(E, model, C["w1"][0], [C["w1"][1]], cut, None, None, world="W1", seed=seed, engine=V["engine"])
    w0_ob, w0_snap = native_w0(E, model, C["w1"][0], C["w1"][1], seed)
    res["W0"] = evaluate(E, model, w0_ob, [w0_snap], cut, None, None, world="W0", seed=seed, engine=V["engine"])
    worlds += ["W1", "W0"]
    tag = f"{variant}-{probe}" if probe else variant
    tag += "-w1indep" if W1_INDEP_SITTING else ""  # Part G: never overwrite the shared-draw jobs of Parts B-F
    rows = {f"{wn}_{k}": v for wn in worlds for k, v in res[wn].pop("rows").items()}
    np.savez_compressed(SCRATCH / f"rows-{tag}-seed{seed}-obs{obs}.npz", **rows)
    (OUT / "triage").mkdir(parents=True, exist_ok=True)
    (OUT / "triage" / f"job-{tag}-seed{seed}-obs{obs}.json").write_text(json.dumps(res, indent=1, default=float))
    log(f"seed {seed} obs {obs} {tag}: done")


def run_ccheck(seed, obs):
    """C.4c: the composite bug check. One read-comp calibration; the real W2 with the composite flag per claim; then
    W0-comp, E3's own model regenerating every evaluation answer (beta = 0, so the truth is static and the same with or
    without composite rows), scored with and without the composite rows."""
    import dataclasses
    import pickle
    import estimator as E
    with open(cache_path(seed, obs, None), "rb") as f:
        C = pickle.load(f)
    V = VARIANTS["read-comp"]
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=True)
    del C["log"]
    ev_ob, cal_ob = ob.subset(ob.l >= N_CAL), ob.subset(ob.l < N_CAL)
    del ob
    model = E.calibrate(cal_ob, C["item_comp"], C["item_mc"], C["K"], log=log, decay_read=True, engine="own",
                        **E.E3_EARLIER)
    del cal_ob
    cut = C["cut"]
    out = {}
    real = evaluate(E, model, ev_ob, C["snaps"], cut, None, None, world="W2", seed=seed, engine="own")
    np.savez_compressed(SCRATCH / f"rows-ccheck-real-seed{seed}-obs{obs}.npz", **{f"W2_{k}": v for k, v in real.pop("rows").items()})
    log("ccheck: real W2 done")
    m0 = dataclasses.replace(model, beta=0.0)
    rng = np.random.default_rng([seed, 9500])
    learners = np.unique(ev_ob.l)
    K = m0.K
    g = rng.standard_normal(len(learners))
    u = rng.standard_normal((len(learners), K)) * np.sqrt(m0.prior.D)[None, :]
    st = m0.prior.mu[None, :] + m0.prior.W[:, 0][None, :] * g[:, None] + u
    pos = np.searchsorted(learners, ev_ob.l)
    M = ev_ob.S >= 0
    sk = np.where(M, st[pos[:, None], np.maximum(ev_ob.S, 0)], 0.0)
    eta = sk.sum(1) / M.sum(1)
    a, b, c, d, _ = m0.items()
    it = ev_ob.i
    P = c[it] + (d[it] - c[it]) * E.sigmoid(a[it] * (eta - b[it]))
    nat = dataclasses.replace(ev_ob, y=(rng.random(len(P)) < P).astype(float))
    snaps = []
    for sn in C["snaps"]:
        comps = np.asarray(sn["comps"])
        li = np.searchsorted(learners, sn["learners"])
        snaps.append({"day": sn["day"], "comps": comps, "learners": sn["learners"], "T": sn["T"], "tau": sn["tau"],
                      "s_star": E.to_ref(m0, st[li][:, comps], comps[None, :])})
    for tag, o_ in (("comp", nat), ("single", nat.single())):
        r_ = evaluate(E, m0, o_, snaps, cut, None, None, world="W0c", seed=seed, engine="own")
        np.savez_compressed(SCRATCH / f"rows-ccheck-native-{tag}-seed{seed}-obs{obs}.npz",
                            **{f"W2_{k}": v for k, v in r_.pop("rows").items()})
        out[tag] = r_["diag"]
        log(f"ccheck: native {tag} done")
    (OUT / "triage").mkdir(parents=True, exist_ok=True)
    (OUT / "triage" / f"ccheck-seed{seed}-obs{obs}.json").write_text(json.dumps({"real": real["diag"], **out,
                                                                               "model": model_summary(model, C)}, indent=1, default=float))


def run_oracle(seed, obs=0, probe="alloffB"):
    """C.6: W1 of a probe world scored with calibrations from the calibration cohort (cal), from W1's own answers
    (own), and the two swaps (items-own, prior-own)."""
    import dataclasses
    import pickle
    import estimator as E
    with open(cache_path(seed, obs, probe), "rb") as f:
        C = pickle.load(f)
    V = VARIANTS["read-comp-cr"]
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=V["composites"])
    kw = dict(decay_read=V["decay_read"], engine=V["engine"], ref_cr_only=True, **E.E3_EARLIER)
    m_cal = E.calibrate(ob.subset(ob.l < N_CAL), C["item_comp"], C["item_mc"], C["K"], log=log, **kw)
    w1_ob, w1_snap = C["w1"]
    m_own = E.calibrate(w1_ob, C["item_comp"], C["item_mc"], C["K"], log=log, **kw)
    models = {"cal": m_cal, "own": m_own,
              "items-own": dataclasses.replace(m_own, prior=m_cal.prior),
              "prior-own": dataclasses.replace(m_cal, prior=m_own.prior)}
    for tag, m in models.items():
        r_ = evaluate(E, m, w1_ob, [w1_snap], C["cut"], None, None, world="W1", seed=seed, engine=V["engine"])
        np.savez_compressed(SCRATCH / f"rows-oracle-{tag}-seed{seed}-obs{obs}.npz",
                            **{f"W1_{k}": v for k, v in r_.pop("rows").items()})
        log(f"oracle {tag}: done")


def run_anchored(seed, obs=0, probe="alloffB"):
    """C.7: cal's prior and scale held fixed; items re-fitted on W1's own answers by the stage-3 procedure."""
    import dataclasses
    import pickle
    import estimator as E
    with open(cache_path(seed, obs, probe), "rb") as f:
        C = pickle.load(f)
    V = VARIANTS["read-comp-cr"]
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=V["composites"])
    m = E.calibrate(ob.subset(ob.l < N_CAL), C["item_comp"], C["item_mc"], C["K"], log=log,
                    decay_read=V["decay_read"], engine=V["engine"], ref_cr_only=True, **E.E3_EARLIER)
    w1_ob, w1_snap = C["w1"]
    at = E.Att(w1_ob)
    item_comp, K = C["item_comp"], C["K"]
    group = np.where(item_comp >= 0, item_comp, K)
    a, b, c, d, beta = m.items()
    for p_ in range(2):
        mm = dataclasses.replace(m, a=a, b=b, beta=float(beta))
        o = E.run_filter(at, mm)
        a, b, beta, ok = E.GS.fit_items_filter(o["m"], o["v"], at.x, at.i, at.y, np.ones(at.n), c, d, group,
                                               len(item_comp), a, b, beta)
        log(f"anchored refit pass {p_ + 1}: beta {beta:.3f}; items with own a, b {int(ok.sum())}")
    mc = C["item_mc"].astype(bool)
    a_ref, b_ref = m.a_ref.copy(), m.b_ref.copy()
    for k in range(K):
        sel = (item_comp == k)
        if (sel & ~mc).any():
            sel = sel & ~mc
        if sel.any():
            a_ref[k], b_ref[k] = float(np.exp(np.log(a[sel]).mean())), float(b[sel].mean())
    m2 = dataclasses.replace(m, a=a, b=b, beta=float(beta), a_ref=a_ref, b_ref=b_ref)
    r_ = evaluate(E, m2, w1_ob, [w1_snap], C["cut"], None, None, world="W1", seed=seed, engine=V["engine"])
    np.savez_compressed(SCRATCH / f"rows-anchored-seed{seed}-obs{obs}.npz",
                        **{f"W1_{k_}": v for k_, v in r_.pop("rows").items()})
    log("anchored: done")


J_INFL = (1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8)
# Part L: the flown E3's options (set by main from --item-pool / --gap-term; None = off, the default)
FLOWN = {"item_pool": None, "gap_term": None}


def _flown_kw():
    """The calibrate keywords for the options that are on (empty when both are off, so the call is unchanged)."""
    return {k: v for k, v in FLOWN.items() if v is not None}


def _flown_tag():
    kw = _flown_kw()
    if not kw:
        return ""
    t = ""
    if "item_pool" in kw:
        t += f"-pool{kw['item_pool'][0]}{kw['item_pool'][1]:g}"
    if "gap_term" in kw:
        t += f"-gap{kw['gap_term'].replace('+', '').replace('@', '-')}"
    return t


def _jdefault(o):
    return o.tolist() if isinstance(o, np.ndarray) else float(o)


def run_partj(seed, obs):
    """Part J: the configuration on a -w1indep cache. W1 scored twice (practice growth on, as Part I; and off,
    beta = 0 in the filter and the claim, J(1)); W0 and W2 as Part I. E3 also summarised with its posterior variance
    times each k in J_INFL (J(2)). Rows -> SCRATCH/rows-partj-seed*-obs*.npz; job json -> out/estimator/partj/."""
    import dataclasses
    import pickle
    import estimator as E
    assert W1_INDEP_SITTING, "Part J runs with W1_INDEP_SITTING=1"
    with open(cache_path(seed, obs, None), "rb") as f:
        C = pickle.load(f)
    V = VARIANTS["accept"]
    cal = C["cal"]
    C["item_mc"] = C["item_mc"] & (C["item_comp"] >= 0)
    ob = E.observe(C["log"], C["item_comps"], C["item_mc"], lambda d_: int(cal[d_]), composites=V["composites"])
    del C["log"]
    ev_ob, cal_ob = ob.subset(ob.l >= N_CAL), ob.subset(ob.l < N_CAL)
    del ob
    if "var_z" in C:
        C["_cal_items"] = np.asarray(cal_ob.i, np.int64)
    model = E.calibrate(cal_ob, C["item_comp"], C["item_mc"], C["K"], log=log, decay_read=V["decay_read"],
                        engine=V["engine"], first_encounter=V["first_encounter"], mc_floor=None,
                        ref_cr_only=V["ref_cr_only"], **{**E.E3_EARLIER, **_flown_kw()})
    del cal_ob
    cut = C["cut"]
    m_off = dataclasses.replace(model, beta=0.0)
    res = {"seed": seed, "obs2pl": obs, "cut": cut, "model": model_summary(model, C), "infl": list(J_INFL)}
    tag = _flown_tag()
    if tag:
        res["flown"] = {"tag": tag, **{k: list(v) if isinstance(v, tuple) else v for k, v in _flown_kw().items()}}
    kw = dict(seed=seed, engine=V["engine"], infl=J_INFL)
    res["W2"] = evaluate(E, model, ev_ob, C["snaps"], cut, None, None, world="W2", **kw)
    res["W1"] = evaluate(E, model, C["w1"][0], [C["w1"][1]], cut, None, None, world="W1", **kw)
    res["W1off"] = evaluate(E, m_off, C["w1"][0], [C["w1"][1]], cut, None, None, world="W1", **kw)
    w0_ob, w0_snap = native_w0(E, model, C["w1"][0], C["w1"][1], seed)
    res["W0"] = evaluate(E, model, w0_ob, [w0_snap], cut, None, None, world="W0", **kw)
    rows = {f"{wn}_{k}": v for wn in ("W0", "W1", "W1off", "W2") for k, v in res[wn].pop("rows").items()}
    wt = world_tag()
    if wt:
        res["world_switches"] = wt
        if "gap_drop_stats" in C:
            gs = C["gap_drop_stats"]
            res["gap_drop"] = {"short_answers": gs[0], "with_drop": gs[1], "share": gs[1] / gs[0],
                               "mean_drop_on_returns": gs[2] / max(gs[1], 1)}
        if "var_z" in C:  # SPARSE_ITEMS: calibration rows per logged variant, for the long-tail check
            nrow = np.bincount(C["_cal_items"], minlength=len(C["item_comp"]))[:len(C["var_z"])]
            seen = nrow > 0
            res["sparse"] = {"variants_seen": int(seen.sum()), "rows_share_lt30": float(nrow[(nrow < 30)].sum() / nrow.sum()),
                             "variants_lt30_of_seen": float(((nrow < 30) & seen).sum() / seen.sum()),
                             "variants_1to9_of_seen": float(((nrow < 10) & seen).sum() / seen.sum())}
    np.savez_compressed(SCRATCH / f"rows-partj{tag}{wt}-seed{seed}-obs{obs}.npz", **rows)
    jdir = OUT / ("partm" if wt else "partl" if tag else "partj")
    jdir.mkdir(parents=True, exist_ok=True)
    (jdir / f"job{tag}{wt}-seed{seed}-obs{obs}.json").write_text(json.dumps(res, indent=1,
                                                                            default=_jdefault if (tag or wt) else float))
    log(f"seed {seed} obs {obs} partj{tag}: done")


def model_summary(m, C):
    out = {**m.meta, "beta": m.beta, "elo_c": m.elo_c, "median_lambda": float(np.median(m.prior.W[:, 0])),
           "median_D": float(np.median(m.prior.D))}
    # how far the fitted items track the world's (reported, never used): correlation of b with delta_item
    n = int((C["item_comp"] >= 0).sum())
    out["corr_b_delta_item"] = float(np.corrcoef(m.b[:n], C["delta_item"][:n])[0, 1])
    if C["item_a"] is not None:
        out["corr_loga_item_a"] = float(np.corrcoef(np.log(m.a[:n]), np.log(C["item_a"][:n]))[0, 1])
    fit = ~np.all(np.isclose(m.bkt, [0.3, 0.1, 0.2, 0.1]), 1)
    out["bkt_median_fitted"] = np.median(m.bkt[fit], 0).tolist() if fit.any() else None
    return out


def native_w0(E, m, ob1, snap1, seed):
    """W0: the W1 layout answered by E3's own generative model at the fitted parameters."""
    rng = np.random.default_rng([seed, 9300])
    ev = snap1["learners"]
    K = m.K
    g = rng.standard_normal(len(ev))
    u = rng.standard_normal((len(ev), K)) * np.sqrt(m.prior.D)[None, :]
    s = m.prior.mu[None, :] + m.prior.W[:, 0][None, :] * g[:, None] + u
    pos = np.searchsorted(ev, ob1.l)
    R = E.rank_in_pair(ob1.l, ob1.k)
    eta = s[pos, ob1.k] + m.beta * np.log1p(R)
    gp = m.meta.get("gap")
    if gp is not None:  # Part L: E3's own model includes the gap offset, read as the filter reads it
        key = ob1.l.astype(np.int64) * K + ob1.k
        oo = np.lexsort((ob1.t, key))
        prev = np.full(len(key), np.nan)
        same = np.r_[False, key[oo][1:] == key[oo][:-1]]
        tt = ob1.t[oo].astype(float)
        prev[oo[same]] = tt[np.flatnonzero(same) - 1]
        eta = eta - E.gap_offset(gp, (ob1.t - prev) / E.DAY)
    a, b, c, d, _ = m.items()
    P = c[ob1.i] + (d[ob1.i] - c[ob1.i]) * E.sigmoid(a[ob1.i] * (eta - b[ob1.i]))
    y = (rng.random(len(P)) < P).astype(float)
    ob0 = E.Obs(ob1.l, ob1.i, ob1.k, y, ob1.t, ob1.mc, ob1.help)
    comps = snap1["comps"]
    N = np.zeros((len(ev), K))
    np.add.at(N, (pos, ob1.k), 1)
    truth = E.to_ref(m, s + m.beta * np.log1p(N), np.arange(K)[None, :])[:, comps]
    snap0 = {"day": snap1["day"], "comps": comps, "learners": ev, "s_star": truth, "T": snap1["T"],
             "tau": snap1["tau"]}
    return ob0, snap0


# ---------------------------------------------------------------- evaluation of every arm on one world

def evaluate(E, m, ob, snaps, cut, W, item_comp, world, seed, engine="own", infl=()):
    at = E.Att(ob)
    K = m.K
    runs = {"E3": E.run_filter(at, m, adf=True, engine=engine), "E3-L": E.run_filter(at, m, adf=False, engine=engine),
            "E3-0": E.run_filter(at, m, prior=m.prior_E30(), adf=True, engine=engine)}
    priors = {"E3": m.prior, "E3-L": m.prior, "E3-0": m.prior_E30()}
    sing = at.nS == 1
    at1 = E.Att(ob.single()) if not sing.all() else at
    assert at1.nl == at.nl and np.array_equal(at1.l, at.l[sing])   # the single-component rows, same order
    elo = E.run_elo(at1, m)
    bkt = E.run_bkt(at1, m)
    # next-answer log loss (diagnostic, A1): predictive P before each single-component answer
    a_, b_, c_, d_, beta = m.items()
    it = at1.i
    P0 = GS_probit(E, a_[it], b_[it], c_[it], d_[it], m.prior.mu[at1.k], (m.prior.W[:, 0] ** 2 + m.prior.D)[at1.k])
    preds = {"E3": runs["E3"]["P"][sing], "E3-L": runs["E3-L"]["P"][sing], "E3-0": runs["E3-0"]["P"][sing], "E0": P0,
             "E2": elo["P"], "E1": bkt["P"]}
    yy = at1.y
    nll = {k: -(yy * np.log(np.clip(v, 1e-9, 1)) + (1 - yy) * np.log(np.clip(1 - v, 1e-9, 1))) for k, v in preds.items()}
    lw = np.bincount(at1.l, None, at.nl)
    per_l = {k: np.bincount(at1.l, v, at.nl) for k, v in nll.items()}
    diag = {"answers": int(at.n), "composite_answers": int((~sing).sum()),
            "nll_mean": {k: float(v.mean()) for k, v in nll.items()},
            "sites_clipped": {a: runs[a]["clipped"] for a in runs}}
    brng = np.random.default_rng([seed, 9400, len(world)])
    B = brng.integers(0, at.nl, size=(200, at.nl))
    diag["nll_vs_E0"] = {}
    for k in preds:
        dd = np.array([(per_l["E0"][bb].sum() - per_l[k][bb].sum()) / lw[bb].sum() for bb in B])
        diag["nll_vs_E0"][k] = [float((per_l["E0"].sum() - per_l[k].sum()) / lw.sum()),
                                float(np.percentile(dd, 2.5)), float(np.percentile(dd, 97.5))]
    del preds, nll, P0
    for r_ in runs.values():  # keep only what the claims read
        for f_ in ("P", "m", "v", "J"):
            r_.pop(f_, None)
    elo.pop("P", None)
    bkt.pop("P", None)
    # per answer flags for strata: repeat item, MC, help
    rep = rank_pair_any(at.l, at.i) > 0
    fa = at.fl["a"]
    cum = pair_cums(at, K, {"mc": at.ob.mc[fa].astype(float), "rep": rep[fa].astype(float),
                            "help": (at.ob.help[fa] > 0).astype(float), "comp": (at.nS[fa] > 1).astype(float)})
    rows = {k: [] for k in ("day", "l", "k", "n", "s_star", "tau", "crit30", "crit7", "oracle30", "planted",
                            "mc_share", "rep_share", "any_help", "n_comp")}
    for a in ALL_ARMS:
        for f in ("mean", "lo50", "hi50", "lo80", "hi80", "lo95", "hi95", "P"):
            if a == "E1" and f != "P":
                continue
            rows[f"{a}_{f}"] = []
    sup_rows = {k: [] for k in ("Pd_fix", "Pl_fix", "Pw", "sh_dd", "sh_dl", "sh_ll", "sh_ld", "sd_lo80", "sd_hi80")}
    for s in snaps:
        comps = np.asarray(s["comps"])
        learners = s["learners"]
        li = np.searchsorted(at.learners, learners)
        present = (li < at.nl) & (at.learners[np.minimum(li, at.nl - 1)] == learners)
        li = np.where(present, li, 0)
        T = np.full(len(learners), float(s["T"]))
        nq = len(learners)
        kk = np.broadcast_to(comps, (nq, len(comps)))
        for a in ("E3", "E3-L", "E3-0"):
            Q, Sv, N = E.sites_at(runs[a], li, T, K, read=E.CLAIM_READ_EARLIER)
            Q[~present], Sv[~present], N[~present] = 0, 0, 0
            post = E.posterior(priors[a], Q, Sv)
            bx = m.beta * np.log1p(N)
            sm = E.gauss_summary(m, (post["m"] + bx)[:, comps], post["v"][:, comps], kk, cut)
            for f, v in sm.items():
                rows[f"{a}_{f}"].append(v.ravel())
            if a == "E3":
                Nk = N[:, comps]
                Qk, Svk, bxk = Q, Sv, bx
                for kf in infl:  # Part J (2): E3's posterior variance on s times kf, same mean
                    smk = E.gauss_summary(m, (post["m"] + bx)[:, comps], kf * post["v"][:, comps], kk, cut)
                    for f, v in smk.items():
                        rows.setdefault(f"E3k{kf:g}_{f}", []).append(v.ravel())
        pr0 = E.prior_only(m.prior, nq)
        sm = E.gauss_summary(m, pr0["m"][:, comps], pr0["v"][:, comps], kk, cut)
        for f, v in sm.items():
            rows[f"E0_{f}"].append(v.ravel())
        em, ev_ = E.elo_at(at1, elo, li, T, K, m)
        Ne = Nk
        em = np.where(present[:, None], em, m.prior.mu[None, :])
        ev_ = np.where(present[:, None], ev_, (m.prior.W[:, 0] ** 2 + m.prior.D)[None, :])
        sm = E.gauss_summary(m, em[:, comps] + m.beta * np.log1p(Ne), ev_[:, comps], kk, cut)
        for f, v in sm.items():
            rows[f"E2_{f}"].append(v.ravel())
        kn = E.bkt_at(at1, bkt, li, T, m)
        kn = np.where(present[:, None], kn, m.bkt[:, 0][None, :])
        rows["E1_P"].append(kn[:, comps].ravel())
        # support (A3): fixed-site decomposition for every claim of E3
        rr = np.repeat(np.arange(nq), len(comps))
        kr = np.tile(comps, nq)
        sp = E.support(m.prior, Qk[rr], Svk[rr], kr, bxk[rr, kr])
        spw = E.posterior(m.prior_widened(), Qk, Svk)
        from scipy.stats import norm
        sc = E.ref_cut(m, cut, kr)
        P_of = lambda mv: norm.sf((sc - mv[0]) / np.sqrt(mv[1]))  # noqa: E731
        sup_rows["Pd_fix"].append(P_of(sp["Vd"]))
        sup_rows["Pl_fix"].append(P_of(sp["Vl"]))
        sup_rows["Pw"].append(P_of(((spw["m"] + bxk)[rr, kr], spw["v"][rr, kr])))
        for nm, key in (("sh_dd", "direct_first_direct"), ("sh_dl", "direct_first_links"),
                        ("sh_ll", "links_first_links"), ("sh_ld", "links_first_direct")):
            sup_rows[nm].append(sp["shares"][key])
        zq = norm.ppf(0.9)
        md, vd = sp["Vd"]
        sup_rows["sd_lo80"].append(E.to_ref(m, md - zq * np.sqrt(vd), kr))
        sup_rows["sd_hi80"].append(E.to_ref(m, md + zq * np.sqrt(vd), kr))
        # truth and strata
        rows["day"].append(np.full(nq * len(comps), s["day"]))
        rows["l"].append(np.repeat(learners, len(comps)))
        rows["k"].append(kr)
        rows["n"].append(Nk.ravel())
        rows["s_star"].append(np.asarray(s["s_star"]).ravel())
        rows["tau"].append(np.asarray(s["tau"]).ravel())
        for f in ("crit30", "crit7", "oracle30"):
            rows[f].append(np.asarray(s[f]).ravel().astype(float) if f in s else np.full(nq * len(comps), np.nan))
        rows["planted"].append(np.asarray(s["planted"]).ravel() if "planted" in s else np.zeros(nq * len(comps), bool))
        cs = lookup_cums(cum, li, T, K)
        Nf = np.maximum(Nk, 1)
        rows["mc_share"].append(np.where(Nk > 0, cs["mc"][:, comps] / Nf, np.nan).ravel())
        rows["rep_share"].append(np.where(Nk > 0, cs["rep"][:, comps] / Nf, np.nan).ravel())
        rows["any_help"].append((cs["help"][:, comps] > 0).ravel())
        rows["n_comp"].append(cs["comp"][:, comps].ravel())
    out_rows = {k: np.concatenate(v) for k, v in rows.items()}
    out_rows.update({f"sup_{k}": np.concatenate(v) for k, v in sup_rows.items()})
    return {"diag": diag, "rows": out_rows, "n_claims": int(len(out_rows["k"]))}


def GS_probit(E, a, b, c, d, m, v):
    return E.GS._probit_P(a, b, c, d, m, v)


def rank_pair_any(l, i):
    key = l.astype(np.int64) * 100000 + i
    o = np.argsort(key, kind="stable")
    ks = key[o]
    st = np.r_[True, ks[1:] != ks[:-1]]
    r = np.arange(len(ks)) - np.maximum.accumulate(np.where(st, np.arange(len(ks)), 0))
    out = np.empty(len(key), np.int64)
    out[o] = r
    return out


def pair_cums(at, K, vals):
    """Cumulative counts per (learner, component) over the flat (answer, component) rows."""
    key = at.fl["l"].astype(np.int64) * K + at.fl["k"]
    o = np.lexsort((at.fl["t"], key))
    ks = key[o]
    st = np.r_[True, ks[1:] != ks[:-1]]
    pid = np.cumsum(st) - 1
    out = {"key": ks, "t": at.fl["t"][o]}
    for nm, v in vals.items():
        c = np.cumsum(v[o])
        base = np.r_[0.0, c][np.flatnonzero(st)][pid]
        out[nm] = c - base
    return out


def lookup_cums(cum, li, T, K):
    nq = len(li)
    keys = (li.astype(np.int64)[:, None] * K + np.arange(K)[None, :]).ravel()
    comb = cum["key"].astype(np.float64) * 1e9 + cum["t"]
    pos = np.searchsorted(comb, keys * 1e9 + np.repeat(T, K), side="left") - 1
    ok = (pos >= 0) & (cum["key"][np.maximum(pos, 0)] == keys)
    return {nm: np.where(ok, cum[nm][np.maximum(pos, 0)], 0.0).reshape(nq, K)
            for nm in cum if nm not in ("key", "t")}


# ---------------------------------------------------------------- metrics and verdicts (Part A)

def bin_of(n):
    out = np.zeros(len(n), int)
    for j, (lo, hi) in enumerate(BINS):
        out[(n >= lo) & (n <= hi)] = j
    return out


def ece(p, y, nb=10):
    p, y = np.asarray(p, float), np.asarray(y, float)
    ok = ~np.isnan(p) & ~np.isnan(y)
    p, y = p[ok], y[ok]
    if not len(p):
        return float("nan")
    b = np.minimum((p * nb).astype(int), nb - 1)
    tot = 0.0
    for j in range(nb):
        s = b == j
        if s.any():
            tot += s.sum() / len(p) * abs(p[s].mean() - y[s].mean())
    return float(tot)


def recovery_cell(R, arm, sel, cut):
    s = R["s_star"][sel]
    out = {"n": int(sel.sum())}
    if out["n"] < 2:
        return out
    for lev in (50, 80, 95):
        out[f"cov{lev}"] = float(((R[f"{arm}_lo{lev}"][sel] <= s) & (s <= R[f"{arm}_hi{lev}"][sel])).mean())
    mean = R[f"{arm}_mean"][sel]
    out["bias"] = float((mean - s).mean())
    vm = mean.var()
    out["slope"] = float(np.cov(mean, s)[0, 1] / vm) if vm > 1e-9 else float("nan")
    P = R[f"{arm}_P"][sel]
    above = (s > cut).astype(float)
    out["ece"] = ece(P, above)
    hi = P >= 0.95
    out["n_hi"] = int(hi.sum())
    out["share_above_hi"] = float(above[hi].mean()) if hi.any() else float("nan")
    return out


def cell_pass(c, b):
    fails = []
    if c.get("n", 0) < 2:
        return None, ["no claims"]
    for lev, (lo, hi) in COVER.items():
        v = c[f"cov{lev}"]
        if v < lo:
            fails.append(f"cov{lev} {v:.3f} below band (over-confident)")
        elif v > hi:
            fails.append(f"cov{lev} {v:.3f} above band (under-confident)")
    if abs(c["bias"]) > 0.10:
        fails.append(f"bias {c['bias']:+.3f} ({'above' if c['bias'] > 0 else 'below'} truth)")
    if b >= 3 and not np.isnan(c["slope"]) and not (0.90 <= c["slope"] <= 1.10):
        fails.append(f"slope {c['slope']:.3f} ({'< 1: posterior means spread wider than truth' if c['slope'] < 0.9 else '> 1: shrunk'})")
    if c["ece"] > 0.03:
        fails.append(f"ECE {c['ece']:.3f}")
    if c["n_hi"] >= 30 and c["share_above_hi"] < 0.93:
        fails.append(f"share above c at P>=.95 {c['share_above_hi']:.3f}")
    return not fails, fails


def verdict(cells, w0_fail=False):
    if w0_fail:
        return "UNCALIBRATED"
    ok = [cells[j]["pass"] for j in range(1, len(BINS))]
    if all(o is True for o in ok):
        return "RECOVERED"
    if any(o is False for o in ok[-2:]):
        return "NOT RECOVERED"
    first = len(ok)
    for j in range(len(ok) - 1, -1, -1):
        if ok[j] is False:
            break
        first = j
    return f"RECOVERED ABOVE {BIN_NAMES[first + 1]}"


def boot_ci(f, groups, B=200, seed=0):
    rng = np.random.default_rng(seed)
    uniq = np.unique(groups)
    idx = {g: np.flatnonzero(groups == g) for g in uniq}
    vals = []
    for _ in range(B):
        pick = rng.choice(uniq, size=len(uniq))
        vals.append(f(np.concatenate([idx[g] for g in pick])))
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def criterion_block(R, arm_list, sel, seedkey):
    y = R["crit30"]
    out = {}
    s_ok = sel & ~np.isnan(y)
    yv, orc = y[s_ok], R["oracle30"][s_ok]
    out["n"] = int(s_ok.sum())
    out["pass_rate"] = float(yv.mean()) if len(yv) else float("nan")
    out["oracle"] = {"ece": ece(orc, yv), "brier": float(((orc - yv) ** 2).mean()) if len(yv) else float("nan")}
    groups = seedkey[s_ok]
    for a in arm_list:
        p = R[f"{a}_P"][s_ok]
        hi, lo = p >= 0.95, p <= 0.05
        near = (orc >= 0.2) & (orc <= 0.8)
        o = {"ece": ece(p, yv), "ece_minus_oracle": ece(p, yv) - out["oracle"]["ece"],
             "brier": float(((p - yv) ** 2).mean()),
             "logloss": float(-(yv * np.log(np.clip(p, 1e-6, 1)) + (1 - yv) * np.log(np.clip(1 - p, 1e-6, 1))).mean()),
             "n_hi": int(hi.sum()), "n_lo": int(lo.sum()),
             "false_mastery": float((yv[hi] == 0).mean()) if hi.any() else float("nan"),
             "false_nonmastery": float((yv[lo] == 1).mean()) if lo.any() else float("nan"),
             "near_n_hi": int((hi & near).sum()),
             "near_false_mastery": float((yv[hi & near] == 0).mean()) if (hi & near).any() else float("nan"),
             "near_false_nonmastery": float((yv[lo & near] == 1).mean()) if (lo & near).any() else float("nan"),
             "too_few": bool(len(yv) < 200 or hi.sum() < 30),
             "calibration_bins": [[float(p[(np.minimum((p * 10).astype(int), 9) == j)].mean()) if (np.minimum((p * 10).astype(int), 9) == j).any() else None,
                                   float(yv[(np.minimum((p * 10).astype(int), 9) == j)].mean()) if (np.minimum((p * 10).astype(int), 9) == j).any() else None,
                                   float(orc[(np.minimum((p * 10).astype(int), 9) == j)].mean()) if (np.minimum((p * 10).astype(int), 9) == j).any() else None,
                                   int((np.minimum((p * 10).astype(int), 9) == j).sum())] for j in range(10)]}
        out[a] = o
    p3 = R["E3_P"][s_ok]
    for a in ("E0", "E3-0", "E1", "E2", "E3-L"):
        pa = R[f"{a}_P"][s_ok]
        f = lambda ix: float(((pa[ix] - yv[ix]) ** 2).mean() - ((p3[ix] - yv[ix]) ** 2).mean())  # noqa: E731
        if len(yv):
            out["E3"][f"brier_gain_vs_{a}"] = [f(np.arange(len(yv)))] + list(boot_ci(f, groups))
    return out


def report(tag=None):
    """Part A's pooled report. tag None: Part B's jobs (rows-seed*, out/estimator/recovery.json). tag: one variant's
    jobs (rows-{tag}-seed*, out/estimator/triage/job-{tag}-*), written to out/estimator/acceptance-{tag}.json (Part I)."""
    from scipy.stats import norm  # noqa: F401
    cuts = json.loads((OUT / "cutoff.json").read_text())
    final = {"rules": "traces/estimator_recovery.md Part A", "cutoff": cuts, "by_obs": {}, "tag": tag}
    for obs in (0, 1):
        files = sorted(SCRATCH.glob(f"rows-{tag + '-' if tag else ''}seed*-obs{obs}.npz"))
        if not files:
            continue
        cut = cuts[str(obs)]["c"]
        Z = [dict(np.load(f)) for f in files]
        seeds = [int(f.name.split("seed")[1].split("-")[0]) for f in files]
        res = {"seeds": seeds}
        w0_fail = {}
        for wn in ("W0", "W1", "W2"):
            R = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in Z[0] if k.startswith(wn + "_")}
            sk = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)])
            R["seedkey"] = sk * 10 ** 6 + R["l"]
            b = bin_of(R["n"])
            wres = {"n_claims": int(len(b)), "count_distribution": {BIN_NAMES[j]: int((b == j).sum()) for j in range(len(BINS))}}
            for arm in GAUSS_ARMS:
                cells = {}
                for j in range(len(BINS)):
                    c = recovery_cell(R, arm, b == j, cut)
                    c["pass"], c["fails"] = cell_pass(c, j) if j > 0 else (None, [])
                    cells[j] = c
                if wn == "W0":
                    w0_fail[arm] = any(cells[j]["pass"] is False for j in range(1, len(BINS)))
                v = verdict(cells, w0_fail=(wn != "W0" and w0_fail.get(arm, False)))
                wres[arm] = {"verdict": v, "bins": {BIN_NAMES[j]: cells[j] for j in cells}}
                if wn == "W1":
                    wres[arm]["planted_only"] = {BIN_NAMES[j]: recovery_cell(R, arm, (b == j) & R["planted"].astype(bool), cut)
                                                 for j in range(len(BINS))}
            if wn in ("W1", "W2"):
                cb = {"all": criterion_block(R, ALL_ARMS, np.ones(len(b), bool), R["seedkey"])}
                for j in range(len(BINS)):
                    cb[f"bin {BIN_NAMES[j]}"] = criterion_block(R, ALL_ARMS, b == j, R["seedkey"])
                mcs = R["mc_share"]
                cb["MC none"] = criterion_block(R, ALL_ARMS, mcs == 0, R["seedkey"])
                cb["MC some"] = criterion_block(R, ALL_ARMS, (mcs > 0) & (mcs < 1), R["seedkey"])
                cb["MC all"] = criterion_block(R, ALL_ARMS, mcs == 1, R["seedkey"])
                rs = R["rep_share"]
                okr = ~np.isnan(rs)
                if okr.any():
                    t1, t2 = np.percentile(rs[okr], [100 / 3, 200 / 3])
                    cb["exposure low tercile"] = criterion_block(R, ALL_ARMS, okr & (rs <= t1), R["seedkey"])
                    cb["exposure high tercile"] = criterion_block(R, ALL_ARMS, okr & (rs > t2), R["seedkey"])
                t1, t2 = np.percentile(R["tau"], [100 / 3, 200 / 3])
                cb["effort low tercile"] = criterion_block(R, ALL_ARMS, R["tau"] <= t1, R["seedkey"])
                cb["effort mid tercile"] = criterion_block(R, ALL_ARMS, (R["tau"] > t1) & (R["tau"] <= t2), R["seedkey"])
                cb["effort high tercile"] = criterion_block(R, ALL_ARMS, R["tau"] > t2, R["seedkey"])
                cb["any assisted"] = criterion_block(R, ALL_ARMS, R["any_help"].astype(bool), R["seedkey"])
                cb["no assisted"] = criterion_block(R, ALL_ARMS, ~R["any_help"].astype(bool) & (R["n"] > 0), R["seedkey"])
                wres["criterion"] = cb
                wres["criterion_7day_E3_ece"] = ece(R["E3_P"], R["crit7"])
                wres["acceptance"] = acceptance(cb)
            wres["support"] = support_block(R, b, wn, res)
            res[wn] = wres
        diag = {}
        for f, s in zip(files, seeds):
            j = json.loads((OUT / (f"triage/job-{tag}-seed{s}-obs{obs}.json" if tag else f"job-seed{s}-obs{obs}.json")).read_text())
            diag[s] = {wn: j[wn]["diag"] for wn in ("W0", "W1", "W2")}
            diag[s]["model"] = j["model"]
        res["diagnostics"] = diag
        final["by_obs"][str(obs)] = res
    (OUT / (f"acceptance-{tag}.json" if tag else "recovery.json")).write_text(json.dumps(final, indent=1, default=float))
    print(render(final))


def acceptance(cb):
    a = cb["all"]["E3"]
    c1 = abs(a["ece_minus_oracle"]) <= 0.03
    strata_fail = []
    for name, blk in cb.items():
        e = blk.get("E3")
        if not e or e["too_few"]:
            continue
        if e["false_mastery"] > 0.07:
            strata_fail.append(f"{name}: false mastery {e['false_mastery']:.3f} (n_hi {e['n_hi']})")
    c2 = not strata_fail
    g0 = a.get("brier_gain_vs_E0", [np.nan] * 3)
    g30 = a.get("brier_gain_vs_E3-0", [np.nan] * 3)
    c3 = g0[1] > 0 and g30[1] > 0
    return {"1_ece_within_03_of_oracle": c1, "2_false_mastery_le_07_every_stratum": c2, "failing_strata": strata_fail,
            "3_beats_E0_and_E3-0_on_brier": c3, "accepted": bool(c1 and c2 and c3),
            "label": ("mastery claim (validated against the simulator's criterion only)" if (c1 and c2 and c3)
                      else "reference-practice-performance estimate")}


def support_block(R, b, wn, res):
    """x from W1 (A.7), tiers on W2's claims."""
    sh = R["sup_sh_dd"]
    s = R["s_star"]
    out = {"negative_direct_share": int((sh < -1e-9).sum())}
    cov = (R["sup_sd_lo80"] <= s) & (s <= R["sup_sd_hi80"])
    dec = np.minimum((np.clip(sh, 0, 1) * 10).astype(int), 9)
    out["direct_only_cov80_by_share_decile"] = {f"{j / 10:.1f}": [float(cov[dec == j].mean()) if (dec == j).any() else None,
                                                                 int((dec == j).sum())] for j in range(10)}
    if wn == "W1":
        x = None
        for j in range(10):
            cells = [out["direct_only_cov80_by_share_decile"][f"{jj / 10:.1f}"] for jj in range(j, 10)]
            valid = [cc for cc in cells if cc[0] is not None]
            if valid and all(0.75 <= cc[0] <= 0.85 for cc in valid):
                x = j / 10
                break
        out["x"] = x
    if wn == "W2" and "W1" in res:
        x = res["W1"]["support"].get("x")
        v = res["W1"]["E3"]["verdict"]
        min_bin = 1 if v == "RECOVERED" else (BIN_NAMES.index(v.split("ABOVE ")[1]) if "ABOVE" in v else len(BINS))
        P = R["E3_P"]
        tiers = {}
        for claim, holds in (("mastery P>=.95", lambda p: p >= 0.95), ("non-mastery P<=.05", lambda p: p <= 0.05)):
            sel = holds(P)
            direct = sel & holds(R["sup_Pd_fix"]) & holds(R["E3-0_P"]) & holds(R["sup_Pw"]) & (x is not None) & (sh >= (x if x is not None else 2))
            insuff = sel & (b < min_bin)
            direct &= ~insuff
            inferred = sel & ~direct & ~insuff
            disagree = sel & (holds(R["sup_Pd_fix"]) != holds(R["E3-0_P"]))
            hd = sel & holds(R["sup_Pd_fix"]) & holds(R["E3-0_P"]) & holds(R["sup_Pw"])
            tiers[claim + " (descriptive, without the W1 gate and x)"] = {
                "holds_direct_fixed_rerun_widened": int(hd.sum()), "holds_full_only": int((sel & ~hd).sum()),
                "by_bin": {BIN_NAMES[j]: [int((hd & (b == j)).sum()), int((sel & ~hd & (b == j)).sum())] for j in range(len(BINS))}}
            tiers[claim] = {"n": int(sel.sum()), "direct": int(direct.sum()), "inferred": int(inferred.sum()),
                            "insufficient (count bin below W1's verdict)": int(insuff.sum()),
                            "fixed_site_vs_rerun_disagree": int(disagree.sum()),
                            "by_bin": {BIN_NAMES[j]: [int((direct & (b == j)).sum()), int((inferred & (b == j)).sum()),
                                                      int((insuff & (b == j)).sum())] for j in range(len(BINS))}}
        out["x_from_W1"] = x
        out["tiers"] = tiers
        out["mean_shares_direct_first"] = [float(np.nanmean(R["sup_sh_dd"])), float(np.nanmean(R["sup_sh_dl"]))]
        out["mean_shares_links_first"] = [float(np.nanmean(R["sup_sh_ll"])), float(np.nanmean(R["sup_sh_ld"]))]
    return out


def render(final):
    L = []
    for obs, res in final["by_obs"].items():
        L.append(f"\n### OBS_2PL = {obs} (seeds {res['seeds']}; c = {final['cutoff'][obs]['c']:.3f})\n")
        for wn in ("W0", "W1", "W2"):
            wr = res[wn]
            L.append(f"\n**{wn}** ({wr['n_claims']} claims; counts per bin {wr['count_distribution']})\n")
            L.append("| arm | verdict | " + " | ".join(f"bin {n}: cov50/80/95, bias, slope, ECE" for n in BIN_NAMES[1:]) + " |")
            L.append("|---|---|" + "---|" * (len(BINS) - 1))
            for arm in GAUSS_ARMS:
                a = wr[arm]
                cells = []
                for n in BIN_NAMES[1:]:
                    c = a["bins"][n]
                    if c.get("n", 0) < 2:
                        cells.append("-")
                        continue
                    cells.append(f"{c['cov50']:.2f}/{c['cov80']:.2f}/{c['cov95']:.2f}, {c['bias']:+.2f}, "
                                 f"{c['slope']:.2f}, {c['ece']:.3f}{'' if c['pass'] else ' x'}")
                L.append(f"| {arm} | {a['verdict']} | " + " | ".join(cells) + " |")
            if "criterion" in wr:
                cb = wr["criterion"]
                L.append(f"\nCriterion (30 days, >= 8/10 fresh CR): pass rate {cb['all']['pass_rate']:.3f}; oracle ECE "
                         f"{cb['all']['oracle']['ece']:.3f}, Brier {cb['all']['oracle']['brier']:.3f}\n")
                L.append("| arm | ECE (minus oracle) | Brier | log loss | false mastery (n at P>=.95) | false non-mastery (n at P<=.05) | near cutoff FM / FNM |")
                L.append("|---|---|---|---|---|---|---|")
                for arm in ALL_ARMS:
                    a = cb["all"][arm]
                    L.append(f"| {arm} | {a['ece']:.3f} ({a['ece_minus_oracle']:+.3f}) | {a['brier']:.4f} | {a['logloss']:.4f} | "
                             f"{a['false_mastery']:.3f} ({a['n_hi']}) | {a['false_nonmastery']:.3f} ({a['n_lo']}) | "
                             f"{a['near_false_mastery']:.3f} / {a['near_false_nonmastery']:.3f} |")
                g = cb["all"]["E3"]
                L.append("\nE3 Brier gain over (lower bound > 0 = E3 better): " + "; ".join(
                    f"{k[15:]} {v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]" for k, v in g.items() if k.startswith("brier_gain_vs_")))
                L.append("\nE3 by stratum (false mastery at P>=.95, n_hi, TOO FEW):  " + "; ".join(
                    f"{nm}: {blk['E3']['false_mastery']:.3f} ({blk['E3']['n_hi']}{', TOO FEW' if blk['E3']['too_few'] else ''})"
                    for nm, blk in cb.items() if nm != "all"))
                ac = wr["acceptance"]
                L.append(f"\nAcceptance: 1 {ac['1_ece_within_03_of_oracle']}, 2 {ac['2_false_mastery_le_07_every_stratum']}, "
                         f"3 {ac['3_beats_E0_and_E3-0_on_brier']} -> **{ac['label']}**"
                         + (f"; failing strata: {ac['failing_strata']}" if ac["failing_strata"] else ""))
                L.append(f"\n7-day criterion, E3 ECE (does not decide): {wr['criterion_7day_E3_ece']:.3f}")
            sp = wr["support"]
            if "x" in sp:
                L.append(f"\nSupport x (from W1): {sp['x']}; direct-only 80% coverage by direct-share decile: "
                         f"{sp['direct_only_cov80_by_share_decile']}")
            if "tiers" in sp:
                L.append(f"\nSupport tiers on W2 claims (x = {sp['x_from_W1']}): {json.dumps(sp['tiers'])}; mean shares direct-first "
                         f"(direct, links) {sp['mean_shares_direct_first']}, links-first (links, direct) {sp['mean_shares_links_first']}")
        L.append("\nDiagnostics (next-answer log loss gain over E0 [95%], sites clipped):")
        for s, d in res["diagnostics"].items():
            L.append(f"- seed {s}: model {json.dumps(d['model'])}")
            for wn in ("W0", "W1", "W2"):
                L.append(f"  - {wn}: " + "; ".join(f"{k} {v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]" for k, v in d[wn]["nll_vs_E0"].items())
                         + f"; clipped {d[wn]['sites_clipped']}")
    return "\n".join(L)


def pooled(tag, obs, worlds):
    files = sorted(SCRATCH.glob(f"rows-{tag}-seed*-obs{obs}.npz"))
    if not files:
        return None
    Z = [dict(np.load(f)) for f in files]
    seeds = [int(f.name.split("seed")[1].split("-")[0]) for f in files]
    out = {"seeds": seeds}
    for wn in worlds:
        if f"{wn}_k" not in Z[0]:
            continue
        R = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in Z[0] if k.startswith(wn + "_")}
        sk = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)])
        R["seedkey"] = sk * 10 ** 6 + R["l"]
        out[wn] = (R, bin_of(R["n"]))
    return out


def arm_cells(R, b, arm, cut):
    cells = {}
    for j in range(len(BINS)):
        c = recovery_cell(R, arm, b == j, cut)
        c["pass"], c["fails"] = cell_pass(c, j) if j > 0 else (None, [])
        cells[j] = c
    return cells


def triage_report():
    cuts = json.loads((OUT / "cutoff.json").read_text())
    res = {"rules": "traces/estimator_recovery.md Part C", "step1": {}, "step2": {}}
    L = []
    for obs in (0, 1):
        cut = cuts[str(obs)]["c"]
        st = {}
        for v in VARIANTS:
            P = pooled(v, obs, ("W0", "W1", "W2"))
            if not P:
                continue
            e = {"seeds": P["seeds"]}
            for wn in ("W0", "W1", "W2"):
                if wn not in P:
                    continue
                R, b = P[wn]
                e[wn] = {}
                for arm in ("E3", "E3-L"):
                    cells = arm_cells(R, b, arm, cut)
                    w0f = wn != "W0" and st.get(v, {}).get("W0_fail", {}).get(arm, False)
                    e[wn][arm] = {"verdict": verdict(cells, w0_fail=w0f),
                                  "bins": {BIN_NAMES[j]: {k_: cells[j].get(k_) for k_ in ("n", "cov50", "cov80", "cov95", "bias", "slope", "ece")}
                                           for j in cells}}
                    if wn == "W0":
                        e.setdefault("W0_fail", {})[arm] = any(cells[j]["pass"] is False for j in range(1, len(BINS)))
                if wn in ("W1", "W2"):
                    cb = {"all": criterion_block(R, ALL_ARMS, np.ones(len(b), bool), R["seedkey"])}
                    e[wn]["criterion_E3"] = {k_: cb["all"]["E3"][k_] for k_ in ("ece_minus_oracle", "brier", "false_mastery", "n_hi")}
                    e[wn]["criterion_E3"]["brier_gain_vs_E0"] = cb["all"]["E3"].get("brier_gain_vs_E0")
                    e[wn]["criterion_E3"]["brier_gain_vs_E3-L"] = cb["all"]["E3"].get("brier_gain_vs_E3-L")
            st[v] = e
        base = st.get("lazy-single", {}).get("W1", {}).get("E3")
        for v, e in st.items():
            if base and "W1" in e:
                sh = {}
                for n in BIN_NAMES[1:]:
                    b0, bv = base["bins"][n], e["W1"]["E3"]["bins"][n]
                    sh[n] = {"coverage_share": (bv["cov80"] - b0["cov80"]) / (0.80 - b0["cov80"]),
                             "bias_share": (b0["bias"] - bv["bias"]) / b0["bias"]}
                e["W1_loss_removed"] = {"by_bin": sh,
                                        "mean_coverage_share": float(np.mean([x["coverage_share"] for x in sh.values()])),
                                        "mean_bias_share": float(np.mean([x["bias_share"] for x in sh.values()]))}
        res["step1"][str(obs)] = st
        if st:
            L.append(f"\n#### Step 1, OBS_2PL = {obs}\n")
            L.append("| variant | W0 E3 | W1 E3 verdict | W1 E3 cov80 by bin (1 .. 32+) | W1 E3 bias by bin | share of W1 loss removed (cov, bias) | W2 E3 verdict | W1 / W2 false mastery |")
            L.append("|---|---|---|---|---|---|---|---|")
            for v, e in st.items():
                w1 = e["W1"]["E3"]["bins"]
                lr = e.get("W1_loss_removed", {})
                L.append(f"| {v} | {e['W0']['E3']['verdict']} | {e['W1']['E3']['verdict']} | "
                         + " ".join(f"{w1[n]['cov80']:.2f}" for n in BIN_NAMES[1:]) + " | "
                         + " ".join(f"{w1[n]['bias']:+.2f}" for n in BIN_NAMES[1:]) + " | "
                         + (f"{lr['mean_coverage_share']:+.3f}, {lr['mean_bias_share']:+.3f}" if lr else "-") + " | "
                         + (e["W2"]["E3"]["verdict"] if "W2" in e else "-") + " | "
                         + f"{e['W1']['criterion_E3']['false_mastery']:.3f} / "
                         + (f"{e['W2']['criterion_E3']['false_mastery']:.3f}" if "W2" in e else "-") + " |")
        # step 3 (C.3): W2 at low counts, with and without the first-encounter prior
        rows3 = []
        for v in ("lazy-single", "lazy-single-fe", "read-comp", "read-comp-fe"):
            P = pooled(v, obs, ("W2",))
            if not P or "W2" not in P:
                continue
            R, b = P["W2"]
            line = [v, st.get(v, {}).get("W0", {}).get("E3", {}).get("verdict", "-"),
                    st.get(v, {}).get("W1", {}).get("E3", {}).get("verdict", "-"),
                    st.get(v, {}).get("W2", {}).get("E3", {}).get("verdict", "-")]
            for j in (1, 2, 3):
                c3, c0 = recovery_cell(R, "E3", b == j, cut), recovery_cell(R, "E0", b == j, cut)
                line.append(f"{c3['bias']:+.2f} / {c3['cov80']:.2f} / {c0['bias']:+.2f}")
            cr = st.get(v, {}).get("W2", {}).get("criterion_E3", {})
            line.append(f"{cr.get('false_mastery', float('nan')):.3f}, {cr.get('ece_minus_oracle', float('nan')):+.3f}")
            rows3.append(line)
        if rows3:
            L.append(f"\n#### Step 3, first-encounter prior, OBS_2PL = {obs}\n")
            L.append("| variant | W0 E3 | W1 E3 | W2 E3 | W2 bin 1: E3 bias / cov80 / E0 bias | bin 2-3 | bin 4-7 | W2 false mastery, ECE - oracle |")
            L.append("|---|---|---|---|---|---|---|---|")
            for line in rows3:
                L.append("| " + " | ".join(line) + " |")
        res.setdefault("step3", {})[str(obs)] = rows3
    # step 2
    cut = cuts["0"]["c"]
    pr_res = {}
    for pname in PROBES:
        P = pooled(f"{STEP2_VARIANT}-{pname}", 0, ("W0", "W1"))
        if not P:
            continue
        R, b = P["W1"]
        e = {"seeds": P["seeds"]}
        R0, b0 = P["W0"]
        for arm in ("E3", "E3-L"):
            c0 = arm_cells(R0, b0, arm, cut)
            w0f = any(c0[j]["pass"] is False for j in range(1, len(BINS)))
            cells = arm_cells(R, b, arm, cut)
            hi = (b >= 5)
            c16 = recovery_cell(R, arm, hi, cut)
            e[arm] = {"W0": verdict(c0), "verdict": verdict(cells, w0_fail=w0f),
                      "bins": {BIN_NAMES[j]: {k_: cells[j].get(k_) for k_ in ("n", "cov50", "cov80", "cov95", "bias", "slope")} for j in cells},
                      "16plus": {k_: c16.get(k_) for k_ in ("n", "cov50", "cov80", "cov95", "bias", "slope")}}
        pr_res[pname] = e
    if "base" in pr_res:
        b16 = pr_res["base"]["E3"]["16plus"]
        for pname, e in pr_res.items():
            if pname == "base":
                continue
            p16 = e["E3"]["16plus"]
            short0 = 0.80 - b16["cov80"]
            cs = (p16["cov80"] - b16["cov80"]) / short0 if short0 > 0 else float("nan")
            bs = (b16["bias"] - p16["bias"]) / b16["bias"] if b16["bias"] else float("nan")
            if p16["cov80"] >= 0.75 and abs(p16["bias"]) <= 0.10:
                reading = "accounts for"
            elif cs >= 0.25 or bs >= 0.25:
                reading = "contributes"
            else:
                reading = "not this term"
            e["reading"] = {"coverage_share_16plus": cs, "bias_share_16plus": bs, "reading": reading}
    res["step2"] = pr_res
    if pr_res:
        L.append(f"\n#### Step 2, W3 probes on W1 (OBS_2PL 0, estimator {STEP2_VARIANT}, world to day 90)\n")
        L.append("| probe | E3 W0 | E3 W1 verdict | E3 cov80 by bin (1 .. 32+) | E3 bias by bin | E3 16+: cov50/80/95, bias, slope | reading (cov share, bias share) | E3-L 16+: cov80, bias |")
        L.append("|---|---|---|---|---|---|---|---|")
        for pname, e in pr_res.items():
            a_ = e["E3"]
            r = e.get("reading")
            h = a_["16plus"]
            L.append(f"| {pname} | {a_['W0']} | {a_['verdict']} | " + " ".join(f"{a_['bins'][n]['cov80']:.2f}" for n in BIN_NAMES[1:])
                     + " | " + " ".join(f"{a_['bins'][n]['bias']:+.2f}" for n in BIN_NAMES[1:])
                     + f" | {h['cov50']:.2f}/{h['cov80']:.2f}/{h['cov95']:.2f}, {h['bias']:+.2f}, {h['slope']:.2f} | "
                     + (f"{r['reading']} ({r['coverage_share_16plus']:+.2f}, {r['bias_share_16plus']:+.2f})" if r else "-")
                     + f" | {e['E3-L']['16plus']['cov80']:.2f}, {e['E3-L']['16plus']['bias']:+.2f} |")
    # ---- step 4 (C.4)
    s4 = {"a": {}, "b_scale": None, "c": None}
    L.append("\n#### Step 4a, MC observation term (pass: W1 16+ |bias| <= 0.25 and cov80 >= 0.65; W0 RECOVERED)\n")
    L.append("| OBS_2PL | variant | W0 E3 | W1 E3 verdict | W1 16+: cov50/80/95, bias, slope | pass rule | MC recognition offsets |")
    L.append("|---|---|---|---|---|---|---|")
    for obs in (0, 1):
        cut = cuts[str(obs)]["c"]
        for v in ("read-single-fe", "read-single-fe-mc", "read-single-fe-cr"):
            P = pooled(v, obs, ("W0", "W1"))
            if not P:
                continue
            (R0, b0), (R1, b1) = P["W0"], P["W1"]
            c0 = arm_cells(R0, b0, "E3", cut)
            w0f = any(c0[j]["pass"] is False for j in range(1, len(BINS)))
            c1 = arm_cells(R1, b1, "E3", cut)
            h = recovery_cell(R1, "E3", b1 >= 5, cut)
            ok = (not w0f) and abs(h["bias"]) <= 0.25 and h["cov80"] >= 0.65
            rhos = []
            for f_ in sorted((OUT / "triage").glob(f"job-{v}-seed*-obs{obs}.json")):
                mr = json.loads(f_.read_text())["model"].get("mc_rho")
                if mr:
                    rhos.append(f"median {np.median([x for x in mr if x > 0] or [0]):.2f}, max {max(mr):.2f}")
            s4["a"][f"{obs}/{v}"] = {"W0": verdict(c0), "W1": verdict(c1, w0_fail=w0f), "16plus": h, "pass": ok}
            L.append(f"| {obs} | {v} | {verdict(c0)} | {verdict(c1, w0_fail=w0f)} | {h['cov50']:.2f}/{h['cov80']:.2f}/{h['cov95']:.2f}, "
                     f"{h['bias']:+.2f}, {h['slope']:.2f} | {'PASS' if ok else 'FAIL'} | {'; '.join(rhos) or '-'} |")
    # (b) scale mapping, oracle affine probe on the C.2 probe base
    P = pooled(f"{STEP2_VARIANT}-base", 0, ("W1",))
    if P:
        R, b = P["W1"]
        cut = cuts["0"]["c"]
        hi = b >= 5
        even, odd = hi & (R["l"] % 2 == 0), hi & (R["l"] % 2 == 1)
        X = np.column_stack([np.ones(even.sum()), R["E3_mean"][even]])
        al, be = np.linalg.lstsq(X, R["s_star"][even], rcond=None)[0]
        s_ = R["s_star"][odd]
        mean = al + be * R["E3_mean"][odd]
        lo, hi80 = al + be * R["E3_lo80"][odd], al + be * R["E3_hi80"][odd]
        cov = float(((lo <= s_) & (s_ <= hi80)).mean())
        bias = float((mean - s_).mean())
        base = recovery_cell(R, "E3", hi, cut)
        cs = (cov - base["cov80"]) / (0.80 - base["cov80"])
        reading = "accounts for" if (cov >= 0.75 and abs(bias) <= 0.10) else ("contributes" if cs >= 0.25 else "not this term")
        s4["b_scale"] = {"alpha": float(al), "beta": float(be), "cov80": cov, "bias": bias, "base_cov80": base["cov80"],
                         "coverage_share": cs, "reading": reading}
        L.append(f"\n#### Step 4b, scale mapping (oracle affine map at 16+, fitted on even learners, scored on odd)\n\n"
                 f"s* ~ {al:+.3f} + {be:.3f} s^. 80% coverage {base['cov80']:.2f} -> {cov:.2f}, bias -> {bias:+.3f}; "
                 f"coverage share {cs:+.2f}: **{reading}**. (Known-state and trap probes: the step-2 table above.)")
    # (c) composite check
    Pn = {t: pooled(f"ccheck-native-{t}", 0, ("W2",)) for t in ("comp", "single")}
    Pr = pooled("ccheck-real", 0, ("W2",))
    if all(Pn.values()):
        cut = cuts["0"]["c"]
        L.append("\n#### Step 4c, composite bug check (W0-comp: E3's own model on the real W2 layout, seed 0, OBS_2PL 0)\n")
        L.append("| bin | with composites: n, cov80, bias | without: n, cov80, bias | worse with composites by >0.05? |")
        L.append("|---|---|---|---|")
        bug = False
        cc = {}
        for j in range(1, len(BINS)):
            cw = recovery_cell(Pn["comp"]["W2"][0], "E3", Pn["comp"]["W2"][1] == j, cut)
            cs_ = recovery_cell(Pn["single"]["W2"][0], "E3", Pn["single"]["W2"][1] == j, cut)
            if cw.get("n", 0) < 2 or cs_.get("n", 0) < 2:
                continue
            worse = (abs(cw["cov80"] - 0.80) - abs(cs_["cov80"] - 0.80) > 0.05) or (abs(cw["bias"]) - abs(cs_["bias"]) > 0.05)
            bug |= worse
            cc[BIN_NAMES[j]] = {"comp": cw, "single": cs_, "worse": bool(worse)}
            L.append(f"| {BIN_NAMES[j]} | {cw['n']}, {cw['cov80']:.2f}, {cw['bias']:+.2f} | {cs_['n']}, {cs_['cov80']:.2f}, {cs_['bias']:+.2f} | {'yes' if worse else 'no'} |")
        L.append(f"\nVerdict: **{'BUG SUSPECTED' if bug else 'NO BUG (composite path behaves under its own model)'}**")
        s4["c"] = {"bins": cc, "bug_suspected": bool(bug)}
    if Pr:
        R, b = Pr["W2"]
        cut = cuts["0"]["c"]
        L.append("\nReal W2 (read-comp, seed 0, OBS_2PL 0), E3 by whether the component had a composite answer before the claim:\n")
        L.append("| bin | no composite: n, cov80, bias | some composite: n, cov80, bias |")
        L.append("|---|---|---|")
        sp = {}
        for j in range(1, len(BINS)):
            c0_ = recovery_cell(R, "E3", (b == j) & (R["n_comp"] == 0), cut)
            c1_ = recovery_cell(R, "E3", (b == j) & (R["n_comp"] > 0), cut)
            sp[BIN_NAMES[j]] = {"none": c0_, "some": c1_}
            f_ = lambda c: f"{c['n']}, {c['cov80']:.2f}, {c['bias']:+.2f}" if c.get("n", 0) >= 2 else "-"  # noqa: E731
            L.append(f"| {BIN_NAMES[j]} | {f_(c0_)} | {f_(c1_)} |")
        if s4["c"] is not None:
            s4["c"]["real_split"] = sp
    res["step4"] = s4
    (OUT / "triage.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(L))


STEP2_VARIANT = os.environ.get("STEP2_VARIANT", "read-comp")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cutoff", action="store_true")
    ap.add_argument("--cache", nargs="+", metavar="SEED OBS2PL [PROBE]")
    ap.add_argument("--est", nargs="+", metavar="SEED OBS2PL VARIANT [PROBE]")
    ap.add_argument("--report", nargs="?", const="", metavar="TAG")
    ap.add_argument("--triage-report", action="store_true")
    ap.add_argument("--ccheck", nargs=2, type=int, metavar=("SEED", "OBS2PL"))
    ap.add_argument("--oracle", type=int, metavar="SEED")
    ap.add_argument("--anchored", type=int, metavar="SEED")
    ap.add_argument("--partj", nargs=2, type=int, metavar=("SEED", "OBS2PL"))
    ap.add_argument("--item-pool", metavar="RULE:S", help="Part L: estimator.calibrate item_pool (e.g. eb:1); --partj only")
    ap.add_argument("--gap-term", metavar="FORM", help="Part L: estimator.calibrate gap_term (e.g. step+dose@all); --partj only")
    a = ap.parse_args()
    if a.item_pool is not None:
        r_, s_ = a.item_pool.split(":")
        FLOWN["item_pool"] = (r_, float(s_))
    if a.gap_term is not None:
        FLOWN["gap_term"] = a.gap_term
    if _flown_kw() and not a.partj:
        raise SystemExit("--item-pool / --gap-term apply to --partj only")
    if a.cutoff:
        OUT.mkdir(parents=True, exist_ok=True)
        res = {str(o): cutoff(o) for o in (0, 1)}
        (OUT / "cutoff.json").write_text(json.dumps(res, indent=1))
        print(json.dumps(res, indent=1))
    elif a.cache:
        build_cache(int(a.cache[0]), int(a.cache[1]), a.cache[2] if len(a.cache) > 2 else None)
    elif a.est:
        run_est(int(a.est[0]), int(a.est[1]), a.est[2], a.est[3] if len(a.est) > 3 else None)
    elif a.partj:
        run_partj(*a.partj)
    elif a.report is not None:
        report(a.report or None)
    elif a.triage_report:
        triage_report()
    elif a.ccheck:
        run_ccheck(*a.ccheck)
    elif a.oracle is not None:
        run_oracle(a.oracle)
    elif a.anchored is not None:
        run_anchored(a.anchored)


if __name__ == "__main__":
    main()
