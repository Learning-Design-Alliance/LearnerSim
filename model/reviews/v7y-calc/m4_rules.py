"""M4 harness review: score candidate nomination rules on saved year-2 help events (m4_events.py output).
Each rule has one parameter, calibrated to the source's mean named count (2.47) only. Reciprocity and its
count-matched random-friend null are reported, never used to choose."""
import sys, numpy as np
TARGET = 2.47

def skew(x):
    x = np.asarray(x, float); s = x.std()
    return ((x - x.mean()) ** 3).mean() / s ** 3 if s > 0 else np.nan

def score(nom, cls, friends):
    n = len(cls); od = np.bincount(nom[:, 1], minlength=n); idg = np.bincount(nom[:, 0], minlength=n)
    C = np.unique(cls)
    s = set(map(tuple, nom)); back = np.array([(b, a) in s for a, b in nom])
    ca = cls[nom[:, 1]]; rec = np.mean([back[ca == c].mean() for c in np.unique(ca)])
    rng = np.random.default_rng(4747); rows = []  # as patterns.m4_nominations
    for a in np.flatnonzero(od > 0):
        fr = friends[a][friends[a] >= 0]
        if len(fr): rows += [(h, a) for h in rng.choice(fr, size=min(od[a], len(fr)), replace=False)]
    rows = np.array(rows); s2 = set(map(tuple, rows)); b2 = np.array([(b, a) in s2 for a, b in rows])
    cr = cls[rows[:, 1]]; nul = np.mean([b2[cr == c].mean() for c in np.unique(cr)])
    sk = np.array([skew(od[cls == c]) for c in C])
    return dict(mean=od.mean(), sd=od.std(), none=np.mean(od == 0), max=od.max(), skew=np.nanmean(sk),
                pos=np.mean(sk > 0), insd=np.mean([idg[cls == c].std() for c in C]), never=np.mean(idg == 0),
                rec=rec, null=nul)

def calib(f, lo, hi):  # f(par) -> mean named, monotone; bisection on a continuous parameter
    dec = f(lo) > f(hi)
    for _ in range(50):
        mid = (lo + hi) / 2
        if (f(mid) > TARGET) == dec: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def rules(ev, cls, friends):
    n = len(cls)
    pairs, inv, cnt = np.unique(ev[:, :2], axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    tot = np.bincount(pairs[:, 1], weights=cnt, minlength=n); share = cnt / tot[pairs[:, 1]]
    last = np.zeros(len(pairs)); np.maximum.at(last, inv, ev[:, 2]); end = ev[:, 2].max()
    pd = np.unique(np.column_stack([inv, ev[:, 2]]), axis=0); days = np.bincount(pd[:, 0], minlength=len(pairs))
    u = np.random.default_rng(91).random(len(pairs))  # boundary jitter: makes integer scores continuous in c
    out = {}
    q = calib(lambda t: (share >= t).sum() / n, 0, 1); out[f"(a) share >= q, q={q:.3f}"] = pairs[share >= q]
    c = calib(lambda t: (cnt + u >= t).sum() / n, 1, 200); out[f"(b) events >= c, c={c:.2f}"] = pairs[cnt + u >= c]
    dd = calib(lambda t: (days + u >= t).sum() / n, 1, 200); out[f"(d2) distinct days >= c, c={dd:.2f}"] = pairs[days + u >= dd]
    W = calib(lambda t: (last + u >= end + 1 - t).sum() / n, 0.01, end + 1)
    out[f"(d1) helped in last W days, W={W:.1f}"] = pairs[last + u >= end + 1 - W]
    # (c) top-k, k ~ Poisson(lam): the shape is assumed (only the mean is fitted); ties broken at random
    order = np.lexsort((u, -cnt, pairs[:, 1])); rk = np.empty(len(pairs), int)
    st = np.searchsorted(pairs[order, 1], pairs[order, 1]); rk[order] = np.arange(len(pairs)) - st
    kd = np.random.default_rng(92).random(n)
    from scipy.stats import poisson
    kof = lambda lam: poisson.ppf(kd, lam)
    lam = calib(lambda t: (rk < kof(t)[pairs[:, 1]]).sum() / n, 0.01, 20)
    out[f"(c) top-k, k~Poisson(lam), lam={lam:.2f}"] = pairs[rk < kof(lam)[pairs[:, 1]]]
    out["(ref) every helper (c=1)"] = pairs
    return out, dict(E=np.bincount(ev[:, 1], minlength=n), H=np.bincount(pairs[:, 1], minlength=n), cnt=cnt)

for f in sys.argv[1:]:
    d = np.load(f); ev, cls, friends = d["ev"], d["cls"], d["friends"]
    print(f"== {f.split('/')[-1]}  harness file: q_fit {float(d['q_fit']):.4f} sd {float(d['sd']):.2f} none {float(d['none']):.3f} recip {float(d['recip']):.3f} null {float(d['null']):.3f}")
    out, dg = rules(ev, cls, friends)
    print(f"{'rule':40s} mean   SD  none max  skew  pos  inSD never | recip null")
    for k, nom in out.items():
        r = score(nom, cls, friends)
        print(f"{k:40s} {r['mean']:.2f} {r['sd']:.2f} {r['none']:.3f} {r['max']:3d} {r['skew']:5.2f} {r['pos']:.2f} {r['insd']:.2f} {r['never']:.3f} | {r['rec']:.3f} {r['null']:.3f}")
    E, H, deg = dg["E"], dg["H"], (friends >= 0).sum(1)
    print(f"events/asker: mean {E.mean():.1f} sd {E.std():.1f} zero {np.mean(E==0):.3f} skew {skew(E):.2f} | distinct helpers: mean {H.mean():.2f} sd {H.std():.2f} max {H.max()} | friends: mean {deg.mean():.2f} sd {deg.std():.2f} zero {np.mean(deg==0):.3f} max {deg.max()}")
    print(f"events per pair: median {np.median(dg['cnt']):.0f}, corr(distinct helpers, events) {np.corrcoef(H, E)[0,1]:.2f}")
