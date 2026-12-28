"""Tests for the evaluator's compiler and hole log (no simulator run). python3 test_evaluator.py"""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compile as C  # noqa: E402
import report as R  # noqa: E402

LEVERS = C.load_levers()
LEVELS = C.load_levels()
SPECS = {p.stem: C.load_spec(p) for p in sorted((HERE / "designs").glob("*.yaml"))}


def plan(name, mutate=None):
    s = copy.deepcopy(SPECS[name])
    if mutate:
        mutate(s)
    return C.compile_design(s, LEVERS, LEVELS)


def ids(p):
    return {h["id"] for h in p["holes"]}


class Compiler(unittest.TestCase):
    def test_examples_compile_with_valid_holes(self):
        for name in SPECS:
            p = plan(name)
            self.assertTrue(p["holes"], name)
            for h in p["holes"]:
                self.assertIn(h["type"], C.HOLE_TYPES)
                self.assertIn(h["remedy_class"], C.REMEDY_CLASSES)
                self.assertIn(h["importance"], (1, 2, 3))
                for k in ("what", "where", "designs", "field", "remedy"):
                    self.assertTrue(h[k], (name, h["id"], k))

    def test_lever_map_is_complete(self):
        for k, lv in LEVERS["levers"].items():
            self.assertIn(lv["status"], ("maps", "approximates", "hole"), k)
            if lv["status"] == "hole":
                self.assertIn("hole", lv, k)
            for m in lv.get("mechanisms", []):
                self.assertIn(f"mech-{m}", LEVELS, (k, m))
            for w in lv.get("worlds", []):
                self.assertIn(w, LEVERS["worlds"], (k, w))

    def test_adapter_boundary(self):
        pop, content, arms = C.adapt(SPECS["a-spaced-retrieval"])
        self.assertEqual(pop["subject"], "mathematics")
        self.assertEqual(len(arms), 3)
        self.assertIn("skills", content)

    def test_required_unknown_blocks(self):
        with self.assertRaises(ValueError):
            plan("a-spaced-retrieval", lambda s: s["population"].__setitem__("setting", "unknown"))

    def test_out_of_range_caps_levels_at_zero(self):
        p = plan("d-catalogue-adult-italian")
        self.assertEqual(set(p["out_of_range"]), {"age", "domain"})
        self.assertTrue({"out-of-range-age", "out-of-range-domain"} <= ids(p))
        for o in p["outputs"].values():
            self.assertTrue(all(v["level"] == 0 for v in o["absolute"].values()))
            self.assertTrue(all(v["level"] == 0 for v in o["comparison"].values()))
        self.assertEqual(p["engine"], "facts")

    def test_in_range_design_has_no_out_of_range(self):
        p = plan("a-spaced-retrieval")
        self.assertEqual(p["out_of_range"], [])
        self.assertNotIn("out-of-range-age", ids(p))

    def test_timed_and_points_are_unmapped_and_raise_anxiety_hole(self):
        p = plan("c-third-grade-leaderboard")
        types = {h["id"]: h["type"] for h in p["holes"]}
        self.assertEqual(types["no-time-pressure"], "UNMAPPED LEVER")
        self.assertEqual(types["no-reward-contingency"], "UNMAPPED LEVER")
        self.assertEqual(types["anxiety-moderator-missing"], "UNMAPPED LEVER")
        self.assertEqual(types["no-anxiety-output"], "MISSING OUTPUT")
        self.assertEqual(types["leaderboard-volume-only"], "APPROXIMATED LEVER")

    def test_no_timed_feature_no_anxiety_hole(self):
        p = plan("a-spaced-retrieval")
        self.assertNotIn("anxiety-moderator-missing", ids(p))

    def test_defaults_are_assumed_and_logged(self):
        p = plan("c-third-grade-leaderboard")
        assumed = {a["field"] for a in p["assumed"]}
        self.assertIn("prior_attainment", assumed)
        self.assertIn("default-prior-attainment", ids(p))
        self.assertEqual(p["population_settings"]["above_factor"], 0.6)
        # every assumed population field has a DEFAULTED hole
        dh = [h for h in p["holes"] if h["type"] == "DEFAULTED POPULATION FIELD"]
        fields = {h["field"].split(".")[1] for h in dh}
        for a in p["assumed"]:
            if a["field"] in LEVERS["population"]:
                self.assertIn(a["field"], fields, a)

    def test_broken_ablation_not_counted(self):
        p = plan("a-spaced-retrieval")
        self.assertIn("no_forgetting", p["worlds"])
        self.assertTrue(LEVERS["worlds"]["no_forgetting"]["exclude_from_range"])
        self.assertIn("no-forgetting-broken", ids(p))

    def test_worlds_follow_levers(self):
        a = plan("a-spaced-retrieval")
        self.assertNotIn("no_load", a["worlds"])
        b = plan("b-worked-examples-fading")
        self.assertTrue({"no_load", "no_discrimination", "no_known"} <= set(b["worlds"]))
        c = plan("c-third-grade-leaderboard")
        self.assertTrue({"no_board_norm", "above_mild", "above_severe"} <= set(c["worlds"]))
        d = plan("d-catalogue-adult-italian")
        self.assertEqual(set(d["worlds"]), {"base", "g_stab_low", "g_stab_high", "no_item_memory"})

    def test_worlds_follow_the_content(self):
        """What the designer says of the content chooses worlds too, whatever the arms do."""
        def worlds(**content):
            spec = copy.deepcopy(C.load_spec(HERE / "designs" / "a-spaced-retrieval.yaml"))
            spec["content"].update(content)
            return set(C.compile_design(spec, LEVERS)["worlds"])
        plain = worlds(content_confusable="no", element_interactivity="low")
        self.assertFalse({"no_load", "no_discrimination"} & plain)
        self.assertEqual(worlds(content_confusable="yes", element_interactivity="low") - plain, {"no_discrimination"})
        self.assertEqual(worlds(content_confusable="no", element_interactivity="high") - plain, {"no_load"})
        self.assertEqual(worlds(content_confusable=True, element_interactivity="high") - plain, {"no_load", "no_discrimination"})
        # every content field a world names is one that the compiler can switch on, or is chosen by another rule
        named = {x for ws in LEVERS["worlds"].values() for x in ws.get("for", []) if x.startswith("content.")}
        self.assertEqual(named, C.content_levers({"content_confusable": "yes", "element_interactivity": "high"}) | {"content.difficulty_vs_population"})

    def test_comparison_levels_follow_differing_levers(self):
        p = plan("a-spaced-retrieval")
        # the massed arm is one 24-attempt session, so session length differs too (effort-state, level 1)
        self.assertEqual(p["levers_differing"]["spaced_retrieval"], ["schedule", "session_length"])
        imm = p["outputs"]["immediate"]["comparison"]["spaced_retrieval"]
        self.assertEqual(imm["level"], min(LEVELS["mech-spacing"], LEVELS["synth-performance"], LEVELS["mech-effort-state"]))
        self.assertIn("mech-spacing", imm["rests_on"])
        d30 = p["outputs"]["delayed_30"]["comparison"]["spaced_retrieval"]
        self.assertEqual(d30["level"], LEVELS["mech-memory-forgetting"])
        self.assertIn("mech-memory-forgetting", d30["rests_on"])

    def test_catalogue_arm_expands_with_defaults_hole(self):
        p = plan("d-catalogue-adult-italian")
        arm = [a for a in p["arms"] if a["name"] == "game_based_mastery"][0]
        self.assertEqual([s["day"] for s in arm["sessions"]], [0, 1, 3, 7, 14])
        self.assertTrue(arm["leaderboard"])
        self.assertIn("catalogue-defaults", ids(p))
        # the checker sees the expanded pattern: the catalogue's principles plus the features the defaults add
        cat = C.load_principles()["catalogue_patterns"]["Game-Based Mastery Learning (e.g., Duolingo Pattern)"]
        ph = arm["checker_pattern"]["phases"][1]
        self.assertEqual(ph["principles"], cat)
        self.assertIn("public_ranking", ph["features"])

    def test_fading_assist_by_session(self):
        p = plan("b-worked-examples-fading")
        arm = [a for a in p["arms"] if a["name"] == "worked_then_faded"][0]
        assists = [op["assist"] for s in arm["sessions"] for op in s["ops"] if op["op"] == "practice" and "Worked" in op["phase"]]
        self.assertEqual(assists, [1.0, 0.67, 0.33, 0.0])
        self.assertIn("activity.fading", p["levers_differing"]["worked_then_faded"])
        self.assertIn("no-self-explanation", ids(p))

    def test_leaderboard_on_for_whole_arm(self):
        p = plan("c-third-grade-leaderboard")
        arm = [a for a in p["arms"] if a["name"] == "leaderboard"][0]
        self.assertTrue(all(op["leaderboard"] for s in arm["sessions"] for op in s["ops"]))
        ref = [a for a in p["arms"] if a["name"] == "no_leaderboard"][0]
        self.assertFalse(ref["leaderboard"])

    def test_window_overrun_raises(self):
        def long(s):
            s["arms"][1]["phases"][1]["sessions"] = [0, 30, 60]
            s["checks"]["end_day"] = 60
        with self.assertRaises(ValueError):
            plan("a-spaced-retrieval", long)

    def test_checker_intake_uses_designer_answers(self):
        p = plan("c-third-grade-leaderboard")
        self.assertEqual(p["intake"]["prior_attainment"], "unknown")  # the checker asks; it is not told the default
        self.assertEqual(p["intake"]["age_band"], "child_6_11")
        self.assertEqual(p["intake"]["time_available"], "weeks")


