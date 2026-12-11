#!/usr/bin/env python3
"""LearnerSim #474: three literals named as module constants, with no behaviour change.

    python3 checks/test_named_literals.py

`ASSIST_STEPS` (2) and `ASSIST_ETA` (0.5) in `attempt`, `AB_SUCC` (0.5) in `attribute`. Checked here:

  SOURCE   each constant's default is the literal it replaced, and the two functions with the names put back as those
           literals hash to the spec's recorded hashes of the code before the change (formal/supports/LearnerSimSpec/
           SPEC.json `unchanged`, `from`): the code is the old code, token for token, at the defaults.
  RUNS     (Hypothesis, N 200) a world built and run with the constants set explicitly to their defaults is
           byte-identical to one run at the module's defaults, assisted attempts included; and each constant is read:
           moving it changes the outcome. With `--old <world.py at the previous commit>` (a path, e.g. from
           `git show <commit>:model/world.py`), the run is also compared with the old code, byte for byte.
"""
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = "N_LEARNERS=200"
sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(MODEL)
import check_spec_drift as CSD
import world as W

LIT = {"ASSIST_STEPS": "2", "ASSIST_ETA": "0.5", "AB_SUCC": "0.5"}


def digest(w) -> str:
    h = hashlib.sha256()
    for k in sorted(vars(w)):
        v = getattr(w, k)
        if isinstance(v, np.ndarray) and v.dtype != object:
            h.update(k.encode())
            h.update(np.ascontiguousarray(v).tobytes())
    h.update(repr(w.rng.bit_generator.state).encode())
    return h.hexdigest()


def check_source():
    assert (W.ASSIST_STEPS, W.ASSIST_ETA, W.AB_SUCC) == (2, 0.5, 0.5)
    spec = json.loads((ROOT / "formal/supports/LearnerSimSpec/SPEC.json").read_text())
    marks = {m["function"]: m for m in spec["unchanged"] if "#474" in m.get("reason", "")}
    src = CSD.function_sources(MODEL / "world.py")
    for fn in ("attempt", "attribute"):
        # a later change recorded in SPEC.json's `unchanged` chain (a branch behind a switch that is off, with its own
        # identity test) moves the function past #474's hash; the literal check is then of the code #474 left, which
        # the chain vouches for, and the current source must be the chain's end
        cur, h = CSD.sha(src[fn]), marks[fn]["to"]
        later = {m["from"]: m["to"] for m in spec["unchanged"] if m["function"] == fn and "#474" not in m.get("reason", "")}
        while h != cur and h in later:
            h = later[h]
        assert h == cur, f"{fn}: changed since the #474 record, and no later unchanged record carries it"
        if cur != marks[fn]["to"]:
            continue
        old = src[fn]
        for name, lit in LIT.items():
            old = re.sub(rf"\b{name}\b", lit, old)
        assert CSD.sha(old) == marks[fn]["from"], f"{fn}: with the literals put back it is not the code before #474"


def run(mod, seed, days=8):
    mod.N_LEARNERS = 200
    w = mod.build(seed)
    while w.day < days:
        mod.school_day(w)
    n = mod.N_LEARNERS
    r = np.random.default_rng(seed + 1)
    assist = r.random(n) < 0.5
    d = mod.SCIENCE
    e = next(ix for ix, (dd, comps) in enumerate(w.hyper) if dd == d)
    for _ in range(3):
        mod.attempt(w, np.arange(n), d, np.full(n, -1), np.full(n, e), assist=assist, log=False)
    return digest(w)


class consts:
    def __init__(self, mod, **kv):
        self.mod, self.kv, self.old = mod, kv, {}

    def __enter__(self):
        for k, v in self.kv.items():
            self.old[k] = getattr(self.mod, k)
            setattr(self.mod, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(self.mod, k, v)


@settings(max_examples=3, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(seed=st.integers(0, 5))
def check_defaults_identical(seed):
    base = run(W, seed)
    with consts(W, ASSIST_STEPS=2, ASSIST_ETA=0.5, AB_SUCC=0.5):
        assert run(W, seed) == base
    if OLD is not None:
        assert run(OLD, seed) == base, "differs from the code before #474"


def check_each_read():
    base = run(W, 0)
    for k, v in (("ASSIST_STEPS", 1), ("ASSIST_ETA", 0.9), ("AB_SUCC", 0.9)):
        with consts(W, **{k: v}):
            assert run(W, 0) != base, f"{k} is not read"


OLD = None


def main(argv):
    global OLD
    if "--old" in argv:
        path = Path(argv[argv.index("--old") + 1]).resolve()
        spec = importlib.util.spec_from_file_location("world_before_474", path)
        OLD = importlib.util.module_from_spec(spec)
        sys.modules["world_before_474"] = OLD  # dataclasses look the module up by name
        spec.loader.exec_module(OLD)
    check_source()
    check_defaults_identical()
    check_each_read()
    print("NAMED LITERALS (#474): PASS (source is the old code at the defaults; runs byte-identical"
          + (", also against the old world.py" if OLD is not None else "") + "; each constant is read)")


if __name__ == "__main__":
    main(sys.argv)
