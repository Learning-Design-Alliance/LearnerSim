/**
 * The identity and access management check and the claim packet it produces.
 *
 * The packet is the hand-off to the LearnCard bridge (LearnerSim repository,
 * `extras/learncard-bridge/`). Its shape is `hcp-demo/claim-packet/0.1`; the bridge validates it
 * and turns only the issuer-attested claim into an Open Badges 3.0 credential. Keep the two in
 * step: a change to a field here is a change to the bridge's validator.
 *
 * The packet holds no personal data: item ids, true/false correctness and times only. The
 * recipient (an email or DID) is given to the bridge when the packet is sent, never stored here.
 */

export const COURSE_ID = '4d228750-7842-4595-9cc2-ea38efd97e67'
export const SPEC = 'hcp-demo/claim-packet/0.1'
export const ASSESSMENT_ID = 'iam-check-v1'
export const STATE_KEY = 'iam-check-v1:results'
/** The cut score: 5 of 6 passes (0.83), 4 of 6 does not (0.67). */
export const CUT_SCORE = 0.75
/** How long a model estimate stays usable before it should be recomputed. */
export const ESTIMATE_VALID_DAYS = 90

export const COMPETENCY = {
  id: 'https://osn.example/rsd/identity-and-access-management',
  name: 'Identity and access management',
  goalId: 'iam',
}

export interface ItemOption {
  id: string
  label: string
  feedback: string
}

export interface Item {
  id: string
  question: string
  options: ItemOption[]
  correctId: string
  explanation: string
}

export const ITEMS: Item[] = [
  {
    id: 'iam-least-privilege',
    question:
      'A nightly reporting job needs to read files from one storage bucket. Which access should it get?',
    correctId: 'b',
    options: [
      {
        id: 'a',
        label: 'Storage administrator on the account, so the job never fails for lack of access',
        feedback:
          'Convenient, but it lets the job delete or rewrite every bucket. A bug or a stolen credential then reaches everything.',
      },
      {
        id: 'b',
        label: 'Read-only access to that one bucket',
        feedback: 'Least privilege: exactly the action and the resource the job needs.',
      },
      {
        id: 'c',
        label: 'Read-only access to every bucket in the account',
        feedback:
          'Right action, wrong scope. The job can now read data it has no reason to see, such as other teams’ exports.',
      },
      {
        id: 'd',
        label: 'Read and write access to that bucket, in case the report format changes',
        feedback:
          'Granting for a future need is how access creeps. Add write access when a change actually needs it.',
      },
    ],
    explanation:
      'Least privilege means the narrowest action on the narrowest resource that lets the work happen.',
  },
  {
    id: 'iam-authn-vs-authz',
    question: 'Turning on multi-factor authentication for the console mainly strengthens which part of access control?',
    correctId: 'a',
    options: [
      {
        id: 'a',
        label: 'Authentication: confidence that the person signing in is who they claim to be',
        feedback: 'Yes. MFA adds a second proof of identity; it changes nothing about what that identity may do.',
      },
      {
        id: 'b',
        label: 'Authorization: which resources the person may use once signed in',
        feedback:
          'A common mix-up. Permissions are unchanged by MFA: a signed-in administrator is still an administrator.',
      },
      {
        id: 'c',
        label: 'Accounting: the audit log of what each person did',
        feedback: 'Logging is separate. MFA does not add or change audit records.',
      },
      {
        id: 'd',
        label: 'Encryption of data at rest',
        feedback: 'Encryption protects stored data whoever reads it; it is not an identity control.',
      },
    ],
    explanation:
      'Authentication answers “who are you?”; authorization answers “what may you do?”. MFA works on the first.',
  },
  {
    id: 'iam-workload-identity',
    question:
      'An application on a virtual machine needs to call a cloud API. What is the safest way to give it credentials?',
    correctId: 'c',
    options: [
      {
        id: 'a',
        label: 'Put a long-lived access key in the application’s configuration file',
        feedback:
          'Static keys in files get copied into backups, images and repositories, and they rarely expire.',
      },
      {
        id: 'b',
        label: 'Use the administrator’s personal access key, since it already works',
        feedback:
          'This ties the workload to one person’s identity and privileges, and the audit trail blames the wrong actor.',
      },
      {
        id: 'c',
        label: 'Attach a role or managed identity to the machine, so it receives short-lived credentials',
        feedback:
          'Yes. Nothing secret is stored, credentials rotate on their own, and the role can be scoped to the API it needs.',
      },
      {
        id: 'd',
        label: 'Bake an access key into the machine image as an environment variable',
        feedback:
          'Still a static key, now copied into every machine built from the image.',
      },
    ],
    explanation:
      'Workloads should have their own identity with short-lived credentials, never a stored or borrowed key.',
  },
  {
    id: 'iam-groups-roles',
    question:
      'Three new analysts join the security team and need the same access as the current analysts. What should you do?',
    correctId: 'd',
    options: [
      {
        id: 'a',
        label: 'Copy the permissions of an existing analyst onto each new user, one by one',
        feedback:
          'Works on day one, then drifts: every later change has to be repeated per person, and some get missed.',
      },
      {
        id: 'b',
        label: 'Have the new analysts share one existing analyst’s account until theirs are ready',
        feedback: 'Shared accounts break accountability: the log can no longer say who did what.',
      },
      {
        id: 'c',
        label: 'Give them administrator access for the first week, then narrow it',
        feedback: '“Temporary” broad access is often forgotten, and the first week is when mistakes are likeliest.',
      },
      {
        id: 'd',
        label: 'Add them to the analyst group that holds the analyst role',
        feedback:
          'Yes. Access is defined once on the role, granted through the group, and removed by removing the membership.',
      },
    ],
    explanation:
      'Role-based access through groups keeps permissions consistent and makes joining, moving and leaving one change each.',
  },
  {
    id: 'iam-offboarding',
    question:
      'An engineer with production access leaves the company today. Which step removes their access most completely?',
    correctId: 'b',
    options: [
      {
        id: 'a',
        label: 'Reset their password',
        feedback:
          'Sessions already open, API keys and tokens keep working after a password reset.',
      },
      {
        id: 'b',
        label: 'Disable the account, revoke active sessions and tokens, and deactivate their access keys',
        feedback:
          'Yes. Each credential type is closed, including the ones that do not depend on the password.',
      },
      {
        id: 'c',
        label: 'Remove them from the team chat and mailing lists',
        feedback: 'Good housekeeping, but it removes no access to systems.',
      },
      {
        id: 'd',
        label: 'Leave the account as it is until the quarterly access review',
        feedback: 'That leaves a departed person’s access open for up to three months.',
      },
    ],
    explanation:
      'Offboarding must close every credential the person holds, not only the one used to sign in.',
  },
  {
    id: 'iam-explicit-deny',
    question:
      'A user’s group policy allows deleting objects in a bucket. The bucket’s own policy explicitly denies deletes for that user. In a typical cloud IAM system, what happens when the user tries to delete?',
    correctId: 'c',
    options: [
      {
        id: 'a',
        label: 'The delete succeeds, because the group allow was granted first',
        feedback: 'Order of creation does not matter; evaluation looks at every policy that applies.',
      },
      {
        id: 'b',
        label: 'The delete succeeds, because an identity policy outranks a resource policy',
        feedback: 'Neither kind of policy outranks the other; an explicit deny in either one wins.',
      },
      {
        id: 'c',
        label: 'The delete is refused, because an explicit deny overrides any allow',
        feedback: 'Yes. Explicit deny beats allow wherever the deny is written.',
      },
      {
        id: 'd',
        label: 'The result is random, depending on which policy is checked first',
        feedback: 'Evaluation is deterministic: all applicable policies are combined and deny wins.',
      },
    ],
    explanation:
      'With no allow, access is denied by default; with an allow, access is granted unless an explicit deny also applies.',
  },
]