class PacksAndPatterns(unittest.TestCase):
    def test_pattern_flattens_with_pack_offsets(self):
        p = plan("b-worked-examples-fading")
        arm = [a for a in p["arms"] if a["name"] == "worked_then_faded"][0]
        self.assertEqual([s["day"] for s in arm["sessions"]], [0, 1, 2, 3, 7, 8])

    def test_pattern_holes_scoped_separately(self):
        p = plan("b-worked-examples-fading")
        scopes = {h["id"]: h["scope"] for h in p["holes"]}
        self.assertEqual(scopes["pattern-skill-progression"], "pattern")
        self.assertEqual(scopes["pattern-progression-rule"], "pattern")
        self.assertEqual(scopes["no-self-explanation"], "pack")
        self.assertEqual(scopes["no-forgetting-broken"], "world")
        for h in p["holes"]:
            self.assertIn(h["scope"], ("pack", "pattern", "population", "output", "world", "code"))

    def test_single_pack_has_no_pattern_holes(self):
        p = plan("e-single-pack-retrieval")
        self.assertFalse([h for h in p["holes"] if h["scope"] == "pattern"])
        self.assertIn("items-per-skill-fixed", ids(p))
        self.assertIn("no-elaborated-feedback", ids(p))

    def test_undefined_pack_raises(self):
        with self.assertRaises(ValueError):
            plan("e-single-pack-retrieval", lambda s: s["arms"][0].__setitem__("pack", "nope"))


