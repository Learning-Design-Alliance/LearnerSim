"""Memory discriminators (PROCESS 26): do savings (A), term-vs-summer loss (B) or floor-vs-power-law shape (C)
separate the memory trio from its rivals at the real corpora's sample sizes, before any corpus is sought or read?

Simulator output only. No corpus is read: the only corpus-derived inputs are learner and event counts printed in
a separate study (positivity counts) and the maintainer's dataset index (corpus sizes), which set the
sample sizes. The rule, the closed forms and the verdict were written first in traces/memory_discriminators.md
(committed before this script existed).

Machinery reused from traces/p3_misclassification.py: the trio (MEM_FLOOR), R1 (MEM_FLOOR 2 / MEM_C), R2 (MEM_SAV)
and R3 (MEM_INTF) are specified but not built, so each model's prediction is its stated closed form applied to real
simulator states, harvested by wrapping world.decay_to / space / lessons read-only (the wrappers call the originals
unchanged and draw only from their own stream). world.py defaults are not changed; the base-s2 harness flags are set
on the module in this process only. Two differences from P3's harvest, both stated in the .md: a state is a
learner-component at the END of a day it was used (the start of a possible gap), and the SP_FAIL shrink counter is
reset at the component's lesson (where world.py resets h), which P3 did not do.

    python3 traces/memory_discriminators.py harvest <seed> <out.npz>     # spent seeds 0-2, one core each
    python3 traces/memory_discriminators.py analyse <out.json> <npz>...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

BASE = dict(INSTR_2C=1, COMPOSITE_CR=1, HARNESS_1101=1, HARNESS_1101B=1, PSTATE=1, GUESS_NO_RETRIEVAL=1,
            COPY_NO_RETRIEVAL=1)
CONSTS = {"table4": (-4.51, 1.03, 0.55), "nine_cell": (-6.20, 1.67, 0.48)}
GAP_CAP, HALF_MAX, SP_FAIL = 56, 2000.0, 0.85
KEEP = 0.30
SUMMER = 84
Z_BAR, REPS, NREF = 2.8, 400, 2000
MODELS = ("TRIO", "R1", "R2", "R3")
PAIRS = [(a, b) for j, a in enumerate(MODELS) for b in MODELS[j + 1:]]
EPL_CEIL = 147804 / 14845  # largest events-per-learner ratio in any positivity count (EDM Cup, >= 7 d)
# counted: retention-floor README positivity (returns after a failure with the answer: a lower bound for any return)
COUNTED = {"assist_longitudinal": ({7: 577, 14: 551, 28: 491}, 1174 / 577),
           "edm_cup_2023": ({7: 14845, 14: 11355, 28: 6832}, 147804 / 14845),
           "eedi_neurips2020": ({7: 2692, 14: 2692, 28: 2692}, 1.0)}
CEIL = {"assist_longitudinal": 1709, "edm_cup_2023": 34580, "assist2012": 29018, "junyi2020": 72630,
        "eedi_neurips2020": 118971}
CARRY = {"A": ("junyi2020", "assist2012", "edm_cup_2023", "assist_longitudinal"),
         "B": ("assist_longitudinal", "edm_cup_2023"),
         "C": ("junyi2020", "assist2012", "edm_cup_2023", "assist_longitudinal", "eedi_neurips2020")}
GAPS = {"A": (7, 14, 28), "B": (90, 120), "C": (90,)}  # C's short gap is 14 inside the statistic


def counted(corpus, t):
    if corpus not in COUNTED:
        return None
    nl, epl = COUNTED[corpus]
    return nl[min(t, 28) if t in nl else 28], epl


def harvest(seed: int, out: str):
    import world as W
    for k, v in BASE.items():
        setattr(W, k, v)
    W.N_LEARNERS = 500
    w = W.build(seed)
    N, K = w.theta.shape
    rng = np.random.default_rng([seed, 1108])
    ratio = {c: bg / bn for c, (b0, bn, bg) in CONSTS.items()}
    neff = {c: np.zeros((N, K)) for c in CONSTS}
    nsess = np.zeros((N, K))
    last_cnt = np.full((N, K), -1, int)
    day_cnt = np.full((N, K), -1, int)
    shrinks = np.zeros((N, K), int)
    S = np.zeros((N, K))
    gday = np.zeros((N, W.SUMMER_AT))
    snap = {"th": None}
    rec = {key: [] for key in ("i", "k", "cal", "theta", "theta0", "peak", "L", "half", "shrinks", "nsess",
                               "neff_table4", "neff_nine_cell", "S", "rate", "a1", "d1", "a2", "d2", "a3", "d3")}
    o_space, o_lessons, o_decay = W.space, W.lessons, W.decay_to

    def count(i, k, cal):
        fresh = day_cnt[i, k] != cal
        i, k = i[fresh], k[fresh]
        if len(i) == 0:
            return
        _, first = np.unique(i * K + k, return_index=True)
        i, k = i[first], k[first]
        gap = np.where(last_cnt[i, k] >= 0, np.minimum(GAP_CAP, cal - last_cnt[i, k]), 0)
        for c in CONSTS:
            neff[c][i, k] += (1 + gap) ** ratio[c]
        nsess[i, k] += 1
        last_cnt[i, k] = cal
        day_cnt[i, k] = cal

    def space(w_, i, k, cal, y, g=None):
        i, k, y = np.asarray(i), np.asarray(k), np.asarray(y, bool)
        last = w_.last_prac[i, k]
        new = (last >= 0) & (cal - last >= 1)
        o_space(w_, i, k, cal, y, g)
        if new.any():
            exposed = new & ~y & (np.asarray(g) == 0) if g is not None else np.zeros_like(new)
            cnt = (new & y) | exposed
            count(i[cnt], k[cnt], cal)
            if not W.M1F:
                shrinks[i[new & ~y], k[new & ~y]] += 1

    def lessons(w_):
        before = w_.last_prac.copy()
        o_lessons(w_)
        today = W.calendar(w_.day)
        ii, kk = np.nonzero((w_.last_prac == today) & (before != today))
        if len(ii):
            shrinks[ii, kk] = 0  # world.py resets h at the lesson
            count(ii, kk, today)

    def decay_to(w_, cal):
        o_decay(w_, cal)
        snap["th"] = w_.theta.copy()

    W.space, W.lessons, W.decay_to = space, lessons, decay_to
    for day in range(W.SUMMER_AT):
        W.school_day(w)
        g = np.maximum(0.0, w.theta - snap["th"])
        S += g
        gday[:, day] = g.sum(1)
        cal = W.calendar(day)
        ii, kk = np.nonzero(w.last_prac == cal)
        keep = rng.random(len(ii)) < KEEP
        ii, kk = ii[keep], kk[keep]
        if not len(ii):
            continue
        L = w.limit()
        items = [w.practice_items[kk, (rng.random(len(kk)) * w.practice_n[kk]).astype(int)] for _ in range(3)]
        av = lambda it: w.item_a[it] if w.item_a is not None else np.ones(len(it))
        vals = dict(i=ii, k=kk, cal=np.full(len(ii), cal), theta=w.theta[ii, kk], theta0=w.theta0[ii, kk],
                    peak=w.peak[ii, kk], L=L[ii, kk], half=w.half[ii, kk], shrinks=shrinks[ii, kk],
                    nsess=nsess[ii, kk], neff_table4=neff["table4"][ii, kk], neff_nine_cell=neff["nine_cell"][ii, kk],
                    S=S[ii, kk], rate=W.rate(w, ii),
                    a1=av(items[0]), d1=w.delta_item[items[0]], a2=av(items[1]), d2=w.delta_item[items[1]],
                    a3=av(items[2]), d3=w.delta_item[items[2]])
        for key, v in vals.items():
            rec[key].append(np.asarray(v, float))
    arr = {key: np.concatenate(v) for key, v in rec.items()}
    arr["seed"] = np.full(len(arr["i"]), seed, float)
    arr["gday"] = gday
    arr["term_cal_days"] = np.array([W.calendar(W.SUMMER_AT - 1) + 1], float)
    arr["consts"] = np.array([W.G_PRACTICE, W.FAIL_LEARN, W.RE_C], float)
    np.savez_compressed(out, **arr)
    print(json.dumps({"seed": seed, "states": int(len(arr["i"])), "learners": int(len(np.unique(arr["i"])))}))


# ---------------------------------------------------------------- closed forms
def prob(th, a, d):
    return 1 / (1 + np.exp(-a * (1.6 * np.log(np.maximum(th, 1e-3) / 0.6) - d)))


def theta_after(e, model, tau, const="table4", c=1.0):
    """theta at the return after clock tau (days, or interference-clock days for R3) with no use of k."""
    hT = e["hT"]
    if model in ("TRIO", "R2", "R3"):
        b0, bn, _ = CONSTS[const]
        f = 1 / (1 + np.exp(-(b0 + bn * np.log(np.maximum(e[f"neff_{const}"], 1e-9)))))
        fl = np.minimum(e["peak"], e["theta0"] + f * np.maximum(0, e["peak"] - e["theta0"]))
        return np.where(e["theta"] > fl, fl + (e["theta"] - fl) / (1 + tau / hT), e["theta"])
    if model == "R1":
        th0 = e["theta0"]
        return np.where(e["theta"] > th0, th0 + (e["theta"] - th0) * (1 + tau / hT) ** -c, e["theta"])
    if model == "CURRENT":
        fl = np.maximum(e["theta0"], 0.5 * e["peak"])
        return np.where(e["theta"] > fl, fl + (e["theta"] - fl) / (1 + tau / e["half"]), e["theta"])
    raise ValueError(model)


def gains(e, th, p, ok, k3):
    G, FL, REC = k3
    base = G * e["rate"] * (1 / (1 + np.exp(-1.5))) * np.maximum(0, 1 - th / e["L"])
    return np.where(ok, base * (1 + REC * (1 - p)) / (1 + REC / 2), base * FL)


def return_seq(e, th_t, model, k3, sav_k=1.0):
    """p1, and given Y1 = 0 / 1: p2, p3 | Y2 = 1, p3 | Y2 = 0 (same-day attempts, no decay between them)."""
    mult = lambda th: (1 + sav_k * e["S"] / e["L"]) * (th < e["peak"]) + (th >= e["peak"]) if model == "R2" else 1.0
    p1 = prob(th_t, e["a1"], e["d1"])
    out = {"p1": p1}
    for y1 in (0, 1):
        th1 = th_t + mult(th_t) * gains(e, th_t, p1, bool(y1), k3)
        p2 = prob(th1, e["a2"], e["d2"])
        th2s = th1 + mult(th1) * gains(e, th1, p2, True, k3)
        th2f = th1 + mult(th1) * gains(e, th1, p2, False, k3)
        out[y1] = (p2, prob(th2s, e["a3"], e["d3"]), prob(th2f, e["a3"], e["d3"]))
    return out


def clocks(parts, e, mode):
    """R3: learner term clock rate r (per calendar day) and summer rate, holding the cycle's mean loss fixed."""
    r = {}
    rs = None
    allg, tc = [], parts[0]["term_cal_days"][0]
    for p in parts:
        allg.append(p["gday"])
    g = np.concatenate(allg)  # (learners over seeds, school days)
    sd = g.shape[1]
    gbar = g.mean()
    cyc = tc + SUMMER
    if mode == "pure":
        rate_i = (g.sum(1) / tc) / (g.sum() / (g.shape[0] * cyc))
        rs = 0.0
    else:
        W = mode / gbar
        tot = (1 + W * g).sum(1) + (tc - sd)  # weekend calendar days tick at 1
        m = (tot.sum() + g.shape[0] * SUMMER) / (g.shape[0] * cyc)
        rate_i = tot / tc / m
        rs = 1 / m
    seeds = np.concatenate([np.full(p["gday"].shape[0], p["seed"][0]) for p in parts])
    lid_g = seeds * 100000 + np.concatenate([np.arange(p["gday"].shape[0]) for p in parts])
    lookup = dict(zip(lid_g.tolist(), rate_i.tolist()))
    r = np.array([lookup[x] for x in e["lid"].tolist()])
    return r, rs


