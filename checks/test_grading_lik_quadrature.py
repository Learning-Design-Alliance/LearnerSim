"""GRADE_LIK quadrature against a brute-force posterior, for the narrow likelihoods that collapsed the 40-node step
(independent review, 26 Nov). Run from model/: python3 ../checks/test_grading_lik_quadrature.py"""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import e3_core as E
def brute(scheme, par, a, b, Sm, v, y):
    u = np.linspace(Sm - 12*np.sqrt(v), Sm + 12*np.sqrt(v), 200001)
    L = E.grade_lik(scheme, np.array([[y]]), a*(u[None, :]-b), par, None, None)[0]
    w = np.exp(-0.5*(u-Sm)**2/v)*L
    m = (w*u).sum()/w.sum(); return m, (w*(u-m)**2).sum()/w.sum()
ok = True
for scheme, par, a, v, y in [("scalar", {"sd0": .1}, 2., 2.25, .7), ("scalar", {"sd0": .1}, 3., 4., .6),
                             ("scalar", {"sd0": .02}, 2., 1., .55), ("partial", {"points": 40}, 2., 1., 30/40)]:
    E.set_grading_lik(scheme, **par)
    g, J = E._step_lik(np.array([a]), np.array([0.]), np.array([0.]), np.array([1.]), np.array([0.]), np.array([v]), np.array([y]))
    vpost = 1/(1/v + J[0]); mpost = vpost*(0/v + J[0]*(0 + g[0]/J[0]))
    mb, vb = brute(scheme, E.GRADE_LIK_PAR, a, 0., 0., v, y)
    good = abs(mpost-mb) < .01 and abs(vpost-vb)/vb < .05
    ok &= good
    print(scheme, par, f"step mean {mpost:.4f} var {vpost:.4f} | brute {mb:.4f} {vb:.4f}", "OK" if good else "BAD")
E.set_grading_lik("off")
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
