"""The corrected and new statistic keys (D0042): each computes what its source measured, on constructed data or a
closed form, and the keys behind a switch are absent when it is off.

    python3 checks/test_statistic_fix_keys.py

N 200 for the tests that build a world (about a minute); the rest use constructed logs. Prints pass or fail per test
and the constructed data's quantities only: no statistic of a built world is printed. The fast tier checks the other
half, that no existing statistic moved (IDENTITY), and the reference gains only these keys.
"""
import os
import sys
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def theta_of(logit):
    return 0.6 * np.exp(logit / 1.6)  # inverse of world.ability above its 1e-3 floor


def test_su_ratio():
    rng = np.random.default_rng(1)
    n, s0, sg = 200_000, 1.0, 0.5
    # four taught components: a common level and a common gain on the logit scale, plus small component noise
    l0 = rng.normal(0, s0, n)[:, None] + rng.normal(0, 0.05, (n, 4))
    g = 0.8 + rng.normal(0, sg, n)[:, None]
    l1 = l0 + g
    untaught = np.full((n, 4), 0.12)  # components 4-7 sit near START_SCALE and do not move
    th0, th1 = np.c_[theta_of(l0), untaught], np.c_[theta_of(l1), untaught]
    check("su_level inverts world.ability", np.allclose(P.su_level(th0, P.SU_TAUGHT), l0.mean(1)))
    want = sg / np.hypot(s0, sg)
    got = P.su_ratio(P.su_level(th0, P.SU_TAUGHT), P.su_level(th1, P.SU_TAUGHT))
    check("SU logit ratio = SD(gain)/SD(spring level), closed form", abs(got - want) < 0.005, f"got {got:.4f} want {want:.4f}")
    raw_all = (th1.mean(1) - th0.mean(1)).std(ddof=1) / th1.mean(1).std(ddof=1)
    raw_taught = (th1[:, :4].mean(1) - th0[:, :4].mean(1)).std(ddof=1) / th1[:, :4].mean(1).std(ddof=1)
    check("raw theta ratio is not the logit ratio (scale)", abs(raw_taught - want) > 0.05, f"raw taught {raw_taught:.3f}")
    check("untaught columns do not move the taught-logit key",
          abs(P.su_ratio(P.su_level(th0[:, :4]), P.su_level(th1[:, :4])) - got) < 1e-12)
    check("SU_TAUGHT is components 0-3 (taught before day 180)", P.SU_TAUGHT == (0, 1, 2, 3))
    print(f"      raw all-8 version on the same data {raw_all:.3f}; raw taught {raw_taught:.3f}; logit taught {got:.3f}")