def stats_for(e, k3, r3, rs, const="table4", c=1.0, sav_k=1.0):
    """Per model: per-state pieces for A0/A1, B (90/120), C (14/90), plus each statistic's population value."""
    res = {}
    for M in MODELS + ("CURRENT",):
        r = r3 if M == "R3" else 1.0
        d = {}
        for t in (7, 14, 28):
            th = theta_after(e, M, r * t, const, c)
            seq = return_seq(e, th, M, k3, sav_k)
            d[f"A_{t}"] = seq
        for t in (14, 90):
            d[f"C_{t}"] = prob(theta_after(e, M, r * t, const, c), e["a1"], e["d1"])
        for G in (90, 120):
            if M == "R3":
                ts, tt = SUMMER * rs + r3 * (G - SUMMER), r3 * G
            else:
                ts = tt = float(G)
            d[f"B_{G}"] = (prob(theta_after(e, M, ts, const, c), e["a1"], e["d1"]),
                           prob(theta_after(e, M, tt, const, c), e["a1"], e["d1"]))
        res[M] = d
    return res


def A0(seq, y1=0):
    p1 = seq["p1"]
    p2, p3s, p3f = seq[y1]
    w_ = (1 - p1) if y1 == 0 else p1
    a = (p2 + p2 * p3s + (1 - p2) * p3f) / 2
    return float((w_ * a).sum() / w_.sum())


