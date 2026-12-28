"""Tests for evaluator/workarounds.py (spent seed 0, N 200, world.py at its defaults). python3 test_workarounds.py

(a) hints off leaves rapid guessing, goal-driven behaviours and attribution running (help_ok=False does not);
(b) the check copy is bit-identical to W.test_score, and the new check reads the world's item difficulties;
(c) the patched restudy writes item stability (W.restudy does not);
(d) the targeted lesson is bit-identical to W.lessons on the curriculum's lesson day, and touches only its learners."""
from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

os.environ["OVERRIDE"] = ""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402
import world as W  # noqa: E402
import workarounds as WA  # noqa: E402

W.N_LEARNERS = 200
WA.install_hints_switch(W)
_W0 = {}


def warm(day):
    """The seed-0 world advanced to `day` (cached), returned as a fresh branch."""
    if day not in _W0:
        w = W.build(0)
        while w.day < day:
            W.school_day(w)
        _W0[day] = w
    return W.branch(_W0[day])


def same(a, b):
    return all(np.array_equal(getattr(a, k), getattr(b, k)) for k in ("theta", "half", "fam", "fam_peak", "span", "prim",
                                                                      "last_prac", "stab", "last_seen")) \
        and a.rng.bit_generator.state == b.rng.bit_generator.state


def practise(w, reps=8, **kw):
    n = W.N_LEARNERS
    idx = np.arange(n)
    k = W.comp(W.MATHS, 1)  # taught (day 60: the second component's window)
    log0 = len(w.log["learner"])
    st = (w.helpless.copy(), w.beta.copy(), w.goal_state.copy(), w.last_attr.copy())
    for _ in range(reps):
        W.attempt(w, idx, W.MATHS, np.full(n, k), np.full(n, -1), log=True, **kw)
    L = {key: np.concatenate(v[log0:]) for key, v in w.log.items()}
    moved = [not np.array_equal(a, b) for a, b in zip(st, (w.helpless, w.beta, w.goal_state, w.last_attr))]
    return L, moved


class Hints(unittest.TestCase):
    def test_hints_off_keeps_disengagement_and_attribution(self):
        L_on, mv_on = practise(warm(60))
        L_off, mv_off = practise(warm(60), hints=False)
        L_ok, mv_ok = practise(warm(60), help_ok=False)
        def helped(L):  # gaming logs help code 2 (clicks to the answer), but it is scored wrong and learns nothing
            return int(((L["help"] > 0) & (L["behav"] != 1)).sum())
        self.assertGreater(helped(L_on), 0)                      # hints are there to remove
        self.assertEqual(helped(L_off), 0)                       # hints=False: nobody is helped
        self.assertEqual(helped(L_ok), 0)
        self.assertGreater(int((L_off["behav"] > 0).sum()), 0)   # gaming/careless/harvest/protest still run
        self.assertEqual(int((L_ok["behav"] > 0).sum()), 0)      # the defect: help_ok=False stops them
        self.assertGreater(int(L_off["guess"].sum()), int(L_ok["guess"].sum()))  # rapid guessing still runs
        self.assertTrue(all(mv_off))                             # attribution moves helplessness, beta, goals
        self.assertFalse(mv_ok[0] or mv_ok[2] or mv_ok[3])       # the defect: no attribution at all

    def test_hints_on_is_bit_identical(self):
        a, b = warm(60), warm(60)
        n = W.N_LEARNERS
        k = np.full(n, W.comp(W.MATHS, 1))
        ya = W.attempt(a, np.arange(n), W.MATHS, k, np.full(n, -1))
        yb = W.attempt._inner(b, np.arange(n), W.MATHS, k, np.full(n, -1))
        self.assertTrue(np.array_equal(ya, yb))
        self.assertTrue(same(a, b))

    def test_help_prop_restored(self):
        a = warm(60)
        n = W.N_LEARNERS
        W.attempt(a, np.arange(n), W.MATHS, np.full(n, W.comp(W.MATHS, 1)), np.full(n, -1), hints=False)
        self.assertEqual(W.HELP_PROP, 0.5)
        with self.assertRaises(AssertionError):
            W.attempt(a, np.arange(n), W.MATHS, np.full(n, W.comp(W.MATHS, 1)), np.full(n, -1), hints=False, help_ok=False)
        self.assertEqual(W.HELP_PROP, 0.5)


