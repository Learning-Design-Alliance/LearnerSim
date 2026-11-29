"""
Coupling alone: rig-1 isolation harness, schedule mode, on the near-transfer contrasts K55-a and K55-b
(traces/coupling_rig1/README.md holds the rules, verdict strings and priors, committed before any run).

Mechanism: coupling (mechanisms.yaml; code_anchors.yaml spans). Its statements in world.py, each found verbatim and
executed from world.py's own source text (nothing here re-types a coupling formula):
- S_M     build():          M = raw * C_COUPLING / max(abs(np.linalg.eigvals(raw)))   (via world.build itself)
- S_LIMIT World.limit():    return self.k_tilde + self.theta @ self.M.T              (called as World.limit)
- S_GROW  school_day():     w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)
- S_GAIN  attempt():        w.theta[i, k] += g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])
Not exercised (mirror check only, disclosed): lesson prep L / mean L and anchor_strength's reuse of M, which scale
lesson gains and encoding; no coupling target reads them.

Boundary inputs, held (schedule mode):
- planted state: k_tilde and theta from world.build(seed) (the world's own build: the general factor stays in k);
  every other store is not used, so memory, chunking, misconceptions, beliefs, effort and the response play no part;
- practice: a fixed schedule, no choice, no skipping: 6 attempts a session, sessions on 3 school days in 5 over
  80 school days (48 sessions, Fuchs et al. 2009's 45-48 over 15-16 weeks, as traces/k55_xfer.py), starting after a
  100-school-day warm-up of intrinsic growth alone (coupling alone moves theta during it);
- the per-attempt gain g entering S_GAIN is a boundary input (the attempt's G_PRACTICE x rate x effort x ... part),
  held at G_SCHED (in theta units) for every learner and attempt;
- no lessons, no forgetting, no outside writes: theta moves only through S_GROW and S_GAIN.

Readout: frac = theta / L (S_LIMIT), the quantity every proficiency readout in world.py reads (known(theta/L));
theta itself is reported beside it. K55-a = (frac_A | teach B - frac_A | control) / (frac_A | teach A - frac_A | control),
A = maths q5, B = maths q4 (share hyperedge (4,5,6)); K55-b the same for A2 = verbal q5 (distant topic), over the same
denominator; K55-b' (maths q7, same domain, no shared hyperedge with q4) reported.

Reads no corpus and no real data. Simulator seeds: spent only (0-31). Changes world.py's module constants only inside
this process; no pinned file is edited.

    python3 traces/coupling_rig1/coupling_rig1.py --smoke   # mechanics only (timing), no statistic printed
    python3 traces/coupling_rig1/coupling_rig1.py --floor   # mirror anchors, closed-form checks, planted-effect floor
    python3 traces/coupling_rig1/coupling_rig1.py --rig1    # the rig-1 worlds and the pre-stated verdict
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from types import SimpleNamespace

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # one BLAS thread a process: 25x faster on a loaded machine (16 ms -> .6 ms a limit())
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent
sys.path.insert(0, str(MODEL))
import world as W  # noqa: E402

OUT = HERE
SPENT = set(range(0, 32))
N = 1500
BAND_A = (0.25, 0.80)   # K55-a (a literature note, candidate pattern table)
BAND_B = 0.20           # K55-b: |ratio| <= .20
WARM, SCHOOL, EVERY, ON, PER_SESSION = 100, 80, 5, 3, 6
G_SCHED = 0.02
NULL = {"C_COUPLING": 0.0}   # mechanisms.yaml coupling null_model (C_COUPLING 0)
S_M = "M = raw * C_COUPLING / max(abs(np.linalg.eigvals(raw)))"
S_LIMIT = "return self.k_tilde + self.theta @ self.M.T"
S_GROW = "w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)"
S_GAIN = "w.theta[i, k] += g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])"
MIRROR_ONLY = ["prep = L[:, ks] / L[:, ks].mean(0)", "def anchor_strength(w: World, ks, L, organiser=False):"]
SRC = (MODEL / "world.py").read_text()


def mirror():
    """Each statement appears exactly once in world.py, verbatim."""
    return {s: SRC.count(s) for s in (S_M, S_LIMIT, S_GROW, S_GAIN, *MIRROR_ONLY)}


C_GROW = compile(S_GROW, "world.py:school_day", "exec")
C_GAIN = compile(S_GAIN, "world.py:attempt", "exec")


def limit(s):
    return W.World.limit(s)  # world.py's own method on the held state


def grow(s, R=None):
    L = limit(s)
    exec(C_GROW, {"np": np, "R_INTRINSIC": W.R_INTRINSIC if R is None else R}, {"w": s, "L": L})


def gain(s, k, g, plant=None):
    """One attempt on component k for every learner: world.py's S_GAIN; plant = [(k2, tau)] adds a planted direct
    transfer tau x g x (1 - theta_k2 / L_k2) to k2 (floor worlds only; the same ceiling form, so a known effect)."""
    L = limit(s)
    i = np.arange(s.theta.shape[0])
    th_before = None
    if plant:
        th_before = {k2: s.theta[:, k2].copy() for k2, _ in plant}
    exec(C_GAIN, {"np": np}, {"w": s, "i": i, "k": k, "g": g, "L": L})
    for k2, tau in plant or ():
        s.theta[:, k2] = th_before[k2] + tau * g * np.maximum(0, 1 - th_before[k2] / L[:, k2])


def held_state(seed, consts=None, zero_start=None):
    old = {}
    for name, v in (consts or {}).items():
        old[name] = getattr(W, name)
        setattr(W, name, v)
    W.N_LEARNERS = N
    try:
        w = W.build(seed)
    finally:
        for name, v in old.items():
            setattr(W, name, v)
    s = SimpleNamespace(k_tilde=w.k_tilde.copy(), theta=w.theta.copy(), M=w.M.copy())
    if zero_start is not None:
        s.theta[:, zero_start] = 1e-6
    return s


A, B = W.comp(W.MATHS, 5), W.comp(W.MATHS, 4)
A2, A3 = W.comp(W.VERBAL, 5), W.comp(W.MATHS, 7)


def run_world(seed, consts=None, g=G_SCHED, plant=None, zero_start=None, return_arrays=False):
    assert seed in SPENT, seed
    s = held_state(seed, consts, zero_start)
    for _ in range(WARM):
        grow(s)
    arms = {}
    for arm, k in (("control", None), ("teach_B", B), ("teach_A", A)):
        b = SimpleNamespace(k_tilde=s.k_tilde, theta=s.theta.copy(), M=s.M)
        for day in range(SCHOOL):
            if k is not None and day % EVERY < ON:
                for _ in range(PER_SESSION):
                    gain(b, k, g, plant if arm == "teach_B" else None)
            grow(b)
        L = limit(b)
        arms[arm] = {"frac": b.theta / L, "theta": b.theta.copy()}
    out = {"seed": seed}
    for q, key in (("frac", ""), ("theta", "_theta")):
        c, tb, ta = (arms[a][q] for a in ("control", "teach_B", "teach_A"))
        den = ta[:, A].mean() - c[:, A].mean()
        out["K55a" + key] = float((tb[:, A].mean() - c[:, A].mean()) / den)
        out["K55b" + key] = float((tb[:, A2].mean() - c[:, A2].mean()) / den)
        out["K55b_within" + key] = float((tb[:, A3].mean() - c[:, A3].mean()) / den)
        out["direct_A" + key] = float(den)
        out["teachB_on_B" + key] = float(tb[:, B].mean() - c[:, B].mean())
    out["frac_A_control"] = float(arms["control"]["frac"][:, A].mean())
    if return_arrays:
        out["_arms"] = arms
    return out


def rest_point_check(seed):
    """Closed-form cases on the world's own M (C2 verification evidence; instrument checks)."""
    s = held_state(seed)
    M = s.M
    raw_ok = bool(np.allclose(M, M.T) and (M >= 0).all() and np.all(np.diag(M) == 0))
    rho = float(max(abs(np.linalg.eigvals(M))))
    L_ind = s.k_tilde + np.einsum("ij,kj->ik", s.theta, M)
    lim_err = float(np.abs(limit(s) - L_ind).max())
    r = SimpleNamespace(k_tilde=s.k_tilde[:50], theta=s.theta[:50].copy(), M=M)
    for _ in range(4000):
        grow(r, R=0.5)
    star = np.linalg.solve(np.eye(M.shape[0]) - M, r.k_tilde.T).T
    rest_err = float(np.abs(r.theta / star - 1).max())
    g = SimpleNamespace(k_tilde=s.k_tilde[:50], theta=s.theta[:50].copy(), M=M)
    L = limit(g)
    th0 = g.theta[:, B].copy()
    gain(g, B, G_SCHED)
    gain_err = float(np.abs(g.theta[:, B] - (th0 + G_SCHED * np.maximum(0, 1 - th0 / L[:, B]))).max())
    n = held_state(seed, NULL)
    null_M0 = bool(np.all(n.M == 0))
    null_L = bool(np.array_equal(limit(n), n.k_tilde))
    nn = run_world(seed, NULL, return_arrays=True)["_arms"]
    null_exact = bool(np.array_equal(nn["teach_B"]["theta"][:, A], nn["control"]["theta"][:, A])
                      and np.array_equal(nn["teach_B"]["theta"][:, A2], nn["control"]["theta"][:, A2]))
    res = {"M_symmetric_nonneg_zero_diag": raw_ok, "rho_M": rho, "rho_M_ok": abs(rho - W.C_COUPLING) < 1e-9,
           "limit_err": lim_err, "limit_ok": lim_err < 1e-12, "rest_point_rel_err": rest_err, "rest_ok": rest_err < 1e-8,
           "gain_err": gain_err, "gain_ok": gain_err < 1e-15, "null_M_zero": null_M0, "null_L_equals_k": null_L,
           "null_teachB_leaves_A_exact": null_exact}
    res["pass"] = all(v for k, v in res.items() if k.endswith("_ok") or k in (
        "M_symmetric_nonneg_zero_diag", "null_M_zero", "null_L_equals_k", "null_teachB_leaves_A_exact"))
    return res


