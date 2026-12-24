#!/usr/bin/env python3
"""A pattern run without the experiments nobody asked for gives every other statistic unchanged (model/patterns_keep.py).

    python3 checks/test_patterns_keep.py                       # under a minute; exit 1 if any check fails
    python3 checks/test_patterns_keep.py --runs --seeds 0-3    # whole runs too, full against kept (about 3 minutes each)

  ASIDE     on a small classroom, each experiment in EXPERIMENTS leaves the classroom and the module settings exactly as
            they were (every array, random stream, list and counter), and writes the statistics the table lists
  CALLS     read from the code: main() calls each experiment once, only to add its statistics, and nothing else in
            patterns.py or open_tasks.py calls one, except as NEEDS says
  INSTALL   only experiments nobody asked for are left out; asking for one that runs another keeps both
  CAN FAIL  an experiment that takes one draw from the classroom's own stream is caught
  RUNS      (--runs) with nothing but one statistic asked for, every statistic written equals the full run's exactly, and
            what is missing is what EXPERIMENTS lists; at the defaults, or at --set A=1,B=2

Statistics are compared, never printed. Simulated learners only.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import pickle
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
FAILED = []


def check(name, ok, note=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAILED.append(name)


def state(w, mods):
    """A hash of everything the classroom holds and of every plain setting of the modules."""
    h = hashlib.sha256()
    for k, v in sorted(vars(w).items()):
        h.update(k.encode())
        if isinstance(v, np.random.Generator):
            v = v.bit_generator.state
        h.update(v.tobytes() if isinstance(v, np.ndarray) and v.dtype != object else pickle.dumps(v))
    for m in mods:
        h.update(repr([(k, v) for k, v in sorted(vars(m).items())
                       if isinstance(v, (int, float, str, bool, tuple))]).encode())
    return h.hexdigest()


def aside():
    import open_tasks as O
    import patterns as P
    import patterns_keep as PK
    W = P.W
    W.N_LEARNERS = 100
    w = W.build(0)
    for day in (0, W.SCHOOL_DAYS - 25):  # ten days of the first weeks, then ten near the end: the calendar is moved on, so
        w.day = day                      # that the experiments that run to the year's end are short
        for _ in range(10):
            W.school_day(w)
    pre, mods = W.test_score(W.branch(w), W.MATHS), (W, P, O)
    args = {"n2_board": [(pre,)], "z1_src": [(s,) for s in P.Z1_SHIFTS], "open_tasks.run": [(0,)]}
    moved, wrong = [], []
    for name, keys in PK.EXPERIMENTS.items():
        f, got, before = getattr(*PK.place(P, O, name)), set(), state(w, mods)
        for a in args.get(name, [()]):
            got |= set(f(w, *a))
        moved += [name] if state(w, mods) != before else []
        wrong += [name] if got != set(keys) else []
    check("each experiment leaves the classroom as it was", not moved, f"{len(PK.EXPERIMENTS)} experiments {moved}")
    check("each writes the statistics listed", not wrong, str(wrong or ""))
    before = state(w, mods)
    w.rng.random()
    check("one draw from the classroom's stream is caught", state(w, mods) != before)

    saved = {name: getattr(*PK.place(P, O, name)) for name in PK.EXPERIMENTS}

    def left(keep):
        try:
            return set(PK.install(P, O, keep))
        finally:
            for name, f in saved.items():
                mod, fn = PK.place(P, O, name)
                setattr(mod, fn, f)
    every = set(PK.EXPERIMENTS)
    ok = left(["P13_summer_loss"]) == every and left(["AT5_top"]) == every - {"at5_mindset"}
    ok &= left(["Z1_hint_test_src2"]) == every - {"z1_src", "z1_ai_arms"}
    ok &= left([k for ks in PK.EXPERIMENTS.values() for k in ks]) == set()
    check("only what nobody asked for is left out", ok)


def calls():
    import patterns_keep as PK
    names = {n for n in PK.EXPERIMENTS if "." not in n}
    found, added = {}, []
    for f in ast.parse((MODEL / "patterns.py").read_text()).body:
        for c in ast.walk(f):
            if isinstance(c, ast.Name) and c.id in names:
                found.setdefault(getattr(f, "name", "?"), []).append(c.id)
            if (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "update" and c.args
                    and isinstance(c.args[0], ast.Call)):
                g = c.args[0].func
                added.append(g.id if isinstance(g, ast.Name) else getattr(g, "attr", ""))
    ok = sorted(found.pop("main")) == sorted(names) and all(added.count(n) == 1 for n in names) and added.count("run") == 1
    check("main calls each experiment once, for its statistics", ok)
    check("no other function calls one, but those in NEEDS", {k: set(v) for k, v in found.items()} ==
          {k: {v} for k, v in PK.NEEDS.items()}, str(found))


def run(script, seed, sets, tag, **env):
    env = dict(os.environ, TAG=tag, OVERRIDE=",".join(["N_LEARNERS=400"] + [s for s in sets.split(",") if s]), **env)
    p = subprocess.run([sys.executable, script, "--seed", str(seed)], cwd=MODEL, env=env, capture_output=True, text=True)
    out = sorted((MODEL / "out").glob(f"patterns-*{tag}*seed{seed}.json"))
    if p.returncode or len(out) != 1:
        raise SystemExit(f"{script} failed: " + (p.stderr.strip().splitlines() or ["?"])[-1][:300])
    d = json.loads(out[0].read_text())
    out[0].unlink()
    return d


def same(a, b):
    if isinstance(a, float) and isinstance(b, float):
        return a == b and math.copysign(1, a) == math.copysign(1, b) or a != a and b != b
    if isinstance(a, (list, tuple)) and type(a) is type(b):
        return len(a) == len(b) and all(map(same, a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return type(a) is type(b) and a == b


def runs(seeds, sets):
    import patterns_keep as PK
    gone = {k for ks in PK.EXPERIMENTS.values() for k in ks}
    for s in seeds:
        tag = f"keepcheck{os.getpid()}"
        full = run("patterns.py", s, sets, tag + "f")
        kept = run("patterns_keep.py", s, sets, tag + "k", KEEP_KEYS="P13_summer_loss")
        a, b = full["stats"], kept["stats"]
        bad = [k for k in b if k not in a or not same(a[k], b[k])]
        ok = not bad and set(a) - set(b) == gone & set(a) and full["attempts"] == kept["attempts"]
        check(f"seed {s} {sets}".strip(), ok, f"{len(b)} statistics, {len(bad)} differ; {full['seconds']} s full, "
              f"{kept['seconds']} s kept")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--runs", action="store_true")
    ap.add_argument("--seeds", default="0-0")
    ap.add_argument("--set", default="")
    a = ap.parse_args()
    if a.runs:
        lo, hi = (int(x) for x in a.seeds.split("-"))
        runs(range(lo, hi + 1), a.set)
    else:
        calls()
        aside()
    print("FAILED: " + ", ".join(FAILED) if FAILED else "every check passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
