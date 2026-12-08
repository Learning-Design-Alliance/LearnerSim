# Lazuli and LearnCard: what we need to build, question by question

This answers the nine questions from the first review of the demo (8 December 2026). It draws on
the LearnCard docs pages named in each section, read that day, and on what we saw on staging
(SIGNING.md). "Lazuli platform" means the hosted service; a course can't hold secrets or receive
calls, so most of this is server work, not course work.

Suggested build order: **1, 3, 4, 9, 7, 8, 5, 6** (reasons at the end).

---

## 1. An organization authorizes Lazuli to sign for it (admin settings)

**The authorization itself lives in LearnCard, not in Lazuli.** The university registers Lazuli's
signing endpoint as a signing authority on *its own* LearnCard profile. That registration is what
makes the delegation real: on staging, the registered key appeared in the issuer's did:web
document under `assertionMethod`, so any verifier can check it. Lazuli's admin settings guide the
admin through it and then check it.

A "LearnCard issuing" panel in Lazuli's organization admin settings:

| Step | Who | What happens |
|---|---|---|
| 1. Connect | Org admin | Enters the university's LearnCard profile id. Lazuli shows the issuer DID it resolves to (`did:web:network.learncard.com:users:<profile>`). |
| 2. Lazuli's signer | Lazuli | Makes a signing key for this organization only, held in a key service, never shared across organizations. Shows its name and VC-API endpoint (`https://…lazuli…/orgs/<org>/vc-api/credentials/issue`). |
| 3. Authorize | Org admin, in LearnCard | Registers that name and endpoint as a signing authority on the university profile. This is the consent step. Lazuli can't do it for them. |
| 4. Token | Org admin | Creates a LearnCard API token with `inbox:write` for the profile and gives it to Lazuli. It's stored as a secret and never shown again. |
| 5. Verify | Lazuli | Resolves the university's DID and checks that Lazuli's key is in `assertionMethod`. Sends a test credential to the admin on staging. Shows "Connected and verified" with the date checked. |
| 6. Policy | Org admin | Picks which courses may issue, which credential kinds (skill, certificate, pathway), which evaluators may back a credential (key, AI rubric, AI with human review, human: `POLICY` in packet_v2.py), whether test mode is allowed, and staging or production. |
| 7. Revoke | Org admin | Removing the signing authority in LearnCard stops Lazuli signing at once. Turning issuing off in Lazuli stops sending. Lazuli re-checks the DID document daily and before each batch, and stops if the key is gone. |

Every signature Lazuli makes is logged against the organization: credential id, course, learner,
evidence ids and policy version. The university can export that log.

Questions for LearnCard:
- Is there an OAuth-style flow, so the admin approves "Lazuli may sign for this profile" without
  copying a URL and a token by hand?
- Can a token be limited to one signing authority?

Question for Lazuli: where do per-organization keys live (KMS), and who may rotate them?

## 2. Retryable proofs for testing (built)

The course now has a **test mode** (`TEST_RUNS` in `content/skills.ts`, on for now). Once a proof
is started, a **Start a new test run of this proof** button appears under it. A new run gives the
proof fresh check ids and fresh stored results. That means a fresh attempt, and for the written
review a fresh AI grade rather than a replay of the stored one. The rules inside each run stay
real: one attempt per item, two for the written review. The Add to LearnCard page always uses each
skill's latest run.

Requests made in test mode carry `testMode: true`. The bridge labels their credentials "(test)"
and refuses to send them to production (exit 2).

This guards against accidents, not fraud: a learner could delete the flag. Fraud is stopped in
production by Lazuli signing from its own records, not from a packet (SIGNING.md).

## 3. Showing "claimed" in Lazuli (webhooks)

Yes. From *Listen to webhooks*:
- Each inbox send can carry a `webhookUrl`; the bridge already has `--webhook-url`. That URL
  receives `ISSUANCE_DELIVERED`, then `ISSUANCE_CLAIMED`, or `ISSUANCE_ERROR` if the claim fails.
- The request is authenticated by `Authorization: Bearer <DID-JWT>`. Verify the JWT, then require
  `iss` to be the network's DID. On production that is `did:web:network.learncard.com`; staging's
  DID still needs confirming.
- Match events on `data.inbox.issuanceId`. Don't use `to.did`, which the docs say is wrong on
  CLAIMED today. The claimer's DID is `data.inbox.recipient.learnCardId`.
- Answer within 6 seconds. 5xx responses are retried up to 3 times. Delivery is at least once, so
  dedupe on `type:issuanceId`.
- If the recipient already has a LearnCard account, the send returns `ISSUED` with nothing to
  claim. Treat that as claimed.

What Lazuli needs:
1. A webhook endpoint on the platform: `/learncard/webhooks/<org>`.
2. A table of sends: issuanceId, org, course, learner, claim id (`skill:iam`), status, times.
3. A way for the course to read status. This is a new SDK hook for Lazuli to add, for example
   `useCredentialStatus('skill:iam')` returning `not-sent | sent | claimed | error`.