def positive_manifold(seed, consts=None):
    """van der Maas signature (report only): k drawn iid (no general factor), theta run to its rest point under
    S_GROW (R 0.5); mean off-diagonal r across learners among the 8 maths components, and across all 48."""
    s = held_state(seed, consts)
    rng = np.random.default_rng([seed, 9101])
    s.k_tilde = np.exp(0.2 * rng.normal(size=s.k_tilde.shape))
    s.theta = 0.12 * s.k_tilde
    for _ in range(4000):
        grow(s, R=0.5)
    def mean_r(cols):
        c = np.corrcoef(s.theta[:, cols].T)
        return float(c[~np.eye(len(cols), dtype=bool)].mean())
    return {"pm_maths": mean_r([W.comp(W.MATHS, q) for q in range(8)]), "pm_all": mean_r(list(range(W.K)))}


def _job(a):
    seed, kw = a
    return run_world(seed, **kw)


KEYS = ("K55a", "K55b", "K55b_within", "K55a_theta", "K55b_theta", "direct_A", "teachB_on_B", "frac_A_control")


def summary(rows):
    out = {}
    for k in KEYS:
        v = np.array([r[k] for r in rows])
        out[k] = {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else 0.0,
                  "se": float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else 0.0}
    return out


def pooled_truth(seeds, kw):
    """Truth for a floor world: the statistic on the pooled sample of the truth seeds (each seed's arms concatenated)."""
    arms = [run_world(s, return_arrays=True, **kw)["_arms"] for s in seeds]
    cat = {a: np.concatenate([x[a]["frac"] for x in arms]) for a in ("control", "teach_B", "teach_A")}
    den = cat["teach_A"][:, A].mean() - cat["control"][:, A].mean()
    return {"K55a": float((cat["teach_B"][:, A].mean() - cat["control"][:, A].mean()) / den),
            "K55b": float((cat["teach_B"][:, A2].mean() - cat["control"][:, A2].mean()) / den)}