class VersionsAskedFor(unittest.TestCase):
    """run: {also: [no_lengthening]}: both spacing rules off. Not run, and nothing about it written, unless a design asks."""

    def test_only_when_asked_and_never_counted(self):
        asked = [w for w, ws in LEVERS["worlds"].items() if ws.get("asked_for")]
        self.assertEqual(asked, ["no_lengthening"])
        for name in SPECS:
            self.assertFalse(set(asked) & set(plan(name)["worlds"]), name)
        p, q = plan("a-spaced-retrieval"), plan("a-spaced-retrieval", lambda s: s.setdefault("run", {}).update(also=["no_lengthening"]))
        self.assertEqual(set(q["worlds"]) - set(p["worlds"]), {"no_lengthening"})
        self.assertEqual([w for w in q["worlds"] if w != "no_lengthening"], p["worlds"])
        self.assertTrue(LEVERS["worlds"]["no_lengthening"]["exclude_from_range"])
        self.assertNotIn("ignored", q)

    def test_it_turns_off_what_space_off_does_and_more(self):
        one, both = LEVERS["worlds"]["space_off"]["set"], LEVERS["worlds"]["no_lengthening"]["set"]
        self.assertLess(one.items(), both.items())

    def test_what_cannot_be_asked_for_is_refused(self):
        for bad in (["space_off"], ["nonsense"], "no_lengthening"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                plan("a-spaced-retrieval", lambda s: s.setdefault("run", {}).update(also=bad))
        with self.assertRaises(ValueError):
            plan("d-catalogue-adult-italian", lambda s: s.setdefault("run", {}).update(also=["no_lengthening"]))


class PhaseSkills(unittest.TestCase):
    """A phase may name the skills it is on (skills: [1]); a design that names none compiles to the plan it always did."""

    @staticmethod
    def named(skills, name="a-spaced-retrieval"):
        def mutate(s):
            for arm in s["arms"]:
                for ph in arm["phases"]:
                    ph["skills"] = skills
        return plan(name, mutate)

    def test_a_design_that_names_none_carries_no_trace_of_it(self):
        for name in SPECS:
            p = plan(name)
            self.assertFalse(any("skills" in op for a in p["arms"] for s in a["sessions"] for op in s["ops"]), name)
            self.assertNotIn("no-skill-order", ids(p), name)
            self.assertFalse(any(k == "phase_skills" for m in p["levers_used"].values() for k in m) if isinstance(p["levers_used"], dict) else "phase_skills" in p["levers_used"], name)

    def test_a_named_skill_reaches_every_operation_and_is_logged(self):
        p = self.named([2])
        ops = [op for a in p["arms"] for s in a["sessions"] for op in s["ops"]]
        self.assertTrue(ops)
        self.assertTrue(all(op["skills"] == [2] for op in ops))
        self.assertIn("no-skill-order", ids(p))

    def test_what_is_not_a_skill_of_the_design_is_refused(self):
        for bad in ([0], [3], [1, 1], [], 1, ["1"], [True], [1.0]):  # the design has two skills
            with self.assertRaises(ValueError, msg=repr(bad)):
                self.named(bad)

    def test_a_word_list_has_no_skills_to_name(self):
        with self.assertRaises(ValueError):
            plan("d-catalogue-adult-italian", lambda s: s["arms"][0].update(
                {"phases": [{"name": "Study", "activity": "retrieval", "sessions": [0], "skills": [1]}]}) or s["arms"][0].pop("catalogue", None))

    def test_a_long_day_is_seen_across_its_phases(self):
        def mutate(tries):
            def m(s):
                s["arms"] = [{"name": "a", "phases": [{"name": "One", "activity": "retrieval", "sessions": [0], "attempts_per_skill": tries, "skills": [1]},
                                                      {"name": "Two", "activity": "retrieval", "sessions": [0], "attempts_per_skill": tries, "skills": [2]}]}]
            return m
        long, short = (plan("a-spaced-retrieval", mutate(n)) for n in (5, 4))
        self.assertIn("long-session-extrapolation", ids(long))       # 10 tries, 5 in each phase
        self.assertNotIn("long-session-extrapolation", ids(short))   # 8 tries


class SwitchesAndWorkarounds(unittest.TestCase):
    def test_new_worlds_follow_levers(self):
        a = plan("a-spaced-retrieval")
        self.assertTrue({"no_lesson_attachment", "no_anchor_encoding", "no_item_memory"} <= set(a["worlds"]))
        c = plan("c-third-grade-leaderboard")
        self.assertIn("no_growth_coupling", c["worlds"])
        for name in SPECS:  # chunking acts on composite items, which no design practises
            self.assertNotIn("no_chunks", plan(name)["worlds"])
        self.assertEqual(LEVERS["worlds"]["no_anchor_encoding"]["mechanism"], "lesson-attachment")
        self.assertEqual(LEVERS["worlds"]["no_anchor_encoding"]["status"], "incomplete")

    def test_switch_worlds_name_clean_switches(self):
        sys.path.insert(0, str(HERE.parent))
        import clean_switches as CS
        for w, ws in LEVERS["worlds"].items():
            if ws.get("switch"):
                self.assertIn(ws["switch"], CS.SWITCHES, w)
                self.assertEqual(ws["mechanism"], CS.SWITCHES[ws["switch"]]["mechanism"], w)
                self.assertNotIn("set", ws, w)  # one definition: the switch's

    def test_worked_around_holes_are_labelled(self):
        import workarounds as WA
        self.assertEqual(C.WORKED_AROUND, WA.WORKED_AROUND)
        p = plan("a-spaced-retrieval")
        hs = {h["id"]: h for h in p["holes"]}
        for hid in ("case-lesson-half-life", "lesson-path-split", "test-score-ignores-item-table", "restudy-split"):
            self.assertIn(hid, hs)
            self.assertTrue(hs[hid]["worked_around"].startswith(C.WORKED_AROUND), hid)
            self.assertTrue(hs[hid]["remedy"].startswith(C.WORKED_AROUND.upper()), hid)
        self.assertTrue(LEVERS["code_findings"]["help-ok-conflation"]["workaround"])

    def test_product_safe_option(self):
        a = plan("a-spaced-retrieval")
        self.assertFalse(a["product_safe"])  # the research default
        self.assertEqual(a["run_id"], "a-spaced-retrieval")
        ps = plan("a-spaced-retrieval", lambda s: s["run"].__setitem__("product_safe", True))
        self.assertTrue(ps["product_safe"])
        self.assertEqual(ps["run_id"], "a-spaced-retrieval-product-safe")
        self.assertNotIn("no_item_memory", ps["worlds"])
        self.assertIn("MEM_FAST", ps["product_safe_label"])

    def test_product_safe_install_turns_item_memory_off(self):
        import os
        import subprocess
        code = ("import sys, json; sys.path.insert(0, %r); sys.path.insert(0, %r); import evaluate as E, compile as C; "
                "W = E.install('base', 50, C.load_levers(), product_safe=True); "
                "print(json.dumps([W.MEM_FAST, W.MEM_DUR, W.MEM_FAST_DAYS, W.N_LEARNERS, W.attempt._hints_switch]))"
                % (str(HERE), str(HERE.parent)))
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env={**os.environ, "OVERRIDE": ""})
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        self.assertEqual(r.stdout.strip().splitlines()[-1], "[0.0, 0.0, 1.2, 50, true]")


