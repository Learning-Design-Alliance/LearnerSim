"""Tests for clean_switches.py: no-op bit-identity, build-time scope against mechanism_map.yaml, and that each switch
acts. Spent seed 0, N 200, 90 school days, one fresh interpreter per world (world.py is configured at import). python3 test_clean_switches.py"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clean_switches as CS  # noqa: E402
import mechanism_map as MM  # noqa: E402

N, DAYS = 200, 90  # first chunk discovery at N 200, seed 0: school day 55
CODE = r"""
import hashlib, json, sys
sys.path.insert(0, HERE)
import numpy as np
import world as W
import clean_switches as CS
before = {k: repr(v) for k, v in vars(W).items() if k.isupper() and not callable(v)}
mode, name, N, DAYS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if mode != "base":
    CS.install(name, W, on=(mode == "on"))
after = {k: repr(v) for k, v in vars(W).items() if k.isupper() and not callable(v)}
W.N_LEARNERS = N
def snap(w):
    out = {}
    for k, v in sorted(vars(w).items()):
        if k in ('log', 'rng') or k.startswith('_'):
            continue
        if isinstance(v, np.random.Generator):
            out[k] = hashlib.sha1(repr(v.bit_generator.state).encode()).hexdigest()[:12]
            continue
        try:
            a = np.asarray(v)
            out[k] = hashlib.sha1(a.tobytes() if a.dtype != object else repr(v).encode()).hexdigest()[:12]
        except Exception:
            out[k] = hashlib.sha1(repr(v).encode()).hexdigest()[:12]
    return out
w = W.build(0)
s_build, r_build = snap(w), repr(w.rng.bit_generator.state['state'])
lesson2 = None
for _ in range(DAYS):
    W.school_day(w)
    if lesson2 is None and w.day - 1 == W.DAYS_PER_COMP:  # the second lesson: the first has no anchors (A 0)
        ks = [W.comp(d, 1) for d in W.TAUGHT]
        lesson2 = [float(w.half[:, ks].min()), float(w.half[:, ks].max())]
L = W.logs(w)
logh = hashlib.sha1(b''.join(np.asarray(L[k]).tobytes() for k in sorted(L))).hexdigest()[:12]
print(json.dumps({'changed': sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k)),
                  'build': s_build, 'r_build': r_build, 'days': snap(w), 'r_days': repr(w.rng.bit_generator.state['state']),
                  'log': logh, 'disc_any': bool(w.disc.any()), 'lesson2_half': lesson2,
                  'kc_half': W.KC_HALF}))
"""

_cache: dict = {}


def run(mode: str, name: str = "-") -> dict:
    key = (mode, name)
    if key not in _cache:
        env = {**os.environ, "OVERRIDE": "", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}
        p = subprocess.run(["nice", "-n", "15", sys.executable, "-c", f"HERE = {str(HERE)!r}\n" + CODE, mode, name,
                            str(N), str(DAYS)], capture_output=True, text=True, env=env, cwd=HERE)
        assert p.returncode == 0, p.stderr[-2000:]
        _cache[key] = json.loads(p.stdout.strip().splitlines()[-1])
    return _cache[key]


class CleanSwitches(unittest.TestCase):
    def test_noop_bit_identity(self):
        b = run("base")
        for name in CS.SWITCHES:
            r = run("on", name)
            self.assertEqual(r["changed"], [], name)
            for k in ("build", "r_build", "days", "r_days", "log"):
                self.assertEqual(r[k], b[k], (name, k))

    def test_build_time_scope(self):
        own = CS.owners()
        for name, sw in CS.SWITCHES.items():
            self.assertEqual(CS.scope_problems(name, own), [], name)
            r = run("off", name)
            self.assertEqual(r["changed"], sorted(sw["set"]), name)  # exactly its constants, nothing else

    # The build arrays a switch is documented to change at build (world.py): ABL_BELONGING 1 builds identity at its
    # cohort mean (world.py ABL_BELONGING comment, build); ABL_MIS 1 creates no fragment at build, the draw still made.
    # Every other switch changes no build array. The draw stream is aligned for all of them.
    BUILD_FIELDS = {"no_belonging": ["ident"], "no_belonging_reads": ["ident"], "no_misconceptions": ["prim", "prim_peak"]}

    def test_draw_aligned_at_build(self):
        b = run("base")
        self.assertLessEqual(set(self.BUILD_FIELDS), set(CS.SWITCHES))
        for name in CS.SWITCHES:
            r = run("off", name)
            self.assertEqual(r["r_build"], b["r_build"], name)  # the build's random stream is aligned
            diff = sorted(k for k in set(b["build"]) | set(r["build"]) if r["build"].get(k) != b["build"].get(k))
            self.assertEqual(diff, self.BUILD_FIELDS.get(name, []), name)  # exactly its documented build fields

    def test_each_switch_acts(self):
        b = run("base")
        self.assertTrue(b["disc_any"])
        self.assertFalse(run("off", "no_chunks")["disc_any"])
        lo, hi = run("off", "no_lesson_attachment")["lesson2_half"]
        self.assertEqual((lo, hi), (b["kc_half"], b["kc_half"]))
        self.assertNotEqual(b["lesson2_half"][0], b["lesson2_half"][1])
        self.assertNotEqual(run("off", "no_item_memory")["log"], b["log"])
        for name in ("no_goals", "no_forgetting", "no_teacher_refute", "no_belonging"):  # the landed switches' arms
            self.assertNotEqual(run("off", name)["days"], b["days"], name)
        self.assertNotEqual(run("off", "no_forgetting")["days"]["theta"], b["days"]["theta"])

    def test_mechanism_map_lists_and_scopes_them(self):
        M = MM.load_map()
        specs = MM.ablation_specs(M)
        facts = MM.code_facts()
        consts, stmts, spans, funcs, sites, frozen = facts
        scope = MM.ablation_scope(M, consts, sites, frozen, spans)
        for name, sw in CS.SWITCHES.items():
            self.assertIn(name, specs)
            self.assertEqual(M["ablations"][name]["names"], [sw["mechanism"]])
            self.assertEqual(scope[name]["over_reach"], [], name)
            self.assertEqual(sorted(scope[name]["touches"]), [sw["mechanism"]], name)
        ae = M["ablations"]["no_anchor_encoding"]
        self.assertEqual(ae["names"][0], "lesson-attachment")
        self.assertTrue(ae.get("partial"))
        self.assertEqual(scope["no_anchor_encoding"]["over_reach"], [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