The Add to LearnCard card would then read "Sent, check your email" and then "In your LearnCard ✓".

Until that exists: the bridge can't receive calls from this container. For the demo we can poll
the activity chain instead (`npx @learncard/cli status <activityId>`), or point `--webhook-url` at
a receiver you run.

## 4. Connecting a learner's LearnCard to Lazuli (ConsentFlow)

**Recommended. It is the hinge for 3, 5 and 9.** From *Create a ConsentFlow*:
- The university (or Lazuli acting for it) creates a contract once. It says what may be **read**
  (personal fields, credential categories such as Achievement) and **written** (categories).
- The learner opens `https://learncard.app/consent-flow?uri=<contractUri>&returnTo=<lazuli>` and
  consents once.
- Lazuli gets back a signed presentation (`vp`). Verify it, and require `iss == vp.holder` and the
  right `contractUri`. That gives the learner's DID.

What it gives us:
- **Writing without copy and paste.** `writeCredentialToContract(userDid, contractUri, cred,
  boostUri)` replaces the request-and-bridge step. The network refuses the write unless the
  learner granted write for that category.
- **Importing other evidence.** `getConsentFlowDataForDid(userDid)` returns the credentials the
  learner chose to share, by category and URI. Lazuli verifies each one: signature, status, and
  the trust registry. It can then show them (9), and in phase 2 use them as *prior evidence*. A
  verified Competency credential from another provider could open a proof early or shorten
  practice. Rule: imported evidence can move readiness, but **never issues a Lazuli credential
  by itself**. The learner still passes this course's proof.
- **One learner across courses.** The DID (`did:web:network.learncard.com:users:<profile>`)
  becomes a linked identifier on the Lazuli learner, the same across every course in the
  organization. Use it to say "this learner already proved IAM in course A". Don't use it as the
  analytics key, and don't share it beyond the contract's terms.

Cautions from the docs:
- Consent is not sign-in. The redirect can be replayed, so call `verifyConsent` before every read
  or write.
- After a withdrawal, the data query can still return old records.
- Re-running a write creates duplicates, so Lazuli needs its own idempotency check: one credential
  per claim id per learner.

Who owns the contract: the university, as with signing. Lazuli runs it for them.

## 5. LearnCard as the record for what a learner chooses to share (xAPI)

From *Sending xAPI statements*:
- Statements go to `https://cloud.learncard.com/xapi/statements` with header `X-VP`. That is a
  presentation holding a delegate credential, which the learner issued to the platform through
  ConsentFlow with `statementAccess: ['read','write']`.
- The actor is the learner's DID.
- Statements are stored in the learner's own LearnCloud and appear in their Activity Feed. The
  contract URI is added automatically.
- The page doesn't say the endpoint is a conformant LRS. It also says the endpoint doesn't
  re-check live consent, so Lazuli must call `verifyConsent` before each write.

**How it fits.** Credentials and statements do different jobs:

| | Credential (OBv3) | xAPI statement |
|---|---|---|
| Who vouches | The university, signed | Lazuli reports it; not signed |
| What it says | "Proven", against criteria | "This happened": submitted, attempted, scored, practised |
| Our rule | Only issuer-attested claims | Anything the learner picks, labelled for what it is |

A "Share to my LearnCard" flow in Lazuli would list the learner's assignments, graded submissions,
evaluations, practice history and the mastery estimate. The learner ticks what to send, and Lazuli
writes one statement per item:
- Verbs such as `submitted`, `scored` or `completed`, with a Lazuli activity URI.
- A `result` (score and success), plus extensions for the evaluator kind, rubric, submission id
  and digest.
- The text of a submission only if the learner chooses to include it, never by default.
- The **estimate finally has a proper home.** It travels as a statement marked model-inferred
  with an expiry, never as a credential.

**System of record.** LearnCard becomes the *learner's* record of what they chose to keep. The
university's system of record stays Lazuli plus the university's own LRS or SIS. We shouldn't call
LearnCard the LRS of record until conformance and retention are confirmed.

Questions for LearnCard: Is the endpoint xAPI-conformant? Does it support attachments, voiding,
retention and rate limits?

## 6. An app inside LearnCard (Partner Connect)

Not now. It would open Lazuli inside the wallet, or in a new window, already signed in with the
learner's DID. That makes it a discovery channel: learners browsing LearnCard find the
university's courses. It adds nothing to the issuing mechanism, and ConsentFlow already gives
identity and data access.

Revisit when one of these holds:
- (a) LearnCard's app directory actually brings learners;
- (b) we want a "what's next on my pathway" view the learner opens from the wallet;
- (c) we build the Claude/MCP version and want one entry point.

## 7. Pathways, attendance, skills and certificates

**Correction:** LEARNCARD.md said LearnCard has no pathways. It has no pathway *engine*, but it
does model a pathway as a credential. In *Building verifiable credentials* (example 6) a pathway
is an OBv3 credential with `achievementType: "LearningProgram"` (category Learning History) and a
progress result such as `"6 of 6"`. Its parts are named only in `criteria.narrative`. There is no
`parts` or `steps` field.

