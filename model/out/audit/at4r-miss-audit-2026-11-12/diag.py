"""AT4_r miss audit diagnostic (spent seeds 0-9 only). Full model or path_quit, the lean loop of rival_attribution_rc.
Records: mindset correlations with latent and observed maths at days 0/180/360, the model's own attainment stability,
practice volume, and whether the last_attr quit_chance reads was set by the same attempt and domain."""
import sys, os, json, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[3])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, ('/dev/shm/wt-at4audit/' + layout.MODEL_REL))
os.chdir(('/dev/shm/wt-at4audit/' + layout.MODEL_REL))
import rival_attribution_rc as RC
arm, seed = sys.argv[1], int(sys.argv[2])
assert seed in range(10), "spent seeds 0-9 only"
W = RC.install(arm, N=1500)
cnt = {"quit_calls": 0, "fail_n": 0, "fresh": 0, "stale_dom": 0, "stale_old": 0, "ab_read": 0, "ab_fresh": 0}
stamp = {}
_attr, _att, _quit = W.attribute, W.attempt, W.quit_chance
tick = [0]
def attempt(w, idx, d, *a, **k):
    tick[0] += 1
    return _att(w, idx, d, *a, **k)
def attribute(w, idx, d, y, conf, p):
    if "t" not in stamp:
        stamp["t"] = np.full(W.N_LEARNERS, -1); stamp["d"] = np.full(W.N_LEARNERS, -1)
    stamp["t"][idx] = tick[0]; stamp["d"][idx] = d
    return _attr(w, idx, d, y, conf, p)
def quit_chance(w, idx, d):
    if "t" in stamp and w.day < W.SCHOOL_DAYS:
        cnt["quit_calls"] += 1; cnt["fail_n"] += len(idx)
        fresh = stamp["t"][idx] == tick[0]
        ab = w.last_attr[idx] == 1
        cnt["fresh"] += int(fresh.sum())
        cnt["stale_dom"] += int((~fresh & (stamp["d"][idx] != d) & (stamp["d"][idx] >= 0)).sum())
        cnt["stale_old"] += int((~fresh & (stamp["d"][idx] == d)).sum())
        cnt["ab_read"] += int(ab.sum()); cnt["ab_fresh"] += int((ab & fresh).sum())
    return _quit(w, idx, d)
W.attempt, W.attribute, W.quit_chance = attempt, attribute, quit_chance
corr = RC.corr
w = W.build(seed)
mc = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
lat = lambda: (w.theta / w.limit())[:, mc].mean(1).copy()
def test(stream, **kw):
    b = W.branch(w); b.rng = np.random.default_rng([seed, 9100 + stream]); return W.test_score(b, W.MATHS, **kw)
t0 = time.time()
L0, test0 = lat(), test(1, form=7101, upto=7)
attempts = np.zeros(W.N_LEARNERS)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.decay_to(w, W.calendar(day)); pre, L180 = test(2), lat()
    W.school_day(w)
post, L360 = test(3), lat()
m = w.mindset
res = {"arm": arm, "seed": seed, "seconds": round(time.time() - t0),
       "r_m_lat": [corr(m, L0), corr(m, L180), corr(m, L360)], "r_m_test": [corr(m, test0), corr(m, pre), corr(m, post)],
       "stab_test": {"0_360": corr(test0, post), "180_360": corr(pre, post), "0_180": corr(test0, pre)},
       "stab_lat": {"0_360": corr(L0, L360), "180_360": corr(L180, L360), "0_180": corr(L0, L180)},
       "sd_lat": [float(L0.std()), float(L180.std()), float(L360.std())],
       "prac_days_maths": float(w.prac_days[:, W.MATHS].mean()), "quit_days_maths": float(w.quit_days[:, W.MATHS].mean()),
       "r_m_quitrate": corr(m, w.quit_days[:, W.MATHS] / np.maximum(w.prac_days[:, W.MATHS], 1)),
       "r_m_beta": corr(m, w.beta[:, W.MATHS]), "r_beta_post": corr(w.beta[:, W.MATHS], post),
       "quit_reads": cnt}
out = f"/dev/shm/at4audit/diag-{arm}-{seed}.json"
open(out, "w").write(json.dumps(res, indent=1) + "\n"); print(json.dumps(res))
