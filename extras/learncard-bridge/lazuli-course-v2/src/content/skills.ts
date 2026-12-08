/**
 * Three skills, a certificate that needs all three, and the claim packet (spec
 * `hcp-demo/claim-packet/0.2`) the LearnCard bridge validates (LearnerSim repository,
 * `extras/learncard-bridge/`). Keep the packet's fields in step with the bridge's validator.
 *
 * Each skill: practice (retries allowed) moves Lazuli's mastery estimate; when the goal reads
 * "secure" the proof unlocks; passing the proof makes the skill proven. Mastery says *ready*,
 * the proof says *proven*: the estimate itself never becomes a credential.
 *
 * The packet holds no personal data and no learner text: item ids, true/false, rubric criteria
 * met or not, a SHA-256 digest of the written answer, and times.
 */

export const COURSE_ID = '13bdb6e8-e6f0-478b-81fc-e6177d494db4'
export const SPEC = 'hcp-demo/claim-packet/0.2'
export const STATE = 'csf-v1'
export const ESTIMATE_VALID_DAYS = 90
/**
 * Test runs, for checking the mechanism: each proof gets a "Start a new test run" button that
 * gives it fresh checks (see SkillState.ts). Packets are then marked `testMode: true`, and the
 * bridge refuses to send them to the production network. Set to false for a real cohort.
 */
export const TEST_RUNS = true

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
export interface RubricSpec {
  id: string
  name: string
  description: string
}
export type Proof =
  | { kind: 'items'; assessmentId: string; cutScore: number; items: Item[] }
  | {
      kind: 'written'
      assessmentId: string
      rubricId: string
      prompt: string
      caseFile: string[]
      criteria: RubricSpec[]
    }

export interface Skill {
  goalId: string
  slug: string
  name: string
  competency: string
  practice: Item[]
  proof: Proof
}

export const CERTIFICATE = {
  id: 'https://hcp.example/certificates/cloud-security-foundations',
  name: 'Cloud Security Foundations',
  description:
    'Demonstrated network security fundamentals, cloud platform foundations, and identity and access management.',
}

const opt = (id: string, label: string, feedback: string): ItemOption => ({ id, label, feedback })

