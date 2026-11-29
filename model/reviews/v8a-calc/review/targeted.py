"""Corrective re-teach targeted at learners the teacher judges below the class's P quantile of share of
limit (judgement r .65 within class), with the model's own lesson-gain shape (gains.npz). Reports the
correlation of the targeted gain D with pre and post, and the P8 statistics after scaling D to a mean of
+.20 base post SD (a score-scale stylisation)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
from pathlib import Path
import numpy as np
z = np.load(Path(__file__).with_name("gains.npz"))
pre, post, cls, gain, share = z["pre"], z["post"], z["cls"], z["gain"], z["share"]
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
rng = np.random.default_rng(11)
for P_ in (0.15, 0.30, 0.50, 1.0):
    D = np.zeros(len(pre))
    for g, s in zip(gain, share):
        mh = np.empty(len(pre))
        for q in np.unique(cls):
            m = cls == q; x = (s[m] - s[m].mean()) / (s[m].std() + 1e-9)
            mh[m] = 0.65 * x + np.sqrt(1 - 0.65 ** 2) * rng.standard_normal(m.sum())
        cut = np.array([np.quantile(mh[cls == q], P_) for q in np.unique(cls)])[cls]
        D += g * (mh <= cut)
    D2 = D * 0.20 * post.std() / D.mean()
    p2 = post + D2
    print(f"target judged bottom {P_:.0%}: r(D, pre) {c(D, pre):+.3f} r(D, post) {c(D, post):+.3f} |"
          f" P8a {c(pre, p2):.3f} P8b {c(pre, p2 - pre):+.3f} k {p2.std() / pre.std():.3f}")
