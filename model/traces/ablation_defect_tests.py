"""Tests for the six ablation-defect switches (12 Nov 2026; boundaries in mechanism_map.yaml `ablations`).

world.py gained ABL_MIS, ABL_TASK_CLASS, ABL_BELONGING, ABL_PEERS and ABL_GOALS (default 0); no_attribution needed no
code (its arm drops Q_RUN). Each check runs worlds as traces/ablation_switch_tests.py does (fresh interpreter, nice 19,
one thread, a sha256 over every World field after build plus DAYS school days; its `run` and `feed` are reused).

  D1  OFF IDENTITY: the patched world.py at its defaults equals the reference world.py (the commit before the switches)
      at N 500 on spent seeds 0 and 1 (with discussion), on the harness flags (with discussion) and the c2 stack, and at
      full size (N 1500, seed 0); and the six old arms (MIS_PREV 0, G_TASK 0, the old no_attribution, the 12 Nov
      no_belonging, PEER_SHARE 0, GOAL_SCALE_GB 0) reproduce on the reference.
  D2  EACH FIXED ARM CHANGES THE WORLD (the new arms differ from the base) and EACH SWITCH ALONE changes it, except
      ABL_TASK_CLASS (rich_score is called only by harnesses, never by school days: D3 tests it directly).
  D3  ISOLATION, in one process (patched world.py, N 300, seed 0; run by the reference command too):
      misconceptions  build differs from the base build only in prim and prim_peak (all zero); fires() is False on every
                      trap item with every fragment forced to priority 1; mis_set writes nothing; NEUTRAL WORLD: with
                      no trap item, ABL_MIS changes nothing but misconceptions' own state (prim, prim_peak, sc) over 60
                      days; on the arm, prim stays 0 over 60 days; with FRAG 1 (off by default) no fragmentary
                      attempt either and the frag stream stays aligned.
      attribution     the arm (constants only) does not set Q_RUN; under it a failure changes no self-concept, goal,
                      helplessness or value state while err_run still counts; an error run still raises quitting and
                      an ability attribution does not.
      task class      rich_score with ABL_TASK_CLASS 1 equals rich_score with psi 0 (value and stream); with
                      task_class None the switch changes nothing; the stream is aligned.
      belonging       build differs only in ident (every learner at the cohort mean); NEUTRAL WORLD (equal belonging
                      and identity, appraisal sources and ID_REC 0): the switch changes nothing over 60 days; on the full arm,
                      app_state stays 0 and ident stays at its built value over 60 days.
      peers           weekly_belonging with ABL_PEERS 1 equals weekly_belonging on a copy with no friend and no help
                      (appraisal, identity, engagement, stream); goal state, value and tsup's inputs untouched;
                      NEUTRAL WORLD (no friendships): the switch changes nothing over 60 days.
      goals           the derangement has no fixed point and is a permutation; NEUTRAL WORLD (every learner the same
                      goals, before the first weekly goal update): ABL_GOALS changes nothing over 4 days, and
                      weekly_belonging with it equals weekly_belonging without it; on the base world weekly_belonging
                      differs only in engagement (ae, tsup, weekly_ae); the derangement draws nothing from the main
                      stream; one school day leaves goal_trait untouched while changing who explains.

    python3 traces/ablation_defect_tests.py <reference world.py> [--quick]   -> one line per check, exit 1 on a fail
    python3 traces/ablation_defect_tests.py --direct                         -> D3 only

No corpus is read; no target value or band is read; spent seeds 0 and 1 only.
"""
import importlib.util
import os
import sys
from pathlib import Path

WM = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("ast_", WM / "traces" / "ablation_switch_tests.py")
AST = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AST)
feed = AST.feed
H, C2 = AST.H, AST.C2

OLD = {"no_misconceptions": "MIS_PREV=0.0", "no_task_class": "G_TASK=0.0",
       "no_attribution": "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_RUN=0.0,Q_AB=0.0",
       "no_belonging": "BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0",
       "no_peers": "PEER_SHARE=0.0", "no_goals": "GOAL_SCALE_GB=0.0"}


def one(path, ov, n, days_, extras, seed):
    AST.SEED = int(seed)
    return AST.one(path, ov, n, days_, extras, "")


