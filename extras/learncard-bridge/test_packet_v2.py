"""Tests for spec 0.2 packets (packet_v2.py), run with: python3 -m unittest -v"""
import copy
import io
import json
import os
import unittest
from contextlib import redirect_stdout

import bridge
import packet_v2 as v2

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, "fixtures", f"dana-v2-{name}.json"), encoding="utf-8") as f:
        return json.load(f)


def ids(claims):
    return [c["id"] for c in claims]


def claim(p, cid):
    return next(c for c in p["claims"] if c["id"] == cid)


def submission(p):
    return next(e for e in p["evidence"] if e["kind"] == "submission")


class Fixtures(unittest.TestCase):
    def test_all_fixtures_valid(self):
        for n in ("certificate", "two-skills", "iam-not-yet", "cloud-not-yet"):
            self.assertEqual(v2.validate(load(n)), [], n)

    def test_certificate_packet_issues_three_skills_and_the_certificate(self):
        self.assertEqual(ids(v2.issuable(load("certificate"))), ["skill:netsec", "skill:cloud", "skill:iam", "certificate"])

    def test_learner_chooses_which_skills(self):
        self.assertEqual(ids(v2.issuable(load("two-skills"))), ["skill:netsec", "skill:iam"])

    def test_unmet_criterion_means_no_iam_skill_and_no_certificate(self):
        self.assertEqual(ids(v2.issuable(load("iam-not-yet"))), ["skill:netsec", "skill:cloud"])

    def test_estimates_never_issued(self):
        for c in v2.issuable(load("certificate")):
            self.assertEqual(c["declarationType"], "issuer-attested")


class Tampering(unittest.TestCase):
    def assertInvalid(self, p, fragment):
        errs = v2.validate(p)
        self.assertTrue(any(fragment in e for e in errs), errs)
        self.assertEqual(v2.issuable(p), [])

    def test_learner_text_in_submission_rejected(self):
        p = load("certificate")
        submission(p)["text"] = "my answer"
        self.assertInvalid(p, "outside the allowed set")

    def test_extra_field_in_evaluation_rejected(self):
        p = load("certificate")
        submission(p)["evaluation"]["feedback"] = "Nice work, Dana"
        self.assertInvalid(p, "evaluation.feedback")

    def test_flipped_criterion_without_claim_change_rejected(self):
        p = load("certificate")
        submission(p)["evaluation"]["criteria"][1]["met"] = False
        self.assertInvalid(p, "required criteria not met")

    def test_missing_digest_rejected(self):
        p = load("certificate")
        submission(p)["digest"] = None
        self.assertInvalid(p, "digest")

    def test_wrong_rubric_rejected(self):
        p = load("certificate")
        submission(p)["evaluation"]["rubric"] = "iam-access-review@0"
        self.assertInvalid(p, "graded against rubric")

    def test_evaluator_outside_policy_rejected(self):
        p = load("certificate")
        submission(p)["evaluation"]["evaluator"] = "self-assessment"
        claim(p, "skill:iam")["evaluator"] = "self-assessment"
        self.assertInvalid(p, "policy")

    def test_inflated_item_score_rejected(self):
        p = load("certificate")
        c = claim(p, "skill:cloud")
        c["result"].update(correct=4, score=1.0)
        c["statement"] = "Answered 4 of 4 proof items correctly (score 1.00; cut score 0.75)."
        self.assertInvalid(p, "the evidence gives")

    def test_uncited_number_in_statement_rejected(self):
        p = load("certificate")
        claim(p, "skill:iam")["statement"] = "Met 3 of 3 rubric criteria, top 5 percent."
        self.assertInvalid(p, "statement prints 5")

    def test_certificate_without_a_skill_rejected(self):
        p = load("iam-not-yet")
        p["claims"].append(copy.deepcopy(claim(load("certificate"), "certificate")))
        self.assertInvalid(p, "skill:iam is not in the packet")

    def test_certificate_on_invalid_skill_rejected(self):
        p = load("certificate")
        claim(p, "skill:netsec")["cites"] = ["ns-q-vpn"]
        errs = v2.validate(p)
        self.assertTrue(any("certificate: required skill claim skill:netsec is not valid" in e for e in errs), errs)

    def test_estimate_relabelled_attested_rejected(self):
        p = load("certificate")
        claim(p, "estimate:iam")["declarationType"] = "issuer-attested"
        self.assertInvalid(p, "model-inferred")


class Credentials(unittest.TestCase):
    def setUp(self):
        self.p = load("certificate")
        self.creds = {c["id"]: v2.to_ob3(self.p, c, "did:web:x", "X") for c in v2.issuable(self.p)}

    def test_written_skill_has_rubric_results_and_digest(self):
        cred = self.creds["skill:iam"]
        ach = cred["credentialSubject"]["achievement"]
        self.assertEqual(ach["achievementType"], "Competency")
        self.assertEqual(len(ach["resultDescriptions"]), 3)
        levels = [r["achievedLevel"] for r in cred["credentialSubject"]["result"]]
        self.assertTrue(all(l.endswith(":met") for l in levels))
        sub = submission(self.p)
        self.assertEqual(cred["evidence"][0]["id"], sub["evidenceId"])
        self.assertTrue(cred["relatedResource"][0]["digestSRI"].startswith("sha256-"))
        self.assertNotIn("text", json.dumps(cred["evidence"]).lower().replace("context", ""))

    def test_item_skill_reports_score(self):
        self.assertEqual(self.creds["skill:cloud"]["credentialSubject"]["result"][0]["value"], "0.75")

    def test_test_mode_credentials_labelled(self):
        self.assertTrue(all(c["name"].endswith("(test)") for c in self.creds.values()))

    def test_certificate(self):
        ach = self.creds["certificate"]["credentialSubject"]["achievement"]
        self.assertEqual(ach["achievementType"], "Certificate")
        self.assertEqual(len(self.creds["certificate"]["evidence"]), 3)

    def test_estimate_refused(self):
        with self.assertRaises(ValueError):
            bridge.to_ob3(self.p, claim(self.p, "estimate:iam"), "did:web:x", "X")


class Cli(unittest.TestCase):
    def run_cli(self, *argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = bridge.main(list(argv))
        return rc, buf.getvalue()

    def test_dry_run_send_four_requests(self):
        path = os.path.join(HERE, "fixtures", "dana-v2-certificate.json")
        rc, out = self.run_cli("send", path, "--recipient", "learner@example.org", "--issuer-profile", "hcp-demo-u")
        self.assertEqual(rc, 0)
        self.assertEqual(out.count("DRY RUN"), 4)

    def test_test_mode_packet_refused_for_production(self):
        path = os.path.join(HERE, "fixtures", "dana-v2-certificate.json")
        rc, out = self.run_cli("send", path, "--recipient", "learner@example.org", "--issuer-profile", "hcp-demo-u",
                               "--production")
        self.assertEqual(rc, 2)
        self.assertIn("test mode", out)
        self.assertNotIn("DRY RUN", out)

    def test_tampered_packet_exits_1(self):
        p = load("certificate")
        submission(p)["evaluation"]["criteria"][0]["met"] = False
        path = os.path.join(HERE, "fixtures", "_tmp_v2.json")
        try:
            with open(path, "w") as f:
                json.dump(p, f)
            rc, out = self.run_cli("validate", path)
        finally:
            os.remove(path)
        self.assertEqual(rc, 1)
        self.assertIn("INVALID", out)


if __name__ == "__main__":
    unittest.main()
