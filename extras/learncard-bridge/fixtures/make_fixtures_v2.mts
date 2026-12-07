// Regenerate the spec 0.2 fixtures from the v2 course's own packet builder (Node 22.6 or later):
//   node --experimental-strip-types --no-warnings fixtures/make_fixtures_v2.mts fixtures
import { SKILLS, buildPacket } from '../lazuli-course-v2/src/content/skills.ts'
import { writeFileSync } from 'node:fs'
const out = process.argv[2]
const now = new Date('2026-12-07T20:00:00Z')
const at = (k: number) => new Date(now.getTime() - (20 - k) * 60000).toISOString()
const [NETSEC, CLOUD, IAM] = SKILLS
const items = (skill: typeof NETSEC, wrong: string[]) => skill.proof.kind !== 'items' ? {} :
  Object.fromEntries(skill.proof.items.map((it, k) => [it.id, {
    chosen: wrong.includes(it.id) ? 'x' : it.correctId, correct: !wrong.includes(it.id), answeredAt: at(k) }]))
const written = (unmet: string[]) => ({
  passed: unmet.length === 0,
  criteria: IAM.proof.kind === 'written' ? IAM.proof.criteria.map((c) => ({ criterion: c.id, met: !unmet.includes(c.id) })) : [],
  submissionId: 'sub-demo-0001', replayed: false,
  digest: 'sha256:' + 'a3'.repeat(32), attempt: 1, gradedAt: at(15),
})
const est = (m: number) => ({ mastery: m, confidence: 0.74, evidenceCount: 8, band: m >= 0.8 ? 'secure' : 'developing' })
const states = (iamUnmet: string[], cloudWrong: string[] = ['cl-q-iac']) => ({
  netsec: { items: items(NETSEC, []), written: null, estimate: est(0.86) },
  cloud: { items: items(CLOUD, cloudWrong), written: null, estimate: est(0.81) },
  iam: { items: {}, written: written(iamUnmet), estimate: est(0.83) },
})
const all = ['netsec', 'cloud', 'iam', 'certificate']
const w = (name: string, p: unknown) => writeFileSync(`${out}/${name}.json`, JSON.stringify(p, null, 2) + '\n')
w('dana-v2-certificate', buildPacket(states([]), all, now))
w('dana-v2-two-skills', buildPacket(states([]), ['netsec', 'iam'], now))
w('dana-v2-iam-not-yet', buildPacket(states(['workload-identity']), all, now))
w('dana-v2-cloud-not-yet', buildPacket(states([], ['cl-q-iac', 'cl-q-saas']), all, now))
