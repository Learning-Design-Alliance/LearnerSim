# size the shift-gated match threshold k from data that are not v8f (exploration; no counted statistic).
# (1) Null by construction: an arm identical in expectation to the candidate. The gate divides the mean paired
#     difference over 5 seeds by max(base SD, SD of the paired differences), so under the null x <= t_4 / sqrt(5) per
#     edge; simulated with 1-4 gated statistics per pattern and one or two finite edges.
# (2) Empirical, non-v8f: the base (tag "base", spent seeds 0-4) as candidate and each history-parameter arm (hmc-*,
#     multipliers on base constants from the HM study) as the arm; every pattern whose harm verdict differs gives the
#     gate's x. These arms are real constant changes, so x here is an upper bound on a noise-only distribution.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
rng = np.random.default_rng(48)
for SB in (0.0, 0.8):
  print(f"(1) null by construction, base SD = {SB} x sigma: P(gate counts) per differing pattern")
  for nst in (1, 2, 4):
    for ne in (1, 2):
        x = []
        for _ in range(20000):
            best = -np.inf
            for _s in range(nst):
                d = rng.standard_normal(5)            # paired differences, sigma 1
                sb = rng.standard_normal(5).std(ddof=1) * SB    # base between-seed SD; SB 0: the floor decides (worst case)
                sd = max(sb, d.std(ddof=1))
                best = max(best, *[sg * d.mean() / sd for sg in (1, -1)[:ne]])
            x.append(best)
        x = np.array(x)
        print(f"  stats {nst}, edges {ne}: " + ", ".join(f"k {k}: {np.mean(x > k):.3f}" for k in (1.0, 1.5, 2.0, 2.5)))
print("\n(2) empirical, base vs hmc arms (spent seeds 0-4)")
seeds = [0, 1, 2, 3, 4]
base = S.load("base", seeds)
pids = [p for p in sorted(base[0][1]) if S.live(p)]
hb = S.harmed_of(S.judge(base, base, pids, seeds))
xs = []
for tag in sorted(t for t in os.listdir(os.path.join(os.path.dirname(S.__file__), "out")) if t.startswith("patterns-v7k-ee-hmc-") and t.endswith("seed0.json")):
    a = tag[len("patterns-v7k-ee-"):-len("-seed0.json")]
    arm = S.load(a, seeds)
    ha = S.harmed_of(S.judge(base, arm, pids, seeds))
    _, g = S.match_shift_gated(base, base, arm, set(hb), set(ha), seeds, 2.0)
    for r in g:
        print(f"  {a:14} {r['pattern']:6} {r['stat']}  x {r['shift_sd']}")
        if r["shift_sd"] is not None:
            xs.append(r["shift_sd"])
xs = np.array(xs)
if len(xs):
    print("  x over differing patterns: n %d, median %.2f, share > 1.5: %.2f, > 2: %.2f, > 2.5: %.2f, > 3: %.2f"
          % (len(xs), np.median(xs), np.mean(xs > 1.5), np.mean(xs > 2), np.mean(xs > 2.5), np.mean(xs > 3)))
