import numpy as np, json, sys
f = sys.argv[1]
d = np.load(f); T, S, ev, cls, z, E = d["T"], d["S"], d["ev"], d["cls"], d["z"], d["E"]
n = len(cls); U = T | T.T
outd = S.sum(1); ind = S.sum(0); ud = U.sum(1)
# named as a function of union size (null): fraction of union friends named
print("union deg -> mean named, frac named, count")
for k in range(0, 9):
    m = ud == k
    if m.sum() > 5: print(k, round(outd[m].mean(), 2), round(outd[m].mean() / max(k, 1), 2), m.sum())
# P(named | j in union_i) by union size
# reciprocated-nomination construction (as in null script, same seed)
rho = 0.63; mu = rho / (2 - rho)
one = np.argwhere(np.triu(U & ~(T & T.T))); mu0 = np.triu(T & T.T).sum() / np.triu(U).sum()
p_up = (mu - mu0) / (1 - mu0)
T2 = T.copy(); up = one[np.random.default_rng(7).random(len(one)) < p_up]
T2[up[:, 0], up[:, 1]] = True; T2[up[:, 1], up[:, 0]] = True
o2 = T2.sum(1)
def sk(x): x = x.astype(float); return ((x - x.mean()) ** 3).mean() / x.std() ** 3
print("own nominations raw: mean %.2f sd %.2f cv %.2f zero %.3f" % (T.sum(1).mean(), T.sum(1).std(), T.sum(1).std() / T.sum(1).mean(), np.mean(T.sum(1) == 0)))
print("own after reciprocation: mean %.2f sd %.2f cv %.2f zero %.3f skew %.2f" % (o2.mean(), o2.std(), o2.std() / o2.mean(), np.mean(o2 == 0), sk(o2)))
cs = [sk(o2[cls == c]) for c in np.unique(cls)]
print("class skew of own(after): mean %.2f share pos %.2f" % (np.nanmean(cs), np.mean(np.array(cs) > 0)))
print("union: mean %.2f sd %.2f, mutual share of union pairs raw %.3f" % (ud.mean(), ud.std(), mu0))
# predicted named under directed routing, friend part only, via the null's named fraction by set size
fr = {k: outd[ud == k].mean() / k for k in range(1, 13) if (ud == k).sum() > 5}
g = np.array([min(k, k * fr.get(k, fr[max(fr)])) if k > 0 else 0 for k in o2])
print("pred named (friends only, P_OUT=0): mean %.2f sd %.2f cv %.2f" % (g.mean(), g.std(), g.std() / g.mean()))
# HN6 on T2 mutual pairs, prob named ~ fr[|F_i|]
iu = np.argwhere(np.triu(T2 & T2.T))
pi = np.array([fr.get(o2[i], 1.0) for i, j in iu]); pj = np.array([fr.get(o2[j], 1.0) for i, j in iu])
print("pred HN6 any %.2f both %.2f (P_OUT=0, indep)" % (np.mean(1 - (1 - pi) * (1 - pj)), np.mean(pi * pj)))
for P in (0.1, 0.2, 0.3):
    a = pi * 1; b = pj * 1
    print("  P_OUT", P, "friend share per friend scales by", 1 - P)
# in-degree vs out-degree SD in null (per class)
print("null in SD %.2f out SD %.2f" % (np.mean([ind[cls == c].std() for c in np.unique(cls)]), np.mean([outd[cls == c].std() for c in np.unique(cls)])))
print("in-degree by z tercile:", [round(ind[(z > a) & (z <= b)].mean(), 2) for a, b in ((-9, -.43), (-.43, .43), (.43, 9))])
# null HN6 on union pairs
iu2 = np.argwhere(np.triu(U)); anyu = S[iu2[:, 0], iu2[:, 1]] | S[iu2[:, 1], iu2[:, 0]]; bothu = S[iu2[:, 0], iu2[:, 1]] & S[iu2[:, 1], iu2[:, 0]]
print("null on union pairs: any %.3f both %.3f" % (anyu.mean(), bothu.mean()))
print("null on T2-mutual pairs: any %.3f both %.3f" % ((S[iu[:, 0], iu[:, 1]] | S[iu[:, 1], iu[:, 0]]).mean(), (S[iu[:, 0], iu[:, 1]] & S[iu[:, 1], iu[:, 0]]).mean()))
# events per tie in null
pairs, cnt = np.unique(ev, axis=0, return_counts=True)
print("events per helper-asker pair: median", np.median(cnt), "q10", np.quantile(cnt, .1))
print("E quantiles", np.quantile(E, [.05, .1, .25, .5]))
