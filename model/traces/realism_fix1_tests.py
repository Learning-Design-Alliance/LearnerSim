"""Tests for realism fix 1's switches (12 Nov 2026; design realism/fix1.py, TESTS). SIT_TIME, SIT_SCHED and
SIT_MASS are default-off world.py switches; estimator.observe reads the log key "sec" that only SIT_TIME writes.

  T1  OFF IDENTITY: world.py at its defaults equals the reference world.py (origin/main before the switches) by a sha256
      over every World field after build and the school days (traces/ablation_switch_tests.one, run as
      traces/ablation_defect_tests.run does: fresh interpreter, nice 19, one thread): N 500 spent seeds 0 and 1 with
      discussion, the harness flags, the c2 stack, and full size N 1500 seed 0 (200 school days). estimator.observe on a
      default log equals the reference estimator's observe, column for column (N 300, 60 days, seed 0).
  T2  EACH SWITCH: SIT_TIME alone leaves the world hash identical to the base (it only adds "sec" to logs()), and
      observe's columns other than t identical with t different; SIT_SCHED alone and SIT_MASS alone each change the world.
  T3  ISOLATION (the learning rules are not changed):
      (i)   code locality: the SIT_* constants and the sit_* / mass_* World fields are read only in school_day,
            init_sittings, sit_mass, sitting_seconds, logs, build (the init call) and attempt (its log line);
      (ii)  attempt() on two branches of a day-20 world, one with SIT_SCHED and SIT_MASS on (init_sittings run), one off,
            on the same learners, components and effort: identical answers and identical World fields except the
            switches' own (sit_p, sit_lam, sit_rng, sit_now, mass_rng, mass_k, mass_e, log["sit"]);
      (iii) every function in world.py other than school_day, logs, build and attempt, and the new init_sittings,
            sit_mass, sitting_seconds, has an AST identical to the reference's; module-level statements differ only in
            the SIT_* assignments; estimator.py differs from its reference only in observe.

    python3 traces/realism_fix1_tests.py <reference world.py> <reference estimator.py> [--quick]
    python3 traces/realism_fix1_tests.py --direct <reference world.py> <reference estimator.py>   # T1 observe, T2-T3

No corpus is read; spent seeds 0 and 1 only.
"""
import ast
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

WM = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("adt_", WM / "traces" / "ablation_defect_tests.py")
ADT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ADT)
H, C2 = ADT.H, ADT.C2
ALLOWED = {"school_day", "init_sittings", "sit_mass", "sitting_seconds", "logs", "build", "attempt", "_attempt_direct"}
NEW_FUNCS = {"init_sittings", "sit_mass", "sitting_seconds"}
CHANGED = {"school_day", "logs", "build", "attempt"}
OWN_FIELDS = {"sit_p", "sit_lam", "sit_rng", "sit_now", "mass_rng", "mass_k", "mass_e"}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def funcs(tree):
    """(name, occurrence) -> AST dump: world.py defines attempt and lessons twice (the XFER wrappers)."""
    out, seen = {}, {}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            seen[n.name] = seen.get(n.name, 0) + 1
            out[(n.name, seen[n.name])] = ast.dump(n)
    return out


