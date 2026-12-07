import { SkillLesson } from '../components/SkillLesson'
import { skillByGoal } from '../content/skills'

export default function CloudPlatform() {
  return (
    <SkillLesson
      skill={skillByGoal.cloud}
      title="Cloud Platform Foundations"
      objective="Apply shared responsibility and core platform settings to keep cloud services safe and recoverable."
    >
      <p>
        In the cloud, security is <strong>shared</strong>: the provider secures what it runs, and
        you secure what you put on it and how you configure it. Whatever the service model, your
        identities, your settings and your data stay yours. Most cloud incidents come from settings
        rather than exotic attacks: a public bucket, a missing backup, a change no one can trace.
      </p>
    </SkillLesson>
  )
}