// ------------------------------------------------------------------ network security fundamentals
const NETSEC: Skill = {
  goalId: 'netsec',
  slug: 'network-security',
  name: 'Network security fundamentals',
  competency: 'https://osn.example/rsd/network-security-fundamentals',
  practice: [
    {
      id: 'ns-p-default-deny',
      question: 'A new firewall rule set is being written for a public web server. Where should it start?',
      correctId: 'b',
      options: [
        opt('a', 'Allow everything, then block addresses known to be hostile', 'Block lists are always behind: an attacker not yet on the list gets in.'),
        opt('b', 'Deny all inbound traffic, then allow only HTTPS and the admin path', 'Yes. Default deny means only what you chose to open is open.'),
        opt('c', 'Allow all traffic from inside the company network', 'Internal does not mean trusted: a compromised laptop is inside too.'),
        opt('d', 'Allow all ports, since the server software handles security', 'Every open port is another service an attacker can probe.'),
      ],
      explanation: 'Start from deny and open only what the service needs.',
    },
    {
      id: 'ns-p-tls',
      question: 'What does TLS on a web connection protect?',
      correctId: 'a',
      options: [
        opt('a', 'The data in transit from being read or altered, and the server’s identity', 'Yes: confidentiality, integrity and server authentication, on the wire.'),
        opt('b', 'The data stored on the server’s disk', 'That is encryption at rest, a different control.'),
        opt('c', 'The user’s laptop from malware', 'TLS secures the connection, not the endpoints at each end.'),
        opt('d', 'Every detail of the connection, including which site is visited', 'The server name is usually visible during the handshake.'),
      ],
      explanation: 'TLS protects data in transit and proves which server you reached.',
    },
    {
      id: 'ns-p-segmentation',
      question: 'Why put a database in its own subnet that only the application tier can reach?',
      correctId: 'c',
      options: [
        opt('a', 'Queries run faster on a separate subnet', 'Segmentation is a security control, not a performance one.'),
        opt('b', 'The database no longer needs passwords', 'Segmentation adds a layer; it never replaces authentication.'),
        opt('c', 'A compromised web server or laptop cannot reach the database directly', 'Yes. It limits how far an attacker can move.'),
        opt('d', 'It encrypts the data in the database', 'Network placement does not encrypt anything.'),
      ],
      explanation: 'Segmentation shrinks the blast radius of a compromise.',
    },
    {
      id: 'ns-p-ssh',
      question: 'A server has SSH open to the whole internet. What is the best fix?',
      correctId: 'd',
      options: [
        opt('a', 'Move SSH to port 2222', 'Scanners find non-standard ports within minutes; obscurity is not control.'),
        opt('b', 'Keep it open: the password is long', 'Exposed SSH is brute-forced constantly, and passwords leak.'),
        opt('c', 'Turn off SSH logging to reduce noise', 'That removes your record of the attacks.'),
        opt('d', 'Allow SSH only from a bastion host or VPN, with key-based sign-in', 'Yes: shrink who can reach it, and require keys.'),
      ],
      explanation: 'Restrict who can reach an admin service, then strengthen how they sign in.',
    },
  ],
  proof: {
    kind: 'items',
    assessmentId: 'netsec-proof-v1',
    cutScore: 0.75,
    items: [
      {
        id: 'ns-q-stateful',
        question: 'A stateful firewall allows outbound HTTPS. Why do the replies get back in without an inbound rule?',
        correctId: 'b',
        options: [
          opt('a', 'HTTPS is always allowed in both directions', 'Nothing is allowed by protocol name alone.'),
          opt('b', 'The firewall tracks the connection and lets its return traffic through', 'Yes. That is what “stateful” means.'),
          opt('c', 'Replies arrive on port 22, which is open', 'Replies come back to the client’s own ephemeral port.'),
          opt('d', 'NAT bypasses the firewall', 'NAT rewrites addresses; it does not bypass filtering.'),
        ],
        explanation: 'A stateful firewall remembers outbound connections and admits their replies.',
      },
      {
        id: 'ns-q-defense-depth',
        question: 'Which design shows defense in depth?',
        correctId: 'c',
        options: [
          opt('a', 'One very strong perimeter firewall', 'One layer, however strong, is a single point of failure.'),
          opt('b', 'Antivirus on every laptop', 'Useful, but still a single layer.'),
          opt('c', 'A web application firewall, segmented subnets, least-privilege access and central logging', 'Yes: independent layers, so one failure is not a breach.'),
          opt('d', 'An encrypted VPN for all staff', 'A good control, but on its own it is one layer.'),
        ],
        explanation: 'Defense in depth layers independent controls so no single failure is enough.',
      },
      {
        id: 'ns-q-ids-ips',
        question: 'What does an intrusion prevention system (IPS) do that an intrusion detection system (IDS) does not?',
        correctId: 'a',
        options: [
          opt('a', 'Blocks suspicious traffic inline instead of only alerting', 'Yes. An IDS watches and alerts; an IPS sits in the path and can drop traffic.'),
          opt('b', 'Alerts on suspicious traffic without blocking it', 'That describes an IDS.'),
          opt('c', 'Encrypts traffic between sites', 'That is a VPN.'),
          opt('d', 'Works only on wireless networks', 'Both work on any network.'),
        ],
        explanation: 'IDS detects and alerts; IPS also blocks.',
      },
      {
        id: 'ns-q-vpn',
        question: 'Staff reach internal tools from public Wi-Fi. What does a VPN add?',
        correctId: 'd',
        options: [
          opt('a', 'It removes malware from the laptop', 'A VPN does not inspect or clean the device.'),
          opt('b', 'It replaces multi-factor authentication', 'A VPN protects the path; MFA protects the sign-in. You want both.'),
          opt('c', 'It hides the user from the company', 'It connects the user to the company’s network.'),
          opt('d', 'An encrypted tunnel, so others on the Wi-Fi cannot read or alter the traffic', 'Yes. It protects data on an untrusted network.'),
        ],
        explanation: 'A VPN protects traffic crossing an untrusted network.',
      },
    ],
  },
}

