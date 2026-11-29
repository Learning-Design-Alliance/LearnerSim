"""v7w4 review: between-seed SDs on seeds 1-4 (sandbox reruns) and the odds of each decision rule on seeds 5-8."""
import json, sys
from pathlib import Path
import numpy as np
from scipy import stats
D = Path(__file__).with_name("code") / "out"
Y1 = {"DC1_near": (-.03, .10), "DC2_far": (-.15, -.03), "DC3_near_ratio": (-.05, .15), "DC3_far_ratio": (-.25, -.05),
      "DC4_near_minus_far": (.15, .55), "DV1_r_maths_verbal": (.15, .35), "BF1_context": (-.35, -.10), "BF2_ratio": (-.70, -.25)}
RE = {"RE1": (.08, .20), "RE4_coef": (.35, .65), "RE4_r": (.55, .80)}
def vals(d):
    y1, re = d["year1"]["observed"], d["reciprocal_latent"]
    return {k: y1[k] for k in Y1} | {k: re[k] for k in RE} | {"vsd1": d["spread"]["0"]["value_sd"], "vsd2": d["spread"]["1"]["value_sd"]}
rows = [vals(json.loads((D / f"explore-selfconcept-v7w3-seed{s}.json").read_text())) for s in (1, 2, 3, 4)]
B = Y1 | RE
p_fresh_all, p_pool_all, p_known_all = 1, 1, 1
print(f"{'row':22s} {'mean':>7s} {'sd':>6s} {'margin/sd':>9s} {'P fresh':>8s} {'P pooled':>8s}  per-seed")
for k, (lo, hi) in B.items():
    x = np.array([r[k] for r in rows]); m, s = x.mean(), x.std(ddof=1)
    # predictive for the 5-8 mean, true mean unknown (flat prior): N(m, s^2/4 + s^2/4); t with 3 df
    sp = s * np.sqrt(0.5)
    t = stats.t(df=3, loc=m, scale=sp)
    pf = t.cdf(hi) - t.cdf(lo)
    pp = t.cdf(2 * hi - m) - t.cdf(2 * lo - m)       # pooled 1-8 mean in band
    tk = stats.t(df=3, loc=m, scale=s / 2)          # true mean known = m
    pk = tk.cdf(hi) - tk.cdf(lo)
    p_fresh_all *= pf; p_pool_all *= pp; p_known_all *= pk
    print(f"{k:22s} {m:+.3f} {s:.4f} {min(m-lo, hi-m)/s:9.2f} {pf:8.3f} {pp:8.3f}  {np.round(x,3)}")
print(f"P(all 11) fresh 5-8: {p_fresh_all:.3f} (if true mean = 1-4 mean: {p_known_all:.3f}); pooled 1-8: {p_pool_all:.3f}  [independence]")
for k in ("vsd1", "vsd2"):
    print(k, np.round([r[k] for r in rows], 3))
