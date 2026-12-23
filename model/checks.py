"""
Invariant and regression checks for the simulator. They test what a rule must do whatever its
parameters (switching a mechanism off reproduces the version before it; chances stay in [0, 1]; every
ablation in consolidate.py can be imported), plus small lemmas about the rules that earlier versions
found only after a run (v7m's floor cannot bind; a cascade gain of 1 or more fills every store).

    python3 checks.py            # fast checks, seconds
    SLOW=1 python3 checks.py     # also the regressions that build a world (minutes)
"""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

import facts as F
import inspect
import world as W
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

HERE = Path(__file__).parent
SLOW = os.environ.get("SLOW") == "1"


def fresh_facts(n=200, seed=0, diff=1.0):
    rng = np.random.default_rng(seed)
    return F.Facts(n, rng.normal(size=n), diff, rng)



def _unwrapped(fn):
    """The function a world.py wrapper (_mem_wrap) closes over, so source checks read the code, not the wrapper."""
    for c in (getattr(fn, "__closure__", None) or ()):
        v = c.cell_contents
        if callable(v) and getattr(v, "__name__", None) == fn.__name__:
            return _unwrapped(v)
    direct = getattr(W, f"_{fn.__name__}_direct", None)  # the XFER wrapper calls _<name>_direct (world.py)
    if direct is not None and fn is not direct and f"_{fn.__name__}_direct(" in inspect.getsource(fn):
        return direct
    return fn

class FactsDefaults(unittest.TestCase):
    """With v7p's switches at their defaults, item memory is v7n's."""

    def test_switches_off(self):
        self.assertEqual((F.U_SD, F.S_RET, F.REENCODE), (0.0, 1.0, False))

    def test_recall_is_v7n_formula(self):
        f = fresh_facts()
        every = np.ones(200, bool)
        f.study(0.0, every)
        f.retrieve(0.5, every, feedback=True)
        t = 3.0
        R = np.where(f.S > 0, np.clip(W.retrievability(f.S, t - f.rev), 0.02, 0.95), 0.02)
        boost = W.MEM_FAST * np.exp(-(t - f.seen) / W.MEM_FAST_DAYS)
        expect = 1 / (1 + np.exp(-(np.log(R / (1 - R)) + boost - f.diff)))
        np.testing.assert_allclose(f.p_recall(t), expect, rtol=0, atol=1e-12)
        self.assertTrue(np.all(f.u == 0))


class Bounded(unittest.TestCase):
    def test_chances_in_unit_interval(self):
        f = fresh_facts(diff=-3.0)
        every = np.ones(200, bool)
        for k, t in enumerate((0.0, 0.01, 1.0, 7.0, 70.0)):
            (f.study if k % 2 == 0 else f.retrieve)(t, every)
            p = f.p_recall(t + 0.5)
            self.assertTrue(np.all((p >= 0) & (p <= 1)) and np.all(np.isfinite(p)))
            self.assertTrue(np.all(f.S >= 0))


class Lemmas(unittest.TestCase):
    def test_v7m_floor_cannot_bind(self):
        """For S > 0 a success never grows stability less than a study (why v7m changed nothing)."""
        S = np.geomspace(1e-3, 1e3, 200)[:, None]
        p = np.linspace(0.01, 0.99, 50)[None, :]
        succ = S * F.grow(S, p)
        self.assertTrue(np.all(succ >= F.after_study(S, p) - 1e-12))

    def test_cascade_gain_of_one_fills_every_store(self):
        """v7s: with eps_S >= 1 the first study fills every store, so an immediate review adds nothing."""
        import cascade as C
        saved = dict(C.P)
        try:
            for eps, saturates in ((1.0, True), (1.3, True), (0.6, False)):
                C.P.update(EPS_S=eps, EPS_R=eps, EPS_F=eps)
                n = 50
                rng = np.random.default_rng(1)
                f = C.CFacts(n, rng.normal(size=n), 1.0, rng)
                every = np.ones(n, bool)
                f.study(0.0, every)
                before = f.stores(1e-9).copy()
                f.study(1e-9, every)
                gain = float(np.abs(f.stores(1e-9) - before).max())
                self.assertEqual(gain < 1e-6, saturates, f"eps {eps}: gain {gain}")
        finally:
            C.P.clear()
            C.P.update(saved)


    def test_s1_task_class_scope(self):
        """S1 (G_TASK default 0) is adopted on scope: G_TASK is read only in weekly_task, and psi (task-class knowledge)
        only in the rich-task score; weekly_task draws no random numbers. So G_TASK can move only the rich-task harness
        (P5/P6), as the spent-seed identity (pars-base vs pars-no_task_class, seeds 0-4) showed."""
        import inspect
        import re
        self.assertEqual(W.G_TASK, 0.0)
        funcs = {n: inspect.getsource(f) for n, f in inspect.getmembers(W, inspect.isfunction) if f.__module__ == "world"}
        g_readers = {n for n, src in funcs.items() if re.search(r"\bG_TASK\b", src)}
        self.assertEqual(g_readers - {"_apply_overrides", "apply_overrides"}, {"weekly_task"}, g_readers)
        psi_reads = {n for n, src in funcs.items() if re.search(r"\.psi\b", src)}
        self.assertEqual(psi_reads, {"weekly_task", "rich_score", "build"}, psi_reads)
        self.assertNotIn("rng", inspect.getsource(W.weekly_task))


    def test_s2_stamina_is_a_correction(self):
        """S2 (STAMINA, adopted as a correction): the position term draws nothing and is centred, so a test sitting's
        mean effort is unchanged and the world's random stream is the same with or without it."""
        import inspect
        src = inspect.getsource(W.test_score)
        block = src[src.index("if STAMINA:"):src.index("span = np.take_along_axis")]
        self.assertNotIn("rng", block)
        for n in (7, 40):
            pos = np.arange(n, dtype=float)
            self.assertAlmostEqual(float(((pos - pos.mean()) / 10.0).sum()), 0.0, places=12)
        w = W.build(3)
        saved = W.STAMINA
        try:
            states = []
            for st in (0.0, 0.2):
                W.STAMINA = st
                b = W.branch(w)
                W.test_score(b, W.MATHS, n_items=20)
                states.append(b.rng.bit_generator.state)
            self.assertEqual(states[0], states[1])
        finally:
            W.STAMINA = saved

    def test_fatigue_rival_switch(self):
        """FATIGUE (stamina step 3 rival, off by default). Closed forms: on with every term at 0 the test is
        byte-identical to the base (scores and the world's stream); with terms set, the world's stream is still untouched;
        the log multipliers correlate FAT_RHO across subjects and the multiplier has mean one; the break position
        restarts at each part from 1 - FAT_RECOVER of the fatigue built so far."""
        names = ("FATIGUE", "FAT_SD", "FAT_RHO", "FAT_EXP", "FAT_TRAIN", "FAT_TRAIN_SCOPE", "FAT_BREAK", "FAT_RECOVER")
        saved = {k: getattr(W, k) for k in names}
        w = W.build(3)
        try:
            def sit():
                b = W.branch(w)
                return np.asarray(W.test_score(b, W.MATHS, n_items=20)), b.rng.bit_generator.state
            base, st0 = sit()
            W.FATIGUE = 1
            on, st1 = sit()
            self.assertTrue(np.array_equal(base, on))
            self.assertEqual(st0, st1)
            W.FAT_SD, W.FAT_RHO, W.FAT_EXP, W.FAT_TRAIN, W.FAT_BREAK, W.FAT_RECOVER = .5, .5, .3, .2, 10, .5
            moved, st2 = sit()
            self.assertEqual(st0, st2)
            self.assertFalse(np.array_equal(base, moved))
            for rho in (0.0, 0.6, 1.0):
                W.FAT_RHO = rho
                z = W.fatigue_z(11)
                r = np.corrcoef(z[:, W.MATHS], z[:, W.SCIENCE])[0, 1]
                self.assertLess(abs(r - rho), 0.08, (rho, r))
            W.FAT_SD = 0.4
            m = np.exp(W.FAT_SD * W.fatigue_z(11) - W.FAT_SD ** 2 / 2).mean()
            self.assertLess(abs(m - 1.0), 0.03, m)
            W.FAT_BREAK, W.FAT_RECOVER = 4, 0.5
            self.assertEqual(W.fatigue_position(10).tolist(), [0, 1, 2, 3, 2, 3, 4, 5, 3, 4])
            W.FAT_RECOVER = 0.0
            self.assertEqual(W.fatigue_position(10).tolist(), list(range(10)))
        finally:
            for k, v in saved.items():
                setattr(W, k, v)


class Ablations(unittest.TestCase):
    def test_every_override_imports(self):
        """Each ablation's OVERRIDE names real constants and parses (consolidate.py)."""
        import consolidate
        for tag, (_, ov) in consolidate.ABLATIONS.items():
            r = subprocess.run([sys.executable, "-c", "import world"], cwd=HERE, env=dict(os.environ, OVERRIDE=ov),
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, f"{tag}: {r.stderr[-300:]}")


class StudyChoice(unittest.TestCase):
    def test_drop_only_after_a_successful_test(self):
        """v7q4: an item is dropped only after a self-test of it succeeds in that session."""
        saved_facts = (F.U_SD, F.S_RET, F.REENCODE)  # before the import: srl.py sets these on import
        import choice as Ch
        import srl as S
        fit = HERE / "out" / "srl-fit-v7p5.json"
        if not fit.exists():
            self.skipTest("no v7p5 fit")
        try:
            S.set_params(json.loads(fit.read_text())["best"])
            n = 100
            rng = np.random.default_rng(3)
            ab = rng.normal(size=n)
            f = F.Facts(n, ab, 1.0, rng)
            f.study(0.0, np.ones(n, bool))
            st = Ch.Study(f, S.Judge(ab, rng), ab, rng)
            st.dropped[:] = False
            orig = f.retrieve
            succeeded = np.zeros(st.jol.shape, bool)

            def spy(t, who, *a, **k):
                ok = orig(t, who, *a, **k)
                succeeded[:] |= ok & (who if who.ndim == 2 else who[:, None])
                return ok
            f.retrieve = spy
            Ch.REVISIT_SAVED, Ch.REVISIT = Ch.REVISIT, 0.0
            st.learner_session(0)
            self.assertFalse(np.any(st.dropped & ~succeeded))
        finally:
            Ch.REVISIT = getattr(Ch, "REVISIT_SAVED", Ch.REVISIT)
            F.U_SD, F.S_RET, F.REENCODE = saved_facts


class Targets(unittest.TestCase):
    """Every tool scores against targets.bands(): corrections applied, targets in doubt left out."""

    def test_tools_read_one_source(self):
        for f in ("history.py", "sensitivity.py"):
            src = (HERE / f).read_text()
            self.assertIn("T.bands()", src, f)
            self.assertNotIn("P.BANDS.items()", src, f)

    def test_verdicts_read_targets(self):
        src = (HERE / "patterns.py").read_text()
        body = src[src.index("def inside("):src.index("def score(")]
        self.assertIn("T.current()", body)
        self.assertNotIn("BANDS[key]", body)

    def test_live_targets(self):
        import targets as T
        b = T.bands()
        self.assertFalse([k for k in b if T.pattern_id(k) in T.TARGET_IN_DOUBT])
        self.assertFalse([old for old in T.RESTATED if old in b])
        self.assertFalse([k for k in T.STAT_IN_DOUBT if k in b])
        self.assertEqual(b["P13_summer_loss"], T.P13)

    def test_live_held_out_target(self):
        """P8_pre_post is held out (D0068): its band is read from the private file."""
        import targets as T
        self.assertEqual(T.current()["P8_pre_post"], T.CORRECTED["P8_pre_post"])


# A format formula written outside response.py (tokens joined by single spaces): the MC chance, the guessing floor,
# the elimination split and the keyed/options chance.
FORMAT_FORMULA = r"0\.25 \+ 0\.75|where \( mc , 0\.25|0\.25 if fmt|fmt == \S+ else|1 / 3 \+ 2 / 3|keyed / options"


def code_tokens(src):
    import io
    import tokenize
    toks = tokenize.generate_tokens(io.StringIO(src).readline)
    return " ".join(tok.string for tok in toks if tok.type not in (tokenize.STRING, tokenize.COMMENT))


