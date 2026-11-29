"""Row 263, descriptive (not a criterion; run after the pass rule reported): the full p x t x o variance breakdown
(p, t, o, pt, po, to, pto,e) on the P5 task set at days 170/205, for comparison with the percentages in Shavelson,
Ruiz-Primo & Wiley (1999), Tables 1 and 2. Usage: OVERRIDE="OCC_PT_SD=4.79" python3 diag/row263_full_breakdown.py <tree> <seed>,
where <tree> is a whole-model directory whose world.py has the OCC_PT_SD edit (the row 263 lab edit tree)."""
import sys, os, json, numpy as np
tree, seed = sys.argv[1], int(sys.argv[2])
sys.path.insert(0, tree); os.chdir(tree)
import world as W
w = W.build(seed)
rng = np.random.default_rng(7); idx = rng.choice(W.N_LEARNERS, 400, replace=False); tasks = []
for _ in range(12):
    a1, a2 = rng.choice(W.TAUGHT, 2, replace=False)
    comps = sorted(set(W.comp(a1, q) for q in rng.choice(8, 3, replace=False)) | set(W.comp(a2, q) for q in rng.choice(8, 2, replace=False)))
    tasks.append((comps, len(tasks), rng.normal(scale=0.4)))
sc = lambda: np.column_stack([W.rich_score(w, idx, c, ctx, task_class=ctx % W.N_TASK_CLASSES) - d for c, ctx, d in tasks])
while w.day < 170: W.school_day(w)
S1 = sc()
while w.day < 205: W.school_day(w)
S2 = sc()
X = np.stack([S1, S2], 2); P, T, O = X.shape; g = X.mean()
mp, mt, mo = X.mean((1, 2)), X.mean((0, 2)), X.mean((0, 1)); mpt, mpo, mto = X.mean(2), X.mean(1), X.mean(0)
ss = lambda a: (a ** 2).sum()
MS = {
 "p": T*O*ss(mp-g)/(P-1), "t": P*O*ss(mt-g)/(T-1), "o": P*T*ss(mo-g)/(O-1),
 "pt": O*ss(mpt-mp[:,None]-mt[None,:]+g)/((P-1)*(T-1)),
 "po": T*ss(mpo-mp[:,None]-mo[None,:]+g)/((P-1)*(O-1)),
 "to": P*ss(mto-mt[:,None]-mo[None,:]+g)/((T-1)*(O-1)),
 "pto": ss(X-mpt[:,:,None]-mpo[:,None,:]-mto[None,:,:]+mp[:,None,None]+mt[None,:,None]+mo[None,None,:]-g)/((P-1)*(T-1)*(O-1))}
V = {"pto,e": MS["pto"]}
V["pt"] = (MS["pt"]-MS["pto"])/O; V["po"] = (MS["po"]-MS["pto"])/T; V["to"] = (MS["to"]-MS["pto"])/P
V["p"] = (MS["p"]-MS["pt"]-MS["po"]+MS["pto"])/(T*O); V["t"] = (MS["t"]-MS["pt"]-MS["to"]+MS["pto"])/(P*O)
V["o"] = (MS["o"]-MS["po"]-MS["to"]+MS["pto"])/(P*T)
V = {k: max(0.0, float(v)) for k, v in V.items()}; tot = sum(V.values())
print(json.dumps({"seed": seed, "OCC_PT_SD": getattr(W, "OCC_PT_SD", None), "pct": {k: round(100*v/tot, 1) for k, v in V.items()}, "var": {k: round(v, 3) for k, v in V.items()}}))
