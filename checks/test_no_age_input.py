#!/usr/bin/env python3
"""NO_AGE_INPUT (world.py; LearnerSim #342, the age-development rival "no age dependence beyond capacity").

Invariants of the switch, on the real code path:
  1. age(): off, 8.5 + 2 cycle + day / 180; on, the cycle term is dropped, so every cycle reads cycle 0's ages.
  2. puberty() and peer_weight() on read only the day within the cycle (never the cycle), and equal their off values
     at cycle 0; with adolescence off both are their constants (0 and 1) either way.
  3. capacity does not read the switch: it grows with cycle on and off alike.
  4. Built worlds: at AGE_CYCLES 0 the switch leaves the state after 40 school days byte-identical (it acts only past
     cycle 0); with AGE_CYCLES 1 it changes the state of the year read (it is not a no-op where it should act).

    python3 checks/test_no_age_input.py      # exit 1 if any test fails (Hypothesis, derandomized)

Needs `hypothesis` (checks/requirements-spec.txt). Spent seed 0. Prints pass or fail only; reads no target.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import traceback
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import world as W  # noqa: E402

SET = settings(max_examples=60, deadline=None, derandomize=True, database=None,
               suppress_health_check=[HealthCheck.too_slow])
TOL = 1e-12


def fake(cycle: int, day: int, adol: bool, onset, b=None):
    n = len(onset)
    return SimpleNamespace(cycle=cycle, day=day, adol=adol, onset=np.asarray(onset, float),
                           b=np.zeros(n) if b is None else np.asarray(b, float))


class Switch:
    def __init__(self, v):
        self.v = v

    def __enter__(self):
        self.old, W.NO_AGE_INPUT = W.NO_AGE_INPUT, self.v

    def __exit__(self, *a):
        W.NO_AGE_INPUT = self.old


cycles = st.integers(0, 5)
days = st.integers(0, W.SCHOOL_DAYS)
onsets = st.lists(st.floats(9.0, 15.0, allow_nan=False), min_size=1, max_size=8)


@SET
@given(cycles, days)
def test_age_drops_only_the_cycle(c, d):
    w = fake(c, d, True, [12.0])
    with Switch(0):
        off = W.age(w)
    with Switch(1):
        on = W.age(w)
        on0 = W.age(fake(0, d, True, [12.0]))
    assert abs(off - (8.5 + 2 * c + d / 180)) < TOL
    assert abs(on - (8.5 + d / 180)) < TOL and abs(on - on0) < TOL
    assert abs((off - on) - 2 * c) < TOL


@SET
@given(cycles, days, onsets)
def test_puberty_and_peer_weight_ignore_the_cycle(c, d, onset):
    W_N = W.N_LEARNERS
    W.N_LEARNERS = len(onset)  # puberty's and peer_weight's off-branch arrays are sized by N_LEARNERS
    try:
        with Switch(1):
            p, p0 = W.puberty(fake(c, d, True, onset)), W.puberty(fake(0, d, True, onset))
            q, q0 = W.peer_weight(fake(c, d, True, onset)), W.peer_weight(fake(0, d, True, onset))
            pn, qn = W.puberty(fake(c, d, False, onset)), W.peer_weight(fake(c, d, False, onset))
        with Switch(0):
            p_off0, q_off0 = W.puberty(fake(0, d, True, onset)), W.peer_weight(fake(0, d, True, onset))
            pn_off, qn_off = W.puberty(fake(c, d, False, onset)), W.peer_weight(fake(c, d, False, onset))
    finally:
        W.N_LEARNERS = W_N
    assert np.allclose(p, p0, rtol=0, atol=TOL) and np.allclose(q, q0, rtol=0, atol=TOL)
    assert np.allclose(p0, p_off0, rtol=0, atol=TOL) and np.allclose(q0, q_off0, rtol=0, atol=TOL)
    assert np.all(pn == 0) and np.all(pn_off == 0) and np.all(qn == 1) and np.all(qn_off == 1)
    assert np.all((p >= 0) & (p <= 1)) and np.all(q >= 0)


@SET
@given(cycles, days, st.floats(-3, 3, allow_nan=False))
def test_capacity_keeps_its_clock(c, d, b):
    w = fake(c, d, True, [12.0], b=[b])
    with Switch(0):
        off = W.World.capacity(w)
    with Switch(1):
        on = W.World.capacity(w)
        nxt = W.World.capacity(fake(c + 1, d, True, [12.0], b=[b]))
    assert np.allclose(off, on, rtol=0, atol=TOL)
    assert np.all(nxt > on)  # still grows across cycles under the rival


CODE = r"""
import hashlib, json, sys
sys.path.insert(0, sys.argv[1])
import numpy as np
import world as W
for k, v in json.loads(sys.argv[2]).items():
    setattr(W, k, type(getattr(W, k))(v))
W.N_LEARNERS = 150
w = W.build(0)
for _ in range(int(sys.argv[3])):
    W.school_day(w)
h = hashlib.sha256()
for k, v in sorted(vars(w).items()):
    if k in ('log', 'rng') or k.startswith('_') or isinstance(v, np.random.Generator) or callable(v):
        continue
    h.update(k.encode()); h.update(repr(np.asarray(v, dtype=object).tolist() if isinstance(v, np.ndarray) else v).encode())
print(h.hexdigest())
"""


def state_hash(sets: dict, n_days: int) -> str:
    env = dict(os.environ, OMP_NUM_THREADS="1", OVERRIDE="")
    out = subprocess.run([sys.executable, "-c", CODE, str(ROOT / "model"), json.dumps(sets), str(n_days)],
                         capture_output=True, text=True, env=env, check=True)
    return out.stdout.strip()


def test_off_and_within_cycle0_byte_identical():
    assert state_hash({"NO_AGE_INPUT": 0}, 40) == state_hash({"NO_AGE_INPUT": 1}, 40)


def test_acts_past_cycle0():
    base = {"AGE_CYCLES": 1, "V8_ADOL": 1}
    assert state_hash(dict(base, NO_AGE_INPUT=0), 5) != state_hash(dict(base, NO_AGE_INPUT=1), 5)


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    bad = 0
    for t in tests:
        try:
            t()
            print(f"pass  {t.__name__}")
        except Exception:
            bad += 1
            print(f"FAIL  {t.__name__}")
            traceback.print_exc()
    print(f"{len(tests) - bad} of {len(tests)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
