"""v8a r2 pre-checks on the null (current model, no v8a code; N = 500, seed 0). Read-only hooks on the
in-process harness; its TAG output JSON is deleted. Computes:
- the review share of practice time in TIMSS's metric (attempts on content introduced before the current
  component, composites without the current component counted as review), by year;
- m, the expected accuracy on the current maths component (answer_short's terms, tau = 0, recognition when the
  base has it, no misconception firing), by week of unit: quantiles, share below theta, and the class P_STEER
  quantile against theta; pooled year-2 percentiles (OVERRIDE=N_LEARNERS=500,RESP_RECOG_SHORT=0: pre-step-2 scale).
No P8 statistic is computed here.

    cd model && python3 reviews/v8a-calc/r2/null_r2.py
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import contextlib, io, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[3]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
os.environ["TAG"] = "tmp-v8ar2null"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import response as RSP
import world as W

MAIN, REV, M = {}, {0: [0, 0], 1: [0, 0]}, []
_build, _choose, _wb = W.build, W.choose, W.weekly_beliefs


def expected_correct(w, idx, k):
    """Mean over the component's practice items of answer_short's chance, tau = 0, no misconception firing."""
    items = w.practice_items[k, :w.practice_n[k]]
    L = w.limit()
    th = w.theta[idx, k][:, None]
    eta = W.ability(th) - w.delta_item[items][None, :] + w.idio[np.ix_(idx, items)]
    q = W.respond(W.logistic_resp(eta), W.known(th / L[idx, k][:, None]))
    if getattr(W, "RESP_RECOG_SHORT", 0):  # recognition on multiple choice, as answer_short (response model step 2)
        return RSP.observed(q, w.item_mc[items][None, :], W.FAM_REC, w.fam[idx, k][:, None], 1 - w.lure[items][None, :]).mean(1)
    return RSP.observed(q, w.item_mc[items][None, :]).mean(1)


def build(seed=0):
    w = _build(seed); MAIN.setdefault("w", w); return w


def choose(w, idx, d, *a, **k):
    ks, ec = _choose(w, idx, d, *a, **k)
    if w is MAIN.get("w") and d == W.MATHS:
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP); kc = W.comp(d, q)
        old = (ks >= 0) & (ks < kc)
        comp_old = np.array([kc not in w.hyper[e][1] for e in ec[ks < 0]], bool)
        y = int(w.day >= W.SUMMER_AT)
        REV[y][0] += int(old.sum() + comp_old.sum()); REV[y][1] += len(idx)
    return ks, ec


def weekly_beliefs(w):
    if w is MAIN.get("w"):
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
        M.append((w.day, w.day - q * W.DAYS_PER_COMP, expected_correct(w, np.arange(W.N_LEARNERS), W.comp(W.MATHS, q)), w.cls.copy()))
    return _wb(w)


W.build, W.choose, W.weekly_beliefs = build, choose, weekly_beliefs
sys.argv = ["patterns.py", "--seed", "0"]
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
outp = Path("out", f"patterns-{P.VERSION}-seed0.json")
stats = json.loads(outp.read_text())["stats"]; outp.unlink(missing_ok=True)
refp = next(p for p in ("out/patterns-v7k-ee-wt500-base-seed0.json", "out/patterns-v7k-ee-wt500-step2-seed0.json") if Path(p).exists())
ref = json.loads(Path(refp).read_text())["stats"]
diff = [k for k in ref if k in stats and ref[k] != stats[k]]
print(f"recognition in m: {getattr(W, 'RESP_RECOG_SHORT', 0)}; reproduces {refp}: {not diff} {diff[:5]}")
y2 = np.concatenate([m for d, t, m, c in M if d >= 180 and t >= 5])
print("year-2 m (weeks >= 2 of a unit): percentiles 10/20/35", np.round(np.quantile(y2, [.1, .2, .35]), 3), "share below .30", round(float(np.mean(y2 < .30)), 3))
for y in (0, 1):
    print(f"year {y + 1}: review share of maths practice attempts (TIMSS metric) {REV[y][0] / REV[y][1]:.3f}")
print("\nm = expected accuracy on the current maths component, by week of unit (pooled over units, year 2 | year 1)")
for yr, lo, hi in (("y2", 180, 360), ("y1", 0, 180)):
    for wk in range(9):
        rows = [m for d, t, m, c in M if lo <= d < hi and wk * 5 <= t < wk * 5 + 5]
        if not rows:
            continue
        x = np.concatenate(rows)
        cls = M[0][3]
        steer = np.array([[np.quantile(m[cls == c], 0.175) for c in np.unique(cls)] for d, t, m, _ in M if lo <= d < hi and wk * 5 <= t < wk * 5 + 5]).ravel()
        print(f"  {yr} week {wk}: m q10/50/90 {np.quantile(x, .1):.2f}/{np.median(x):.2f}/{np.quantile(x, .9):.2f}"
              f" | share m < .6/.7/.8/.9: {np.mean(x < .6):.2f}/{np.mean(x < .7):.2f}/{np.mean(x < .8):.2f}/{np.mean(x < .9):.2f}"
              f" | class 17.5th pct median {np.median(steer):.2f}, share of classes >= .7/.8: {np.mean(steer >= .7):.2f}/{np.mean(steer >= .8):.2f}")
