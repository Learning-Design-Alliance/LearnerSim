"""Tests for the university's signing settings (org_signing.py), run with: python3 -m unittest -v"""
import copy
import io
import json
import os
import unittest
from contextlib import redirect_stdout

import bridge
import org_signing as org

HERE = os.path.dirname(os.path.abspath(__file__))
DID = "did:web:staging.network.learncard.com:users:hcp-demo-university"
SIGNER_VM = DID + "#hcp-demo-signer"


def read(*parts):
    with open(os.path.join(HERE, *parts), encoding="utf-8") as f:
        return json.load(f)


def settings():
    return read("orgs", "hcp-demo-university.staging.json")


def doc():
    return read("fixtures", "did-hcp-demo-university.staging.json")


def resolver(d):
    return lambda did: copy.deepcopy(d)


class Settings(unittest.TestCase):
    def test_example_settings_valid(self):
        self.assertEqual(org.settings_errors(settings()), [])

    def test_token_in_settings_rejected(self):
        s = settings()
        s["learncard"]["token"] = "secret"
        self.assertTrue(any("must not hold a token" in e for e in org.settings_errors(s)))

    def test_http_endpoint_rejected(self):
        s = settings()
        s["signer"]["endpoint"] = "http://signer.example/issue"
        self.assertTrue(any("https" in e for e in org.settings_errors(s)))

    def test_did_web_url(self):
        self.assertEqual(org.did_web_url(DID), "https://staging.network.learncard.com/users/hcp-demo-university/did.json")
        self.assertEqual(org.did_web_url("did:web:signer.example"), "https://signer.example/.well-known/did.json")


class VerifySigner(unittest.TestCase):
    def test_verified_by_key(self):
        r = org.verify_signer(settings(), resolver(doc()))
        self.assertEqual((r["status"], r["verificationMethod"]), ("verified", SIGNER_VM))

    def test_verified_by_name(self):
        s = settings()
        del s["signer"]["publicKeyMultibase"]
        self.assertEqual(org.verify_signer(s, resolver(doc()))["status"], "verified")

    def test_registration_removed(self):
        d = doc()
        d["assertionMethod"] = [x for x in d["assertionMethod"] if x != SIGNER_VM]
        self.assertEqual(org.verify_signer(settings(), resolver(d))["status"], "not-authorized")

    def test_key_rotated_without_telling_lazuli(self):
        s = settings()
        s["signer"]["publicKeyMultibase"] = "z6MkSomeOtherKeyThatLazuliHolds"
        self.assertEqual(org.verify_signer(s, resolver(doc()))["status"], "key-mismatch")

    def test_signer_never_registered(self):
        s = settings()
        s["signer"] = {"name": "lazuli-for-university", "endpoint": None}
        self.assertEqual(org.verify_signer(s, resolver(doc()))["status"], "not-found")

    def test_unresolvable(self):
        def fail(did):
            raise OSError("network down")
        self.assertEqual(org.verify_signer(settings(), fail)["status"], "error")

    def test_wrong_document(self):
        d = doc()
        d["id"] = "did:web:evil.example"
        self.assertEqual(org.verify_signer(settings(), resolver(d))["status"], "error")


class Credential(unittest.TestCase):
    def cred(self, vm=SIGNER_VM, issuer=DID):
        return {"issuer": issuer, "proof": {"type": "DataIntegrityProof", "cryptosuite": "eddsa-rdfc-2022",
                                           "proofPurpose": "assertionMethod", "verificationMethod": vm}}

    def test_signed_by_authorized_key(self):
        self.assertEqual(org.check_credential(settings(), self.cred(), resolver(doc())), [])

    def test_signed_by_unlisted_key(self):
        errs = org.check_credential(settings(), self.cred(vm="did:key:z6MkX#z6MkX"), resolver(doc()))
        self.assertTrue(any("not one the university authorizes" in e for e in errs))

    def test_other_issuer(self):
        errs = org.check_credential(settings(), self.cred(issuer="did:web:elsewhere.example"), resolver(doc()))
        self.assertTrue(any("issuer is" in e for e in errs))

    def test_unsigned(self):
        self.assertIn("no proof: the credential is unsigned", org.check_credential(settings(), {"issuer": DID}, resolver(doc())))


class Policy(unittest.TestCase):
    def setUp(self):
        self.p = read("fixtures", "dana-v2-certificate.json")
        self.claims = bridge.issuable(self.p)

    def test_allowed(self):
        self.assertEqual(org.policy_errors(settings(), self.p, self.claims, "staging"), [])

    def test_course_not_allowed(self):
        s = settings()
        s["policy"]["courses"] = ["another-course"]
        self.assertTrue(any("course" in e for e in org.policy_errors(s, self.p, self.claims, "staging")))

    def test_production_not_allowed(self):
        self.assertTrue(any("production" in e for e in org.policy_errors(settings(), self.p, self.claims, "production")))

    def test_certificates_not_allowed(self):
        s = settings()
        s["policy"]["claimKinds"] = ["skill"]
        errs = org.policy_errors(s, self.p, self.claims, "staging")
        self.assertEqual(errs, ["certificate: the university does not issue certificate credentials through Lazuli"])

    def test_ai_grading_not_allowed_for_skills(self):
        s = settings()
        s["policy"]["evaluators"]["skill"] = ["key", "human"]
        errs = org.policy_errors(s, self.p, self.claims, "staging")
        self.assertEqual(errs, ["skill:iam: evaluator 'ai-rubric' may not back a skill credential for this university"])

    def test_test_mode_not_allowed(self):
        s = settings()
        s["policy"]["allowTestMode"] = False
        self.assertTrue(any("test-mode" in e for e in org.policy_errors(s, self.p, self.claims, "staging")))

    def test_first_course_packet_allowed(self):
        p = read("fixtures", "dana-pass.json")
        self.assertEqual(org.policy_errors(settings(), p, bridge.issuable(p), "staging"), [])


class BridgeSend(unittest.TestCase):
    def run_send(self, d, settings_path=None, *extra):
        saved = bridge.RESOLVER
        bridge.RESOLVER = resolver(d)
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = bridge.main(["send", os.path.join(HERE, "fixtures", "dana-v2-certificate.json"),
                                  "--recipient", "learner@example.org", "--org-settings",
                                  settings_path or os.path.join(HERE, "orgs", "hcp-demo-university.staging.json"), *extra])
        finally:
            bridge.RESOLVER = saved
        return rc, buf.getvalue()

    def test_dry_run_with_verified_signer(self):
        rc, out = self.run_send(doc())
        self.assertEqual(rc, 0)
        self.assertIn("signer check: verified", out)
        self.assertEqual(out.count("DRY RUN"), 4)
        self.assertIn('"name": "University (synthetic, HCP demo)"', out)

    def test_refused_when_registration_removed(self):
        d = doc()
        d["assertionMethod"] = []
        rc, out = self.run_send(d)
        self.assertEqual(rc, 1)
        self.assertIn("has not authorized this signer", out)
        self.assertNotIn("DRY RUN", out)

    def test_refused_by_policy_before_any_check(self):
        s = settings()
        s["policy"]["claimKinds"] = ["skill"]
        path = os.path.join(HERE, "orgs", "_tmp.json")
        try:
            with open(path, "w") as f:
                json.dump(s, f)
            rc, out = self.run_send(doc(), path)
        finally:
            os.remove(path)
        self.assertEqual(rc, 1)
        self.assertIn("refused by the university's policy", out)
        self.assertNotIn("signer check", out)


if __name__ == "__main__":
    unittest.main()