def population(d, e):
    few, many = e["nsess"] <= 3, e["nsess"] >= 8
    out = {}
    for t in (7, 14, 28):
        out[f"A0_{t}"] = A0(d[f"A_{t}"], 0)
        out[f"A1_{t}"] = A0(d[f"A_{t}"], 1)
        s = e["S"] / e["L"]
        lo, hi = s <= np.quantile(s, 1 / 3), s >= np.quantile(s, 2 / 3)
        sub = lambda m: {"p1": d[f"A_{t}"]["p1"][m], 0: tuple(x[m] for x in d[f"A_{t}"][0])}
        out[f"Ahist_{t}"] = A0(sub(hi), 0) - A0(sub(lo), 0)
    for G in (90, 120):
        ps, pt = d[f"B_{G}"]
        out[f"B_{G}"] = float(ps.mean() - pt.mean())
    p14, p90 = d["C_14"], d["C_90"]
    out["C1_90"] = float(p90[few].mean() - p90[many].mean())
    out["C2_90"] = float(p90.mean() - p14.mean())
    out["C3_90"] = float((p90[few].mean() - p14[few].mean()) - (p90[many].mean() - p14[many].mean()))
    return out


def ses(d, e, epl, rng):
    """SE of each statistic at NREF learners with epl episodes each, under TRIO draws (learners resampled)."""
    order = np.argsort(e["lid"], kind="stable")
    uniq, start, cnt = np.unique(e["lid"][order], return_index=True, return_counts=True)
    few, many = (e["nsess"] <= 3)[order], (e["nsess"] >= 8)[order]
    A = {t: (d[f"A_{t}"]["p1"][order],) + tuple(x[order] for x in d[f"A_{t}"][0]) for t in (7, 14, 28)}
    B = {G: tuple(x[order] for x in d[f"B_{G}"]) for G in (90, 120)}
    p14, p90 = d["C_14"][order], d["C_90"][order]
    vals = {k: [] for k in ("A0_7", "A0_14", "A0_28", "B_90", "B_120", "C1_90", "C2_90", "C3_90")}

    def draw_idx():
        L_ = rng.integers(0, len(uniq), NREF)
        m_l = np.maximum(1, np.floor(epl).astype(int) + (rng.random(NREF) < epl - np.floor(epl)))
        rep = np.repeat(np.arange(NREF), m_l)
        return start[L_][rep] + (rng.random(len(rep)) * cnt[L_][rep]).astype(int)

    for _ in range(REPS):
        idx = draw_idx()
        n = len(idx)
        for t in (7, 14, 28):
            p1, p2, p3s, p3f = (x[idx] for x in A[t])
            y1 = rng.random(n) < p1
            y2 = rng.random(n) < p2
            y3 = rng.random(n) < np.where(y2, p3s, p3f)
            f_ = ~y1
            vals[f"A0_{t}"].append(float(((y2 + y3) / 2)[f_].mean()))
        for G in (90, 120):
            idx2 = draw_idx()
            ys = rng.random(len(idx2)) < B[G][0][idx2]
            yt = rng.random(n) < B[G][1][idx]
            vals[f"B_{G}"].append(float(ys.mean() - yt.mean()))
        y90 = rng.random(n) < p90[idx]
        y14 = rng.random(n) < p14[idx]
        long_ = rng.random(n) < 0.5
        fw, mn = few[idx], many[idx]
        vals["C1_90"].append(float(y90[fw].mean() - y90[mn].mean()))
        vals["C2_90"].append(float(y90[long_].mean() - y14[~long_].mean()))
        vals["C3_90"].append(float((y90[long_ & fw].mean() - y14[~long_ & fw].mean())
                                   - (y90[long_ & mn].mean() - y14[~long_ & mn].mean())))
    return {k: float(np.std(v, ddof=1)) for k, v in vals.items()}


