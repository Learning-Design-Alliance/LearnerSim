"""Unit tests for check_alignment.py. Each asserts an invariant of the checker, not only the worked examples.

    python3 test_check_alignment.py        (or: python3 -m pytest test_check_alignment.py)
"""

from __future__ import annotations

import copy
import unittest

import check_alignment as ca

TABLE = ca.load_table()
MECHS = ca.load_mechanisms()
STATUS = ca.load_status()


def run(pattern, intake, table=TABLE):
    return ca.check(pattern, intake, table=table, mechanisms=MECHS, status=STATUS)


def ids(res):
    return {f["condition"] for f in res["flags"]}


def one_phase(*principles, features=()):
    return {"name": "t", "phases": [{"name": "p", "principles": list(principles), "features": list(features)}]}


class TableIntegrity(unittest.TestCase):
    def test_table_validates(self):
        self.assertEqual(ca.validate(TABLE), [])

    def test_principles_md_is_current(self):
        self.assertEqual(ca.render(TABLE), (ca.HERE / "PRINCIPLES.md").read_text())

    def test_status_table_parsed(self):
        # The parser must find the pattern table, not return an empty dict that would read every check as absent.
        self.assertGreater(len(STATUS), 40)
        self.assertTrue(STATUS["AT3"]["state"].startswith("carried"))

    def test_every_condition_can_fire(self):
        # For each condition, an intake built from its own first values (and its feature) must fire it.
        for p in TABLE["principles"]:
            for c in p.get("boundary_conditions") or []:
                intake = {f: v[0] for f, v in (c.get("when") or {}).items()}
                feats = [c["requires_feature"]] if c.get("requires_feature") else []
                res = run(one_phase(p["id"], features=feats), intake)
                self.assertIn(c["id"], ids(res), f"{p['id']}/{c['id']} never fires")


