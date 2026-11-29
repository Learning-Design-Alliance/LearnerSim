"""Tests for world.py's ablation switches (11 Nov 2026; calib-ablation patch; out/audit/ablation-specs-2026-11-11.md).

Each check runs one world in a fresh interpreter (nice 19, one thread): build plus DAYS school days at N learners, then
a sha256 over every World field (every numpy Generator's state, nested lists and dicts, scalars), the hash pattern of
reviews/tgreg-amend-calc/ident2.py. Optional extras run on a branch after the days: one discussion round of
patterns.m1_m2_discussion (discussion learning lives only in harness branches). A check compares two such hashes.

  T1-T3  OFF IDENTITY: the patched world.py at its defaults equals the reference world.py (the commit before the
         switches) at the defaults, on the c2 stack, and on the harness flags, including discussion.
  T4     OLD ARMS REPRODUCE: GOAL_SCALE 0, REFUTE 0 + SC_REF 0, KC_HALF 1e6, C_COUPLING 0.0, the old no_belonging, each
         patched vs reference.
  T5     EQUIVALENCES (the switch does what it says):
         ABL_GROWTH_COUP 1 == rival_coupling_cc.install GC 0 on the reference (rate_g, install's own field, excluded);
         ABL_ANCHOR 1 == install AE 0; ABL_GROWTH_COUP 1 + ABL_ANCHOR 2 == C_COUPLING 0.0 (M excluded: it is the only
         place C enters besides limit and anchors); the four GOAL_SCALE_* at 0 == GOAL_SCALE 0; REFUTE_TEACH 0 +
         REFUTE_DISC 0 == REFUTE 0 (with discussion).
  T6     EACH SWITCH CHANGES SOMETHING (a switch that changes nothing is not a switch): every isolated arm differs from
         the base.
  T7     DIRECT ASSERTIONS in one process: ABL_GROWTH_COUP 1 makes limit() equal k_tilde exactly after build and after
         days; ABL_ANCHOR 1 gives zero between-learner variance with the unpatched mean; NO_DECAY 1 leaves theta, fam
         and half unchanged across decay_to over the summer, while the base loses recall there; SPILL now reaches mis_set
         through an OVERRIDE (the frozen default argument is gone).

    python3 traces/ablation_switch_tests.py <reference world.py> [N] [DAYS]  -> prints one line per check, exit 1 on a fail
    python3 traces/ablation_switch_tests.py --one <world.py> <OVERRIDE> <N> <DAYS> <extras> <exclude> [<rc cfg json>]

No corpus is read; no target value or band is read; spent seed 0 only.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

WM = Path(__file__).resolve().parent.parent
SEED = 0
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1"
OLD_BEL = "IDC=0.0,BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0"


def feed(h, k, v):
    import numpy as np
    if isinstance(v, np.ndarray):
        h.update(k.encode()); h.update(str(v.dtype).encode()); h.update(str(v.shape).encode())
        h.update(np.ascontiguousarray(v).tobytes())
    elif isinstance(v, np.random.Generator):
        h.update((k + str(v.bit_generator.state)).encode())
    elif isinstance(v, (np.generic, int, float, bool, str)) or v is None:
        h.update(f"{k}={v!r}".encode())
    elif isinstance(v, dict):
        for kk in sorted(v, key=str):
            feed(h, f"{k}.{kk}", v[kk])
    elif isinstance(v, (list, tuple)):
        h.update(f"{k}:len{len(v)}".encode())
        for i, a in enumerate(v):
            feed(h, f"{k}[{i}]", a)
    else:
        h.update(f"{k}:{type(v).__name__}".encode())


def one(path, ov, n, days, extras, exclude, rc=None):
    os.environ["OVERRIDE"] = ov
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    spec = importlib.util.spec_from_file_location("world", path)
    W = importlib.util.module_from_spec(spec)
    sys.modules["world"] = W
    spec.loader.exec_module(W)
    W.N_LEARNERS = int(n)
    if rc:
        import rival_coupling_cc as RC
        W2, _ = RC.install({**json.loads(rc), "N": int(n)})
        assert W2 is W
    h = hashlib.sha256()
    try:
        w = W.build(SEED)
        for _ in range(int(days)):
            if w.day == W.SUMMER_AT:
                W.decay_to(w, W.calendar(w.day))
            W.school_day(w)
        if "disc" in extras:
            import patterns as P
            feed(h, "m1m2", P.m1_m2_discussion(w))
    except Exception as e:  # a raised exception hashes as its message
        return "RAISES " + type(e).__name__ + ": " + str(e)
    for k in sorted(set(vars(w)) - set(filter(None, exclude.split(",")))):
        feed(h, k, getattr(w, k))
    return h.hexdigest()


def run(path, ov, n, days, extras="", exclude="", rc=None):
    cmd = ["nice", "-n", "19", sys.executable, str(Path(__file__).resolve()), "--one", str(path), ov, str(n), str(days),
           extras or "-", exclude or "-"] + ([json.dumps(rc)] if rc else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip().splitlines()
    return out[-1] if out else "NO OUTPUT " + r.stderr.strip()[-300:]


def direct(n, days):
    """T7, one process, the patched world.py (this checkout)."""
    import numpy as np
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    res = {}
    os.environ["OVERRIDE"] = "ABL_GROWTH_COUP=1"
    import world as W
    W.N_LEARNERS = n
    w = W.build(SEED)
    ok = np.array_equal(w.limit(), w.k_tilde)
    for _ in range(20):
        W.school_day(w)
    res["T7a GC: limit() == k_tilde after build and 20 days"] = bool(ok and np.array_equal(w.limit(), w.k_tilde))
    W.ABL_GROWTH_COUP = 0
    res["T7a' GC off: limit() != k_tilde"] = not np.array_equal(w.limit(), w.k_tilde)
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    L = w.limit()
    A0 = W.anchor_strength(w, ks, L)
    W.ABL_ANCHOR = 1
    A1 = W.anchor_strength(w, ks, L)
    W.ABL_ANCHOR = 2
    A2 = W.anchor_strength(w, ks, L)
    W.ABL_ANCHOR = 0
    res["T7b ANCHOR 1: zero between-learner variance, unpatched mean"] = bool(
        (A1 == A1[0]).all() and np.array_equal(A1[0], A0.mean(0)) and A0.var(0).max() > 0)
    res["T7b' ANCHOR 2: all zero"] = bool((A2 == 0).all())
    # NO_DECAY across the summer
    while w.day < W.SUMMER_AT:
        W.school_day(w)
    base = W.branch(w)
    th, fam, half = w.theta.copy(), w.fam.copy(), w.half.copy()
    W.NO_DECAY = 1
    W.decay_to(w, W.calendar(W.SUMMER_AT))
    W.NO_DECAY = 0
    res["T7c NO_DECAY: theta, fam, half unchanged over summer"] = bool(
        np.array_equal(w.theta, th) and np.array_equal(w.fam, fam) and np.array_equal(w.half, half)
        and w.decay_cal == W.calendar(W.SUMMER_AT))
    W.decay_to(base, W.calendar(W.SUMMER_AT))
    res["T7c' base: summer lowers recall"] = bool((base.theta < th - 1e-12).any())
    # SPILL reaches mis_set at call time
    every = np.arange(n)
    k = int(list(w.mis_comps)[0])
    b1, b2 = W.branch(w), W.branch(w)
    W.mis_set(b1, every, k, 0, np.zeros(n))
    old = W.SPILL
    W.SPILL = 0.0
    W.mis_set(b2, every, k, 0, np.zeros(n))
    W.SPILL = old
    j = w.prim_of[k]
    res["T7d SPILL read at call time"] = bool(not np.array_equal(b1.prim[:, j, 1], b2.prim[:, j, 1])
                                            and np.array_equal(b2.prim[:, j, 1], w.prim[:, j, 1]))
    return res


def main():
    if sys.argv[1] == "--one":
        a = sys.argv[2:]
        ex = lambda x: "" if x == "-" else x  # noqa: E731
        print(one(a[0], a[1], a[2], a[3], ex(a[4]), ex(a[5]), a[6] if len(a) > 6 else None))
        return 0
    if sys.argv[1] == "--direct":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
        for k, v in direct(n, 0).items():
            print(("PASS " if v else "FAIL ") + k)
        return 0
    ref = Path(sys.argv[1]).resolve()
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    days = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    new = WM / "world.py"
    lines, fails = [], 0

    def chk(name, a, b, same=True):
        nonlocal fails
        ok = (a == b) == same and not a.startswith(("RAISES", "NO OUTPUT")) and not b.startswith(("RAISES", "NO OUTPUT"))
        fails += not ok
        lines.append(f"{'PASS' if ok else 'FAIL'} {name}: {'IDENTICAL' if a == b else 'DIFFERENT'} "
                     f"(want {'identical' if same else 'different'}) | {a[:20]} | {b[:20]}")
        print(lines[-1], flush=True)

    base = run(new, "", n, days, "disc")
    chk("T1 defaults, with discussion", base, run(ref, "", n, days, "disc"))
    chk("T2 c2 stack", run(new, C2, n, days), run(ref, C2, n, days))
    chk("T3 harness flags, with discussion", run(new, H, n, days, "disc"), run(ref, H, n, days, "disc"))
    for nm, ov, ex in (("GOAL_SCALE 0", "GOAL_SCALE=0.0", ""), ("REFUTE 0 + SC_REF 0", "REFUTE=0.0,SC_REF=0.0", "disc"),
                       ("KC_HALF 1e6", "KC_HALF=1000000.0", ""), ("C_COUPLING 0.0", "C_COUPLING=0.0", ""),
                       ("old no_belonging", OLD_BEL, "")):
        chk(f"T4 old arm reproduces: {nm}", run(new, ov, n, days, ex), run(ref, ov, n, days, ex))
    gc = run(new, "ABL_GROWTH_COUP=1", n, days, "", "rate_g")
    chk("T5 ABL_GROWTH_COUP 1 == install GC 0", gc, run(ref, "", n, days, "", "rate_g", {"GC": 0}))
    ae = run(new, "ABL_ANCHOR=1", n, days, "", "rate_g")
    chk("T5 ABL_ANCHOR 1 == install AE 0", ae, run(ref, "", n, days, "", "rate_g", {"AE": 0}))
    chk("T5 ABL_GROWTH_COUP 1 + ABL_ANCHOR 2 == C_COUPLING 0.0 (M excluded)",
        run(new, "ABL_GROWTH_COUP=1,ABL_ANCHOR=2", n, days, "", "M"), run(ref, "C_COUPLING=0.0", n, days, "", "M"))
    chk("T5 four GOAL_SCALE_* 0 == GOAL_SCALE 0",
        run(new, "GOAL_SCALE_GB=0.0,GOAL_SCALE_HSG=0.0,GOAL_SCALE_Q=0.0,GOAL_SCALE_VIS=0.0", n, days),
        run(ref, "GOAL_SCALE=0.0", n, days))
    chk("T5 REFUTE_TEACH 0 + REFUTE_DISC 0 == REFUTE 0 (with discussion)",
        run(new, "REFUTE_TEACH=0.0,REFUTE_DISC=0.0", n, days, "disc"), run(ref, "REFUTE=0.0", n, days, "disc"))
    for nm, ov, ex in (("ABL_GROWTH_COUP 1", "ABL_GROWTH_COUP=1", "disc"), ("ABL_ANCHOR 1", "ABL_ANCHOR=1", "disc"),
                       ("ABL_ANCHOR 2", "ABL_ANCHOR=2", "disc"), ("GOAL_SCALE_GB 0", "GOAL_SCALE_GB=0.0", "disc"),
                       ("GOAL_SCALE_HSG 0", "GOAL_SCALE_HSG=0.0", "disc"), ("GOAL_SCALE_Q 0", "GOAL_SCALE_Q=0.0", "disc"),
                       ("REFUTE_TEACH 0", "REFUTE_TEACH=0.0", "disc"), ("REFUTE_DISC 0", "REFUTE_DISC=0.0", "disc"),
                       ("NO_DECAY 1", "NO_DECAY=1", "disc"), ("isolated no_belonging (no IDC)",
                                                              OLD_BEL.replace("IDC=0.0,", ""), "disc")):
        chk(f"T6 {nm} changes the world", run(new, ov, n, days, ex), base, same=False)
    print(f"{len(lines) - fails} of {len(lines)} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
