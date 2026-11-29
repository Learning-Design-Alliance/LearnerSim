"""v7w review: back-of-envelope checks. Domains ordered M, S, V, H (M-S, V-H near)."""
import numpy as np
from scipy.optimize import fsolve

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

# 1. a, c algebra
a, c = 0.24 / 0.81, 0.05 / 0.81
print("a, c =", round(a, 4), round(c, 4), " D =", round(1 + a - c, 4))

# 2. Structural -> regression map M from the null (observed y2 ratios .548, -.448), symmetric structure
def eqs(x):
    mn, mf = x
    M = np.array([[1, mn, mf, mf], [mn, 1, mf, mf], [mf, mf, 1, mn], [mf, mf, mn, 1]])
    b = M @ W(2, .5, -.75)[0]
    return [b[1] / b[0] - .548, b[2] / b[0] + .448]
mn, mf = fsolve(eqs, [.3, 0])
M = np.array([[1, mn, mf, mf], [mn, 1, mf, mf], [mf, mf, 1, mn], [mf, mf, mn, 1]])
print("M off-diagonals: near %.3f far %.3f" % (mn, mf))
for sb in (1.0, 0.8, 0.6):
    w = np.array([sb + a - c, c, -a / 2, -a / 2])
    b = M @ w
    print("s_b=%.1f structural ratios near %.3f far %.3f -> predicted regression ratios near %.3f far %.3f"
          % (sb, c / w[0], -a / 2 / w[0], b[1] / b[0], b[2] / b[0]))
# structural weights needed so regression ratios hit +.05 / -.12
def eq2(x):
    wn, wf = x; b = M @ np.array([1, wn, wf, wf]); return [b[1] / b[0] - .05, b[2] / b[0] + .12]
print("structural near/far per own needed for regression +.05/-.12:", np.round(fsolve(eq2, [0, -.1]), 3))

# 3. DC4 under v7w. Back out standing correlations from null latent y2 SC r (near .904, far -.135)
def eq3(x):
    Cs = corr(W(2, .5, -.75) @ R(*x) @ W(2, .5, -.75).T)
    return [Cs[0, 1] - .904, Cs[0, 2] + .135]
rn, rf = fsolve(eq3, [.9, .8])
print("implied standing r: near %.3f far %.3f" % (rn, rf))
for rn_, rf_ in ((rn, rf), (.9, .8), (.85, .8), (.8, .7)):
    Wv = W(1 + a - c, c, -a / 2)
    A = Wv @ R(rn_, rf_) @ Wv.T
    va = A[0, 0]
    for share in (.22, .30, .40):  # achievement share of latent SC variance
        s2 = va * (1 - share) / share
        # choose phi so latent DV1 (M-V) = .25/.85 (observed .25)
        for target_obs in (.25,):
            tl = target_obs / .85
            phi = (tl * (va + s2) - A[0, 2]) / s2
            C = A + s2 * (phi * np.ones((4, 4)) + (1 - phi) * np.eye(4))
            Cr = corr(C)
            dc4_lat = Cr[0, 1] - np.mean([Cr[0, 2], Cr[0, 3], Cr[1, 2], Cr[1, 3]])
            print(f"  rn={rn_:.2f} rf={rf_:.2f} share={share:.2f} phi={phi:.2f} DC4 latent {dc4_lat:.3f} observed {.85*dc4_lat:.3f}")

# 4. RE4 under a permanent residual: SC_t = A_t + r, tests T_t = A_t + e_t
rng = np.random.default_rng(1); n = 400000
for rA in (.85, .95):
    for relT in (.75, .85):
        for share in (.22, .30):
            A1 = rng.standard_normal(n); A2 = rA * A1 + np.sqrt(1 - rA**2) * rng.standard_normal(n)
            e = np.sqrt((1 - relT) / relT)
            T1 = A1 + e * rng.standard_normal(n); T2 = A2 + e * rng.standard_normal(n)
            r = np.sqrt((1 - share) / share) * rng.standard_normal(n)
            S1, S2 = A1 + r, A2 + r
            def z(x): return (x - x.mean()) / x.std()
            def ob(x): return z(z(x) + np.sqrt(.15 / .85) * rng.standard_normal(n))
            for lab, s1, s2 in (("latent", z(S1), z(S2)), ("observed", ob(S1), ob(S2))):
                X = np.column_stack([np.ones(n), s1, z(T1), z(T2)])
                co = np.linalg.lstsq(X, s2, rcond=None)[0][1]
                print(f"RE4 rA={rA} relT={relT} share={share} {lab}: coef {co:.2f}  r {np.corrcoef(s1, s2)[0,1]:.2f}")
