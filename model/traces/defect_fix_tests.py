"""Tests for world.py's four defect fixes (12 Nov 2026; a working note not in this repository fix-queue rows 8-11; map-reconcile).
The acceptance tests are evaluator/test_workarounds.py's stated requirements, asked of world.py itself, plus equality
with each evaluator workaround (evaluator/workarounds.py), so the evaluator can call world.py instead.

  A  OFF IDENTITY at call level: for the reference world.py (the commit before the fixes) and the patched one, each in a
     fresh interpreter, build seed 0 (N 200), 60 school days, then on branches every function the fixes touch, called
     as harnesses call them today (default keywords): test_score (fresh-table and fixed-form, cr and mc), restudy,
     case_lesson (all four kinds), refutation_lesson, lessons on a curriculum lesson day, attempt (default and
     help_ok=False); a sha256 over each call's output and the world after it. The two hash lists must be equal. Run at
     the defaults, the c2 stack and OBS_2PL 1. (traces/ablation_switch_tests.py covers build plus school days.)
  B  ACCEPTANCE, in one process per setting (defaults, OBS_2PL 1), patched world.py only:
     row 8  attempt(hints=False): nobody is helped; gaming/careless/harvest/protest, rapid guessing and attribution still
            run (help_ok=False stops them: the defect, unchanged); equal, draw for draw, to the evaluator's
            install_hints_switch (HELP_PROP 0 for the call); HELP_OK_SPLIT 1 + help_ok=False equals hints=False.
     row 9  test_score(item_table=True) equals workarounds.test_score_items (scores and the stream after); a harder item
            table lowers the check, which world.py's default check ignores (the defect, unchanged); offset 1.5 equals
            the table shifted by 1.5; the fresh-form path also honours the table.
     row 10 restudy(item_memory=True) equals workarounds.restudy (stability, last_seen, theta, stream, items); at most
            one item per learner changes; restudy() without it leaves item memory untouched (unchanged).
     row 11 lessons(w, every learner, the curriculum's components) on a lesson day equals lessons(w); lessons(w, idx, ks)
            equals workarounds.lesson and touches only idx and ks; LESSON_ONE_PATH 1 makes case_lesson set the
            half-life by the attachment rule (equal to the targeted lesson with the kind's span widening), and 0 keeps
            the build-time half-life (unchanged).

    python3 traces/defect_fix_tests.py <reference world.py>     -> one line per check, exit 1 on a fail
Spent seed 0 only; no corpus, target value or band is read. One thread per process; run it under nice.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

WM = Path(__file__).resolve().parent.parent
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"
N, DAYS = 200, 60


def load(path, ov):
    os.environ["OVERRIDE"] = ov
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(WM / "evaluator"))
    os.chdir(WM)
    spec = importlib.util.spec_from_file_location("world", path)
    W = importlib.util.module_from_spec(spec)
    sys.modules["world"] = W
    spec.loader.exec_module(W)
    W.N_LEARNERS = N
    return W


def hw(w, extra=None):
    import numpy as np
    sys.path.insert(0, str(WM / "traces"))
    from ablation_switch_tests import feed
    h = hashlib.sha256()
    for k in sorted(vars(w)):
        feed(h, k, getattr(w, k))
    if extra is not None:
        feed(h, "out", np.asarray(extra) if not isinstance(extra, tuple) else extra)
    return h.hexdigest()[:20]


def part_a(path, ov):
    import numpy as np
    W = load(path, ov)
    w = W.build(0)
    for _ in range(DAYS):
        W.school_day(w)
    n = W.N_LEARNERS
    idx = np.arange(n)
    ks = [W.comp(W.MATHS, 1), W.comp(W.MATHS, 2)]
    out = []
    for fmt in ("cr", "mc"):
        b = W.branch(w)
        out.append(hw(b, W.test_score(b, W.MATHS, comps=ks, fmt=fmt)))
        b = W.branch(w)
        out.append(hw(b, W.test_score(b, W.MATHS, comps=ks, form=9101, fmt=fmt, raw=True)))
    b = W.branch(w)
    out.append(hw(b, W.restudy(b, idx, ks[1])))
    for kind in ("tell", "separate", "compare", "invent"):
        b = W.branch(w)
        out.append(hw(b, W.case_lesson(b, idx[::2], ks[1], kind)))
    b = W.branch(w)
    out.append(hw(b, W.refutation_lesson(b, idx, ks[1])))
    b = W.branch(w)
    while b.day % W.DAYS_PER_COMP:
        W.school_day(b)
    out.append(hw(b, W.lessons(b)))
    for kw in ({}, {"help_ok": False}):
        b = W.branch(w)
        ys = [W.attempt(b, idx, W.MATHS, np.full(n, ks[0]), np.full(n, -1), log=True, **kw) for _ in range(4)]
        out.append(hw(b, np.stack(ys)))
    return out


def part_b(path, ov):
    """Acceptance checks; returns [(name, ok, detail)]."""
    import numpy as np
    W = load(path, ov)
    import workarounds as WA
    res = []

    def check(name, ok, detail=""):
        res.append((name, bool(ok), detail))

    base = {}

    def warm(day):
        if day not in base:
            w = W.build(0)
            while w.day < day:
                W.school_day(w)
            base[day] = w
        return W.branch(base[day])

    n = W.N_LEARNERS
    idx = np.arange(n)
    k1 = W.comp(W.MATHS, 1)

    def practise(w, reps=8, call=None, **kw):
        call = call or W.attempt
        log0 = len(w.log["learner"])
        st = (w.helpless.copy(), w.beta.copy(), w.goal_state.copy(), w.last_attr.copy())
        ys = [call(w, idx, W.MATHS, np.full(n, k1), np.full(n, -1), log=True, **kw) for _ in range(reps)]
        L = {key: np.concatenate(v[log0:]) for key, v in w.log.items()}
        moved = [not np.array_equal(a, b) for a, b in zip(st, (w.helpless, w.beta, w.goal_state, w.last_attr))]
        return L, moved, np.stack(ys)

    def helped(L):
        return int(((L["help"] > 0) & (L["behav"] != 1)).sum())

    # ---- row 8
    L_on, _, _ = practise(warm(60))
    a = warm(60)
    L_off, mv_off, y_off = practise(a, hints=False)
    L_ok, mv_ok, _ = practise(warm(60), help_ok=False)
    check("row 8 hints are there to remove (default call helps someone)", helped(L_on) > 0)
    check("row 8 hints=False: nobody is helped", helped(L_off) == 0)
    check("row 8 hints=False: gaming/careless/harvest/protest still run", (L_off["behav"] > 0).sum() > 0)
    check("row 8 hints=False: rapid guessing still runs (more than help_ok=False)", L_off["guess"].sum() > L_ok["guess"].sum())
    check("row 8 hints=False: attribution moves helplessness, beta, goals, last attribution", all(mv_off))
    check("row 8 help_ok=False unchanged: no behaviours, no attribution (the defect, still the default meaning)",
          (L_ok["behav"] > 0).sum() == 0 and not (mv_ok[0] or mv_ok[2] or mv_ok[3]))

    def wa_attempt(w, *x, **k):  # evaluator/workarounds.install_hints_switch's hints=False, without wrapping the module
        prop = W.HELP_PROP
        W.HELP_PROP = 0.0
        try:
            return W.attempt(w, *x, **k)
        finally:
            W.HELP_PROP = prop
    b = warm(60)
    _, _, y_wa = practise(b, call=wa_attempt)
    check("row 8 hints=False equals the evaluator workaround draw for draw", np.array_equal(y_off, y_wa) and hw(a) == hw(b))
    W.HELP_OK_SPLIT = 1
    c = warm(60)
    _, _, y_split = practise(c, help_ok=False)
    W.HELP_OK_SPLIT = 0
    check("row 8 HELP_OK_SPLIT 1 + help_ok=False equals hints=False", np.array_equal(y_off, y_split) and hw(a) == hw(c))

    # ---- row 9
    ks = [W.comp(W.MATHS, 1), W.comp(W.MATHS, 2)]
    for day in (60, 100):
        for fmt in ("cr", "mc"):
            a, b = warm(day), warm(day)
            ya = W.test_score(a, W.MATHS, comps=ks, form=9101, fmt=fmt, options=4, item_table=True, raw=True)
            yb = WA.test_score_items(W, b, W.MATHS, ks, n_items=40, form=9101, fmt=fmt, options=4, raw=True)
            check(f"row 9 item_table equals workarounds.test_score_items (day {day}, {fmt})",
                  np.array_equal(ya[0], yb[0]) and np.array_equal(ya[1], yb[1])
                  and a.rng.bit_generator.state == b.rng.bit_generator.state)
    a, b = warm(60), warm(60)
    items = np.r_[ks[0] * W.ITEMS_PER_COMP:(ks[0] + 1) * W.ITEMS_PER_COMP, ks[1] * W.ITEMS_PER_COMP:(ks[1] + 1) * W.ITEMS_PER_COMP]
    b.delta_item = b.delta_item.copy()
    b.delta_item[items] += 1.5
    sa = W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101, item_table=True).mean()
    sb = W.test_score(W.branch(b), W.MATHS, comps=ks, form=9101, item_table=True).mean()
    check("row 9 a harder item table lowers the check", sb < sa - 0.05, f"{sa:.3f} -> {sb:.3f}")
    check("row 9 default check still ignores the table (unchanged)",
          W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101).mean() == W.test_score(W.branch(b), W.MATHS, comps=ks, form=9101).mean())
    so = W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101, item_table=True, offset=1.5).mean()
    check("row 9 offset 1.5 equals the table shifted by 1.5", abs(so - sb) < 1e-12)
    fa = W.test_score(W.branch(a), W.MATHS, comps=ks, item_table=True).mean()
    fb = W.test_score(W.branch(b), W.MATHS, comps=ks, item_table=True).mean()
    check("row 9 the fresh-form path honours the table too", fb < fa - 0.05, f"{fa:.3f} -> {fb:.3f}")
    f0 = W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101).mean()
    f1 = W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101, offset=1.5).mean()
    check("row 9 offset on the fresh table makes the check harder", f1 < f0 - 0.05, f"{f0:.3f} -> {f1:.3f}")

    # ---- row 10
    k2 = W.comp(W.MATHS, 2)
    a, b, c = warm(60), warm(60), warm(60)
    s0 = a.stab.copy()
    W.restudy(c, idx, k2)
    check("row 10 restudy() without item_memory leaves item stability (unchanged)", np.array_equal(c.stab, s0))
    ia = W.restudy(a, idx, k2, item_memory=True)
    ib = WA.restudy(W, b, idx, k2)
    check("row 10 item_memory equals workarounds.restudy", np.array_equal(ia, ib) and hw(a) == hw(b))
    d = a.stab != s0
    check("row 10 at most one item per learner, the restudied one", (d.sum(1) <= 1).all() and d[idx, ia].all())
    check("row 10 the component gain is restudy's own", np.array_equal(a.theta, c.theta))

    # ---- row 11
    a, b = warm(45), warm(45)
    assert a.day % W.DAYS_PER_COMP == 0
    kc = [W.comp(dm, a.day // W.DAYS_PER_COMP) for dm in W.TAUGHT]
    h0 = a.half.copy()
    W.lessons(a)
    W.lessons(b, idx, kc)
    check("row 11 lessons(w, every learner, curriculum components) equals lessons(w) on a lesson day", hw(a) == hw(b))
    check("row 11 the attachment half-life rule ran", not np.array_equal(a.half[:, kc], h0[:, kc]) and float(np.ptp(a.half[:, kc])) > 0)
    b0, b, c = warm(60), warm(60), warm(60)
    sub = np.arange(0, n, 2)
    kt = [W.comp(W.MATHS, 2), W.comp(W.MATHS, 3)]
    W.lessons(b, sub, kt)
    WA.lesson(W, c, sub, kt)
    check("row 11 lessons(w, idx, ks) equals workarounds.lesson", hw(b) == hw(c))
    diff = b.theta != b0.theta
    other = np.ones(n, bool)
    other[sub] = False
    cols = np.ones(W.K, bool)
    cols[kt] = False
    check("row 11 the targeted lesson touches only its learners and components",
          diff[sub][:, kt].any() and not diff[other].any() and not diff[:, cols].any())
    k3 = W.comp(W.MATHS, 3)
    a = warm(60)
    h0 = a.half[:, k3].copy()
    W.case_lesson(a, idx, k3, "tell")
    check("row 11 LESSON_ONE_PATH 0: case_lesson keeps the build-time half-life (unchanged)", np.array_equal(a.half[:, k3], h0))
    W.LESSON_ONE_PATH = 1
    for kind, add in (("tell", W.SPAN_CASE), ("compare", W.SPAN_CMP)):
        a, b = warm(60), warm(60)
        s0 = b.span[sub, k3].copy()
        W.case_lesson(a, sub, k3, kind)
        W._lesson_targeted(b, sub, [k3])
        b.span[sub, k3] = s0 + add * (1 - s0)
        check(f"row 11 LESSON_ONE_PATH 1: case_lesson '{kind}' is the attachment path with its kind's span", hw(a) == hw(b))
    a = warm(60)
    W.case_lesson(a, idx, k3, "tell")
    check("row 11 LESSON_ONE_PATH 1: case_lesson sets the half-life by the attachment rule",
          not np.array_equal(a.half[:, k3], h0) and float(np.ptp(a.half[:, k3])) > 0)
    W.LESSON_ONE_PATH = 0
    return res


def main():
    if sys.argv[1] in ("--a", "--b"):
        path, ov = sys.argv[2], sys.argv[3]
        r = part_a(path, ov) if sys.argv[1] == "--a" else part_b(path, ov)
        print(json.dumps(r))
        return 0
    ref = Path(sys.argv[1]).resolve()
    new = WM / "world.py"

    def sub(mode, path, ov):
        p = subprocess.run(["nice", "-n", "19", sys.executable, __file__, mode, str(path), ov], capture_output=True,
                           text=True, cwd=WM)
        if p.returncode:
            raise RuntimeError(p.stderr[-3000:])
        return json.loads(p.stdout.strip().splitlines()[-1])

    fails = total = 0
    for label, ov in (("defaults", ""), ("c2 stack", C2), ("OBS_2PL 1", "OBS_2PL=1")):
        a, b = sub("--a", ref, ov), sub("--a", new, ov)
        total += 1
        ok = a == b
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'} A off identity, {label}: {len(a)} calls {'IDENTICAL' if ok else 'DIFFERENT'}"
              f" | {hashlib.sha256(''.join(a).encode()).hexdigest()[:16]} | {hashlib.sha256(''.join(b).encode()).hexdigest()[:16]}")
    for label, ov in (("defaults", ""), ("OBS_2PL 1", "OBS_2PL=1")):
        for name, ok, det in sub("--b", new, ov):
            total += 1
            fails += not ok
            print(f"{'PASS' if ok else 'FAIL'} B [{label}] {name}" + (f" ({det})" if det else ""))
    print(f"{total - fails} of {total} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
