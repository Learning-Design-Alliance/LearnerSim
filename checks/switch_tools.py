"""Shared by the tests of a defect fix that sits behind a switch of world.py (test_recall_split.py, test_lesson_keeps_half.py,
test_explain_each.py, test_elim_own_only.py): the code before the switch, copies of the code with a fault planted, a byte-for-byte reading
of a run, and a planted random stream. Nothing is written to disk.
"""
import subprocess
import sys
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
WORLD = ROOT / "model" / "world.py"


def module(name, src):
    """world.py's source src as a module of its own, compiled in memory."""
    m = types.ModuleType(name)
    m.__file__ = str(WORLD)
    sys.modules[name] = m  # dataclasses look their module up
    exec(compile(src, f"<{name}>", "exec"), m.__dict__)
    return m


def before(switch):
    """world.py as it was before the commit that added the switch (HEAD while that is not committed)."""
    def git(*a):
        return subprocess.check_output(["git", *a], cwd=ROOT, text=True)
    add = git("log", "-S", f"\n{switch} = 0\n", "--format=%H", "--", "model/world.py").split()
    src = git("show", f"{add[-1] + '~1' if add else 'HEAD'}:model/world.py")
    assert switch not in src, f"the code compared with already has {switch}"
    return module(f"world_before_{switch.lower()}", src)


def planted(name, *swaps):
    """Today's world.py with each (old, new, how many times old occurs) replaced; with no swap, an exact copy."""
    src = WORLD.read_text()
    for old, new, times in swaps:
        assert src.count(old) == times, f"{name}: {src.count(old)} places, not {times}: {old!r}"
        src = src.replace(old, new)
    return module("world_" + "".join(c if c.isalnum() else "_" for c in name), src)


def state(w):
    """Every array of a world, its log and its main random stream, as bytes."""
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    return out | {"rng": repr(w.rng.bit_generator.state)}


def days(M, n=300, start=0, count=12, **settings):
    """The state of a world of n learners after count school days from day start, at these settings of M."""
    keep = {k: getattr(M, k) for k in settings} | {"N_LEARNERS": M.N_LEARNERS}
    vars(M).update(settings, N_LEARNERS=n)
    try:
        w = M.build(0)
        w.day = start
        for _ in range(count):
            M.school_day(w)
    finally:
        vars(M).update(keep)
    return state(w)


class Script:
    """A stand-in for the main stream: each random(n) call returns the next planted value, .999 past their end."""

    def __init__(self, *values):
        self.values, self.calls = list(values), 0

    def random(self, size=None):
        v = self.values[self.calls] if self.calls < len(self.values) else .999
        self.calls += 1
        assert np.ndim(v) == 0 or np.shape(v) == (size,), f"a draw of {size} where {np.shape(v)} were planned"
        return np.full(() if size is None else (size,), v, float)

    def normal(self, loc=0., scale=1., size=None):
        return np.zeros(size)

    def uniform(self, lo, hi, size=None):
        return np.full(size, (lo + hi) / 2)

    def integers(self, lo, hi, size=None):
        return np.full(size, lo)

    def geometric(self, p, size=None):
        return np.ones(size, int)


def catches(tests, M):
    """The names of the tests that fail on module M."""
    out = []
    for t in tests:
        try:
            t(M)
        except AssertionError:
            out.append(t.__name__)
    return out


def faults_caught(tests, faults):
    """Every planted fault fails at least one test, and an unchanged copy fails none. faults: {name: swaps}."""
    assert not catches(tests, planted("unchanged")), "the unchanged copy fails"
    for name, swaps in faults.items():
        by = catches(tests, planted(name, *swaps))
        assert by, f"no test catches: {name}"
        print(f"  {name}: caught by {', '.join(by)}")
