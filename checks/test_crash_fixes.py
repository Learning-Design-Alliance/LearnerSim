"""kp_before with a component that has no trap item (issue #373), and z3_assistance with learners who made no year-2
maths attempt: both crashed the whole run; both now skip what is missing and leave every other value bitwise unchanged.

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


if __name__ == "__main__":
    test_z3()
    test_kp_before()
    n_fail = RESULTS.count(False)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} passed")
    sys.exit(1 if n_fail else 0)
