"""P8 feasibility on the captured null: between/within-class decomposition, and the P8 statistics after
adding a stylised gain D (mean +.20 base post SD, TL10a) of several shapes to post. Score-scale and
additive: an approximation to what re-teaching could do, not a model run."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
from pathlib import Path
import numpy as np
z = np.load(Path(__file__).with_name("cap.npz"))
pre, post, cls = z["pre"], z["post"], z["cls"]
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def icc(x):
    m = np.array([x[cls == q].mean() for q in np.unique(cls)])
    return m[cls].var() / x.var()
def p8(post2):
    return c(pre, post2), c(pre, post2 - pre), post2.std() / pre.std()
print(f"null: P8a {c(pre, post):.3f} P8b {c(pre, post - pre):+.3f} k {post.std() / pre.std():.3f}")
print(f"between-class share: pre {icc(pre):.3f}  post {icc(post):.3f}  gain {icc(post - pre):.3f}")
cm = np.array([pre[cls == q].mean() for q in np.unique(cls)])[cls]
wz = (pre - cm)
print(f"r(class mean pre, gain) {c(cm, post - pre):+.3f}; within-class r(pre dev, gain) {c(wz, post - pre):+.3f}")
sd = post.std(); mu = 0.20 * sd
rng = np.random.default_rng(5)
def scale(D):
    return D * mu / D.mean()
zs = (pre - pre.mean()) / pre.std()
print("\nadded gain D, mean +.20 post SD:  P8a  P8b  k   r(D,pre)")
rows = {}
# 1. whole class, Matthew-shaped within class (r with prior like the lesson gain), equal across classes
for rho in (0.0, 0.3, 0.5):
    D = np.maximum(0, 1 + rho * (pre - cm) / (pre - cm).std() + np.sqrt(1 - rho ** 2) * 0.5 * rng.standard_normal(len(pre)))
    rows[f"whole class, within r~{rho}"] = scale(D)
# 2. class-level allocation only, perfectly compensatory between classes
for a in (1.0, 3.0):
    D = np.exp(-a * (cm - cm.mean()) / cm.std()); rows[f"class allocation exp(-{a} z_class)"] = scale(D)
# 3. targeted to learners the teacher judges below a cut (r_T .65 noisy judgement of pre, within class)
for share in (0.15, 0.30, 0.50):
    e = rng.standard_normal(len(pre))
    mh = 0.65 * wz / wz.std() + np.sqrt(1 - 0.65 ** 2) * e
    cut = np.quantile(mh, share)
    D = (mh < cut).astype(float); rows[f"targeted, judged bottom {int(share*100)}% within class"] = scale(D)
for k, D in rows.items():
    a, b, kk = p8(post + D)
    print(f"  {k:42s} {a:.3f} {b:+.3f} {kk:.3f}  {c(D, pre):+.2f}")
# Required shape: smallest |r(D, post)| that brings var(post + D) to the band's k at r .87 (k <= 1.22)
need = (1.219 / (post.std() / pre.std())) ** 2
x = np.linspace(0.01, 2, 2000)
ok = [(xx, (need - 1 - xx ** 2) / (2 * xx)) for xx in x]
best = max(ok, key=lambda t: t[1])
print(f"\nk <= 1.219 needs var ratio {need:.3f}: r(D, post) <= {best[1]:+.3f} at sd(D) = {best[0]:.2f} post SD (best case)")
