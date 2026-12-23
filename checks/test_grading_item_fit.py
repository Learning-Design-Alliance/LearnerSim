"""Item calibration under each grading likelihood recovers known items (row 429; independent review, 26 Nov: the
Bernoulli fit of graded grades shifted b by the categories' mean cut). Synthetic: 1,500 learners, 60 items, about 30
answers each, grades drawn by grading.respond from known a, b, with assessment and grader noise; stage 1
(e3_core.static_items) fitted with the scheme's likelihood installed. Pass: corr(b_hat, b) >= .95, |mean(b_hat - b)|
<= .15, corr(a_hat, a) >= .6, for every scheme; and the Bernoulli fit of the same categorical grades shows the shift
this fixes (|mean(b_hat - b)| > .3), so the test can see it; and with no noise the binary likelihood fits exactly
what the Bernoulli stage fits. About 8 minutes on GitHub's machine, so it runs weekly (weekly.yml):
    python3 checks/test_grading_item_fit.py
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import e3_core as E  # noqa: E402
import grading as G  # noqa: E402


def world(scheme, seed=7, nl=1500, I=60, per=30):
    r = np.random.default_rng(seed)
    th = r.standard_normal(nl)
    a = r.uniform(0.7, 1.6, I)
    b = r.standard_normal(I)
    l = np.repeat(np.arange(nl), per)
    it = np.concatenate([r.choice(I, per, replace=False) for _ in range(nl)])
    eta = a[it] * (th[l] - b[it])
    G.SCHEME, G.GRADE_MODEL, G.ASSESS_REL, G.GRADER_REL = scheme, "irt", 0.85, 0.8
    y, info = G.respond(eta, r)
    at = SimpleNamespace(i=it, y=np.asarray(y, float), l=l, x=np.zeros(len(it)), nl=nl)
    return at, a, b, info, I


fails, lines = [], []
for scheme in ("binary", "categorical", "partial", "scalar"):
    at, a, b, info, I = world(scheme)
    G.install_e3_lik(info)
    c, d = np.zeros(I), np.ones(I)
    ah, bh, th, beta = E.static_items(at, c, d, np.zeros(I, int), I, rounds=4, log=lambda *_: None)
    E.set_grading_lik("off")
    cb, mb, ca = np.corrcoef(bh, b)[0, 1], float((bh - b).mean()), np.corrcoef(ah, a)[0, 1]
    lines.append(f"{scheme:12} corr b {cb:.3f}  mean(b_hat - b) {mb:+.3f}  corr a {ca:.3f}")
    if not (cb >= .95 and abs(mb) <= .15 and ca >= .6):
        fails.append(lines[-1])
    if scheme == "categorical":
        ah0, bh0, _, _ = E.static_items(at, c, d, np.zeros(I, int), I, rounds=4, log=lambda *_: None)
        m0 = float((bh0 - b).mean())
        lines.append(f"{'':12} Bernoulli fit of the same grades: mean(b_hat - b) {m0:+.3f} (the shift fixed)")
        if abs(m0) <= .3:
            fails.append("the Bernoulli fit shows no shift, so the test cannot see the fault")
# Equivalence: the binary likelihood with no noise is the Bernoulli 4PL, so its fit must equal the Bernoulli stage's.
r = np.random.default_rng(3)
nl, I, per = 800, 40, 25
th = r.standard_normal(nl); a = r.uniform(.7, 1.6, I); b = r.standard_normal(I)
l = np.repeat(np.arange(nl), per)
it = np.concatenate([r.choice(I, per, replace=False) for _ in range(nl)])
c, d = np.full(I, .2), np.full(I, .99)
P = c[it] + (d[it] - c[it]) / (1 + np.exp(-a[it] * (th[l] - b[it])))
at = SimpleNamespace(i=it, y=(r.random(len(it)) < P).astype(float), l=l, x=r.random(len(it)), nl=nl)
solver = E.SOLVER
E.SOLVER = "lbfgs"
a0, b0, _, be0 = E.static_items(at, c, d, np.zeros(I, int), I, rounds=4, log=lambda *_: None)
E.set_grading_lik("binary", sd_assess=0.0, eps0=0.0, eps1=0.0)
a1, b1, _, be1 = E.static_items(at, c, d, np.zeros(I, int), I, rounds=4, log=lambda *_: None)
E.set_grading_lik("off")
E.SOLVER = solver
db, da = float(np.abs(b1 - b0).max()), float(np.abs(a1 - a0).max())
lines.append(f"binary, no noise, against the Bernoulli stage: max|b diff| {db:.4f}, max|a diff| {da:.4f}, "
             f"beta {be1:.4f} vs {be0:.4f}")
if db > .01 or da > .01 or abs(be1 - be0) > .01:
    fails.append(lines[-1])
G.SCHEME = "off"
print("\n".join(lines))
print("FAIL\n" + "\n".join(fails) if fails else "PASS: items recovered under every grading likelihood")
sys.exit(1 if fails else 0)