// ------------------------------------------------------------------ cloud platform foundations
const CLOUD: Skill = {
  goalId: 'cloud',
  slug: 'cloud-platform',
  name: 'Cloud platform foundations',
  competency: 'https://osn.example/rsd/cloud-platform-foundations',
  practice: [
    {
      id: 'cl-p-iaas-patching',
      question: 'You run a virtual machine on a cloud provider (infrastructure as a service). Who patches its operating system?',
      correctId: 'a',
      options: [
        opt('a', 'You, the customer', 'Yes. In IaaS the provider runs the hardware and hypervisor; the guest OS is yours.'),
        opt('b', 'The cloud provider', 'The provider patches what it runs: hardware, network, hypervisor.'),
        opt('c', 'No one: cloud machines patch themselves', 'Some services offer automatic patching, but you must turn it on and own it.'),
        opt('d', 'The hypervisor patches every guest', 'A hypervisor isolates guests; it does not patch them.'),
      ],
      explanation: 'Shared responsibility: in IaaS everything from the OS up is the customer’s.',
    },
    {
      id: 'cl-p-zones',
      question: 'Why run an application across two availability zones?',
      correctId: 'c',
      options: [
        opt('a', 'It costs less than one zone', 'It usually costs more: you run two copies.'),
        opt('b', 'Encryption requires it', 'Encryption works in a single zone.'),
        opt('c', 'The application keeps running if one zone fails', 'Yes. Zones are separate data centres within a region.'),
        opt('d', 'It makes the application global', 'Zones are within one region; global needs several regions.'),
      ],
      explanation: 'Multiple zones protect against the loss of one data centre.',
    },
    {
      id: 'cl-p-public-bucket',
      question: 'A storage bucket is set to public read. What is the main risk?',
      correctId: 'b',
      options: [
        opt('a', 'Uploads become slower', 'Access settings do not change speed.'),
        opt('b', 'Anyone who finds a file’s address can read it', 'Yes. Public buckets are a leading cause of cloud data leaks.'),
        opt('c', 'The storage bill doubles', 'Reads can cost money, but exposure is the main risk.'),
        opt('d', 'Only administrators can read it', 'Public read means anyone.'),
      ],
      explanation: 'Public read exposes every object to anyone with its address.',
    },
    {
      id: 'cl-p-autoscaling',
      question: 'What does autoscaling do?',
      correctId: 'd',
      options: [
        opt('a', 'Moves the application to a cheaper region at night', 'Region is chosen by you, not by autoscaling.'),
        opt('b', 'Upgrades the machine type when a patch is released', 'Scaling is about capacity, not patches.'),
        opt('c', 'Backs up the database as it grows', 'That is a backup policy.'),
        opt('d', 'Adds or removes instances as load changes', 'Yes: capacity follows demand.'),
      ],
      explanation: 'Autoscaling adjusts capacity to load.',
    },
  ],
  proof: {
    kind: 'items',
    assessmentId: 'cloud-proof-v1',
    cutScore: 0.75,
    items: [
      {
        id: 'cl-q-saas',
        question: 'Your organization uses a SaaS email service. What security work stays with your organization?',
        correctId: 'c',
        options: [
          opt('a', 'Patching the mail servers', 'In SaaS the provider runs and patches the servers.'),
          opt('b', 'Physical security of the data centre', 'Always the provider’s.'),
          opt('c', 'Who has accounts, how sign-in is configured, and what data is shared', 'Yes. Identities, configuration and data stay yours in every model.'),
          opt('d', 'Nothing: SaaS moves all security to the provider', 'Even in SaaS, access and data are the customer’s.'),
        ],
        explanation: 'Whatever the service model, identities, access settings and data remain the customer’s.',
      },
      {
        id: 'cl-q-backups',
        question: 'A team needs to restore its managed database to any moment in the last seven days. What should it enable?',
        correctId: 'a',
        options: [
          opt('a', 'Automated backups with point-in-time recovery kept for seven days', 'Yes. That gives restore to any second within the window.'),
          opt('b', 'One manual snapshot each Friday', 'That restores only to Fridays.'),
          opt('c', 'A read replica in another zone', 'A replica copies mistakes too: a deleted table is deleted on both.'),
          opt('d', 'A monthly export to storage', 'Up to a month of data would be lost.'),
        ],
        explanation: 'Point-in-time recovery needs continuous backups over the window.',
      },
      {
        id: 'cl-q-iac',
        question: 'What is the main security benefit of defining cloud infrastructure as code?',
        correctId: 'b',
        options: [
          opt('a', 'The infrastructure costs less', 'Cost may change, but that is not the security benefit.'),
          opt('b', 'Configuration is reviewed, repeatable, and drift from it can be detected', 'Yes. Changes go through review and the code is the record.'),
          opt('c', 'Security groups are no longer needed', 'Code defines them; it does not replace them.'),
          opt('d', 'Encryption is turned on everywhere automatically', 'Only if the code says so.'),
        ],
        explanation: 'Infrastructure as code makes security settings reviewable and reproducible.',
      },
      {
        id: 'cl-q-audit-log',
        question: 'Which log shows who changed a firewall (security group) rule yesterday?',
        correctId: 'd',
        options: [
          opt('a', 'The virtual machine’s system log', 'The change was made through the cloud’s API, not on the machine.'),
          opt('b', 'Network flow logs', 'Flow logs record traffic, not configuration changes.'),
          opt('c', 'The billing report', 'Billing shows costs, not who changed what.'),
          opt('d', 'The cloud audit log of API activity', 'Yes. Every control-plane change is recorded with who made it.'),
        ],
        explanation: 'Control-plane changes are recorded in the provider’s audit log.',
      },
    ],
  },
}

