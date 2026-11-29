"""Tests for row-222 switches (world.py, constants below ABL_GOALS; pre-registration diag/row222.py):
scale-1 and default-off bit-identity, the log draws nothing, each switch acts on its own term, the explain draw's
closed forms, and the main stream untouched by the explain stream. Spent seed 0, N 150, 40 school days, one fresh
interpreter per world. python3 test_switches.py"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

N, DAYS = 150, 40
CODE = r"""
import hashlib, json, sys
sys.path.insert(0, HERE)
import numpy as np
import world as W
sets = json.loads(sys.argv[1])
for k, v in sets.items():
    setattr(W, k, type(getattr(W, k))(v))
    assert getattr(W, k) == type(getattr(W, k))(v)
W.N_LEARNERS = int(sys.argv[2])
w = W.build(0)
r_build = repr(w.rng.bit_generator.state['state'])
aes = []
for _ in range(int(sys.argv[3])):
    W.school_day(w)
    aes.append(w.ae.copy())
h = {}
for k, v in sorted(vars(w).items()):
    if k in ('log', 'rng') or k.startswith('_'):
        continue
    if isinstance(v, np.random.Generator):
        h[k] = hashlib.sha1(repr(v.bit_generator.state).encode()).hexdigest()[:12]
        continue
    try:
        a = np.asarray(v)
        h[k] = hashlib.sha1(a.tobytes() if a.dtype != object else repr(v).encode()).hexdigest()[:12]
    except Exception:
        h[k] = hashlib.sha1(repr(v).encode()).hexdigest()[:12]
lg = getattr(w, '_explain_log', None)
T = list(W.TAUGHT)
g = w.goal_trait + w.goal_state
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
print(json.dumps({'days': h, 'r_build': r_build, 'r_days': repr(w.rng.bit_generator.state['state']),
                  'n_log': int(sum(len(x) for x in lg)) if lg else 0,
                  'share': float(np.vstack(lg)[:, 0].mean()) if lg else None,
                  'ae': hashlib.sha1(np.asarray(aes).tobytes()).hexdigest()[:12],
                  'r_ae_map': c(w.ae, g[:, T, W.MAP].mean(1))}))
