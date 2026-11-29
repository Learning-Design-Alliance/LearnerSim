"""Size a designed memory study with the separability machinery of traces/memory_discriminators.py.

Simulator output only. No corpus is read. Inputs: that trace's harvests (spent seeds 0, 1, 2; base-s2 flags; N 500;
term days 0-180; produced by `memory_discriminators.py harvest <seed> <out.npz>`), and its closed forms (TRIO, R1,
R2, R3, CURRENT), imported unchanged. world.py is not touched. Used by reviews/2026-11-04-memory-study-design-proposal.md.

Design. Within each learner, components are assigned at random to the cells of a factorial:
    sessions {few: 1-3 session days, many: 8+} x reassessment gap.
"few"/"many" states are drawn from the learner's own harvested states with that session count (every harvested
learner has both). Each reassessment is attempt 1 (no feedback: the retention measure), then the model's relearning
rule after each attempt (`attempt()`'s short-item rule, as in the trace), attempts 2 and 3 on fresh items, same day.
Statistics, computed on the design mix (equal cell weights), as in the trace:
    A  = mean (Y2 + Y3)/2 given Y1 = 0, pooled over every cell           (savings: R2 against the rest)
    B  = mean Y1 (90 d spanning the summer) - mean Y1 (90 d in term)     (interference: R3 against the rest)
    C1 = mean Y1 (few) - mean Y1 (many) on the named long-gap cells      (floor: TRIO against R1)
Allocation: "within" (cells shuffled over each learner's components, as ARRS randomised within learner) or "between"
(each learner holds one cell for all of their components: the whole-class schedule).
SE: 300 replicate datasets under TRIO at NREF = 2,000 learners, learners resampled, Bernoulli outcomes; scaled by
sqrt(NREF / n). Required learners for a pair = NREF (2.8 SE / |difference|)^2 on that pair's best statistic. The SE
counts sampling error only (no item-calibration or link error, no clustering in classes): necessary, not sufficient.

    python3 traces/memory_design_sizing.py <out.json> <h0.npz> <h1.npz> <h2.npz>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory_discriminators as MD  # noqa: E402

NREF, REPS, Z = 2000, 300, 2.8
STATS = ("A", "B", "C1")
DESIGNS = {
    # name: (gaps, C1 cells, components per learner to try)
    "full_10cell": (("1", "7", "28", "90t", "90s"), ("90t", "90s"), (10, 20, 40)),
    "full_12cell_1yr": (("1", "7", "28", "90t", "90s", "365s"), ("365s",), (12, 24, 48)),
    "partial_one_year": (("1", "7", "28", "90t"), ("90t",), (16, 24)),
}


def load(files):
    parts = [dict(np.load(f)) for f in files]
    skip = {"gday", "term_cal_days", "consts"}
    e = {k: np.concatenate([p[k] for p in parts]) for k in parts[0] if k not in skip}
    e["lid"] = e["seed"] * 100000 + e["i"]
    e["peak"] = np.maximum(e["peak"], e["theta"])
    e["hT"] = np.minimum(MD.HALF_MAX, e["half"] / MD.SP_FAIL ** e["shrinks"])
    return parts, e, tuple(parts[0]["consts"])


def tau_for(M, g, r3, rs):
    """Clock at the return for gap cell g ('90s', '365s' span the 84-day summer)."""
    days = int(g.rstrip("ts"))
    if M != "R3":
        return float(days)
    if g.endswith("s"):
        return MD.SUMMER * rs + r3 * (days - MD.SUMMER)
    return r3 * days


def per_state(e, k3, r3, rs, gaps, const="table4", c=1.0, sav_k=1.0):
    out = {}
    for M in MD.MODELS + ("CURRENT",):
        out[M] = {}
        for g in gaps:
            th = MD.theta_after(e, M, tau_for(M, g, r3, rs), const, c)
            seq = MD.return_seq(e, th, M, k3, sav_k)
            out[M][g] = (seq["p1"],) + seq[0]
    return out


def masks(e):
    return {"few": e["nsess"] <= 3, "many": e["nsess"] >= 8}


def stat_values(y1mean, A_ratio, gaps, c1cells):
    B = (np.mean([y1mean[(s, "90s")] for s in ("few", "many")])
         - np.mean([y1mean[(s, "90t")] for s in ("few", "many")])) if "90s" in gaps else 0.0
    C1 = np.mean([y1mean[("few", g)] for g in c1cells]) - np.mean([y1mean[("many", g)] for g in c1cells])
    return {"A": float(A_ratio), "B": float(B), "C1": float(C1)}


def population(ps, e, gaps, c1cells):
    mk = masks(e)
    num = den = 0.0
    y1 = {}
    for s in mk:
        for g in gaps:
            p1, p2, p3s, p3f = (x[mk[s]] for x in ps[g])
            a = (p2 + p2 * p3s + (1 - p2) * p3f) / 2
            num += ((1 - p1) * a).mean()
            den += (1 - p1).mean()
            y1[(s, g)] = p1.mean()
    return stat_values(y1, num / den, gaps, c1cells)


def se(ps_trio, e, gaps, c1cells, m_per, alloc, rng):
    cells = [(s, g) for s in ("few", "many") for g in gaps]
    nc = len(cells)
    order = np.argsort(e["lid"], kind="stable")
    uniq, inv = np.unique(e["lid"][order], return_inverse=True)
    pools = {}
    for s, msk in masks(e).items():
        idx = np.nonzero(msk[order])[0]
        st = np.searchsorted(inv[idx], np.arange(len(uniq)))
        en = np.searchsorted(inv[idx], np.arange(len(uniq)), side="right")
        pools[s] = (idx, st, en - st)
    P = {g: tuple(x[order] for x in ps_trio[g]) for g in gaps}
    vals = {k: [] for k in STATS}
    for _ in range(REPS):
        L = rng.integers(0, len(uniq), NREF)
        if alloc == "within":
            cell_of = np.concatenate([rng.permutation(np.resize(np.arange(nc), m_per)) for _ in range(NREF)])
        else:
            cell_of = np.repeat(rng.integers(0, nc, NREF), m_per)
        learner = np.repeat(L, m_per)
        y1m, hits, nf = {}, 0.0, 0
        for ci, (s, g) in enumerate(cells):
            lr = learner[cell_of == ci]
            idx, st, cnt = pools[s]
            j = idx[st[lr] + (rng.random(len(lr)) * cnt[lr]).astype(int)]
            p1, p2, p3s, p3f = (x[j] for x in P[g])
            y1 = rng.random(len(j)) < p1
            y2 = rng.random(len(j)) < p2
            y3 = rng.random(len(j)) < np.where(y2, p3s, p3f)
            hits += ((y2 + y3) / 2)[~y1].sum()
            nf += (~y1).sum()
            y1m[(s, g)] = y1.mean() if len(j) else np.nan
        for k, v in stat_values(y1m, hits / nf, gaps, c1cells).items():
            vals[k].append(v)
    return {k: float(np.nanstd(v, ddof=1)) for k, v in vals.items()}


def required(popv, ses_):
    out = {}
    for a, b in MD.PAIRS:
        need = {}
        for s in STATS:
            d = popv[a][s] - popv[b][s]
            need[s] = None if abs(d) < 1e-9 or ses_[s] == 0 else NREF * (Z * ses_[s] / abs(d)) ** 2
        ok = {s: n for s, n in need.items() if n is not None}
        best = min(ok, key=ok.get) if ok else None
        out[f"{a}-{b}"] = {"best_stat": best, "learners": ok.get(best), "per_stat": need,
                           "difference_signed": {s: popv[a][s] - popv[b][s] for s in STATS}}
    return out


def main():
    outp, files = sys.argv[1], sys.argv[2:]
    parts, e, k3 = load(files)
    rng = np.random.default_rng([2026, 1104, 112])
    r3, rs = MD.clocks(parts, e, 1.0)
    res = {"inputs": [str(f) for f in files], "states": int(len(e["lid"])),
           "learners": int(len(np.unique(e["lid"]))), "z_bar": Z, "nref": NREF, "reps": REPS, "designs": {}}
    sens_specs = {"SAV_K_0.5": dict(sav_k=0.5), "SAV_K_5": dict(sav_k=5.0), "SAV_K_20": dict(sav_k=20.0),
                  "c_0.5": dict(c=0.5), "c_1.5": dict(c=1.5), "nine_cell": dict(const="nine_cell")}
    for name, (gaps, c1cells, ms) in DESIGNS.items():
        ps = per_state(e, k3, r3, rs, gaps)
        popv = {M: population(ps[M], e, gaps, c1cells) for M in ps}
        d = {"gaps": gaps, "c1_cells": c1cells, "population": popv, "runs": {}}
        for alloc in ("within", "between"):
            for m in ms:
                s_ = se(ps["TRIO"], e, gaps, c1cells, m, alloc, rng)
                d["runs"][f"{alloc}_{m}"] = {"se": s_, "required": required(popv, s_)}
        sens = {}
        for sname, kw in sens_specs.items():
            pss = per_state(e, k3, r3, rs, gaps, **kw)
            sens[sname] = {M: population(pss[M], e, gaps, c1cells) for M in pss}
        for W in (0.25, 0.5, 4.0):
            r3m, rsm = MD.clocks(parts, e, W)
            pss = per_state(e, k3, r3m, rsm, gaps)
            sens[f"W_{W}"] = {M: population(pss[M], e, gaps, c1cells) for M in pss}
        d["sensitivity_population"] = sens
        res["designs"][name] = d
        print(name, {k: {p: (v["best_stat"], None if v["learners"] is None else round(v["learners"]))
                         for p, v in r["required"].items()} for k, r in d["runs"].items()})
    Path(outp).write_text(json.dumps(res, indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