def run(path, ov, n, days_, extras="", seed=0):
    import subprocess
    cmd = ["nice", "-n", "19", sys.executable, str(Path(__file__).resolve()), "--one", str(path), ov or "-", str(n),
           str(days_), extras or "-", str(seed)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip().splitlines()
    return out[-1] if out else "NO OUTPUT " + r.stderr.strip()[-300:]


def arm_ov(name):
    sys.path.insert(0, str(WM))
    import clean_switches as CS
    return ",".join(f"{k}={v}" for k, v in CS.SWITCHES[name]["set"].items())


def wh(w, exclude=()):
    import hashlib
    h = hashlib.sha256()
    for k in sorted(set(vars(w)) - set(exclude)):
        feed(h, k, getattr(w, k))
    return h.hexdigest()


def diff_fields(a, b):
    import hashlib
    out = []
    for k in sorted(set(vars(a)) | set(vars(b))):
        ha, hb = hashlib.sha256(), hashlib.sha256()
        feed(ha, k, getattr(a, k, None))
        feed(hb, k, getattr(b, k, None))
        if ha.digest() != hb.digest():
            out.append(k)
    return out


def days(W, w, n):
    for _ in range(n):
        if w.day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(w.day))
        W.school_day(w)
    return w


def direct(n=300):
    import numpy as np
    os.environ["OVERRIDE"] = ""
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    import world as W
    W.N_LEARNERS = n
    res = {}
    base = W.build(0)

    # ---------------------------------------------------------------- misconceptions
    W.ABL_MIS = 1
    m = W.build(0)
    W.ABL_MIS = 0
    df = diff_fields(base, m)
    res["mis: build differs only in prim, prim_peak; both all zero"] = (
        set(df) <= {"prim", "prim_peak"} and (m.prim == 0).all() and (m.prim_peak == 0).all() and bool(df))
    b = W.branch(base)
    b.prim[:] = 1.0
    traps = np.flatnonzero(b.item_trap)
    W.ABL_MIS = 1
    L = b.limit()
    fired_any = False
    for it in traps[:40]:
        k = it // W.ITEMS_PER_COMP
        fired_any |= bool(W.fires(b, np.arange(n), np.full(n, k), np.full(n, it), b.theta[:, k] / L[:, k]).any())
        fired_any |= bool(W.intuitive_fires(b, np.arange(n), it, L).any())
    p0 = b.prim.copy()
    W.mis_set(b, np.arange(n), int(list(b.mis_comps)[0]), 0, np.zeros(n))
    W.ABL_MIS = 0
    res["mis: no fragment answers a trap at priority 1; mis_set writes nothing"] = (not fired_any) and np.array_equal(b.prim, p0)
    W.ABL_MIS = 0
    fired_off = any(W.fires(b, np.arange(n), np.full(n, it // W.ITEMS_PER_COMP), np.full(n, it),
                            b.theta[:, it // W.ITEMS_PER_COMP] / L[:, it // W.ITEMS_PER_COMP]).any() for it in traps[:40])
    res["mis: (control) off, priority 1 does fire"] = bool(fired_off)
    nt = W.branch(base)
    nt.item_trap[:] = False
    on, off = W.branch(nt), W.branch(nt)
    W.ABL_MIS = 1
    days(W, on, 60)
    W.ABL_MIS = 0
    days(W, off, 60)
    d = diff_fields(on, off)
    res["mis: neutral world (no trap item): only prim, prim_peak, sc differ over 60 days"] = set(d) <= {"prim", "prim_peak", "sc"}
    W.ABL_MIS = 1
    a = days(W, W.build(0), 60)
    W.ABL_MIS = 0
    res["mis: arm: prim stays 0 over 60 days"] = bool((a.prim == 0).all())

    # FRAG on (off by default): no fragmentary attempt either, and the frag stream stays aligned
    sv = (W.FRAG, W.FRAG_H)
    W.FRAG, W.FRAG_H = 1, 0.5
    fw = days(W, W.build(0), 10)
    it = int(np.flatnonzero(fw.item_trap)[0])
    f1, f2 = W.branch(fw), W.branch(fw)
    W.ABL_MIS = 1
    r1 = W.intuitive_fires(f1, np.arange(n), it, with_frag=True)
    W.ABL_MIS = 0
    r2 = W.intuitive_fires(f2, np.arange(n), it, with_frag=True)
    res["mis: FRAG 1: no fragment answer and no fragmentary attempt; frag stream aligned"] = (
        not r1[0].any() and not r1[1].any() and str(f1.frag_rng.bit_generator.state) == str(f2.frag_rng.bit_generator.state))
    res["mis: (control) FRAG 1 off: some fragmentary attempts"] = bool(r2[1].any())
    W.FRAG, W.FRAG_H = sv

    # ---------------------------------------------------------------- attribution (constant-only arm)
    w = days(W, W.branch(base), 10)
    arm = {k: v for k, v in [p.split("=") for p in arm_ov("no_attribution").split(",")]}
    res["attribution: the arm does not set Q_RUN"] = "Q_RUN" not in arm
    saved = {k: getattr(W, k) for k in arm}
    idx = np.arange(n)
    y = np.zeros(n, bool)
    conf, pp = np.full(n, 0.6), np.full(n, 0.5)
    state = ("beta", "goal_state", "helpless", "value") + (("ext_out",) if W.EXT_TRANSIENT else ())

    def attr_effects(wb):
        before = {k: getattr(wb, k).copy() for k in state}
        er = wb.err_run.copy()
        W.attribute(wb, idx, W.MATHS, y, conf, pp)
        return [k for k in state if not np.array_equal(getattr(wb, k), before[k])], bool((wb.err_run > er).any())

    ch_off, run_off = attr_effects(W.branch(w))
    for k, v in arm.items():
        setattr(W, k, type(getattr(W, k))(v))
    ch_on, run_on = attr_effects(W.branch(w))
    q = W.branch(w)
    q.err_run[:] = 0
    q.last_attr[:] = 0
    qa = W.quit_chance(q, idx, W.MATHS)
    q.err_run[:, W.MATHS] = 4
    qb = W.quit_chance(q, idx, W.MATHS)
    q.last_attr[:] = 1
    qc = W.quit_chance(q, idx, W.MATHS)
    for k, v in saved.items():
        setattr(W, k, v)
    res["attribution: arm: failures change no self-concept, goal, helplessness or value state; err_run still counts"] = (
        ch_on == [] and run_on)
    res["attribution: (control) off: failures do change that state"] = bool(ch_off) and run_off
    res["attribution: arm: an error run still raises quitting (Q_RUN kept); an ability attribution does not (Q_AB 0)"] = (
        bool((qb > qa).all()) and np.array_equal(qb, qc))

    # ---------------------------------------------------------------- task class
    w = days(W, W.branch(base), 20)
    idx = np.arange(0, n, 3)
    tc = [W.comp(W.TAUGHT[0], q) for q in (0, 2, 4)] + [W.comp(W.TAUGHT[1], q) for q in (1, 3)]
    b1, b2, b3, b4 = W.branch(w), W.branch(w), W.branch(w), W.branch(w)
    W.ABL_TASK_CLASS = 1
    s1 = W.rich_score(b1, idx, tc, 3, task_class=3)
    s3 = W.rich_score(b3, idx, tc, 3)
    W.ABL_TASK_CLASS = 0
    b2.psi[:] = 0.0
    s2 = W.rich_score(b2, idx, tc, 3, task_class=3)
    s4 = W.rich_score(b4, idx, tc, 3)
    res["task class: switch == psi 0 (score and stream)"] = (np.array_equal(s1, s2)
                                                             and str(b1.rng.bit_generator.state) == str(b2.rng.bit_generator.state))
    res["task class: no task class given -> unchanged"] = np.array_equal(s3, s4) and wh(b3) == wh(b4)
    b5 = W.branch(w)
    s5 = W.rich_score(b5, idx, tc, 3, task_class=3)
    res["task class: (control) the switch changes the score"] = not np.array_equal(s1, s5)

    # ---------------------------------------------------------------- belonging
    W.ABL_BELONGING = 1
    bb = W.build(0)
    W.ABL_BELONGING = 0
    df = diff_fields(base, bb)
    res["belonging: build differs only in ident (cohort mean)"] = (
        df == ["ident"] and bool((bb.ident == bb.ident[0]).all()) and np.array_equal(bb.ident[0], base.ident.mean(0)))
    zero_src = dict(BS_TEACH=0.0, BS_PEER=0.0, BS_REC=0.0, BS_STEREO=0.0, ID_REC=0.0)
    saved = {k: getattr(W, k) for k in zero_src}
    for k, v in zero_src.items():
        setattr(W, k, v)
    nb = W.branch(base)
    nb.app_trait[:] = nb.app_trait.mean()
    nb.afford[:] = nb.afford.mean()
    nb.app_state[:] = 0.0
    nb.ident[:] = W.bel_logit(nb)[0]
    on, off = W.branch(nb), W.branch(nb)
    W.ABL_BELONGING = 1
    days(W, on, 60)
    W.ABL_BELONGING = 0
    days(W, off, 60)
    res["belonging: neutral world: the switch changes nothing over 60 days"] = wh(on) == wh(off)
    for k, v in saved.items():
        setattr(W, k, v)
    arm = {k: v for k, v in [p.split("=") for p in arm_ov("no_belonging").split(",")]}
    saved = {k: getattr(W, k) for k in arm}
    for k, v in arm.items():
        setattr(W, k, type(getattr(W, k))(v))
    a0 = W.build(0)
    id0 = a0.ident.copy()
    a = days(W, W.branch(a0), 60)
    res["belonging: arm: app_state stays 0, ident fixed over 60 days"] = bool((a.app_state == 0).all()) and np.array_equal(a.ident, id0)
    for k, v in saved.items():
        setattr(W, k, v)

    # ---------------------------------------------------------------- peers
    w = days(W, W.branch(base), 30)
    w.help_given[:, :] += np.arange(n)[:, None] % 3  # make the peer source non-trivial
    p1, p2 = W.branch(w), W.branch(w)
    z = np.random.default_rng(5).normal(size=(n, W.N_DOMAINS))
    W.ABL_PEERS = 1
    W.weekly_belonging(p1, z)
    W.ABL_PEERS = 0
    p2.friends[:] = -1
    p2.help_given[:] = 0
    p2.help_recv[:] = 0
    W.weekly_belonging(p2, z)
    keys = ("app_state", "ident", "ae", "tsup", "goal_state", "value")
    res["peers: switch == no friends and no help, for appraisal, identity, engagement, stream"] = (
        all(np.array_equal(getattr(p1, k), getattr(p2, k)) for k in keys)
        and str(p1.rng.bit_generator.state) == str(p2.rng.bit_generator.state))
    p3 = W.branch(w)
    W.weekly_belonging(p3, z)
    res["peers: (control) the switch changes appraisal"] = not np.array_equal(p1.app_state, p3.app_state)
    nf = W.branch(base)
    nf.friends[:] = -1
    on, off = W.branch(nf), W.branch(nf)
    W.ABL_PEERS = 1
    days(W, on, 60)
    W.ABL_PEERS = 0
    days(W, off, 60)
    res["peers: neutral world (no friendships): the switch changes nothing over 60 days"] = wh(on) == wh(off)

    # ---------------------------------------------------------------- goals
    der = W._goal_derange(base)
    res["goals: derangement is a permutation with no fixed point"] = (
        sorted(der) == list(range(n)) and not (der == np.arange(n)).any())
    ng = W.branch(base)
    ng.goal_trait[:] = ng.goal_trait[0]
    ng.goal_state[:] = 0.0
    on, off = W.branch(ng), W.branch(ng)
    W.ABL_GOALS = 1
    days(W, on, 4)
    W.ABL_GOALS = 0
    days(W, off, 4)
    res["goals: neutral world (equal goals): the switch changes nothing over 4 days"] = wh(on) == wh(off)
    g1, g2 = W.branch(ng), W.branch(ng)
    W.ABL_GOALS = 1
    W.weekly_belonging(g1, z)
    W.ABL_GOALS = 0
    W.weekly_belonging(g2, z)
    res["goals: neutral world: weekly_belonging unchanged by the switch"] = wh(g1) == wh(g2)
    g3, g4 = W.branch(base), W.branch(base)
    W.ABL_GOALS = 1
    W.weekly_belonging(g3, z)
    W.ABL_GOALS = 0
    W.weekly_belonging(g4, z)
    res["goals: base world: weekly_belonging differs only in engagement and what follows it (ae, tsup, weekly_ae)"] = (
        set(diff_fields(g3, g4)) <= {"ae", "tsup", "weekly_ae"} and bool(diff_fields(g3, g4)))
    a1 = days(W, W.branch(base), 5)
    a2 = W.branch(a1)
    gt0 = a1.goal_trait.copy()
    W.ABL_GOALS = 1
    days(W, a1, 1)
    W.ABL_GOALS = 0
    days(W, a2, 1)
    st0 = str(base.rng.bit_generator.state)
    W._goal_derange(base)
    res["goals: the derangement draws nothing from the main stream; one school day leaves goal_trait untouched"] = (
        str(base.rng.bit_generator.state) == st0 and np.array_equal(a1.goal_trait, gt0)
        and np.array_equal(a2.goal_trait, gt0))
    res["goals: (control) one school day: the switch changes who explains (help or theta differ)"] = (
        not np.array_equal(a1.theta, a2.theta) or not np.array_equal(a1.help_given_year + a1.help_given,
                                                                     a2.help_given_year + a2.help_given))
    return {k: bool(v) for k, v in res.items()}


def main():
    if sys.argv[1] == "--one":
        a = sys.argv[2:]
        ex = lambda x: "" if x == "-" else x  # noqa: E731
        print(one(a[0], ex(a[1]), a[2], a[3], ex(a[4]), a[5]))
        return 0
    if sys.argv[1] == "--direct":
        fails = 0
        for k, v in direct().items():
            fails += not v
            print(("PASS " if v else "FAIL ") + k, flush=True)
        return 1 if fails else 0
    ref = Path(sys.argv[1]).resolve()
    quick = "--quick" in sys.argv
    import subprocess
    d3 = subprocess.run(["nice", "-n", "19", sys.executable, str(Path(__file__).resolve()), "--direct"],
                        capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"})
    new = WM / "world.py"
    lines, fails = [], 0

    def chk(name, a, b, same=True):
        nonlocal fails
        ok = (a == b) == same and not a.startswith(("RAISES", "NO OUTPUT")) and not b.startswith(("RAISES", "NO OUTPUT"))
        fails += not ok
        lines.append(f"{'PASS' if ok else 'FAIL'} {name}: {'IDENTICAL' if a == b else 'DIFFERENT'} "
                     f"(want {'identical' if same else 'different'}) | {a[:20]} | {b[:20]}")
        print(lines[-1], flush=True)

    n, dd = 500, 200
    base = run(new, "", n, dd, "disc")
    chk("D1 defaults N 500 seed 0, with discussion", base, run(ref, "", n, dd, "disc"))
    chk("D1 defaults N 500 seed 1, with discussion", run(new, "", n, dd, "disc", 1), run(ref, "", n, dd, "disc", 1))
    chk("D1 harness flags N 500, with discussion", run(new, H, n, dd, "disc"), run(ref, H, n, dd, "disc"))
    chk("D1 c2 stack N 500", run(new, C2, n, dd), run(ref, C2, n, dd))
    if not quick:
        chk("D1 defaults full size N 1500 seed 0, with discussion", run(new, "", 1500, dd, "disc"),
            run(ref, "", 1500, dd, "disc"))
    for nm, ov in OLD.items():
        chk(f"D1 old arm reproduces: {nm} ({ov})", run(new, ov, n, dd, "disc"), run(ref, ov, n, dd, "disc"))
    for nm in [a for a in OLD if a != "no_task_class"]:
        chk(f"D2 fixed arm changes the world: {nm}", run(new, arm_ov(nm), n, dd, "disc"), base, same=False)
    for sw in ("ABL_MIS", "ABL_BELONGING", "ABL_PEERS", "ABL_GOALS"):
        chk(f"D2 switch alone changes the world: {sw} 1", run(new, f"{sw}=1", n, dd, "disc"), base, same=False)
    chk("D2 ABL_TASK_CLASS 1 alone leaves school days unchanged (rich_score is harness-only; D3 tests it)",
        run(new, "ABL_TASK_CLASS=1", n, dd, "disc"), base)
    d3l = [x for x in d3.stdout.splitlines() if x.startswith(("PASS", "FAIL"))]
    for x in d3l:
        print("D3 " + x)
    d3f = sum(x.startswith("FAIL") for x in d3l) + (d3.returncode != 0)
    print(f"{len(lines) - fails} of {len(lines)} passed (D1, D2); D3 {len(d3l) - d3f} of {len(d3l)} passed")
    return 1 if fails or d3f or not d3l else 0


if __name__ == "__main__":
    sys.exit(main())