class HoleLog(unittest.TestCase):
    def test_merge_and_rank(self):
        h1 = C.hole("x", "UNMAPPED LEVER", "w", "here", "d1", "f", "study", "r", 3)
        h2 = C.hole("x", "UNMAPPED LEVER", "w2", "here", "d2", "f", "study", "r", 2)
        h3 = C.hole("y", "CODE DEFECT", "w", "here", "d1", "f", "code fix", "r", 2)
        h4 = C.hole("z", "MISSING OUTPUT", "w", "here", "d2", "f", "code fix", "r", 3)
        out = R.merge_holes([[h1, h3], [h2, h4]])
        self.assertEqual([h["id"] for h in out], ["x", "z", "y"])
        self.assertEqual(out[0]["designs"], ["d1", "d2"])
        self.assertEqual(out[0]["score"], 6)
        self.assertEqual(out[0]["importance"], 3)
        self.assertEqual([h["rank"] for h in out], [1, 2, 3])

    def test_hole_validation(self):
        with self.assertRaises(AssertionError):
            C.hole("x", "NOT A TYPE", "w", "here", "d", "f", "study", "r", 1)
        with self.assertRaises(AssertionError):
            C.hole("x", "CODE DEFECT", "w", "here", "d", "f", "magic", "r", 1)

    def test_one_entry_per_gap_per_design(self):
        log = C.HoleLog("d")
        log.add("x", "UNMAPPED LEVER", "w", "here", "f1", "study", "r", 1)
        log.add("x", "UNMAPPED LEVER", "w", "here", "f2", "study", "r", 1)
        self.assertEqual(len(log.list()), 1)
        self.assertEqual(log.list()[0]["field"], "f1; f2")


