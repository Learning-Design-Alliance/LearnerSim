import { SkillLesson } from '../components/SkillLesson'
import { skillByGoal } from '../content/skills'

export default function IdentityAccess() {
  return (
    <SkillLesson
      skill={skillByGoal.iam}
      title="Identity and Access Management"
      objective="Review an account’s access and recommend changes that follow least privilege."
    >
      <p>
        Identity is the new perimeter: in the cloud, most access goes through accounts, roles and
        keys rather than network paths. Give each person and each workload its{' '}
        <strong>own identity</strong>, grant the <strong>least privilege</strong> it needs through
        groups and roles, prefer <strong>short-lived credentials</strong> to stored keys, and remove
        access <strong>completely</strong> when someone leaves.
      </p>
      <p>
        The proof for this skill is a written access review, graded by AI against a rubric. That
        tests whether you can apply the ideas to a messy, real situation, not only recognise them.
      </p>
    </SkillLesson>
  )
}