FLOOR_TAU = (0.0, 0.1, 0.25, 0.5, 1.0)
FLOOR_FAR = 0.3
TRUTH_SEEDS, READ_SEEDS = tuple(range(20, 32)), tuple(range(10, 20))


def floor(pool):
    t0 = time.time()
    res = {"mirror": mirror()}
    res["mirror_ok"] = all(v == 1 for v in res["mirror"].values())
    res["closed_form"] = {s: rest_point_check(s) for s in (20, 21)}
    res["closed_form_ok"] = all(v["pass"] for v in res["closed_form"].values())
    worlds = {f"P_tau{t}": {"consts": NULL, "plant": [(A, t)] if t else None} for t in FLOOR_TAU}
    worlds["P_far"] = {"consts": NULL, "plant": [(A2, FLOOR_FAR)]}
    res["worlds"] = {}
    for name, kw in worlds.items():
        rows = list(pool.map(_job, [(s, kw) for s in READ_SEEDS]))
        truth = pooled_truth(TRUTH_SEEDS, kw)
        sm = summary(rows)
        res["worlds"][name] = {"truth": truth, "read": {k: sm[k] for k in ("K55a", "K55b")}}
    w = res["worlds"]
    tol = lambda r, t: abs(r["mean"] - t) <= max(2 * r["se"], 0.02)
    res["a_recovery"] = all(tol(v["read"][k], v["truth"][k]) for v in w.values() for k in ("K55a", "K55b"))
    reads = [w[f"P_tau{t}"]["read"]["K55a"]["mean"] for t in FLOOR_TAU]
    res["b_direction"] = bool(all(x < y for x, y in zip(reads, reads[1:])))
    r0, r1 = w["P_tau0.0"]["read"]["K55a"], w["P_tau0.1"]["read"]["K55a"]
    z = (r1["mean"] - r0["mean"]) / np.sqrt(r0["se"] ** 2 + r1["se"] ** 2 + 1e-300)
    res["c_resolution_z_tau0.1"] = float(z)
    res["c_resolution"] = bool(z >= 3)
    far = w["P_far"]["read"]["K55b"]["mean"]
    res["d_far_detected"] = bool(abs(far) > BAND_B and tol(w["P_far"]["read"]["K55b"], w["P_far"]["truth"]["K55b"]))
    ok = res["mirror_ok"] and res["closed_form_ok"] and res["a_recovery"] and res["b_direction"] and res["c_resolution"] \
        and res["d_far_detected"]
    fails = [n for n, v in (("mirror", res["mirror_ok"]), ("closed-form", res["closed_form_ok"]),
                            ("a", res["a_recovery"]), ("b", res["b_direction"]), ("c", res["c_resolution"]),
                            ("d", res["d_far_detected"])) if not v]
    res["verdict"] = "FLOOR PASSES" if ok else f"INSTRUMENT FAILED ({', '.join(fails)})"
    res["seconds"] = time.time() - t0
    (OUT / "floor.json").write_text(json.dumps(res, indent=1))
    print(res["verdict"])
    return res