class FactEngineOrder(unittest.TestCase):
    """Fix-queue row 57: the fact engine never reads a phase's order, so a fact design that sets one logs a hole."""
    HID = "order-not-read-by-fact-engine"

    def _set_order(self, order):
        def m(s):
            for a in s["arms"]:
                for ph in a.get("phases") or []:
                    ph["order"] = order
        return m

    def test_on_by_default(self):
        self.assertTrue(C.R57_FACT_ORDER_HOLE)

    def test_interleaved_fact_design_logs_hole(self):
        p = plan("d-catalogue-adult-italian", self._set_order("interleaved"))
        self.assertEqual(p["engine"], "facts")
        h = {x["id"]: x for x in p["holes"]}[self.HID]
        self.assertEqual((h["type"], h["importance"]), ("UNMAPPED LEVER", 3))
        self.assertIn("row 100", h["remedy"])

    def test_blocked_or_unset_order_logs_nothing(self):
        self.assertNotIn(self.HID, ids(plan("d-catalogue-adult-italian")))
        self.assertNotIn(self.HID, ids(plan("d-catalogue-adult-italian", self._set_order("blocked"))))

    def test_component_designs_never_log_it(self):
        for name in SPECS:
            p = plan(name)
            if p["engine"] == "component":
                self.assertNotIn(self.HID, ids(p), name)

    def test_flag_off_is_the_code_before_the_fix(self):
        try:
            C.R57_FACT_ORDER_HOLE = False
            off = plan("d-catalogue-adult-italian", self._set_order("interleaved"))
        finally:
            C.R57_FACT_ORDER_HOLE = True
        on = plan("d-catalogue-adult-italian", self._set_order("interleaved"))
        self.assertNotIn(self.HID, ids(off))
        self.assertEqual([h for h in on["holes"] if h["id"] != self.HID], off["holes"])
        self.assertEqual({k: v for k, v in on.items() if k != "holes"}, {k: v for k, v in off.items() if k != "holes"})


