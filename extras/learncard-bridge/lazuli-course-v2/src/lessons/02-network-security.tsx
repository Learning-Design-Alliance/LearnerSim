import { SkillLesson } from '../components/SkillLesson'
import { skillByGoal } from '../content/skills'

export default function NetworkSecurity() {
  return (
    <SkillLesson
      skill={skillByGoal.netsec}
      title="Network Security Fundamentals"
      objective="Choose network controls that limit exposure and contain a compromise."
    >
      <p>
        Network controls decide who can reach what. Three ideas carry most of the weight: start
        from <strong>deny</strong> and open only what a service needs; <strong>encrypt</strong>{' '}
        traffic that crosses networks you do not control; and <strong>segment</strong> systems so
        that one compromise cannot reach everything. No single control is enough, so good designs
        layer them.
      </p>
    </SkillLesson>
  )
}