// ---------------------------------------------------------------- results and the packet

export interface ItemResult {
  chosen: string
  correct: boolean
  answeredAt: string
}
export type Results = Record<string, ItemResult>

export interface Estimate {
  mastery: number
  confidence: number
  evidenceCount: number
}

export interface Tally {
  answered: number
  correct: number
  total: number
  /** correct / total, rounded once to two decimals: the value the bridge recomputes. */
  score: number
  passed: boolean
  complete: boolean
}

const round2 = (x: number) => Math.round(x * 100) / 100

export function tally(results: Results): Tally {
  const total = ITEMS.length
  const done = ITEMS.filter((i) => results[i.id])
  const correct = done.filter((i) => results[i.id].correct).length
  const score = round2(correct / total)
  const complete = done.length === total
  return { answered: done.length, correct, total, score, complete, passed: complete && score >= CUT_SCORE }
}

/**
 * Build the claim packet. The demonstrated claim (issuer-attested) is present only when every
 * item is answered and the score clears the cut; the estimate (model-inferred) is present whenever
 * the platform reports one. Every number in a statement is one of the claim's own result values,
 * which the bridge checks (the certainty-board rule from LearnerSim: no uncited number).
 */
export function buildPacket(results: Results, estimate: Estimate | null, now = new Date()) {
  const t = tally(results)
  const evidence = ITEMS.filter((i) => results[i.id]).map((i) => ({
    itemId: i.id,
    goalId: COMPETENCY.goalId,
    correct: results[i.id].correct,
    answeredAt: results[i.id].answeredAt,
  }))
  const cited = evidence.map((e) => e.itemId)
  const claims: Record<string, unknown>[] = []
  if (t.passed) {
    claims.push({
      id: 'claim-demonstrated',
      kind: 'demonstrated',
      declarationType: 'issuer-attested',
      competency: COMPETENCY.id,
      result: { correct: t.correct, total: t.total, score: t.score, cutScore: CUT_SCORE },
      statement: `Answered ${t.correct} of ${t.total} items correctly (score ${t.score.toFixed(2)}; cut score ${CUT_SCORE.toFixed(2)}).`,
      cites: cited,
    })
  }
  if (estimate && evidence.length > 0) {
    const n = Math.round(estimate.evidenceCount)
    const validUntil = new Date(now.getTime() + ESTIMATE_VALID_DAYS * 86400000)
    claims.push({
      id: 'claim-estimate',
      kind: 'estimate',
      declarationType: 'model-inferred',
      competency: COMPETENCY.id,
      model: 'lazuli-goal-mastery (Beta-Bernoulli)',
      validUntil: validUntil.toISOString(),
      result: {
        pKnown: round2(estimate.mastery),
        confidence: round2(estimate.confidence),
        evidenceCount: n,
      },
      statement: `Model estimate of mastery ${round2(estimate.mastery).toFixed(2)} from ${n} observations.`,
      cites: cited,
    })
  }
  return {
    spec: SPEC,
    synthetic: true,
    generatedAt: now.toISOString(),
    source: { platform: 'lazuli', courseId: COURSE_ID, assessmentId: ASSESSMENT_ID },
    competency: COMPETENCY,
    assessment: {
      id: ASSESSMENT_ID,
      itemIds: ITEMS.map((i) => i.id),
      cutScore: CUT_SCORE,
      maxAttempts: 1,
      outcome: !t.complete ? 'incomplete' : t.passed ? 'passed' : 'not-yet',
    },
    evidence,
    claims,
  }
}
