"""Tests for lab/clone_lab.py at small N (spent seeds 0-1, N 60 for a design or the known-answer battery, N 120 for the
targets; about 3 minutes at one worker, nice 10). It freezes LearnerSim 1.0.0, a public commit that never changes, and
edits it with lab/clone_test_edits.py, so it needs the repository's whole history but not today's code. The bit-for-bit
reproductions of row 30 and run 4 at full size are lab/repro.py (lab/out/repro.json); of known_answers.py's battery,
lab/ka_repro.py (lab/out/ka-repro.json). The caller search (lab/callers.py, fix-queue row 40) is tested on edits of row
30's and G9's kind and a negative control. Scratch:
$EMU_SCRATCH (else the system temp folder), removed afterwards.

    python3 lab/test_clone_lab.py
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from lab import clone_lab as CL  # noqa: E402
from lab import clone_test_edits as TE  # noqa: E402
from lab.clone_lab import Lab, Readout  # noqa: E402

CS = CL._callers()
RUN = {"workers": 1, "quiet": True}
FADE_1D, FADE_7D = {"set": {"CLT_FADE_DAYS": 1.0}}, {"set": {"CLT_FADE_DAYS": 7.0}}
DESIGN = Readout.design("a-spaced-retrieval", n=60, schedules=CL.row30_schedules(), name="design-a-n60")


def D(rec, sch="RK", k="delayed_7"):
    st = rec["stats"][sch]
    return st["massed_restudy"][k][0] - st["massed_practice"][k][0]


class CloneLab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = os.environ.get("EMU_SCRATCH")
        if root:
            Path(root).mkdir(parents=True, exist_ok=True)
        cls.tmp = Path(tempfile.mkdtemp(prefix="clone-lab-test-", dir=root))
        cls.lab = Lab(cls.tmp / "a", keep=cls.tmp / "kept")
        cls.lab.freeze(TE.BASE)
        cls.lab.apply_edits(TE.FADE, "fade")
        cls.lab.add_spec("S2", FADE_1D)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # ----- freeze, edits, specs
    def test_hash_guard_stops_on_a_changed_clone(self):
        p = self.lab.dir / "edit" / CL.WMREL / "world.py"
        s = p.read_bytes()
        try:
            p.write_bytes(s + b"\n# touched\n")
            with self.assertRaises(SystemExit):
                self.lab.check_hashes()
        finally:
            p.write_bytes(s)
        self.lab.check_hashes()

    def test_freeze_refuses_to_overwrite(self):
        with self.assertRaises(SystemExit):
            self.lab.freeze()

    def test_anchor_must_occur_once(self):
        with self.assertRaises(AssertionError):
            self.lab.apply_edits([("world.py", "this anchor is not in world.py\n", "x")])
        self.lab.check_hashes()

    def test_spec_name_is_never_rebound(self):
        self.lab.add_spec("S2", dict(FADE_1D))  # same content: fine
        with self.assertRaises(ValueError):
            self.lab.add_spec("S2", FADE_7D)
        with self.assertRaises(AssertionError):
            self.lab.add_spec("bad", {"sett": {}})

    def test_jobs_refuse_unspent_seeds_and_flags_on_head(self):
        with self.assertRaises(AssertionError):
            self.lab.job(DESIGN, "edit", "base", 12)
        with self.assertRaises(AssertionError):
            self.lab.job(DESIGN, "head", "S2", 0)

    # ----- runs
    def test_null_bit_identity_then_the_flag_acts(self):
        nc = self.lab.null_check(DESIGN, 0, **RUN)
        self.assertTrue(nc["identical"], nc)
        self.lab.run([self.lab.job(DESIGN, "edit", "S2", 0)], **RUN)
        base, s2 = self.lab.load(DESIGN, "edit", "base", [0])[0], self.lab.load(DESIGN, "edit", "S2", [0])[0]
        self.assertNotEqual(base["digest"], s2["digest"])
        # row 30's finding, in direction at N 60: the fading form costs restudy at 7 days, not at 5 minutes
        self.assertLess(D(s2), D(base))
        self.assertEqual(D(s2, k="immediate"), D(base, k="immediate"))
        # resumable: a second run launches nothing
        self.assertEqual(self.lab.run([self.lab.job(DESIGN, "edit", "S2", 0)], **RUN)["done"], 0)

    def test_stale_record_is_refused(self):
        self.lab.add_spec("S2b", FADE_7D)
        rd = Readout.design("a-spaced-retrieval", n=60, schedules=[{"label": "A", "arms": None, "checks": {}}], name="stale")
        job = self.lab.job(rd, "edit", "S2b", 1)
        self.lab.run([job], **RUN)
        self.assertEqual(len(self.lab.load(rd, "edit", "S2b", [1], strict=True)), 1)
        p = Path(job["out"])
        r = json.loads(p.read_text())
        r["spec"] = {"set": {"CLT_FADE_DAYS": 99.0}}
        p.write_text(json.dumps(r))
        with self.assertRaises(CL.StaleRecord):
            self.lab.run([job], **RUN)
        # an aggregate step reading with strict=True refuses it too; a plain load does not look
        with self.assertRaises(CL.StaleRecord):
            self.lab.load(rd, "edit", "S2b", [1], strict=True)
        self.assertEqual(len(self.lab.load(rd, "edit", "S2b", [1])), 1)
        # a changed readout (a design file edited between run and aggregate) is refused the same way
        rd2 = Readout.design("a-spaced-retrieval", n=61, schedules=[{"label": "A", "arms": None, "checks": {}}], name="stale")
        r["spec"] = job["spec"]
        p.write_text(json.dumps(r))
        with self.assertRaises(CL.StaleRecord):
            self.lab.load(rd2, "edit", "S2b", [1], strict=True)

    # ----- kept records (fix-queue row 143)
    def test_finished_records_are_kept_and_read_back_without_scratch(self):
        rd = Readout.design("a-spaced-retrieval", n=60, schedules=[{"label": "A", "arms": None, "checks": {}}], name="keep")
        job = self.lab.job(rd, "edit", "base", 1)
        self.lab.run([job], **RUN)
        kept = self.tmp / "kept" / "keep" / "edit" / "base" / "seed1.json"
        self.assertTrue(kept.exists())
        run_rec = json.loads(Path(job["out"]).read_text())
        k = CL.load_kept(self.tmp / "kept", rd, "edit", "base", [0, 1])
        self.assertEqual([r["seed"] for r in k], [1])  # seed 0 never ran: left out
        self.assertEqual((k[0]["stats"], k[0]["digest"], k[0]["tree_hash"]),
                         (run_rec["stats"], run_rec["digest"], run_rec["tree_hash"]))
        self.assertEqual(k[0]["commit"], self.lab.meta["commit"])
        self.assertEqual(json.loads((self.tmp / "kept" / "lab.json").read_text())["commit"], self.lab.meta["commit"])
        # the scratch can go: the kept copy still reads
        Path(job["out"]).unlink()
        self.assertEqual(CL.load_kept(self.tmp / "kept", "keep", "edit", "base", [1])[0]["digest"], run_rec["digest"])
        # a record finished before keeping existed is kept by the next run() that names it, with nothing launched
        self.lab.run([job], **RUN)
        kept.unlink()
        self.assertEqual(self.lab.run([job], **RUN)["done"], 0)
        self.assertTrue(kept.exists())
        # a kept record from a different variant is refused, not overwritten
        r = json.loads(kept.read_text())
        r["spec"] = {"set": {"CLT_FADE_DAYS": 99.0}}
        kept.write_text(json.dumps(r))
        with self.assertRaises(CL.StaleRecord):
            self.lab.run([job], **RUN)
        kept.unlink()
        # a different readout under the same name is refused by load_kept
        self.lab.run([job], **RUN)
        rd2 = Readout.design("a-spaced-retrieval", n=61, schedules=[{"label": "A", "arms": None, "checks": {}}], name="keep")
        with self.assertRaises(CL.StaleRecord):
            CL.load_kept(self.tmp / "kept", rd2, "edit", "base", [1])

    def test_keeping_is_on_by_default_and_off_only_when_asked(self):
        d = Lab(self.lab.dir)  # same frozen clone, default keep
        kd = d.keep_dir
        self.assertEqual(kd.parent, CL.KEEP_ROOT)
        self.assertTrue(kd.name.startswith(f"a-{self.lab.meta['commit'][:9]}-"), kd.name)
        self.assertIsNone(Lab(self.lab.dir, keep=False).keep_dir)
        self.assertEqual(self.lab.keep_dir, (self.tmp / "kept").resolve())

    def test_a_failed_job_is_reported_and_leaves_no_record(self):
        self.lab.add_spec("typo", {"set": {"NOT_A_CONSTANT": 1.0}})
        rd = Readout.design("a-spaced-retrieval", n=60, name="typo")
        res = self.lab.run([self.lab.job(rd, "edit", "typo", 1)], **RUN)
        self.assertEqual(len(res["failed"]), 1)
        self.assertIn("NOT_A_CONSTANT", res["failed"][0][-1])
        self.assertFalse(self.lab.record_path(rd, "edit", "typo", 1).exists())
        self.assertFalse((self.tmp / "kept" / "typo").exists())

    def test_targets_side_effects_of_a_restudy_only_edit(self):
        """Row 30's step 4 at small N: S2 acts only after a restudy(), which no target calls, so all 33 are identical."""
        rep = self.lab.target_side_effects("S2", seeds=(0, 1), readout=Readout.targets(120), **RUN)
        self.assertEqual(rep["n_keys"], 33)
        self.assertEqual(rep["identical_keys"], 33, rep["moved_beyond_seed_sd"])
        self.assertEqual(rep["moved_beyond_seed_sd"], [])

    # ----- caller search (fix-queue row 40)
    def test_caller_search_finds_row30s_LE_d_and_nothing_in_the_33(self):
        """Row 30's S2 fix edits restudy() only: LE_d (le_transfer) is its one statistic caller, the 33 targets are not
        reached (they were bit-identical, out/row30/targets-S2_restudy_labile_1d.json), P9_testing is not reached (it does
        not call restudy, diag/README row 30), and the restudy arms' designs are: design a, B1 and B7."""
        rep = CS.caller_search(self.lab.dir / "edit" / CL.WMREL, {"functions": ["world.restudy"]})
        self.assertEqual([s["statistic"] for s in rep["statistics"]["direct"]], ["le_transfer"])
        self.assertIn("LE_d", rep["statistics"]["direct"][0]["keys"])
        self.assertFalse(rep["statistics"]["trajectory"]["reached"])
        self.assertEqual((rep["targets"]["n_reached"], rep["targets"]["n_keys"]), (0, 33))

        # every other component design is listed too, but by evaluate._restudy_fixed alone: its branch tests a flag beside
        # the op's activity, which the search does not prune (a design too many, never one too few)
        def restudying(rows):
            return [d["design"] for d in rows if any("evaluate._restudy_fixed" not in v["chain"] for v in d["via"])]
        self.assertEqual(restudying(rep["evaluator"]["designs"]), ["a-spaced-retrieval"])
        self.assertEqual(restudying(rep["known_answers"]), ["B1", "B7"])
        # the lab's own edits (FADE: restudy, the decay path, attempt, the evaluator) with spec S2: LE_d is
        # listed before any target run, with its chain
        pre = self.lab.side_effects_preflight("S2")
        self.assertIn("world.restudy", pre["edits"]["functions"])
        self.assertIn("world.CLT_FADE_DAYS", pre["edits"]["constants"])
        le = [s for s in pre["statistics"]["direct"] if s["statistic"] == "le_transfer"]
        self.assertTrue(le and le[0]["via"][0]["chain"][0] == "patterns.le_transfer", le)
        self.assertIn("LE_d", self.lab.side_effects_preflight("S2", text=True))

    def test_caller_search_finds_g9s_report_only_callers(self):
        """Row 104: an edit of G9's kind (attempt, decay_to, every study function wrapped) reaches le_transfer (LE_d), tf_tg, il_interleaving, rf1_refutation and sp1_spacing, the
        report-only statistics that call restudy() or case_lesson() directly (diag/README G9)."""
        five = {"le_transfer", "tf_tg", "il_interleaving", "rf1_refutation", "sp1_spacing"}
        rep = CS.caller_search(self.lab.dir / "head" / CL.WMREL, {"functions": ["world.restudy", "world.case_lesson"]})
        self.assertEqual({s["statistic"] for s in rep["statistics"]["direct"]}, five)
        g9 = Lab(self.tmp / "g9", keep=False)
        g9.freeze(TE.BASE)
        g9.apply_patch(HERE / "clone-test-level.patch")
        pre = g9.side_effects_preflight(designs=False)
        self.assertTrue({"world.attempt", "world.decay_to"} <= set(pre["edits"]["functions"]), pre["edits"])
        self.assertTrue(five <= {s["statistic"] for s in pre["statistics"]["direct"]})
        self.assertTrue(pre["statistics"]["trajectory"]["reached"])
        self.assertEqual(pre["targets"]["n_reached"], 33)

    def test_caller_search_negative_control(self):
        """An edit to a function nothing calls (world.schema_cue) lists nothing."""
        neg = Lab(self.tmp / "neg", keep=False)
        neg.freeze(TE.BASE)
        neg.apply_edits([("world.py", "    return np.where(w.item_ctx[item] == 1, CUE_EVERY, 1.0)\n",
                          "    return np.where(w.item_ctx[item] == 1, CUE_EVERY, 2.0)\n")], "negative control")
        pre = neg.side_effects_preflight()
        self.assertEqual((pre["edits"]["functions"], pre["edits"]["constants"]), (["world.schema_cue"], []))
        self.assertEqual(pre["statistics"]["direct"], [])
        self.assertFalse(pre["statistics"]["trajectory"]["reached"])
        self.assertEqual(pre["targets"]["n_reached"], 0)
        self.assertFalse(any(r["reached"] for r in pre["evaluator"]["entries"].values()))
        self.assertEqual((pre["evaluator"]["designs"], pre["known_answers"]), ([], []))

    # ----- known answers as a readout (fix-queue row 42)
    def test_ka_readout_flips_where_a_plant_flips_B1(self):
        """B1 (retrieval minus restudy at 7 days) reads retrieval ahead on head/, and restudy ahead, row 30's fault, once
        the memory level that corrected it (G9) is off, every seed. From there, restudy's gain gone within a day and no
        quitting (known_answers' F3 plant, by the edit's flags in world.py and evaluate.py) puts retrieval ahead again.
        B9 is NOT EXPRESSIBLE (its plan logs the unread order lever)."""
        self.lab.add_spec("KA_OLD", {"set": {"G9": 0}})
        self.lab.add_spec("KA_PLANT", {"set": {"G9": 0, "CLT_FADE_DAYS": 0.05}, "harness": {"evaluate.CLT_NO_QUIT": True}})
        rd = Readout.ka(60, name="ka-n60")
        old = self.lab.ka_side_effects("KA_OLD", seeds=(0, 1), readout=rd, **RUN)
        rep = self.lab.ka_side_effects("KA_PLANT", seeds=(0, 1), readout=rd, **RUN)
        hb, ob, eb = (x["contrasts"]["B1"] for x in (rep["head"], old["edit"], rep["edit"]))
        self.assertTrue(all(v > 0 for v in hb["per_seed"]), hb["per_seed"])
        self.assertTrue(all(v < 0 for v in ob["per_seed"]), ob["per_seed"])
        self.assertTrue(all(v > 0 for v in eb["per_seed"]), eb["per_seed"])
        self.assertEqual(old["rows"]["B1"]["change_D"]["sign"], "-")
        self.assertEqual(CL.ka_compare(old["edit"], rep["edit"])["rows"]["B1"]["change_D"]["sign"], "+")
        self.assertEqual(rep["head"]["contrasts"]["B9"]["verdict"], "NOT EXPRESSIBLE")
        self.assertIn("z_from_published", hb)
        self.assertIn("spread", hb)
        self.assertIn("widen", hb)
        self.assertIn("le_transfer", {s["statistic"] for s in rep["preflight"]["statistics"]["direct"]})
        # the readout is bit-identical flags-off (edit/ base = head/ base) and reused, not rerun
        self.assertTrue(self.lab.null_check(rd, 0, **RUN)["identical"])
        self.assertEqual(self.lab.run([self.lab.job(rd, "edit", "KA_PLANT", 0)], **RUN)["done"], 0)

    # ----- patch round trip
    def test_export_patch_applies_and_round_trips(self):
        out = self.tmp / "fix.patch"
        rec = self.lab.export_patch(out)
        self.assertTrue(rec["applies_to_frozen_commit"], rec)
        self.assertEqual(sorted(rec["files"]), sorted(f"{CL.WMREL}/{f}" for f in
                                                      ("world.py", "evaluator/evaluate.py", "evaluator/workarounds.py")))
        # the frozen commit is not HEAD, so the edited files have moved since: the lab must say exactly which (git's own
        # diff is the reference)
        moved = subprocess.check_output(["git", "diff", "--name-only", TE.BASE, "HEAD", "--"] + rec["files"],
                                        cwd=CL.REPO, text=True).split()
        self.assertTrue(moved)
        self.assertEqual(sorted(rec["moved_since_freeze"]), sorted(moved))
        lab2 = Lab(self.tmp / "b")
        lab2.freeze(TE.BASE)
        lab2.apply_patch(out)
        self.assertEqual(lab2.meta["hashes"]["edit"], self.lab.meta["hashes"]["edit"])
        # and the committed patch gives the same clone
        lab3 = Lab(self.tmp / "c")
        lab3.freeze(TE.BASE)
        lab3.apply_patch(HERE / "clone-test-fade.patch")
        self.assertEqual(lab3.meta["hashes"]["edit"], self.lab.meta["hashes"]["edit"])


