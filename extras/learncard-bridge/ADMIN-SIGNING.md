# Admin settings: a university authorizes Lazuli to sign for it

This is the spec for the "LearnCard issuing" panel in Lazuli's organization settings. It is
question 1 in INTEGRATION.md. It is written for the Lazuli platform team.

The reference implementation of the back-end checks is in this folder:
- `org_signing.py`: verifies the signer against the university's DID document, checks a signed
  credential, and applies the university's policy;
- `orgs/*.json`: the settings record;
- `bridge.py send --org-settings`: refuses to send unless the policy allows it and the signer is
  authorized at that moment.

## The principle

**The university authorizes Lazuli in LearnCard, not in Lazuli.** The university registers
Lazuli's signer on its own LearnCard profile. LearnCard then lists the signer's key under
`assertionMethod` in the university's DID document: the keys allowed to sign credentials for that
DID. We saw this on staging (SIGNING.md). Any verifier, inside LearnCard or not, can check it.

So Lazuli's panel does three things:
1. walks the admin through registering the signer;
2. **checks the result itself**, from the public DID document, rather than trusting a toggle;
3. holds the university's policy, so Lazuli only signs what the university allows.

The DID document is the source of truth. If the university removes the registration, Lazuli stops
signing, whatever its own settings say.

## States

```
not connected ─▶ profile linked ─▶ signer ready ─▶ awaiting registration ─▶ VERIFIED ─▶ issuing
                                                          ▲                     │
                                                          └──── paused ◀────────┘
                                         (registration removed, key mismatch, DID unreachable)
```

| State | Means | Issuing | What the panel shows |
|---|---|---|---|
| Not connected | No LearnCard profile linked | Off | "Connect your university's LearnCard profile" |
| Profile linked | Profile id saved; Lazuli resolved its DID | Off | The issuer DID, and "Lazuli will sign as this university" |
| Signer ready | Lazuli made this organization's signing key and endpoint | Off | The signer's name, endpoint and key, each with a copy button |
| Awaiting registration | Not yet in the university's DID document | Off | Steps to register it in LearnCard, and a "Check now" button |
| Verified | Key listed under `assertionMethod`; test credential sent | On, as policy allows | "Verified 8 Dec 2026 19:54 UTC", the key, the DID document link |
| Paused | A later check failed: `not-authorized`, `key-mismatch` or `error` | Off | What failed (from `verify_signer`'s `detail`) and how to fix it. Admins get an email |

The check statuses are `verify_signer`'s results: `verified`, `not-authorized` (key listed but not
for assertions), `key-mismatch` (the name is registered with a different key), `not-found`, and
`error` (DID unreachable, or the wrong document).

**When Lazuli checks:**
- when the admin clicks "Check now";
- before every issuing batch (the bridge does this before each send);
- once a day.

A failed check pauses issuing at once. Lazuli keeps any requests already queued and sends them once
the check passes again.

## The panel, step by step

1. **Connect.** The admin chooses Staging or Production and enters the profile id. Lazuli resolves
   `did:web:<network host>:users:<profile>`. It shows the DID and the profile's display name, and
   asks: "Is this your university's profile?"
2. **Create Lazuli's signer.** One click. Lazuli creates an Ed25519 key for this organization only,
   in its key service; the key is never exported or shared across organizations. It shows:
   - the signer name, e.g. `lazuli`;
   - the endpoint, `https://<lazuli signer host>/orgs/<org>/vc-api/credentials/issue`;
   - the public key, `z6Mk…`.
3. **Register it in LearnCard.** Instructions for the admin, to do in their LearnCard account:
   "Add a signing authority: name, endpoint". This is the authorization step, and only the
   university can do it. If LearnCard offers an approval flow later, the instructions become one
   button (open question A).
4. **Give Lazuli an API token.** The admin creates a LearnCard token for the profile with
   `inbox:write` (add `inbox:read` for status) and pastes it in. It goes to the secret store and is
   shown as "•••• added 8 Dec". The settings record holds only a reference to it (`tokenRef`).
5. **Verify.** Lazuli resolves the DID document and runs `verify_signer`.
   - When the result is `verified`, Lazuli sends a test credential to the admin's email on staging.
   - The admin claims it, and Lazuli runs `check_credential` on the claimed copy: the issuer is the
     university, and the proof key is one it authorizes.
   - The panel then shows **Verified**.
6. **Policy.** What Lazuli may sign for this university (`policy` in the settings record):
   - **Courses:** all, or a chosen list.
   - **Credential kinds:** skill, certificate, pathway.
   - **Who may back each kind:** the answer key, AI against a rubric, AI with human review, human.
     A university may, for example, allow AI-graded skills but require human review for certificates.
   - **Networks:** staging, production. Production needs a separate confirmation.
   - **Test mode:** whether test-run credentials (marked "(test)") are allowed. Staging only, always.

   Each change creates a new policy version, which is logged. Each credential records the policy
   version it was signed under.
