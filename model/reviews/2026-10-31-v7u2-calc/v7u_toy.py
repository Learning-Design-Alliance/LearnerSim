"""Toy check of v7u non-trap statistics: what c_post = sigmoid(K*logit(a) + logit(judged)) implies
for C2 (majority-minority), C3-CC (within-learner gamma), C8 (lowest-decile accuracy), with no guessing
floor (as in answer_kind) and with a .25 floor (as in answer_short)."""
import numpy as np
rng = np.random.default_rng(0)
lg = lambda x: np.log(np.clip(x,1e-6,1-1e-6)/(1-np.clip(x,1e-6,1-1e-6)))
sg = lambda x: 1/(1+np.exp(-x))
def gamma(c, y):
    # Goodman-Kruskal gamma for one learner
    r, w = c[y], c[~y]
    if len(r)==0 or len(w)==0: return np.nan
    d = r[:,None]-w[None,:]
    C, D = (d>0).sum(), (d<0).sum()
    return (C-D)/max(C+D,1)
def run(m, K, floor, n=600, J=300, slip=0.05):
    mu = rng.normal(m, 1.0, n)[:,None]; delta = rng.normal(0, 0.67, J)[None,:]
    eta_p = mu - delta
    eta = eta_p + rng.normal(0,0.35,(n,J)) + 0.4*rng.normal(0,0.8,(n,J))
    q = sg(eta)
    frac = sg((mu-0.5))  # stand-in share of limit
    kn = sg(12*(frac-0.75)) * np.ones((1,J))
    isk = rng.random((n,J)) < kn
    # answer: 0 correct, 1..3 wrong options
    if floor:
        pr = 0.25+0.75*q
    else:
        pr = q
    right = np.where(isk, rng.random((n,J)) < 1-slip, rng.random((n,J)) < pr)
    opt = np.where(right, 0, 1+rng.integers(0,3,(n,J)))
    a = np.where(isk, np.where(right, 1-slip, slip/3), np.where(right, pr, (1-pr)/3))
    mj = 0.65
    jud = sg(mj*lg(0.25+0.75*sg(eta_p)) + 0.5*(1-mj))
    c = sg(K*lg(a) + lg(jud))
    # C2 pooled and per-item
    maj = np.array([np.bincount(opt[:,j],minlength=4).argmax() for j in range(J)])
    ismaj = opt == maj[None,:]
    pooled = 100*(c[ismaj].mean()-c[~ismaj].mean())
    per = [100*(c[ismaj[:,j],j].mean()-c[~ismaj[:,j],j].mean()) for j in range(J) if (~ismaj[:,j]).sum()>0]
    cc = c - c.mean(1,keepdims=True)
    within = [100*(cc[ismaj[:,j],j].mean()-cc[~ismaj[:,j],j].mean()) for j in range(J) if (~ismaj[:,j]).sum()>0]
    g = np.nanmean([gamma(c[i], right[i]) for i in range(0,n,3)])
    thr = np.quantile(c, 0.1)
    c8 = right[c <= thr].mean()
    return dict(acc=round(right.mean(),2), C2_pooled=round(pooled,1), C2_item=round(np.mean(per),1), C2_item_centred=round(np.mean(within),1), C3cc=round(g,2), C8=round(c8,2), share_CW=round(np.mean(maj!=0),3))
for floor in (False, True):
    for m in (0.0, 1.0, 2.0):
        for K in (0.0, 0.5, 1.0, 2.0, 3.0):
            print('floor' if floor else 'nofloor', 'm',m,'K',K, run(m,K,floor))
