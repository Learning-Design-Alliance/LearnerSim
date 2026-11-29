"""DV2 under v7w: back out year-1 and year-2 standing correlations from the null's latent SC r,
then predict the change in r(SC_M, SC_V) with a fixed residual (share h, phi set from DV1 in year 1)."""
import numpy as np
from scipy.optimize import fsolve
import importlib.util, sys
spec = importlib.util.spec_from_file_location("alg", sys.argv[1]); 
near = {0: 1, 1: 0, 2: 3, 3: 2}
def W(own, nb, far):
    w = np.zeros((4, 4))
    for d in range(4):
        w[d, d] = own; w[d, near[d]] = nb
        for k in range(4):
            if k not in (d, near[d]): w[d, k] = far
    return w
def R(rn, rf):
    r = np.full((4, 4), rf); np.fill_diagonal(r, 1)
    for d in range(4): r[d, near[d]] = rn
    return r
def corr(C):
    s = np.sqrt(np.diag(C)); return C / np.outer(s, s)
def back(sn, sf):
    f = lambda x: [corr(W(2, .5, -.75) @ R(*x) @ W(2, .5, -.75).T)[0, 1] - sn,
                   corr(W(2, .5, -.75) @ R(*x) @ W(2, .5, -.75).T)[0, 2] - sf]
    return fsolve(f, [.9, .8])
y1, y2 = back(.848, .043), back(.904, -.135)
print("standing r year1 near %.3f far %.3f; year2 near %.3f far %.3f" % (*y1, *y2))
a, c = .24 / .81, .05 / .81
Wv = W(1 + a - c, c, -a / 2)
for share in (.22, .30, .40):
    A1 = Wv @ R(*y1) @ Wv.T; va = A1[0, 0]; s2 = va * (1 - share) / share
    phi = (.25 / .85 * (va + s2) - A1[0, 2]) / s2
    out = []
    for yy in (y1, y2):
        A = Wv @ R(*yy) @ Wv.T
        C = A + s2 * (phi * np.ones((4, 4)) + (1 - phi) * np.eye(4))
        out.append(corr(C)[0, 2])
    print(f"share {share}: phi {phi:.2f}; latent r_MV y1 {out[0]:.3f} y2 {out[1]:.3f}; DV2 observed {.85*(out[1]-out[0]):+.3f}")