def direct(ref_world, ref_est):
    import numpy as np
    os.environ["OVERRIDE"] = ""
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    res = {}
    import world as W
    import estimator as E
    Eref = load("estimator_ref", ref_est)

    def obs_cols(o):
        return {k: getattr(o, k) for k in ("l", "i", "k", "y", "t", "mc", "help", "S")}

    def meta(w):
        n_short = W.K * W.ITEMS_PER_COMP
        item_comp = np.r_[np.arange(n_short) // W.ITEMS_PER_COMP, np.full(len(w.delta_item) - n_short, -1)]
        comp_items = {n_short + e * W.COMPOSITE_ITEMS + j: list(c) for e, (_, c) in enumerate(w.hyper)
                      for j in range(W.COMPOSITE_ITEMS)}
        ic = E.item_components(item_comp, comp_items)
        return ic, w.item_mc & (item_comp >= 0)

    W.N_LEARNERS = 300
    w = W.build(0)
    for _ in range(60):
        W.school_day(w)
    ic, mc = meta(w)
    cal = lambda d_: int(W.calendar(d_))  # noqa: E731
    a = obs_cols(E.observe(W.logs(w), ic, mc, cal))
    b = obs_cols(Eref.observe(W.logs(w), ic, mc, cal))
    res["T1 observe on a default log equals the reference observe, every column"] = all(
        np.array_equal(a[k], b[k]) for k in a)
    # T2 SIT_TIME alone
    W.SIT_TIME = 1
    w2 = W.build(0)
    for _ in range(60):
        W.school_day(w2)
    lg2 = W.logs(w2)
    W.SIT_TIME = 0
    res["T2 SIT_TIME alone: World identical to the base after 60 days"] = ADT.wh(w2) == ADT.wh(w)
    c = obs_cols(E.observe(lg2, ic, mc, cal))
    res["T2 SIT_TIME alone: observe columns other than t identical; t differs"] = (
        all(np.array_equal(a[k], c[k]) for k in a if k != "t") and not np.array_equal(a["t"], c["t"]))
    W.SIT_TIME = 1
    sec = W.logs(w2)["sec"]
    res["T2 SIT_TIME: logs() is a function of the world state (two calls equal)"] = np.array_equal(sec, W.logs(w2)["sec"])
    W.SIT_TIME = 0
    o = np.lexsort((np.arange(len(sec)), lg2["day"], lg2["learner"]))
    same = (np.diff(lg2["learner"][o]) == 0) & (np.diff(lg2["day"][o]) == 0)
    res["T2 SIT_TIME: within a learner-day, log order is time order and gaps lie in [1, 1799] s"] = bool(
        (np.diff(sec[o])[same] >= 1).all() and (np.diff(sec[o])[same] <= 1799).all())
    # the code check's two findings: a later sitting after the earlier one, every row inside its calendar day
    W.SIT_TIME, W.SIT_SCHED, W.N_LEARNERS = 1, 1, 300
    w3 = W.build(1)
    for _ in range(60):
        W.school_day(w3)
    late_lg = W.logs(w3)
    lo = np.lexsort((np.arange(len(late_lg["day"])), late_lg["sit"], late_lg["learner"], late_lg["day"]))
    sm = (np.diff(late_lg["learner"][lo]) == 0) & (np.diff(late_lg["day"][lo]) == 0)
    W.SIT_DOMS = len(W.TAUGHT)
    w4 = W.build(1)
    for _ in range(30):
        W.school_day(w4)
    a4 = W.logs(w4)
    W.SIT_DOMS = 1
    l4 = np.lexsort((np.arange(len(a4["day"])), a4["sit"], a4["learner"], a4["day"]))
    s4 = (np.diff(a4["learner"][l4]) == 0) & (np.diff(a4["day"][l4]) == 0)
    k4 = (a4["day"].astype(np.int64) * 100000 + a4["learner"]) * 4 + a4["sit"]
    _, nd = np.unique(np.c_[k4, a4["domain"]], axis=0, return_counts=True)
    res["T2 SIT_DOMS 4 (Amendment 2): time order holds and sittings span several domains"] = bool(
        (np.diff(a4["sec"][l4])[s4] > 0).all() and len(nd) > len(np.unique(k4)))
    W.SIT_TIME, W.SIT_SCHED = 0, 0
    ds = np.diff(late_lg["sec"][lo])[sm]
    sw_ = (np.diff(late_lg["sit"][lo]) != 0)[sm]
    short = float(np.mean(ds[sw_] < 1860)) if sw_.any() else float("nan")
    res[f"T2 SIT_TIME + SIT_SCHED: breaks between sittings under 31 min (cut at midnight) rare: share {short:.4f}"] = (
        short < 1e-3)
    res["T2 SIT_TIME + SIT_SCHED: (sitting, log order) is time order in every learner-day; every row before 86,400 s"] = bool(
        (np.diff(late_lg["sec"][lo])[sm] > 0).all() and late_lg["sec"].max() < 86400 and (late_lg["sit"] == 1).any())
    # memory-only log compaction (13 Nov, after knock-on runs were killed for memory): against the committed
    # pre-compaction world.py, the switched-on world's logs and every other World field are identical
    nc = Path("/dev/shm/world-fix1-nocompact.py")
    if nc.exists():
        Wn = load("world_nocompact", nc)
        for M in (W, Wn):
            M.SIT_TIME, M.SIT_SCHED, M.SIT_MASS, M.N_LEARNERS = 1, 1, 1, 300
        wa, wb = W.build(0), Wn.build(0)
        for _ in range(40):
            W.school_day(wa)
            Wn.school_day(wb)
        la, lb = W.logs(wa), Wn.logs(wb)
        for M in (W, Wn):
            M.SIT_TIME, M.SIT_SCHED, M.SIT_MASS = 0, 0, 0
        res["T2 SIT_SCHED log compaction is memory only: logs() and every other World field identical to an earlier commit"] = (
            set(la) == set(lb) and all(np.array_equal(la[k], lb[k]) for k in la)
            and set(ADT.diff_fields(wa, wb)) <= {"log"} and len(wa.log["learner"]) < len(wb.log["learner"]))
    # T3 (ii): attempt on two branches
    W.N_LEARNERS = 300
    base = W.build(0)
    for _ in range(20):
        W.school_day(base)
    b_off, b_on = W.branch(base), W.branch(base)
    W.SIT_SCHED, W.SIT_MASS = 1, 1
    W.init_sittings(b_on, 0)
    W.SIT_SCHED, W.SIT_MASS = 0, 0
    ys = {}
    for tag, br, on in (("off", b_off, 0), ("on", b_on, 1)):
        W.SIT_SCHED, W.SIT_MASS = on, on
        idx = np.arange(0, 300, 2)
        out = []
        for d in W.TAUGHT:
            k_short, e_comp = W.choose(br, idx, d)
            tau = W.effort(br, idx, d)
            out.append(W.attempt(br, idx, d, k_short, e_comp, tau=tau, support=np.full(len(idx), -1)))
        ys[tag] = np.concatenate(out)
        W.SIT_SCHED, W.SIT_MASS = 0, 0
    diff = set(ADT.diff_fields(b_off, b_on))
    log_ok = all(np.array_equal(np.concatenate(b_off.log[k]), np.concatenate(b_on.log[k])) for k in b_off.log)
    res["T3 (ii) attempt: identical answers on and off"] = bool(np.array_equal(ys["off"], ys["on"]))
    res["T3 (ii) attempt: World differs only in the switches' own fields and log['sit']"] = (
        diff <= OWN_FIELDS | {"log"} and log_ok and set(b_on.log) - set(b_off.log) == {"sit"})
    # T3 (i), (iii): code
    src = (WM / "world.py").read_text()
    tree = ast.parse(src)
    bad = []
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            names = {x.id for x in ast.walk(n) if isinstance(x, ast.Name) and x.id.startswith("SIT_")}
            attrs = {x.attr for x in ast.walk(n) if isinstance(x, ast.Attribute)
                     and (x.attr.startswith("sit_") or x.attr.startswith("mass_"))}
            if (names or attrs) and n.name not in ALLOWED:
                bad.append(n.name)
            if n.name == "attempt" and (names - {"SIT_SCHED"}):
                bad.append("attempt:" + ",".join(sorted(names)))
    res["T3 (i) SIT_* and sit_/mass_ fields read only in the allowed functions"] = not bad
    rtree = ast.parse(Path(ref_world).read_text())
    fn, fr = funcs(tree), funcs(rtree)
    changed = {k[0] for k in set(fn) | set(fr) if fn.get(k) != fr.get(k)}
    res["T3 (iii) world.py: functions changed are only " + ", ".join(sorted(CHANGED | NEW_FUNCS)) + " (got: "
        + ", ".join(sorted(changed)) + ")"] = (
        changed <= CHANGED | NEW_FUNCS and NEW_FUNCS <= {k[0] for k in fn} - {k[0] for k in fr})
    mod = [ast.dump(n) for n in tree.body if not isinstance(n, ast.FunctionDef)]
    rmod = [ast.dump(n) for n in rtree.body if not isinstance(n, ast.FunctionDef)]
    extra = [n for n in tree.body if not isinstance(n, ast.FunctionDef) and ast.dump(n) not in rmod]
    res["T3 (iii) world.py: module statements differ only in SIT_* assignments"] = (
        all(isinstance(n, ast.Assign) and all(isinstance(t_, (ast.Name, ast.Tuple)) for t_ in n.targets)
            and all((x.id.startswith("SIT_")) for t_ in n.targets for x in ast.walk(t_) if isinstance(x, ast.Name))
            for n in extra) and all(x in mod for x in rmod))
    en, er = funcs(ast.parse((WM / "estimator.py").read_text())), funcs(ast.parse(Path(ref_est).read_text()))
    res["T3 (iii) estimator.py: only observe differs"] = {k[0] for k in set(en) | set(er) if en.get(k) != er.get(k)} == {"observe"}
    return res


def main():
    if sys.argv[1] == "--direct":
        fails = 0
        for k, v in direct(sys.argv[2], sys.argv[3]).items():
            fails += not v
            print(("PASS " if v else "FAIL ") + k, flush=True)
        return 1 if fails else 0
    ref, ref_e = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    quick = "--quick" in sys.argv
    d = subprocess.run(["nice", "-n", "19", sys.executable, str(Path(__file__).resolve()), "--direct", str(ref),
                        str(ref_e)], capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"})
    new = WM / "world.py"
    lines, fails = [], 0
    run = ADT.run

    def chk(name, a, b, same=True):
        nonlocal fails
        ok = (a == b) == same and not a.startswith(("RAISES", "NO OUTPUT")) and not b.startswith(("RAISES", "NO OUTPUT"))
        fails += not ok
        lines.append(f"{'PASS' if ok else 'FAIL'} {name}: {'IDENTICAL' if a == b else 'DIFFERENT'} "
                     f"(want {'identical' if same else 'different'}) | {a[:20]} | {b[:20]}")
        print(lines[-1], flush=True)

    n, dd = 500, 200
    base = run(new, "", n, dd, "disc")
    chk("T1 defaults N 500 seed 0, with discussion", base, run(ref, "", n, dd, "disc"))
    chk("T1 defaults N 500 seed 1, with discussion", run(new, "", n, dd, "disc", 1), run(ref, "", n, dd, "disc", 1))
    chk("T1 harness flags N 500, with discussion", run(new, H, n, dd, "disc"), run(ref, H, n, dd, "disc"))
    chk("T1 c2 stack N 500", run(new, C2, n, dd), run(ref, C2, n, dd))
    if not quick:
        chk("T1 defaults full size N 1500 seed 0, with discussion", run(new, "", 1500, dd, "disc"),
            run(ref, "", 1500, dd, "disc"))
    chk("T2 SIT_TIME 1 alone: World identical to the base", run(new, "SIT_TIME=1", n, dd, "disc"), base)
    chk("T2 SIT_SCHED 1 alone changes the world", run(new, "SIT_SCHED=1", n, dd, "disc"), base, same=False)
    chk("T2 SIT_MASS 1 alone changes the world", run(new, "SIT_MASS=1", n, dd, "disc"), base, same=False)
    dl = [x for x in d.stdout.splitlines() if x.startswith(("PASS", "FAIL"))]
    for x in dl:
        print("direct " + x)
    df = sum(x.startswith("FAIL") for x in dl) + (d.returncode != 0)
    if d.returncode and not dl:
        print(d.stderr[-2000:])
    print(f"{len(lines) - fails} of {len(lines)} passed (T1, T2 hashes); direct {len(dl) - df} of {len(dl)} passed")
    return 1 if fails or df or not dl else 0


if __name__ == "__main__":
    sys.exit(main())
