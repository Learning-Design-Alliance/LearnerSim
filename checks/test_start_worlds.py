#!/usr/bin/env python3
"""A design tried on a saved start classroom gives what it gives on one simulated for it (model/evaluator/start_worlds.py).

    python3 checks/test_start_worlds.py                                  # under a minute; exit 1 if any check fails
    python3 checks/test_start_worlds.py --only same --seeds 0-11,13-20 --worlds base,no_growth_coupling --full
    python3 checks/test_start_worlds.py --bench                          # one job three ways: alone, saving, loading

  SAME      each world and seed run three times in processes of their own: no folder, a first job that saves, a second
            that loads. Every learner's every outcome is the same, exactly. --full: 400 learners from the design's own
            start day (else 100 learners from day 46)
  USED      the second job did load: a saved classroom whose random stream is moved on by one draw gives another result
  KEY       it is the same in two processes, and moves with the seed, the day, a setting moved by one float, a function
            replaced by one with the same name, a value a function closes over, and a method replaced on World
  REFUSED   a school day that changes a module, or a module holding something the key cannot describe: nothing is saved

Outcomes are compared, never printed. Simulated learners on spent seeds only.
"""
from __future__ import annotations

import argparse
import json
import os
import pickle
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "model" / "evaluator"), str(ROOT / "model")]
FAILED = []


def check(name, ok, note=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAILED.append(name)


def child(world, seed, full):
    """One job's result, in this process (the world module is set up before it is first imported)."""
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    plan = C.compile_design(C.load_spec(str(ROOT / "model/evaluator/designs/a-spaced-retrieval.yaml")), levers)
    if not full:
        plan["run"]["n_learners"], plan["start"]["day"] = 100, 46
    t = time.perf_counter()
    r = E.run_component(plan, world, seed, levers)
    print(json.dumps(r, sort_keys=True))
    print(round(time.perf_counter() - t, 1), file=sys.stderr)


def job(world, seed, full, folder):
    env = {k: v for k, v in os.environ.items() if k != "EVALUATOR_WORLDS"}
    if folder:
        env["EVALUATOR_WORLDS"] = str(folder)
    p = subprocess.run([sys.executable, __file__, "--child", world, str(seed), str(int(full))], env=env, text=True,
                       capture_output=True)
    if p.returncode:
        raise SystemExit("a job failed: " + (p.stderr.strip().splitlines() or ["?"])[-1])
    return p.stdout, float(p.stderr.split()[-1]), "not shared" in p.stderr


def three(world, seed, full):
    with tempfile.TemporaryDirectory() as d:
        alone, t0, _ = job(world, seed, full, None)
        saving, t1, no = job(world, seed, full, d)
        files = list(Path(d).glob("*.pickle"))
        loading, t2, _ = job(world, seed, full, d)
        ok = alone == saving == loading and len(files) == 1 and not no
        return f"{world} seed {seed}", ok, f"{t0} s alone, {t1} s saving, {t2} s loading"


def same_results(worlds, seeds, full, jobs):
    with ThreadPoolExecutor(jobs) as ex:
        for r in ex.map(lambda a: three(*a, full), [(w, s) for w in worlds for s in seeds]):
            check(*r)


def used():
    with tempfile.TemporaryDirectory() as d:
        before = job("base", 0, False, d)[0]
        f = next(Path(d).glob("*.pickle"))
        w = pickle.loads(f.read_bytes())
        w.rng.random()
        f.write_bytes(pickle.dumps(w))
        check("a saved classroom is what the second job runs on", job("base", 0, False, d)[0] != before)


def keys():
    import world as W

    import start_worlds as SW
    k0 = SW.key(W, 0, 46)
    other = subprocess.run([sys.executable, "-c", f"import sys; sys.path[:0] = {sys.path[:2]!r}\n"
                            "import world as W, start_worlds as SW; print(SW.key(W, 0, 46))"],
                           capture_output=True, text=True).stdout.strip()
    # this process holds the same modules of the repository as that one
    check("the key is the same in another process, and on asking again", k0 == other == SW.key(W, 0, 46))
    import numpy as np
    got = {"seed": SW.key(W, 1, 46), "day": SW.key(W, 0, 47)}

    def moved(name, owner, attr, new):
        old = vars(owner)[attr]
        setattr(owner, attr, new)
        got[name] = SW.key(W, 0, 46)
        setattr(owner, attr, old)

    def limit(self):
        return self.k_tilde.copy()
    limit.__qualname__, limit.__module__ = W.World.limit.__qualname__, W.World.limit.__module__

    def goals(w, idx, d):
        return w.goal_trait[idx, d]
    goals.__module__ = "world"

    def closing(x):
        def goals(w, idx, d):
            return x * w.goal_trait[idx, d]
        return goals
    moved("a setting by one float", W, "KC_HALF", float(np.nextafter(W.KC_HALF, 1e9)))
    moved("a function", W, "goals", goals)
    moved("a value closed over", W, "goals", closing(1.0))
    moved("the same, another value", W, "goals", closing(2.0))
    moved("a method of World", W.World, "limit", limit)
    check("the key moves with each change", len({k0, *got.values()}) == len(got) + 1, ", ".join(got))
    check("and is back when the change is undone", SW.key(W, 0, 46) == k0)

    W.N_LEARNERS, day = 60, W.school_day
    with tempfile.TemporaryDirectory() as d:
        def counting(w, *a, **k):
            W.DAYS_SEEN = getattr(W, "DAYS_SEEN", 0) + 1
            return day(w, *a, **k)
        W.school_day = counting
        SW.start_world(W, 0, 2, d)
        W.school_day = day
        check("days that change a module: nothing is saved", not list(Path(d).glob("*.pickle")))
        W.ODD = iter([1])
        SW.start_world(W, 0, 2, d)
        del W.ODD
        check("a module the key cannot describe: nothing is saved", not list(Path(d).glob("*.pickle")))
        SW.start_world(W, 0, 2, d)
        check("and otherwise it is", len(list(Path(d).glob("*.pickle"))) == 1)


def numbers(s):
    out = []
    for part in s.split(","):
        lo, _, hi = part.partition("-")
        out += range(int(lo), int(hi or lo) + 1)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--child", nargs=3)
    ap.add_argument("--only", choices=["same", "used", "keys"])
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--worlds", default="base,no_growth_coupling,no_item_memory,kc_half_short")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--bench", action="store_true")
    a = ap.parse_args()
    if a.child:
        child(a.child[0], int(a.child[1]), a.child[2] == "1")
        return 0
    if a.bench:
        print("%s: %s" % three("base", 0, True)[::2])
        return 0
    if a.only in (None, "keys"):
        keys()
    if a.only in (None, "same"):
        same_results(a.worlds.split(","), numbers(a.seeds), a.full, a.jobs)
    if a.only in (None, "used"):
        used()
    print("FAILED: " + ", ".join(FAILED) if FAILED else "every check passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