class RangeDistance(unittest.TestCase):
    """Fix-queue row 107: a design outside the calibrated range reports its distance from it, per axis."""

    def _ages(self, ages, subject="mathematics"):
        def m(s):
            s["population"]["age_years"] = ages
            s["population"]["subject"] = subject
        return plan("a-spaced-retrieval", m)

    def test_in_range_design_reports_zero_distance(self):
        for name in ("a-spaced-retrieval", "b-worked-examples-fading", "c-third-grade-leaderboard", "e-single-pack-retrieval"):
            ru = plan(name)["range_uncertainty"]
            self.assertTrue(ru["in_range"], name)
            self.assertEqual((ru["age"]["distance_years"], ru["age"]["share_of_ages_outside"], ru["domain"]["tier"]), (0, 0.0, 0))

    def test_adult_italian_reports_both_axes(self):
        ru = plan("d-catalogue-adult-italian")["range_uncertainty"]
        self.assertFalse(ru["in_range"])
        a = ru["age"]
        self.assertEqual((a["years_below"], a["years_above"], a["distance_years"]), (0, 44, 44))
        self.assertEqual((a["midpoint_distance_years"], a["share_of_ages_outside"]), (29.0, 1.0))
        self.assertEqual(ru["domain"]["tier"], 2)  # word lists run in the fact paradigm
        self.assertIn("row 107", ru["rule"])

    def test_partly_outside_ages(self):
        a = self._ages([6, 9])["range_uncertainty"]["age"]
        self.assertEqual((a["years_below"], a["years_above"], a["distance_years"]), (2, 0, 2))
        self.assertAlmostEqual(a["share_of_ages_outside"], 2 / 3, places=4)
        self.assertEqual(a["midpoint_distance_years"], 0.5)  # midpoint 7.5 is 0.5 below 8
        a2 = self._ages([10, 14])["range_uncertainty"]["age"]
        self.assertEqual((a2["years_above"], a2["distance_years"]), (3, 3))
        self.assertAlmostEqual(a2["share_of_ages_outside"], 0.75, places=4)

    def test_single_age_and_distance_grows(self):
        d = [self._ages(x)["range_uncertainty"]["age"]["distance_years"] for x in (11, 12, 15, 30)]
        self.assertEqual(d, [0, 1, 4, 19])
        self.assertEqual(self._ages(12)["range_uncertainty"]["age"]["share_of_ages_outside"], 1.0)

    def test_domain_tiers(self):
        tier = lambda s: self._ages([8, 11], s)["range_uncertainty"]["domain"]["tier"]
        self.assertEqual([tier("Fractions"), tier("general science"), tier("History"), tier("chess openings")], [0, 1, 1, 3])

    def test_out_of_range_holes_name_their_builds_not_out_of_scope(self):
        p = plan("d-catalogue-adult-italian")
        h = {x["id"]: x for x in p["holes"]}
        for hid, ref in (("out-of-range-age", "row 48"), ("out-of-range-domain", "facts-paradigm-proxy")):
            self.assertEqual(h[hid]["remedy_class"], "code fix", hid)
            self.assertIn(ref, h[hid]["remedy"])
            self.assertIn("range_uncertainty", h[hid]["what"] + h[hid]["remedy"])
        for name in SPECS:
            self.assertFalse([x["id"] for x in plan(name)["holes"] if x["remedy_class"] == "out of scope"], name)

    def test_report_prints_the_distance(self):
        p = plan("d-catalogue-adult-italian")
        self.assertIn("44 years above", C.as_text(p))


if __name__ == "__main__":
    unittest.main(verbosity=1)