class OneResponseModel(unittest.TestCase):
    """How an item's format turns knowing into an observed answer lives in response.py only."""

    def test_no_format_formula_in_world(self):
        import re
        for f in ("world.py", "patterns.py"):
            self.assertFalse(re.findall(FORMAT_FORMULA, code_tokens((HERE / f).read_text())), f)

    def test_guard_catches_each_formula(self):
        import re
        for src in ("x = 1 / 3 + 2 / 3 * fr\n", "c = keyed / options\n", "p = 0.25 + 0.75 * q\n"):
            self.assertTrue(re.findall(FORMAT_FORMULA, code_tokens(src)), src)

    def test_single_answers_recognise_like_practice(self):
        """answer_short applies attempt's recognition factor, FAM_REC x familiarity x (1 - lure), on multiple choice."""
        import response as R
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        item = int(np.flatnonzero(w.item_mc)[0])
        k = item // W.ITEMS_PER_COMP
        idx = np.arange(W.N_LEARNERS)
        seen, orig = [], R.observed
        R.observed = lambda q, mc, *rec: seen.append(rec) or orig(q, mc, *rec)
        try:
            W.answer_short(W.branch(w), idx, k // W.PER_DOMAIN, item)
        finally:
            R.observed = orig
        self.assertEqual(len(seen), 1)
        np.testing.assert_allclose(np.prod(np.broadcast_arrays(*seen[0]), 0),
                                   W.FAM_REC * w.fam[idx, k] * (1 - w.lure[item]), rtol=1e-12, atol=0)

    def test_answer_kinds_recognise_like_practice(self):
        """answer_kind's chance of a right answer passes through RSP.observed with attempt's recognition factor."""
        import response as R
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        item = int(np.flatnonzero(w.item_mc)[0])
        k = item // W.ITEMS_PER_COMP
        idx = np.arange(W.N_LEARNERS)
        seen, orig = [], R.observed
        R.observed = lambda q, mc, *rec: seen.append(rec) or orig(q, mc, *rec)
        try:
            W.answer_kind(W.branch(w), idx, k // W.PER_DOMAIN, item)
        finally:
            R.observed = orig
        self.assertEqual(len(seen), 1)
        np.testing.assert_allclose(np.prod(np.broadcast_arrays(*seen[0]), 0),
                                   W.FAM_REC * w.fam[idx, k] * (1 - w.lure[item]), rtol=1e-12, atol=0)

    def test_floors(self):
        import response as R
        self.assertEqual(float(R.floor(True)), 0.25)
        self.assertEqual(float(R.floor(False)), 0.0)
        self.assertEqual(float(R.observed(0.4, False, 0.9)), 0.4)


def step3_answer_kind(w, idx, d, item):
    """answer_kind as committed at step 3 (RESP_RECOG_KIND = 1, USE_ELIM = 1), frozen for the switch-off checks."""
    k = item // W.ITEMS_PER_COMP
    L = w.limit()
    eta = W.ability(w.theta[idx, k]) - w.delta_item[item] + w.idio[idx, item] + W.ZETA * W.effort(w, idx, d)
    q = W.respond(W.logistic_resp(eta), W.known(w.theta[idx, k] / L[idx, k]))
    q = np.where(w.item_mc[item], 0.25 + 0.75 * (q + (1 - q) * W.FAM_REC * w.fam[idx, k] * (1 - w.lure[item])), q)
    right = w.rng.random(len(idx)) < q
    fired = W.intuitive_fires(w, idx, item, L)
    if w.item_trap[item] and w.item_mc[item]:
        fired |= ~right & (w.rng.random(len(idx)) < 1 / 3 + 2 / 3 * np.clip(w.theta[idx, k] / L[idx, k], 0, 1))
    return np.where(fired, 1, np.where(right, 0, 2))


def step3_answer_short(w, idx, d, item):
    k = item // W.ITEMS_PER_COMP
    L = w.limit()
    eta = W.ability(w.theta[idx, k]) - w.delta_item[item] + w.idio[idx, item] + W.ZETA * W.effort(w, idx, d)
    q = W.respond(W.logistic_resp(eta), W.known(w.theta[idx, k] / L[idx, k]))
    p = np.where(w.item_mc[item], 0.25 + 0.75 * (q + (1 - q) * W.FAM_REC * w.fam[idx, k] * (1 - w.lure[item])), q)
    y = (w.rng.random(len(idx)) < p) & ~W.intuitive_fires(w, idx, item, L)
    return y, W.judged(w, idx, d, p)


class ClockStamp(unittest.TestCase):
    """WD_CLOCK (D0012): an attempt or a restudy stamps the item it met with the calendar day and with the clock's time, so
    the lag to the next meeting is the time between them. Without the clock's stamp a later attempt the same day reads the
    item as never seen."""

    @classmethod
    def setUpClass(cls):
        cls.saved = W.N_LEARNERS
        W.N_LEARNERS = 40
        cls.w = W.build(0)
        for _ in range(3):
            W.school_day(cls.w)

    @classmethod
    def tearDownClass(cls):
        W.N_LEARNERS = cls.saved

    def meet(self, how):
        """One meeting with a short item at 10:00, the clock set to 10:10 after it: (world, learners, item met, day)."""
        w = W.branch(self.w)
        idx, k = np.arange(W.N_LEARNERS), W.comp(0, 1)
        w.wd_t[:] = 36000.0
        if how == "attempt":
            start = len(w.log["item"])
            W.attempt(w, idx, 0, np.full(len(idx), k), np.full(len(idx), -1), log=True)
            item = np.concatenate(w.log["item"][start:])
        else:
            item = W.restudy(w, idx, k, item_memory=True)
        w.wd_t[:] = 36600.0
        return w, idx, item, W.calendar(w.day)

    def test_a_meeting_stamps_day_and_clock(self):
        self.assertEqual(W.WD_CLOCK, 1)  # the release base's (D0012)
        for how in ("attempt", "restudy"):
            w, idx, item, cal = self.meet(how)
            np.testing.assert_array_equal(w.last_seen[idx, item], cal, how)
            np.testing.assert_allclose(w.wd_seen[idx, item], cal + 36000 / 86400, rtol=0, atol=1e-9, err_msg=how)

    def test_the_lag_is_the_time_since(self):
        for how in ("attempt", "restudy"):
            w, idx, item, cal = self.meet(how)
            np.testing.assert_allclose(W.item_lag(w, idx, item, cal), 600 / 86400, rtol=0, atol=1e-9, err_msg=how)


class Instrument2C(unittest.TestCase):
    """Instrument per harness (PREREGISTRATION, 2c): defaults are step 3 bit for bit; INSTR_2C = 0 changes nothing;
    an instrument, once set, decides format, options, keyed and lures."""

    @classmethod
    def setUpClass(cls):
        import patterns as P
        import response as R
        cls.P, cls.R = P, R
        cls.saved = (W.N_LEARNERS, W.INSTR_2C, W.COMPOSITE_CR)
        W.N_LEARNERS, W.INSTR_2C, W.COMPOSITE_CR = 300, 0, 0
        cls.w = W.build(0)
        for _ in range(3):
            W.school_day(cls.w)
        cls.idx = np.arange(W.N_LEARNERS)
        w = cls.w
        cls.trap_mc = int(np.flatnonzero(w.item_trap & w.item_mc)[0])
        cls.trap_cr = int(np.flatnonzero(w.item_trap & ~w.item_mc)[0])
        cls.plain_mc = int(np.flatnonzero(~w.item_trap[:W.K * W.ITEMS_PER_COMP] & w.item_mc[:W.K * W.ITEMS_PER_COMP])[0])

    @classmethod
    def tearDownClass(cls):
        W.N_LEARNERS, W.INSTR_2C, W.COMPOSITE_CR = cls.saved

    def tearDown(self):
        W.INSTR_2C, W.COMPOSITE_CR = 0, 0

    def d_of(self, item):
        return item // W.ITEMS_PER_COMP // W.PER_DOMAIN

    def test_defaults_bit_identical(self):
        R = self.R
        g = np.random.default_rng(4)
        q, f1, f2, f3, fr = g.random((5, 1000))
        mc = g.random(1000) < 0.6
        np.testing.assert_array_equal(R.observed(q, mc, f1, f2, f3), np.where(mc, 0.25 + 0.75 * (q + (1 - q) * f1 * f2 * f3), q))
        np.testing.assert_array_equal(R.observed(q, mc), np.where(mc, 0.25 + 0.75 * (q + 0.0), q))
        np.testing.assert_array_equal(R.floor(mc), np.where(mc, 0.25, 0.0))
        np.testing.assert_array_equal(R.lure_pick(fr), 1 / 3 + 2 / 3 * fr)
        self.assertEqual((R.chance(), float(R.floor(True)), float(R.floor(False))), (R.CHANCE_MC, 0.25, 0.0))

    def test_chance_is_keyed_over_options(self):
        R = self.R
        self.assertEqual(R.chance(5, 2), 0.4)
        self.assertEqual(float(R.observed(0.0, True, options=5, keyed=2)), 0.4)
        self.assertAlmostEqual(float(R.observed(0.3, True, 0.5, options=3)), 1 / 3 + 2 / 3 * (0.3 + 0.7 * 0.5), places=15)
        self.assertEqual(float(R.floor(True, 2)), 0.5)
        self.assertEqual(float(R.floor(False, 5, 2)), 0.0)
        self.assertEqual(float(R.observed(0.3, False, 0.9, options=5, keyed=2)), 0.3)
        self.assertEqual(R.lure_pick(0.0, 5, 2, 3), 1.0)
        self.assertEqual(R.lure_pick(1.0, 5, 1, 2), 1.0)

    def test_fci_blind_split(self):
        """q = recognition = frac = 0: expert/naive/null exactly 7/25, 13/25, 5/25 (Bao & Redish 2006, Table 1)."""
        R = self.R
        e = np.mean([float(R.observed(0.0, True, 0.0, options=i.options, keyed=i.keyed)) for i in R.FCI_FM])
        n = np.mean([(1 - R.chance(i.options, i.keyed)) * R.lure_pick(0.0, i.options, i.keyed, i.lures) for i in R.FCI_FM])
        for got, want in ((e, 7 / 25), (n, 13 / 25), (1 - e - n, 5 / 25)):
            self.assertAlmostEqual(got, want, places=14)

    def test_fci_keying_per_question(self):
        """Each FCI force-motion question's (options, keyed, lures) as Bao & Redish 2006 Table 1 maps them, in order."""
        table = ((5, 1, 3), (5, 2, 2), (5, 1, 2), (5, 2, 3), (5, 1, 3))  # Q5, 9, 18, 22, 28
        self.assertEqual(tuple((i.options, i.keyed, i.lures) for i in self.R.FCI_FM), table)
        self.assertTrue(all(i.mc for i in self.R.FCI_FM))

    def test_inst_passed_through(self):
        """answer_kind and answer_short answer on the instrument given: format, options, keyed, lures."""
        R, w = self.R, self.w
        calls = {"obs": [], "lure": []}
        obs, lure = R.observed, R.lure_pick
        R.observed = lambda q, mc, *rec, **kw: calls["obs"].append((bool(np.all(mc)), bool(np.any(mc)), kw)) or obs(q, mc, *rec, **kw)
        R.lure_pick = lambda frac, *a, **kw: calls["lure"].append((a, kw)) or lure(frac, *a, **kw)
        try:
            for item in (self.trap_mc, self.trap_cr):
                W.answer_kind(W.branch(w), self.idx, self.d_of(item), item, R.Instrument(True, 5, 2, 3))
            W.answer_kind(W.branch(w), self.idx, self.d_of(self.trap_mc), self.trap_mc, R.CR)
            W.answer_short(W.branch(w), self.idx, self.d_of(self.trap_cr), self.trap_cr, R.Instrument(True, 3))
            W.answer_short(W.branch(w), self.idx, self.d_of(self.plain_mc), self.plain_mc, R.CR)
        finally:
            R.observed, R.lure_pick = obs, lure
        five = (True, True, {"options": 5, "keyed": 2})
        self.assertEqual(calls["obs"], [five, five, (False, False, {"options": 4, "keyed": 1}),
                                        (True, True, {"options": 3, "keyed": 1}), (False, False, {"options": 4, "keyed": 1})])
        self.assertEqual(calls["lure"], [((), {"options": 5, "keyed": 2, "lures": 3})] * 2)  # none on CR

    def test_mc4_on_drawn_mc_equals_default(self):
        R, w, item = self.R, self.w, self.trap_mc
        for f in (W.answer_kind, W.answer_short):
            a, b = f(W.branch(w), self.idx, self.d_of(item), item), f(W.branch(w), self.idx, self.d_of(item), item, R.MC4)
            for u, v in zip(a, b):
                np.testing.assert_array_equal(u, v)

    def test_instrument_overrides_drawn_format(self):
        R, w = self.R, self.w
        for item in (self.trap_mc, self.trap_cr):
            for inst in (R.CR, R.MC5, R.Instrument(True, 5, 2, 2)):
                for f in (W.answer_kind, W.answer_short):
                    b1, b2 = W.branch(w), W.branch(w)
                    b2.item_mc[item] = ~b2.item_mc[item]
                    for u, v in zip(f(b1, self.idx, self.d_of(item), item, inst), f(b2, self.idx, self.d_of(item), item, inst)):
                        np.testing.assert_array_equal(u, v)

    def test_attempt_uses_lure_pick(self):
        import inspect
        R, w = self.R, self.w
        self.assertIn("RSP.lure_pick(", inspect.getsource(_unwrapped(W.attempt)))
        seen, lure = [], R.lure_pick
        R.lure_pick = lambda *a, **kw: seen.append(1) or lure(*a, **kw)
        try:
            b = W.branch(w)
            k = int(w.mis_comps[0])
            for _ in range(20):
                W.attempt(b, self.idx, k // W.PER_DOMAIN, np.full(len(self.idx), k), np.full(len(self.idx), -1),
                          learn=False, log=False, fmt="mc")
        finally:
            R.lure_pick = lure
        self.assertTrue(seen)

    def test_instrument_map(self):
        P, R = self.P, self.R
        listed = {"KP-b", "KP-c", "KPa-school", "KPa-everyday", "KP-g", "TK", "RF1", "EE", "HC1", "M1", "M2", "M3", "PS4", "P4", "LDf"}
        self.assertEqual(set(P.INSTRUMENT), listed)
        self.assertEqual(P.INSTRUMENT["KP-b"], R.FCI_FM)
        self.assertEqual((P.INSTRUMENT["TK"].options, P.INSTRUMENT["M2"].options, P.INSTRUMENT["PS4"].options), (5, 3, 2))
        self.assertEqual(P.INSTRUMENT["RF1"], (R.CR, R.MC4))
        with self.assertRaises(TypeError):
            P.INSTRUMENT["TK"] = R.MC4
        self.assertTrue(all(P.instrument(h) is None for h in listed))
        W.INSTR_2C = 1
        self.assertTrue(all(P.instrument(h) == P.INSTRUMENT[h] for h in listed))

    def test_switch_off_answers_are_step3(self):
        P, w = self.P, self.w
        saved, W.PSTATE = W.PSTATE, 0  # step 3's reference draws each probe answer independently
        try:
            self._step3_answers(P, w)
        finally:
            W.PSTATE = saved

    def _step3_answers(self, P, w):
        for item in (self.trap_mc, self.trap_cr, self.plain_mc):
            d = self.d_of(item)
            b1, b2 = W.branch(w), W.branch(w)
            np.testing.assert_array_equal(W.answer_kind(b1, self.idx, d, item, P.instrument("RF1"))[0], step3_answer_kind(b2, self.idx, d, item))
            b1, b2 = W.branch(w), W.branch(w)
            for u, v in zip(W.answer_short(b1, self.idx, d, item, P.instrument("TK")), step3_answer_short(b2, self.idx, d, item)):
                np.testing.assert_array_equal(u, v)

    def test_switch_off_retrieve_is_step3(self):
        P, w = self.P, self.w
        k = W.comp(W.TYPING, 2)
        stab = []
        for frozen in (False, True):
            b = W.branch(w)
            every, items, _, recall_p = P._facts(b, k, 0.5, 7703)
            cal = W.calendar(b.day)
            W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal, study=True)
            who = np.random.default_rng(1).random(len(every)) < 0.5
            if frozen:
                for _ in range(2):
                    p = recall_p(cal, who)
                    p = np.where(True, 0.25 + 0.75 * (p + (1 - p) * W.FAM_REC), p)
                    y = b.rng.random(len(p)) < p
                    W.fact_update_stability(b, every[who], items[who], y, p, cal, feedback=P.FEEDBACK)
                    W.stamp_seen(b, every[who], items[who], cal)  # the clock's time too (WD_CLOCK, on since D0012)
            else:
                P._retrieve(b, every, items, recall_p, cal, who, fmt="mc", k=k)
            stab.append(b.stab.copy())
        np.testing.assert_array_equal(*stab)

    def judged_spy(self, fn, *args):
        """The p's passed to W.judged while fn runs, with the p each answer_kind returned."""
        judged, kind, got, ret = W.judged, W.answer_kind, [], []
        W.judged = lambda w, idx, d, p: got.append(np.asarray(p).copy()) or judged(w, idx, d, p)

        def kind_spy(*a, **kw):
            out = kind(*a, **kw)
            ret.append(out[1].copy())
            return out
        W.answer_kind = kind_spy
        try:
            fn(*args)
        finally:
            W.judged, W.answer_kind = judged, kind
        return got, ret

    def bare(self, k, it):
        return 1 / (1 + np.exp(-(W.ability(self.w.theta[:, k]) - self.w.delta_item[it])))

    def test_switch_off_confidence_is_step3(self):
        P, w = self.P, self.w
        got, _ = self.judged_spy(P.ee_check, w)
        want = [0.25 + 0.75 * (self.bare(k, it) + 0.0) for k in w.mis_comps for it in P.trap_items(w, k) if w.item_mc[it]]
        self.assertEqual(len(got), len(want))
        for u, v in zip(got, want):
            np.testing.assert_array_equal(u, v)
        got, _ = self.judged_spy(P.hc1_hypercorrection, w)
        want = [self.bare(k, it) for k in w.mis_comps for it in P.trap_items(w, k)[:2]]
        for u, v in zip(got, want):
            np.testing.assert_array_equal(u, v)

    def test_switch_on_confidence_reads_the_answer(self):
        """INSTR_2C: EE answers every trap item on MC4 and judges the p it answered; HC1 judges its CR p."""
        P, w = self.P, self.w
        W.INSTR_2C = 1
        for fn, n in ((P.ee_check, sum(len(P.trap_items(w, k)) for k in w.mis_comps)),
                      (P.hc1_hypercorrection, sum(len(P.trap_items(w, k)[:2]) for k in w.mis_comps))):
            got, ret = self.judged_spy(fn, w)
            self.assertGreaterEqual(len(got), n)
            for u, v in zip(got[:n], ret[:n]):
                np.testing.assert_array_equal(u, v)
        self.assertEqual(len(ret), 2 * n)  # HC1: first answers, then the retest

    def test_composite_cr(self):
        """COMPOSITE_CR: with fmt None a composite item is never multiple choice (0: it took item_mc)."""
        R, w = self.R, self.w
        e = 0
        d = w.hyper[e][0]
        seen, obs = [], R.observed
        R.observed = lambda q, mc, *rec, **kw: seen.append(np.asarray(mc).copy()) or obs(q, mc, *rec, **kw)
        try:
            for flag in (0, 1):
                W.COMPOSITE_CR = flag
                seen.clear()
                b = W.branch(w)
                for _ in range(5):
                    W.attempt(b, self.idx, d, np.full(len(self.idx), -1), np.full(len(self.idx), e), learn=False, log=False)
                self.assertEqual(bool(np.concatenate(seen).any()), not flag)
        finally:
            R.observed = obs


class Branching(unittest.TestCase):
    """branch() shares logged arrays but nothing a later day writes to."""

    def test_branch_is_independent_and_replays(self):
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        b = W.branch(w)
        for x in (w, b):
            for _ in range(2):
                W.school_day(x)
        for f in w.__dataclass_fields__:
            u, v = getattr(w, f), getattr(b, f)
            if isinstance(u, np.ndarray):
                self.assertTrue(np.array_equal(u, v, equal_nan=True), f)
        b.theta += 1.0
        b.log[next(iter(b.log))].append(np.zeros(1))
        self.assertFalse(np.array_equal(w.theta, b.theta))
        self.assertEqual(len(b.log[next(iter(b.log))]), len(w.log[next(iter(w.log))]) + 1)


class Harness1101(unittest.TestCase):
    """HARNESS_1101 (blind target and harness review, 2026-11-01): each fix computes what it claims on a small
    synthetic input. On by default since D0038; Regressions checks that off reproduces the base run."""

    @classmethod
    def setUpClass(cls):
        import patterns as P
        cls.P = P

    def setUp(self):
        self.saved = (self.P.HARNESS_1101, W.N_LEARNERS, W.branch, W.test_score)

    def tearDown(self):
        self.P.HARNESS_1101, W.N_LEARNERS, W.branch, W.test_score = self.saved

    def test_default_on_and_override(self):
        self.assertEqual(self.P.HARNESS_1101, 1)  # D0038
        env = dict(os.environ, OVERRIDE="patterns.HARNESS_1101=0")
        out = subprocess.run([sys.executable, "-c", "import patterns; print(patterns.HARNESS_1101)"], cwd=HERE,
                             env=env, capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(out, "0")

    def test_loo_deciles_brute_force(self):
        rng = np.random.default_rng(3)
        n = 200
        n_ans = rng.integers(5, 60, n)
        s = rng.binomial(n_ans, rng.random(n)).astype(float)
        i = rng.integers(0, n, 500)
        y = (rng.random(500) < s[i] / n_ans[i]).astype(float)
        got = self.P.loo_deciles(s, n_ans, i, y)
        ok = n_ans >= 20
        edges = np.quantile(s[ok] / n_ans[ok], np.arange(0.1, 1.0, 0.1))
        for a, li, yi in zip(got, i, y):
            want = 1 + sum(e <= (s[li] - yi) / (n_ans[li] - 1) for e in edges) if ok[li] else 0
            self.assertEqual(a, want)

    def test_c4_thirds_by_domain_loo_accuracy(self):
        # 100 learners, 2 domains, 100 year-2 answers each: learner j has j right in domain 0 and 99 - j in domain 1
        W.N_LEARNERS = n = 100
        rows = [(j, d, k < (j if d == 0 else 99 - j), W.SUMMER_AT + 1) for j in range(n) for d in (0, 1) for k in range(100)]
        rows += [(j, 0, True, W.SUMMER_AT - 1) for j in range(n)]  # year 1: not counted
        lg = {f: np.array([r[c] for r in rows]) for c, f in enumerate(("learner", "domain", "correct", "day"))}
        m = ~lg["correct"] & (lg["day"] >= W.SUMMER_AT)
        third = self.P.c4_loo_thirds(lg, m)
        j, d = lg["learner"][m], lg["domain"][m]
        rank = np.where(d == 0, j, 99 - j)  # accuracy rank within the error's own domain
        # edges .297 and .693; an error's leave-one-out accuracy is rank / 99
        np.testing.assert_array_equal(third, np.select([rank <= 29, rank <= 68], [0, 1], 2))

    def test_ee1_m2_holdout(self):
        # the picking half favours option 2, the measured half option 1: the popular option is 2, its attraction
        # measured only on the other half
        n, items = 400, 30
        pick = np.random.default_rng(self.P.H1101_HOLDOUT).permutation(n) < n // 2
        rng = np.random.default_rng(5)
        K_ = np.zeros((n, items), int)
        wrong = rng.random((n, items)) < np.linspace(0.8, 0.1, n)[:, None]
        fav = np.broadcast_to(np.where(pick, 2, 1)[:, None], K_.shape)
        K_[wrong] = np.where(rng.random((n, items)) < 0.8, fav, 3)[wrong]
        attr, least = self.P.ee1_m2(K_)
        y = (K_ == 0)
        edges = np.quantile(y.mean(1), np.arange(0.1, 1.0, 0.1))
        dec = np.searchsorted(edges, (y.sum(1, keepdims=True) - y) / (items - 1), side="right") + 1
        for q in range(10):
            sel = ~pick[:, None] & (dec == q + 1)
            self.assertAlmostEqual(attr[q], float((K_ == 2)[sel].mean()), places=12)
            self.assertAlmostEqual(least[q], float((K_ == 1)[sel].mean()), places=12)
        self.assertEqual(max(attr), 0.0)  # the measured half never chooses the picking half's popular option
        self.assertGreater(least[0], least[9])

    def test_la_items(self):
        seen = []

        def fake(b, d, form=None, fmt="cr", raw=False, n_items=40, **_):
            seen.append(n_items)
            return np.random.default_rng(len(seen)).random((50, n_items)) < 0.6, None
        W.branch, W.test_score = (lambda w: w), fake
        for on, want in ((0, [40, 40]), (1, [20, 20, 40, 40])):  # on: the registered 20, then the old-harness _h0 keys at 40
            self.P.HARNESS_1101 = on
            seen.clear()
            self.P.la_formats(None)
            self.assertEqual(seen, want)


class Harness1101B(unittest.TestCase):
    """HARNESS_1101B (P1, SL1 and H1 review, 2026-11-01): P1's full model nests the general one; H1 is the chance an
    engaged error is followed by a help request, by median split. Off by default; Regressions checks that off
    reproduces the base run."""

    @classmethod
    def setUpClass(cls):
        import patterns as P
        cls.P = P

    def setUp(self):
        self.saved = (self.P.HARNESS_1101B, W.N_LEARNERS)

    def tearDown(self):
        self.P.HARNESS_1101B, W.N_LEARNERS = self.saved

    def test_default_off_and_override(self):
        self.assertEqual(self.P.HARNESS_1101B, 0)
        env = dict(os.environ, OVERRIDE="patterns.HARNESS_1101B=1")
        out = subprocess.run([sys.executable, "-c", "import patterns; print(patterns.HARNESS_1101B)"], cwd=HERE,
                             env=env, capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(out, "1")

    def test_p1_full_nests_general(self):
        # in sample, the nested full model's penalised log-likelihood is never below the general model's; the
        # per-component model is no superset, so it can fall below
        P = self.P
        ridge = 1e-2

        def objective(X, y, off, pen=None):
            pen = np.full(X.shape[1], ridge) if pen is None else pen
            b = P.fit_logistic(X, y, off, pen=pen)
            eta = np.column_stack([np.ones(len(y)), X]) @ b + off
            return float(np.sum(y * eta - np.logaddexp(0, eta)) - np.sum(pen * b[1:] ** 2) / 2)
        below = 0
        for seed in range(20):
            rng = np.random.default_rng(seed)
            n, q = 300, 1 + seed % 7
            level = rng.normal(size=n)
            nobs = rng.integers(1, 15, (n, q))
            c = rng.binomial(nobs, 1 / (1 + np.exp(-level[:, None])))
            each = P.logit((c + 1) / (nobs + 2))
            general = P.logit((c.sum(1) + 1) / (nobs.sum(1) + 2))[:, None]
            y = (rng.random(n) < 1 / (1 + np.exp(-level))).astype(float)
            off = rng.normal(scale=0.3, size=n)
            full = P.p1_nested(general, each)
            np.testing.assert_array_equal(full[:, 0], general[:, 0])
            g = objective(general, y, off)
            for lam in P.P1_RIDGE_GRID:  # whatever ridge the deviations take
                self.assertGreaterEqual(objective(full, y, off, P.p1_pen(full.shape[1], lam)), g - 1e-6, (seed, lam))
            below += objective(each, y, off) < g
        self.assertGreater(below, 0)  # the old full model is not nested: it fits worse than the general one somewhere

    def test_p1_keys(self):
        # a synthetic log: maths first attempts at components 2-7 driven by a general level only
        W.N_LEARNERS = n = 400
        rng = np.random.default_rng(11)
        level = rng.normal(size=n)
        rows = []
        for q in range(W.PER_DOMAIN):
            for j in range(n):
                for t in range(6):
                    rows.append((j, W.MATHS, q, q * W.DAYS_PER_COMP + t, rng.random() < 1 / (1 + np.exp(-level[j])),
                                 q * 10 + t))
        lg = {f: np.array([r[c] for r in rows]) for c, f in enumerate(("learner", "domain", "comp", "day", "correct", "item"))}
        self.P.HARNESS_1101B = 0
        old = self.P.p1_cold_nodes(lg)
        self.P.HARNESS_1101B = 1
        new = self.P.p1_cold_nodes(lg)
        self.assertEqual(set(new) - set(old), {"P1_share_1101b", "P1_gain_1101b", "P1_ridge_1101b"})
        for k in old:
            self.assertEqual(new[k], old[k], k)
        # no specific coupling: the per-component model under-fits out of sample; the nested one returns the general
        self.assertGreater(old["P1_share"], _SB.lit("model/checks.py@719-1"))
        self.assertLess(new["P1_share_1101b"], _SB.lit("model/checks.py@720-2"))
        self.assertEqual(len(new["P1_ridge_1101b"]), 2)  # one ridge per outer fold

    def test_h1_help_after_error(self):
        W.N_LEARNERS = 4
        d, y2 = W.MATHS, W.SUMMER_AT + 1
        # (learner, day, comp, hyper, domain, correct, help, behav, guess), in log order
        rows = [
            # learner 0 (bottom): error on comp 3, next on comp 3 asks help -> 1; error on comp 3, next attempt is on
            # comp 4 (no follow), then comp 3 the next day (other day: no follow) -> left out
            (0, y2, 3, -1, d, False, 0, 0, False), (0, y2, 3, -1, d, True, 1, 0, False),
            (0, y2, 3, -1, d, False, 0, 0, False), (0, y2, 4, -1, d, True, 2, 0, False),
            (0, y2 + 1, 3, -1, d, True, 1, 0, False),
            # a gamed, a protest and a rapid-guess error, each followed by help: not in the denominator
            (0, y2 + 2, 5, -1, d, False, 2, 1, True), (0, y2 + 2, 5, -1, d, False, 2, 1, True),
            (0, y2 + 2, 5, -1, d, False, 0, 4, True), (0, y2 + 2, 5, -1, d, True, 1, 0, False),
            (0, y2 + 2, 5, -1, d, False, 0, 0, True), (0, y2 + 2, 5, -1, d, True, 1, 0, False),
            # learner 1 (bottom): two engaged errors (one careless) on composite 2; the first is followed by a gamed
            # attempt (bottom-out help counts), the second by an attempt without help -> 1/2
            (1, y2, -1, 2, d, False, 0, 2, False), (1, y2, -1, 2, d, False, 2, 1, True),
            (1, y2, -1, 2, d, False, 0, 0, False), (1, y2, -1, 2, d, True, 0, 0, False),
            # learner 2 (top): error on comp 1 interleaved with comp 2, next comp-1 attempt has no help -> 0; another
            # domain and year 1 are not counted
            (2, y2, 1, -1, d, False, 0, 0, False), (2, y2, 2, -1, d, True, 1, 0, False),
            (2, y2, 1, -1, d, True, 0, 0, False),
            (2, y2, 1, -1, d + 1, False, 0, 0, False), (2, y2, 1, -1, d + 1, True, 1, 0, False),
            (2, W.SUMMER_AT - 1, 1, -1, d, False, 0, 0, False), (2, W.SUMMER_AT - 1, 1, -1, d, True, 1, 0, False),
            # learner 3 (top): no errors -> not averaged
            (3, y2, 1, -1, d, True, 0, 0, False), (3, y2, 1, -1, d, True, 0, 0, False),
        ]
        lg = {f: np.array([r[c] for r in rows])
              for c, f in enumerate(("learner", "day", "comp", "hyper", "domain", "correct", "help", "behav", "guess"))}
        pre = np.array([0.2, 0.4, 0.6, 0.8])
        out = self.P.h1_help_after_error(lg, pre)
        self.assertEqual(out["H1_bottom_1101b"], (1 + _SB.lit("model/checks.py@754-11")) / 2)
        self.assertEqual(out["H1_top_1101b"], 0.0)
        self.assertEqual((out["H1_n_bottom_1101b"], out["H1_n_top_1101b"]), (2, 1))
        self.assertAlmostEqual(out["H1_unfollowed_1101b"], 1 / 5)  # 5 engaged errors in maths year 2, one unfollowed


# The value and motivation switches, latest first. V8E2, V8E4, VALUE_UNITS, V8E5 and V8F were off when these tests were
# written and are on in the release base (D0027); each is built on the ones before it, so a test that turns one off, or
# reads the state before one, sets the whole stack.
VALUE_STACK = ("V8F_AF", "V8F", "V8E5", "VALUE_UNITS", "V8E4", "V8E2", "V8E", "SC_V7W", "EXT_TRANSIENT")
VALUE_STACK_DEFAULTS = {k: getattr(W, k) for k in VALUE_STACK}


def value_stack(case, *on):
    """Exactly the named switches of VALUE_STACK on, the rest off; the defaults come back when `case` ends."""
    assert set(on) <= set(VALUE_STACK), on
    case.addCleanup(lambda: [setattr(W, k, v) for k, v in VALUE_STACK_DEFAULTS.items()])
    for k in VALUE_STACK:
        setattr(W, k, int(k in on))


class V8E(unittest.TestCase):
    """v8e (sources of value) and EXT_TRANSIENT: defaults off, off path is the base update, own streams, bounds."""

    def setUp(self):
        self.saved = (W.V8E, W.EXT_TRANSIENT)

    def tearDown(self):
        W.V8E, W.EXT_TRANSIENT = self.saved

    def test_defaults_off(self):
        self.assertEqual((W.V8E, W.EXT_TRANSIENT), (0, 0))
        value_stack(self)  # V8E2, on by default (D0027), has v8_I and v8_u of its own
        w = W.build(0)
        for a in ("v8_I", "v8_u", "v8_ri", "v8_ru", "ext_out"):
            self.assertFalse(hasattr(w, a), a)

    def test_off_path_is_base_update(self):
        value_stack(self)
        w = W.build(0)
        w.beta += np.random.default_rng(1).normal(size=w.beta.shape)
        expect = w.value + W.RHO_VALUE * (w.beta - w.value)
        W.value_update(w)
        self.assertTrue(np.array_equal(w.value, expect))

    def test_one_place_relaxes_value(self):
        import inspect
        src = inspect.getsource(W)
        own = inspect.getsource(W.value_update) + inspect.getsource(W.v8e2_value_update)  # the latter only via the former
        self.assertEqual(src.count("RHO_VALUE *"), own.count("RHO_VALUE *"))
        self.assertIn("v8e2_value_update(w)", inspect.getsource(W.value_update))

    def test_streams_independent(self):
        """Switching V8E on draws nothing from the world's streams at build or in the first school week, and its
        own streams are seed + 7760 / 7761."""
        states = []
        for on in ((), ("V8E",)):
            value_stack(self, *on)
            w = W.build(3)
            states.append([w.rng.bit_generator.state, w.resp_rng.bit_generator.state])
            for _ in range(5):  # days 0-4: the first weekly update is on day 4
                W.school_day(w)
            states[-1].append(w.rng.bit_generator.state)
        self.assertEqual(states[0], states[1])
        w = W.build(3)
        self.assertTrue(np.array_equal(w.v8_u, np.random.default_rng(3 + 7761).normal(scale=w.v8_sdu, size=W.N_LEARNERS)))
        self.assertEqual(w.v8_ri.bit_generator.state, np.random.default_rng(3 + 7760).bit_generator.state)

    def test_support_share_by_construction(self):
        value_stack(self, "V8E")
        w = W.build(0)
        m = np.bincount(w.cls, weights=w.tsup) / np.bincount(w.cls)
        b = m[w.cls].var()
        self.assertAlmostEqual(b / (b + w.v8_sdu ** 2), W.V8E_ICC, places=12)

    def test_bounds(self):
        self.assertTrue(0 <= W.V8E_WB <= 0.30 and 0.20 <= W.V8E_WP <= 0.70 and 0.85 <= W.V8E_PHI_I <= 0.99)
        self.assertLessEqual(W.V8E_WB ** 2 + W.V8E_WP ** 2, 1.0)
        self.assertTrue(0 < W.V8E_PHI_U < 1 and 0 < W.V8E_ICC < 1 and 0 <= W.EXT_RETAIN < 1)

    def test_c_keeps_stationary_sd(self):
        """v8e_c: an AR(1) input scaled by c(f) and relaxed at RHO_VALUE has unit stationary SD (within 1%)."""
        rng = np.random.default_rng(5)
        for f in (0.9, 0.93, 0.975):
            x, v, out = 0.0, 0.0, []
            e = rng.standard_normal(400_000)
            for t in range(400_000):
                x = f * x + np.sqrt(1 - f ** 2) * e[t]
                v += W.RHO_VALUE * (W.v8e_c(f) * x - v)
                if t > 2000:
                    out.append(v)
            self.assertAlmostEqual(float(np.std(out)), 1.0, delta=0.02)  # 1% registered; ~.007 sampling SE here

    def test_ext_hits_decay(self):
        value_stack(self, "EXT_TRANSIENT")
        w = W.build(0)
        w.ext_out[0, W.MATHS] = 1000.0
        v = w.value[0, W.MATHS]
        W.school_day(w)
        self.assertAlmostEqual(w.ext_out[0, W.MATHS], 1000.0 * W.EXT_RETAIN, delta=0.5)
        self.assertGreater(w.value[0, W.MATHS] - v, 299.0)

    def test_adolescence_refused(self):
        value_stack(self, "V8E")
        w = W.build(0)
        w.adol = True
        with self.assertRaises(ValueError):
            W.value_update(w)


class V8E2(unittest.TestCase):
    """v8e2 (PREREGISTRATION, "v8e2: registration"): one switch, on by default (D0027); own streams; RATE_V's value term gone;
    weights per actual SD; test effort reads value only; registered ranges and grid steps (no constant at an edge)."""
    # registered ranges and steps: (low, high, step)
    RANGES = {"V8E2_LAM": (0.20, 0.80, 0.05), "V8E2_SIGMA": (0.50, 3.00, 0.25), "V8E2_TAU": (12, 72, 4),
              "V8E2_S": (0.30, 1.20, 0.03), "V8E2_A": (0.05, 0.60, 0.05), "V8E2_C": (-0.12, 0.12, 0.02),
              "V8E2_PHI": (0.05, 0.60, 0.05), "V8E2_PSI": (0.0, 0.50, 0.05), "V8E2_WB": (0.0, 0.75, 0.05),  # K37 bound (v8e5); v8e6's .85 withdrawn with v8e6 (review B3)
              "V8E2_WPC": (0.0, 0.22, 0.01), "V8E2_WPU": (0.10, 0.55, 0.03), "V8E2_PHI_I": (0.707, 0.976, 0.01),
              "V8E2_AS": (0.10, 1.00, 0.05), "V8E2_KB": (0.0, 2.0, 0.1)}

    def setUp(self):
        self.saved = (W.V8E2, W.V8E, W.SC_V7W, W.EXT_TRANSIENT)

    def tearDown(self):
        W.V8E2, W.V8E, W.SC_V7W, W.EXT_TRANSIENT = self.saved

    def test_default_on_and_off_adds_no_draw_state(self):
        self.assertEqual(W.V8E2, 1)  # release base (D0027)
        value_stack(self)
        w = W.build(0)
        for a in ("v8_I", "v8_u", "sc_rng"):
            self.assertFalse(hasattr(w, a), a)

    def test_exclusive_with_its_predecessors(self):
        W.V8E2 = 1
        for name in ("V8E", "SC_V7W", "EXT_TRANSIENT"):
            setattr(W, name, 1)
            with self.assertRaises(ValueError):
                W.build(0)
            setattr(W, name, 0)

    def test_streams(self):
        """V8E2 draws nothing from the world's streams at build; its own streams are seed + 7720 / 7760 / 7761."""
        states = []
        for on in ((), ("V8E2",)):
            value_stack(self, *on)
            w = W.build(3)
            states.append([w.rng.bit_generator.state, w.resp_rng.bit_generator.state])
        self.assertEqual(states[0], states[1])
        self.assertEqual(w.v8_ri.bit_generator.state, np.random.default_rng(3 + 7760).bit_generator.state)
        self.assertTrue(np.array_equal(w.v8_u, np.random.default_rng(3 + 7761).normal(scale=w.v8_sdu, size=W.N_LEARNERS)))
        g = np.random.default_rng(3 + 7720)
        self.assertTrue(np.array_equal(w.sc_g, g.standard_normal((W.N_LEARNERS, 1))))

    def test_rate_reads_no_value(self):
        W.V8E2 = 1
        w = W.build(0)
        r0 = W.rate(w)
        w.value += 5.0
        self.assertTrue(np.array_equal(r0, W.rate(w)))
        W.V8E2 = 0
        self.assertFalse(np.array_equal(r0, W.rate(w)))

    def test_weights_per_actual_sd(self):
        w = W.build(0)
        w.beta *= 3.7
        every = np.arange(W.N_LEARNERS)
        for d in W.TAUGHT:
            self.assertAlmostEqual(float(W.v8e2_hat(w.beta, every, d).std()), 1.0, places=6)

    def test_test_effort_reads_value_only(self):
        W.V8E2 = 1
        w = W.build(0)
        a, b = W.branch(w), W.branch(w)
        b.beta += np.random.default_rng(2).normal(size=b.beta.shape)
        self.assertTrue(np.array_equal(W.test_score(a, W.MATHS), W.test_score(b, W.MATHS)))

    def test_value_lowers_quitting(self):
        W.V8E2 = 1
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        q0 = W.quit_chance(w, idx, W.MATHS)
        w.value[:, W.MATHS] += 0.5 * w.value[:, W.MATHS].std()
        self.assertTrue(np.all(W.quit_chance(w, idx, W.MATHS) < q0))

    def test_value_update_split_support(self):
        """One weekly step equals the registered set point: SIG0 [w_B z(beta) + w_Pc z(P class) + w_Pu c z(P within)
        + w_I c I]; nothing relaxes toward beta beyond w_B. V8E2 without V8F, which replaces this update."""
        value_stack(self, "V8E2")
        w = W.build(0)
        ri, ru = copy.deepcopy(w.v8_ri), copy.deepcopy(w.v8_ru)
        v0, I0, u0 = w.value.copy(), w.v8_I.copy(), w.v8_u.copy()
        W.value_update(w)
        n, D = W.N_LEARNERS, W.N_DOMAINS
        eps = (0.3 * ri.standard_normal((n, 1)) + 0.5 * ri.standard_normal((n, D))) / W.V8E_SIG0
        I = W.V8E2_PHI_I * I0 + np.sqrt(1 - W.V8E2_PHI_I ** 2) * eps
        u = W.V8E_PHI_U * u0 + np.sqrt(1 - W.V8E_PHI_U ** 2) * ru.normal(scale=w.v8_sdu, size=n)
        P = w.tsup + u
        Pc = (np.bincount(w.cls, weights=P) / np.bincount(w.cls))[w.cls]
        z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-9)
        wi = np.sqrt(1 - W.V8E2_WB ** 2 - W.V8E2_WPC ** 2 - W.V8E2_WPU ** 2)
        tgt = W.V8E_SIG0 * (W.V8E2_WB * z(w.beta) + (W.V8E2_WPC * z(Pc) + W.V8E2_WPU * W.v8e_c(W.V8E_PHI_U) * z(P - Pc))[:, None]
                            + wi * W.v8e_c(W.V8E2_PHI_I) * I)
        self.assertTrue(np.allclose(w.value, v0 + W.RHO_VALUE * (tgt - v0), rtol=0, atol=1e-12))

    # Recorded in the calibration records: k_beta fits at 0 (v8e2; its term is absent under V8E4). w_B sat at its old bound
    # .30 (v8e4); from v8e5 its range is 0-.75 (K37) and it fits .40, interior.
    # psi is 0 in the release base (D0027: .30 -> 0), the lower bound of its range.
    AT_EDGE = {"V8E2_KB", "V8E2_PSI"}

    def test_no_constant_at_an_edge(self):
        """Lemma for the edge rule: every fitted V8E2 constant lies inside its registered range; those within one grid
        step of a bound (inclusive: "at or within one step") are exactly the ones the calibration records declare (then
        the version is NOT ADOPTABLE)."""
        edge = set()
        for name, (lo, hi, step) in self.RANGES.items():
            v = getattr(W, name)
            self.assertTrue(lo - 1e-9 <= v <= hi + 1e-9, f"{name} {v} outside [{lo}, {hi}]")
            if not lo + step + 1e-9 < v < hi - step - 1e-9:
                edge.add(name)
        self.assertEqual(edge, self.AT_EDGE)
        self.assertAlmostEqual(W.V8E2_AV, W.V8E2_AS / 4)  # a_V / a_S = 1/4 at calibration
        self.assertLess(W.V8E2_WB ** 2 + W.V8E2_WPC ** 2 + W.V8E2_WPU ** 2, 1.0)

    def test_adolescence_refused(self):
        W.V8E2 = 1
        w = W.build(0)
        w.adol = True
        with self.assertRaises(ValueError):
            W.value_update(w)


class GuessNoRetrieval(unittest.TestCase):
    """GUESS_NO_RETRIEVAL (W1b; review): an attempt flagged guess (rapid guess, gaming, harvesting, protest)
    leaves every retrieval record as it was when on, on short and composite items, and gamed attempts train no
    discrimination and carry no misconception error; when off (the current base) records move. Each gate has its own
    off-moves assertion, so removing any one is caught."""
    MEMORY = ("stab", "rev_day", "half", "last_prac", "day_tried", "day_succ", "prac_n", "span")

    def setUp(self):
        self.saved = W.GUESS_NO_RETRIEVAL

    def tearDown(self):
        W.GUESS_NO_RETRIEVAL = self.saved

    @staticmethod
    def _world():
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        w.day += 1
        w.day_tried[:] = False
        w.day_succ[:] = False
        k = W.comp(0, 0)
        w.item_dist[w.practice_items[k, :w.practice_n[k]]] = 0.3  # far items: a right guess would widen the span
        e = next(e for e, (dd, _) in enumerate(w.hyper) if dd == 0)
        comps = list(w.hyper[e][1])
        w.last_prac[:, comps] = np.maximum(w.last_prac[:, comps], 0)
        return w, e, comps

    def _rapid(self):
        w, e, comps = self._world()
        idx = np.arange(W.N_LEARNERS)
        n = len(idx)
        half = idx % 2 == 0
        b = W.branch(w)
        a = W.branch(b)
        W.attempt(a, idx, 0, np.full(n, W.comp(0, 0)), np.full(n, -1), tau=np.full(n, -9.0), help_ok=False, log=False)
        W.attempt(a, idx, 0, np.where(half, W.comp(0, 0), -1), np.where(half, -1, e), tau=np.full(n, -9.0),
                  help_ok=False, log=False)
        return b, a, comps

    def _gamed(self):
        w, _, _ = self._world()
        idx = np.arange(W.N_LEARNERS)
        n = len(idx)
        w.gaming[:, 0] = 50  # every learner mid-burst: behaviour 1 on every free attempt
        b = W.branch(w)
        a = W.branch(b)
        n0 = len(W.logs(a)["learner"]) if a.log else 0
        for q in (1, 2, 1):  # alternating: under IL_D1 (on since D0063) only a choice that follows a different
            W.attempt(a, idx, 0, np.full(n, W.comp(0, q)), np.full(n, -1), log=True,  # component trains discrimination
                      sel_hi=W.PER_DOMAIN - 1)  # both neighbours open to choice
        lg = {k: v[n0:] for k, v in W.logs(a).items()}
        gamed = np.ones(n, bool)
        np.logical_and.at(gamed, lg["learner"].astype(int), lg["behav"] == 1)
        return b, a, gamed

    def test_default_on(self):
        self.assertEqual(W.GUESS_NO_RETRIEVAL, 1)  # adopted 2026-11-01 after review

    def test_on_rapid_guesses_move_no_record(self):
        W.GUESS_NO_RETRIEVAL = 1
        b, a, _ = self._rapid()
        for k in self.MEMORY + ("theta",):
            self.assertTrue(np.array_equal(getattr(b, k), getattr(a, k)), k)

    def test_on_gaming_moves_no_record_discrimination_or_misconception(self):
        W.GUESS_NO_RETRIEVAL = 1
        b, a, g = self._gamed()
        self.assertGreater(g.sum(), 50)  # most learners gamed all three attempts
        for k in self.MEMORY + ("discrim", "theta", "sc"):  # sc: correct_error's schema cue (B1)
            self.assertTrue(np.array_equal(getattr(b, k)[g], getattr(a, k)[g]), k)

    def test_off_each_gate_moves(self):
        W.GUESS_NO_RETRIEVAL = 0
        b, a, comps = self._rapid()
        for k in ("half", "last_prac", "day_tried", "day_succ", "prac_n", "span"):
            self.assertFalse(np.array_equal(getattr(b, k), getattr(a, k)), k)
        self.assertFalse(np.array_equal(b.last_prac[:, comps], a.last_prac[:, comps]), "composite last_prac")
        self.assertFalse(np.array_equal(b.prac_n[:, comps], a.prac_n[:, comps]), "composite prac_n")
        self.assertFalse(np.array_equal(b.half[:, comps], a.half[:, comps]), "composite spacing")

    def test_off_gaming_moves_discrimination(self):
        W.GUESS_NO_RETRIEVAL = 0
        b, a, g = self._gamed()
        self.assertFalse(np.array_equal(b.discrim[g], a.discrim[g]))


class CopyNoRetrieval(unittest.TestCase):
    """COPY_NO_RETRIEVAL (PREREGISTRATION, "Defect fix: copied answers earn no retrieval credit"): a handed answer
    (support ANSWER_AI) leaves every retrieval record as it was; seeing the answer still raises familiarity. On by
    default (adopted 2026-11-01 after review)."""
    MEMORY = ("theta", "stab", "rev_day", "half", "last_prac", "day_tried", "day_succ", "prac_n", "span")

    @classmethod
    def setUpClass(cls):
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        w.day += 1  # a new day, so spacing and the day's flags would respond to a retrieval
        w.day_tried[:] = False
        w.day_succ[:] = False
        d = 0
        cls.e = next(e for e, (dd, _) in enumerate(w.hyper) if dd == d)
        comps = list(w.hyper[cls.e][1])
        w.last_prac[:, comps] = np.maximum(w.last_prac[:, comps], 0)  # practised before: the composite's spacing responds
        k = W.comp(d, 0)
        w.item_dist[w.practice_items[k, :w.practice_n[k]]] = 0.3  # far items: a right answer would widen the span
        cls.w, cls.idx, cls.d = w, np.arange(W.N_LEARNERS), d

    def setUp(self):
        self.saved = W.COPY_NO_RETRIEVAL

    def tearDown(self):
        W.COPY_NO_RETRIEVAL = self.saved

    def handed(self, attempt=None):
        """Every learner is handed the answer on the component in progress, then half on it again and half on a
        composite item. Returns the world before and after, the RNG state after, and the answers."""
        attempt = attempt or W.attempt
        b = W.branch(self.w)
        a = W.branch(b)
        n = len(self.idx)
        half = self.idx % 2 == 0
        k_short, e_comp = np.where(half, W.comp(self.d, 0), -1), np.where(half, -1, self.e)
        sup = np.full(n, W.ANSWER_AI)
        y1 = attempt(b, self.idx, self.d, np.full(n, W.comp(self.d, 0)), np.full(n, -1), support=sup, help_ok=False,
                     log=False)
        y2 = attempt(b, self.idx, self.d, k_short, e_comp, support=sup, help_ok=False, log=False)
        return a, b, b.rng.bit_generator.state, np.concatenate([y1, y2])

    def moved(self, a, b):
        return [f for f in self.MEMORY if not np.array_equal(getattr(a, f), getattr(b, f), equal_nan=True)]

    def test_default_on(self):
        self.assertEqual(W.COPY_NO_RETRIEVAL, 1)

    def test_handed_answer_is_not_a_retrieval(self):
        W.COPY_NO_RETRIEVAL = 1
        a, b, _, y = self.handed()
        self.assertGreater(y.mean(), 0.9)  # the answers were right: a retrieval would have earned credit
        self.assertEqual(self.moved(a, b), [])
        k = W.comp(self.d, 0)
        self.assertTrue((b.fam[:, k] > a.fam[:, k]).all())  # seeing the answer still counts

    def test_switch_adds_no_draw(self):
        W.COPY_NO_RETRIEVAL = 0
        _, _, s0, y0 = self.handed()
        W.COPY_NO_RETRIEVAL = 1
        _, _, s1, y1 = self.handed()
        self.assertEqual(s0, s1)
        np.testing.assert_array_equal(y0, y1)

    def test_mutations_are_caught(self):
        """The defect (switch off) and attempt with any one gate removed each move a record the check reads."""
        import inspect
        W.COPY_NO_RETRIEVAL = 0
        a, b, _, _ = self.handed()
        self.assertTrue({"stab", "rev_day", "half", "last_prac", "day_tried", "day_succ", "prac_n", "span"}
                        <= set(self.moved(a, b)), self.moved(a, b))
        src = inspect.getsource(_unwrapped(W.attempt))
        mutants = [("stab", "keep = ~guess & retr", "keep = ~guess"),
                   ("half", "space(w, ir, kr, cal, yr, g[r])", "space(w, i, k, cal, y[is_short], g)"),
                   ("day_succ", "w.day_succ[ir[yr], kr[yr]] = True", "w.day_succ[i[y[is_short]], k[y[is_short]]] = True"),
                   ("day_tried", "w.day_tried[ir, kr] = True", "w.day_tried[i, k] = True"),
                   ("last_prac", "w.last_prac[ir, kr] = cal", "w.last_prac[i, k] = cal"),
                   ("prac_n", "w.prac_n[ir, kr] += 1", "w.prac_n[i, k] += 1"),
                   ("span", "far = y[is_short] & r & (", "far = y[is_short] & ("),
                   ("half", "space(w, i[sp_m], np.full(int(sp_m.sum()), c_), cal, y[m][sp_m], gain[m][sp_m])", "space(w, i, np.full(len(i), c_), cal, y[m], gain[m])"),
                   ("last_prac", "w.last_prac[np.ix_(ir, comps)] = cal", "w.last_prac[np.ix_(i, comps)] = cal"),
                   ("prac_n", "w.prac_n[np.ix_(ir, comps)] += 1", "w.prac_n[np.ix_(i, comps)] += 1")]
        for field, old, new in mutants:
            self.assertEqual(src.count(old), 1, old)
            ns = dict(vars(W), COPY_NO_RETRIEVAL=1)
            exec(compile(src.replace(old, new), "world_mutant", "exec"), ns)
            a, b, _, _ = self.handed(ns["attempt"])
            self.assertIn(field, self.moved(a, b), old)


class V8E4(unittest.TestCase):
    """v8e4 (PREREGISTRATION, "v8e4: registration"): one switch on V8E2, on by default (D0027); effort and test effort read no
    self-concept, pi or class incentive beyond their registered places; the identity term has no main effects; e_S 0 is
    the term's absence; the HARNESS_1101B keys have registered bands."""

    def setUp(self):
        self.saved = (W.V8E2, W.V8E4, W.V8E4_ES)

    def tearDown(self):
        W.V8E2, W.V8E4, W.V8E4_ES = self.saved

    def test_default_on_and_needs_v8e2(self):
        self.assertEqual(W.V8E4, 1)  # release base (D0027)
        value_stack(self, "V8E4")
        with self.assertRaisesRegex(ValueError, "V8E4 is built on"):
            W.build(0)

    def test_practice_effort_reads_no_self_concept(self):
        W.V8E2 = W.V8E4 = 1
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        a, b = W.branch(w), W.branch(w)
        b.beta += np.random.default_rng(2).normal(size=b.beta.shape)
        self.assertTrue(np.array_equal(W.effort(a, idx, W.MATHS), W.effort(b, idx, W.MATHS)))

    def test_test_effort_reads_value_only(self):
        W.V8E2 = W.V8E4 = 1
        W.V8E4_ES = 0.0
        w = W.build(0)
        a, b = W.branch(w), W.branch(w)
        b.pi += 1.0
        b.incentive += 1.0
        b.beta += np.random.default_rng(3).normal(size=b.beta.shape)
        self.assertTrue(np.array_equal(W.test_score(a, W.MATHS), W.test_score(b, W.MATHS)))
        W.V8E4_ES = 0.3  # with e_S > 0 the test reads self-concept directly
        a, b = W.branch(w), W.branch(w)
        b.beta += np.random.default_rng(3).normal(size=b.beta.shape)
        self.assertFalse(np.array_equal(W.test_score(a, W.MATHS), W.test_score(b, W.MATHS)))

    def test_identity_interaction_has_no_main_effects(self):
        """At mean identity, difficulty does not move effort; at mean difficulty, identity does not (both centred)."""
        W.V8E2 = W.V8E4 = 1
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        d = W.MATHS
        w.yesterday_acc[:, d] = np.random.default_rng(4).uniform(0.2, 0.9, W.N_LEARNERS)
        base = W.branch(w)
        base.ident[:, d] = base.ident[:, d].mean()  # everyone at mean identity
        moved = W.branch(base)
        moved.yesterday_acc[:, d] = 1 - moved.yesterday_acc[:, d]  # difficulty changes, its mean too
        moved.yesterday_acc[:, d] += base.yesterday_acc[:, d].mean() - moved.yesterday_acc[:, d].mean()
        self.assertTrue(np.allclose(W.effort(base, idx, d), W.effort(moved, idx, d), atol=1e-12))

    def test_es_zero_is_absence(self):
        W.V8E2 = W.V8E4 = 1
        W.V8E4_ES = 0.0
        w = W.build(0)
        self.assertTrue(np.all(W.v8e4_es(w, np.arange(W.N_LEARNERS), W.MATHS) == 0))
        W.V8E4 = 0
        self.assertEqual(W.v8e4_es(w, np.arange(W.N_LEARNERS), W.MATHS), 0)

    def test_floor_reads_tau(self):
        W.V8E2 = W.V8E4 = 1
        w = W.build(0)
        tau = np.linspace(-3, 1, W.N_LEARNERS)
        self.assertTrue(np.array_equal(W.v8e2_floor_tau(w, np.arange(W.N_LEARNERS), W.MATHS, tau), tau))

    def test_harness_1101b_bands_registered(self):
        import targets as T
        import patterns as P
        self.assertEqual(T.BANDS_1101B["P1_share_1101b"], P.BANDS["P1_share"])
        self.assertEqual(T.BANDS_1101B["P1_gain_1101b"], P.BANDS["P1_gain"])
        self.assertEqual(T.BANDS_1101B["H1_bottom_1101b"], P.BANDS["H1_bottom"])
        self.assertEqual(T.BANDS_1101B["H1_top_1101b"], P.BANDS["H1_top"])
        ok = {"P1_share_1101b": _SB.lit("model/checks.py@1219-3"), "P1_gain_1101b": _SB.lit("model/checks.py@1219-4"), "H1_bottom_1101b": _SB.lit("model/checks.py@1219-5"), "H1_top_1101b": _SB.lit("model/checks.py@1219-6")}
        self.assertEqual(T.passes_1101b(ok), {"P1": True, "H1": True})
        self.assertFalse(T.passes_1101b(dict(ok, H1_bottom_1101b=_SB.lit("model/checks.py@1221-12"), H1_top_1101b=_SB.lit("model/checks.py@1221-13")))["H1"])  # top > bottom

    def test_job_runs_every_zero_arm(self):
        """The job runs v8e4 and its zero arms on every counted seed (PROCESS near-null rule), then the scorer."""
        job = (HERE / "jobs" / "v8e4-tests.sh").read_text()
        for arm in ("v8e4", "es0", "wb0"):
            self.assertIn(f'for s in 14 15 16 17 18; do echo "{arm} $s"', job)
        import score_v8e4 as S
        self.assertEqual(set(S.ZERO_ARMS), {"es0", "wb0"})
        self.assertIn("python3 score_v8e4.py", job)

    def test_scorer_decides_p1_h1_by_passes_1101b(self):
        """The registered scorer takes P1 and H1 from targets.passes_1101b (not the runs' old checks) and uses the
        HARNESS_1101B keys for their edge-sitting rule."""
        import targets as T
        import score_v8e4 as S
        d = json.loads((HERE / "out" / "patterns-v7k-ee-wt500-cnr-seed0.json").read_text())
        d["stats"].update({"P1_share_1101b": _SB.lit("model/checks.py@1238-7"), "P1_gain_1101b": _SB.lit("model/checks.py@1238-8"), "H1_bottom_1101b": _SB.lit("model/checks.py@1238-9"), "H1_top_1101b": _SB.lit("model/checks.py@1238-10")})
        calls, real = [], T.passes_1101b
        T.passes_1101b = lambda st: calls.append(st) or {"P1": "sentinel-P1", "H1": "sentinel-H1"}
        try:
            c = S.passes(d)
        finally:
            T.passes_1101b = real
        self.assertEqual(len(calls), 1)
        self.assertEqual((c["P1"], c["H1"]), ("sentinel-P1", "sentinel-H1"))
        self.assertEqual([k for k, _ in S.deciding_keys("P1")], ["P1_share_1101b", "P1_gain_1101b"])
        self.assertEqual([k for k, _ in S.deciding_keys("H1")], ["H1_bottom_1101b", "H1_top_1101b"])
        self.assertFalse(S.live("SL1"))  # its deciding statistic is in doubt


class ValueUnits(unittest.TestCase):
    """VALUE_UNITS: off (or V8E2 off) returns raw value exactly; on with V8E2, the cohort's value_units has mean VU_MU and
    SD VU_SD, is a monotone map of raw value, and a column list gives the same as each column alone."""

    def setUp(self):
        self.saved = (W.V8E2, W.VALUE_UNITS)

    def tearDown(self):
        W.V8E2, W.VALUE_UNITS = self.saved

    def test_default_on_and_off_is_raw(self):
        self.assertEqual(W.VALUE_UNITS, 1)  # release base (D0027)
        value_stack(self, "V8E2")
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        w.value += np.random.default_rng(3).normal(size=w.value.shape)
        self.assertTrue(np.array_equal(W.value_units(w, idx, W.MATHS), w.value[:, W.MATHS]))
        value_stack(self, "VALUE_UNITS")  # V8E2 off: still raw
        self.assertTrue(np.array_equal(W.value_units(w, idx, [0, 1]), w.value[:, [0, 1]]))

    def test_on_rescales(self):
        W.V8E2, W.VALUE_UNITS = 1, 1
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        w.value = 0.3 + 0.5 * np.random.default_rng(4).normal(size=w.value.shape)
        u = W.value_units(w, idx, W.MATHS)
        self.assertAlmostEqual(u.mean(), W.VU_MU, places=6)
        self.assertAlmostEqual(u.std(), W.VU_SD, places=4)
        self.assertTrue(np.all(np.diff(u[np.argsort(w.value[:, W.MATHS])]) >= 0))
        cols = W.value_units(w, idx, [W.MATHS, 1])
        self.assertTrue(np.allclose(cols[:, 0], u) and np.allclose(cols[:, 1], W.value_units(w, idx, 1)))

    def test_gaming_and_task_read_value_units(self):
        src = open(W.__file__).read()
        self.assertIn("-GAME_VALUE * value_units(w, idx, d)", src)
        self.assertIn("tau = (0.5 * value_units(w, idx, list(", src)


class V8E5(unittest.TestCase):
    """v8e5: on by default (D0027); needs V8E2, V8E4 and VALUE_UNITS; with the self-concept weights 0 and the value weights at
    V8E2_OPT / V8E2_QUIT it restates v8e4 exactly (a school day, same draws); quitting falls with either belief; the
    stats readouts equal v8e4's."""

    def setUp(self):
        self.saved = (W.V8E2, W.V8E4, W.VALUE_UNITS, W.V8E5, W.V8E5_OV, W.V8E5_OS, W.V8E5_QV, W.V8E5_QS, W.V8E5_CPI)

    def tearDown(self):
        (W.V8E2, W.V8E4, W.VALUE_UNITS, W.V8E5, W.V8E5_OV, W.V8E5_OS, W.V8E5_QV, W.V8E5_QS, W.V8E5_CPI) = self.saved

    def test_r0_keeps_the_mean_rate(self):
        x = np.random.default_rng(0).normal(size=2_000_000)
        old = np.maximum(0, 0.6 * x + 0.3).mean()
        self.assertAlmostEqual(W.V8E5_R0, old, places=3)
        for c in (0.0, 0.3, 0.8):
            self.assertAlmostEqual((W.V8E5_R0 * np.exp(c * x - c * c / 2)).mean(), old, places=2)

    def test_new_rate_form_has_no_zero_floor(self):
        src = open(W.__file__).read()
        self.assertIn("V8E5_R0 * np.exp(V8E5_CPI * w.pi - V8E5_CPI ** 2 / 2 + opt_logit)", src)

    def test_default_on_and_guard(self):
        self.assertEqual(W.V8E5, 1)  # release base (D0027)
        value_stack(self, "V8E2", "V8E4", "V8E5")
        with self.assertRaisesRegex(ValueError, "V8E5 is built on"):
            W.build(0)

    def _day(self, v8e5):
        value_stack(self, "V8E2", "V8E4", "VALUE_UNITS", *(("V8E5",) if v8e5 else ()))  # no V8F: it needs V8E5
        w = W.build(0)
        w.day = W.SUMMER_AT
        W.school_day(w)
        return w

    def test_restates_v8e4(self):
        W.V8E5_OV, W.V8E5_OS, W.V8E5_QV, W.V8E5_QS = W.V8E2_OPT, 0.0, W.V8E2_QUIT, 0.0
        W.V8E5_CPI = -1.0  # the old optional-rate form
        a, b = self._day(0), self._day(1)
        for k in ("opt_n", "quit_days", "prac_days", "theta"):
            self.assertTrue(np.array_equal(getattr(a, k), getattr(b, k)), k)

    def test_quitting_falls_with_both_beliefs(self):
        W.V8E2 = W.V8E4 = W.VALUE_UNITS = W.V8E5 = 1
        W.V8E5_QV, W.V8E5_QS = 0.2, 0.2
        w = W.build(0)
        idx = np.arange(W.N_LEARNERS)
        q0 = W.quit_chance(w, idx, W.MATHS)
        hi = W.branch(w)
        hi.beta[idx[:10], W.MATHS] += 5.0
        self.assertTrue(np.all(W.quit_chance(hi, idx[:10], W.MATHS) < q0[:10]))
        hv = W.branch(w)
        hv.value[idx[:10], W.MATHS] += 5.0
        self.assertTrue(np.all(W.quit_chance(hv, idx[:10], W.MATHS) < q0[:10]))

    def test_stats_readouts_match_v8e4(self):
        import patterns as P
        rng = np.random.default_rng(0)
        n = 300
        v8 = {"value_y2": rng.normal(size=n), "beta_y2": rng.normal(size=n), "effort_y2": rng.normal(size=n)}
        class Wd:  # minimal world: weekly optional attempts and year-2 counts
            opt_wk = rng.poisson(1.0, size=(n, 8))
            opt_n = rng.poisson(5.0, size=(n, W.N_DOMAINS)).astype(float)
            pi = rng.normal(size=n)
        pre = rng.normal(size=n)
        out = P.v8e5_stats(Wd, v8, pre, pre, 5)
        r2 = np.random.default_rng(5 + 7791)
        vr, sr = P.readout(v8["value_y2"], 0.80, r2), P.readout(v8["beta_y2"], 0.85, r2)
        self.assertAlmostEqual(out["V8E5_EV1_sc_value_r"], P.corr(sr, vr), places=10)
        Wd.opt_n[:, W.MATHS] = np.exp(0.5 * (sr - sr.mean()) / sr.std() + 1.0)  # volume rises with self-concept only
        out = P.v8e5_stats(Wd, v8, pre, pre, 5)
        self.assertGreater(out["V8E5_VP3b_sc_volume_b"], 0.3)
        self.assertLess(abs(out["V8E5_VP3_value_volume_b"]), 0.15)
        Wd.opt_wk = np.zeros((n, 8))
        self.assertTrue(np.isnan(P.v8e5_stats(Wd, v8, pre, pre, 5)["V8E5_CC2_value_choice_sign"]))


class V8E6Stats(unittest.TestCase):
    """v8e6's VS6 estimator recovers a planted within-person AR(1) under a random intercept (and fails if the
    intercept is ignored); the waves are taken without a draw (VS6_DAYS)."""

    def _panel(self, phi, s_i=1.0, s_w=1.0, n=40000, T=5, seed=0):
        rng = np.random.default_rng(seed)
        I = rng.normal(scale=np.sqrt(s_i), size=n)
        x = rng.normal(scale=np.sqrt(s_w), size=n)
        waves = []
        for _ in range(T):
            waves.append(I + x)
            x = phi * x + rng.normal(scale=np.sqrt(s_w * (1 - phi ** 2)), size=n)
        return waves

    def test_recovers_phi(self):
        import patterns as P
        for phi in (0.2, 0.46, 0.7):
            v8 = {"vs6": [np.zeros(40000)] + self._panel(phi), "b": np.random.default_rng(1).normal(size=40000)}
            v8["vs6_beta"] = [x + np.random.default_rng(3).normal(size=40000) for x in v8["vs6"]]
            v8["value_y2"] = v8["vs6"][3]
            v8["value_end"] = v8["vs6"][5]
            out = P.v8e6_stats(v8, np.random.default_rng(2).normal(size=40000), 0)
            self.assertAlmostEqual(out["V8E6_VS6_within_ar"], phi, delta=0.05)

    def test_naive_lag1_r_would_differ(self):  # the random intercept matters: lag-1 r is far above phi
        w = self._panel(0.2)
        self.assertGreater(np.corrcoef(w[0], w[1])[0, 1], 0.5)


class V8F(unittest.TestCase):
    """v8f (reviews/2026-11-01-v8f-r2-design-and-stub.md): on by default (D0027); needs the stack; shares bounded; beta_sv = beta -
    beta_ach is self-concept's non-achievement part: with sigma 0 and no attribution hits it stays exactly 0, an
    attribution hit moves it (and beta_bar); the state is AR(1) with white innovations; a 12-week summer step runs once."""
    STACK = ("V8E2", "V8E4", "VALUE_UNITS", "V8E5", "V8F")

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in self.STACK + ("V8E2_SIGMA", "AB_BETA", "V8F_HS", "N_LEARNERS")}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def _on(self):
        for k in self.STACK:
            setattr(W, k, 1)
        W.N_LEARNERS = 300

    def test_default_on_and_guards(self):
        self.assertEqual(W.V8F, 1)  # release base (D0027)
        value_stack(self, "V8F")
        with self.assertRaisesRegex(ValueError, "V8F is built on"):
            W.build(0)
        self._on()
        W.V8F_HS = 0.95
        with self.assertRaisesRegex(ValueError, "V8F shares exceed 1"):
            W.build(0)

    def test_shadow_isolates_non_achievement_part(self):
        self._on()
        W.V8E2_SIGMA, W.AB_BETA = 0.0, 0.0
        w = W.build(0)
        for _ in range(25):
            W.school_day(w)
        self.assertLess(np.abs(w.beta - w.f_bach).max(), 1e-9)
        self.assertLess(np.abs(w.f_bbar).max(), 1e-9)

    def test_attribution_hit_moves_beta_sv(self):
        self._on()
        W.V8E2_SIGMA = 0.0
        W.AB_BETA = 0.05
        w = W.build(0)
        for _ in range(25):
            W.school_day(w)
        self.assertGreater(np.abs(w.beta - w.f_bach).max(), 1e-3)
        self.assertGreater(np.abs(w.f_bbar).max(), 1e-4)

    def test_value_reads_parts_and_summer_step_once(self):
        self._on()
        w = W.build(0)
        self.assertTrue(np.allclose(w.value, W.v8f_value(w)))
        w.day = W.SUMMER_AT
        W.v8f_value_update(w)
        self.assertTrue(w.f_summer)
        st = w.f_rS.bit_generator.state
        W.v8f_value_update(w)  # no second summer step: one draw block only
        self.assertTrue(w.f_summer)



class V8FAF(unittest.TestCase):
    """V8F_AF (traces/v8faf_fit.md): default 0; 3 (R2) and any mode without V8F refused; no mode draws (every stream's
    state after 12 school days equals mode 0's); P's c_A is c_A95 at age 9.5 and clipped to [0, c_Amax]; R1's f_slow
    starts at f_bach; R3's sigma is V8E2_SIGMA at 9.5."""
    STACK = V8F.STACK
    KEYS = STACK + ("V8F_AF", "V8F_CA95", "V8F_CA_K", "V8F_CA_MAX", "V8F_SIG_NU", "V8F_R1_INIT", "N_LEARNERS")

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in self.KEYS}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def _on(self, mode):
        for k in self.STACK:
            setattr(W, k, 1)
        W.N_LEARNERS, W.V8F_AF = 300, mode

    def test_default_and_guards(self):
        self.assertEqual(W.V8F_AF, 0)
        value_stack(self, "V8F_AF")  # V8F, on by default (D0027), off
        with self.assertRaisesRegex(ValueError, "V8F_AF takes"):
            W.build(0)
        self._on(3)
        with self.assertRaisesRegex(ValueError, "V8F_AF takes"):
            W.build(0)

    def test_no_mode_draws(self):
        """A mode adds no draw: P at kappa 0 and c_A95 = V8F_CA, and R3 at nu 0, reproduce mode 0 exactly (every
        stream's state and value after 12 school days); R1 leaves the value stack's own streams where mode 0 leaves
        them (its main stream moves only because behaviour reads a different value)."""
        def run(mode, **kw):
            self._on(mode)
            for k, v in kw.items():
                setattr(W, k, v)
            w = W.build(0)
            for _ in range(12):
                W.school_day(w)
            return w, [g.bit_generator.state for g in (w.rng, w.f_rS, w.f_re, w.sc_rng, w.v8_ri, w.v8_ru)]
        w0, ref = run(0)
        for mode, kw in ((1, {"V8F_CA_K": 0.0, "V8F_CA95": W.V8F_CA, "V8F_CA_MAX": W.V8F_CA}), (4, {"V8F_SIG_NU": 0.0})):
            w, st = run(mode, **kw)
            self.assertEqual(st, ref, f"V8F_AF {mode} drew")
            self.assertTrue(np.array_equal(w.value, w0.value))
        w, st = run(2)
        self.assertEqual(st[1:], ref[1:], "V8F_AF 2 drew on the value stack's streams")
        w, st = run(2, V8F_R1_INIT=1)
        self.assertEqual(st[1:], ref[1:], "V8F_R1_INIT 1 drew on the value stack's streams")

    def test_r1_init_weights_only_observed_weeks(self):
        self._on(2)
        W.V8F_R1_INIT = 1
        w = W.build(0)
        while w.f_slow_w == 0.0:
            W.school_day(w)
        self.assertTrue(np.allclose(w.f_slow, w.f_bach))  # one weekly update: f_slow is that week's f_bach

    def test_forms(self):
        self._on(1)
        w = W.build(0)
        w.day = 180
        self.assertEqual(W.v8f_ca(w), W.V8F_CA95)
        W.V8F_CA_K = 10.0
        w.day = 360
        self.assertEqual(W.v8f_ca(w), W.V8F_CA_MAX)
        w.day = 0
        self.assertEqual(W.v8f_ca(w), 0.0)
        self._on(2)
        w = W.build(0)
        self.assertTrue(np.array_equal(w.f_slow, w.f_bach))
        self._on(4)
        w = W.build(0)
        w.day = 180
        self.assertEqual(W.v8e2_sigma(w), W.V8E2_SIGMA)