class Helpers(unittest.TestCase):
    def test_side_effects_signs_bands_and_identity(self):
        head = {0: {"a": 1.0, "b": 0.0, "c": 0.50}, 1: {"a": 1.1, "b": 0.1, "c": 0.52}, 2: {"a": 0.9, "b": -0.1, "c": 0.48}}
        edit = {0: {"a": 1.0, "b": 0.5, "c": 0.20}, 1: {"a": 1.1, "b": 0.6, "c": 0.22}, 2: {"a": 0.9, "b": 0.4, "c": 0.18}}
        rep = CL.side_effects(head, edit, bands={"b": [0.3, 0.6], "c": [0.4, 0.6]})
        r = rep["rows"]
        self.assertTrue(r["a"]["identical"] and not r["a"]["moved"])
        self.assertEqual((r["b"]["sign"], r["b"]["band_move"]), ("+", "toward"))
        self.assertEqual((r["c"]["sign"], r["c"]["band_move"]), ("-", "away"))
        self.assertEqual(rep["moved_away_from_band"], ["c"])
        self.assertAlmostEqual(r["b"]["paired_se"], 0.0)
        with self.assertRaises(AssertionError):
            CL.side_effects({0: {"a": 1}}, {0: {"a": 1}})

    def test_paired_sign_thresholds(self):
        v = [0.10, 0.12, 0.08, 0.11, 0.09, 0.10]
        self.assertEqual(CL.paired_sign(v)["sign"], "+")
        self.assertEqual(CL.paired_sign([-x for x in v], k=3)["sign"], "-")
        self.assertEqual(CL.paired_sign([0.1, -0.1, 0.05, -0.04])["sign"], "0")

    def test_floor_verdicts(self):
        class FakeLab:
            def __init__(self, identical=True):
                self.identical, self.ran = identical, []

            def null_check(self, rd, seed, **kw):
                return {"identical": self.identical}

            def job(self, rd, tree, spec, s):
                return s

            def run(self, jobs, **kw):
                self.ran += jobs

            def load(self, rd, tree, spec, seeds):
                return list(seeds)
        read = len  # the "reading" is the number of seeds: the plant shows its pattern only at 12 or more
        want = lambda n: n >= 12  # noqa: E731
        f = FakeLab()
        self.assertEqual(CL.planted_floor(f, None, "p", range(6), read, want)["verdict"], "FLOOR FAIL: NOT READ")
        r = CL.planted_floor(FakeLab(), None, "p", range(6), read, want, wide_seeds=range(13))
        self.assertEqual((r["verdict"], r.get("widened")), ("FLOOR PASS", True))
        self.assertEqual(CL.planted_floor(FakeLab(False), None, "p", range(13), read, want)["verdict"],
                         "FLOOR FAIL: NOT READ")
        r = CL.planted_floor(FakeLab(), None, "p", range(13), read, want, size=lambda n: (0.03, 0.035))
        self.assertEqual(r["verdict"], "PLANT TOO SMALL: NOT READ")
        r = CL.planted_floor(FakeLab(), None, "p", range(13), read, want, size=lambda n: (0.10, 0.035))
        self.assertEqual(r["verdict"], "FLOOR PASS")

    def test_digest_sees_one_ulp(self):
        import numpy as np
        a = {"x": np.array([0.1, 0.2]), "y": [1, 2]}
        b = {"x": np.array([0.1, np.nextafter(0.2, 1)]), "y": [1, 2]}
        self.assertNotEqual(CL.digest(a), CL.digest(b))
        self.assertEqual(CL.digest(a), CL.digest({"y": [1, 2], "x": [0.1, 0.2]}))



