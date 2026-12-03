"""The help, explanation, engagement, value-lag, stopping and support readouts (D0043): each against a closed form or
constructed data, and the log's new `ask` column on a built world.

    python3 checks/test_readouts.py

One test builds a world (N 200, 180 days, about a minute); the rest use constructed data. Prints pass or fail per test
and the constructed data's quantities only: no statistic of a built world is printed. The fast tier checks the other
half, that no existing statistic moved (IDENTITY), and the reference gains only these keys.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def built_world():
    w = W.build(0)
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    return w


def _ortho(n, k, seed):
    """k centred, orthonormal columns of length n: correlations built from them are exact."""
    x = np.random.default_rng(seed).standard_normal((n, k))
    q, _ = np.linalg.qr(x - x.mean(0))
    return q.T


def _quiet(f, *a):
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return f(*a)


def test_ex_gap_map():
    """Constructed events: 300 mastery-oriented helpers, 240 explain (.80); 200 others, 50 explain (.25): gap .55,
    share 290/500. r_expl_pap against np.corrcoef on the z-scored goal. Empty record: NaN, n 0."""
    rng = np.random.default_rng(21)
    gm = np.r_[rng.uniform(0.01, 2, 300), rng.uniform(-2, 0, 200)]
    ex = np.r_[np.arange(300) < 240, np.arange(200) < 50].astype(float)
    gp = rng.normal(0, 1, 500) + ex
    mu, sd = np.full(500, 0.3), np.full(500, 1.2)
    rows = [np.column_stack([ex, gm, gp, mu, sd])[:250], np.column_stack([ex, gm, gp, mu, sd])[250:]]
    r = P.ex_gap_map(rows)
    want_r = np.corrcoef(ex, (gp - 0.3) / (1.2 + 1e-9))[0, 1]
    check("EX_gap_map .55, share .58, n 500", abs(r["EX_gap_map"] - 0.55) < 1e-12 and abs(r["EX_explain_share"] - 0.58)
          < 1e-12 and r["EX_n_elig"] == 500, f"{r['EX_gap_map']:.3f} {r['EX_explain_share']:.3f} {r['EX_n_elig']:.0f}")
    check("EX_r_expl_pap = r(explains, z(g_PAP))", abs(r["EX_r_expl_pap"] - want_r) < 1e-12, f"{r['EX_r_expl_pap']:.3f}")
    check("EX: the base gate (explains = g_MAP > 0) gives gap 1",
          P.ex_gap_map([np.column_stack([(gm > 0).astype(float), gm, gp, mu, sd])])["EX_gap_map"] == 1.0)
    e = P.ex_gap_map(None)
    check("EX NaN on no event", np.isnan(e["EX_gap_map"]) and np.isnan(e["EX_r_expl_pap"]) and e["EX_n_elig"] == 0
          and np.isnan(P.ex_gap_map([])["EX_explain_share"]))


def test_h_ask_route(w):
    """Constructed log: 1000 requests in taught domains, 750 to a classmate; 400 requests in an untaught domain, all to a
    classmate, must not count; with the year-2 rows' requests (all to the teacher) the share is 750 / (1000 + those).
    Year-2 maths request rates per learner set exactly; goals built from them:
    r +1 (mastery), -1 (performance-approach), and np.corrcoef's value for a random third. On a built world (N 200,
    180 days): the log carries `ask` on every row, in {0, 1, 2}. Values of the built world are not printed."""
    rng = np.random.default_rng(22)
    nl = 50
    rows = []  # (learner, day, domain, ask)
    for i in range(1000):
        rows.append((i % nl, 10, W.TAUGHT[i % 4], 2 if i < 750 else 1))
    rows += [(i % nl, 10, W.TYPING, 2) for i in range(400)]
    k = rng.integers(0, 10, nl)  # learner i: k_i requests among 20 year-2 maths attempts
    for i in range(nl):
        rows += [(i, W.SUMMER_AT + 1, W.MATHS, 1 if j < k[i] else 0) for j in range(20)]
    a = np.array(rows)
    lg = {"learner": a[:, 0], "day": a[:, 1], "domain": a[:, 2], "ask": a[:, 3]}
    rate = k / 20
    g = np.zeros((nl, 4))
    g[:, W.MAP], g[:, W.PAP], g[:, W.PAV] = 2 * rate + 1, -rate, rng.normal(0, 1, nl)
    r = P.h_ask_route(lg, g)
    check("H_peer_share 750 / (1000 + year-2 requests) (untaught domain left out)",
          abs(r["H_peer_share"] - 750 / (1000 + k.sum())) < 1e-12, f"{r['H_peer_share']:.4f}")
    check("H_r_ask_map +1, _pap -1, _pav = np.corrcoef", abs(r["H_r_ask_map"] - 1) < 1e-12 and abs(r["H_r_ask_pap"] + 1)
          < 1e-12 and abs(r["H_r_ask_pav"] - np.corrcoef(rate, g[:, W.PAV])[0, 1]) < 1e-12,
          f"{r['H_r_ask_map']:.3f} {r['H_r_ask_pap']:.3f} {r['H_r_ask_pav']:.3f}")
    e = P.h_ask_route({k_: np.array([], int) for k_ in ("learner", "day", "domain", "ask")}, np.zeros((0, 4)))
    check("H NaN on an empty log", all(np.isnan(v) for v in e.values()))
    lw = W.logs(w)
    ok = len(lw["ask"]) == len(lw["learner"]) and set(np.unique(lw["ask"]).tolist()) <= {0, 1, 2}
    rw = P.h_ask_route(lw, W.goals(w, np.arange(W.N_LEARNERS), W.MATHS))
    check("built world: `ask` logged on every row, in {0, 1, 2}; H_peer_share in [0, 1] (values not printed)",
          ok and 0 <= rw["H_peer_share"] <= 1 and (lw["ask"] == 2).any() and (lw["ask"] == 1).any())


def test_ae_week_stats():
    """Constructed weeks (n 40,000, 4 kept): ae = .3 z(ts) + .5 bel + .4 gm + noise of variance .5, the drivers
    independent standard normals, so r(ae, ts) .3, r(ae, bel) .5, r(ae, gm) .4, the partial slope on ts .3, and r 0
    with gp, val, be (tolerance .015, about 4 SE). Two leading weeks with ae = gm exactly must be skipped. Empty: NaN."""
    rng = np.random.default_rng(23)
    n = 40_000
    rec = []
    for wk in range(6):
        x = {f: rng.standard_normal(n) for f in ("gm", "gp", "val", "be", "ts", "bel")}
        x["ae"] = x["gm"].copy() if wk < P.AE_SKIP else (0.3 * x["ts"] + 0.5 * x["bel"] + 0.4 * x["gm"]
                                                          + np.sqrt(0.5) * rng.standard_normal(n))
        rec.append(x)
    r = P.ae_week_stats(rec)
    want = {"AE_r_tsup": 0.3, "AE_r_bel": 0.5, "AE_r_map": 0.4, "AE_partial_tsup": 0.3, "AE_r_pap": 0.0, "AE_r_val": 0.0,
            "AE_r_beta": 0.0}
    check("AE r's and partial slope recover the construction (first AE_SKIP weeks skipped)",
          all(abs(r[k] - v) < 0.015 for k, v in want.items()), " ".join(f"{k} {r[k]:.3f}" for k in want))
    e = P.ae_week_stats(rec[:P.AE_SKIP])
    check("AE NaN with no week left", all(np.isnan(v) for v in e.values()) and len(e) == 7)


def test_v8_lag():
    """Exact correlations from orthonormal vectors: pre = e1, post = .6 e1 + .8 e2, value_y2 = .5 e1 + .866 e3,
    value_end = .45 e1 + .3 e2 + .841 e4: r1 .45, r0 .5, r(value_end, post) .51, so Q .9 and Q_end .45/.51. A value_y2
    orthogonal to pre (r0 = 0): NaN. Empty: NaN."""
    e1, e2, e3, e4 = _ortho(1000, 4, 24)
    v8 = {"value_y2": 0.5 * e1 + np.sqrt(0.75) * e3, "value_end": 0.45 * e1 + 0.3 * e2 + np.sqrt(1 - 0.2025 - 0.09) * e4}
    r = P.v8_lag_ratios(v8, e1, 0.6 * e1 + 0.8 * e2)
    check("V8_lag_Q .9, V8_lag_Q_end .45/.51", abs(r["V8_lag_Q"] - 0.9) < 1e-9 and abs(r["V8_lag_Q_end"] - 0.45 / 0.51)
          < 1e-9, f"{r['V8_lag_Q']:.4f} {r['V8_lag_Q_end']:.4f}")
    check("V8_lag_Q NaN when r0 is 0", np.isnan(P.v8_lag_ratios({**v8, "value_y2": e3}, e1, e2)["V8_lag_Q"]))
    z = np.array([])
    e = _quiet(P.v8_lag_ratios, {"value_y2": z, "value_end": z}, z, z)
    check("V8_lag NaN on empty input", np.isnan(e["V8_lag_Q"]) and np.isnan(e["V8_lag_Q_end"]))


def test_ps_stop():
    """Constructed log. 1000 calibration learners take each item once: easy items .95 right, hard .10, neutral .50 (their
    strata hold no stop on one side and add nothing to the Mantel-Haenszel sums). 20 test learners, each: 6 sittings
    [easy wrong] (stop), 4 [easy wrong, neutral right], 2 [hard wrong], 8 [hard wrong, neutral right] (run 1, OR 6 per
    learner); 3 [neutral wrong, easy wrong] (stop at run 2) and 3 [neutral wrong, hard wrong, neutral right] (run 2).
    MH: (20 x 48/20 + 20 x 9/6) / (20 x 8/20) = 9.75. Pooled stop shares, the calibration learners' 1,000
    easy and 18,000 hard errors (none a stop) included: easy 180/1260, hard 40/18260. Rows in an untaught domain or
    after the school year, which would change the answer, must be left out. Empty: NaN."""
    rows = []  # learner, day, domain, item, correct, order
    EZ, HD, NT = list(range(0, 20)), list(range(20, 40)), list(range(40, 60))
    for c in range(1000):
        L = 1000 + c
        for it in EZ:
            rows.append((L, 0, W.MATHS, it, (c % 20) != 0))  # 95% right
        for it in HD:
            rows.append((L, 0, W.MATHS, it, (c % 10) == 0))  # 10% right
        for it in NT:
            rows.append((L, 0, W.MATHS, it, (c % 2) == 0))
        rows.append((L, 0, W.MATHS, NT[0], True))  # the sitting ends on a right answer
    for L in range(20):
        day = 1
        seq = ([[("e", 0)]] * 6 + [[("e", 0), ("n", 1)]] * 4 + [[("h", 0)]] * 2 + [[("h", 0), ("n", 1)]] * 8
               + [[("n", 0), ("e", 0)]] * 3 + [[("n", 0), ("h", 0), ("n", 1)]] * 3)
        for s in seq:
            for j, (kind, ok) in enumerate(s):
                it = {"e": EZ, "h": HD, "n": NT}[kind][(day + j) % 20]
                rows.append((L, day, W.MATHS, it, bool(ok)))
            day += 1
        rows.append((L, day, W.TYPING, EZ[0], False))  # untaught domain: an easy-item stop, to be ignored
        rows.append((L, W.SCHOOL_DAYS + 1, W.MATHS, HD[0], False))  # after the year: a hard-item stop, to be ignored
    a = np.array(rows, dtype=np.int64)
    lg = {"learner": a[:, 0], "day": a[:, 1], "domain": a[:, 2], "item": a[:, 3], "correct": a[:, 4].astype(bool)}
    r = P.ps_stop_easy_hard(lg)
    check("PS_stop_or_easy_hard 9.75 (Mantel-Haenszel over learner x run)", abs(r["PS_stop_or_easy_hard"] - 9.75) < 1e-9,
          f"{r['PS_stop_or_easy_hard']:.4f}")
    check("PS_stop_easy 180/1260, PS_stop_hard 40/18260 (pooled, the calibration errors included)",
          abs(r["PS_stop_easy"] - 180 / 1260) < 1e-12 and abs(r["PS_stop_hard"] - 40 / 18260) < 1e-12,
          f"{r['PS_stop_easy']:.4f} {r['PS_stop_hard']:.4f}")
    check("PS positivity counts: 1260 easy and 18260 hard errors; item p max in [.8, 1)",
          r["PS_n_easy_err"] == 1260 and r["PS_n_hard_err"] == 18260 and 0.8 <= r["PS_item_p_max"] < 1,
          f"{r['PS_n_easy_err']} {r['PS_n_hard_err']} {r['PS_item_p_max']:.4f}")
    cal_ez = np.isin(lg["item"], EZ) & (lg["learner"] >= 1000)
    lo = dict(lg, correct=np.where(cal_ez, lg["learner"] % 2 == 0, lg["correct"]))  # the easy items made p about .5
    q = P.ps_stop_easy_hard(lo)
    check("PS no easy item: OR and easy share NaN, PS_n_easy_err 0 (positivity fails)",
          q["PS_n_easy_err"] == 0 and np.isnan(q["PS_stop_or_easy_hard"]) and np.isnan(q["PS_stop_easy"])
          and q["PS_n_hard_err"] > 0)
    e = P.ps_stop_easy_hard({k: v[:0] for k, v in lg.items()})
    check("PS_stop NaN (counts 0) on an empty log", all(np.isnan(e[k]) for k in ("PS_stop_or_easy_hard", "PS_stop_easy",
          "PS_stop_hard", "PS_item_p_max")) and e["PS_n_easy_err"] == 0 and e["PS_n_hard_err"] == 0)


def test_v8_support():
    """Exact correlations: p_t1 = e1, p_t2 = .55 e1 + .835 e2, ae_t1 = .42 e1 + .907 e3. Empty: NaN."""
    e1, e2, e3 = _ortho(500, 3, 25)
    r = P.v8_support_stability(e1, 0.55 * e1 + np.sqrt(1 - 0.3025) * e2, 0.42 * e1 + np.sqrt(1 - 0.1764) * e3)
    check("V8_P_stab_13w .55, V8_r_P_ae_t1 .42", abs(r["V8_P_stab_13w"] - 0.55) < 1e-9 and abs(r["V8_r_P_ae_t1"] - 0.42)
          < 1e-9, f"{r['V8_P_stab_13w']:.4f} {r['V8_r_P_ae_t1']:.4f}")
    z = np.array([])
    e = _quiet(P.v8_support_stability, z, z, z)
    check("V8_P NaN on empty input", np.isnan(e["V8_P_stab_13w"]) and np.isnan(e["V8_r_P_ae_t1"]))


if __name__ == "__main__":
    test_ex_gap_map()
    test_ae_week_stats()
    test_v8_lag()
    test_ps_stop()
    test_v8_support()
    test_h_ask_route(built_world())
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} passed")
    sys.exit(1 if n_fail else 0)