// ------------------------------------------------------------------ identity and access management
const IAM: Skill = {
  goalId: 'iam',
  slug: 'identity-access',
  name: 'Identity and access management',
  competency: 'https://osn.example/rsd/identity-and-access-management',
  practice: [
    {
      id: 'iam-p-least-privilege',
      question: 'A nightly reporting job needs to read files from one storage bucket. Which access should it get?',
      correctId: 'b',
      options: [
        opt('a', 'Storage administrator on the account', 'Convenient, but a bug or a stolen credential then reaches every bucket.'),
        opt('b', 'Read-only access to that one bucket', 'Least privilege: exactly the action and resource needed.'),
        opt('c', 'Read-only access to every bucket', 'Right action, wrong scope.'),
        opt('d', 'Read and write to that bucket, in case the format changes', 'Granting for a future need is how access creeps.'),
      ],
      explanation: 'Least privilege: the narrowest action on the narrowest resource.',
    },
    {
      id: 'iam-p-authn-authz',
      question: 'Multi-factor authentication mainly strengthens which part of access control?',
      correctId: 'a',
      options: [
        opt('a', 'Authentication: confidence that the person signing in is who they claim to be', 'Yes. It adds a second proof of identity.'),
        opt('b', 'Authorization: what the person may do once signed in', 'A signed-in administrator is still an administrator with MFA.'),
        opt('c', 'The audit log', 'Logging is separate.'),
        opt('d', 'Encryption at rest', 'Not an identity control.'),
      ],
      explanation: 'Authentication is who you are; authorization is what you may do.',
    },
    {
      id: 'iam-p-workload',
      question: 'An application on a virtual machine needs to call a cloud API. What is the safest way to give it credentials?',
      correctId: 'c',
      options: [
        opt('a', 'A long-lived access key in its configuration file', 'Static keys get copied into backups and repositories.'),
        opt('b', 'The administrator’s personal access key', 'Ties the workload to a person, and the log blames the wrong actor.'),
        opt('c', 'A role or managed identity attached to the machine, with short-lived credentials', 'Yes. Nothing secret is stored and credentials rotate on their own.'),
        opt('d', 'An access key baked into the machine image', 'Still a static key, now in every machine built from the image.'),
      ],
      explanation: 'Workloads get their own identity with short-lived credentials.',
    },
    {
      id: 'iam-p-groups',
      question: 'Three new analysts need the same access as the current analysts. What should you do?',
      correctId: 'd',
      options: [
        opt('a', 'Copy an existing analyst’s permissions onto each new user', 'Works today, then drifts.'),
        opt('b', 'Let them share an existing analyst’s account for now', 'Shared accounts break accountability.'),
        opt('c', 'Give them administrator access for the first week', '“Temporary” broad access is often forgotten.'),
        opt('d', 'Add them to the analyst group that holds the analyst role', 'Yes. Defined once, granted by membership, removed by membership.'),
      ],
      explanation: 'Grant access through groups and roles, not per person.',
    },
  ],
  proof: {
    kind: 'written',
    assessmentId: 'iam-access-review-v1',
    rubricId: 'iam-access-review@1',
    prompt:
      'Write a short access review of this account (about 150 to 300 words). For each finding, say what is wrong, what you would change, and why.',
    caseFile: [
      'A contractor’s engagement ended three weeks ago. Their user account is still active, and one of its access keys was used yesterday from an address the company does not recognise.',
      'The deployment pipeline signs in with an administrator’s long-lived access key, stored in the pipeline’s settings.',
      'Five developers each have full administrator access attached directly to their own user accounts, “to save time”.',
    ],
    criteria: [
      {
        id: 'offboarding',
        name: 'Offboarding and the suspicious key',
        description:
          'Says the contractor’s access must be removed completely (disable the user, deactivate or delete every access key, end active sessions), and that yesterday’s key use must be investigated as a possible incident.',
      },
      {
        id: 'workload-identity',
        name: 'Pipeline identity',
        description:
          'Replaces the pipeline’s stored administrator key with its own identity using short-lived credentials (a role or workload identity, for example through federation), scoped to what the pipeline deploys, and says the old key should be revoked.',
      },
      {
        id: 'least-privilege',
        name: 'Developer access',
        description:
          'Removes the directly attached administrator access and grants developers scoped permissions through a group or role, with any administrator access kept rare, approved and time-limited.',
      },
    ],
  },
}

