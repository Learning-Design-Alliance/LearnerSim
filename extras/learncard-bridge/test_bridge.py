"""Tests for bridge.py. Run from this folder: python3 -m unittest test_bridge -v

The fixtures were made by the course's own packet builder (fixtures/make_fixtures.mts), so a pass
here means the Lazuli course and this validator agree on the packet.
"""
import copy
import json
import pathlib
import unittest

import bridge

HERE = pathlib.Path(__file__).parent


def load(name):
    return json.loads((HERE / "fixtures" / f"{name}.json").read_text())


def claim(packet, cid):
    return next(c for c in packet["claims"] if c["id"] == cid)


class Fixtures(unittest.TestCase):
    def test_pass_is_valid_and_issues_one_credential(self):
        p = load("dana-pass")
        self.assertEqual(bridge.validate(p), [])
        self.assertEqual([c["id"] for c in bridge.issuable(p)], ["claim-demonstrated"])

    def test_not_yet_is_valid_and_issues_nothing(self):
        p = load("dana-not-yet")
        self.assertEqual(bridge.validate(p), [])
        self.assertEqual(bridge.issuable(p), [])
        self.assertEqual([c["declarationType"] for c in p["claims"]], ["model-inferred"])

    def test_incomplete_is_valid_and_issues_nothing(self):
        p = load("dana-incomplete")
        self.assertEqual(bridge.validate(p), [])
        self.assertEqual(bridge.issuable(p), [])


class Tampering(unittest.TestCase):
    """Each edit a learner (or a bug) could make to the packet is caught."""

    def setUp(self):
        self.p = copy.deepcopy(load("dana-pass"))

    def broken(self):
        errs = bridge.validate(self.p)
        self.assertTrue(errs, "expected the packet to be refused")
        self.assertEqual(bridge.issuable(self.p), [])
        return " | ".join(errs)

    def test_inflated_score(self):
        r = claim(self.p, "claim-demonstrated")["result"]
        r["correct"], r["score"] = 6, 1.0
        self.assertIn("the evidence gives", self.broken())

    def test_flipped_evidence(self):
        for e in self.p["evidence"][:2]:
            e["correct"] = False
        self.assertIn("below the cut score", self.broken())

    def test_cherry_picked_items(self):
        c = claim(self.p, "claim-demonstrated")
        c["cites"] = c["cites"][:5]
        self.assertIn("must cite every item", self.broken())

    def test_uncited_number_in_statement(self):
        claim(self.p, "claim-demonstrated")["statement"] = "Answered 6 of 6 items correctly (score 1.00)."
        self.assertIn("none of the claim's result values", self.broken())

    def test_learner_text_in_evidence(self):
        self.p["evidence"][0]["note"] = "anything the learner typed"
        self.assertIn("outside the allowed set", self.broken())

    def test_evidence_for_another_goal(self):
        self.p["evidence"][0]["goalId"] = "netsec"
        self.assertIn("not the competency's goal", self.broken())

    def test_estimate_relabelled_as_attested(self):
        p = copy.deepcopy(load("dana-not-yet"))
        claim(p, "claim-estimate")["declarationType"] = "issuer-attested"
        self.assertTrue(bridge.validate(p))
        self.assertEqual(bridge.issuable(p), [])

    def test_estimate_without_expiry(self):
        del claim(self.p, "claim-estimate")["validUntil"]
        self.assertIn("expires", self.broken())

    def test_unknown_spec(self):
        self.p["spec"] = "hcp-demo/claim-packet/9"
        self.assertIn("expected", self.broken())