def analyse(out: str, files):
    parts = [dict(np.load(f)) for f in files]
    skip = {"gday", "term_cal_days", "consts"}
    e = {k: np.concatenate([p[k] for p in parts]) for k in parts[0] if k not in skip}
    e["lid"] = e["seed"] * 100000 + e["i"]
    e["peak"] = np.maximum(e["peak"], e["theta"])
    e["hT"] = np.minimum(HALF_MAX, e["half"] / SP_FAIL ** e["shrinks"])
    k3 = tuple(parts[0]["consts"])
    rng = np.random.default_rng([2026, 1104, 108])
    r3, rs = clocks(parts, e, 1.0)
    prim = stats_for(e, k3, r3, rs)
    popv = {M: population(prim[M], e) for M in prim}
    epls = sorted({EPL_CEIL} | {v[1] for v in COUNTED.values()})
    se_ref = {round(m, 4): ses(prim["TRIO"], e, m, rng) for m in epls}
    se_at = lambda stat, nl, epl: se_ref[round(epl, 4)][stat] * np.sqrt(NREF / nl)
    res = {"states": int(len(e["lid"])), "learners": int(len(np.unique(e["lid"]))),
           "state_summary": {"hT_quartiles": [float(x) for x in np.percentile(e["hT"], [25, 50, 75])],
                             "neff_table4_quartiles": [float(x) for x in np.percentile(e["neff_table4"], [25, 50, 75])],
                             "nsess_share_few_1_3": float((e["nsess"] <= 3).mean()),
                             "nsess_share_many_8plus": float((e["nsess"] >= 8).mean()),
                             "R3_term_rate_quartiles": [float(x) for x in np.percentile(r3, [25, 50, 75])],
                             "R3_summer_rate": rs},
           "population": popv, "se_ref_2000_learners": {str(k): v for k, v in se_ref.items()},
           "cells": {}, "verdict": {}}
    stat_sets = {"A": [f"A0_{t}" for t in (7, 14, 28)], "B": ["B_90", "B_120"], "C1": ["C1_90"], "C2": ["C2_90"],
                 "C3 (report)": ["C3_90"]}
    for cand, stats in stat_sets.items():
        carriers = CARRY[cand[0]]
        res["cells"][cand] = {}
        cand_sep = {}
        pair_sep = {}
        for corpus in carriers:
            cell = {}
            for stat in stats:
                t = int(stat.split("_")[1])
                row = {}
                for level in ("ceiling", "counted"):
                    if level == "ceiling":
                        nl, epl = CEIL[corpus], EPL_CEIL
                    else:
                        cn = None if cand == "B" else counted(corpus, t)  # no count exists for B (rule)
                        if cn is None:
                            continue
                        nl, epl = cn
                    se = se_at(stat, nl, epl)
                    z = {f"{a}-{b}": abs(popv[a][stat] - popv[b][stat]) / se for a, b in PAIRS}
                    z["CURRENT-TRIO (report)"] = abs(popv["CURRENT"][stat] - popv["TRIO"][stat]) / se
                    row[level] = {"learners": nl, "episodes_per_learner": epl, "se": se, "z": z,
                                  "min_detectable": Z_BAR * se}
                cell[stat] = row
                for a, b in PAIRS:
                    k = f"{a}-{b}"
                    zc = row["ceiling"]["z"][k]
                    zn = row.get("counted", {}).get("z", {}).get(k)
                    prev = pair_sep.get((corpus, k), "NOT")
                    if zc > Z_BAR:
                        v = "SEPARATES-PAIR" if (zn is not None and zn > Z_BAR) else "SEPARATES-PAIR (conditional on positivity)"
                        if prev == "NOT" or v == "SEPARATES-PAIR":
                            pair_sep[(corpus, k)] = v
                    else:
                        pair_sep.setdefault((corpus, k), "NOT")
                if all(row["ceiling"]["z"][f"{a}-{b}"] > Z_BAR for a, b in PAIRS):
                    cand_sep[corpus] = "SEPARATES"
            res["cells"][cand][corpus] = cell
            cand_sep.setdefault(corpus, "NOT")
        res["verdict"][cand] = {"per_corpus": cand_sep,
                                "per_pair": {f"{c} {k}": v for (c, k), v in sorted(pair_sep.items())}}
    # battery (informational): pairs separated by some counted candidate on some corpus
    bat = {}
    for cand, v in res["verdict"].items():
        if "report" in cand:
            continue
        for ck, verdict in v["per_pair"].items():
            corpus, pair = ck.split(" ")
            if verdict != "NOT":
                bat.setdefault(pair, []).append(f"{cand}:{corpus}{'' if verdict == 'SEPARATES-PAIR' else '*'}")
    res["battery"] = {f"{a}-{b}": bat.get(f"{a}-{b}", []) for a, b in PAIRS}
    # sensitivities: population values only (cannot change a verdict); z at the largest ceiling for orientation
    sens = {}
    for name, kw in {"R1_c_0.5": dict(c=0.5), "R1_c_1.5": dict(c=1.5), "nine_cell": dict(const="nine_cell"),
                     "SAV_K_5": dict(sav_k=5.0), "SAV_K_20": dict(sav_k=20.0)}.items():
        st = stats_for(e, k3, r3, rs, **kw)
        sens[name] = {M: population(st[M], e) for M in st}
    for mode in (0.25, 4.0, "pure"):
        r3m, rsm = clocks(parts, e, mode)
        st = stats_for(e, k3, r3m, rsm)
        sens[f"R3_W_{mode}"] = {"R3": population(st["R3"], e), "R3_term_rate_median": float(np.median(r3m)),
                                "R3_summer_rate": rsm}
    res["sensitivity"] = sens
    Path(out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({k: v["per_corpus"] for k, v in res["verdict"].items()}))
    print(json.dumps(res["battery"]))


if __name__ == "__main__":
    if sys.argv[1] == "harvest":
        harvest(int(sys.argv[2]), sys.argv[3])
    else:
        analyse(sys.argv[2], sys.argv[3:])
