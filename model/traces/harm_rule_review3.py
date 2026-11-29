# Harm-rule review (2026-11-03, Denver), part 3. Existing outputs only.
# (a) the proposed continuous rule on the five past candidates (information only; past verdicts stand);
# (b) a PAIRED null and paired power: each candidate seed = base seed's deviation x rho + an independent base seed's
#     deviation x sqrt(1 - rho^2) (one mix for every statistic, so the statistics' joint structure is kept); passes
#     recomputed for the fragile patterns, the independent seed's verdicts elsewhere (all of those pass 24-25 of 25);
# (c) 10 seeds per batch (carried >= 6 of 10, harmed <= 4 of 10, the same edge excuse).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harm_rule_review2 import *  # noqa: F401,F403  (data and helpers only)
import numpy as np
import score as S

KS = (1.5, 2.0, 2.5)
ALLKEYS = [k for k in P[52][0] if isinstance(P[52][0][k], (int, float)) and all(isinstance(P[s][0].get(k), (int, float)) for s in SEEDS)]
MU = {k: float(np.mean([P[s][0][k] for s in SEEDS])) for k in ALLKEYS}

def near_edge(b, c, pid, k):
    """Proposed rule with a proximity gate: shift > k AND candidate pooled mean within 1 base SD of that edge or past it."""
    for name, get, band in gate_stats(pid):
        try:
            bb = np.array([get(x) for x in b], float); cc = np.array([get(x) for x in c], float)
        except KeyError:
            continue
        sdb = bb.std(ddof=1); sd = max(sdb, (cc - bb).std(ddof=1))
        for e, sg in ((band[0], -1), (band[1], 1)):
            if np.isfinite(e) and sd > 0 and sg * (cc - bb).mean() / sd > k and sg * (e - cc.mean()) <= sdb:
                return True
    return False

# ---- (a) past candidates -------------------------------------------------------------------------------------
print("(a) Proposed rule on the past candidates (candidate vs its batch's base, same seeds); credited carried patterns")
for kb, (bt, seeds, ct) in B.items():
    rec = S.judge(base[kb], cand[kb], pids, seeds)
    car = [p for p, r in rec.items() if r["carried"]]
    cur_h = [p for p in car if rec[p]["harmed"]]
    xs = {p: cont_shift([base[kb][s][0] for s in seeds], [cand[kb][s][0] for s in seeds], p) for p in car}
    out = []
    for k in KS:
        h = sorted(p for p in car if (xs[p] is not None and xs[p] > k) or (xs[p] is None and rec[p]["harmed"]))
        g = sorted(p for p in car if (xs[p] is not None and near_edge([base[kb][s][0] for s in seeds], [cand[kb][s][0] for s in seeds], p, k)) or (xs[p] is None and rec[p]["harmed"]))
        out.append(f"k{k}: {h or '-'} gated {g or '-'}")
    big = sorted(((p, round(x, 1)) for p, x in xs.items() if x is not None and x > 1.5), key=lambda t: -t[1])
    print(f"  {kb}: {len(car)} carried; current harmed {cur_h or '-'}")
    print(f"      shifts > 1.5 SD toward an edge: {big}")
    for o in out:
        print("      " + o)

# ---- (b) paired null and power ---------------------------------------------------------------------------------
def mix(bs, us, rho, plant_pid=None, d=0.0):
    out = []
    for b, u in zip(bs, us):
        st = dict(P[u][0])
        for k in ALLKEYS:
            st[k] = MU[k] + rho * (P[b][0][k] - MU[k]) + np.sqrt(1 - rho ** 2) * (P[u][0][k] - MU[k])
        if plant_pid:
            key, sg = PLANT[plant_pid]
            st[key] += sg * d * SDB[key]
        ps = dict(P[u][1])
        for p in RULE:
            ps[p] = bool(RULE[p](st))
        out.append((st, ps))
    return out
SDB = {k: float(np.std([P[s][0][k] for s in SEEDS], ddof=1)) for k, _ in PLANT.values()}