class Firing(unittest.TestCase):
    def test_expertise_reversal_direction(self):
        # Signed check: advanced learners must flag worked examples as REVERSING, novices must not flag it at all.
        adv = run(one_phase("worked-examples"), {"prior_attainment": "advanced"})
        f = [x for x in adv["flags"] if x["condition"] == "we-expertise-reversal"]
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0]["direction"], "reverses")
        self.assertEqual(f[0]["severity"], "violated")
        self.assertEqual(f[0]["driven_by"], {"prior_attainment": "advanced"})
        nov = run(one_phase("worked-examples"), {"prior_attainment": "novice"})
        self.assertNotIn("we-expertise-reversal", ids(nov))

    def test_feature_is_required(self):
        # The leaderboard condition for children needs a public ranking in a phase that uses the principle.
        without = run(one_phase("competition-leaderboards"), {"age_band": "child_6_11"})
        self.assertNotIn("lb-children-public", ids(without))
        with_ = run(one_phase("competition-leaderboards", features=["public_ranking"]), {"age_band": "child_6_11"})
        self.assertIn("lb-children-public", ids(with_))

    def test_feature_is_phase_scoped(self):
        # A timer on a different phase does not make retrieval timed.
        pat = {"name": "t", "phases": [{"name": "a", "principles": ["retrieval-practice"]},
                                        {"name": "b", "principles": ["competition-leaderboards"], "features": ["timed"]}]}
        res = run(pat, {"anxiety": "high"})
        self.assertNotIn("retrieval-anxiety-timed", ids(res))
        self.assertIn("lb-timed-anxiety", ids(res))

    def test_pattern_level_feature_applies_everywhere(self):
        pat = {"name": "t", "features": ["timed"], "phases": [{"name": "a", "principles": ["retrieval-practice"]}]}
        self.assertIn("retrieval-anxiety-timed", ids(run(pat, {"anxiety": "high"})))

    def test_principle_not_in_pattern_never_flags(self):
        res = run(one_phase("spacing"), {"prior_attainment": "advanced", "age_band": "child_6_11"})
        self.assertTrue(all(f["principle"] == "spacing" for f in res["flags"]))

    def test_yaml_boolean_answers(self):
        # Unquoted yes/no in YAML arrive as booleans; they must match the "yes"/"no" vocabulary.
        res = run(one_phase("interleaving"), {"content_confusable": False})
        self.assertIn("interleave-not-confusable", ids(res))

    def test_word_lists_split_on_confusability(self):
        # The pooled word result comes from kinds that are easy to tell apart; look-alike words are at risk, untested.
        res = run(one_phase("interleaving"), {"content_type": "word_lists", "content_confusable": "yes"})
        flags = {f["condition"]: f for f in res["flags"]}
        self.assertNotIn("interleave-word-lists", flags)
        self.assertEqual(flags["interleave-word-lists-confusable"]["severity"], "at_risk")
        self.assertEqual(flags["interleave-word-lists-confusable"]["evidence_level"], 0)
        res = run(one_phase("interleaving"), {"content_type": "word_lists", "content_confusable": "no"})
        self.assertIn("interleave-word-lists", ids(res))
        self.assertNotIn("interleave-word-lists-confusable", ids(res))

    def test_word_lists_ask_for_confusability(self):
        res = run(one_phase("interleaving"), {"content_type": "word_lists"})
        self.assertFalse({"interleave-word-lists", "interleave-word-lists-confusable"} & ids(res))
        self.assertIn("content_confusable", {a["field"] for a in res["ask_only_what_matters"]})

    def test_interleaved_prose_is_at_risk_not_violated(self):
        res = run(one_phase("interleaving"), {"content_type": "prose"})
        flags = {f["condition"]: f for f in res["flags"]}
        self.assertEqual((flags["interleave-prose"]["severity"], flags["interleave-prose"]["direction"]), ("at_risk", "null"))
        self.assertNotIn("interleave-word-lists", flags)

    def test_fast_fade_flags_novices_only(self):
        # Signed: the quick fade is the risk for novices, never for mixed or advanced learners, and only when declared.
        for prior, features, fires in (("novice", ["fast_fade"], True), ("novice", [], False),
                                       ("mixed", ["fast_fade"], False), ("advanced", ["fast_fade"], False)):
            with self.subTest(prior=prior, features=features):
                res = run(one_phase("fading", features=features), {"prior_attainment": prior})
                self.assertEqual("fade-fast-novice" in ids(res), fires)
                self.assertEqual("fade-advanced" in ids(res), prior == "advanced")
        flag = [f for f in run(one_phase("fading", features=["fast_fade"]), {"prior_attainment": "novice"})["flags"]
                if f["condition"] == "fade-fast-novice"][0]
        self.assertEqual((flag["severity"], flag["direction"], flag["evidence_level"], flag["feature"]),
                         ("at_risk", "shrinks", 1, "fast_fade"))

    def test_fast_fade_is_scoped_to_the_fading_phase(self):
        pat = {"name": "t", "phases": [{"name": "a", "principles": ["fading"]},
                                        {"name": "b", "principles": ["worked-examples"], "features": ["fast_fade"]}]}
        self.assertNotIn("fade-fast-novice", ids(run(pat, {"prior_attainment": "novice"})))

    def test_fast_fade_with_prior_attainment_unknown_is_asked_not_flagged(self):
        res = run(one_phase("fading", features=["fast_fade"]), {})
        self.assertNotIn("fade-fast-novice", ids(res))
        asked = [a for a in res["ask_only_what_matters"] if a["field"] == "prior_attainment"][0]
        self.assertTrue(any("fade-fast-novice" in x for x in asked["would_switch_on"]["novice"]))


