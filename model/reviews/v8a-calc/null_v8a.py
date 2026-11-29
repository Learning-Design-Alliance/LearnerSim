"""v8a pre-checks on the null (current model, no v8a code): run the harness in-process (N = 500, seed 0;
patterns.py and world.py untouched), capture what v8a's calibrations and tests read, and compute them on the
null. Also the offline goal-state algebra (structured failure response against random drift, both calibrated
on goal stability) and the steering-quantile bracket for the pacing threshold.

Hooks read state only; tests run on branches, so the main random stream is untouched (the script checks the
captured statistics against out/patterns-v7k-ee-wt500-base-seed0.json). Its TAG=tmp-v8anull output is deleted.

    cd model && python3 reviews/v8a-calc/null_v8a.py
"""
import contextlib, io, json, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[2]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
os.environ["TAG"] = "tmp-v8anull"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import world as W

c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
cap = {"goals": {}, "tests": {}, "weeks": [], "lessons": [], "tsup": {}}
MAIN = {}
_build, _day, _wb, _les, _v5b = W.build, W.school_day, W.weekly_beliefs, W.lessons, P.v5b_patterns
Y1, Y2 = list(range(W.comp(W.MATHS, 0), W.comp(W.MATHS, 4))), list(range(W.comp(W.MATHS, 4), W.comp(W.MATHS, 8)))


def build(seed=0):
    w = _build(seed)
    MAIN.setdefault("w", w)
    return w


def tests(w, tag):
    b = W.branch(w)
    cap["tests"][tag] = {"all": W.test_score(b, W.MATHS, form=7101, upto=7),
                         "y1": W.test_score(b, W.MATHS, form=8801, comps=Y1),
                         "y2": W.test_score(b, W.MATHS, form=8802, comps=Y2)}


def school_day(w, extra=None):
    if w is MAIN.get("w"):
        if w.day in (20, 179, 200, 359):
            cap["goals"][w.day] = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy()
        if w.day in (0, 179, 180):
            tests(w, w.day)
        if w.day == 179:
            cap["tsup"][179] = w.tsup.copy()
    return _day(w, extra)


def weekly_beliefs(w):
    if w is MAIN.get("w"):
        acc = np.where(w.week_n[:, W.MATHS] > 0, w.week_correct[:, W.MATHS] / np.maximum(w.week_n[:, W.MATHS], 1), np.nan)
        z = np.full(W.N_LEARNERS, np.nan)
        for cl in np.unique(w.cls):
            m = w.cls == cl
            z[m] = (acc[m] - np.nanmean(acc[m])) / (np.nanstd(acc[m]) + 1e-6)
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
        s = (w.theta / w.limit())[:, W.comp(W.MATHS, q)]
        cap["weeks"].append((w.day, np.nan_to_num(z), s.copy(), acc))
    return _wb(w)