def trial(n, rho, plant_pid=None, d=0.0, pid_list=None):
    idx = list(rng.permutation(SEEDS)); bs, us = idx[:n], idx[n:2 * n]
    crec = mix(bs, us, rho, plant_pid, d)
    bd = {i: P[s] for i, s in enumerate(bs)}; cd = dict(enumerate(crec))
    pl = pid_list or pids
    rec = S.judge(bd, cd, pl, list(range(n)))
    xs = {p: cont_shift([P[s][0] for s in bs], [c[0] for c in crec], p) for p, r in rec.items() if r["carried"]}
    return rec, xs, [P[s][0] for s in bs], [c[0] for c in crec]

def set_seeds(n):
    if n == 5:
        S.CARRIED_MIN = 3; S.harm_rule.__defaults__ = (2, 2.0, "either", False, False); S.stat_flags.__defaults__ = (1.0, 2, 3)
    else:
        S.CARRIED_MIN = 6; S.harm_rule.__defaults__ = (4, 2.0, "either", False, False); S.stat_flags.__defaults__ = (1.0, 4, 6)

N = 3000
print(f"\n(b) Paired null ({N} draws): P(any credited carried pattern harmed), by rho")
print("    rule:            current   (b) base>=4/5   k1.5   k2   k2.5   k2+gate   [10 seeds: current, k2]")
for rho in (0.0, 0.5, 0.66, 0.8):
    res = {"cur": 0, "b": 0, **{k: 0 for k in KS}, "g2": 0}
    for _ in range(N):
        rec, xs, bb, cc = trial(5, rho)
        car = [p for p, r in rec.items() if r["carried"]]
        res["cur"] += any(rec[p]["harmed"] for p in car)
        res["b"] += any(rec[p]["harmed"] and rec[p]["base"] >= 4 for p in car)
        for k in KS:
            res[k] += any((xs[p] is not None and xs[p] > k) or (xs[p] is None and rec[p]["harmed"]) for p in car)
        res["g2"] += any((xs[p] is not None and near_edge(bb, cc, p, 2.0)) or (xs[p] is None and rec[p]["harmed"]) for p in car)
    set_seeds(10)
    c10 = k10 = 0
    for _ in range(N // 3):
        rec, xs, bb, cc = trial(10, rho)
        car = [p for p, r in rec.items() if r["carried"]]
        c10 += any(rec[p]["harmed"] for p in car)
        k10 += any((xs[p] is not None and xs[p] > 2.0) or (xs[p] is None and rec[p]["harmed"]) for p in car)
    set_seeds(5)
    print(f"    rho {rho:.2f}:        {res['cur'] / N:.2f}      {res['b'] / N:.2f}          "
          + "  ".join(f"{res[k] / N:.3f}" for k in KS) + f"   {res['g2'] / N:.3f}     [{c10 / (N // 3):.2f}, {k10 / (N // 3):.3f}]")

print(f"\n(b') Paired power at rho .66 (P(harmed | carried), the planted pattern only; 'true' = candidate's expected pass rate)")
for pid in PLANT:
    row = []
    for d in (1, 2, 3):
        n_ = h = hb = t = 0; hk = {k: 0 for k in KS}; hg = 0; h10 = n10 = 0
        for _ in range(600):
            rec, xs, bb, cc = trial(5, 0.66, pid, d, [pid])
            r = rec[pid]
            if not r["carried"]:
                continue
            n_ += 1; h += r["harmed"]; hb += r["harmed"] and r["base"] >= 4
            for k in KS:
                hk[k] += xs[pid] is not None and xs[pid] > k
            hg += near_edge(bb, cc, pid, 2.0)
        set_seeds(10)
        for _ in range(200):
            rec, xs, bb, cc = trial(10, 0.66, pid, d, [pid])
            if rec[pid]["carried"]:
                n10 += 1; h10 += rec[pid]["harmed"]
        set_seeds(5)
        row.append(f"{d}SD cur {h / n_:.2f} (b) {hb / n_:.2f} k1.5 {hk[1.5] / n_:.2f} k2 {hk[2.0] / n_:.2f} k2.5 {hk[2.5] / n_:.2f} gate2 {hg / n_:.2f} 10s {h10 / max(n10, 1):.2f}")
    print(f"  {pid:5s} " + " | ".join(row))