"""
_cache: dict = {}


def run(sets: dict) -> dict:
    key = json.dumps(sets, sort_keys=True)
    if key not in _cache:
        env = {**os.environ, "OVERRIDE": "", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}
        p = subprocess.run(["nice", "-n", "15", sys.executable, "-c", f"HERE = {str(HERE)!r}\n" + CODE, key, str(N),
                            str(DAYS)], capture_output=True, text=True, env=env, cwd=HERE)
        assert p.returncode == 0, p.stderr[-2000:]
        _cache[key] = json.loads(p.stdout.strip().splitlines()[-1])
    return _cache[key]


SCALES1 = {"AE_GOAL_SCALE": 1.0, "AE_INT_SCALE": 1.0, "AE_EFF_SCALE": 1.0, "AE_AUT_SCALE": 1.0,
           "EXPLAIN_GOAL_SCALE": 1.0, "GOAL_SCALE_GB": 1.0, "AE_SRC": 0, "AE_PAP": 0, "AE_INT": 0, "AE_EFF": 0,
           "AE_AUT": 0, "EXPLAIN_PROB": 0}


class Row222Switches(unittest.TestCase):
    def test_scale1_is_base(self):
        b, s = run({}), run(SCALES1)
        for k in ("days", "r_days", "ae"):
            self.assertEqual(s[k], b[k], k)

    def test_log_draws_nothing(self):
        b, lg = run({}), run({"EXPLAIN_LOG": 1})
        for k in ("days", "r_days", "ae"):
            self.assertEqual(lg[k], b[k], k)
        self.assertGreater(lg["n_log"], 0)

    def test_weight_without_switch_does_nothing(self):
        b = run({})
        for k in ("AE_MAP_W", "AE_PAP_W", "AE_INT_W", "AE_EFF_W", "AE_AUT_W", "EXPLAIN_PAP_W", "EXPLAIN_RATE", "AE_SD_REF"):
            self.assertEqual(run({k: 0.3})["days"], b["days"], k)  # prior weights are read only under their switch

    def test_each_switch_acts(self):
        b = run({})
        for sw in ("AE_SRC", "AE_PAP", "AE_INT", "AE_EFF", "AE_AUT"):
            r = run({sw: 1})
            self.assertNotEqual(r["ae"], b["ae"], sw)
            self.assertEqual(r["r_build"], b["r_build"], sw)  # nothing at build
        for sets in ({"AE_GOAL_SCALE": 0.5}, {"AE_INT": 1, "AE_INT_SCALE": 2.0}, {"AE_EFF": 1, "AE_EFF_SCALE": 0.0}):
            self.assertNotEqual(run(sets)["ae"], run({k: v for k, v in sets.items() if "SCALE" not in k})["ae"], sets)
        self.assertLess(run({"AE_SRC": 1})["r_ae_map"], b["r_ae_map"])
        for sets in ({"EXPLAIN_PROB": 1}, {"EXPLAIN_GOAL_SCALE": 0.0}, {"GOAL_SCALE_GB": 0.0}):
            self.assertNotEqual(run(sets)["days"]["theta"], b["days"]["theta"], sets)  # who explains learns

    def test_no_goals_needs_no_patch(self):
        """GOAL_SCALE_GB 0 alone puts engagement's goal term at its cohort mean exactly as ABL_GOALS 1 does (the AE
        statistic), and leaves who explains to the constant rate."""
        a, b = run({"GOAL_SCALE_GB": 0.0, "EXPLAIN_GOAL_SCALE": 1.0}), run({"GOAL_SCALE_GB": 0.0, "ABL_GOALS": 1})
        self.assertNotEqual(a["days"], run({})["days"])
        self.assertTrue(abs(a["r_ae_map"]) < run({})["r_ae_map"])
        self.assertTrue(abs(b["r_ae_map"]) < run({})["r_ae_map"])


class ExplainDraw(unittest.TestCase):
    """Closed forms of world._explain_draw on a built world (N 2000), with goals set by hand."""

    @classmethod
    def setUpClass(cls):
        import world as W
        cls.W = W
        W.N_LEARNERS = 2000
        cls.w = W.build(0)

    def _draw(self, s, prob, gm, gp):
        W, w = self.W, self.w
        n = len(gm)
        w.goal_trait[:, 0, W.MAP], w.goal_trait[:, 0, W.PAP] = gm, gp
        w.goal_state[:, 0, :] = 0
        old = W.EXPLAIN_PROB
        W.EXPLAIN_PROB = prob
        try:
            w.__dict__.pop("_explain_rng", None)
            best = np.arange(n)
            out = W._explain_draw(w, best, 0, np.ones(n, bool), W.goals(w, best, 0), s)
        finally:
            W.EXPLAIN_PROB = old
        return out

    def test_gate_and_rate(self):
        W = self.W
        rng = np.random.default_rng(1)
        gm, gp = rng.normal(size=2000), rng.normal(size=2000)
        e1 = self._draw(1.0, 0, gm, gp)
        self.assertTrue(np.array_equal(e1, gm > 0))  # s 1: the gate
        e0 = self._draw(0.0, 0, gm, gp)
        se = np.sqrt(W.EXPLAIN_RATE * (1 - W.EXPLAIN_RATE) / 2000)
        self.assertLess(abs(e0.mean() - W.EXPLAIN_RATE), 4 * se)  # s 0: the constant rate, no goal dependence
        self.assertLess(abs(e0[gm > 0].mean() - e0[gm <= 0].mean()), 0.1)
        eh = self._draw(0.5, 0, gm, gp)
        self.assertLess(abs(eh[gm > 0].mean() - (0.5 + 0.5 * W.EXPLAIN_RATE)), 0.06)

    def test_probability_form(self):
        W = self.W
        rng = np.random.default_rng(2)
        gm, gp = rng.normal(size=2000), rng.normal(size=2000)
        e = self._draw(1.0, 1, gm, gp)
        self.assertLess(e[gp > 1].mean(), e[gp < -1].mean())  # performance-approach lowers it
        self.assertLess(abs(e[gm > 0].mean() - e[gm <= 0].mean()), 0.08)  # no mastery term
        z = (gp - gp.mean()) / gp.std()
        lo = np.log(W.EXPLAIN_RATE / (1 - W.EXPLAIN_RATE)) - W.EXPLAIN_PAP_W * z
        self.assertLess(abs(e.mean() - (1 / (1 + np.exp(-lo))).mean()), 0.04)
        e0 = self._draw(0.0, 1, gm, gp)  # scale 0: the constant rate
        self.assertLess(abs(e0[gp > 1].mean() - e0[gp < -1].mean()), 0.12)


if __name__ == "__main__":
    unittest.main(verbosity=1)