# ---- c4e: fragmentary attempts (FRAG) and the ES1 harness (reviews/2026-11-01-c4-error-generation-design.md §7) ----

def source_variant(name, edits, tag="variant"):
    """Module `name` (world or patterns) executed from its source with exact text edits (each must match once)."""
    import types
    src = (HERE / f"{name}.py").read_text()
    for old, new in edits:
        if src.count(old) != 1:  # not an AssertionError: a stale edit must not pass as a caught mutant
            raise ValueError(f"edit matches {src.count(old)} times: {old!r}")
        src = src.replace(old, new)
    mod_name = f"_{name}_{tag}_{abs(hash(tuple(edits))) % 10 ** 8}"
    mod = types.ModuleType(mod_name)
    mod.__file__ = str(HERE / f"{name}.py")
    sys.modules[mod_name] = mod  # dataclasses resolve string annotations through sys.modules
    try:
        exec(compile(src, mod_name, "exec"), mod.__dict__)
    finally:
        del sys.modules[mod_name]
    return mod


# The base before GAP_DROP_OBS: its hunks of world.attempt reverted, so the off check compares against the code before
# the switch whatever else later changes. A later edit to these lines must update the pairs (the count assertion says which).
GAP_OBS_BASE_EDITS = (
    ("""    p_y = p
    if GAP_DROP_OBS:  # the observed-probability drop on a day return (no draws; p itself is unchanged)
        lpo = w.last_prac[idx, k_c]
        back_o = is_short & (lpo >= 0) & (lpo < cal)
        if back_o.any():
            d_o = np.where(back_o, GAP_OBS_STEP + GAP_OBS_DOSE * np.maximum(
                0.0, np.log1p(np.maximum(cal - lpo, 1)) - np.log1p(1 / 24)), 0.0)
            pc = np.clip(p, 1e-12, 1 - 1e-12)
            p_y = np.where(back_o, 1 / (1 + np.exp(d_o - np.log(pc / (1 - pc)))), p)
            if log:
                w.gap_obs_stats += (is_short.sum(), back_o.sum(), d_o.sum())
        elif log:
            w.gap_obs_stats[0] += is_short.sum()
    y = (u_y < p_y) & ~miserr
""", "    y = (u_y < p) & ~miserr\n"),
    ("    pick = is_short & mc & w.item_trap[item] & ~(u_y < p_y) & ~fired", "    pick = is_short & mc & w.item_trap[item] & ~(u_y < p) & ~fired"),
)