class Unknowns(unittest.TestCase):
    def test_unknown_never_fires(self):
        res = run(one_phase("worked-examples"), {"prior_attainment": "unknown"})
        self.assertNotIn("we-expertise-reversal", ids(res))

    def test_ask_list_contains_only_fields_that_change_flags(self):
        res = run(one_phase("worked-examples"), {})
        asked = {a["field"] for a in res["ask_only_what_matters"]}
        self.assertIn("prior_attainment", asked)
        # cohort_size is unknown but no worked-examples condition reads it: it must not be asked.
        self.assertNotIn("cohort_size", asked)
        # Answering the field removes it from the list.
        res2 = run(one_phase("worked-examples"), {"prior_attainment": "novice"})
        self.assertNotIn("prior_attainment", {a["field"] for a in res2["ask_only_what_matters"]})

    def test_ask_list_value_is_right(self):
        res = run(one_phase("worked-examples"), {})
        pa = [a for a in res["ask_only_what_matters"] if a["field"] == "prior_attainment"][0]
        self.assertIn("advanced", pa["would_switch_on"])
        self.assertNotIn("novice", pa["would_switch_on"])

    def test_joint_unknowns_are_asked(self):
        # se-novice-cold needs prior_attainment AND content_type; with both unknown, both must be asked.
        res = run(one_phase("self-explanation"), {})
        asked = {a["field"] for a in res["ask_only_what_matters"]}
        self.assertTrue({"prior_attainment", "content_type"} <= asked)

    def test_above_grade_assumes_novice(self):
        res = run(one_phase("retrieval-practice"), {"content_vs_grade": "above"})
        self.assertIn("retrieval-novice-fail", ids(res))
        self.assertTrue(res["assumptions"])
        self.assertEqual(res["intake_warnings"][0]["check"], "difficulty-mismatch-above")
        # An explicit answer overrides the assumption.
        res2 = run(one_phase("retrieval-practice"), {"content_vs_grade": "above", "prior_attainment": "advanced"})
        self.assertNotIn("retrieval-novice-fail", ids(res2))
        self.assertFalse(res2["assumptions"])

    def test_bad_values_raise(self):
        with self.assertRaises(ValueError):
            run(one_phase("spacing"), {"prior_attainment": "expert"})
        with self.assertRaises(ValueError):
            run(one_phase("spacing"), {"not_a_field": "x"})
        with self.assertRaises(ValueError):
            run(one_phase("not-a-principle"), {})
        with self.assertRaises(ValueError):
            run(one_phase("spacing", features=["not_a_feature"]), {})


class TensionsAndModel(unittest.TestCase):
    def test_tension_needs_both(self):
        self.assertEqual(run(one_phase("mastery-learning"), {})["tensions"], [])
        t = run(one_phase("mastery-learning", "spacing"), {})["tensions"]
        self.assertEqual([(x["a"], x["b"]) for x in t], [("mastery-learning", "spacing")])

    def test_unrepresented_listed(self):
        m = run(one_phase("dual-coding", "spacing"), {})["model"]
        self.assertEqual(m["not_represented"], ["dual-coding"])
        self.assertIn("spacing", m["represented"])

    def test_level_rule(self):
        # Level 2 needs a carried model check; fake one and confirm the rule, then confirm it is 1 on the live files.
        p = copy.deepcopy(TABLE["by_id"]["growth-mindset-messaging"])
        p["model_check"] = ["AT3"]
        self.assertEqual(ca.model_level(p, MECHS, STATUS)["level"], 2)
        self.assertEqual(ca.model_level(TABLE["by_id"]["growth-mindset-messaging"], MECHS, STATUS)["level"], 1)

    def test_catalogue_pattern(self):
        res = run({"catalogue": "Game-Based Mastery Learning (e.g., Duolingo Pattern)"}, {"age_band": "child_6_11"})
        self.assertIn("mastery-learning", res["principles"])
        self.assertIn(("mastery-learning", "spacing"), {(t["a"], t["b"]) for t in res["tensions"]})


class WorkedExamples(unittest.TestCase):
    def setUp(self):
        import yaml
        self.ex = {}
        for name in ca.EXAMPLES:
            with open(ca.HERE / "examples" / f"{name}.yaml") as fh:
                e = yaml.safe_load(fh)
            self.ex[name] = run(e["pattern"], e["intake"])

    def test_third_graders(self):
        r = self.ex["third-graders-leaderboard"]
        self.assertIn("lb-children-public", ids(r))
        self.assertIn("retrieval-novice-fail", ids(r))
        asked = {a["field"] for a in r["ask_only_what_matters"]}
        self.assertTrue({"anxiety", "motivation_orientation"} <= asked)

    def test_adults(self):
        r = self.ex["adults-timed-retrieval"]
        self.assertTrue({"lb-intrinsic", "interleave-word-lists", "spacing-learner-order"} <= ids(r))
        self.assertEqual([a["field"] for a in r["ask_only_what_matters"]], ["anxiety"])

    def test_mixed_class(self):
        r = self.ex["mixed-class-worked-examples"]
        self.assertTrue({"we-mixed-class", "interleave-no-delayed-check"} <= ids(r))
        self.assertNotIn("we-expertise-reversal", ids(r))
        self.assertEqual(r["model"]["not_represented"], ["self-explanation"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
