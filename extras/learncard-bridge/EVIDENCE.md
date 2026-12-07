# Connecting the work and its evaluation to the credential

A design note for the integration (7 Dec 2026). The first credential cites one thing: a
multiple-choice score. Most of what a learner does in Lazuli is richer: a written answer, an
upload, a recording, graded by an AI rubric, by a person, or by both, sometimes appealed. This note
sets out how that work and its judgement could travel with a credential, and which decisions belong
to whom.

## What the signed credential already tells us

From the credential claimed on staging (`SIGNING.md`):
- `proof.verificationMethod` is `…:users:hcp-demo-university#hcp-demo-signer`: a delegated key, listed
  in the university's DID document, signed for the university. The Lazuli-signs-for-the-university
  model works.
- LearnCard added `credentialStatus` entries for **revocation** and **suspension** (bitstring status
  lists on the network). The issuer can withdraw or pause a credential, as the storyboard requires.
- `issuer` became a bare DID string: the name the bridge sent was dropped. The wallet shows the
  profile's display name, which makes that profile, and whether it is trusted, what the learner sees.
- `credentialSubject.id` is the claimant's did:web, bound at claim time.

## Three layers, kept apart

| layer | example | where it lives | who sees it |
|---|---|---|---|
| **The work** | the learner's written answer, upload, recording | Lazuli (the record holder for the university) | the learner; whoever the learner shares it with |
| **The judgement** | rubric scores per criterion, who or what judged, appeal outcome | Lazuli | the learner, the university; summarised in the credential |
| **The claim** | "demonstrated identity and access management" | the credential in LearnCard | anyone the learner shows it to |

The credential carries the claim and a **summary of the judgement**, and it **points to** the
work without containing it. Three reasons for this:
1. **Privacy.** A credential is copied, shown and kept indefinitely, and cannot be recalled once
   shared. Learner work does not belong inside it. The work is part of the student record, so the
   university's record-keeping duties apply to it.
2. **Size and format.** Recordings and files do not belong in a JSON credential.
3. **Control.** A pointer can sit behind access the learner grants and can withdraw. This is the
   HCP grant model from the storyboard (stage 3), applied to evidence.

## How each piece maps to Open Badges 3.0

| what | OBv3 field | notes |
|---|---|---|
| How the competency was judged | `achievement.criteria.narrative`, `achievement.resultDescriptions[]` (the rubric: criteria and levels) | defined once per achievement and the same for every learner |
| This learner's result | `credentialSubject.result[]`, one per rubric criterion (`resultDescription` → criterion, `achievedLevel`, `value`) | the per-criterion judgement, with no learner text |
| The work | `evidence[]`: `id` is an access-controlled URL at Lazuli, plus `name`, `genre` ("written response", "recording"), `audience` | no content. A **digest** of the submitted file or text (a W3C VC v2 `relatedResource` with `digestMultibase`) lets a verifier later confirm that the work shown is the work judged |
| Who judged | `evidence[].narrative`, or a separate **EndorsementCredential** from the evaluator | see the evaluator kinds below |
| The competency framework | `achievement.alignment[]` → the RSD or framework node (LearnCard can also align boosts to skill frameworks) | replaces today's placeholder `osn.example` URI |

## Who or what judged: say it plainly

The claim packet's `declarationType` distinguishes *issuer-attested* from *model-inferred*. Graded
work needs a finer split, because a verifier weighs these differently:

| evaluator | Lazuli source | what to record |
|---|---|---|
| **Deterministic** key | `useCheck` (multiple choice, numeric, matching) | item ids, key version |
| **AI rubric** | `useGrade` | rubric id and version, per-criterion result, the grading run id; whether the result is a stored replay; any appeal (three independent judges, `upheld` or `overturned`) |
| **Human** | a staff grader in Lazuli | the grader's role (not necessarily name), rubric version, date |
| **AI with human review** | both | both records; which one decided |

University policy then says what each kind may unlock. For example: AI-graded work can count
toward a *skill*, but the *certificate* needs at least one human-judged piece. Lazuli applies that
policy before it signs, the same way it checks evidence today (`bridge.py` rules R2 to R7, moved to
where the evidence lives).

## Proposed packet change (spec 0.2, for discussion)

Evidence rows gain a `kind` and an `evaluation`. Learner content is still never included:

```json
{
  "evidenceId": "lazuli:ev:7f3c…",
  "kind": "submission",
  "goalId": "iam",
  "genre": "written-response",
  "digest": "uEiD…",
  "evaluation": {
    "evaluator": "ai-rubric",
    "rubric": "iam-incident-review@2",
    "criteria": [
      { "criterion": "least-privilege", "level": "meets", "met": true },
      { "criterion": "revocation-scope", "level": "approaching", "met": false }
    ],
    "passed": true,
    "appeal": null,
    "gradedAt": "2026-12-07T23:10:00Z"
  }
}
```

New validator rules would follow the existing ones: every criterion an attested claim relies on is
present and met; the evaluator kind satisfies the university's policy for that achievement; a digest
is present for every submission the credential points to.

## Lifecycle questions this opens

- **Appeals and regrades.** If an appeal overturns a pass, the credential should be suspended or
  revoked through the status list. Who triggers that: Lazuli automatically, or the university?
- **Improvement.** If the learner later masters the skill more strongly, should the credential be
  refreshed (LearnCard supports managed refresh) or reissued?
- **Integrity findings.** If AI misuse or cheating is found later, the same path applies: suspension, then review.
- **Expiry.** Do skill credentials expire? Model estimates do (90 days in the demo), and evidence
  ages in Lazuli's mastery model.

## Decisions, by owner

| owner | decision |
|---|---|
| University | what each evaluator kind may unlock; which rubrics and competencies Lazuli may sign for; who can revoke; how long evidence is kept |
| Lazuli | an access-controlled evidence URL per submission; exporting rubric results and grading provenance; the pre-signing policy check; the signer endpoint |
| LearnCard | how evidence links render in the wallet; whether a viewer can follow an evidence link with the learner's grant; how an issuer stops being an "Unknown Issuer" |
| Learner (product) | the sharing controls: the credential alone, the credential plus the judgement, or the credential plus the work |
| This repository | packet spec 0.2, the validator rules, and a fixture with an AI-graded submission |
