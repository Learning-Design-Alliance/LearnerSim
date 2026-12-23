"""kp_before with a component that has no trap item (issue #373), and z3_assistance with learners who made no year-2
maths attempt: both crashed the whole run; both now skip what is missing and leave every other value bitwise unchanged.
kp_end at TEACHER_KNOWS 0 or 1, where one of its two teacher groups is empty (issue #429), and fit_logistic where every
fitted probability saturates, which made its Hessian singular (issue #430, the P7 level gain's cv_logloss): both
crashed the run; now the empty group's density is NaN and the saturated fit takes a least-squares Newton step.

Each fix is compared with the function as it stood before it (copied below): bitwise equal where nothing is missing,
equal to the old function on the remaining domains or learners where something is, NaN where nothing remains. The
z3 legs use constructed logs; the kp_before legs build a small world (200 learners, 180 days, about a minute). No
statistic is printed, only pass or fail.
    python3 checks/test_crash_fixes.py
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


def check(name, ok):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def kp_before_old(w):
    W.new_sitting(w)
    b = W.branch(w)
    every = np.arange(W.N_LEARNERS)
    naive = []
    for d in W.TAUGHT:
        k = W.comp(d, 5)
        diag, _ = P.density(P.kinds_on(b, every, k, P.trap_items(b, k)[:5], P.instrument("KP-b")))
        naive.append(diag[1])
    return {"KPb_before": float(np.mean(naive))}


def no_trap(w, domains):
    """A branch of w on which the q = 5 component of each given domain has no trap item."""
    b = W.branch(w)
    for d in domains:
        k = W.comp(d, 5)
        b.item_trap[k * W.ITEMS_PER_COMP:(k + 1) * W.ITEMS_PER_COMP] = False
    return b


def test_kp_before():
    w = W.build(0)
    for _ in range(W.SUMMER_AT):
        W.school_day(w)
    check("precondition: every domain's q = 5 component has a trap item",
          all(len(P.trap_items(w, W.comp(d, 5))) > 0 for d in W.TAUGHT))
    old, new = kp_before_old(W.branch(w))["KPb_before"], P.kp_before(W.branch(w))["KPb_before"]
    check("kp_before bitwise unchanged where every domain has a trap item", old == new and np.isfinite(new))
    gone = W.TAUGHT[0]
    try:
        kp_before_old(no_trap(w, [gone]))
        crashed = False
    except ValueError:
        crashed = True
    check("before the fix: a domain with no trap item crashes kp_before (issue #373, reproduced)", crashed)
    got = P.kp_before(no_trap(w, [gone]))["KPb_before"]
    keep = W.TAUGHT
    W.TAUGHT = tuple(d for d in keep if d != gone)
    try:
        want = kp_before_old(no_trap(w, [gone]))["KPb_before"]
    finally:
        W.TAUGHT = keep
    check("fixed: that domain is skipped and the others are bitwise what they are without it",
          got == want and np.isfinite(got))
    check("fixed: NaN when no domain has a trap item", np.isnan(P.kp_before(no_trap(w, W.TAUGHT))["KPb_before"]))


def z3_old(lg, post_maths):
    m = (lg["domain"] == W.MATHS) & (lg["comp"] >= 0) & (lg["day"] >= W.SUMMER_AT)
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS)
    unaided = np.bincount(i, weights=(lg["correct"][m] & (lg["help"][m] == 0)), minlength=W.N_LEARNERS) / n
    hint = np.bincount(i, weights=(lg["help"][m] > 0), minlength=W.N_LEARNERS) / n
    bottom = np.bincount(i, weights=(lg["help"][m] == 2), minlength=W.N_LEARNERS) / n
    r1 = P.corr(post_maths, unaided)
    X = np.column_stack([np.ones(W.N_LEARNERS), unaided, hint, bottom])
    fit = X @ np.linalg.lstsq(X, post_maths, rcond=None)[0]
    r2 = P.corr(post_maths, fit)
    return {"Z3_r_correct": r1, "Z3_r_with_help": r2, "Z3_increase": r2 - r1, "Z3_r_hint_rate": P.corr(post_maths, hint)}


def z3_logs(n, rng):
    """Constructed year-2 maths attempts: correctness from ability, help independent of it, a test score from both."""
    att = 30
    learner = np.repeat(np.arange(n), att)
    ab = rng.standard_normal(n)
    help_ = np.where(rng.random(n * att) < 0.27, 1, 0)
    help_ = np.where((help_ == 1) & (rng.random(n * att) < 0.3), 2, help_)
    correct = rng.random(n * att) < 1 / (1 + np.exp(-ab[learner]))
    hint_rate = np.bincount(learner, weights=help_ > 0, minlength=n) / att
    post = ab + 0.5 * (hint_rate - hint_rate.mean()) / hint_rate.std() + rng.standard_normal(n)
    lg = {"domain": np.full(n * att, W.MATHS), "comp": np.zeros(n * att, int), "day": np.full(n * att, W.SUMMER_AT),
          "learner": learner, "correct": correct, "help": help_}
    return lg, post


def test_z3():
    keys = ("Z3_r_correct", "Z3_r_with_help", "Z3_increase", "Z3_r_hint_rate")
    old_n = W.N_LEARNERS
    n, drop = 300, 5
    W.N_LEARNERS = n
    try:
        lg, post = z3_logs(n, np.random.default_rng(8))
        a, b = z3_old(lg, post), P.z3_assistance(lg, post)
        check("z3 keys bitwise unchanged when every learner has attempts", all(a[k] == b[k] for k in keys))
        sub = {k: v[lg["learner"] >= drop] for k, v in lg.items()}  # learners 0-4 make no attempt
        with np.errstate(divide="ignore", invalid="ignore"):
            try:
                z3_old(sub, post)
                crashed = False
            except np.linalg.LinAlgError:
                crashed = True
            check("before the fix: a learner with no attempt crashes z3_assistance (reproduced)", crashed)
            got = P.z3_assistance(sub, post)
            W.N_LEARNERS = n - drop  # the old function on the learners with attempts, relabelled
            want = z3_old({**sub, "learner": sub["learner"] - drop}, post[drop:])
            check("fixed: learners with no attempt leave the fit; the rest bitwise as without them",
                  all(got[k] == want[k] and np.isfinite(got[k]) for k in keys))
            W.N_LEARNERS = n
            few = {k: v[lg["learner"] >= n - P.Z3_MIN_LEARNERS + 1] for k, v in lg.items()}
            check(f"fixed: NaN with fewer than Z3_MIN_LEARNERS ({P.Z3_MIN_LEARNERS}) learners with attempts",
                  all(np.isnan(v) for v in P.z3_assistance(few, post).values()))
    finally:
        W.N_LEARNERS = old_n


def density_old(kinds):
    c = np.stack([(kinds == j).mean(1) for j in range(3)], 1)
    u = np.sqrt(c)
    D = u.T @ u / len(u)
    ev = np.sort(np.linalg.eigvalsh(D))[::-1]
    return np.diag(D), ev


def kp_end_with(density, w):
    keep = P.density
    P.density = density
    try:
        return P.kp_end(w)
    finally:
        P.density = keep


def test_kp_end():
    keep = W.TEACHER_KNOWS
    try:
        w = W.build(0)  # TEACHER_KNOWS at its default
        old, new = kp_end_with(density_old, W.branch(w)), P.kp_end(W.branch(w))
        check("kp_end bitwise unchanged at the default TEACHER_KNOWS",
              old.keys() == new.keys() and all(old[k] == new[k] for k in old) and np.isfinite(new["KPb_strong"]))
        gone = {0: ("KPb_strong",), 1: ("KPb_weak_e", "KPb_weak_n", "KPc_second_ord")}
        for tk, empty in gone.items():
            W.TEACHER_KNOWS = tk
            w = W.build(0)
            with np.errstate(divide="ignore", invalid="ignore"):
                try:
                    kp_end_with(density_old, W.branch(w))
                    crashed = False
                except np.linalg.LinAlgError:
                    crashed = True
                check(f"before the fix: TEACHER_KNOWS {tk} crashes kp_end (issue #429, reproduced)", crashed)
                got = P.kp_end(W.branch(w))
            check(f"fixed: at TEACHER_KNOWS {tk} the empty group's keys {empty} are NaN and the rest finite",
                  all(np.isnan(got[k]) for k in empty)
                  and all(np.isfinite(v) for k, v in got.items() if k not in empty))
    finally:
        W.TEACHER_KNOWS = keep
    kinds = np.random.default_rng(3).integers(0, 3, (50, 5))
    a, b = density_old(kinds), P.density(kinds)
    check("density bitwise unchanged on a non-empty group", all(np.array_equal(x, y) for x, y in zip(a, b)))


def fit_logistic_old(X, y, offset, ridge=1e-2, iters=50, pen=None):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ b + offset)))
        if pen is None:
            g = X.T @ (y - p) - ridge * np.r_[0, b[1:]]
            H = (X * (p * (1 - p))[:, None]).T @ X + ridge * np.diag(np.r_[0, np.ones(len(b) - 1)])
        else:
            g = X.T @ (y - p) - np.r_[0, pen] * b
            H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(np.r_[0, pen])
        step = np.linalg.solve(H, g)
        b += step
        if np.abs(step).max() < 1e-8:
            break
    return b


def test_fit_logistic():
    rng = np.random.default_rng(5)
    n = 600
    X = rng.standard_normal((n, 2))
    off = rng.normal(0, 1, n)
    y = (rng.random(n) < 1 / (1 + np.exp(-(0.3 + X @ [0.8, -0.5] + off)))).astype(float)
    check("fit_logistic bitwise unchanged on an ordinary fit (ridge and per-column pen)",
          np.array_equal(fit_logistic_old(X, y, off), P.fit_logistic(X, y, off))
          and np.array_equal(fit_logistic_old(X, y, off, pen=np.array([0.1, 2.0])),
                             P.fit_logistic(X, y, off, pen=np.array([0.1, 2.0]))))
    # Every answer decided by its offset: exp overflows, every p is exactly 0 or 1, and the intercept's row of H is 0
    sat = np.where(rng.random(n) < 0.5, 800.0, -800.0)
    ys = (sat > 0).astype(float)
    folds = np.arange(n) % 2
    keep = P.fit_logistic
    with np.errstate(over="ignore"):
        for name, Xs in (("no covariate (the P7 baseline)", np.zeros((n, 0))), ("one covariate (a P7 level gain)", X[:, :1])):
            P.fit_logistic = fit_logistic_old
            try:
                P.cv_logloss(Xs, ys, sat, folds)
                crashed = False
            except np.linalg.LinAlgError:
                crashed = True
            finally:
                P.fit_logistic = keep
            check(f"before the fix: saturated folds crash cv_logloss, {name} (issue #430, reproduced)", crashed)
            check(f"fixed: cv_logloss is finite on saturated folds, {name}",
                  np.isfinite(P.cv_logloss(Xs, ys, sat, folds)) and np.all(np.isfinite(P.fit_logistic(Xs, ys, sat))))


if __name__ == "__main__":
    test_z3()
    test_kp_before()
    test_kp_end()
    test_fit_logistic()
    n_fail = RESULTS.count(False)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} passed")
    sys.exit(1 if n_fail else 0)