class KaPopulationRefusal(unittest.TestCase):
    """Fix-queue row 232: readout_ka refuses a component design whose population settings it would not apply
    (content_vs_grade above or below; prior_attainment novice or advanced; prior_spread narrow), and passes the
    battery's own designs. The helper on compiled plans, then one job through the lab: it fails before a world is built,
    naming the setting. Written and scored by the session that made the change (a smoke check)."""

    @classmethod
    def setUpClass(cls):
        import copy
        import importlib.util
        spec = importlib.util.spec_from_file_location("_compile_row232", WM / "evaluator" / "compile.py")
        cls.C = importlib.util.module_from_spec(spec)
        # compile.py imports files beside it, so its folder is on the path while it loads. The copy has a private name and
        # what it imported is dropped again: the jobs' tree check never sees either
        folder, before = str(WM / "evaluator"), set(sys.modules)
        sys.path.insert(0, folder)
        try:
            spec.loader.exec_module(cls.C)
        finally:
            sys.path.remove(folder)
            for name in set(CL.TREE_MODULES) - before:
                sys.modules.pop(name, None)
        cls.levers = cls.C.load_levers()
        cls.specs = CL.known_answers_module().SPECS
        cls.copy = copy

    def plans(self, **pop):
        out = {}
        for k in ("B1", "B6"):
            s = self.copy.deepcopy(self.specs[k])
            s["population"].update(pop)
            out[k] = self.C.compile_design(s, self.levers)
        return {k: p for k, p in out.items() if p["engine"] == "component"}

    def test_battery_designs_pass(self):
        plans = {k: self.C.compile_design(v, self.levers) for k, v in self.specs.items()}
        CL.refuse_population_settings({k: p for k, p in plans.items() if p["engine"] == "component"})

    def test_population_settings_are_refused(self):
        self.assertTrue(self.plans())
        CL.refuse_population_settings(self.plans())
        for pop, field in (({"content_vs_grade": "above"}, "above_factor"), ({"content_vs_grade": "below"}, "below_factor"),
                           ({"prior_attainment": "novice"}, "bottom_third"), ({"prior_attainment": "advanced"}, "top_third"),
                           ({"prior_spread": "narrow"}, "middle_half")):
            with self.assertRaises(CL.PopulationSettingNotApplied, msg=str(pop)) as cm:
                CL.refuse_population_settings(self.plans(**pop))
            self.assertIn(field, str(cm.exception))

    def test_a_ka_job_refuses_before_building(self):
        tmp = Path(tempfile.mkdtemp(prefix="clone-lab-row232-", dir=os.environ.get("EMU_SCRATCH")))
        try:
            lab = Lab(tmp / "a", keep=False)
            lab.freeze()
            s = self.copy.deepcopy(self.specs["B1"])
            s["population"]["content_vs_grade"] = "above"
            rd = Readout.ka(60, specs={"B1": s}, name="ka-b1-above")
            res = lab.run([lab.job(rd, "edit", "base", 0)], **RUN)
            self.assertEqual(len(res["failed"]), 1)
            self.assertIn("PopulationSettingNotApplied", res["failed"][0][-1])
            self.assertFalse(lab.record_path(rd, "edit", "base", 0).exists())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