def lessons(w):
    main = w is MAIN.get("w") and w.day % W.DAYS_PER_COMP == 0 and w.day // W.DAYS_PER_COMP < W.PER_DOMAIN
    if main:
        k = W.comp(W.MATHS, w.day // W.DAYS_PER_COMP)
        before = w.theta[:, k].copy()
        prior = (w.theta / w.limit())[:, W.comp(W.MATHS, 0):k].mean(1) if k > W.comp(W.MATHS, 0) else None
    out = _les(w)
    if main:
        cap["lessons"].append((w.day, w.theta[:, k] - before, prior, before / w.limit()[:, k]))
    return out


def v5b(lg, w, pre, post):
    out = _v5b(lg, w, pre, post)
    cap.update(g_end=W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy(), pre=pre.copy(), post=post.copy(),
               cls=w.cls.copy(), climate=w.climate.copy())
    tests(w, 360)
    return out


W.build, W.school_day, W.weekly_beliefs, W.lessons, P.v5b_patterns = build, school_day, weekly_beliefs, lessons, v5b
sys.argv = ["patterns.py", "--seed", "0"]
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
outp = Path("out", f"patterns-{P.VERSION}-seed0.json")
stats = json.loads(outp.read_text())["stats"]
outp.unlink(missing_ok=True)
ref = json.loads(Path("out/patterns-v7k-ee-wt500-base-seed0.json").read_text())["stats"]
diff = [k for k in ref if k in stats and ref[k] != stats[k]]
print(f"harness reproduces wt500 base seed 0: {not diff} ({len(diff)} differ{': ' + ', '.join(diff[:5]) if diff else ''})")

G, names = cap["goals"], ["MAP", "PAP", "PAV", "WA"]
g_end, cls, post, pre = cap["g_end"], cap["cls"], cap["post"], cap["pre"]
print("\n[AT4] goal stability r(start, end), maths")
print("  year 1 (day 20 -> 179):", {n: round(c(G[20][:, j], G[179][:, j]), 3) for j, n in enumerate(names)})
print("  year 2 (day 200 -> end):", {n: round(c(G[200][:, j], g_end[:, j]), 3) for j, n in enumerate(names)})
print("  goal SD end:", np.round(g_end.std(0), 3))

clim = cap["climate"][cls]
print("\n[AT5] r(class climate, goal), maths (perceived = true climate in the null)")
for day, g in ((179, G[179]), ("end", g_end)):
    print(f"  {day}: MAP~mastery {c(clim[:, 0], g[:, 0]):+.3f}  PAP~perf {c(clim[:, 1], g[:, 1]):+.3f}  PAV~perf {c(clim[:, 1], g[:, 2]):+.3f}")

T = cap["tests"]
print("\n[AT9 / P8] within-year growth against start (same form), maths")
for lab, a, b, form in (("year 1, all comps", 0, 179, "all"), ("year 2, all comps", 180, 360, "all"),
                        ("year 1, its comps", 0, 179, "y1"), ("year 2, its comps", 180, 360, "y2")):
    s0, s1 = T[a][form], T[b][form]
    print(f"  {lab}: r(start, gain) {c(s0, s1 - s0):+.3f}  SD end/start {s1.std() / s0.std():.3f}  mean {s0.mean():.3f}->{s1.mean():.3f}")
r = c(pre, post); k = post.std() / pre.std()
print(f"  P8 harness: r(pre, post) {r:.3f}, r(pre, gain) {c(pre, post - pre):+.3f}, SD ratio post/pre {k:.3f}")
for rr in (0.85, 0.87, 0.89):
    ks = np.linspace(0.7, 1.6, 9001)
    rg = (rr * ks - 1) / np.sqrt(1 + ks ** 2 - 2 * rr * ks)
    ok = ks[(rg >= -0.25) & (rg <= 0.10)]
    print(f"  identity: at r(pre,post) = {rr}, P8_pre_gain in [-.25, .10] needs SD ratio {ok.min():.3f}-{ok.max():.3f}")

zc = lambda x: np.concatenate([(x[cls == q] - x[cls == q].mean()) / (x[cls == q].std() + 1e-9) for q in np.unique(cls)])
order = np.concatenate([np.flatnonzero(cls == q) for q in np.unique(cls)])
stand = np.empty(len(cls)); stand[order] = zc(T[179]["all"])
print("\n[AT14-like] year-1 end standing (class z) against year-2 goal change (day 200 -> end)")
print("  ", {n: round(c(stand, g_end[:, j] - G[200][:, j]), 3) for j, n in enumerate(names)})

tsup = cap["tsup"][179]; ach = np.empty(len(cls)); ach[order] = zc(T[179]["all"]); ts = np.empty(len(cls)); ts[order] = zc(tsup)
print(f"\n[AT7 null] within-class r(teacher support tsup, achievement) end of year 1: {c(ts, ach):+.3f}")

wk = [x for x in cap["weeks"] if x[0] >= W.SUMMER_AT]
Z = np.array([x[1] for x in wk]); F = np.maximum(0, -Z)
between = F.mean(0).var() / F.var(); lag1 = np.mean([c(Z[t], Z[t + 1]) for t in range(len(Z) - 1)])
print(f"\n[goal algebra] year-2 weekly maths standing: {len(Z)} weeks; lag-1 r(z) {lag1:.3f}; between-learner share of fail variance {between:.3f}")

# Offline goal-state recursion on the null's own weekly standing (first order: no feedback of goals on behaviour).
def extra_state(a, sd_w, rng, j):
    S = np.zeros(len(cls)); hist = []
    sign = {0: -1, 2: +1}.get(j, 0)
    for t in range(len(Z)):
        S = (1 - W.GOAL_DECAY) * S + sign * a * F[t] + sd_w * rng.standard_normal(len(cls))
        hist.append(S.copy())
    return hist
i200 = int(np.argmin([abs(x[0] - 200) for x in wk]))
rel = {0: 0.85, 1: 0.89, 2: 0.74}
print("  arm, goal: extra-state size -> r(day 200, end) | G1 true | G1 at PALS reliability")
for arm in ("drift", "failure"):
    for j in (0, 2):
        best = None
        for x in np.linspace(0, 3.0 if arm == "failure" else 0.8, 61):
            rng = np.random.default_rng(1)
            h = extra_state(x, 0.0, rng, j) if arm == "failure" else extra_state(0.0, x, rng, j)
            g0, g1 = G[200][:, j] + h[i200], g_end[:, j] + h[-1]
            rr = c(g0, g1)
            if best is None or abs(rr - 0.60) < abs(best[1] - 0.60):
                best = (x, rr, c(g1, post), c(g1, post) * np.sqrt(rel[j]))
        print(f"  {arm:8s} {names[j]}: size {best[0]:.2f} -> r {best[1]:.3f} | G1 {best[2]:+.3f} | {best[3]:+.3f}")
print(f"  null G1: MAP {c(g_end[:, 0], post):+.3f} PAV {c(g_end[:, 2], post):+.3f}; at PALS rel {c(g_end[:, 0], post) * np.sqrt(.85):+.3f} {c(g_end[:, 2], post) * np.sqrt(.74):+.3f}")

print("\n[pacing bracket] class 17.5th percentile of share of limit on the current maths component, by week in unit")
rng = np.random.default_rng(7750)
rT = np.clip(rng.normal(0.65, 0.14, size=cls.max() + 1), 0.30, 0.90)
pers = rng.standard_normal(len(cls))
rows = {}
for day, z, s, acc in cap["weeks"]:
    wk_in = (day % W.DAYS_PER_COMP) // 5
    true_q, noisy_q = [], []
    for q in np.unique(cls):
        m = cls == q; sm = s[m]; sd = sm.std() + 1e-9
        e = 0.7 * pers[m] + 0.3 * rng.standard_normal(m.sum())  # error split assumed in K18; rescaled below
        e = (e - e.mean()) / (e.std() + 1e-9)
        mh = sm.mean() + rT[q] * (sm - sm.mean()) + np.sqrt(1 - rT[q] ** 2) * sd * e
        true_q.append(np.quantile(sm, 0.175)); noisy_q.append(np.quantile(mh, 0.175))
    rows.setdefault(wk_in, []).append((np.mean(true_q), np.mean(noisy_q), np.array(noisy_q)))
for wk_in in sorted(rows):
    tq = np.mean([x[0] for x in rows[wk_in]]); nq = np.mean([x[1] for x in rows[wk_in]])
    print(f"  week {wk_in}: true {tq:.3f} noisy {nq:.3f}")
allq = np.concatenate([x[2] for wk_in in rows if wk_in >= 1 for x in rows[wk_in]])
print("  share of class-weeks (week >= 1 of a unit) whose noisy quantile is below theta:",
      {th: round(float((allq < th).mean()), 3) for th in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7)})

print("\n[lesson gain] maths lessons in the null: r(gain, prior level), r(gain, share of limit before)")
for day, g, prior, s0 in cap["lessons"]:
    pr = "" if prior is None else f"{c(g, prior):+.3f}"
    print(f"  day {day}: gain mean {g.mean():.4f} sd {g.std():.4f}; r(gain, prior) {pr}; r(gain, share before) {c(g, s0):+.3f}")
