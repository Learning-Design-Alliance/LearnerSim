"""S2 review: arms vs base on SPENT seeds 0-4 (full size). Run from the scratch copy of whole-model."""
import os, sys, json
os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, sys.argv[1])
import numpy as np
import score as S, targets as T, sensitivity as SN
SEEDS = [0, 1, 2, 3, 4]
base = S.load("rv-base", SEEDS)
pids = sorted(base[0][1]); live = [p for p in pids if S.live(p)]
carried = S.carried(base, SEEDS)
print("carried (live):", len(carried), carried)
bands_safe = {k: v for k, v in T.bands().items() if k in SN.safe_stats()}
bands_all, cur = T.bands(), T.current()
print("n bands", len(bands_all), "bands∩safe", len(bands_safe), "current", len(cur))
def num(d):
    return {k: v for k, v in d.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
out = {}
for tag in ("rv-stam", "rv-state", "rv-cand"):
    arm = S.load(tag, SEEDS)
    rec = S.judge(base, arm, live, SEEDS)
    harmed = S.harmed_of(rec)
    nc = [p for p, r in rec.items() if r["carried"] and r["harmed"] and p in S.NOT_CREDITED]
    keys = sorted(set(num(base[0][0])) & set(num(arm[0][0])))
    differ = [k for k in keys if any(base[s][0][k] != arm[s][0][k] for s in SEEDS)]
    moves = []
    for k in keys:
        b = np.array([base[s][0][k] for s in SEEDS], float); a = np.array([arm[s][0][k] for s in SEEDS], float)
        if not (np.isfinite(b).all() and np.isfinite(a).all()): continue
        sd = b.std(ddof=1)
        if not sd > 0: continue
        z = (a.mean() - b.mean()) / sd
        moves.append((abs(z), k, float(z), float(b.mean()), float(a.mean())))
    moves.sort(reverse=True)
    def calout(bands):
        res = []
        for k, bd in bands.items():
            if k not in keys: continue
            b = np.array([base[s][0][k] for s in SEEDS], float); a = np.array([arm[s][0][k] for s in SEEDS], float)
            if not (np.isfinite(b).all() and np.isfinite(a).all()): continue
            sd = b.std(ddof=1)
            if not sd > 0: continue
            z = (a.mean() - b.mean()) / sd
            inb = lambda m: bd[0] <= m <= bd[1]
            if inb(b.mean()) and not inb(a.mean()) and abs(z) >= 2: res.append((k, round(float(z), 1)))
        return res
    edge = {p: r["max_shift"] for p, r in rec.items() if r["carried"] and r["max_shift"] and abs(r["max_shift"][1]) >= 1}
    sm = [arm[s][0].get("SM_slope") for s in SEEDS]
    out[tag] = dict(harmed=harmed, harmed_not_credited=nc, n_differ=len(differ), n_keys=len(keys),
                    differ=differ if len(differ) < 80 else differ[:80], top_moves=[m[1:] for m in moves[:25]],
                    n_moves_ge2=sum(m[0] >= 2 for m in moves), cal_out_safe=calout(bands_safe), cal_out_bands=calout(bands_all),
                    cal_out_current=calout(cur), shifts_toward_edge_ge1=edge, SM_slope=sm, SM_slope_mean=float(np.mean(sm)),
                    SM_t=[arm[s][0].get("SM_t") for s in SEEDS],
                    newly_carried=[p for p in live if sum(base[s][1][p] for s in SEEDS) < 3 <= sum(arm[s][1][p] for s in SEEDS)],
                    lost=[p for p in carried if sum(arm[s][1][p] for s in SEEDS) < 3])
out["rv-base"] = dict(SM_slope=[base[s][0].get("SM_slope") for s in SEEDS], SM_t=[base[s][0].get("SM_t") for s in SEEDS],
                      carried=carried)
print(json.dumps(out, indent=1, default=str))
json.dump(out, open(os.path.join(os.path.dirname(__file__), "s2rev-seeds0-4.json"), "w"), indent=1, default=str)
