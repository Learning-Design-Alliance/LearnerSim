"""Offline goal-arm algebra on the captured null (first order: goals do not feed back on behaviour, as in
the draft's A3-A4). An extra state S on MAP, PAP, PAV follows the model's weekly rule (decay, then the
identity-weighted pull toward the perceived emphasis, replacing the base pull at GOAL_CLIMATE = .05).
Drift arm: weekly N(0, s) on S, pull to the true climate. Unit arm: emphasis climate + s*eps (class, per
45-day unit) + .5*u (learner, per unit). Reports TL4, TL5 and G1 over a grid."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
from pathlib import Path
import numpy as np
z = np.load(Path(__file__).with_name("cap.npz"))
G, ID, days, post, cls, clim = z["G"], z["ID"], z["days"], z["post"], z["cls"], z["climate"]
n = len(post); D = 0.10
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
f_all = 2 / (1 + np.exp(-2 * ID)) - 0.5
print("pull factor f: min %.2f, share f < 0: %.3f" % (f_all.min(), (f_all < 0).mean()))
for X in (0.10, 0.20, 0.30, 0.40):
    print(f"  X={X:.2f}: share of learner-weeks with 1 - d - X f > 1 (state grows): {((1 - D - X * f_all) > 1).mean():.3f};"
          f" > .95: {((1 - D - X * f_all) > 0.95).mean():.3f}")
y2 = np.flatnonzero(days >= 180); i200 = y2[np.argmin(abs(days[y2] - 200))]; iend = y2[-1]
emap = {0: 0, 1: 1, 2: 1}  # MAP <- mastery, PAP/PAV <- performance

def run(arm, s, X, sp=0.5, seed=1):
    rng = np.random.default_rng(seed)
    S = np.zeros((n, 3)); out = {}
    unit_prev = -1
    for t in range(len(days)):
        f = f_all[t][:, None]
        u = days[t] // 45
        if arm == "unit" and u != unit_prev:
            eps = rng.standard_normal((cls.max() + 1, 2)); ui = rng.standard_normal((n, 2)); unit_prev = u
            true_e = clim + s * eps
            perc = true_e[cls] + sp * ui
        if arm == "drift":
            perc = clim[cls]; true_e = clim
        p = perc[:, [emap[j] for j in range(3)]]
        g = G[t][:, :3]
        S *= 1 - D
        tot = g + S
        S += X * f * (p - tot) - 0.05 * f * (clim[cls][:, [0, 1, 1]] - tot)
        if arm == "drift":
            S += s * rng.standard_normal((n, 3))
        if t == i200: out["g200"] = g + S
        if t == iend: out.update(gend=g + S, perc=perc, true=true_e[cls])
    tl4 = np.mean([c(out["g200"][:, j], out["gend"][:, j]) for j in range(3)])
    tl5 = c(out["perc"][:, 0], out["gend"][:, 0])
    tl5_clim = c(clim[cls][:, 0], out["gend"][:, 0])
    g1m, g1v = c(out["gend"][:, 0], post), c(out["gend"][:, 2], post)
    return tl4, tl5, tl5_clim, g1m, g1v, np.abs(out["gend"]).max()

g_end = G[iend]
print(f"\nnull year 2: TL4 {np.mean([c(G[i200][:, j], g_end[:, j]) for j in range(3)]):.3f}; TL5 {c(clim[cls][:, 0], g_end[:, 0]):+.3f};"
      f" G1 map {c(g_end[:, 0], post):+.3f} pav {c(g_end[:, 2], post):+.3f}")
print("\narm    s     X    | TL4   TL5(perc) TL5(clim) | G1map  G1pav | at PALS: map  pav | max|goal|")
for arm, ss in (("drift", (0.2, 0.3, 0.4, 0.5)), ("unit", (0.5, 1.0, 1.5))):
    for s in ss:
        for X in (0.05, 0.10, 0.15, 0.20, 0.30, 0.40):
            tl4, tl5, tl5c, gm, gv, mx = run(arm, s, X)
            flag = " <- TL4 & TL5 in" if (0.62 <= tl4 <= 0.68 and 0.35 <= tl5 <= 0.55) else ""
            print(f"{arm:6s} {s:.2f} {X:.2f} | {tl4:.3f} {tl5:+.3f}    {tl5c:+.3f}    | {gm:+.3f} {gv:+.3f} |"
                  f" {gm * np.sqrt(.85):+.3f} {gv * np.sqrt(.74):+.3f} | {mx:6.1f}{flag}")