def verdict(n0, n1):
    inside = lambda s: (BAND_A[0] <= s["K55a"]["mean"] <= BAND_A[1], abs(s["K55b"]["mean"]) <= BAND_B)
    i0, i1 = inside(n0), inside(n1)
    edge = []
    for key, lo, hi in (("K55a", *BAND_A), ("K55b", -BAND_B, BAND_B)):
        m, sd = n0[key]["mean"], n0[key]["sd"]
        if min(abs(m - lo), abs(m - hi)) <= sd:
            edge.append(f"{key} EDGE")
    if all(i1):
        v = "NULL PASSES: NOT DISCRIMINATING"
    elif all(i0):
        v = "PASSES RIG 1 (ungraded targets)"
    else:
        why = []
        if not i0[0]:
            why.append("K55-a " + ("below" if n0["K55a"]["mean"] < BAND_A[0] else "above") + " band")
        if not i0[1]:
            why.append("K55-b outside |.| <= .20")
        v = f"FAILS RIG 1 ({'; '.join(why)})"
    return v + (f" [{', '.join(edge)}]" if edge else "")


def rig1(pool):
    fl = json.loads((OUT / "floor.json").read_text())
    if fl["verdict"] != "FLOOR PASSES":
        raise SystemExit(f"floor did not pass ({fl['verdict']}): rig 1 not run")
    t0 = time.time()
    worlds = {"N0_base": {}, "N1_null": {"consts": NULL}, "N2_ablation_c05": {"consts": {"C_COUPLING": 0.05}},
              "S1_dose_x0.25": {"g": G_SCHED * 0.25}, "S2_dose_x2": {"g": G_SCHED * 2},
              "S3_zero_start_A": {"zero_start": [A]}}
    res = {"worlds": {}}
    for name, kw in worlds.items():
        rows = list(pool.map(_job, [(s, kw) for s in range(10)]))
        res["worlds"][name] = {"summary": summary(rows), "per_seed": rows}
    res["positive_manifold"] = {"base": [positive_manifold(s) for s in range(3)],
                                "null": [positive_manifold(s, NULL) for s in range(3)]}
    res["verdict"] = verdict(res["worlds"]["N0_base"]["summary"], res["worlds"]["N1_null"]["summary"])
    res["seconds"] = time.time() - t0
    (OUT / "rig1.json").write_text(json.dumps(res, indent=1))
    print(res["verdict"])
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args(argv)
    if a.smoke:
        t = time.time()
        assert all(v == 1 for v in mirror().values()), mirror()
        run_world(31)
        print(f"smoke ok: one world {time.time() - t:.1f} s (mirror anchors found; no statistic printed)")
        return
    with ProcessPoolExecutor(a.workers) as pool:
        if a.floor:
            floor(pool)
        if a.rig1:
            rig1(pool)


if __name__ == "__main__":
    main()