class Checks(unittest.TestCase):
    def test_copy_is_bit_identical_to_test_score(self):
        for day in (60, 100):
            a, b = warm(day), warm(day)
            ks = [W.comp(W.MATHS, 2), W.comp(W.MATHS, 3)]
            for fmt in ("cr", "mc"):
                ya = W.test_score(a, W.MATHS, n_items=40, comps=ks, form=9101, fmt=fmt, options=4)
                yb = WA.test_score_form_reference(W, b, W.MATHS, ks, n_items=40, form=9101, fmt=fmt, options=4)
                self.assertTrue(np.array_equal(ya, yb), (day, fmt))
                self.assertEqual(a.rng.bit_generator.state, b.rng.bit_generator.state)

    def test_world_item_difficulty_is_honoured(self):
        ks = [W.comp(W.MATHS, 1), W.comp(W.MATHS, 2)]
        a, b = warm(60), warm(60)
        items = np.r_[ks[0] * W.ITEMS_PER_COMP:(ks[0] + 1) * W.ITEMS_PER_COMP, ks[1] * W.ITEMS_PER_COMP:(ks[1] + 1) * W.ITEMS_PER_COMP]
        b.delta_item = b.delta_item.copy()
        b.delta_item[items] += 1.5  # a harder item table for the targets
        sa = WA.test_score_items(W, W.branch(a), W.MATHS, ks).mean()
        sb = WA.test_score_items(W, W.branch(b), W.MATHS, ks).mean()
        self.assertLess(sb, sa - 0.05)
        # world.py's own check ignores the table: identical scores on both worlds (the defect)
        self.assertEqual(W.test_score(W.branch(a), W.MATHS, comps=ks, form=9101).mean(),
                         W.test_score(W.branch(b), W.MATHS, comps=ks, form=9101).mean())
        # and the offset argument: a harder check scores lower, same draws
        so = WA.test_score_items(W, W.branch(a), W.MATHS, ks, offset=1.5).mean()
        self.assertAlmostEqual(so, sb, places=12)


class Restudy(unittest.TestCase):
    def test_patched_restudy_writes_item_stability(self):
        a, b = warm(60), warm(60)
        n = W.N_LEARNERS
        k = W.comp(W.MATHS, 2)
        s0 = a.stab.copy()
        W.restudy(a, np.arange(n), k)
        self.assertTrue(np.array_equal(a.stab, s0))  # the defect: W.restudy leaves item memory untouched
        item = WA.restudy(W, b, np.arange(n), k)
        d = b.stab != s0
        self.assertTrue((d.sum(1) <= 1).all())
        self.assertTrue(d[np.arange(n), item].all())
        self.assertTrue(np.array_equal(a.theta, b.theta))  # the component gain is W.restudy's own


