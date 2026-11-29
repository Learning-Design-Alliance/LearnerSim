"""
Memory rivals carried as an uncertainty band (rule in traces/memory_ensemble.md section 1, written before any
run). Simulator output only: no corpus is read. world.py defaults are not changed; each arm sets its rival switch in
the environment of its own process (world.py reads MEM_FLOOR, MEM_C, MEM_SAV, SAV_K, MEM_INTF, INTF_WG at import).

    python3 traces/memory_ensemble.py --jobs          # write out/memory_ensemble/jobs.txt (patterns.py + probe per arm/seed)
    MEM_...=... python3 traces/memory_ensemble.py --probe ARM SEED   # design outputs on the pure world
    python3 traces/memory_ensemble.py --identity      # byte identity of the off switches (seed 0)
    python3 traces/memory_ensemble.py --report        # traces/memory_ensemble.json and the table for the .md
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "out" / "memory_ensemble"
SEEDS = (0, 1, 2)
N = 500
ARMS = {"cur": "", "r1": "MEM_FLOOR=2 MEM_C=1", "r2": "MEM_SAV=1 SAV_K=1", "r3": "MEM_INTF=1 INTF_WG=1"}
LABEL = {"cur": "CURRENT", "r1": "R1 power law, no floor", "r2": "R2 savings", "r3": "R3 interference clock"}
HARNESS = f"N_LEARNERS={N},patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1"
GAPS = (7, 28, 84)
SE_CRIT = 3.2  # 5% critical value of the range of four 3-seed means, in SE of a difference (rule section 1)


def tag(arm):
    return f"mem-ens-{arm}"


def jobs():
    OUT.mkdir(parents=True, exist_ok=True)
    lines = []
    for s in SEEDS:
        for arm, env in ARMS.items():
            lines.append(f"cd {ROOT} && {env} OVERRIDE={HARNESS} TAG={tag(arm)} OMP_NUM_THREADS=1 python3 patterns.py "
                         f"--seed {s} > {OUT}/{tag(arm)}-{s}.log 2>&1")
            lines.append(f"cd {ROOT} && {env} OVERRIDE=N_LEARNERS={N} OMP_NUM_THREADS=1 python3 traces/memory_ensemble.py "
                         f"--probe {arm} {s} > {OUT}/probe-{arm}-{s}.log 2>&1")
    lines.append(f"cd {ROOT} && MEM_C=1.5 SAV_K=5 INTF_WG=4 OVERRIDE={HARNESS} TAG=mem-ens-inert OMP_NUM_THREADS=1 "
                 f"python3 patterns.py --seed 0 > {OUT}/mem-ens-inert-0.log 2>&1")
    (OUT / "jobs.txt").write_text("\n".join(lines) + "\n")
    print(f"{len(lines)} jobs -> {OUT / 'jobs.txt'}")


def probe(arm, seed):
    import numpy as np
    import world as W
    w = W.build(seed)
    snap = snap2 = None
    while w.day < W.SUMMER_AT:
        if w.day == 100:
            snap = W.branch(w)
        W.school_day(w)
    snap2 = W.branch(w)  # end of school day 179
    out = {"arm": arm, "seed": seed, "switches": {k: getattr(W, k) for k in
                                                   ("MEM_FLOOR", "MEM_C", "MEM_SAV", "SAV_K", "MEM_INTF", "INTF_WG")}}
    cal0 = W.calendar(99)
    m = (snap.last_prac == cal0) & (snap.theta - snap.theta0 > 1e-6)
    g0 = (snap.theta - snap.theta0)[m]
    if W.MEM_INTF:  # the clock runs on the learner's real days that follow; the component itself stays unused
        snap.ic_gain = {d: g.copy() for d, g in w.ic_gain.items()}
    for g in GAPS:
        W.decay_to(snap, cal0 + g)
        out[f"RET_{g // 7}w"] = float(((snap.theta - snap.theta0)[m] / g0).mean())
    out["n_ret"] = int(m.sum())
    m2 = (snap2.last_prac >= W.calendar(175)) & (snap2.theta - snap2.theta0 > 1e-6)
    b = (snap2.theta - snap2.theta0)[m2]
    W.decay_to(snap2, W.calendar(W.SUMMER_AT))
    out["RET_SUMMER"] = float(((snap2.theta - snap2.theta0)[m2] / b).mean())
    out["n_summer"] = int(m2.sum())
    if W.MEM_INTF:
        clk = w.ic_clk
        out["clock_mean_term_per_day"] = float(clk[:, W.calendar(W.SUMMER_AT - 1)].mean() / W.calendar(W.SUMMER_AT - 1))
    (OUT / f"probe-{arm}-seed{seed}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out))


def _strip(p):
    d = json.loads(Path(p).read_text())
    d.pop("version"), d.pop("seconds")
    return json.dumps(d, sort_keys=True)


def identity():
    pre = ROOT / "out" / "patterns-v7k-ee-mem-ens-pre-seed0.json"
    res = {}
    for t in ("mem-ens-cur", "mem-ens-inert"):
        p = ROOT / "out" / f"patterns-v7k-ee-{t}-seed0.json"
        res[t] = p.exists() and _strip(p) == _strip(pre)
    print(res)
    return res


def _patterns(arm, seed):
    return json.loads((ROOT / "out" / f"patterns-v7k-ee-{tag(arm)}-seed{seed}.json").read_text())


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def judge(vals, band):
    """vals: arm -> [per-seed values]. The section 1 rule."""
    import numpy as np
    means = {a: float(np.mean(v)) for a, v in vals.items()}
    s = math.sqrt(float(np.mean([np.var(v, ddof=1) for v in vals.values()])))
    se = s * math.sqrt(2 / 3)
    spread = max(means.values()) - min(means.values())
    half = None
    if band is not None and all(math.isfinite(x) for x in band):
        half = (band[1] - band[0]) / 2
    thr = max(half or 0.0, 2 * se)
    diffs = {a: means[a] - means["cur"] for a in means if a != "cur"}
    far = max(diffs, key=lambda a: abs(diffs[a]))
    return {"means": means, "per_seed": vals, "spread": spread, "se_diff": se, "half_width": half, "threshold": thr,
            "verdict": "DEPENDS" if spread > thr else "DOES NOT DEPEND",
            "beyond_noise_5pct": spread > SE_CRIT * se if se > 0 else spread > 0,
            "furthest_from_current": far, "diff_from_current": diffs,
            "band": None if band is None else [b if math.isfinite(b) else str(b) for b in band]}


def report():
    import target_registry as R
    keys = R.banded_keys()
    pats = {a: [_patterns(a, s) for s in SEEDS] for a in ARMS}
    probes = {a: [json.loads((OUT / f"probe-{a}-seed{s}.json").read_text()) for s in SEEDS] for a in ARMS}
    rows, not_produced = {}, []
    for k, (band, where) in sorted(keys.items()):
        vals = {a: [p["stats"].get(k) for p in pats[a]] for a in ARMS}
        if not all(_num(x) for v in vals.values() for x in v):
            not_produced.append(k)
            continue
        rows[k] = judge(vals, band) | {"where": where, "kind": "target"}
    for k in ("RET_1w", "RET_4w", "RET_12w", "RET_SUMMER"):
        rows[k] = judge({a: [p[k] for p in probes[a]] for a in ARMS}, None) | {"kind": "design"}
    gaps = [1, 2, 5, 10, 20]
    for name, g in (("SPACED_GAIN", 20), ("SPACED_GAIN_10", 10)):
        vals = {a: [p["stats"]["SP1_means"][gaps.index(g)] - p["stats"]["SP1_means"][0] for p in pats[a]] for a in ARMS}
        rows[name] = judge(vals, None) | {"kind": "design"}
    dep = sorted(k for k, r in rows.items() if r["verdict"] == "DEPENDS")
    out = {"rule": "traces/memory_ensemble.md section 1", "arms": {a: ARMS[a] or "all off" for a in ARMS},
           "seeds": list(SEEDS), "n_learners": N, "identity": identity(), "rows": rows,
           "not_produced": not_produced, "depends": dep,
           "depends_beyond_noise": [k for k in dep if rows[k]["beyond_noise_5pct"]],
           "n_outputs": len(rows), "probe_n": {a: [p["n_ret"] for p in probes[a]] for a in ARMS},
           "r3_clock_term_rate": [p.get("clock_mean_term_per_day") for p in probes["r3"]]}
    (HERE / "memory_ensemble.json").write_text(json.dumps(out, indent=1, default=float))
    print(f"{len(rows)} outputs; DEPENDS {len(dep)}; beyond noise {len(out['depends_beyond_noise'])}; "
          f"not produced {len(not_produced)}")
    print("| output | band | CURRENT | R1 | R2 | R3 | spread | threshold | verdict |")
    print("|---|---|---|---|---|---|---|---|---|")
    order = sorted(rows, key=lambda k: (rows[k]["kind"] != "design", rows[k]["verdict"] != "DEPENDS", k))
    for k in order:
        r = rows[k]
        b = "-" if r["band"] is None else f"{r['band'][0]}-{r['band'][1]}"
        mm = " | ".join(f"{r['means'][a]:.4g}" for a in ARMS)
        v = r["verdict"] + ("" if r["verdict"] != "DEPENDS" or r["beyond_noise_5pct"] else " (within noise at 5%)")
        print(f"| {k} | {b} | {mm} | {r['spread']:.3g} | {r['threshold']:.3g} | {v} |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--jobs", action="store_true")
    g.add_argument("--probe", nargs=2)
    g.add_argument("--identity", action="store_true")
    g.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.jobs:
        jobs()
    elif a.probe:
        probe(a.probe[0], int(a.probe[1]))
    elif a.identity:
        identity()
    else:
        report()