7. **Stop.** "Pause issuing" in Lazuli stops at once. The real off switch is removing the signing
   authority in LearnCard: Lazuli's next check finds it gone and pauses. The panel says both.

Who can see the panel: the organization's admins only. Changing the profile, the signer or the
network needs the admin to re-enter their password or a second factor.

## The settings record

`orgs/hcp-demo-university.staging.json` is the example. Spec `hcp-demo/org-signing/0.1`:

```json
{
  "spec": "hcp-demo/org-signing/0.1",
  "org": { "name": "University (synthetic, HCP demo)" },
  "learncard": { "network": "staging", "profileId": "hcp-demo-university", "tokenRef": "env:LEARNCARD_API_TOKEN" },
  "signer": { "name": "hcp-demo-signer", "endpoint": null, "publicKeyMultibase": "z6Mkrdhy…" },
  "policy": {
    "version": 1,
    "courses": ["13bdb6e8-…"],
    "claimKinds": ["skill", "certificate"],
    "evaluators": { "skill": ["key", "ai-rubric", "ai-with-human-review", "human"], "certificate": ["…"] },
    "networks": ["staging"],
    "allowTestMode": true
  }
}
```

- `signer.endpoint: null` means the profile's own (LearnCard-hosted) signer, which stands in today.
- With an endpoint, the inbox request names it as `configuration.signingAuthority`.
- `settings_errors` rejects a record that holds a token, or a signer endpoint that isn't https.

Verification results aren't stored in the record. They go to a separate log: status,
verificationMethod, key, `checkedAt`.

## Lazuli's signer: what happens on each signing request

When LearnCard asks Lazuli's endpoint to sign, which happens when the learner claims:

1. **Is the organization verified right now?** Use a cached check no older than the policy
   allows (a day by default). If unsure, check again.
2. **Is the credential's issuer the university's DID?** Refuse anything else. Lazuli's key signs
   only as the university that authorized it.
3. **Does the policy allow it?** Course, kind, evaluator, network and test mode (`policy_errors`).
4. **Does Lazuli's own record back it?** Find the credential's evidence id (`lazuli:submission:…`,
   or the course and assessment). Re-run the claim rules (packet_v2.py) on **Lazuli's stored
   results, not on anything the learner sent**. This is what stops a forged packet.
5. **Sign.** Data Integrity `eddsa-rdfc-2022` (what LearnCard's hosted signer used), with
   `verificationMethod` set to the university's DID fragment for Lazuli's key.
6. **Log it:** credential id, organization, course, learner, evidence ids, policy version, key id
   and time. The university can export this log from the panel.

Every refusal is logged with its reason and reported to the course team. It is never shown to the
learner as a credential.

## What exists and what doesn't

| Piece | Where | State |
|---|---|---|
| Settings record and its validation | `org_signing.py`, `orgs/` | Done; tests in `test_org_signing.py` |
| Live signer check against the DID document | `verify_signer` | Done. Returns **verified** on staging today for the stand-in signer |
| Signed-credential check (issuer, authorized key) | `check_credential` | Done. It doesn't recompute the signature, which needs RDF canonicalization |
| Policy check | `policy_errors` | Done; the bridge applies it before sending |
| The panel (UI) | Lazuli | Prototype only (linked in the README) |
| Per-organization keys, secret store, signing endpoint, audit log | Lazuli | Not started: needs the platform |
| Registering Lazuli's own endpoint on the staging profile | LearnCard staging | Blocked until the endpoint exists and is public |

## Open questions

For LearnCard:
- A. Is there a flow where the admin approves "Lazuli may sign for this profile" without copying an
  endpoint and token? Could a token be limited to one signing authority?
- B. **How does an external signer appear in the DID document?** Our hosted signer appears as
  `#hcp-demo-signer` with its key. Does an external signer with its own DID, e.g.
  `did:web:<lazuli host>`, appear the same way, as a fragment of the university's DID, or as a
  reference to Lazuli's DID? `verify_signer` matches on the key wherever it is listed, so either
  works, but the credential's `verificationMethod` must be one the university's document lists.
- C. The request LearnCard sends to an external signer: the path, the body, and **how the call is
  authenticated**. Lazuli must reject signing requests that don't come from LearnCard.
  (SIGNING.md question 1.)
- D. Are a signing authority's add and remove reported to the profile's webhook, so Lazuli can
  pause at once instead of on its next check?

For Lazuli:
- E. Where the per-organization keys live (KMS) and who can rotate them. After a rotation, the
  university must register the new key, so the panel should guide the admin through it, with the
  old key kept until the new one verifies.
- F. Which identifier in a credential lets the signer find the learner's attempt (SIGNING.md
  question 7).
