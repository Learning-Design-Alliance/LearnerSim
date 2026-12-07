import type { LearningGoal } from '@lazuli-ai/sdk'

/**
 * One competency, matching the storyboard's "Identity and access management" (the one Dana's
 * model estimate calls likely known but no credential proves). The id is the durable contract:
 * the claim packet names it as `competency.goalId`, and the LearnCard bridge checks every cited
 * item against it.
 */
export const goals: LearningGoal[] = [
  {
    id: 'iam',
    name: 'Apply identity and access management principles to cloud access decisions',
    description:
      'Choose access that follows least privilege, tell authentication from authorization, give workloads identities instead of stored keys, manage access through groups and roles, revoke access fully at offboarding, and predict how an explicit deny resolves a conflict.',
  },
]