class Lesson(unittest.TestCase):
    def test_targeted_lesson_equals_curriculum_lesson(self):
        a, b = warm(45), warm(45)
        self.assertEqual(a.day % W.DAYS_PER_COMP, 0)
        ks = [W.comp(d, a.day // W.DAYS_PER_COMP) for d in W.TAUGHT]
        h0 = a.half.copy()
        W.lessons(a)
        WA.lesson(W, b, np.arange(W.N_LEARNERS), ks)
        self.assertTrue(same(a, b))
        self.assertFalse(np.array_equal(a.half[:, ks], h0[:, ks]))  # the attachment half-life rule ran
        self.assertGreater(float(np.ptp(a.half[:, ks])), 0)

    def test_targeted_lesson_touches_only_its_learners_and_components(self):
        b0, b = warm(60), warm(60)
        idx = np.arange(0, W.N_LEARNERS, 2)
        ks = [W.comp(W.MATHS, 2), W.comp(W.MATHS, 3)]
        WA.lesson(W, b, idx, ks)
        diff = b.theta != b0.theta
        self.assertTrue(diff[idx][:, ks].any())
        other = np.ones(W.N_LEARNERS, bool)
        other[idx] = False
        self.assertFalse(diff[other].any())
        cols = np.ones(W.K, bool)
        cols[ks] = False
        self.assertFalse(diff[:, cols].any())
        self.assertFalse(np.array_equal(b.half[idx][:, ks], b0.half[idx][:, ks]))

    def test_case_lesson_keeps_build_half_life(self):  # the defect the targeted lesson removes
        b = warm(60)
        ks = W.comp(W.MATHS, 3)
        h0 = b.half[:, ks].copy()
        W.case_lesson(b, np.arange(W.N_LEARNERS), ks, "tell")
        self.assertTrue(np.array_equal(b.half[:, ks], h0))


class PhaseSkills(unittest.TestCase):
    """evaluate.run_arm with phases that name their skills (skills: [1], the first of the design's)."""
    TARGETS = [2, 3]

    def run_arm(self, *phases):
        """phases: (skills or None, what). Everything on day 0. Returns the class after it and what run_arm gives."""
        import evaluate as E
        op = {"op": "practice", "activity": "retrieval", "attempts_per_skill": 3, "assist": 0.0, "order": "blocked", "hints": "on", "feedback": "immediate_correct", "mastery": None,
              "budget_s": None, "fmt": "cr", "leaderboard": False, "phase": "p"}
        ops = [({"op": "lesson"} if what == "lesson" else dict(op)) | ({} if s is None else {"skills": s}) for s, what in phases]
        b = warm(46)
        out = E.run_arm(W, b, {"name": "a", "leaderboard": False, "sessions": [{"day": 0, "ops": ops}]},
                        {"checks": {"end_day": 0, "delayed_days": [7], "format": "cr", "mc_options": 4}}, [W.comp(W.MATHS, q) for q in self.TARGETS], 0)
        return b, out

    def test_naming_every_skill_is_naming_none(self):
        (b0, o0), (b1, o1) = self.run_arm((None, "lesson"), (None, "try")), self.run_arm(([1, 2], "lesson"), ([1, 2], "try"))
        self.assertTrue(same(b0, b1))
        self.assertEqual({k: repr(v) for k, v in o0.items()}, {k: repr(v) for k, v in o1.items()})

    def test_a_phase_leaves_the_skills_it_does_not_name_alone(self):
        k1, k2 = (W.comp(W.MATHS, q) for q in self.TARGETS)
        for what in ("lesson", "try"):
            start = warm(46)
            for named, on, off in (([1], k1, k2), ([2], k2, k1)):
                b, _ = self.run_arm((named, what))
                self.assertTrue((b.theta[:, on] > start.theta[:, on]).any(), (what, named))
                self.assertTrue(np.array_equal(b.theta[:, off], start.theta[:, off]), (what, named))
                self.assertTrue(np.array_equal(b.fam[:, off], start.fam[:, off]), (what, named))

    def test_a_learner_who_stops_in_one_phase_starts_again_in_the_next(self):
        """As with any two phases on one day. So the same tries told as a phase for each skill are not fewer, and here they are more."""
        before = sum(len(x) for x in warm(46).log["learner"])
        one, two = (sum(len(x) for x in self.run_arm(*ph)[0].log["learner"]) - before for ph in (((None, "try"),), (([1], "try"), ([2], "try"))))
        self.assertGreater(two, one)
        self.assertLessEqual(two, 2 * 3 * W.N_LEARNERS)


if __name__ == "__main__":
    unittest.main(verbosity=1)
