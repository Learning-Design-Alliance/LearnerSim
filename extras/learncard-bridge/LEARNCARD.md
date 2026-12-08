# What LearnCard can do, and what we'd use for the HCP demo

This is a map of the LearnCard Network's features, read against the HCP learner-continuity
storyboard. It is based on docs.learncard.com and the LearnCard repository as of December 2026,
plus what we saw on staging (SIGNING.md). Where we haven't confirmed something on staging, this
says so.

## The short answer on pathways

**Corrected 8 December:** LearnCard has no pathway *engine*, but it does model a pathway as a
credential: an OBv3 credential with `achievementType: "LearningProgram"` and a progress result such
as "6 of 6" (docs, *Building verifiable credentials*, example 6). INTEGRATION.md section 7 has the
model we propose. What follows still holds: LearnCard does not sequence or gate learning.

So in this design, **the pathway lives in Lazuli**: goals, their order, the readiness gate, and
which proofs open next. LearnCard only sees the **milestones** of a pathway, as credentials:

```
Lazuli pathway (sequence, gates, adaptivity)        LearnCard (what the learner keeps)
-----------------------------------------------      ------------------------------------
practice  -> estimate (model-inferred, stays here)
proof     -> skill claim (issuer-attested)    ---->  Competency credential  (one per skill)
all skills proven -> certificate claim        ---->  Certificate credential (rests on the skills)
```

A pathway in LearnCard terms is therefore a **credential that names its parts**. In OBv3 that can
be done two ways:

1. **Evidence links (what we do now).** The certificate's `evidence` lists each skill and its
   statement (packet_v2.py `to_ob3`). It is easy to read, but a machine can't follow it to the
   skill credentials.
2. **Achievement alignment / related credentials (the next step).** The certificate's achievement
   lists the skill achievement ids in `alignment` (or `related`). A verifier, an employer's system
   or the next course can then check "the holder has all three". This also needs stable skill
   ids, and LearnCard skill frameworks give us those (below).

What a pathway is *for* in the storyboard: the learner carries progress from one provider to the
next. The next provider reads the skill credentials, by consent (ConsentFlow), and skips or adapts
what's already proven. Phase 2 (adaptive assessment) is where this matters. A credential is a
pass/fail fact; the model-inferred estimate can travel as *context* with an expiry, never as a
credential (EVIDENCE.md).

## The feature map

| Feature | What it is | Use for HCP | When |
|---|---|---|---|
| **Universal Inbox** (`POST /inbox/issue`) | Send a credential to an email, phone or DID; it's signed at claim time | How the bridge delivers today (staging, proven) | Now |
| **Signing authorities** | A profile names who may sign for it: LearnCard-hosted, or an external VC-API `/issue` endpoint | **Lazuli signing for the university.** The registered key shows up in the issuer's did:web `assertionMethod`, so a verifier can see the delegation | Now (hosted); Lazuli endpoint next |
| **Trust registry** | A list of known issuers (PR to the LearnCard repo) | Removes "Unknown Issuer" on the university's credentials | Before any real pilot |
| **ConsentFlow contracts** | The learner consents once to a contract; the issuer can then write credentials to them (`writeCredentialToContract`), and readers can request data | **The real "Add to LearnCard" button**: consent in the course, then Lazuli's server writes credentials without a copy-paste step. The same mechanism lets the next provider *read* skills | Phase 1b |
| **Autoboosts** | Credentials a contract issues automatically on consent | A "started the pathway" credential, or enrollment | Optional |
| **Boosts and claim links** | Templates for credentials; `generateBoostClaimLink` with TTL and use limits | A cohort link for an event or a workshop. Not for skills: those must be earned one learner at a time | Optional |
| **Partner Connect (embedded apps)** | A partner app runs inside the LearnCard wallet with consented data access | A Lazuli course or a "what's next" view opened from the wallet. Pairs with a Claude/MCP version later | Phase 3 |
| **Skill frameworks** (OpenSALT/CASE import, align-skills) | Skills as first-class objects, aligned to credentials | Stable ids for netsec/cloud/iam (we use placeholder `osn.example` URIs now). Lets the certificate `align` to skills and employers query by skill | Phase 2 |
| **Status lists: revoke and suspend** | BitstringStatusList on signed credentials | Withdraw a credential if a grade is overturned (e.g. a human reviewer disagrees with the AI) | Needed before AI grading is trusted |
| **Managed refresh** | The issuer can refresh a credential's content | Re-issue after a re-grade, or re-attest a skill at expiry | Later |
| **Webhooks** | Events on claim, consent and so on (`webhookUrl` on inbox issue) | Tell Lazuli the learner claimed it, so the course shows "in your LearnCard" | Phase 1b |
| **Presentations / sharing** | The learner shares selected credentials with a verifier | The employer or the next school reads the certificate and its skills | Demo end state |
| **AI sessions / AI insights** (in the LearnCard app) | LearnCard's own AI features over the wallet | Not a channel for our evidence. Our claims should arrive as plain credentials, so any viewer, including theirs, reads the same facts | Watch only |

## The five that matter most, and how we'd use each

1. **Signing authority = Lazuli for the university.** This is the core mechanism. The university
   owns the profile and the DID. Lazuli runs the VC-API `/issue` endpoint registered on that
   profile. Lazuli checks its own evidence (the rules in packet_v2.py) before it signs, so a
   forged packet gets nothing. Next step: Lazuli stands up `/issue`; we register it on the staging
   profile; we send with `--signer`.
2. **ConsentFlow** replaces the copy-and-run-the-bridge step. The flow: the learner consents
   once, inside the course, to the university's contract. Lazuli's server then writes each
   proven skill and the certificate to them. This also covers reading: the *next* provider asks
   consent to read skills and adapts its pathway.
3. **Trust registry**, so the university's name shows as trusted. This needs the university's
   agreement and its own profile. We do not create profiles in its name without that.
4. **Skill frameworks**, so skills have real ids (the university's competency framework in CASE)
   and the certificate can align to them. Then "pathway" becomes checkable data, not prose.
5. **Revocation and refresh.** AI grading needs a way to undo a grade. Whatever the policy
   (EVIDENCE.md: AI alone, AI with human review, human), a credential issued on an AI grade has
   to be revocable when the grade is overturned.

## Open questions for LearnCard

These add to SIGNING.md's list:

- Does the wallet render `resultDescriptions` / `achievedLevel` (rubric results) and
  `relatedResource` digests, or only `result.value`?
- Is `lc:displayType:certificate` the right tag to get the certificate layout? Is there a
  sanctioned way to show that a certificate contains skill credentials (a "collection" view)?
- Can `writeCredentialToContract` use an external signing authority (Lazuli), or only the
  profile's hosted one?
- Skill frameworks: can a framework be owned by the university's profile and referenced by
  credentials another signer (Lazuli) signs?
