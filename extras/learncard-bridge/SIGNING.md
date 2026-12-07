# Who signs: Lazuli, on behalf of the university

**The mechanism.** The university is the issuer and Lazuli is the signer. The university's
LearnCard profile registers a signing authority that Lazuli runs: a VC-API-compliant `/issue`
endpoint with its own DID (LearnCard docs, "Create a signing authority" → "Your own signing
service"). Each credential then carries the university's DID as `issuer`, and its proof is made with
Lazuli's key, which the university authorized by registering it. A verifier resolves the
university's DID and finds the key there.

```
learner answers in Lazuli ─▶ Lazuli holds the evidence
                                  │
bridge ─POST /api/inbox/issue──▶ LearnCard inbox (issuer: the university's did:web, unsigned)
         signingAuthority: lazuli-for-university
                                  │  learner claims
                                  ▼
               LearnCard ─"sign this as <university DID>"─▶ Lazuli /issue
                                  ◀── signed credential ──
```

**Why this is the part that makes the system work.** In the first pass, the learner carried the
claim packet, so a packet whose evidence and claims were rewritten together would pass. With Lazuli
as the signer, the signing step runs where the evidence lives. Before Lazuli signs, it checks the
credential against **its own** record of the learner's answers, not against the packet. The
validation rules in `bridge.py` (R2 to R7) become Lazuli's pre-signing policy, applied to data the
learner never touches. The university decides what Lazuli may sign for it (which competencies, which
assessments, which cut scores) and can withdraw the registration.

## Status

| step | state |
|---|---|
| Bridge sends an unsigned OBv3 with the issuer set to the profile's did:web, naming the signer per request (`--signer NAME=URL`) | done, tested (dry run) |
| Staging issuer profile (synthetic stand-in, `staging/org.yaml`) with LearnCard's hosted signer standing in for Lazuli | ready to apply; **not yet created** |
| First real staging send, hosted signer | waiting on the profile and token |
| Lazuli `/issue` endpoint registered on the profile | not started: Lazuli's side |
| A profile for the real university, created by or with the university | not started |

## Open questions

For LearnCard (not stated in their docs as of 7 Dec 2026):
1. The exact request LearnCard sends to an external signer and the response it expects. The docs
   say "VC-API compliant" and point to the VC-API spec; confirm the path (`/issue` or
   `/credentials/issue`), body and response, and how the call is authenticated.
2. Does the signer's key appear in the university's did:web document once registered, so that
   verifiers outside LearnCard accept the proof?
3. With `configuration.signingAuthority` on an inbox issue, is signing at claim time, and is
   `issuer.id` kept or overwritten?
4. Can the university's organization let Lazuli register or rotate the signer itself (a scoped
   token), or does the university register it once?

For Lazuli:
5. Does Lazuli already sign anything (its completion certificates are described as publicly
   verifiable)? If so, with which key and DID method, and can that service sign on a partner's behalf?
6. Before signing, Lazuli checks the credential against its own evidence: which credential field
   identifies the learner's attempt (an evidence id in `evidence[].id`, as `bridge.py` writes today)?
