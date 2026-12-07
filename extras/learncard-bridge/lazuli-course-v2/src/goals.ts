import type { LearningGoal } from '@lazuli-ai/sdk'

/**
 * Three skills from the storyboard's cloud security analyst role. Together they make the Cloud
 * Security Foundations certificate (src/content/skills.ts, CERTIFICATE), which is a credential,
 * not a goal: it is earned by proving all three. The ids are the durable contract: the claim
 * packet names each as a competency's `goalId`, and the LearnCard bridge checks every cited piece
 * of evidence against it.
 */
export const goals: LearningGoal[] = [
  {
    id: 'netsec',
    name: 'Choose network controls that limit exposure and contain a compromise',
    description:
      'Default-deny filtering, transport encryption, segmentation, restricting admin services, stateful filtering, layered defences, detection versus prevention, and protecting traffic on untrusted networks.',
  },
  {
    id: 'cloud',
    name: 'Apply shared responsibility and core platform settings to keep cloud services safe and recoverable',
    description:
      'Who secures what in each service model, zones for resilience, storage exposure, scaling, point-in-time recovery, infrastructure as code, and audit logs.',
  },
  {
    id: 'iam',
    name: 'Review an account’s access and recommend changes that follow least privilege',
    description:
      'Least privilege, authentication versus authorization, workload identities with short-lived credentials, role-based access through groups, and complete offboarding.',
  },
]
