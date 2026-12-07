// Regenerate the fixtures from the course's own packet builder (Node 22.6 or later):
//   node --experimental-strip-types --no-warnings fixtures/make_fixtures.mts fixtures
import { ITEMS, buildPacket } from '../lazuli-course/src/content/iam.ts'
import { writeFileSync } from 'node:fs'
const out = process.argv[2]
const now = new Date('2026-12-07T20:00:00Z')
const at = (k: number) => new Date(now.getTime() - (6 - k) * 60000).toISOString()
const res = (wrong: string[]) => Object.fromEntries(ITEMS.map((it, k) => [it.id, {
  chosen: wrong.includes(it.id) ? 'x' : it.correctId, correct: !wrong.includes(it.id), answeredAt: at(k) }]))
const est = (m: number) => ({ mastery: m, confidence: 0.71, evidenceCount: 6 })
const w = (name: string, p: unknown) => writeFileSync(`${out}/${name}.json`, JSON.stringify(p, null, 2) + '\n')
w('dana-pass', buildPacket(res(['iam-explicit-deny']), est(0.8312), now))
w('dana-not-yet', buildPacket(res(['iam-explicit-deny', 'iam-offboarding', 'iam-workload-identity']), est(0.5507), now))
w('dana-incomplete', buildPacket(Object.fromEntries(Object.entries(res([])).slice(0, 3)), est(0.6402), now))