class Credential(unittest.TestCase):
    def test_ob3_shape(self):
        p = load("dana-pass")
        vc = bridge.to_ob3(p, claim(p, "claim-demonstrated"))
        self.assertEqual(vc["type"], ["VerifiableCredential", "OpenBadgeCredential"])
        self.assertEqual(vc["@context"][1], "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json")
        ach = vc["credentialSubject"]["achievement"]
        self.assertEqual(ach["id"], p["competency"]["id"])
        self.assertEqual(ach["achievementType"], "Competency")
        self.assertEqual(vc["credentialSubject"]["result"][0]["value"], "0.83")
        self.assertNotIn("proof", vc)  # unsigned: LearnCard's signing authority signs it
        self.assertEqual(ach["criteria"]["narrative"],
                         "Overall score at or above 0.75 across all 6 items of iam-check-v1, one attempt per item.")

    def test_estimate_never_becomes_a_credential(self):
        p = load("dana-pass")
        with self.assertRaises(ValueError):
            bridge.to_ob3(p, claim(p, "claim-estimate"))

    def test_inbox_body(self):
        p = load("dana-pass")
        vc = bridge.to_ob3(p, claim(p, "claim-demonstrated"))
        body = bridge.inbox_request(vc, "dana@example.org", suppress=True, webhook_url=None)
        self.assertEqual(body["recipient"], {"type": "email", "value": "dana@example.org"})
        self.assertTrue(body["configuration"]["delivery"]["suppress"])
        self.assertEqual(bridge.inbox_request(vc, "did:key:z6Mk", True, None)["recipient"]["type"], "did")


class Signing(unittest.TestCase):
    """The issuer is the university's profile; the signer is whoever is registered on it."""

    def test_profile_did(self):
        self.assertEqual(bridge.profile_did("hcp-demo-university"),
                         "did:web:staging.network.learncard.com:users:hcp-demo-university")
        self.assertEqual(bridge.profile_did("x1", "production"), "did:web:network.learncard.com:users:x1")
        with self.assertRaises(ValueError):
            bridge.profile_did("Bad Name")

    def test_registered_signer_goes_in_the_request(self):
        p = load("dana-pass")
        vc = bridge.to_ob3(p, claim(p, "claim-demonstrated"), bridge.profile_did("hcp-demo-university"))
        signer = bridge.parse_signer("lazuli-for-university=https://signer.lazuli.example/vc-api/issue")
        body = bridge.inbox_request(vc, "dana@example.org", True, None, signer=signer)
        self.assertEqual(body["configuration"]["signingAuthority"],
                         {"name": "lazuli-for-university", "endpoint": "https://signer.lazuli.example/vc-api/issue"})
        self.assertEqual(body["credential"]["issuer"]["id"],
                         "did:web:staging.network.learncard.com:users:hcp-demo-university")
        self.assertNotIn("proof", body["credential"])

    def test_no_signer_means_the_profile_primary(self):
        self.assertIsNone(bridge.parse_signer(None))
        p = load("dana-pass")
        vc = bridge.to_ob3(p, claim(p, "claim-demonstrated"))
        self.assertNotIn("signingAuthority", bridge.inbox_request(vc, "a@b.org", True, None)["configuration"])

    def test_signer_must_be_https(self):
        for bad in ("lazuli", "=https://x", "lazuli=http://x"):
            with self.assertRaises(ValueError):
                bridge.parse_signer(bad)


class Cli(unittest.TestCase):
    def test_send_without_flag_is_a_dry_run(self):
        # No --send and no token: prints the request and returns 0 without touching the network.
        rc = bridge.main(["send", str(HERE / "fixtures" / "dana-pass.json"), "--recipient", "dana@example.org",
                          "--issuer-profile", "hcp-demo-university"])
        self.assertEqual(rc, 0)

    def test_bad_signer_is_a_usage_error(self):
        rc = bridge.main(["send", str(HERE / "fixtures" / "dana-pass.json"), "--recipient", "dana@example.org",
                          "--issuer-profile", "hcp-demo-university", "--signer", "lazuli=http://insecure"])
        self.assertEqual(rc, 2)

    def test_not_yet_refuses_to_build(self):
        self.assertEqual(bridge.main(["build", str(HERE / "fixtures" / "dana-not-yet.json")]), 1)


if __name__ == "__main__":
    unittest.main()