export const SKILLS: Skill[] = [NETSEC, CLOUD, IAM]
export const skillByGoal = Object.fromEntries(SKILLS.map((s) => [s.goalId, s])) as Record<string, Skill>

// ------------------------------------------------------------------ stored results

export interface ItemResult {
  chosen: string
  correct: boolean
  answeredAt: string
}
export interface WrittenResult {
  passed: boolean
  criteria: { criterion: string; met: boolean }[]
  submissionId: string | null
  replayed: boolean
  digest: string | null
  attempt: number
  gradedAt: string
}
export interface Estimate {
  mastery: number
  confidence: number
  evidenceCount: number
  band: string
}

export interface SkillState {
  items: Record<string, ItemResult>
  written: WrittenResult | null
  estimate: Estimate | null
}

const round2 = (x: number) => Math.round(x * 100) / 100

export interface ProofTally {
  complete: boolean
  passed: boolean
  correct?: number
  total?: number
  score?: number
  met?: number
}

export function proofTally(skill: Skill, st: SkillState): ProofTally {
  if (skill.proof.kind === 'items') {
    const items = skill.proof.items
    const done = items.filter((i) => st.items[i.id])
    const correct = done.filter((i) => st.items[i.id].correct).length
    const score = round2(correct / items.length)
    const complete = done.length === items.length
    return { complete, passed: complete && score >= skill.proof.cutScore, correct, total: items.length, score }
  }
  const w = st.written
  if (!w) return { complete: false, passed: false }
  const met = w.criteria.filter((c) => c.met).length
  const allMet = met === skill.proof.criteria.length
  return { complete: true, passed: w.passed && allMet && !!w.digest, met, total: skill.proof.criteria.length }
}

/**
 * Build the claim packet for the claims the learner asked to add to LearnCard. Skill claims are
 * issuer-attested (a proof backs them); the certificate claim rests on the three skill claims;
 * estimates are model-inferred and travel only as context.
 */