def test_su4_sign():
    rng = np.random.default_rng(2)
    n = 100_000
    h = rng.standard_normal(n)
    for rho in (0.14, -0.06):
        ds = rho * h + np.sqrt(1 - rho ** 2) * rng.standard_normal(n)  # summer change on the logit scale
        lb = rng.normal(0, 1, (n, 4))
        th_b, th_a = theta_of(lb), theta_of(lb + ds[:, None])
        tq = list(range(W.SUMMER_AT // W.DAYS_PER_COMP))
        r = P.corr(W.ability(th_a[:, tq]).mean(1) - W.ability(th_b[:, tq]).mean(1), h)
        check(f"SU4 signed r recovers rho {rho:+.2f} (r^2 cannot tell the sign)", abs(r - rho) < 0.01 and np.sign(r) == np.sign(rho),
              f"r {r:+.4f}, r^2 {r * r:.4f}")


def test_taught_upto():
    check("taught_upto(180) = 3 (component 4's first lesson is on day 180)", P.taught_upto(180) == 3)
    check("taught_upto(181) = 4", P.taught_upto(181) == 4)
    check("taught_upto(45) = 0, (46) = 1, (0) = 0", (P.taught_upto(45), P.taught_upto(46), P.taught_upto(0)) == (0, 1, 0))
    w = W.build(0)
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    assert w.day == W.SUMMER_AT
    _, k_def = W.test_score(P._own_stream(w, 0, 0), W.MATHS, form=1301, raw=True)
    _, k_fix = W.test_score(P._own_stream(w, 0, 0), W.MATHS, form=1301, upto=P.taught_upto(w.day), raw=True)
    q_def, q_fix = np.unique(k_def % W.PER_DOMAIN), np.unique(k_fix % W.PER_DOMAIN)
    check("day 180: default pool includes component 4, the fixed pool does not",
          4 in q_def and q_fix.max() <= 3, f"default positions {q_def.tolist()}, fixed {q_fix.tolist()}")
    return w


def test_m4():
    n = W.N_LEARNERS
    cls = np.repeat(np.arange(n // 25), 25)
    friends = [np.array([-1]) for _ in range(n)]
    # class 0: learner 1 helps learner 0 ten times (a nomination under M4_C = 7); learner 3 helps learner 2 once
    ev = np.array([[1, 0]] * 10 + [[3, 2]])
    w = types.SimpleNamespace(help_edges=[ev], cls=cls, friends=friends)
    out = P.m4_nominations(w)
    n_cls = n // 25
    want = (23 / 25 + (n_cls - 1) * 1.0) / n_cls  # class 0: 0 and 1 tied; 2 and 3 are not (one event is no nomination)
    check("M4N_isolates counts a one-event tie as no nomination", abs(out["M4N_isolates"] - want) < 1e-12,
          f"got {out['M4N_isolates']:.4f} want {want:.4f}")
    iso = P.m4_help_network(types.SimpleNamespace(help_edges=[ev], cls=cls, theta=np.zeros((n, W.K))))["M4_isolates"]
    want_ev = (21 / 25 + (n_cls - 1)) / n_cls
    check("M4_isolates (event grain) counts both pairs as tied (the mismatch)", abs(iso - want_ev) < 1e-12)
    none = P.m4_nominations(types.SimpleNamespace(help_edges=[np.empty((0, 2), int)], cls=cls, friends=friends))
    check("no peer help: M4N_isolates 1.0 and M4_peer_help 0 (definitional row flagged)",
          none["M4N_isolates"] == 1.0 and none["M4_peer_help"] == 0 and out["M4_peer_help"] == 1)


def test_sm(w):
    old = W.STAMINA
    res = {}
    for st in (0.0, 0.3):
        W.STAMINA = st
        res[st] = [P.stamina_stats(P._own_stream(w, s, 7))["SM_slope"] for s in range(8)]
    W.STAMINA = old
    z0 = np.mean(res[0.0]) / (np.std(res[0.0], ddof=1) / np.sqrt(8))
    check("SM_slope centred on 0 at STAMINA 0 (|t| < 3 over 8 sittings; values not printed)", abs(z0) < 3)
    check("SM_slope < 0 in every sitting at STAMINA 0.3", all(v < 0 for v in res[0.3]))


def z3_lg(n, rng, hint_effect):
    """Year-2 maths attempts: correctness from ability, hint and bottom-out requests independent of ability; the test is
    ability plus hint_effect x the standardised hint rate plus noise."""
    att = 30
    learner = np.repeat(np.arange(n), att)
    ab = rng.standard_normal(n)
    help_ = np.where(rng.random(n * att) < 0.27, 1, 0)
    help_ = np.where((help_ == 1) & (rng.random(n * att) < 0.3), 2, help_)
    correct = rng.random(n * att) < 1 / (1 + np.exp(-ab[learner]))
    hint_rate = np.bincount(learner, weights=help_ > 0, minlength=n) / att
    post = ab + hint_effect * (hint_rate - hint_rate.mean()) / hint_rate.std() + rng.standard_normal(n)
    lg = {"domain": np.full(n * att, W.MATHS), "comp": np.zeros(n * att, int), "day": np.full(n * att, W.SUMMER_AT),
          "learner": learner, "correct": correct, "help": help_}
    return lg, post


def z3_X(lg, n):
    i = lg["learner"]
    nn = np.bincount(i, minlength=n)
    return np.column_stack([np.ones(n), np.bincount(i, weights=lg["correct"] & (lg["help"] == 0), minlength=n) / nn,
                            np.bincount(i, weights=lg["help"] > 0, minlength=n) / nn,
                            np.bincount(i, weights=lg["help"] == 2, minlength=n) / nn])


def test_z3():
    old = W.N_LEARNERS
    rng = np.random.default_rng(3)
    W.N_LEARNERS = 1500
    ins, cv = [], []
    for _ in range(40):  # added rates that carry nothing: in-sample still rises, out-of-sample does not
        u = rng.random(1500)
        post = u + rng.standard_normal(1500)
        X = np.column_stack([np.ones(1500), u, rng.random(1500), rng.random(1500)])
        fit = X @ np.linalg.lstsq(X, post, rcond=None)[0]
        ins.append(P.corr(post, fit) - P.corr(post, u))  # z3_assistance's in-sample statistic
        cv.append(P.z3_cv(post, X)["Z3_increase_cv"])
    cv = np.array(cv)
    check("null world: in-sample increase > 0 in all 40 (cannot fail)", min(ins) > 0, f"min {min(ins):.5f}")
    check("null world: Z3_increase_cv < 0 on average and in most worlds", cv.mean() < 0 and np.mean(cv < 0) > _SB.lit("checks/test_statistic_fix_keys.py@159-10"),
          f"mean {cv.mean():+.5f}, share < 0 {np.mean(cv < 0):.2f}")
    # a world with the simulator's log shape where the hint rate carries information about the test
    lg, post = z3_lg(1500, rng, 0.5)
    cvv = P.z3_cv(post, z3_X(lg, 1500))["Z3_increase_cv"]
    W.N_LEARNERS = 200_000
    lgb, postb = z3_lg(200_000, np.random.default_rng(4), 0.5)
    pop = P.z3_assistance(lgb, postb)["Z3_increase"]  # in-sample at N 200,000: optimism negligible
    W.N_LEARNERS = old
    check("informative world: Z3_increase_cv near the population increase", abs(cvv - pop) < _SB.lit("checks/test_statistic_fix_keys.py@168-11") and cvv > 0,
          f"cv {cvv:.4f}, population {pop:.4f}")


def test_m1(w):
    """The prevail keys against tallies spied on discuss_pairs (a wrapper that draws nothing)."""
    # direct identity with tallies spied on the function's calls
    calls = []
    orig = W.discuss_pairs

    def spy(b, a_, b_, item, y, c):
        na, nb = orig(b, a_, b_, item, y, c)
        calls.append((y[a_].copy(), y[b_].copy(), na.copy(), nb.copy(), b))
        return na, nb
    W.discuss_pairs = spy
    try:
        o2 = P.m1_m2_discussion(W.branch(w))
    finally:
        W.discuss_pairs = orig
    m1 = [c for c in calls if c[4] is calls[0][4]]
    ya, yb, na, nb = (np.concatenate([c[i] for c in m1]) for i in range(4))
    mixed, bw = ya != yb, ~ya & ~yb
    rw = int((ya & ~na).sum() + (yb & ~nb).sum())
    wr = int((~ya & na).sum() + (~yb & nb).sum())
    co = int((bw & na & nb).sum())
    check("M1 keys present, M1_neither_q2 in [0, 1] (values not printed)",
          all(k in o2 for k in ("M1_prevail_ratio", "M1_p0", "M1_coconstruct")) and 0 <= o2["M1_neither_q2"] <= 1)
    check("M1 identity on the spied tallies: rw = prevail_wrong, wr = prevail_right + 2 co",
          rw == o2["M1_prevail_wrong"] and wr == o2["M1_prevail_right"] + 2 * co
          and o2["M1_prevail_right"] + o2["M1_prevail_wrong"] == int(mixed.sum()))


def p10_world(n, rng, kind):
    cd = 60
    chunk_day = np.full((n, 64), -1, np.int32)
    chunk_day[:, 0] = cd
    rows = []
    for li in range(n):
        for d in range(cd - 35, cd + 11):
            if d == cd:
                continue
            if kind == "linear":
                p = 0.3 + 0.01 * (d - (cd - 35))
            elif kind == "step":
                p = 0.4 + (0.2 if d > cd else 0.0)
            else:  # variance: daily p varies with SD .15 in every window; fewer attempts per day just before cd
                p = float(np.clip(0.6 + 0.15 * rng.standard_normal(), 0.01, 0.99))
            m = 6 if (kind == "var" and cd - 10 <= d < cd) else (24 if kind == "var" else 6)
            y = rng.random(m) < p
            rows.append((np.full(m, li), np.full(m, d), y))
    lg = {"learner": np.concatenate([r[0] for r in rows]), "day": np.concatenate([r[1] for r in rows]),
          "correct": np.concatenate([r[2] for r in rows]), "hyper": None}
    lg["hyper"] = np.zeros(len(lg["day"]), int)
    return lg, types.SimpleNamespace(chunk_day=chunk_day)


def test_p10():
    old = W.N_LEARNERS
    rng = np.random.default_rng(5)
    W.N_LEARNERS = 1500
    P.HARNESS_P10FIX = 1
    lg, w = p10_world(1500, rng, "linear")
    o = P.p10_chunks(lg, w)
    check("linear growth: P10_spurt > 0 (smooth growth passes the registered key)", o["P10_spurt"] > _SB.lit("checks/test_statistic_fix_keys.py@231-5"), f"{o['P10_spurt']:.3f}")
    check(_SB.lit("checks/test_statistic_fix_keys.py@232-1"), abs(o["P10_jump"]) < _SB.lit("checks/test_statistic_fix_keys.py@232-6"), f"{o['P10_jump']:+.4f}")
    lg, w = p10_world(1500, rng, "step")
    o = P.p10_chunks(lg, w)
    check(_SB.lit("checks/test_statistic_fix_keys.py@235-2"), abs(o["P10_jump"] - _SB.lit("checks/test_statistic_fix_keys.py@235-12")) < _SB.lit("checks/test_statistic_fix_keys.py@235-7"), f"{o['P10_jump']:.4f}")
    lg, w = p10_world(1500, rng, "var")
    o = P.p10_chunks(lg, w)
    check(_SB.lit("checks/test_statistic_fix_keys.py@238-3"), o["P10_var_ratio"] > _SB.lit("checks/test_statistic_fix_keys.py@238-8"),
          f"{o['P10_var_ratio']:.3f}")
    check(_SB.lit("checks/test_statistic_fix_keys.py@240-4"), abs(o["P10_excess_var_ratio"] - 1) < _SB.lit("checks/test_statistic_fix_keys.py@240-9"), f"{o['P10_excess_var_ratio']:.3f}")
    W.N_LEARNERS = old


def test_value_r():
    """With V8F off, day-0 value is beta, so r = G^2 / (G^2 + D^2). With V8F on (the default) value is v8f_value's sum of
    parts, several of them shared across domains, so the closed form does not hold: reported, not asserted."""
    old, old_f = W.N_LEARNERS, W.V8F
    W.N_LEARNERS = 1500
    rs = {}
    for f in (0, 1):
        W.V8F = f
        rs[f] = []
        for s in range(6):
            v = W.build(s).value
            rs[f].append(P.corr(v[:, W.MATHS], v[:, W.VERBAL]))
    W.N_LEARNERS, W.V8F = old, old_f
    want = W.VALUE_SD_G ** 2 / (W.VALUE_SD_G ** 2 + W.VALUE_SD_D ** 2)
    se = (1 - want ** 2) / np.sqrt(1500) / np.sqrt(6)
    check("V8F 0: day-0 r(value maths, value verbal) = G^2 / (G^2 + D^2)", abs(np.mean(rs[0]) - want) < 3 * se,
          f"mean {np.mean(rs[0]):.4f} want {want:.4f} (3 SE {3 * se:.4f})")
    print(f"      V8F 1 (default): day-0 r {np.mean(rs[1]):.4f}: the closed form does not hold (day-0 world, not the "
          "key's day-180 value)")


def test_ps4(w):
    out = P.ps4_helpless(W.branch(w))
    s = out["PS4_share_deteriorated"] + out["PS4_share_same"] + out["PS4_share_improved"]
    check("PS4 shares sum to 1 (values not printed)", abs(s - 1) < 1e-12)


def test_h1_engaged(w):
    """H1_*_eng on a constructed year-2 maths log: every learner makes 10 engaged errors, 3 of them with
    help, and 20 engaged correct answers; the bottom third adds 10 gamed attempts (wrong by rule, guess-flagged, a help
    click each, behav 1). The coded H1_bottom counts the gamed attempts as errors (3/20); the engaged form does not
    (3/10); the top third, with no gaming, is .3 on both."""
    n = W.N_LEARNERS
    pre = np.arange(n, dtype=float)
    lo = np.quantile(pre, 1 / 3)
    rows = []
    for j in range(n):
        for a in range(30):
            rows.append((j, a < 10, a < 3, 0))  # (learner, wrong, help, behav)
        if pre[j] <= lo:
            rows += [(j, True, True, 1)] * 10
    L = np.array([r[0] for r in rows]); wrong = np.array([r[1] for r in rows]); hp = np.array([r[2] for r in rows])
    beh = np.array([r[3] for r in rows], np.int8)
    lg = {"learner": L, "domain": np.full(len(L), W.MATHS), "day": W.SUMMER_AT + 1 + (np.arange(len(L)) % 2),
          "behav": beh, "help": np.where(beh == 1, 2, hp.astype(int)), "correct": ~wrong, "guess": beh == 1,
          "rt": np.full(len(L), 10.0, np.float32)}  # rt: read by G2_share_time
    r = P.v5b_patterns(lg, w, pre, np.random.default_rng(7).standard_normal(n))
    check("H1_bottom counts gamed attempts as errors (3/20)", abs(r["H1_bottom"] - 0.15) < 1e-12, f"{r['H1_bottom']:.3f}")
    check("H1_bottom_eng leaves them out (3/10)", abs(r["H1_bottom_eng"] - 0.30) < 1e-12, f"{r['H1_bottom_eng']:.3f}")
    check("H1_top and H1_top_eng agree with no gaming (.3)",
          abs(r["H1_top"] - 0.30) < 1e-12 and abs(r["H1_top_eng"] - 0.30) < 1e-12)


def test_g2_time():
    """A constructed year-2 maths log: 10% of attempts are gamed and rapid (rt U(2, 6) s, as world.py draws them), the rest
    take about 20 s. The attempts are laid end to end and observed as Baker et al. (2004) observed: windows open at
    uniform random instants and are coded by the behaviour in progress. G2_share_time must match the share of gaming
    windows; G2_share (a share of attempts) must not."""
    rng = np.random.default_rng(9)
    n_att = 200_000
    beh = np.where(rng.random(n_att) < 0.10, 1, 0).astype(np.int8)
    rt = np.where(beh == 1, rng.uniform(2, 6, n_att), 20 * np.exp(rng.normal(0, 0.4, n_att) - 0.08)).astype(np.float32)
    lg = {"rt": rt, "behav": beh}
    m = np.ones(n_att, bool)
    share_att = float((beh == 1).mean())  # G2_share's formula on this log
    share_time = P.g2_time_share(lg, m)["G2_share_time"]
    end = np.cumsum(rt.astype(float))
    t = rng.uniform(0, end[-1], 200_000)
    windows = float((beh[np.searchsorted(end, t, side="right")] == 1).mean())
    se = np.sqrt(windows * (1 - windows) / len(t))
    check("G2_share_time = the share of 20-s windows coded gaming (within 3 SE)", abs(share_time - windows) < 3 * se,
          f"time {share_time:.4f}, windows {windows:.4f} (3 SE {3 * se:.4f})")
    check("G2_share (attempt share) is not that share", abs(share_att - windows) > 0.05, f"attempt share {share_att:.4f}")
    check("G2_share_time NaN on an empty window", np.isnan(P.g2_time_share(lg, np.zeros(n_att, bool))["G2_share_time"]))


def test_c4g():
    """Constructed answers: third 0 has 30% guesses, third 1 10%, third 2 0%; non-MC answers (all guesses) and unplaced
    answers (third -1, all guesses) must not count; an empty third is NaN."""
    rng = np.random.default_rng(11)
    third = np.repeat([0, 1, 2], 1000)
    guess = np.concatenate([np.arange(1000) < 300, np.arange(1000) < 100, np.zeros(1000, bool)])
    rng.shuffle(guess[:1000]); rng.shuffle(guess[1000:2000])
    mc = np.ones(3000, bool)
    third = np.concatenate([third, [0] * 50, [-1] * 50]); guess = np.concatenate([guess, np.ones(100, bool)])
    mc = np.concatenate([mc, np.zeros(50, bool), np.ones(50, bool)])
    r = P.c4_guess_shares(guess, mc, third)
    check("C4G shares per third (.3, .1, 0)", abs(r["C4G_bottom"] - .3) < 1e-12 and abs(r["C4G_middle"] - .1) < 1e-12
          and r["C4G_top"] == 0.0, f"{r['C4G_bottom']:.3f} {r['C4G_middle']:.3f} {r['C4G_top']:.3f}")
    r = P.c4_guess_shares(guess[:2000], mc[:2000], third[:2000])
    check("C4G NaN for a third with no answer", np.isnan(r["C4G_top"]))


if __name__ == "__main__":
    test_su_ratio()
    test_su4_sign()
    test_m4()
    test_z3()
    test_p10()
    test_value_r()
    test_g2_time()
    test_c4g()
    w = test_taught_upto()  # a 180-day world at N 200
    test_sm(w)
    test_m1(w)
    test_ps4(w)
    test_h1_engaged(w)
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} passed")
    sys.exit(1 if n_fail else 0)