# The base before c4e: the c4e hunks of world.py reverted (new text -> old), so C1/C2 compare against the base whatever
# else later changes. A later edit to these lines must update the pairs (the count assertion says which).
C4E_BASE_EDITS = GAP_OBS_BASE_EDITS + (  # GAP_DROP_OBS reverted first, so the c4e pairs match their text
    ("    w.frag_rng = np.random.default_rng([seed, 4141])  # c4e; made always, drawn only with FRAG on\n", ""),
    ("""    fired, frag = np.zeros(n, bool), np.zeros(n, bool)
    u_frag = (w.frag_rng.random(n), w.frag_rng.random(n)) if FRAG else None  # c4e: decision, landing; n each per call
""", ""),
    ("""        miserr[trap], frag[trap], fired[trap] = readout(w, i, k, item[trap], frac, None if u_frag is None else u_frag[0][trap])
    u_y = w.rng.random(n)
    y = (u_y < p) & ~miserr
""", """        miserr[trap] = fires(w, i, k, item[trap], frac)
    u_y = w.rng.random(n)
    y = (u_y < p) & ~miserr
"""),  # u_y keeps its name, the same draw: C4S_DIAG (on since D0064) reads it for the diagnostic outcome
    ("    pick = is_short & mc & w.item_trap[item] & ~(u_y < p) & ~fired & ~guess & bool(USE_ELIM)\n",
     "    pick = is_short & mc & w.item_trap[item] & ~y & ~miserr & ~guess & bool(USE_ELIM)\n"),
    ("""        miserr[pick] = w.rng.random(pick.sum()) < RSP.lure_pick(np.where(frag[pick], 0.0, fr))
    land = frag & fired & ~y & mc & bool(USE_ELIM)
    if land.any():
        miserr[land] = u_frag[1][land] < RSP.lure_pick(0.0)
""", "        miserr[pick] = w.rng.random(pick.sum()) < RSP.lure_pick(fr)\n"),
    ("        frag = frag & ~(on | harvest | protest)  # not effortful: not fragmentary (c4e)\n", ""),
    ("""        if "frag" in w.log:  # c4e: FRAG worlds only
            w.log["frag"].append(frag.copy())
""", ""),
    ("""    n = len(idx)
    u = w.frag_rng.random(n) if FRAG else None
    if not w.item_trap[item]:
        out = np.zeros(n, bool), np.zeros(n, bool)
    else:
        L = w.limit() if L is None else L
        k = item // ITEMS_PER_COMP
        out = readout(w, idx, np.full(n, k), np.full(n, item), w.theta[idx, k] / L[idx, k], u)[:2]
    return out if with_frag else out[0]
""", """    if not w.item_trap[item]:
        return np.zeros(len(idx), bool)
    L = w.limit() if L is None else L
    k = item // ITEMS_PER_COMP
    return fires(w, idx, np.full(len(idx), k), np.full(len(idx), item), w.theta[idx, k] / L[idx, k])
"""),
    ("""    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)
    own = fired.copy()  # c4m: the fragment's own answers, before elimination joins them
    if w.item_trap[item] and mc and USE_ELIM:  # a fragmentary wrong answer lands with no elimination (c4e)
        lures = {} if inst is None else dict(opt, lures=inst.lures)
        fr = np.where(frag, 0.0, np.clip(w.theta[idx, k] / L[idx, k], 0, 1))
        fired |= ~right & (w.rng.random(len(idx)) < RSP.lure_pick(fr, **lures))
""", """    fired = intuitive_fires(w, idx, item, L)
    own = fired.copy()  # c4m: the fragment's own answers, before elimination joins them
    if w.item_trap[item] and mc and USE_ELIM:
        lures = {} if inst is None else dict(opt, lures=inst.lures)
        fired |= ~right & (w.rng.random(len(idx)) < RSP.lure_pick(np.clip(w.theta[idx, k] / L[idx, k], 0, 1), **lures))
"""),
)

C4E_MUTANTS = {  # (module, edits): the mutant named in the design note's check plan, by check
    "C1 frag_rng seeded from a w.rng draw": ("world", [(
        "w.frag_rng = np.random.default_rng([seed, 4141])", "w.frag_rng = np.random.default_rng([seed, int(w.rng.integers(1 << 30))])")]),
    "C1 readout drawing when off": ("world", [(
        "    if not FRAG:\n        return fired, np.zeros(len(fired), bool), fired\n",
        "    if not FRAG:\n        w.frag_rng.random(len(fired))\n        return fired, np.zeros(len(fired), bool), fired\n")]),
    "C2 frag decision drawn from w.rng": ("world", [(
        "u_frag = (w.frag_rng.random(n), w.frag_rng.random(n)) if FRAG else None",
        "u_frag = (w.rng.random(n), w.frag_rng.random(n)) if FRAG else None")]),
    "C2 pick drawn over the new mask": ("world", [(
        "pick = is_short & mc & w.item_trap[item] & ~(u_y < p_y) & ~fired & ~guess",
        "pick = is_short & mc & w.item_trap[item] & ~y & ~miserr & ~guess")]),
    "C3 h restated in answer_kind": ("world", [(
        "    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)\n",
        "    fired = intuitive_fires(w, idx, item, L)\n    frag = w.frag_rng.random(len(idx)) < FRAG_H * (1 - known(w.theta[idx, k] / L[idx, k]))\n")]),
    "C3 landing restated in answer_kind": ("world", [(
        "RSP.lure_pick(fr, **lures))", "np.where(frag, 1 / 3, RSP.lure_pick(fr, **lures)))")]),
    "C3 attempt bypassing readout": ("world", [(
        "miserr[trap], frag[trap], fired[trap] = readout(w, i, k, item[trap], frac, None if u_frag is None else u_frag[0][trap])",
        "miserr[trap] = fired[trap] = fires(w, i, k, item[trap], frac)")]),
    "C4 landing at lure_pick(frac), answer_kind": ("world", [(
        "        fr = np.where(frag, 0.0, np.clip(w.theta[idx, k] / L[idx, k], 0, 1))\n",
        "        fr = np.clip(w.theta[idx, k] / L[idx, k], 0, 1)\n")]),
    "C4 landing at lure_pick(frac), attempt": ("world", [
        ("RSP.lure_pick(np.where(frag[pick], 0.0, fr))", "RSP.lure_pick(fr)"),
        ("miserr[land] = u_frag[1][land] < RSP.lure_pick(0.0)",
         "miserr[land] = u_frag[1][land] < RSP.lure_pick(np.clip(w.theta[idx[land], k_c[land]] / L[idx[land], k_c[land]], 0, 1))")]),
    "C4 landing always on the misconception option": ("world", [
        ("fired |= ~right & (w.rng.random(len(idx)) < RSP.lure_pick(fr, **lures))",
         "fired |= ~right & (frag | (w.rng.random(len(idx)) < RSP.lure_pick(fr, **lures)))"),
        ("miserr[land] = u_frag[1][land] < RSP.lure_pick(0.0)", "miserr[land] = True")]),
    "C4 fragment still read out": ("world", [("    return fired & ~frag, frag, fired\n", "    return fired, frag, fired\n")]),
    "C5 h rising with frac": ("world", [("    return FRAG_H * (1 - known(frac))\n", "    return FRAG_H * known(frac)\n")]),
    "C5 h ignoring known": ("world", [("    return FRAG_H * (1 - known(frac))\n", "    return FRAG_H + 0 * frac\n")]),
    "C6 fragmentary answers always wrong": ("world", [
        ("    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)\n",
         "    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)\n    right = right & ~frag\n"),
        ("    y = (u_y < p_y) & ~miserr\n", "    y = (u_y < p_y) & ~miserr & ~frag\n")]),
    "C6 fragmentary answers always right": ("world", [
        ("    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)\n",
         "    fired, frag = intuitive_fires(w, idx, item, L, with_frag=True)\n    right = right | frag\n"),
        ("    y = (u_y < p_y) & ~miserr\n", "    y = ((u_y < p_y) | frag) & ~miserr\n")]),
    "C7 frag applied before the guess mask": ("world", [(
        "    trap = is_short & w.item_trap[item] & (support != ANSWER_AI) & ~guess\n",
        "    trap = is_short & w.item_trap[item] & (support != ANSWER_AI)\n")]),
    "C7 trap mask dropped": ("world", [(
        "    trap = is_short & w.item_trap[item] & (support != ANSWER_AI) & ~guess\n",
        "    trap = is_short & (support != ANSWER_AI) & ~guess\n")]),
    "C7 gamed attempts left fragmentary": ("world", [
        ("        frag = frag & ~(on | harvest | protest)  # not effortful: not fragmentary (c4e)\n", "")]),
    "C8 thirds instead of 35/65": ("patterns", [("ES1_LOW = 0.35", "ES1_LOW = 1 / 3")]),
    "C8 MC4 instrument": ("patterns", [("ES1_INST = RSP.CR", "ES1_INST = RSP.MC4")]),
    "C8 learning between items": ("patterns", [(
        "for it in (it1, it2)], 1))", "for it in (it1, it2) if W.restudy(b, every, k) is None], 1))")]),
    "C9 harness that also scores held-out rows": ("patterns", [(
        "    return es1_stats(es1_answers(W.branch(w)), pre_maths)\n",
        "    return {**es1_stats(es1_answers(W.branch(w)), pre_maths), **ee_check(w)}\n")]),
}


def c4e_mutant(name):
    module, edits = C4E_MUTANTS[name]
    return source_variant(module, edits, "mut")


def c4e_short_run(M, frag=0, frag_h=0.0, days=60, n=200):
    """N 200, 60 school days, seed 0 under M's switches; returns the world. Module constants are set on M (restored by
    the caller for the real module). 60, not the note's 40: the first misconception component is taught at day 45, so
    40 days would never reach the trap code."""
    M.N_LEARNERS, M.FRAG, M.FRAG_H = n, frag, frag_h
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return w


