# Independent review of the gated harm rule: the pooled-reference null and power at k 2 and k 1.5 (CARRIED_SHARE .5,
# so AT5 and N2 are judged), out of sample (L2BO: reference from 15 seeds, base one held-out batch, independent seeds
# another). Information for the project lead; k stays 2 under.   python3 traces/gated_review_k.py [N]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import harm_rule_gated_null as G
import score as S
N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
rng = np.random.default_rng(1104)
B = [list(range(32 + 5 * i, 37 + 5 * i)) for i in range(5)]
S.CARRIED_SHARE = 0.5
refs = {}
def draw():
    i, j = rng.choice(5, 2, replace=False)
    key = tuple(sorted((i, j)))
    if key not in refs:
        rs = [s for b in range(5) if b not in key for s in B[b]]
        refs[key] = S.reference_from({s: G.P[s] for s in rs}, {"r": rs})
    return B[i], list(rng.permutation(B[j])), refs[key]
for k in (2.0, 1.5):
    for rho in (0.0, 0.66):
        h = 0
        for _ in range(N):
            bs, us, ref = draw()
            rec = S.judge_gated({a: G.P[s] for a, s in enumerate(bs)}, dict(enumerate(G.mix(bs, us, rho))), G.pids, list(range(5)), ref, k=k)
            h += bool([p for p, r in rec.items() if r["carried"] and r.get("harmed") and p not in S.NOT_CREDITED])
        print(f"k {k}: null rho {rho}: {h / N:.3f}")
    row = []
    for pid in ("AT5", "G2", "NW-i"):
        for d in (1, 2):
            h = n = 0
            for _ in range(N // 3):
                bs, us, ref = draw()
                if not ref["patterns"][pid]["carried"]:
                    continue
                n += 1
                rec = S.judge_gated({a: G.P[s] for a, s in enumerate(bs)}, dict(enumerate(G.mix(bs, us, .66, pid, d))), [pid], list(range(5)), ref, k=k)
                h += bool(rec[pid]["harmed"])
            row.append(f"{pid} {d} SD {h / max(n, 1):.2f}")
    print(f"k {k}: power rho .66 (given the reference carries it): " + ", ".join(row))