export function buildPacket(
  states: Record<string, SkillState>,
  requested: string[],
  now = new Date(),
) {
  const evidence: Record<string, unknown>[] = []
  const claims: Record<string, unknown>[] = []
  const proven: string[] = []

  for (const skill of SKILLS) {
    const st = states[skill.goalId]
    if (!st) continue
    const t = proofTally(skill, st)
    const p = skill.proof
    let cites: string[] = []
    if (p.kind === 'items') {
      for (const i of p.items) {
        const r = st.items[i.id]
        if (!r) continue
        evidence.push({
          kind: 'item',
          itemId: i.id,
          goalId: skill.goalId,
          assessmentId: p.assessmentId,
          correct: r.correct,
          answeredAt: r.answeredAt,
          evaluator: 'key',
        })
        cites.push(i.id)
      }
    } else if (st.written) {
      const w = st.written
      const evidenceId = `lazuli:submission:${w.submissionId ?? 'unrecorded'}`
      evidence.push({
        kind: 'submission',
        evidenceId,
        goalId: skill.goalId,
        assessmentId: p.assessmentId,
        genre: 'written-response',
        digest: w.digest,
        evaluation: {
          evaluator: 'ai-rubric',
          rubric: p.rubricId,
          criteria: w.criteria,
          passed: w.passed,
          replayed: w.replayed,
          attempt: w.attempt,
          gradedAt: w.gradedAt,
        },
      })
      cites = [evidenceId]
    }

    if (t.passed) proven.push(skill.goalId)
    if (t.passed && requested.includes(skill.goalId)) {
      claims.push(
        p.kind === 'items'
          ? {
              id: `skill:${skill.goalId}`,
              kind: 'skill',
              declarationType: 'issuer-attested',
              competency: skill.competency,
              assessment: p.assessmentId,
              evaluator: 'key',
              result: { correct: t.correct, total: t.total, score: t.score, cutScore: p.cutScore },
              statement: `Answered ${t.correct} of ${t.total} proof items correctly (score ${t.score!.toFixed(2)}; cut score ${p.cutScore.toFixed(2)}).`,
              cites,
            }
          : {
              id: `skill:${skill.goalId}`,
              kind: 'skill',
              declarationType: 'issuer-attested',
              competency: skill.competency,
              assessment: p.assessmentId,
              evaluator: 'ai-rubric',
              result: { criteriaMet: t.met, criteriaTotal: t.total },
              statement: `Met ${t.met} of ${t.total} rubric criteria on a written access review, graded by AI against the rubric.`,
              cites,
            },
      )
    }

    if (st.estimate && st.estimate.evidenceCount > 0) {
      const n = Math.round(st.estimate.evidenceCount)
      claims.push({
        id: `estimate:${skill.goalId}`,
        kind: 'estimate',
        declarationType: 'model-inferred',
        competency: skill.competency,
        model: 'lazuli-goal-mastery (Beta-Bernoulli)',
        validUntil: new Date(now.getTime() + ESTIMATE_VALID_DAYS * 86400000).toISOString(),
        result: { pKnown: round2(st.estimate.mastery), confidence: round2(st.estimate.confidence), evidenceCount: n },
        band: st.estimate.band,
        statement: `Model estimate of mastery ${round2(st.estimate.mastery).toFixed(2)} from ${n} observations.`,
        cites: [],
      })
    }
  }

  if (requested.includes('certificate') && SKILLS.every((s) => proven.includes(s.goalId))) {
    claims.push({
      id: 'certificate',
      kind: 'certificate',
      declarationType: 'issuer-attested',
      certificate: CERTIFICATE.id,
      requires: SKILLS.map((s) => `skill:${s.goalId}`),
      result: { skills: SKILLS.length },
      statement: `Demonstrated all ${SKILLS.length} required skills.`,
      cites: [],
    })
  }

  return {
    spec: SPEC,
    synthetic: true,
    ...(TEST_RUNS ? { testMode: true } : {}),
    generatedAt: now.toISOString(),
    source: { platform: 'lazuli', courseId: COURSE_ID },
    competencies: SKILLS.map((s) => ({ id: s.competency, name: s.name, goalId: s.goalId })),
    certificate: { ...CERTIFICATE, requires: SKILLS.map((s) => s.competency) },
    assessments: SKILLS.map((s) =>
      s.proof.kind === 'items'
        ? { id: s.proof.assessmentId, goalId: s.goalId, kind: 'items', itemIds: s.proof.items.map((i) => i.id), cutScore: s.proof.cutScore, maxAttempts: 1 }
        : { id: s.proof.assessmentId, goalId: s.goalId, kind: 'written', rubric: s.proof.rubricId, criteria: s.proof.criteria.map((c) => c.id), required: s.proof.criteria.map((c) => c.id), maxAttempts: 2 },
    ),
    evidence,
    claims,
  }
}
