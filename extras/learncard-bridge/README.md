# Lazuli → claim validation → LearnCard (HCP learner-continuity demo, first pass)

**Asked.** A first-pass demo for the OLI grant's learner-continuity storyboard
(<https://xd2164.github.io/hcp-learner-continuity/storyboard/>): a learner shows a competency in a
Lazuli course, the resulting claims are validated, and only what the evidence supports reaches the
learner's LearnCard as a credential. Start simple; adaptive assessment and an MCP-hosted version
come later.

**Synthetic throughout.** Dana and every value here are invented. Nothing reads learner data.

## The story it shows

The storyboard's stage 2 says *an estimate is never a credential*. Its sharpest example is Dana's
**identity and access management** (IAM): model estimate 0.91 from 8 observations, but no
credential, so it is "likely known, not proven". This demo is the step that can change that:

```
Lazuli course ──claim packet──▶ bridge.py ──OBv3 (unsigned)──▶ LearnCard  POST /api/inbox/issue
 6-item IAM check               validates every claim             signing authority signs on claim
 one attempt each               attested claim → credential
 learner consents to export     model estimate → held back
```

| claim in the packet | declarationType | what the bridge does |
|---|---|---|
| *Demonstrated*: present only if all 6 items are answered and 5 or more are correct (score ≥ 0.75) | `issuer-attested` | recomputes it from the cited evidence, then builds an Open Badges 3.0 credential and sends it to the inbox |
| *Estimate*: the platform's mastery estimate for the goal | `model-inferred` | validates it, never issues it. In a later phase it becomes an HCP context entry |

## The pieces

**The Lazuli course** (draft, not published): *HCP demo: Identity and access management check (Dana)*.
- Editor: <https://lazuli.design/orgs/q39kbvtg/courses/4d228750-7842-4595-9cc2-ea38efd97e67>
- Three lessons: *Where Dana Stands* (the storyboard's likely-versus-proven gap); the six-item check
  (one attempt per item, each item tagged to the `iam` goal, with feedback on every option); *Your Claim
  Packet* (shows the claims, and with the learner's consent shows the packet JSON to copy or
  download).
- Its platform certificate and AI tutor are off: here the credential goes through LearnCard, and a
  one-attempt check that leads to a credential should not have a chat beside it.
- `lazuli-course/src/` is a snapshot of the files written for this demo (the rest is the stock
  Lazuli scaffold). The live copy is in Lazuli; refresh this snapshot when the course changes.

**The claim packet**, spec `hcp-demo/claim-packet/0.1` (`fixtures/dana-pass.json`). It holds item
ids, true/false correctness, times and claims. It holds no name, email or text the learner typed. The
recipient is given at send time.

**`bridge.py`** (standard library only):

```bash
python3 bridge.py validate fixtures/dana-pass.json
```

```bash
python3 bridge.py build fixtures/dana-pass.json
```

```bash
python3 bridge.py send fixtures/dana-pass.json --recipient you@example.org --issuer-profile hcp-demo-university
```

`send` is a dry run unless `--send` is given. It targets **staging**
(`https://staging.network.learncard.com/api`) unless `--production` is given. It asks LearnCard not
to email the claim link (`delivery.suppress`) unless `--no-suppress` is given. A real send reads
`LEARNCARD_API_TOKEN` (scope `inbox:write`, made in the staging app's Developer Tools; production
tokens fail on staging).

**Evidence and evaluations** (`EVIDENCE.md`): how submitted work and AI or human grading could connect to a credential, and who decides what.

**Who signs** (`SIGNING.md`): the university is the issuer and **Lazuli signs on its behalf**, as a
signing authority registered on the university's LearnCard profile. The bridge sets `issuer` to the
profile's did:web and names the signer per request (`--signer NAME=URL`). Until Lazuli's endpoint
exists, the profile's LearnCard-hosted signer stands in. `staging/org.yaml` defines the synthetic
staging issuer.

## Claim validation

These rules carry over the LearnerSim certainty board's rule (`model/certainty/certainty.py`): no
number reaches the page uncited.

| rule | refuses |
|---|---|
| R2 evidence is `itemId`, `goalId`, `correct`, `answeredAt` only | learner text, or extra fields, in the evidence |
| R3 every claim cites evidence present in the packet | a claim resting on nothing, or on items that aren't there |
| R4 cited evidence is for the packet's competency and goal | evidence borrowed from another competency |
| R5 an attested claim cites **every** item, and its `correct`/`total`/`score`/`cutScore` equal what the evidence gives, at or above the cut | inflated scores, flipped answers, cherry-picked items |
| R6 an estimate names its model and its expiry | estimates that never go stale |
| R7 every number in a claim's `statement` is one of that claim's result values as printed | "6 of 6" written over 5-of-6 evidence |
| `to_ob3` builds only from issuer-attested claims in a valid packet | an estimate relabelled, or passed directly, becoming a credential |

`python3 -m unittest test_bridge -v` runs 23 tests: the three course-built fixtures (pass, not yet,
incomplete) nine tampered packets, and the issuer and signer settings. The fixtures are produced by the course's own `buildPacket`
(`node --experimental-strip-types --no-warnings fixtures/make_fixtures.mts fixtures`), so the course
and the validator are tested against the same packet.

## Version 2: three skills, an AI-graded proof, a certificate (spec 0.2)

Lazuli course **HCP demo: Cloud Security Foundations (skills to LearnCard)**, course id
`13bdb6e8-e6f0-478b-81fc-e6177d494db4`; snapshot in `lazuli-course-v2/src/`. For each skill,
practice (retries allowed) moves Lazuli's mastery estimate. Once the goal reads secure, or all
practice is currently correct, the proof unlocks. Network security and cloud have four
one-attempt items each, with a cut score of 0.75. Identity and access is a written access review,
graded by AI against a three-criterion rubric with every criterion required and two attempts.
The last lesson lets the learner pick which proven skills to add to LearnCard. Once all three are
proven, they can also add the **Cloud Security Foundations** certificate. The course then gives
them the packet.

`packet_v2.py` validates spec 0.2, and `bridge.py` hands 0.2 packets to it. New rules:
- R8: a written proof needs every required criterion met, and a SHA-256 digest of the answer.
  The answer itself never leaves the course.
- R9: the evaluator kind must be one the university's policy allows.
- R10: a certificate needs every skill it requires, and each of those skill claims must be valid.

Each skill becomes a Competency credential. An AI-graded skill carries per-criterion rubric
results, plus the submission's id and digest (`relatedResource.digestSRI`). The certificate
becomes a Certificate credential that lists its skills as evidence.

```
python3 bridge.py validate fixtures/dana-v2-certificate.json
python3 bridge.py send fixtures/dana-v2-certificate.json --recipient you@example.org --issuer-profile hcp-demo-university
```

Fixtures come from the course's own `buildPacket`:
`node --experimental-strip-types --no-warnings fixtures/make_fixtures_v2.mts fixtures`.
`python3 -m unittest -v` runs all 71 tests (25 of them for the signing settings). The 23 tests for 0.2 cover the four fixtures, eleven
tamperings, the credential shapes, test mode and the CLI. Test mode: requests from the course's
test runs carry `testMode: true`; their credentials are named "(test)" and production sends are refused.

ADMIN-SIGNING.md specifies the admin panel where a university authorizes Lazuli to sign for it
(question 1). `org_signing.py` implements its checks: the university's signing settings
(`orgs/*.json`, no secrets), a live check that the signer's key is allowed to sign in the
university's DID document, a check of a signed credential, and the university's policy.
`bridge.py send --org-settings orgs/hcp-demo-university.staging.json` applies the policy, checks
the signer live, and only then sends. A clickable prototype of the panel:
https://claude.ai/artifact/WtLGtHUGaHons7sExvNLNv (private until shared).

INTEGRATION.md answers the nine questions from the first review: org authorization, test runs,
webhooks, ConsentFlow, xAPI, a LearnCard app, pathways, refresh, and a Lazuli wallet.
LEARNCARD.md maps LearnCard's features, says what a "pathway" means here, and says which features
we'd use next.

## What this first pass does not do (stated plainly)

- **The packet is learner-carried, so the bridge cannot detect a self-consistent forgery.** R5 and
  R7 catch edits that leave the packet inconsistent, but someone who rewrites the evidence and the
  claims together passes. The fix is the signing model in `SIGNING.md`: Lazuli signs only after
  checking the credential against its own evidence, so a forged packet gets no signature.
- **Not yet run against LearnCard.** The staging host answers (`401` without a token), but nothing
  has been issued. Three things to confirm on the first real send: (1) whether the signing
  authority overwrites `issuer.id` (it is a placeholder, `--issuer-did` sets it); (2) whether
  leaving `credentialSubject.id` empty is right for inbox issuance (we expect LearnCard to bind the
  recipient on claim); (3) the response shape.
- The competency id (`https://osn.example/rsd/...`) is the storyboard's placeholder, not a real RSD.
- The six items are written for the demo and are not calibrated.
- The estimate is Lazuli's goal mastery (Beta-Bernoulli), not the partner inference engine's P(Known).

## Next steps, in order

1. **Real send on staging.** Apply `staging/org.yaml`, then run
   `send --send --issuer-profile hcp-demo-university --recipient <your email>` and check the credential in `https://staging.learncard.ai`.
2. **Lazuli as the signer** (`SIGNING.md`): Lazuli's VC-API `/issue` endpoint, registered on the
   university's profile, checks its own evidence before it signs.
3. **Estimates into HCP context**, with no credential: write `claim-estimate` as a
   `model-inferred` context entry (the storyboard's stage 2 entry shape).
4. **Phase 2, adaptive assessment.** Choose items by the current estimate and stop when the
   estimate is confident. LearnerSim's simulated learners can test the stopping rule before real learners see it.
5. **Lazuli MCP / Claude Code app version.** The same check and packet, run through the Lazuli MCP
   tools, with the bridge exposed as a tool.