Proposed model for HCP. It keeps LearnCard's types and adds links the docs leave out:

| What | Credential | achievementType / type | Issued when | Links |
|---|---|---|---|---|
| Attendance (live session, workshop) | Attendance credential, as LearnCard's example 7 (`AttendanceCredential`, schema.org `Event`). Or OBv3 with `lc:subtype:Attendance` if wallets render OBv3 better (to test) | Not a skill | On attendance, recorded by Lazuli or the instructor | None. Attendance never counts toward a skill |
| Skill validated | OBv3 | `Competency` | Proof passed (now) | `alignment` to the university's skill framework (CASE URL or Credential Engine CTID) |
| Certificate | OBv3 | `Certificate` | All required skills proven (now) | `alignment` to each skill. Evidence names each skill credential |
| Pathway | OBv3 | `LearningProgram` | **Issued at the first milestone and refreshed as it grows** (see 8). `result` "1 of 3", then "3 of 3" | `alignment` to each step (skills and the certificate); `criteria.narrative` lists them for people |
| Estimate | Not a credential | — | — | xAPI statement only (5) |

The pathway itself (order, gates, adaptivity) stays in Lazuli: goals, the readiness gate, and
which proof opens next. LearnCard holds the milestones and the pathway's progress.

Decisions for you and the university:
- Does attendance belong in the storyboard at all?
- Is a pathway one program (Cloud Security Foundations) or a longer route across providers?
- Should the pathway credential exist before completion, as "in progress"?

## 8. Credential refresh

From *Credential refresh*:
- A credential can carry a `refreshService`. LearnCard can host it (`LearnCardCredentialRefresh2026`,
  with DID auth). It must be **allocated before signing**; it can't be added afterwards.
- The issuer publishes a new version with the same id. The wallet fetches it on open (at most once
  a day per credential) or when the learner taps a notification, and keeps earlier versions under
  "View previous versions".
- Revoking the refresh only stops serving new versions; the learner keeps the copy they have.
  Real revocation needs a status list.

Where we'd use it:
1. **The pathway credential** (7): one credential whose progress goes 1, 2, 3 of 3.
2. **Re-grades.** Lazuli's AI grading can change a result: the "expected different feedback"
   appeal re-grades with three fresh judges and can overturn a pass. A human reviewer could also
   disagree. An overturned pass needs **revocation** via the status list; a changed score or
   criteria needs a **refresh**.
3. **Expiring skills,** if the university wants skills re-attested, for example every two years.

What it means for the signer: Lazuli's `/issue` must include the refresh service and the status
entry *at signing time*. Most of the open questions sit here.

Questions for LearnCard:
- Can a credential sent through the Universal Inbox and signed by an *external* signing authority
  get a managed refresh service? The docs show `send({ refresh: true })` and `issueCredential`,
  not inbox.
- Who signs refreshed versions when the signer is external?

## 9. A Lazuli wallet: showing the learner's LearnCard credentials in Lazuli

This needs read access first (4). Then:
1. Lazuli's server reads the learner's shared credentials through the ConsentFlow contract and
   verifies each one: signature, status, and whether the issuer is on the trust registry.
2. A new SDK hook for Lazuli to add, e.g. `useWallet()`, gives the course the verified list. As
   always, there are no tokens in the course.
3. A wallet component (a Lazuli pack) renders each credential using LearnCard's **display hint
   tags** in `credentialSubject.achievement.tag`:
   - `lc:displayType:` badge, certificate, id, course, award or media;
   - `lc:bgColor`, `lc:bgImage` (https), `lc:accentColor`;
   - `lc:subtype` (a label) and `lc:category`.
   Precedence: a legacy `display` object wins over tags, and tags win over `achievementType`,
   which wins over category. Unknown tags are ignored. Using the same rules means a credential
   looks alike in LearnCard and in Lazuli.
4. Each card shows the issuer and its trust status ("WGU, trusted" or "Unknown issuer"), what
   backs it (evidence and rubric results), and for Lazuli's own credentials the link back to the
   proof.

Our own credentials should carry the hints too:
- skill → `lc:displayType:badge`;
- certificate → `certificate`;
- pathway → `course`;
- the university's colours.

The bridge already tags the certificate. Skills and colours come next, once the university's
brand is set.

---

## Why this order

1. **Signing (1)** is the mechanism. Nothing is real until the university authorizes Lazuli.
2. **Webhooks (3)** are small, and close the loop the learner sees.
3. **ConsentFlow (4)** unlocks writing without copy and paste, reading (9), and xAPI (5).
4. **The wallet (9)** is the visible payoff of 4.
5. **Pathways (7)** and **refresh (8)** go together: the pathway credential needs refresh.
6. **xAPI (5)** waits on 4 and on LearnCard's answers about conformance.
7. **A LearnCard app (6)** waits until it brings learners.