def c4e_answers(M, w):
    """Single answers and a test from the end state (branches): what the patterns harnesses read."""
    import response as R
    every = np.arange(M.N_LEARNERS)
    out = []
    for k in w.mis_comps[:3]:
        for it in np.flatnonzero(w.item_trap[k * M.ITEMS_PER_COMP:(k + 1) * M.ITEMS_PER_COMP]) + k * M.ITEMS_PER_COMP:
            for inst in (None, R.CR, R.MC4):
                out.append(M.answer_kind(M.branch(w), every, k // M.PER_DOMAIN, int(it), inst)[0])
            out.append(M.answer_short(M.branch(w), every, k // M.PER_DOMAIN, int(it))[0])
    out.append(M.test_score(M.branch(w), M.MATHS))
    return out


def c4e_same(a, b, ma, mb, skip_log=(), fa=None, fb=None):
    """Assert two worlds (and their harness answers, read with FRAG fa / fb if given) are byte-identical: logs, array
    fields, the main stream."""
    la, lb = ma.logs(a), mb.logs(b)
    assert set(la) - set(skip_log) == set(lb) - set(skip_log), (set(la), set(lb))
    for k in set(la) - set(skip_log):
        assert np.array_equal(la[k], lb[k]), f"log {k}"
    for f in a.__dataclass_fields__:
        u, v = getattr(a, f), getattr(b, f)
        if isinstance(u, np.ndarray):
            assert np.array_equal(u, v, equal_nan=True), f
    assert a.rng.bit_generator.state == b.rng.bit_generator.state, "main stream"
    answers = []
    for m, w, f in ((ma, a, fa), (mb, b, fb)):
        if f is not None:
            m.FRAG = f
        answers.append(c4e_answers(m, w))
    for u, v in zip(*answers):
        assert np.array_equal(u, v), "harness answers"


def c4e_check_c1(M):
    """FRAG = 0 reproduces the base exactly and never touches the frag stream."""
    import response as R
    base = source_variant("world", C4E_BASE_EDITS, "base")
    base.PSTATE = M.PSTATE  # the variant module carries the adopted default; compare like with like
    a, b = c4e_short_run(M), c4e_short_run(base)
    assert a.item_trap[M.logs(a)["item"]].sum() > 1000  # the trap code ran
    c4e_same(a, b, M, base)
    k = M.comp(M.MATHS, 1)
    item = int(k * M.ITEMS_PER_COMP + np.flatnonzero(a.item_trap[k * M.ITEMS_PER_COMP:(k + 1) * M.ITEMS_PER_COMP])[0])
    M.answer_kind(a, np.arange(M.N_LEARNERS), M.MATHS, item, R.MC4)
    M.answer_short(a, np.arange(M.N_LEARNERS), M.MATHS, item)
    assert a.frag_rng.bit_generator.state == np.random.default_rng([0, 4141]).bit_generator.state, "frag stream drawn"


def c4e_trap_world(M, frac, n=500, mu=0.9, frag=1, frag_h=1.0, use_known=0, k_q=1):
    """Constructed world (design note C4-C7): day 0, one maths misconception component at share of limit `frac`, its
    fragment at priority mu for every learner, practice restricted to its first school-framed trap item."""
    M.N_LEARNERS, M.FRAG, M.FRAG_H, M.USE_KNOWN = n, frag, frag_h, use_known
    w = M.build(0)
    k = M.comp(M.MATHS, k_q)
    its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
    item = int(its[w.item_trap[its] & (w.item_ctx[its] == 0)][0])
    w.theta[:, k] = frac * w.limit()[:, k]  # L[:, k] does not depend on theta[:, k] (zero diagonal)
    w.prim[:, w.prim_of[k], :] = mu
    w.prim_peak = np.maximum(w.prim_peak, w.prim)
    w.practice_items[k, 0], w.practice_n[k] = item, 1
    return w, k, item


def c4e_attempts(M, w, k, reps=40, fmt="mc", **kw):
    """reps calls of attempt on k for every learner (no hints or behaviours, effortful, cued, no learning); the log."""
    n = M.N_LEARNERS
    n0 = sum(len(a) for a in w.log["learner"])
    args = dict(tau=np.zeros(n), help_ok=False, cued=np.ones(n, bool), learn=False, fmt=fmt)
    args.update(kw)
    for _ in range(reps):
        M.attempt(w, np.arange(n), M.MATHS, np.full(n, k), np.full(n, -1), **args)
    lg = M.logs(w)
    m = np.arange(len(lg["learner"])) >= n0
    return {key: v[m] for key, v in lg.items()}


def within(x, n, p, sd=3.0):
    return abs(x - p) <= sd * np.sqrt(p * (1 - p) / max(n, 1)) + 1e-12


def c4e_check_c4(M):
    """FRAG_H 1 (USE_KNOWN 0: every effortful trap attempt is fragmentary): on CR no misconception answer; a wrong MC
    answer lands on the misconception option at lure_pick(0): 1/3 on MC4, 3/4 on FCI_FM item 1. frac .5 as well as 0, so
    a landing at lure_pick(frac) differs."""
    import response as R
    for frac in (0.0, 0.5):
        w, k, item = c4e_trap_world(M, frac)
        every = np.arange(M.N_LEARNERS)
        cr = np.concatenate([M.answer_kind(w, every, M.MATHS, item, R.CR)[0] for _ in range(40)])
        assert (cr == 1).sum() == 0, f"kind 1 on CR at frac {frac}"
        for inst, want in ((R.MC4, 1 / 3), (R.FCI_FM[0], 3 / 4)):
            kd = np.concatenate([M.answer_kind(w, every, M.MATHS, item, inst)[0] for _ in range(40)])
            wrong = kd != 0
            assert within((kd == 1).sum() / wrong.sum(), wrong.sum(), want), (frac, inst, (kd == 1).sum() / wrong.sum())
        lg = c4e_attempts(M, w, k)
        wrong = ~lg["correct"]
        assert lg["frag"].all() and wrong.sum() > 1000
        share = lg["miserr"][wrong].mean()
        assert within(share, wrong.sum(), 1 / 3), ("attempt", frac, share)


def c4e_check_c5(M):
    """The frag share equals FRAG_H (1 - known(frac)) at frac 0, .5, .75, .95, in attempt and in single answers."""
    h = 0.6
    for frac in (0.0, 0.5, 0.75, 0.95):
        w, k, item = c4e_trap_world(M, frac, frag_h=h, use_known=1)
        want = h * (1 - M.known(frac))
        fr = np.concatenate([M.intuitive_fires(w, np.arange(M.N_LEARNERS), item, with_frag=True)[1] for _ in range(40)])
        assert within(fr.mean(), fr.size, want), ("answer", frac, fr.mean(), want)
        lg = c4e_attempts(M, w, k)
        assert within(lg["frag"].mean(), lg["frag"].size, want), ("attempt", frac, lg["frag"].mean(), want)


def c4e_check_c6(M):
    """A fragmentary attempt keeps the production chance: P(correct | frag) = p. In answer_kind against the p returned;
    in attempt, the answers equal those of the same world with no fragment firing (same main-stream draws)."""
    import response as R
    w, k, item = c4e_trap_world(M, 0.5)
    every = np.arange(M.N_LEARNERS)
    got = [M.answer_kind(w, every, M.MATHS, item, R.CR) for _ in range(40)]
    right = np.concatenate([g[0] for g in got]) == 0
    q = np.concatenate([g[1] for g in got])
    assert 0.1 < q.mean() < 0.9, q.mean()
    assert abs(right.mean() - q.mean()) <= 3 * np.sqrt((q * (1 - q)).sum()) / q.size, (right.mean(), q.mean())
    w, _, _ = c4e_trap_world(M, 0.5)  # fresh: the answers above drew from the main stream
    y = [c4e_attempts(M, w, k, reps=5, fmt="cr")["correct"]]
    w0, _, _ = c4e_trap_world(M, 0.5, frag=0)
    w0.readout_u[:] = 1.0  # the fragment never fires
    y.append(c4e_attempts(M, w0, k, reps=5, fmt="cr")["correct"])
    assert np.array_equal(*y), "attempt: fragmentary answers differ from production"


def c4e_check_c7(M):
    """Rapid or value-floor guesses, handed answers and non-trap attempts are never fragmentary; gamed attempts are not
    fragmentary and (GUESS_NO_RETRIEVAL) carry no misconception error."""
    n = 500
    w, k, item = c4e_trap_world(M, 0.5)
    lg = c4e_attempts(M, w, k, reps=3)
    assert lg["frag"].all()  # non-vacuous: effortful trap attempts are all fragmentary here
    lg = c4e_attempts(M, w, k, reps=3, tau=np.full(n, -9.0))
    assert lg["guess"].all() and not lg["frag"].any(), "guess"
    lg = c4e_attempts(M, w, k, reps=3, support=np.full(n, M.ANSWER_AI))
    assert not lg["frag"].any(), "ANSWER_AI"
    its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
    w.practice_items[k, 0] = int(its[~w.item_trap[its]][0])
    lg = c4e_attempts(M, w, k, reps=3)
    assert not lg["frag"].any(), "non-trap"
    w.practice_items[k, 0] = item
    w.gaming[:, M.MATHS] = 50
    M.GUESS_NO_RETRIEVAL = 1
    lg = c4e_attempts(M, w, k, reps=3, help_ok=True)
    g = lg["behav"] == 1
    assert g.sum() > 100, g.sum()
    assert not lg["frag"][g].any(), "gamed frag"
    assert not lg["miserr"][g].any(), "gamed miserr"


def c4e_check_c8(P):
    """es1_stats on planted kinds; the 35/65 cut with ties low; the sitting answers on CR from one unchanged state."""
    import response as R
    n, m = 100, 10
    pre = np.random.default_rng(3).permutation(n).astype(float)
    low = pre < 35
    K_ = np.zeros((n, m, 2), int)
    assert P.es1_stats(K_, pre)["ES1_gap"] == 0.0
    K_[low, :3, 1] = 2   # LA: 3 of 10 pairs inconsistent
    K_[~low, 0] = (1, 2)  # HA: 1 of 10, wrong vs wrong
    r = P.es1_stats(K_, pre)
    assert abs(r["ES1_gap"] - 0.2) < 1e-12 and abs(r["ES1_LA"] - 0.3) < 1e-12 and abs(r["ES1_HA"] - 0.1) < 1e-12, r
    assert r["ES1_pairs"] == m and r["ES3_LA"] == 1.0 and r["ES3_HA"] == 0.0, r
    assert P.es1_low(np.arange(100.0)).sum() == 35
    assert P.es1_low(np.r_[np.zeros(30), np.ones(10), np.full(60, 2.0)]).sum() == 40  # ties at the cut go low
    W.N_LEARNERS = 200
    w = W.build(0)
    for _ in range(5):
        W.school_day(w)
    seen, orig = [], W.answer_kind
    W.answer_kind = lambda b, idx, d, it, inst=None: seen.append((inst, b.theta.copy(), id(b))) or orig(b, idx, d, it, inst)
    theta0, rng0 = w.theta.copy(), w.rng.bit_generator.state
    try:
        r = P.es1_pairs(w, W.test_score(W.branch(w), W.MATHS))
    finally:
        W.answer_kind = orig
    assert len(seen) == 2 * r["ES1_pairs"] > 0
    assert all(s[0] is R.CR for s in seen), "instrument"
    assert len({s[2] for s in seen}) == 1 and seen[0][2] != id(w), "one branch"
    assert all(np.array_equal(s[1], seen[0][1]) for s in seen), "learning between items"
    assert np.array_equal(w.theta, theta0) and w.rng.bit_generator.state == rng0, "main world moved"


C4E_FORBIDDEN = ("v7d_end", "c4_misconceptions", "ee_check", "kp_end", "kp_before", "tk_teacher", "la_formats")
C4E_FORBIDDEN_KEYS = ("C4", "EE", "KP", "TK", "LA", "P1", "H1", "SL1", "RG")


def c4e_check_c9(P):
    """es1_pairs (all the calibration driver may call) computes no held-out statistic: the held-out harnesses raise if
    called, and no output key starts with a forbidden prefix."""
    def boom(*a, **kw):
        raise AssertionError("held-out harness called")
    saved = {f: getattr(P, f) for f in C4E_FORBIDDEN}
    W.N_LEARNERS = 200
    w = W.build(0)
    try:
        for f in C4E_FORBIDDEN:
            setattr(P, f, boom)
        r = P.es1_pairs(w, W.test_score(W.branch(w), W.MATHS))
    finally:
        for f, v in saved.items():
            setattr(P, f, v)
    assert not [k for k in r if k.startswith(C4E_FORBIDDEN_KEYS)], list(r)


def c4e_check_c3(src):
    """Source scan of world.py: `fires(` is called only in readout and on attempt's peer-pass line; FRAG_H is read only
    in frag_share; every lure_pick is RSP's; a fragmentary landing is only ever lure_pick at 0 (np.where(frag.., 0.0, ..)
    or RSP.lure_pick(0.0)); attempt and intuitive_fires reach readout, answer_kind and answer_short intuitive_fires."""
    import ast
    import re
    tree = ast.parse(src)
    lines = src.splitlines()
    calls, frag_h, bare = {}, set(), 0
    for fn in (f for f in tree.body if isinstance(f, ast.FunctionDef)):
        for node in ast.walk(fn):
            if isinstance(node, ast.Call):
                name = node.func.id if isinstance(node.func, ast.Name) else node.func.attr if isinstance(node.func, ast.Attribute) else None
                calls.setdefault(fn.name, []).append((name, node.lineno))
                if name == "lure_pick" and not (isinstance(node.func, ast.Attribute) and getattr(node.func.value, "id", "") == "RSP"):
                    bare += 1
            if isinstance(node, ast.Name) and node.id == "FRAG_H":
                frag_h.add(fn.name)
    fires_at = [(f, ln) for f, cs in calls.items() for name, ln in cs if name == "fires"]
    assert sorted(f for f, _ in fires_at) == ["attempt", "readout"], fires_at
    assert "passes = " in lines[dict(fires_at)["attempt"] - 1], "attempt's fires( is not the peer-pass line"
    assert frag_h == {"frag_share"}, frag_h
    assert bare == 0, "lure_pick outside RSP"
    for f, callee in (("attempt", "readout"), ("intuitive_fires", "readout"), ("answer_kind", "intuitive_fires"),
                      ("answer_short", "intuitive_fires")):
        assert callee in [c for c, _ in calls.get(f, [])], (f, callee)
    toks = code_tokens(src)
    for m in re.finditer(r"where \( frag [^,]*, ([^,]+) ,", toks):
        assert m.group(1).strip() == "0.0", m.group(0)
    for m in re.finditer(r"u_frag \[ 1 \] \[ \w+ \] < (RSP \. lure_pick \( [^)]* \))", toks):
        assert m.group(1) == "RSP . lure_pick ( 0.0 )", m.group(0)
    assert re.search(r"u_frag \[ 1 \] \[ \w+ \] < RSP \. lure_pick \( 0.0 \)", toks), "attempt's landing for firers"


class FragC4E(unittest.TestCase):
    """c4e (design note §7, C1-C9; stub): FRAG off and FRAG_H 0 reproduce the base exactly; the rule draws
    only from its own stream, through readout; landing, share and production as specified; guesses and non-trap
    attempts are never fragmentary; the ES1 harness reads CR pairs from one state and scores no held-out row. Each
    check is also run on the mutant the note names for it and must fail (SLOW runs the full-run mutants of C1/C2).
    Not here: C10 (score.py's c4e Spec is not written yet) and the calibration driver (c4e_calib.py) itself."""
    SAVED = ("N_LEARNERS", "FRAG", "FRAG_H", "USE_KNOWN", "GUESS_NO_RETRIEVAL", "PSTATE")

    def setUp(self):
        import patterns as P
        self.P = P
        self.saved = {k: getattr(W, k) for k in self.SAVED}
        W.PSTATE = 0  # c4e's checks were registered on independent probe draws (PSTATE adopted after them)

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def assertCaught(self, check, mutant):
        with self.assertRaises(AssertionError, msg=mutant):
            check(c4e_mutant(mutant))

    def test_defaults_off(self):
        self.assertEqual((W.FRAG, W.FRAG_H), (0, 0.0))
        self.assertFalse(np.array_equal(np.random.default_rng([0, 4141]).random(5), np.random.default_rng(4141).random(5)))

    def test_c1_off_is_base(self):
        c4e_check_c1(W)

    def test_c2_h0_is_base_apart_from_frag_column(self):
        a = c4e_short_run(W, frag=1, frag_h=0.0)
        self.assertIn("frag", a.log)
        self.assertFalse(W.logs(a)["frag"].any())
        self.assertGreater(a.item_trap[W.logs(a)["item"]].sum(), 1000)  # the trap code ran
        b = c4e_short_run(W)
        self.assertNotIn("frag", b.log)
        c4e_same(a, b, W, W, skip_log=("frag",), fa=1, fb=0)
        self.assertNotEqual(a.frag_rng.bit_generator.state, b.frag_rng.bit_generator.state)  # drawn when on

    def c2_counts(self, M):
        """FRAG_H 1 changes no main-stream draw count in one attempt call or one answer_kind call."""
        import response as R
        states = []
        for frag in (1, 0):
            w, k, item = c4e_trap_world(M, 0.0, n=300, frag=frag, use_known=1)
            M.attempt(w, np.arange(300), M.MATHS, np.full(300, k), np.full(300, -1), tau=np.zeros(300), help_ok=False,
                      cued=np.ones(300, bool), fmt="mc")
            M.answer_kind(w, np.arange(300), M.MATHS, item, R.MC4)
            states.append(w.rng.bit_generator.state)
        assert states[0] == states[1], "main-stream count moved"

    def test_c2_draw_counts(self):
        self.c2_counts(W)

    def test_c3_source(self):
        c4e_check_c3((HERE / "world.py").read_text())
        for name in ("C3 h restated in answer_kind", "C3 landing restated in answer_kind", "C3 attempt bypassing readout"):
            src = (HERE / "world.py").read_text()
            for old, new in C4E_MUTANTS[name][1]:
                self.assertEqual(src.count(old), 1, old)
                src = src.replace(old, new)
            with self.assertRaises(AssertionError, msg=name):
                c4e_check_c3(src)

    def test_c4_landing(self):
        c4e_check_c4(W)
        for name in ("C4 landing at lure_pick(frac), answer_kind", "C4 landing at lure_pick(frac), attempt",
                     "C4 landing always on the misconception option", "C4 fragment still read out",
                     "C3 landing restated in answer_kind"):
            self.assertCaught(c4e_check_c4, name)

    def test_c5_share(self):
        c4e_check_c5(W)
        for name in ("C5 h rising with frac", "C5 h ignoring known"):
            self.assertCaught(c4e_check_c5, name)

    def test_c6_production(self):
        c4e_check_c6(W)
        for name in ("C6 fragmentary answers always wrong", "C6 fragmentary answers always right"):
            self.assertCaught(c4e_check_c6, name)

    def test_c7_never_on_guesses(self):
        c4e_check_c7(W)
        for name in ("C7 frag applied before the guess mask", "C7 trap mask dropped", "C7 gamed attempts left fragmentary"):
            self.assertCaught(c4e_check_c7, name)

    def test_c8_es1_harness(self):
        c4e_check_c8(self.P)
        for name in ("C8 thirds instead of 35/65", "C8 MC4 instrument", "C8 learning between items"):
            self.assertCaught(c4e_check_c8, name)

    def test_c9_no_held_out_statistic(self):
        c4e_check_c9(self.P)
        self.assertCaught(c4e_check_c9, "C9 harness that also scores held-out rows")

    def test_switch_recorded(self):
        src = (HERE / "patterns.py").read_text()
        self.assertIn('**({"FRAG": W.FRAG, "FRAG_H": W.FRAG_H} if W.FRAG else {})', src)
        self.assertIn("    r.update(es1_pairs(w, pre_maths))", src)

    @unittest.skipUnless(SLOW, "SLOW=1")
    def test_c1_c2_mutants(self):
        for name in ("C1 frag_rng seeded from a w.rng draw", "C1 readout drawing when off"):
            self.assertCaught(c4e_check_c1, name)

        def c2(M):
            a, b = c4e_short_run(M, frag=1, frag_h=0.0), c4e_short_run(M)
            c4e_same(a, b, M, M, skip_log=("frag",), fa=1, fb=0)
            self.c2_counts(M)
        c2(W)
        for name in ("C2 frag decision drawn from w.rng", "C2 pick drawn over the new mask"):
            self.assertCaught(c2, name)


# ---- PSTATE: one procedure state per component per probe sitting (correction stub; c4f review B2, N1-N6) ----

# The base before PSTATE: its world.py hunks reverted (new text -> old). new_sitting, probe_u and the constant stay,
# unread by the base's answers.
PSTATE_BASE_EDITS = (
    ("    w.seed, w.sitting = seed, 0  # PSTATE: U's key and the sitting token (new_sitting; copied by branch)\n",
     "    w.seed = seed\n"),  # the seed stays: OCC_SD's own stream (on since D0026) is keyed on it
    ("    y = probe_u(w, idx, k) < p\n", "    y = w.rng.random(len(idx)) < p\n"),
    ("    right = probe_u(w, idx, k) < q\n", "    right = w.rng.random(len(idx)) < q\n"),
)

PSTATE_MUTANTS = {  # the stub's four, then N6's branch mutant and two that the marginal and alignment checks exist for
    "U per item": ("world", [("    y = probe_u(w, idx, k) < p\n", "    y = probe_u(w, idx, item) < p\n"),
                             ("    right = probe_u(w, idx, k) < q\n", "    right = probe_u(w, idx, item) < q\n")]),
    "U shared across components": ("world", [("int(w.sitting), int(k)])", "int(w.sitting)])")]),
    "U indexed by position in idx": ("world", [(".random(N_LEARNERS)[idx]", ".random(N_LEARNERS)[:len(idx)]")]),
    "no new sitting after HC1 feedback": ("patterns", [(
        "    W.new_sitting(b)  # PSTATE: feedback is learning, so the re-answers are a new sitting\n", "")]),
    "token not kept across branch": ("world", [(
        "    return copy.deepcopy(w, memo)\n", "    b = copy.deepcopy(w, memo)\n    b.sitting += 1\n    return b\n")]),
    "main-stream draw skipped when on": ("world", [(
        "    u = w.rng.random(len(idx))\n    if not PSTATE:\n        return u\n", "    if not PSTATE:\n        return w.rng.random(len(idx))\n")]),
    "U mixed with the main draw": ("world", [(".random(N_LEARNERS)[idx]", ".random(N_LEARNERS)[idx].clip(max=u)")]),
    "pstate_repeat's second answer on another branch": ("patterns", [(
        "            differ.append(first != W.answer_kind(b, every,", "            differ.append(first != W.answer_kind(W.branch(b), every,")]),
}


def pstate_mutant(name):
    module, edits = PSTATE_MUTANTS[name]
    return source_variant(module, edits, "pmut")


def pstate_world(M, n=500, pstate=1):
    """Constructed world (day 0): maths components 0 and 2 at share of limit .5, so answers to their non-trap items sit
    near p .5 (no fragment, no landing: right iff kind 0). Returns the world, the two components and two items of each."""
    M.N_LEARNERS, M.PSTATE = n, pstate
    w = M.build(0)
    ks = (M.comp(M.MATHS, 0), M.comp(M.MATHS, 2))
    items = []
    for k in ks:
        w.theta[:, k] = 0.5 * w.limit()[:, k]
        its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
        items.append([int(i) for i in its[~w.item_trap[its]][:2]])
    return w, ks, items


def pstate_answer(M, w, fn, item, idx=None):
    """(right, p) of answer_kind ("kind") or answer_short ("short") on CR; answer_short's p read through judged."""
    import response as R
    idx = np.arange(M.N_LEARNERS) if idx is None else idx
    d = item // M.ITEMS_PER_COMP // M.PER_DOMAIN
    if fn == "kind":
        kind, q = M.answer_kind(w, idx, d, item, R.CR)
        return kind == 0, q
    got, orig = [], M.judged
    M.judged = lambda w_, i_, d_, p: got.append(p) or orig(w_, i_, d_, p)
    try:
        y = M.answer_short(w, idx, d, item, R.CR)[0]
    finally:
        M.judged = orig
    return y, got[-1]


def pstate_agrees(D, mean, var, label, sd=4.0):
    """An observed disagreement count D against its expectation (sum of per-learner chances) and variance."""
    assert abs(D - mean) <= sd * np.sqrt(var) + 1, (label, D, mean, np.sqrt(var))


def pstate_check_marginal(M, reps=40):
    """P(right) per item is unchanged: right answers against the p each was drawn from, both functions."""
    w, _, items = pstate_world(M)
    for fn in ("kind", "short"):
        ys, ps = [], []
        for _ in range(reps):
            M.new_sitting(w)
            y, p = pstate_answer(M, w, fn, items[0][0])
            ys.append(y); ps.append(p)
        y, p = np.concatenate(ys), np.concatenate(ps)
        assert 0.3 < p.mean() < 0.7, p.mean()  # non-vacuous
        pstate_agrees(y.sum(), p.sum(), (p * (1 - p)).sum(), ("marginal", fn))


def pstate_check_pairs(M, reps=40):
    """Two items of one component in one sitting disagree with chance |p1 - p2| (one U); items of two components, or one
    item in two sittings, with the independent p1(1 - p2) + p2(1 - p1). Both functions; each test told from the other
    hypothesis by more than 10 SD."""
    w, ks, items = pstate_world(M)
    for fn in ("kind", "short"):
        tally = {"same": [0, 0.0, 0.0, 0.0], "comp": [0, 0.0, 0.0, 0.0], "sitting": [0, 0.0, 0.0, 0.0]}
        for _ in range(reps):
            M.new_sitting(w)
            (y1, p1), (y2, p2), (y3, p3) = (pstate_answer(M, w, fn, it) for it in (items[0][0], items[0][1], items[1][0]))
            M.new_sitting(w)
            y4, p4 = pstate_answer(M, w, fn, items[0][0])
            for key, (a, pa), (b, pb) in (("same", (y1, p1), (y2, p2)), ("comp", (y1, p1), (y3, p3)),
                                          ("sitting", (y1, p1), (y4, p4))):
                shared, indep = np.abs(pa - pb), pa * (1 - pb) + pb * (1 - pa)
                t = tally[key]
                t[0] += int((a != b).sum()); t[1] += shared.sum(); t[2] += indep.sum()
                t[3] += ((shared * (1 - shared)) if key == "same" else (indep * (1 - indep))).sum()
        for key, (D, shared, indep, var) in tally.items():
            assert abs(indep - shared) > 10 * np.sqrt(var), (key, shared, indep)  # non-vacuous
            pstate_agrees(D, shared if key == "same" else indep, var, (key, fn))


def pstate_check_index(M):
    """U is indexed by learner id: the stub's key exactly, and a reversed or partial idx (HC1 re-answers a subset) reads
    each learner's own U, both functions."""
    w, ks, items = pstate_world(M)
    every = np.arange(M.N_LEARNERS)
    M.new_sitting(w)
    U = np.random.default_rng([0, 4343, w.day, w.sitting, ks[0]]).random(M.N_LEARNERS)
    for idx in (every, every[::-1], every[1::3]):
        assert np.array_equal(M.probe_u(w, idx, ks[0]), U[idx]), "key or index"
    for fn in ("kind", "short"):
        D = mean = var = 0.0
        for idx in (every[::-1], every[1::3]):
            a, pa = pstate_answer(M, M.branch(w), fn, items[0][0])
            b, pb = pstate_answer(M, M.branch(w), fn, items[0][0], idx)
            d = np.abs(pa[idx] - pb)
            D += (a[idx] != b).sum(); mean += d.sum(); var += (d * (1 - d)).sum()
        pstate_agrees(D, mean, var, ("index", fn))


def pstate_check_branch(M):
    """Branches read in one sitting share U (common random numbers; RF1 reads three): the world, a branch and a branch of
    it, with different main-stream states, answer one item with disagreement |p1 - p2|; a new sitting changes U."""
    w, ks, items = pstate_world(M)
    every = np.arange(M.N_LEARNERS)
    M.new_sitting(w)
    b1 = M.branch(w)
    b2 = M.branch(b1)
    b1.rng.random(7); b2.rng.random(11)
    u = M.probe_u(w, every, ks[0])
    assert np.array_equal(u, M.probe_u(b1, every, ks[0])) and np.array_equal(u, M.probe_u(b2, every, ks[0])), "branch"
    for fn in ("kind", "short"):
        (a, pa), (b, pb), (c, pc) = (pstate_answer(M, x, fn, items[0][0]) for x in (w, b1, b2))
        d1, d2 = np.abs(pa - pb), np.abs(pa - pc)
        pstate_agrees((a != b).sum() + (a != c).sum(), d1.sum() + d2.sum(), (d1 * (1 - d1) + d2 * (1 - d2)).sum(),
                      ("branch", fn))
    M.new_sitting(b1)
    assert not np.array_equal(u, M.probe_u(b1, every, ks[0])), "new sitting"


def pstate_check_aligned(M):
    """The main stream's draw is made and discarded: from one state, answers at PSTATE 1 and 0 leave w.rng in the same
    state, and only right/wrong differs (the same p)."""
    w, ks, items = pstate_world(M)
    M.new_sitting(w)
    out = []
    for pstate in (1, 0):
        M.PSTATE = pstate
        b = M.branch(w)
        got = [pstate_answer(M, b, fn, it) for fn in ("kind", "short") for it in (items[0][0], items[1][0])]
        out.append((b.rng.bit_generator.state, got))
    assert out[0][0] == out[1][0], "main stream"
    for (y1, p1), (y0, p0) in zip(out[0][1], out[1][1]):
        assert np.array_equal(p1, p0) and not np.array_equal(y1, y0), "p moved, or U is the main draw"


def pstate_check_lemma(M, P, reps=30):
    """Review B2: PSTATE keeps every single-answer cohort mean and KP-b's density diagonal (mean share of each kind) in
    expectation. Paired arms from one state per sitting: answer_kind on five trap items of a misconception component
    (constructed: frac .5, a fragment at .9, MC4 so wrong answers land), answer_short on a non-trap item; the mean
    difference within 4 SE."""
    import response as R
    w, k, _ = c4e_trap_world(M, 0.5, frag=0, frag_h=0.0, use_known=1)
    M.PSTATE = 1
    traps = [int(i) for i in P.trap_items(w, k)[:5]]
    its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
    other = int(its[~w.item_trap[its]][0])
    every = np.arange(M.N_LEARNERS)
    diffs = []
    for r in range(reps):
        M.new_sitting(w)
        w.rng = np.random.default_rng([4343, r])  # independent main streams: one draw's offset would overlap them
        arm = []
        for pstate in (1, 0):
            M.PSTATE = pstate
            b = M.branch(w)
            kinds = np.column_stack([M.answer_kind(b, every, M.MATHS, it, R.MC4)[0] for it in traps])
            arm.append(np.r_[P.density(kinds)[0], M.answer_short(b, every, M.MATHS, other, R.CR)[0].mean()])
        diffs.append(arm[0] - arm[1])
    diffs = np.array(diffs)
    se = diffs.std(0, ddof=1) / np.sqrt(reps)
    assert np.all(se > 0), se  # non-vacuous: the arms differ
    assert np.all(np.abs(diffs.mean(0)) <= 4 * se + 1e-12), (diffs.mean(0), se)


def pstate_check_harness_source(src):
    """patterns.py: every harness that answers items through answer_kind / answer_short starts a sitting (new_sitting
    before any branch or answer); HC1 starts another after correct_error and school_day, before its re-answers."""
    import ast
    helpers = {"first_answers", "kinds_on", "es1_answers"}
    tree = ast.parse(src)
    fns = {f.name: f for f in tree.body if isinstance(f, ast.FunctionDef)}

    def calls(f):
        out = []
        for node in ast.walk(f):
            if isinstance(node, ast.Call):
                fn = node.func
                name = fn.attr if isinstance(fn, ast.Attribute) else fn.id if isinstance(fn, ast.Name) else None
                out.append((node.lineno, node.col_offset, name))
        return sorted(out)
    answer = {"answer_kind", "answer_short"} | helpers
    users = {n for n, f in fns.items() if n not in helpers and answer & {c for _, _, c in calls(f)}}
    assert users == set(PSTATE_HARNESSES), sorted(users ^ set(PSTATE_HARNESSES))
    for n in PSTATE_HARNESSES:
        seq = [c for _, _, c in calls(fns[n]) if c in answer | {"branch", "new_sitting"}]
        assert seq[0] == "new_sitting", (n, seq[:3])
    seq = [c for _, _, c in calls(fns["hc1_hypercorrection"])]
    last_ans = len(seq) - 1 - seq[::-1].index("answer_kind")
    sits = [i for i, c in enumerate(seq) if c == "new_sitting"]
    assert len(sits) == 2 and seq.index("correct_error") < seq.index("school_day") < sits[1] < last_ans, "HC1 sitting"


PSTATE_HARNESSES = ("m1_m2_discussion", "m3_central", "tk_teacher", "ps4_helpless", "kp_before", "kp_end",
                    "rf1_refutation", "hc1_hypercorrection", "ee_check", "es1_pairs", "pstate_repeat")


def pstate_check_repeat(P):
    """pstate_repeat on planted kinds (no model answer is read): each ES1 item twice in one sitting, consecutively, on
    one branch with no learning, on ES1's instrument; the share of differing pairs."""
    W.N_LEARNERS = 200
    w = W.build(0)
    seen, orig = [], W.answer_kind
    n = W.N_LEARNERS

    def planted(b, idx, d, it, inst=None):
        seen.append((b, b.sitting, it, inst, b.theta.copy()))
        kinds = np.zeros(n, int)
        if len(seen) % 2 == 0:
            kinds[: n // 4] = 2  # every second answer differs for a quarter of learners
        return kinds, np.full(n, 0.5)
    W.answer_kind = planted
    try:
        r = P.pstate_repeat(w)
    finally:
        W.answer_kind = orig
    n_items = sum(len(P.trap_items(w, k, 0)) for k in w.mis_comps if k // W.PER_DOMAIN == W.MATHS)
    assert len(seen) == 2 * n_items > 0
    assert list(r) == ["PSTATE_repeat"] and abs(r["PSTATE_repeat"] - 0.25) < 1e-12, r
    assert all(s[0] is seen[0][0] for s in seen) and seen[0][0] is not w, "one branch"
    assert all(s[1] == w.sitting for s in seen), "one sitting"
    assert all(s[3] is P.ES1_INST for s in seen), "instrument"
    assert all(a[2] == b[2] for a, b in zip(seen[0::2], seen[1::2])), "identical item"
    assert all(np.array_equal(s[4], seen[0][4]) for s in seen), "learning between answers"


class PState(unittest.TestCase):
    """PSTATE (correction stub): 0 reproduces the base exactly and moves no main-world state at 1; per-item
    P(right) unchanged; pair disagreement |p1 - p2| within a component and sitting, independence across components and
    sittings; U indexed by learner id and shared by branches within a sitting; HC1's re-answers in a new sitting; the
    B2 lemma; the report-only pstate_repeat. Each check is also run on the mutants named for it and must fail. Not run
    here: patterns.py, or any harness that computes a statistic."""
    SAVED = ("N_LEARNERS", "FRAG", "FRAG_H", "USE_KNOWN", "PSTATE")

    def setUp(self):
        import patterns as P
        self.P = P
        self.saved = {k: getattr(W, k) for k in self.SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def assertCaught(self, check, mutant, *args):
        with self.assertRaises(AssertionError, msg=mutant):
            check(pstate_mutant(mutant), *args)

    def test_default_off(self):
        self.assertEqual(W.PSTATE, 1)  # adopted 2026-11-01 (review)
        self.assertIn('**({"PSTATE": W.PSTATE} if W.PSTATE else {})', (HERE / "patterns.py").read_text())

    def test_off_is_base_and_on_moves_no_world(self):
        """PSTATE 0 against the base (world state, main stream, harness answers) on c4e's short run; PSTATE 1 leaves the
        run itself unchanged (no main-world process answers a probe)."""
        base = source_variant("world", PSTATE_BASE_EDITS, "pbase")
        base.PSTATE = W.PSTATE = 0
        a, b = c4e_short_run(W), c4e_short_run(base)
        c4e_same(a, b, W, base)
        W.PSTATE = 1
        c = c4e_short_run(W)
        W.PSTATE = 0
        c4e_same(a, c, W, W)

    def test_marginal(self):
        pstate_check_marginal(W)
        self.assertCaught(pstate_check_marginal, "U mixed with the main draw")

    def test_pairs(self):
        pstate_check_pairs(W)
        for name in ("U per item", "U shared across components"):
            self.assertCaught(pstate_check_pairs, name)

    def test_index(self):
        pstate_check_index(W)
        self.assertCaught(pstate_check_index, "U indexed by position in idx")

    def test_branch(self):
        pstate_check_branch(W)
        self.assertCaught(pstate_check_branch, "token not kept across branch")

    def test_aligned(self):
        pstate_check_aligned(W)
        self.assertCaught(pstate_check_aligned, "main-stream draw skipped when on")

    def test_lemma_b2(self):
        pstate_check_lemma(W, self.P)
        self.assertCaught(pstate_check_lemma, "U mixed with the main draw", self.P)

    def test_harness_sittings(self):
        pstate_check_harness_source((HERE / "patterns.py").read_text())
        src = (HERE / "patterns.py").read_text()
        for old, new in PSTATE_MUTANTS["no new sitting after HC1 feedback"][1]:
            self.assertEqual(src.count(old), 1, old)
            src = src.replace(old, new)
        with self.assertRaises(AssertionError):
            pstate_check_harness_source(src)

    def test_repeat_harness(self):
        pstate_check_repeat(self.P)
        self.assertCaught(pstate_check_repeat, "pstate_repeat's second answer on another branch")


# ---- c4m r2: misconception variety (MISVAR; stub, design review B3-B6) ----

# The base before MISVAR: its world.py hunks reverted (new text -> old). mis_which and the constant stay, unread.
MISVAR_BASE_EDITS = (
    ("""                      + (("frag",) if FRAG else ()) + (("opt",) if MISVAR else ()) + (("quit",) if QUIT_LOG else ())})""",
     """                      + (("frag",) if FRAG else ()) + (("quit",) if QUIT_LOG else ())})"""),
    ("""    mis_rng = np.random.default_rng([seed, 4545])  # c4m: made and drawn always, read only with MISVAR on
    w.mis_v, w.mis_v2 = mis_rng.random((n, K)), mis_rng.random((n, K))
""", ""),
    ("""    if MISVAR:  # c4m: the option a misconception error would land on, fixed before learning moves frac: the fragment's
        # own answers (readout's fired & ~frag) on j, elimination and FRAG's landing on the lure (j = 1)
        land_on = np.where(fired & ~frag, mis_which(w, idx, k_c, w.theta[idx, k_c] / L[idx, k_c]), 1)
""", ""),
    ("""        if "opt" in w.log:  # c4m: MISVAR worlds only; 0 for every answer but a misconception error on a trap MC item
            w.log["opt"].append(np.where(miserr & is_short & mc & w.item_trap[item], land_on, 0).astype(np.int8))
""", ""),
    ("def answer_kind(w: World, idx, d, item, inst=None, with_option=False):",
     "def answer_kind(w: World, idx, d, item, inst=None):"),
    ("    own = fired.copy()  # c4m: the fragment's own answers, before elimination joins them\n", ""),
    ("""    kind = np.where(fired, 1, np.where(right, 0, 2))
    if not with_option:
        return kind, q
    j = mis_which(w, idx, np.full(len(idx), k), w.theta[idx, k] / L[idx, k]) if MISVAR else 1
    return kind, q, np.where(kind == 1, np.where(own, j, 1), 0)
""", "    return np.where(fired, 1, np.where(right, 0, 2)), q\n"),
)

MISVAR_MUTANTS = {  # the stub's four, then two that the base and lemma checks exist for
    "pi1 constant": ("world", [(
        "RSP.lure_pick(np.clip(frac, 0, 1)), 1, early)", "RSP.lure_pick(0.0), 1, early)")]),
    "v' = v": ("world", [("    early = np.where(w.mis_v2[i, k] < 0.5, 2, 3)\n", "    early = np.where(w.mis_v[i, k] < 0.5, 2, 3)\n")]),
    "j redrawn per attempt": ("world", [(
        "    return np.where(w.mis_v[i, k] < RSP.lure_pick(", "    return np.where(w.rng.random(np.shape(i)) < RSP.lure_pick(")]),
    "miserr changed": ("world", [(
        "        land_on = np.where(fired & ~frag, mis_which(w, idx, k_c, w.theta[idx, k_c] / L[idx, k_c]), 1)\n",
        "        land_on = np.where(fired & ~frag, mis_which(w, idx, k_c, w.theta[idx, k_c] / L[idx, k_c]), 1)\n"
        "        miserr = miserr & (land_on == 1)  # only the persistent misconception counts as an error\n")]),
    "v drawn from the main stream": ("world", [(
        "    mis_rng = np.random.default_rng([seed, 4545])", "    mis_rng = w.rng")]),
    "non-lure wrong over all three options": ("patterns", [(
        "    sh[~mis & ~guess, 1:] = 0.5\n", "    sh[~mis & ~guess] = 1 / 3\n")]),
    "EE kind 1 left on the lure": ("patterns", [(
        "    return np.where(kind == 1, j, other) if W.MISVAR else other\n", "    return other\n")]),
}


def misvar_mutant(name):
    module, edits = MISVAR_MUTANTS[name]
    return source_variant(module, edits, "mvmut")


def misvar_options(M, w, misvar):
    """answer_kind with_option from the end state (branches, as c4e_answers reads): (kind, p, j) per item and instrument."""
    import response as R
    M.MISVAR = misvar
    every = np.arange(M.N_LEARNERS)
    out = []
    for k in w.mis_comps[:3]:
        for it in np.flatnonzero(w.item_trap[k * M.ITEMS_PER_COMP:(k + 1) * M.ITEMS_PER_COMP]) + k * M.ITEMS_PER_COMP:
            for inst in (None, R.CR, R.MC4):
                out.append(M.answer_kind(M.branch(w), every, k // M.PER_DOMAIN, int(it), inst, with_option=True))
    return out


def misvar_check_off(M):
    """MISVAR 0 reproduces the base before it (world state, main stream, logs, harness answers) on c4e's short run under
    the world defaults; v and v' come from their own stream; with_option at 0 is (kind, p) and j = 1 on kind 1 only."""
    base = source_variant("world", MISVAR_BASE_EDITS, "mvbase")
    M.MISVAR = base.MISVAR = 0
    a, b = c4e_short_run(M), c4e_short_run(base)
    assert a.item_trap[M.logs(a)["item"]].sum() > 1000  # the trap code ran
    assert "opt" not in a.log
    c4e_same(a, b, M, base)
    g = np.random.default_rng([0, 4545])
    v = g.random((M.N_LEARNERS, M.K))
    assert np.array_equal(a.mis_v, v) and np.array_equal(a.mis_v2, g.random((M.N_LEARNERS, M.K))), "own stream"
    for (k1, q1, j1), (k0, q0) in zip(misvar_options(M, a, 0), c4e_answers_kinds(base, b)):
        assert np.array_equal(k1, k0) and np.array_equal(q1, q0), "with_option moved the answer"
        assert np.array_equal(j1, (k1 == 1).astype(int)), "MISVAR 0 option"


def c4e_answers_kinds(M, w):
    """(kind, p) as misvar_options reads them, from a module without with_option."""
    import response as R
    every = np.arange(M.N_LEARNERS)
    out = []
    for k in w.mis_comps[:3]:
        for it in np.flatnonzero(w.item_trap[k * M.ITEMS_PER_COMP:(k + 1) * M.ITEMS_PER_COMP]) + k * M.ITEMS_PER_COMP:
            for inst in (None, R.CR, R.MC4):
                out.append(M.answer_kind(M.branch(w), every, k // M.PER_DOMAIN, int(it), inst))
    return out


def misvar_check_on(M):
    """MISVAR 1 moves nothing but the option reads: world state, main stream, every log but `opt`, and harness answers
    (kind, p) equal MISVAR 0's on the short run. `opt` is nonzero exactly on misconception errors at trap MC items, and
    takes all three values; answer_kind's j is 1-3 on kind 1 and 0 elsewhere."""
    M.MISVAR = 1
    a = c4e_short_run(M)
    M.MISVAR = 0
    b = c4e_short_run(M)
    assert "opt" in a.log and "opt" not in b.log
    c4e_same(a, b, M, M, skip_log=("opt",))
    lg = M.logs(a)
    it = lg["item"].astype(int)
    on = lg["miserr"] & (lg["comp"] >= 0) & a.item_trap[it] & a.item_mc[it]
    assert np.array_equal(lg["opt"] > 0, on), "opt off its rows"
    assert set(np.unique(lg["opt"][on])) == {1, 2, 3}, np.unique(lg["opt"][on])
    some = False
    for (k1, q1, j1), (k0, q0, j0) in zip(misvar_options(M, a, 1), misvar_options(M, b, 0)):
        assert np.array_equal(k1, k0) and np.array_equal(q1, q0), "MISVAR moved an answer"
        assert np.all((j1 > 0) == (k1 == 1)) and np.all(j1 <= 3)
        some |= bool((j1 > 1).any())
    assert some, "no answer on an early misconception"


def misvar_check_pi1(M, fracs=(0.0, 0.5, 0.9)):
    """pi1 = lure_pick(frac) and v' independent of v: over every learner x component, P(j = 1) = lure_pick(frac) and
    P(j = 2 | j > 1) = 1/2 (4 SD). In attempt (no elimination, so every misconception error is the fragment's) and in
    answer_kind, each fired answer is on mis_which's j at the frac answered; a lure elimination is on option 1."""
    import response as R
    M.MISVAR = 1
    for frac in fracs:
        M.USE_ELIM = 1
        w, k, item = c4e_trap_world(M, frac, frag=0, frag_h=0.0)
        n, every = M.N_LEARNERS, np.arange(M.N_LEARNERS)
        ii, kk = np.meshgrid(every, np.arange(M.K), indexing="ij")
        j = M.mis_which(w, ii, kk, np.full(ii.shape, frac))
        p1 = float(R.lure_pick(frac))
        assert within((j == 1).mean(), j.size, p1, 4.0), ("pi1", frac, (j == 1).mean(), p1)
        early = j > 1
        assert within((j[early] == 2).mean(), early.sum(), 0.5, 4.0), ("v'", frac, (j[early] == 2).mean())
        M.USE_ELIM = 0
        lg = c4e_attempts(M, w, k, reps=3)
        f = lg["miserr"]
        assert f.sum() > 200, f.sum()
        want = M.mis_which(w, lg["learner"][f].astype(int), np.full(f.sum(), k), np.full(f.sum(), frac))
        assert np.array_equal(lg["opt"][f], want), ("attempt option", frac)
        kind, _, jj = M.answer_kind(w, every, M.MATHS, item, R.MC4, with_option=True)
        assert np.array_equal(jj[kind == 1], M.mis_which(w, every, np.full(n, k), np.full(n, frac))[kind == 1])
        M.USE_ELIM = 1
        w.readout_u[:] = 1.0  # the fragment never fires: every misconception error is an elimination
        lg = c4e_attempts(M, w, k, reps=12)  # at frac .9 four in 100 answers are wrong since D0064 (ATT_ETA0)
        assert lg["miserr"].sum() > 100 and np.all(lg["opt"][lg["miserr"]] == 1), ("elimination", frac)
        kind, _, jj = M.answer_kind(w, every, M.MATHS, item, R.MC4, with_option=True)
        assert (kind == 1).sum() > 20 and np.all(jj[kind == 1] == 1), ("answer_kind elimination", frac)


def misvar_check_stable(M, reps=6):
    """j is stable for a learner at fixed frac: across attempts (no learning) and across sittings and branches of
    answer_kind, every learner's fired answers sit on one option; non-vacuous (all three occur)."""
    import response as R
    M.MISVAR, M.USE_ELIM = 1, 0
    w, k, item = c4e_trap_world(M, 0.25, frag=0, frag_h=0.0)
    every = np.arange(M.N_LEARNERS)
    lg = c4e_attempts(M, w, k, reps=reps)
    f = lg["miserr"]
    seen = {}
    for i, o in zip(lg["learner"][f].astype(int), lg["opt"][f]):
        seen.setdefault(i, set()).add(int(o))
    for _ in range(reps):
        M.new_sitting(w)
        kind, _, j = M.answer_kind(M.branch(w), every, M.MATHS, item, R.MC4, with_option=True)
        for i in np.flatnonzero(kind == 1):
            seen.setdefault(int(i), set()).add(int(j[i]))
    assert set().union(*seen.values()) == {1, 2, 3}
    moved = [i for i, s in seen.items() if len(s) > 1]
    assert not moved, ("j moved", len(moved))


def misvar_check_lemma(M, P):
    """Stub §2 at M = 1 (MISVAR 0), on the short run's logged trap MC errors by level third: per item and third the keyed
    option's share m is at least 1/3 (where the reduction holds: else the least share is option 1), and the expected-share
    S equals the registered (3m - 1)/2, pooled per third, to floating tolerance."""
    M.MISVAR = 0
    w = c4e_short_run(M)
    lg = M.logs(w)
    it = lg["item"].astype(int)
    m = np.isin(lg["comp"], w.mis_comps) & ~lg["correct"] & w.item_trap[it] & w.item_mc[it]
    mis, guess, item = lg["miserr"][m], lg["guess"][m], it[m]
    assert m.sum() > 1000 and guess.any() and (~mis & ~guess).any(), "vacuous"
    assert not (mis & guess).any()  # GUESS_NO_RETRIEVAL: exclusive
    level = w.theta[:, :M.PER_DOMAIN * len(M.TAUGHT)].mean(1)
    third = np.minimum(2, (np.argsort(np.argsort(level)) * 3) // M.N_LEARNERS)[lg["learner"][m].astype(int)]
    x = mis + guess / 3
    cells = [x[(third == t) & (item == i)].mean() for t in range(3) for i in np.unique(item[third == t])]
    assert len(cells) > 10 and min(cells) >= 1 / 3, min(cells)
    new = P.c4_expected_S(P.c4_option_shares(mis, guess), item, third)
    old = [(3 * x[third == t].mean() - 1) / 2 for t in range(3)]
    assert np.allclose(new, old, rtol=0, atol=1e-12), (new, old)


def misvar_check_shares(P):
    """The expected-share S and its holdout on planted answers (no model run)."""
    mis = np.array([1, 1, 1, 1, 0, 0], bool)
    guess = np.array([0, 0, 0, 0, 1, 0], bool)
    opt = np.array([1, 1, 1, 2, 0, 0])
    sh = P.c4_option_shares(mis, guess, opt)
    assert np.allclose(sh.sum(1), 1) and np.allclose(sh.mean(0), [10 / 18, 11 / 36, 5 / 36]), sh.mean(0)
    item, third = np.zeros(6, int), np.zeros(6, int)
    S = P.c4_expected_S(sh, item, third)
    assert abs(S[0] - (1 - 3 * 5 / 36)) < 1e-12 and np.isnan(S[1]), S
    assert np.allclose(P.c4_option_shares(mis, guess), P.c4_option_shares(mis, guess, np.where(mis, 1, 0)))
    # two items in one third, weighted by errors: S = (6 S_a + 2 S_b) / 8, S_b = 1 - 3 x 0 (two answers on option 1)
    S2 = P.c4_expected_S(np.r_[sh, P.c4_option_shares(np.ones(2, bool), np.zeros(2, bool))], np.r_[item, 1, 1], np.zeros(8, int))
    assert abs(S2[0] - (6 * S[0] + 2) / 8) < 1e-12, S2
    # holdout: the least option is picked on the picking half and measured on the other
    n = 40
    pick = np.random.default_rng(P.C4M_HOLDOUT).permutation(n) < n // 2
    learner = np.arange(n)
    o = np.where(pick, 2, np.where(learner % 2 == 0, 3, 1))  # picking half all on 2: options 1 and 3 tie at zero, the
    sh = P.c4_option_shares(np.ones(n, bool), np.zeros(n, bool), o)  # first (1) is picked; measured half is 1 or 3
    H = P.c4_holdout_S(sh, np.zeros(n, int), np.zeros(n, int), learner, n)
    meas = ~pick
    assert abs(H[0] - (1 - 3 * (o[meas] == 1).mean())) < 1e-12, H


def misvar_check_ee(P):
    """EE's options: kind 2 keeps the 7801-stream split between options 2 and 3 (same draws, same stream state at either
    setting); kind 1 is on option 1 at MISVAR 0 (the old expression exactly) and on j under MISVAR; ee_check reads
    answer_kind's j and builds its options with ee_options."""
    import ast
    rng = np.random.default_rng(9)
    n = 300
    kind = rng.integers(0, 3, n)
    j = np.where(kind == 1, rng.integers(1, 4, n), 0)
    out = {}
    for mv in (0, 1):
        W.MISVAR = mv
        g = np.random.default_rng(7801)
        out[mv] = (P.ee_options(kind, j, g), g.bit_generator.state)
    g = np.random.default_rng(7801)
    old = np.where(kind == 2, 2 + (g.random(n) < 0.5), kind)
    assert np.array_equal(out[0][0], old) and out[0][1] == g.bit_generator.state, "MISVAR 0"
    assert out[1][1] == out[0][1] and np.array_equal(out[1][0][kind != 1], old[kind != 1]), "kind 2 split moved"
    assert np.array_equal(out[1][0][kind == 1], j[kind == 1]) and (j[kind == 1] > 1).any(), "kind 1 not on j"
    fn = next(f for f in ast.parse((HERE / "patterns.py").read_text()).body
              if isinstance(f, ast.FunctionDef) and f.name == "ee_check")
    calls = [c for c in ast.walk(fn) if isinstance(c, ast.Call)]
    ak = [c for c in calls if getattr(c.func, "attr", None) == "answer_kind"]
    assert len(ak) == 2 and all(any(kw.arg == "with_option" and kw.value.value is True for kw in c.keywords) for c in ak)
    assert any(getattr(c.func, "id", None) == "ee_options" for c in calls)


class MisVar(unittest.TestCase):
    """c4m r2 (stub): MISVAR 0 reproduces the base exactly; MISVAR 1 moves nothing but `opt` and the option
    reads; pi1 = lure_pick(frac), v' independent; j stable for a learner at fixed frac; the §2 expected-share S reduces to
    the registered C4S at M = 1 (lemma on logged data); EE's kind 1 on j, kind 2's split unchanged. Each check is also run
    on the mutants named for it and must fail. Not run here: patterns.py, or any harness that computes a statistic."""
    SAVED = ("N_LEARNERS", "FRAG", "FRAG_H", "USE_KNOWN", "USE_ELIM", "MISVAR", "PSTATE", "GUESS_NO_RETRIEVAL")

    def setUp(self):
        import patterns as P
        self.P = P
        self.saved = {k: getattr(W, k) for k in self.SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def assertCaught(self, check, mutant, *args):
        with self.assertRaises(AssertionError, msg=mutant):
            check(misvar_mutant(mutant), *args)

    def test_defaults(self):
        self.assertEqual((W.MISVAR, W.PSTATE, W.GUESS_NO_RETRIEVAL), (0, 1, 1))
        self.assertIn('**({"MISVAR": W.MISVAR} if W.MISVAR else {})', (HERE / "patterns.py").read_text())
        W.MISVAR = 1
        harness, self.P.HARNESS_1101 = self.P.HARNESS_1101, 0  # on by default since D0038
        try:
            with self.assertRaisesRegex(ValueError, "HARNESS_1101"):  # MISVAR's C4S needs its thirds; raised before
                self.P.v7d_end(None, None)  # anything is read
        finally:
            self.P.HARNESS_1101 = harness

    def test_off_is_base(self):
        misvar_check_off(W)
        self.assertCaught(misvar_check_off, "v drawn from the main stream")

    def test_on_moves_only_options(self):
        misvar_check_on(W)
        for name in ("miserr changed", "j redrawn per attempt"):
            self.assertCaught(misvar_check_on, name)

    def test_pi1_and_split(self):
        misvar_check_pi1(W)
        for name in ("pi1 constant", "v' = v"):
            self.assertCaught(misvar_check_pi1, name)

    def test_stable(self):
        misvar_check_stable(W)
        self.assertCaught(misvar_check_stable, "j redrawn per attempt")

    def test_lemma(self):
        misvar_check_lemma(W, self.P)
        self.assertCaught(lambda P: misvar_check_lemma(W, P), "non-lure wrong over all three options")

    def test_shares(self):
        misvar_check_shares(self.P)

    def test_ee(self):
        misvar_check_ee(self.P)
        self.assertCaught(misvar_check_ee, "EE kind 1 left on the lure")


# Statistics added after a reference was written (reported in every run, so absent from it): V8E_*, V8E2_* ..., v8f's
# V8F_*, c4e's ES1-ES3.
NEW_STATS = ("V8E", "V8F", "ES1_", "ES2_", "ES3_")


class MiserrSplit(unittest.TestCase):
    """Row 226 (20 Nov 2026): world.attempt logs `miserr_elim`, the miserr entries option elimination set (USE_ELIM's
    `pick`, FRAG's `land`), beside `miserr`; miserr & ~miserr_elim is the fragment's readout. On c4e's constructed trap
    world: the split is a subset of miserr, both parts occur on MC with USE_ELIM on, none is elimination on CR or with
    USE_ELIM off, and FRAG's landing counts as elimination. Logged only: the before/after identity of every other log
    key and of the world state is recorded on the work queue row (written and scored by the same session: a smoke check)."""
    SAVED = ("N_LEARNERS", "FRAG", "FRAG_H", "USE_KNOWN", "USE_ELIM")

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in self.SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def split(self, fmt, elim=1, frag=0, frag_h=0.0):
        w, k, _ = c4e_trap_world(W, 0.5, n=300, frag=frag, frag_h=frag_h)
        W.USE_ELIM = elim
        lg = c4e_attempts(W, w, k, reps=20, fmt=fmt)
        mis, el = lg["miserr"], lg["miserr_elim"]
        self.assertFalse((el & ~mis).any(), "miserr_elim outside miserr")
        return int((mis & ~el).sum()), int(el.sum())

    def test_split(self):
        frag_n, elim_n = self.split("mc")
        self.assertGreater(frag_n, 0)
        self.assertGreater(elim_n, 0)
        self.assertEqual(self.split("cr")[1], 0)  # no options, no elimination
        self.assertEqual(self.split("mc", elim=0)[1], 0)
        f1, e1 = self.split("mc", frag=1, frag_h=1.0)  # every effortful attempt fragmentary: no readout, landing only
        self.assertEqual(f1, 0)
        self.assertGreater(e1, 0)


class ScoredOn(unittest.TestCase):
    """(row 33): targets.SCORED_ON is the band and readout DC1_near, DC4_near_minus_far and V8E_r_value_pre are
    scored on. The registrations that already scored them (v8h, flight 1) hold their own copies; they must agree, and
    the registry's band must be SCORED_ON's."""

    def test_agree(self):
        import targets as T
        import score_flight1 as F1
        import score_v8h as H
        import yaml
        for mod in (F1, H):
            for k, b in mod.DC_ROWS_RESTATED.items():
                self.assertEqual(tuple(b), T.SCORED_ON[k].get("registered", T.SCORED_ON[k]["band"]), (mod.__name__, k))
                self.assertEqual(T.SCORED_ON[k]["readout"], f"year1.latent.{k}")
        self.assertEqual(T.SCORED_ON["V8E_r_value_pre"]["readout"], T.STAGED_PATH_1["deciding_key"]["V8E_r_value_pre"])
        self.assertEqual(T.SCORED_ON["V8E_r_value_pre"]["band"], tuple(T.STAGED_AUDIT_VALUE["V8E_r_value_pre"]["band"]))
        reg = {e["key"]: e for e in __import__("targets_files").load(Path(__file__).parent)["entries"]}
        for k, v in T.SCORED_ON.items():
            self.assertEqual(tuple(reg[k]["band"]), v["band"], k)
            self.assertEqual(reg[k]["band_from"], "targets.SCORED_ON", k)
        # the emulator's band for each row is SCORED_ON's, keyed by the readout it is read on
        fc = json.loads((Path(__file__).parent / "emulator" / "fit-config.json").read_text())["rows"]
        for k, v in T.SCORED_ON.items():
            self.assertEqual(tuple(fc[k]["band_last_registration"]), v.get("registered", v["band"]), k)
            key = v["readout"].rsplit(".", 1)[-1] if v["source"] == "selfconcept" else v["readout"]
            self.assertEqual(fc[k].get("readout_key", k), key, k)


class Obs2PL(unittest.TestCase):
    """OBS_2PL (traces/obs2pl_screen.md): off by default and byte-identical off; on, the main stream is unchanged,
    the item spreads and discriminations follow the sourced constants, and only four-option one-keyed MC moves to .18."""
    BASE = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25,V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40,"
            "GAME_HARD=2.0,GAME_BASE=-6.25,patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1")

    def tearDown(self):
        import response as R
        W.OBS_2PL, R.GUESS = 0, {}

    def test_default_off(self):
        import response as R
        self.assertEqual(W.OBS_2PL, 0)
        w = W.build(0)
        self.assertIsNone(w.item_a)
        self.assertEqual(R.GUESS, {})
        self.assertEqual((W.obs_item_sd(), W.obs_item_sd(True)), (0.6, 0.5))

    def test_on_keeps_main_stream_and_spreads(self):
        import response as R
        keep = W.N_LEARNERS
        try:
            W.N_LEARNERS = 200
            w0 = W.build(0)
            W.OBS_2PL = 1
            w1 = W.build(0)
        finally:
            W.N_LEARNERS = keep
        for f in ("theta", "k_tilde", "beta", "lure", "item_mc", "idio", "state", "engage"):
            np.testing.assert_array_equal(getattr(w0, f), getattr(w1, f), f)
        ns = W.K * W.ITEMS_PER_COMP
        self.assertAlmostEqual(W.obs_item_sd() ** 2 + 0.3 ** 2, (0.61 * 1.28) ** 2, places=12)
        # the same main-stream normals, rescaled: short items' own term by .72/.6, composites by .78/.5
        np.testing.assert_allclose(w1.delta_item[ns:], w0.delta_item[ns:] * (W.obs_item_sd(True) / 0.5), rtol=1e-12)
        fmt_mc = w1.item_mc & (np.arange(len(w1.item_mc)) < ns)
        z = np.random.default_rng([0, 2201]).standard_normal(len(w1.item_mc))
        np.testing.assert_allclose(np.log(w1.item_a), np.where(fmt_mc, 0.31, 0.25) * z, rtol=1e-12)
        self.assertEqual(R.GUESS, {(4, 1): 0.18})
        q = np.linspace(0, 1, 11)
        np.testing.assert_allclose(R.observed(q, True), 0.18 + 0.82 * q)
        np.testing.assert_allclose(R.observed(q, True, options=5), 0.2 + 0.8 * q)  # other instruments keep keyed/options
        np.testing.assert_array_equal(R.floor(True), 0.25)  # a disengaged guess stays a uniform pick

    @unittest.skipUnless(SLOW, "SLOW=1")
    def test_off_reproduces_base_arm(self):
        """With OBS_2PL unset, patterns.py seed 0 on the vpre base arm reproduces the stored c2-gh2-gb-6.25 output, every
        key but run time and version (about 4 minutes)."""
        tag = "chk-obs2pl-off"
        env = dict(os.environ, OVERRIDE=self.BASE, TAG=tag, OMP_NUM_THREADS="1")
        env.pop("RIVAL", None)
        subprocess.run([sys.executable, "patterns.py", "--seed", "0"], cwd=HERE, env=env, check=True,
                       stdout=subprocess.DEVNULL)
        f = HERE / "out" / f"patterns-v7k-ee-{tag}-seed0.json"
        try:
            new = json.loads(f.read_text())
        finally:
            f.unlink(missing_ok=True)
        ref = json.loads((HERE / "out" / "patterns-v7k-ee-c2-gh2-gb-6.25-seed0.json").read_text())
        for d in (new, ref):
            d.pop("seconds"), d.pop("version")
        self.assertEqual(set(new), set(ref))
        for k in ref:
            self.assertEqual(new[k], ref[k], k)


class GapDropObs(unittest.TestCase):
    """GAP_DROP_OBS (follow-up; out/ledger/prior-gapdrop-followup.json): the session-start drop on the observed
    answer probability. Off by default and byte-identical off (against attempt with the switch's hunks reverted); on, it
    draws nothing, lowers success only on day returns (the first short answer on a component today after an earlier
    day's practice), and leaves every other answer as it was. GAP_DROP's sizes are answer-sized .15 / 1.45."""

    def setUp(self):
        self.saved = (W.GAP_DROP_OBS, W.GAP_OBS_STEP, W.GAP_OBS_DOSE, W.N_LEARNERS, W.FRAG, W.FRAG_H)

    def tearDown(self):
        W.GAP_DROP_OBS, W.GAP_OBS_STEP, W.GAP_OBS_DOSE, W.N_LEARNERS, W.FRAG, W.FRAG_H = self.saved

    def test_defaults(self):
        self.assertEqual((W.GAP_DROP, W.GAP_STEP, W.GAP_DOSE), (0, 0.15, 1.45))
        self.assertEqual(W.GAP_DROP_OBS, 0)

    def test_off_matches_the_base(self):
        base = source_variant("world", GAP_OBS_BASE_EDITS, "gapobsbase")
        W.GAP_DROP_OBS, W.GAP_OBS_STEP, W.GAP_OBS_DOSE = 0, 0.9, 1.3  # sizes do nothing while the switch is off
        a, b = c4e_short_run(W, days=40), c4e_short_run(base, days=40)
        c4e_same(a, b, W, base)

    def returns_world(self):
        """A world 3 school days in; learners split: even ones last practised the component 3 days ago (day returns),
        odd ones today (not returns)."""
        w = W.build(0)
        for _ in range(3):
            W.school_day(w)
        k = W.comp(0, 0)
        cal = W.calendar(w.day)
        idx = np.arange(W.N_LEARNERS)
        w.last_prac[:, k] = np.where(idx % 2 == 0, cal - 3, cal)
        return w, idx, k

    def answers(self, w, idx, k, on, ns=None):
        """One attempt by every learner on the component (constructed response, no help, so the switch alone can move
        the main stream). ns: a mutant's namespace, whose attempt reads its own copy of the switch."""
        g = vars(W) if ns is None else ns
        g.update(GAP_DROP_OBS=on, GAP_OBS_STEP=0.5, GAP_OBS_DOSE=0.5)
        b = W.branch(w)
        n = len(idx)
        y = g["attempt"](b, idx, 0, np.full(n, k), np.full(n, -1), help_ok=False, log=False, fmt="cr")
        return y, b.rng.bit_generator.state

    def check_on(self, ns=None):
        W.N_LEARNERS = 400
        w, idx, k = self.returns_world()
        y0f, s0 = self.answers(w, idx, k, 0)
        y1f, s1 = self.answers(w, idx, k, 1, ns)
        ret = idx % 2 == 0
        assert s0 == s1, "the switch drew from the main stream"
        assert np.array_equal(y1f[~ret], y0f[~ret]), "a non-return answer moved"
        assert not (y1f & ~y0f).any(), "a day return gained a success"
        assert (y0f & ~y1f)[ret].sum() > 0, "no day return lost a success"

    def test_on_moves_only_day_returns_and_draws_nothing(self):
        self.check_on()

    def test_mutations_are_caught(self):
        """The drop on every short answer, or on no answer, each fail the on check."""
        import inspect
        src = inspect.getsource(_unwrapped(W.attempt))
        for old, new in (("back_o = is_short & (lpo >= 0) & (lpo < cal)", "back_o = is_short"),
                         ("    y = (u_y < p_y) & ~miserr\n", "    y = (u_y < p) & ~miserr\n")):
            self.assertEqual(src.count(old), 1, old)
            ns = dict(vars(W))
            exec(compile(src.replace(old, new), "world_mutant", "exec"), ns)
            with self.assertRaises(AssertionError, msg=old):
                self.check_on(ns)


class EmptyES1(unittest.TestCase):
    """patterns-empty-es1 (11 Nov 2026): a world whose maths misconception components hold no trap-item pair (seen at
    N 500, seed 12, in every variant) gives explicit not-computable ES1-ES3 statistics (None, JSON null; ES1_pairs 0)
    in the order a computable result has, instead of raising on np.stack of an empty list; PSTATE_repeat is None with
    no trap item instead of a NaN. Stub branches only: no world is built."""

    def setUp(self):
        import types
        import patterns as P
        self.P, self.stub = P, types.SimpleNamespace(mis_comps=[])

    def test_no_pairs(self):
        P = self.P
        K_ = P.es1_answers(self.stub)
        self.assertEqual(K_.shape, (W.N_LEARNERS, 0, 2))
        r = P.es1_stats(K_, np.arange(float(W.N_LEARNERS)))
        self.assertEqual(r["ES1_pairs"], 0)
        self.assertTrue(all(v is None for k, v in r.items() if k != "ES1_pairs"), r)
        self.assertIsNone(json.loads(json.dumps(r))["ES1_gap"])
        self.assertEqual(list(r), list(P.es1_stats(np.zeros((100, 3, 2), int), np.arange(100.0))))

    def test_pstate_no_items(self):
        saved = W.new_sitting, W.branch
        W.new_sitting, W.branch = (lambda w: None), (lambda w: self.stub)
        try:
            r = self.P.pstate_repeat(self.stub)
        finally:
            W.new_sitting, W.branch = saved
        self.assertEqual(r, {"PSTATE_repeat": None})


@unittest.skipUnless(SLOW, "SLOW=1")
class Regressions(unittest.TestCase):
    def test_facts_v7n_reproduced(self):
        ref = HERE / "out" / "facts-v7n-seed0.json"
        out, checks = F.fact_patterns(F.learners(W.build(0)), np.random.default_rng(7900))
        stored = json.loads(ref.read_text())
        self.assertEqual(checks, stored["checks"])
        self.assertEqual(json.loads(json.dumps(out, default=float)), stored["stats"])

    def test_v8e_switches_off_reproduce_reference(self):
        """With V8E and EXT_TRANSIENT off, patterns.py at N = 500, seed 0 reproduces the step-3 reference exactly
        (every key but run time, version and the new V8E_* statistics). The check's own output is deleted."""
        tag = "chk-v8e-off"
        env = dict(os.environ, OVERRIDE="N_LEARNERS=500,COPY_NO_RETRIEVAL=0,GUESS_NO_RETRIEVAL=0,PSTATE=0", TAG=tag, OMP_NUM_THREADS="1")
        env.pop("RIVAL", None)
        subprocess.run([sys.executable, "patterns.py", "--seed", "0"], cwd=HERE, env=env, check=True,
                       stdout=subprocess.DEVNULL)
        f = HERE / "out" / f"patterns-v7k-ee-{tag}-seed0.json"
        try:
            new = json.loads(f.read_text())
        finally:
            f.unlink(missing_ok=True)
        ref = json.loads((HERE / "out" / "patterns-v7k-ee-wt500-base-seed0.json").read_text())
        for d in (new, ref):
            d.pop("seconds"), d.pop("version")
            d["stats"] = {k: v for k, v in d["stats"].items() if not k.startswith(NEW_STATS)}
        self.assertEqual(set(new), set(ref))
        for k in ref:
            self.assertEqual(new[k], ref[k], k)


    def test_v8e2_off_with_harness_1101_reproduces_reference(self):
        """With V8E2 off and HARNESS_1101 = 1, patterns.py at N = 500, seed 0 reproduces the HARNESS_1101 reference
        exactly (every key but run time, version, V8E*_ statistics and the old-harness *_h0 keys)."""
        tag = "chk-v8e2-off-h1101"
        env = dict(os.environ, OVERRIDE="N_LEARNERS=500,COPY_NO_RETRIEVAL=0,GUESS_NO_RETRIEVAL=0,patterns.HARNESS_1101=1", TAG=tag, OMP_NUM_THREADS="1")
        env.pop("RIVAL", None)
        subprocess.run([sys.executable, "patterns.py", "--seed", "0"], cwd=HERE, env=env, check=True,
                       stdout=subprocess.DEVNULL)
        f = HERE / "out" / f"patterns-v7k-ee-{tag}-seed0.json"
        try:
            new = json.loads(f.read_text())
        finally:
            f.unlink(missing_ok=True)
        ref = json.loads((HERE / "out" / "patterns-v7k-ee-wt500-h1101-seed0.json").read_text())
        for d in (new, ref):
            d.pop("seconds"), d.pop("version")
            d["stats"] = {k: v for k, v in d["stats"].items() if not k.startswith(NEW_STATS) and not k.endswith("_h0")}
        self.assertEqual(set(new), set(ref))
        for k in ref:
            self.assertEqual(new[k], ref[k], k)

    def test_v8e4_off_with_copy_fix_default_reproduces_reference(self):
        """With the world defaults (COPY_NO_RETRIEVAL = 1, V8E2 = V8E4 = 0), patterns.py at N = 500, seed 0 reproduces
        the copy-fix reference exactly (every key but run time, version and V8E*_ statistics)."""
        self.assertEqual((W.COPY_NO_RETRIEVAL, W.V8E2, W.V8E4), (1, 0, 0))
        tag = "chk-v8e4-off-cnr"
        env = dict(os.environ, OVERRIDE="N_LEARNERS=500,GUESS_NO_RETRIEVAL=0", TAG=tag, OMP_NUM_THREADS="1")  # W1b pinned off
        env.pop("RIVAL", None)
        subprocess.run([sys.executable, "patterns.py", "--seed", "0"], cwd=HERE, env=env, check=True,
                       stdout=subprocess.DEVNULL)
        f = HERE / "out" / f"patterns-v7k-ee-{tag}-seed0.json"
        try:
            new = json.loads(f.read_text())
        finally:
            f.unlink(missing_ok=True)
        ref = json.loads((HERE / "out" / "patterns-v7k-ee-wt500-cnr-seed0.json").read_text())
        for d in (new, ref):
            d.pop("seconds"), d.pop("version")
            d["stats"] = {k: v for k, v in d["stats"].items() if not k.startswith(NEW_STATS)}
        self.assertEqual(set(new), set(ref))
        for k in ref:
            self.assertEqual(new[k], ref[k], k)


class StateEstimator(unittest.TestCase):
    """estimator.py (state-estimation, design note 2026-11-04): closed-form cases with known item parameters. The
    filter is fstep.run_gauss imported from a separate study, not a copy."""

    @staticmethod
    def _model(K, mu, W_, D, a, b, c, d, beta=0.0):
        import estimator as E
        pr = E.GS.Prior("dense", np.asarray(mu, float), np.asarray(D, float), W=np.asarray(W_, float).reshape(K, 1))
        I = len(a)
        return E.Model(K, np.asarray(a, float), np.asarray(b, float), np.asarray(c, float), np.asarray(d, float), beta,
                       pr, np.ones(K), np.zeros(K), 0.0, 1.0)

    @staticmethod
    def _obs(l, i, k, y, t):
        import estimator as E
        n = len(l)
        return E.Obs(np.asarray(l), np.asarray(i), np.asarray(k), np.asarray(y, float), np.asarray(t, float),
                     np.zeros(n, bool), np.zeros(n, np.int8))

    def _post(self, m, ob, T, adf=True):
        import estimator as E
        at = E.Att(ob)
        o = E.run_filter(at, m, adf=adf)
        Q, Sv, N = E.sites_at(o, np.arange(at.nl), np.full(at.nl, float(T)), m.K, read="filter")
        return E.posterior(m.prior, Q, Sv), at, o

    def test_one_answer_matches_exact_posterior(self):
        """One learner, one CR item (a 1.3, b 0.2, c 0, d 1), prior s ~ N(0.1, 0.8^2 + 0.5): the moment-matched
        posterior equals the exact posterior's mean within 0.02 and variance within 0.03 (quadrature)."""
        import estimator as E
        m = self._model(1, [0.1], [0.8], [0.5], [1.3], [0.2], [0.0], [1.0])
        x = np.linspace(-10, 10, 20001)
        v0 = 0.8 ** 2 + 0.5
        pri = np.exp(-(x - 0.1) ** 2 / (2 * v0))
        for y in (1, 0):
            p, _, _ = self._post(m, self._obs([0], [0], [0], [y], [0.0]), 10.0)
            lik = E.sigmoid(1.3 * (x - 0.2))
            wgt = pri * (lik if y else 1 - lik)
            wgt /= wgt.sum()
            mean = (wgt * x).sum()
            var = (wgt * (x - mean) ** 2).sum()
            self.assertAlmostEqual(p["m"][0, 0], mean, delta=0.02)
            self.assertAlmostEqual(p["v"][0, 0], var, delta=0.03)
            self.assertEqual(int(np.sign(p["m"][0, 0] - 0.1)), 1 if y else -1)  # direction, not only size

    def test_item_uncertainty_predictive(self):
        """item_var (calibrate(item_unc=...), sparse-item-pooling README Addendum 2): changes only the predictive P.
        With zero item variance P equals the point P bitwise; m, v and the state are unchanged; with V_b alone ("b")
        P is the probit at v + V_b; widening never moves P away from the item's no-information value (c + d) / 2 side,
        i.e. |logit-scale z| shrinks; and P_point is the run without item_var, bit for bit."""
        import copy
        import estimator as E
        m, ob = self._random_case(False)
        at = E.Att(ob)
        o0 = E.run_filter(at, m, decay_read=True)
        I = len(m.a)
        mz = copy.deepcopy(m)
        mz.item_var, mz.meta["item_unc"] = (np.zeros(I), np.zeros(I), np.zeros(I)), "ab"
        oz = E.run_filter(at, mz, decay_read=True)
        self.assertEqual(oz["P"].tobytes(), o0["P"].tobytes())
        self.assertEqual(oz["P_point"].tobytes(), o0["P"].tobytes())
        self.assertEqual(oz["m"].tobytes(), o0["m"].tobytes())
        Vb = np.full(I, 0.4)
        mb = copy.deepcopy(m)
        mb.item_var, mb.meta["item_unc"] = (Vb, np.full(I, 0.1), np.full(I, 0.02)), "b"
        ob_ = E.run_filter(at, mb, decay_read=True)
        a, b, c, d, beta = m.items()
        mm = o0["m"] + beta * at.x
        ref = E.GS._probit_P(a[at.i], b[at.i], c[at.i], d[at.i], mm, o0["v"] + Vb[at.i])
        np.testing.assert_allclose(ob_["P"], ref, rtol=0, atol=1e-12)
        self.assertEqual(ob_["P_point"].tobytes(), o0["P"].tobytes())
        mb.meta["item_unc"] = "ab"
        oa = E.run_filter(at, mb, decay_read=True)
        mid = (c[at.i] + d[at.i]) / 2
        self.assertTrue(np.all(np.abs(oa["P"] - mid) <= np.abs(o0["P"] - mid) + 1e-12))
        self.assertTrue(np.all(np.sign(oa["P"] - mid) == np.sign(o0["P"] - mid)))  # direction kept, not only size

    def test_marginal_item_fit(self):
        """item_unc "marginal" (sparse-item-pooling README Addendum 3): gstate.fit_items_filter with marginal off equals
        today's pooled call bitwise; calibrate refuses "marginal" without item_pool; and with it on, on 300 items x 60
        rows (c 0, d 1, v constant), the fitted marginal predictive's mean over the rows equals the proportion correct
        within .002 (the score equation a consistent fit satisfies), where Addendum 2's after-the-fact widening of the
        point fit is further from it and on the side of .5 (direction, not only size)."""
        import estimator as E
        GS = E.GS
        rng = np.random.default_rng(4)
        I, per = 300, 60
        it = np.repeat(np.arange(I), per)
        n = len(it)
        m, v, x = rng.normal(0, 1, n), np.full(n, 0.5), np.zeros(n)
        bt, at_ = rng.normal(-1.2, 0.8, I), np.exp(rng.normal(0.1, 0.3, I))
        y = (rng.random(n) < E.sigmoid(at_[it] * (m - bt[it]) / np.sqrt(1 + np.pi * at_[it] ** 2 * v / 8))).astype(float)
        c, d, g, wt = np.zeros(I), np.ones(I), np.zeros(I, int), np.ones(n)
        args = (m, v, x, it, y, wt, c, d, g, I, np.ones(I), np.zeros(I), 0.0)
        r0 = GS.fit_items_filter(*args, pool=("eb", 1.0))
        lp = GS.fit_items_filter.last_post
        r1 = GS.fit_items_filter(*args, pool=("eb", 1.0), marginal=False)
        for q, w in zip(r0, r1):
            self.assertEqual(np.asarray(q).tobytes(), np.asarray(w).tobytes())
        with self.assertRaises(AssertionError):
            E.calibrate(None, None, None, 1, item_pool=None, item_unc="marginal")   # no pool: refused

        def widened(a, b, post):
            mu = m - b[it]
            return GS._probit_P(a[it], b[it], c[it], d[it], m, v + np.maximum(
                post["V_b"][it] + mu * mu * post["V_la"][it] - 2 * mu * post["C_bl"][it], 0.0))
        p_ab = widened(r0[0], r0[1], lp)
        var, a_, b_ = None, np.ones(I), np.zeros(I)
        for _ in range(2):                                  # calibrate's two refit passes, covariances carried
            a_, b_, _, _ = GS.fit_items_filter(m, v, x, it, y, wt, c, d, g, I, a_, b_, 0.0, pool=("eb", 1.0),
                                               marginal=True, var0=var)
            lpm = GS.fit_items_filter.last_post
            var = (lpm["V_b"], lpm["V_la"], lpm["C_bl"])
        p_m = widened(a_, b_, lpm)
        ybar = y.mean()
        self.assertGreater(ybar, 0.5)
        self.assertLess(abs(p_m.mean() - ybar), 0.002)
        self.assertGreater(abs(p_ab.mean() - ybar), abs(p_m.mean() - ybar))
        self.assertLess(p_ab.mean(), ybar)                  # widening the point fit moves the mean toward .5

    def test_closed_form_equals_the_filter(self):
        """The claim-time posterior built from the filter's sites (decay chain, g coupling) equals fstep.run_gauss's
        own predictive mean and variance for a probe answer (an item with discrimination ~0) to 1e-8."""
        rng = np.random.default_rng(3)
        K, I = 3, 12
        m = self._model(K, rng.normal(0, 0.3, K), rng.uniform(0.4, 1.0, K), rng.uniform(0.2, 0.8, K),
                        np.r_[rng.uniform(0.7, 1.6, I), 1e-7], np.r_[rng.normal(0, 0.6, I), 0.0],
                        np.r_[np.where(np.arange(I) % 2, 0.2, 0.0), 0.0], np.r_[np.full(I, 0.97), 1.0], beta=0.1)
        l, i, k, y, t = [], [], [], [], []
        for ll in range(3):
            for j in range(25):
                kk = int(rng.integers(0, K))
                l.append(ll), k.append(kk), i.append(kk * 4 + int(rng.integers(0, 4))), y.append(int(rng.random() < 0.6))
                t.append(j * 86400.0 * rng.uniform(0.2, 3.0))
        T = max(t) + 5 * 86400.0
        p, _, _ = self._post(m, self._obs(l, i, k, y, t), T)
        import estimator as E
        for kk in range(K):  # one probe per run: a probe's own update would decay that component's evidence
            ob = self._obs(l + [0, 1, 2], i + [I] * 3, k + [kk] * 3, y + [1] * 3, t + [T] * 3)
            at = E.Att(ob)
            o = E.run_filter(at, m)
            for row in np.flatnonzero(at.i == I):
                self.assertAlmostEqual(o["m"][row], p["m"][at.l[row], kk], delta=1e-8)
                self.assertAlmostEqual(o["v"][row], p["v"][at.l[row], kk], delta=1e-8)

    @staticmethod
    def _random_case(composite):
        rng = np.random.default_rng(11)
        K, I = 4, 16
        a = np.r_[rng.uniform(0.7, 1.6, I), 1e-7]
        b = np.r_[rng.normal(0, 0.6, I), 0.0]
        c = np.r_[np.where(np.arange(I) % 2, 0.2, 0.0), 0.0]
        d = np.r_[np.full(I, 0.97), 1.0]
        m = StateEstimator._model(K, rng.normal(0, 0.3, K), rng.uniform(0.4, 1.0, K), rng.uniform(0.2, 0.8, K), a, b, c, d,
                                  beta=0.1)
        rows = []
        for ll in range(4):
            tt = 0.0
            for _ in range(30):
                tt += 86400.0 * rng.uniform(0.1, 4.0)
                if composite and rng.random() < 0.3:
                    S = sorted(rng.choice(K, size=2, replace=False).tolist()) + [-1]
                else:
                    S = [int(rng.integers(0, K)), -1, -1]
                rows.append((ll, S[0] * 4 + int(rng.integers(0, 4)), S, int(rng.random() < 0.6), tt))
        import estimator as E
        l, i, S, y, t = (np.array([r[j] for r in rows]) for j in range(5))
        n = len(l)
        return m, E.Obs(l, i, S[:, 0], y.astype(float), t.astype(float), np.zeros(n, bool), np.zeros(n, np.int8), S)

    def test_own_filter_equals_fstep(self):
        """With decay-at-read off, estimator.run_filter is fstep.run_gauss (filter-recheck, imported): predictive P, m
        and v per attempt to 1e-9, on single- and multi-component (composite) attempts, both steps."""
        import estimator as E
        if not hasattr(E.F, "run_gauss"):
            self.skipTest("the first build's filter engine (fstep.run_gauss) is not in this repository")
        for comp in (False, True):
            m, ob = self._random_case(comp)
            at = E.Att(ob)
            for adf in (True, False):
                o = E.run_filter(at, m, adf=adf, decay_read=False)
                ref = E.F.run_gauss(at, m.prior, m.items(), m.K, adf=adf, decay=True)
                for f in ("P", "m", "v"):
                    np.testing.assert_allclose(o[f], ref[f], rtol=0, atol=1e-9, err_msg=f"{f} composite={comp} adf={adf}")

    def test_decay_before_read(self):
        """With decay_read, the predictive for an answer and the claim-time posterior read every component's evidence
        decayed to that time: a probe answer's predictive equals the closed form from the sites decayed to T, for T 40
        days on (within a day and at a day boundary) and on the day of the learner's last answer (a second and some
        hours after it); and a long gap widens the posterior (the decay's direction), where the lazy filter leaves it
        unchanged."""
        import estimator as E
        m, ob = self._random_case(True)
        T = ob.t.max() + 40 * 86400.0
        at = E.Att(ob)
        o = E.run_filter(at, m, decay_read=True)
        L = np.arange(4)
        last = np.array([ob.t[ob.l == x].max() for x in L])
        night = (np.floor(last / 86400.0) + 1) * 86400.0
        times = {"a second after": last + 1.0, "later that day": last + 0.6 * (night - last),
                 "day boundary": np.full(4, np.floor(T / 86400.0) * 86400.0), "within a day": np.full(4, T)}
        for nm, TT in times.items():
            Q, Sv, _ = E.sites_at(o, L, TT, m.K)
            p = E.posterior(m.prior, Q, Sv)
            for kk in range(m.K):
                ob2 = E.Obs(np.r_[ob.l, L], np.r_[ob.i, [16] * 4], np.r_[ob.k, [kk] * 4], np.r_[ob.y, [1] * 4],
                            np.r_[ob.t, TT], np.zeros(len(ob.l) + 4, bool), np.zeros(len(ob.l) + 4, np.int8),
                            np.r_[ob.S, np.tile([kk, -1, -1], (4, 1))])
                at2 = E.Att(ob2)
                o2 = E.run_filter(at2, m, decay_read=True)
                rows = np.flatnonzero(at2.i == 16)
                self.assertEqual(len(rows), 4)
                for row in rows:
                    for f in ("m", "v"):
                        self.assertAlmostEqual(o2[f][row], p[f][at2.l[row], kk], delta=1e-8, msg=f"{nm}, {f}")
        # p is now the posterior at T ("within a day", 40 days on), the last of `times`
        ol = E.run_filter(at, m, decay_read=False)
        Ql, Svl, _ = E.sites_at(ol, np.arange(at.nl), np.full(at.nl, T), m.K, read="filter")
        pl = E.posterior(m.prior, Ql, Svl)
        seen = Ql > 0
        self.assertTrue(np.all(p["v"][seen] > pl["v"][seen]))

    def test_many_answers_concentrate_on_truth(self):
        """400 answers on known 1PL items from s = 0.7: the posterior mean is within 3 posterior SDs of 0.7 and its
        SD is below 0.15."""
        rng = np.random.default_rng(5)
        I = 50
        b = rng.normal(0, 1, I)
        m = self._model(1, [0.0], [0.7], [0.5], np.ones(I), b, np.zeros(I), np.ones(I))
        it = rng.integers(0, I, 400)
        import estimator as E
        y = (rng.random(400) < E.sigmoid(0.7 - b[it])).astype(int)
        p, _, _ = self._post(m, self._obs(np.zeros(400, int), it, np.zeros(400, int), y, np.arange(400) * 10.0), 1e4)
        sd = np.sqrt(p["v"][0, 0])
        self.assertLess(sd, 0.15)
        self.assertLess(abs(p["m"][0, 0] - 0.7), 3 * sd)

    def test_support_decomposition_is_ordered(self):
        """Fixed sites (Amendment A3): with non-negative sites, V <= Vd <= V0 and V <= Vl <= V0, so every share is
        non-negative; the shares in each order add to one minus the prior's share."""
        import estimator as E
        rng = np.random.default_rng(7)
        K = 5
        pr = E.GS.Prior("dense", rng.normal(0, 0.3, K), rng.uniform(0.2, 0.9, K), W=rng.uniform(0.3, 1, (K, 1)))
        Q = rng.uniform(0, 4, (20, K)) * (rng.random((20, K)) < 0.7)
        Sv = Q * rng.normal(0, 1, (20, K))
        k = rng.integers(0, K, 20)
        sp = E.support(pr, Q, Sv, k, np.zeros(20))
        V0, Vd, Vl, V = (sp[x][1] for x in ("V0", "Vd", "Vl", "V"))
        self.assertTrue(np.all(V <= Vd + 1e-12) and np.all(Vd <= V0 + 1e-12))
        self.assertTrue(np.all(V <= Vl + 1e-12) and np.all(Vl <= V0 + 1e-12))
        for nm in ("direct_first_direct", "direct_first_links", "links_first_links", "links_first_direct"):
            self.assertTrue(np.all(sp["shares"][nm] >= -1e-12), nm)
        np.testing.assert_allclose(sp["shares"]["direct_first_direct"] + sp["shares"]["direct_first_links"],
                                   1 - V / V0, atol=1e-12)

    def test_compensatory_keeps_the_covariance_through_g(self):
        """w's: the variance from compensatory() equals w' Sigma w with Sigma the joint posterior covariance
        (load load' var(g) + diag(resid)), and exceeds the independent-components sum when loadings share a sign."""
        import estimator as E
        rng = np.random.default_rng(9)
        K = 4
        pr = E.GS.Prior("dense", np.zeros(K), np.full(K, 0.4), W=np.full((K, 1), 0.8))
        Q = rng.uniform(0.5, 3, (6, K))
        post = E.posterior(pr, Q, Q * 0.3)
        w = np.array([0.4, 0.3, 0.2, 0.1])
        comps = np.arange(K)
        _, var = E.compensatory(post, np.zeros((6, K)), w, comps)
        for r in range(6):
            Sig = np.outer(post["load"][r], post["load"][r]) * post["vg"][r] + np.diag(post["resid"][r])
            np.testing.assert_allclose(var[r], w @ Sig @ w, rtol=1e-12)
            np.testing.assert_allclose(np.diag(Sig), post["v"][r], rtol=1e-12)
            self.assertGreater(var[r], (w ** 2 * post["v"][r]).sum())

    def test_reference_logit_claims_match_draws(self):
        """P(s^ > c) and the posterior mean of s^ (an exact monotone transform of the Gaussian on s) agree with
        Monte Carlo draws."""
        import estimator as E
        m = self._model(2, [0, 0], [0.5, 0.5], [0.5, 0.5], [1, 1], [0, 0], [0, 0], [1, 1])
        m.a_ref, m.b_ref, m.c_cr, m.d_cr = np.array([0.9, 1.2]), np.array([0.1, -0.3]), 0.02, 0.97
        mean, var, k = np.array([0.4, -0.2]), np.array([0.3, 0.8]), np.array([0, 1])
        sm = E.gauss_summary(m, mean, var, k, 0.5)
        rng = np.random.default_rng(1)
        for j in range(2):
            dr = E.to_ref(m, mean[j] + np.sqrt(var[j]) * rng.standard_normal(400000), k[j])
            self.assertAlmostEqual(sm["P"][j], (dr > 0.5).mean(), delta=0.005)
            self.assertAlmostEqual(sm["mean"][j], dr.mean(), delta=0.01)
            self.assertAlmostEqual(sm["lo80"][j], np.percentile(dr, 10), delta=0.02)

    def test_estimator_reads_no_world_field(self):
        """The estimator's input is the answer log: estimator.py imports no simulator module and names no true-state
        field (design note §1)."""
        import re
        src = code_tokens((HERE / "estimator.py").read_text())
        self.assertFalse(re.search(r"\bimport\s+world\b|\bfrom\s+world\b|\bpatterns\b", src))
        for f in ("theta", "delta_item", "item_a", "idio", "stab", "fam", "lure", "limit", "tau", "k_tilde"):
            self.assertFalse(re.search(rf"\.{f}\b", src), f)


class CouplingClosedForm(unittest.TestCase):
    """C2 for `coupling` (mechanisms.yaml; V1 rung lift): the code computes the specified form exactly.
    M = c (Omega Omega^T + M0) / rho with a zero diagonal, so M is symmetric, non-negative and rho(M) = C_COUPLING;
    L = k_tilde + M theta; intrinsic growth R_INTRINSIC theta (1 - theta/L) is zero only at the rest point
    theta* = (I - M)^-1 k_tilde, solved here on a single learner. Spec only: no world behaviour is changed."""

    @classmethod
    def setUpClass(cls):
        cls.w = W.build(0)

    def test_M_structure_and_spectral_radius(self):
        M = self.w.M
        self.assertTrue(np.all(np.diag(M) == 0))
        np.testing.assert_allclose(M, M.T, rtol=0, atol=1e-15)
        self.assertTrue(np.all(M >= 0))
        self.assertAlmostEqual(max(abs(np.linalg.eigvals(M))), W.C_COUPLING, places=10)

    def test_M_is_scaled_omega_omega_t_plus_m0(self):
        """Off the diagonal M is proportional to Omega Omega^T + M0: two maths components share Omega 1, so their entry
        over the entry of a maths and a verbal component (no shared domain, both outside the cross-domain loadings) is
        (1 + M0) / M0."""
        M, P = self.w.M, W.PER_DOMAIN
        a, b = W.comp(W.MATHS, 4), W.comp(W.MATHS, 5)
        v = W.comp(W.VERBAL, 4)
        self.assertAlmostEqual(M[a, b] / M[a, v], (1 + W.M0) / W.M0, places=9)

    def test_limit_is_k_tilde_plus_M_theta(self):
        w = copy.deepcopy(self.w)
        rng = np.random.default_rng(7)
        w.theta = rng.uniform(0.1, 2.0, size=w.theta.shape)
        if W.ABL_GROWTH_COUP:
            self.skipTest("growth coupling ablated")
        np.testing.assert_allclose(w.limit(), w.k_tilde + w.theta @ w.M.T, rtol=1e-12, atol=0)

    def test_rest_point_single_learner(self):
        """theta* = (I - M)^-1 k_tilde for learner 0 is a fixed point of L, so (1 - theta/L) and the intrinsic increment
        vanish there, and below it (theta = .5 theta*) the factor is positive on every component."""
        if W.ABL_GROWTH_COUP:
            self.skipTest("growth coupling ablated")
        w = copy.deepcopy(self.w)
        K = w.M.shape[0]
        star = np.linalg.solve(np.eye(K) - w.M, w.k_tilde[0])
        w.theta[0] = star
        L = w.limit()[0]
        np.testing.assert_allclose(L, star, rtol=1e-10, atol=0)
        np.testing.assert_allclose(W.R_INTRINSIC * star * np.maximum(0, 1 - star / L), 0, atol=1e-10)
        w.theta[0] = 0.5 * star
        self.assertTrue(np.all(1 - w.theta[0] / w.limit()[0] > 0))

    def test_anchor_strength_reads_M(self):
        """With an organiser (every anchor fully active), anchor strength for lesson components ks is
        (theta M_ks^T) / (L M_ks^T), learner by learner."""
        if W.ABL_ANCHOR:
            self.skipTest("anchor ablated")
        w = copy.deepcopy(self.w)
        w.theta = np.random.default_rng(3).uniform(0.1, 2.0, size=w.theta.shape)
        ks = np.array([W.comp(W.MATHS, 2), W.comp(W.SCIENCE, 1)])
        L = w.limit()
        Mk = w.M[ks]
        np.testing.assert_allclose(W.anchor_strength(w, ks, L, organiser=True), (w.theta @ Mk.T) / (L @ Mk.T),
                                   rtol=1e-12, atol=0)

    def test_gain_headroom_factor_in_lessons(self):
        """Lesson gains carry prep = L / mean L and the headroom factor max(0, 1 - theta/L) (the specified form). The
        module-level lessons() is wrapped later in world.py, so the first definition is read from the file."""
        txt = (HERE / "world.py").read_text()
        i = txt.index("\ndef lessons(")
        src = code_tokens(txt[i:txt.index("\ndef ", i + 1)])
        self.assertIn("prep = L [ : , ks ] / L [ : , ks ] . mean ( 0 )", src)
        self.assertIn("np . maximum ( 0 , 1 - w . theta [ : , ks ] / L [ : , ks ] )", src)

    def test_school_day_intrinsic_line_is_the_specified_form(self):
        """The one intrinsic-growth line in school_day is R_INTRINSIC theta max(0, 1 - theta/L) with L = w.limit()."""
        src = code_tokens(inspect.getsource(W.school_day))
        self.assertIn("L = w . limit ( )", src)
        self.assertIn("w . theta += R_INTRINSIC * w . theta * np . maximum ( 0 , 1 - w . theta / L )", src)


class HelpSeekingClosedForm(unittest.TestCase):
    """C2 for `help-seeking-gaming` (mechanisms.yaml; V1 rung lift). judged is computed exactly:
    logit(judged) = m logit(p) + .5 (1 - m), m = .3 + .7 sigmoid(2 prior_z). The ask probability
    min(1, HELP_PROP exp(GOAL_SCALE (HELP_MAP MAP - HELP_PAV PAV)) sigmoid(3 (.5 + ASK_DT - judged))) with judged < .6 + ASK_DT (D0064), and the
    gaming-onset logit GAME_BASE + disp + GOAL_SCALE (-GAME_VALUE v + GAME_FRUST frust - GAME_PRIOR prior_z +
    GAME_HARD (1 - p0)), are checked by a code-token match of their lines (both sit inside attempt's draws).
    GOAL_SCALE_HSG is row 222's rival scale, 1 by default. Spec only: no world behaviour is changed."""

    @classmethod
    def setUpClass(cls):
        cls.w = W.build(0)

    def test_judged_closed_form(self):
        w, idx = self.w, np.arange(W.N_LEARNERS)
        p = np.linspace(0.02, 0.98, W.N_LEARNERS)
        for d in (W.MATHS, W.VERBAL):
            z = W.prior_z(w, idx, d)
            m = 0.3 + 0.7 / (1 + np.exp(-2 * z))
            want = 1 / (1 + np.exp(-(m * np.log(p / (1 - p)) + 0.5 * (1 - m))))
            np.testing.assert_allclose(W.judged(w, idx, d, p), want, rtol=1e-12, atol=0)
        # the fixed point: a learner whose p has logit .5 judges it exactly, whatever m
        p5 = np.full(W.N_LEARNERS, 1 / (1 + np.exp(-0.5)))
        np.testing.assert_allclose(W.judged(w, idx, W.MATHS, p5), p5, rtol=1e-12, atol=0)

    def test_ask_and_onset_lines(self):
        src = " ".join(code_tokens((HERE / "world.py").read_text()).split())  # line breaks inside brackets dropped
        self.assertIn("prop = HELP_PROP * np . exp ( GOAL_SCALE * GOAL_SCALE_HSG * ( HELP_MAP * g0 [ : , MAP ] - HELP_PAV * "
                      "g0 [ : , PAV ] ) )", src)
        self.assertIn("ask = self_help & ( w . rng . random ( n ) < np . minimum ( 1 , prop / ( 1 + np . exp ( - 3 * ( 0.5 + ASK_DT "
                      "- ph ) ) ) ) ) & ( ph < 0.6 + ASK_DT )", src)
        self.assertIn("start = w . rng . random ( n ) < 1 / ( 1 + np . exp ( - ( GAME_BASE + w . game_disp [ idx ] + GOAL_SCALE * "
                      "GOAL_SCALE_HSG * ( - GAME_VALUE * value_units ( w , idx , d ) + GAME_FRUST * frust - GAME_PRIOR * "
                      "prior_z ( w , idx , d ) + GAME_HARD * ( 1 - p0 ) ) ) ) )", src)
        self.assertIn("frust = 1 - w . yesterday_acc [ idx , d ]", src)
        self.assertEqual(W.GOAL_SCALE_HSG, 1.0)


class ParentalHelpClosedForm(unittest.TestCase):
    """C2 for `parental-help` (mechanisms.yaml; V1 rung lift): a parent helps with p sigmoid(.5 h) and, if
    helping, is intrusive with p sigmoid(-.8 z(starting level)), fixed at entry; help comes only on optional slots (after
    the assigned ones) with p PARENT_HELP, as ANSWER_AI if intrusive and HINT_AI if supportive. The draws are checked
    against their expectations on the built world (4 SE), and the lines by a code-token match."""

    def test_assignment_matches_expectation(self):
        w = W.build(0)
        n = W.N_LEARNERS
        ph = 1 / (1 + np.exp(-0.5 * w.h))
        helps = w.parent > 0
        self.assertLess(abs(helps.mean() - ph.mean()), 4 * np.sqrt((ph * (1 - ph)).sum()) / n)
        lvl = w.k_tilde.mean(1)
        pi = 1 / (1 + np.exp(0.8 * (lvl - lvl.mean()) / lvl.std()))
        intr = w.parent[helps] == 2
        q = pi[helps]
        self.assertLess(abs(intr.mean() - q.mean()), 4 * np.sqrt((q * (1 - q)).sum()) / helps.sum())
        # direction: intrusive help falls with the starting level
        lo = lvl[helps] < np.median(lvl)
        self.assertGreater(intr[lo].mean(), intr[~lo].mean())

    def test_assignment_and_homework_lines(self):
        src = code_tokens((HERE / "world.py").read_text())
        self.assertIn("helps = rng . random ( n ) < 1 / ( 1 + np . exp ( - 0.5 * h ) )", src)
        self.assertIn("intrusive = rng . random ( n ) < 1 / ( 1 + np . exp ( 0.8 * ( lvl - lvl . mean ( ) ) / lvl . std ( ) ) )", src)
        self.assertIn("lvl = k_tilde . mean ( 1 )", src)
        self.assertIn("homework = ( slot >= own [ idx ] ) & ( w . parent [ idx ] > 0 ) & ( w . rng . random ( len ( idx ) ) < "
                      "PARENT_HELP )", src)
        self.assertIn("sup = np . where ( homework , np . where ( w . parent [ idx ] == 2 , ANSWER_AI , HINT_AI ) , - 1 )", src)


class TransferSpanClosedForm(unittest.TestCase):
    """C2 for `transfer-span` (mechanisms.yaml; V1 rung lift): case_lesson widens the span by add (1 - s) with add
    SPAN_CASE (tell), 2 SPAN_CASE (separate), SPAN_CMP (compare), SPAN_INV (invent), and gives every kind the same
    knowledge gain; the notice gate is sigmoid(NOTICE_K (span - distance) + NOTICE_0) in attempt and test_score, and a
    success at distance d > 0 adds SPAN_G d (1 - s). Spec only: no world behaviour is changed."""

    @classmethod
    def setUpClass(cls):
        cls.w = W.build(0)

    def test_case_lesson_increments_and_equal_gain(self):
        k, idx = W.comp(W.MATHS, 3), np.arange(0, W.N_LEARNERS, 7)
        adds = {"tell": W.SPAN_CASE, "separate": 2 * W.SPAN_CASE, "compare": W.SPAN_CMP, "invent": W.SPAN_INV}
        thetas = {}
        for kind, add in adds.items():
            w = copy.deepcopy(self.w)
            w.span[idx, k] = np.linspace(0.1, 0.9, len(idx))
            s0 = w.span.copy()
            W.case_lesson(w, idx, k, kind)
            np.testing.assert_allclose(w.span[idx, k], s0[idx, k] + add * (1 - s0[idx, k]), rtol=1e-12, atol=0)
            others = np.ones(w.span.shape, bool)
            others[idx, k] = False
            self.assertTrue(np.array_equal(w.span[others], s0[others]), kind)
            thetas[kind] = w.theta.copy()
        for kind in adds:
            self.assertTrue(np.array_equal(thetas[kind], thetas["tell"]), kind)

    def test_notice_gate_and_span_growth_lines(self):
        src = code_tokens((HERE / "world.py").read_text())
        self.assertIn("1 / ( 1 + np . exp ( - ( NOTICE_K * ( w . span [ idx , k_c ] - w . item_dist [ item ] ) + NOTICE_0 ) ) )",
                      src)
        self.assertIn("/ ( 1 + np . exp ( - ( NOTICE_K * ( span - dist ) + NOTICE_0 ) ) )", src)
        self.assertIn("+= SPAN_G * w . item_dist [ item [ is_short ] ] [ far ] * ( 1 - w . span [ i [ far ] , k [ far ] ] )",
                      src)



class PopulationSettingsRefused(unittest.TestCase):
    """Fix-queue row 252 (after row 232): an engine or readout that does not apply a design's population settings
    (analysis subset, above/below knowledge factor) refuses them rather than reading the whole class silently."""

    @classmethod
    def setUpClass(cls):
        for d in ("evaluator", "lab"):
            if str(HERE / d) not in sys.path:
                sys.path.insert(0, str(HERE / d))
        import compile as C
        import evaluate as E
        import clone_lab as CL
        cls.C, cls.E, cls.CL = C, E, CL
        cls.levers = C.load_levers()
        cls.plans = {f.stem: C.compile_design(C.load_spec(f), cls.levers)
                     for f in sorted((HERE / "evaluator" / "designs").glob("*.yaml"))}

    def test_fact_designs_carry_none_and_log_the_gap(self):
        facts = {k: p for k, p in self.plans.items() if p["engine"] == "facts"}
        self.assertTrue(facts)
        for k, p in facts.items():
            self.assertEqual(self.E.unapplied_population_settings(p), {}, k)
        holes = {h["id"] for h in self.plans["d-catalogue-adult-italian"]["holes"]}
        self.assertIn("population-settings-not-read-by-fact-engine", holes)  # d asks for novices (bottom third)
        for k, p in self.plans.items():
            if p["engine"] == "component":
                self.assertNotIn("population-settings-not-read-by-fact-engine", {h["id"] for h in p["holes"]}, k)

    def test_run_facts_refuses_before_building(self):
        p = copy.deepcopy(self.plans["d-catalogue-adult-italian"])
        for setting in ({"subset": "bottom_third"}, {"above_factor": 0.6}, {"below_factor": 1.5}):
            q = copy.deepcopy(p)
            q["population_settings"] = {**q["population_settings"], **setting}
            with self.assertRaises(self.E.PopulationSettingNotApplied):
                self.E.run_facts(q, "base", 0, self.levers)
        lv = copy.deepcopy(self.levers)
        lv["worlds"]["base"] = {**lv["worlds"]["base"], "population": {"above_factor": 0.8}}
        with self.assertRaises(self.E.PopulationSettingNotApplied):
            self.E.run_facts(p, "base", 0, lv)

    def test_readout_design_refuses_a_subset_and_the_factors(self):
        src = inspect.getsource(self.CL.readout_design)
        self.assertIn('refuse_population_settings({params["design"]: plan}, "readout_design")', src)
        self.assertLess(src.index("refuse_population_settings"), src.index("W.build("))
        base = self.plans["a-spaced-retrieval"]
        self.CL.refuse_population_settings({"a": base}, "readout_design")  # the whole class at grade passes
        for setting in ({"subset": "bottom_third"}, {"subset": "middle_half"}, {"above_factor": 0.6}, {"below_factor": 1.5}):
            q = copy.deepcopy(base)
            q["population_settings"] = {**q["population_settings"], **setting}
            with self.assertRaises(self.CL.PopulationSettingNotApplied):
                self.CL.refuse_population_settings({"a": q}, "readout_design")


# known-state (issue #28): closed-form cases of known() and respond(), and the mutants each must catch.
KR_SAVED = ("N_LEARNERS", "KN_K", "AUTOMATED", "ROLE_AUTO_KNOW", "USE_KNOWN", "SLIP", "logistic_resp")
KR_MUTANTS = {
    "no-slip": ("    return kn * (1 - SLIP) + (1 - kn) * q", "    return kn + (1 - kn) * q"),
    "slope-sign": ("USE_KNOWN / (1 + np.exp(-KN_K * (frac - auto_at(ROLE_AUTO_KNOW))))",
                   "USE_KNOWN / (1 + np.exp(KN_K * (frac - auto_at(ROLE_AUTO_KNOW))))"),
    "no-role": ("USE_KNOWN / (1 + np.exp(-KN_K * (frac - auto_at(ROLE_AUTO_KNOW))))",
                "USE_KNOWN / (1 + np.exp(-KN_K * (frac - AUTOMATED)))"),
    "kind-swapped": ("""    q = respond(logistic_resp(eta), known(w.theta[idx, k] / L[idx, k]))
    mc, opt = (w.item_mc[item], {}) if inst is None else (inst.mc, dict(options=inst.options, keyed=inst.keyed))
    if RESP_RECOG_KIND:""", """    q = respond(known(w.theta[idx, k] / L[idx, k]), logistic_resp(eta))
    mc, opt = (w.item_mc[item], {}) if inst is None else (inst.mc, dict(options=inst.options, keyed=inst.keyed))
    if RESP_RECOG_KIND:"""),
}


def kr_known(frac, kn_k, automated, role, use_known):
    """known() as the equation states it: USE_KNOWN sigmoid(KN_K (frac - min(AUTOMATED ROLE_AUTO_KNOW, .95)))."""
    return use_known / (1 + np.exp(-kn_k * (frac - min(automated * role, 0.95))))


def kr_check_known(M):
    """known() equals the equation on a grid of planted constants, and the hand-derived anchors hold."""
    frac = np.linspace(0.0, 1.2, 25)
    for kn_k, automated, role, use_known in ((12.0, 0.75, 1.0, 1), (6.0, 0.5, 1.0, 1), (24.0, 0.9, 1.0, 1),
                                             (12.0, 0.75, 0.5, 1), (12.0, 0.75, 1.4, 1), (12.0, 0.75, 1.0, 0)):
        M.KN_K, M.AUTOMATED, M.ROLE_AUTO_KNOW, M.USE_KNOWN = kn_k, automated, role, use_known
        np.testing.assert_allclose(M.known(frac), kr_known(frac, kn_k, automated, role, use_known), rtol=1e-13, atol=0)
    M.KN_K, M.USE_KNOWN = 12.0, 1
    for automated, role, t in ((0.75, 1.0, 0.75), (0.75, 0.5, 0.375), (0.75, 1.4, 0.95)):  # the threshold, capped at .95
        M.AUTOMATED, M.ROLE_AUTO_KNOW = automated, role
        assert abs(M.known(t) - 0.5) < 1e-15, (automated, role)  # half way at the threshold
        x = np.array([0.05, 0.1, 0.2])
        np.testing.assert_allclose(M.known(t + x) + M.known(t - x), 1.0, rtol=0, atol=1e-15)  # symmetric about it
        assert np.all(np.diff(M.known(frac)) > 0)  # rises with the share of the limit
    M.AUTOMATED, M.ROLE_AUTO_KNOW = 0.75, 1.0
    assert abs(M.known(1.0) - 0.9525741268224334) < 1e-15, M.known(1.0)  # 1 / (1 + e^-3), by hand
    assert abs(M.known(0.0) - 1 / (1 + np.exp(9.0))) < 1e-15
    M.USE_KNOWN = 0
    assert np.all(M.known(frac) == 0)


def kr_check_respond(M):
    """respond(q, kn) = kn (1 - SLIP) + (1 - kn) q: q at kn 0, 1 - SLIP at kn 1, affine in kn between; the cap at full
    knowledge, 1 - known(1) SLIP, by hand."""
    q = np.linspace(0.0, 1.0, 11)
    for slip in (0.05, 0.01, 0.15):
        M.SLIP = slip
        np.testing.assert_array_equal(M.respond(q, 0.0), q)
        np.testing.assert_allclose(M.respond(q, 1.0), 1 - slip, rtol=0, atol=1e-15)
        for kn in (0.25, 0.5, 0.9):
            np.testing.assert_allclose(M.respond(q, kn), kn * (1 - slip) + (1 - kn) * q, rtol=1e-14, atol=0)
            np.testing.assert_allclose(M.respond(q, kn), (1 - kn) * M.respond(q, 0.0) + kn * M.respond(q, 1.0),
                                       rtol=0, atol=1e-15)
    M.SLIP = 0.1
    assert abs(M.respond(0.6, 0.3) - 0.69) < 1e-15  # .3 x .9 + .7 x .6
    M.SLIP, M.KN_K, M.AUTOMATED, M.ROLE_AUTO_KNOW, M.USE_KNOWN = 0.05, 12.0, 0.75, 1.0, 1
    assert abs(M.respond(1.0, M.known(1.0)) - 0.9523712936588783) < 1e-15  # 1 - .05 / (1 + e^-3)


def kr_check_sites(M, n=60):
    """answer_kind and answer_short (constructed response, non-trap items) give p = respond(q, known(theta / limit))
    at planted q and planted shares of the limit, through the code's own path: logistic_resp is replaced by the planted
    q, so the check reads how the call site wires the two functions, not the response's logit."""
    import response as R
    M.N_LEARNERS = n
    w = M.build(0)
    k = M.comp(M.MATHS, 0)
    its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
    item = int(its[~w.item_trap[its]][0])
    w.theta[:, k] = np.linspace(0.3, 1.0, n) * w.limit()[:, k]
    frac = w.theta[:, k] / w.limit()[:, k]
    q = np.linspace(0.05, 0.95, n)
    M.logistic_resp = lambda eta: q.copy()
    kappa = kr_known(frac, M.KN_K, M.AUTOMATED, M.ROLE_AUTO_KNOW, M.USE_KNOWN)
    want = kappa * (1 - M.SLIP) + (1 - kappa) * q
    idx = np.arange(n)
    np.testing.assert_allclose(M.answer_kind(w, idx, M.MATHS, item, R.CR)[1], want, rtol=1e-12, atol=0)
    got, orig = [], M.judged
    M.judged = lambda w_, i_, d_, p: got.append(np.array(p)) or orig(w_, i_, d_, p)
    try:
        M.answer_short(w, idx, M.MATHS, item, R.CR)
    finally:
        M.judged = orig
    np.testing.assert_allclose(got[-1], want, rtol=1e-12, atol=0)


class KnownRespondClosedForm(unittest.TestCase):
    """C2 evidence for `known-state` (mechanisms.yaml; issue #28): known(frac) = USE_KNOWN sigmoid(KN_K (frac -
    min(AUTOMATED ROLE_AUTO_KNOW, .95))) and respond(q, kn) = kn (1 - SLIP) + (1 - kn) q are computed exactly at planted
    constants, with hand-derived anchors (half way at the threshold, symmetry about it, known(1) = 1 / (1 + e^-3) and the
    constructed-response cap 1 - known(1) SLIP = .95237 at the defaults). answer_kind and answer_short are checked end
    to end at planted q and shares of the limit; the attempt and test_score lines, which sit inside their draws, by a
    code-token match. Each check also runs on mutants of world.py (slip dropped, slope sign flipped, ROLE_AUTO_KNOW
    ignored, answer_kind's arguments swapped) and must fail on the one it targets. No world behaviour is changed."""

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in KR_SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def test_defaults(self):
        self.assertEqual((W.SLIP, W.KN_K, W.AUTOMATED, W.ROLE_AUTO_KNOW, W.USE_KNOWN), (0.05, 12.0, 0.75, 1.0, 1))

    def test_known_closed_form(self):
        kr_check_known(W)

    def test_respond_closed_form(self):
        kr_check_respond(W)

    def test_call_sites_end_to_end(self):
        kr_check_sites(W)

    def test_attempt_and_test_lines(self):
        src = " ".join(code_tokens((HERE / "world.py").read_text()).split())
        self.assertIn("kn = np . where ( is_short , known ( w . theta [ idx , k_c ] / L [ idx , k_c ] ) , 0.0 )", src)
        self.assertIn("q = notice * respond ( logistic_resp ( eta ) , kn )", src)
        self.assertIn("q = respond ( logistic_resp ( eta ) , known ( th / Lk ) ) / ( 1 + np . exp ( - ( NOTICE_K * ( span - "
                      "dist ) + NOTICE_0 ) ) )", src)
        self.assertEqual(src.count("respond ( logistic_resp ( eta ) , known ( w . theta [ idx , k ] / L [ idx , k ] ) )"), 2)

    def test_mutants_caught(self):
        for name, check in (("no-slip", kr_check_respond), ("slope-sign", kr_check_known), ("no-role", kr_check_known),
                            ("kind-swapped", kr_check_sites)):
            M = source_variant("world", (KR_MUTANTS[name],), "krmut")
            with self.assertRaises(AssertionError, msg=name):
                check(M)
        for check in (kr_check_known, kr_check_respond, kr_check_sites):  # an unmutated copy passes all three
            check(source_variant("world", (), "krbase"))


SP_SAVED = ("SPACE_RULE", "SP_G2", "SP_FAIL", "HALF_MAX", "M1F", "M1S")
SP_MUTANTS = {
    "success-reads-R": ("np.where(ok, 1 + SP_G2 * sat * (1 - R), fail)", "np.where(ok, 1 + SP_G2 * sat * R, fail)"),
    "no-fail-shrink": ("            else:\n                fail = SP_FAIL\n", "            else:\n                fail = 1.0\n"),
    "same-day-counts": ("new = (last >= 0) & (gap >= 1)", "new = (last >= 0) & (gap >= 0)"),
}


def sp_case(M, h, gap, ok, cal=400):
    """space() on one planted component per learner: half-life h, last practised gap days before cal, outcome ok.
    A learner never practised (gap None) has last_prac -1. Returns the half-lives after the call."""
    n = len(h)
    w = M.World.__new__(M.World)
    w.half = np.full((n, 2), 999.0)
    w.last_prac = np.full((n, 2), -1, np.int64)
    w.half[:, 0] = h
    w.last_prac[:, 0] = [-1 if g is None else cal - g for g in gap]
    i, k = np.arange(n), np.zeros(n, int)
    M.space(w, i, k, cal, np.asarray(ok, bool))
    assert np.all(w.half[:, 1] == 999.0)  # the other component is untouched
    return w.half[:, 0]


def sp_check(M, anchors=True):
    """space() equals the specified form at planted h and gap (out/audit/c1-drafts-2026-11-24/spacing.md section 1):
    success h (1 + SP_G2 gap/(gap + h)) capped at HALF_MAX, failure SP_FAIL h, no change within a day or before a first
    practice; with S1-S3's in-world values by hand."""
    h = np.array([50.0, 200.0, 50.0, 40.0, 200.0, 5.0, 120.0, 1900.0])
    gap = [20, 20, 20, 10, 50, 1, 60, 400]
    ok = [True, True, False, True, True, True, False, True]
    g = np.array(gap, float)
    want = np.where(ok, np.minimum(M.HALF_MAX, h * (1 + M.SP_G2 * g / (g + h))), M.SP_FAIL * h)
    np.testing.assert_allclose(sp_case(M, h, gap, ok), want, rtol=1e-13, atol=0)
    R = 1 / (1 + g / h)  # the same success multiplier written as 1 + SP_G2 (1 - R), R the retrievability at review
    np.testing.assert_allclose(np.where(ok, 1 + M.SP_G2 * (1 - R), M.SP_FAIL), np.where(ok, 1 + M.SP_G2 * g / (g + h),
                                                                                         M.SP_FAIL), rtol=1e-14, atol=0)
    if anchors:  # at the coded SP_G2 2 and SP_FAIL .85
        got = sp_case(M, h[:5], gap[:5], ok[:5]) / h[:5]
        np.testing.assert_allclose(got, [11 / 7, 13 / 11, 0.85, 1.4, 1.4], rtol=1e-14, atol=0)  # S1, S2, S1's equal-R pair
    assert sp_case(M, np.array([1900.0]), [400], [True])[0] == M.HALF_MAX  # 1900 x 1.348 capped
    same = sp_case(M, np.array([50.0, 50.0, 80.0, 80.0]), [0, 0, None, None], [True, False, True, False])
    np.testing.assert_array_equal(same, [50.0, 50.0, 80.0, 80.0])  # within a day, or never practised: no change


class SpacingClosedForm(unittest.TestCase):
    """C2 evidence for `spacing` (mechanisms.yaml; open-issues "Help a mechanism climb a rung"): space() computes the
    specified form exactly at planted half-lives and gaps. A new day's first retrieval multiplies the half-life by
    1 + SP_G2 gap/(gap + h) = 1 + SP_G2 (1 - R), R = 1/(1 + gap/h), on success (capped at HALF_MAX) and by SP_FAIL on
    failure; a repetition the same day, or a first-ever practice, changes nothing. Hand anchors are the specification's
    in-world values: 11/7 at h 50, gap 20; 13/11 at h 200, gap 20; .85 after a failure; 1.4 at R .8 whatever the gap.
    The call sites in attempt read the outcome before last_prac is set (code-token match). Each check also runs on
    mutants of world.py and must fail. No world behaviour is changed."""

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in SP_SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def test_defaults(self):
        self.assertEqual((W.SPACE_RULE, W.SP_G2, W.SP_FAIL, W.HALF_MAX, W.M1F, W.M1S), ("v7h", 2.0, 0.85, 2000.0, 0, 0))

    def test_closed_form(self):
        sp_check(W)

    def test_planted_constants(self):
        for g2, fail in ((1.0, 0.7), (3.5, 0.95)):
            W.SP_G2, W.SP_FAIL = g2, fail
            sp_check(W, anchors=False)

    def test_call_site_before_last_prac(self):
        src = " ".join(code_tokens(inspect.getsource(_unwrapped(W.attempt))).split())
        a, b = src.index("space ( w , ir , kr , cal , yr , g [ r ] )"), src.index("w . last_prac [ ir , kr ] = cal")
        self.assertLess(a, b)

    def test_mutants_caught(self):
        for name, edit in SP_MUTANTS.items():
            with self.assertRaises(AssertionError, msg=name):
                sp_check(source_variant("world", (edit,), "spmut"))
        sp_check(source_variant("world", (), "spbase"))


FR_SAVED = ("N_LEARNERS", "USE_KNOWN", "FAM_REC", "FAM_G", "logistic_resp")
FR_MUTANTS = {
    "no-lure": ("    fam_f = FAM_REC * w.fam[idx, k_c] * (1 - w.lure[item])\n", "    fam_f = FAM_REC * w.fam[idx, k_c]\n"),
    "fam-half-x1": ("    hf = FAM_HALF_X * w.half\n", "    hf = w.half\n"),
    "no-fam-floor": ("    w.fam = np.where(used & (w.fam > floor_f), floor_f + (w.fam - floor_f) * factor_f, w.fam)",
                     "    w.fam = np.where(used, w.fam * factor_f, w.fam)"),
    "flat-gain": ("            w.fam[i, k] += FAM_G * (1 - w.fam[i, k])  # seeing", "            w.fam[i, k] += FAM_G  # seeing"),
}


def fr_observed(q, f, lure, fam_rec, mc, c=0.25):
    """The specified response: on MC c + (1 - c)(q + (1 - q) FAM_REC f (1 - lure)); on CR q."""
    return np.where(mc, c + (1 - c) * (q + (1 - q) * fam_rec * f * (1 - lure)), q)


def fr_check_observed(R, fam_rec):
    """response.observed with the recognition factors in world's order, at planted q, f, lure; hand anchors."""
    q, f, lure = np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 1, 5), np.linspace(0, 0.9, 4))
    for mc in (True, False):
        np.testing.assert_allclose(R.observed(q, mc, fam_rec, f, 1 - lure), fr_observed(q, f, lure, fam_rec, mc),
                                   rtol=1e-14, atol=1e-15)
    assert abs(R.observed(0.4, True, 0.6, 0.5, 0.8) - 0.658) < 1e-15  # .25 + .75 (.4 + .6 x .6 x .5 x .8)
    assert R.observed(0.4, False, 0.6, 0.5, 0.8) == 0.4  # constructed response: no recognition, no guessing
    assert R.observed(0.0, True, 0.6, 0.0, 0.8) == 0.25  # no familiarity: the guessing floor
    assert abs(R.observed(0.0, True, 0.6, 1.0, 1.0) - 0.7) < 1e-15  # full familiarity, no lure: .25 + .75 x .6
    np.testing.assert_allclose(R.observed(q, True, fam_rec, f, 1 - lure), R.observed(q, True, fam_rec * f * (1 - lure)),
                               rtol=1e-14, atol=1e-15)  # one product or its factors: attempt passes the product


def fr_check_sites(M, n=60):
    """answer_kind and answer_short (non-trap item) give observed(q) with the learner's familiarity and the item's lure,
    MC and CR, at planted q (logistic_resp replaced, known state off), planted f and planted lure."""
    import response as R
    M.N_LEARNERS = n
    w = M.build(0)
    k = M.comp(M.MATHS, 0)
    its = np.arange(k * M.ITEMS_PER_COMP, (k + 1) * M.ITEMS_PER_COMP)
    item = int(its[~w.item_trap[its]][0])
    q = np.linspace(0.05, 0.95, n)
    f = np.linspace(0.9, 0.1, n)
    w.fam[:, k] = f
    w.lure[item] = 0.3
    M.USE_KNOWN = 0
    M.logistic_resp = lambda eta: q.copy()
    idx = np.arange(n)
    for inst in (R.MC4, R.CR):
        want = fr_observed(q, f, 0.3, M.FAM_REC, inst.mc)
        np.testing.assert_allclose(M.answer_kind(w, idx, M.MATHS, item, inst)[1], want, rtol=1e-12, atol=0)
        got, orig = [], M.judged
        M.judged = lambda w_, i_, d_, p: got.append(np.array(p)) or orig(w_, i_, d_, p)
        try:
            M.answer_short(w, idx, M.MATHS, item, inst)
        finally:
            M.judged = orig
        np.testing.assert_allclose(got[-1], want, rtol=1e-12, atol=0)


def fr_world(M):
    """A built world three school days in (the G9 level and the other state an attempt reads are set up)."""
    w = M.build(0)
    for _ in range(3):
        M.school_day(w)
    w.day += 1
    return w


def fr_check_gain(M, w):
    """One attempt with a copied answer (support ANSWER_AI, gen 0) raises the attempted component's familiarity by
    FAM_G (1 - f) and its peak to match, and moves no theta and no other familiarity."""
    w = M.branch(w)
    n = 200
    idx, k = np.arange(n), M.comp(M.MATHS, 2)
    w.fam[idx, k] = np.linspace(0.0, 0.95, n)
    w.fam_peak[idx, k] = w.fam[idx, k]
    f0, th0 = w.fam.copy(), w.theta.copy()
    M.attempt(w, idx, M.MATHS, np.full(n, k), np.full(n, -1), support=np.full(n, M.ANSWER_AI), help_ok=False)
    want = f0[idx, k] + M.FAM_G * (1 - f0[idx, k])
    np.testing.assert_allclose(w.fam[idx, k], want, rtol=1e-14, atol=0)
    np.testing.assert_array_equal(w.fam_peak[idx, k], w.fam[idx, k])
    np.testing.assert_array_equal(w.theta, th0)  # gen 0: no knowledge gain
    rest = np.ones(w.fam.shape, bool)
    rest[idx, k] = False
    np.testing.assert_array_equal(w.fam[rest], f0[rest])
    assert abs(want[0] - M.FAM_G) < 1e-15 and abs(want[-1] - (0.95 + 0.05 * M.FAM_G)) < 1e-15


def fr_check_decay(M, w):
    """decay_to: familiarity forgets above its floor FLOOR_FRAC ROLE_FLOOR_FAM peak (.5 peak) on the hyperbolic curve
    with x = FAM_HALF_X times the component's half-life: f' = F + (f - F)(1 + t0/xh)/(1 + t1/xh), F = .5 peak. By hand at
    h 10, from day 0 to 30 with f .8 and peak .9: at the base's x 1 (D0087) .45 + .35 / 4 = .5375, and at x 3, the base
    before it, .45 + .35 / 2 = .625. Both are checked: at x 1 alone, code that ignored the constant would pass."""
    keep = M.FAM_HALF_X
    try:
        for x, by_hand in ((1.0, [0.5375, 0.5375, 0.625, 0.45, 0.3 + 0.3 / 1.15]),
                           (3.0, [0.625, 0.625, 0.7125, 0.45, 0.3 + 0.3 / 1.05])):
            M.FAM_HALF_X = x
            fr_check_decay_at(M, w, x, by_hand)
    finally:
        M.FAM_HALF_X = keep


def fr_check_decay_at(M, w, x, by_hand):
    w = M.branch(w)
    k, n = M.comp(M.MATHS, 3), 6
    i = np.arange(n)
    w.last_prac[:] = -1
    w.last_prac[i, k] = 0
    w.half[i, k] = [10.0, 10.0, 30.0, 10.0, 200.0, 10.0]
    w.fam[i, k] = [0.8, 0.8, 0.8, 0.45, 0.6, 0.3]
    w.fam_peak[i, k] = [0.9, 0.9, 0.9, 0.9, 0.6, 0.9]
    w.decay_cal = 0
    f0, p0 = w.fam.copy(), w.fam_peak.copy()
    M.decay_to(w, 12)
    M.decay_to(w, 30)  # two steps compose into one: (1 + 12/xh)/(1 + 30/xh) x 1/(1 + 12/xh)
    hf, F = x * w.half[i, k], 0.5 * p0[i, k]
    want = np.where(f0[i, k] > F, F + (f0[i, k] - F) / (1 + 30 / hf), f0[i, k])
    np.testing.assert_allclose(w.fam[i, k], want, rtol=1e-13, atol=0)
    np.testing.assert_allclose(w.fam[i[:5], k], by_hand, rtol=1e-13, atol=0)
    assert w.fam[5, k] == 0.3  # below the floor: unchanged
    np.testing.assert_array_equal(w.fam_peak, p0)  # forgetting never moves the peak
    rest = np.ones(w.fam.shape, bool)
    rest[i, k] = False
    np.testing.assert_array_equal(w.fam[rest], f0[rest])  # never practised: no forgetting


class FamiliarityClosedForm(unittest.TestCase):
    """C2 evidence for `familiarity-recognition` (mechanisms.yaml; open-issues "Help a mechanism climb a rung"; the
    specification is out/audit/c1-drafts-2026-11-06/familiarity-recognition.md). response.observed gives
    c + (1 - c)(q + (1 - q) FAM_REC f (1 - lure)) on MC and q on CR at planted q, f and lure, and answer_kind and
    answer_short wire the learner's familiarity and the item's lure into it (the attempt and test_score lines by a
    code-token match). One attempt with a copied answer (gen 0) raises f by FAM_G (1 - f) and leaves theta; forgetting
    keeps a floor of .5 x peak and runs on FAM_HALF_X times the component's half-life. Each check also runs on mutants of world.py and
    must fail on the one it targets. No world behaviour is changed."""

    @classmethod
    def setUpClass(cls):
        cls.w = fr_world(W)

    def setUp(self):
        self.saved = {k: getattr(W, k) for k in FR_SAVED}

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(W, k, v)

    def test_defaults(self):
        import response as R
        self.assertEqual((W.FAM_G, W.FAM_REC, W.FAM_HALF_X, W.FLOOR_FRAC, W.ROLE_FLOOR_FAM), (0.15, 0.6, 1.0, 0.5, 1.0))
        self.assertEqual((W.RESP_RECOG_KIND, W.RESP_RECOG_SHORT, W.COPY_NO_RETRIEVAL, R.GUESS), (1, 1, 1, {}))

    def test_observed_closed_form(self):
        import response as R
        for fam_rec in (0.6, 0.3, 1.0):
            fr_check_observed(R, fam_rec)

    def test_answer_sites_end_to_end(self):
        fr_check_sites(W)

    def test_attempt_and_test_lines(self):
        src = " ".join(code_tokens((HERE / "world.py").read_text()).split())
        self.assertIn("fam_f = FAM_REC * w . fam [ idx , k_c ] * ( 1 - w . lure [ item ] )", src)
        self.assertIn("return RSP . observed ( q , mc , fam_f ) , over , q", src)
        self.assertIn("p = RSP . observed ( q , fmt == , FAM_REC , np . take_along_axis ( w . fam , k , 1 ) , ( 1 - lure ) , "
                      "options = options )", src)

    def test_copied_answer_gain(self):
        fr_check_gain(W, self.w)
        W.FAM_G = 0.4
        fr_check_gain(W, self.w)

    def test_floor_and_forgetting(self):
        fr_check_decay(W, self.w)

    def test_mutants_caught(self):
        import response as R
        bad = source_variant("response", (("            rec = rec * f\n", "            rec = rec + f\n"),), "frmut")
        with self.assertRaises(AssertionError, msg="observed-sum"):
            fr_check_observed(bad, 0.6)
        txt = (HERE / "world.py").read_text()
        self.assertEqual(txt.count(FR_MUTANTS["no-lure"][0]), 1)
        src = " ".join(code_tokens(txt.replace(*FR_MUTANTS["no-lure"])).split())
        self.assertNotIn("fam_f = FAM_REC * w . fam [ idx , k_c ] * ( 1 - w . lure [ item ] )", src)
        for name in ("fam-half-x1", "no-fam-floor"):
            M = source_variant("world", (FR_MUTANTS[name],), "frmut")
            with self.assertRaises(AssertionError, msg=name):
                fr_check_decay(M, fr_world(M))
        M = source_variant("world", (FR_MUTANTS["flat-gain"],), "frmut")
        with self.assertRaises(AssertionError, msg="flat-gain"):
            fr_check_gain(M, fr_world(M))
        base = source_variant("world", (), "frbase")
        wb = fr_world(base)
        fr_check_decay(base, wb)
        fr_check_gain(base, wb)
        fr_check_observed(R, 0.6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
