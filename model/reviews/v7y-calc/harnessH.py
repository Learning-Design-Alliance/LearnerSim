import numpy as np, sys
d = np.load(sys.argv[1]); T, S, ev, cls, z, E = d["T"], d["S"], d["ev"], d["cls"], d["z"], d["E"]
n = len(cls); U = T | T.T
pairs, cnt = np.unique(ev, axis=0, return_counts=True)
def stats(nom, label):
    Sx = np.zeros((n, n), bool); Sx[nom[:, 1], nom[:, 0]] = True
    od, idg = Sx.sum(1), Sx.sum(0)
    h, a = nom[:, 0], nom[:, 1]; back = Sx[h, a]
    rc = np.mean([back[cls[a] == c].mean() for c in np.unique(cls[a])])
    sk = []
    for c in np.unique(cls):
        x = od[cls == c].astype(float); sk.append(((x - x.mean()) ** 3).mean() / x.std() ** 3)
    ins = np.mean([idg[cls == c].std() for c in np.unique(cls)]); outs = np.mean([od[cls == c].std() for c in np.unique(cls)])
    iu = np.argwhere(np.triu(U))
    anyu = (Sx[iu[:, 0], iu[:, 1]] | Sx[iu[:, 1], iu[:, 0]]).mean(); bothu = (Sx[iu[:, 0], iu[:, 1]] & Sx[iu[:, 1], iu[:, 0]]).mean()
    print(f"{label}: mean {od.mean():.2f} sd {od.std():.2f} max {od.max()} none {np.mean(od==0):.3f} recip {rc:.3f} "
          f"skew {np.mean(sk):.2f} pos {np.mean(np.array(sk)>0):.2f} inSD/outSD {ins/outs:.2f} ({ins:.2f}/{outs:.2f}) "
          f"never {np.mean(idg==0):.3f} union any {anyu:.2f} both {bothu:.2f}")
# share harness at q=.125 (registered)
tot = np.bincount(pairs[:, 1], weights=cnt, minlength=n); sh = cnt / tot[pairs[:, 1]]
stats(pairs[sh >= 0.125], "share q=.125")
# absolute-count harness: c fit to mean 2.47
for c in range(1, 60):
    if (cnt >= c).sum() / n <= 2.47: break
print("c =", c, "mean at c-1:", (cnt >= c - 1).sum() / n)
stats(pairs[cnt >= c], f"count c={c}")
stats(pairs[cnt >= c - 1], f"count c={c-1}")
# avoidance under the count harness: thin events per asker by m (binomial), mix 22/65/13 at .1/1/2.5
rng = np.random.default_rng(3)
typ = rng.choice(3, size=n, p=[.22, .65, .13]); m = np.array([.1, 1, 2.5])[typ]
for mav in (0.1, 0.3):
    m = np.array([mav, 1, 2.5])[typ]
    c2 = rng.poisson(cnt * m[pairs[:, 1]])  # Poisson approx of thinned/boosted per-pair counts
    for cc in range(1, 80):
        if (c2 >= cc).sum() / n <= 2.47: break
    stats(pairs[c2 >= cc], f"count harness + avoid mix av={mav} c={cc}")
    tot2 = np.bincount(pairs[:, 1], weights=c2, minlength=n); sh2 = np.where(tot2[pairs[:, 1]] > 0, c2 / np.maximum(tot2[pairs[:, 1]], 1), 0)
    stats(pairs[(sh2 >= 0.125) & (c2 > 0)], f"share harness + avoid mix av={mav}")
