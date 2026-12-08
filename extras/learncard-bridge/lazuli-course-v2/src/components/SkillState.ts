import { useGoalProgress, useRemoteState } from '@lazuli-ai/sdk/react'
import { statusBand } from '@lazuli-ai/sdk'
import { SKILLS, STATE, type ItemResult, type Skill, type SkillState, type WrittenResult } from '../content/skills'

/**
 * Test runs (TEST_RUNS in content/skills.ts). Each skill has a run number, 0 at first. A new run
 * gives every proof check a fresh id and fresh stored results, so the learner gets a fresh
 * attempt and a fresh AI grade (not a replay), while each run keeps the real rules: one attempt
 * per item, two for the written proof. Run 0 keeps the original ids and keys.
 */
export const runKey = (goalId: string) => `${STATE}:run:${goalId}`
const runPrefix = (run: number) => (run > 0 ? `${STATE}:r${run}` : STATE)
export const checkId = (id: string, run: number) => (run > 0 ? `${id}-r${run}` : id)

/** Remote-state keys: one per proof item and one per written proof, so writes never collide. */
export const itemKey = (itemId: string, run = 0) => `${runPrefix(run)}:item:${itemId}`
export const writtenKey = (goalId: string, run = 0) => `${runPrefix(run)}:written:${goalId}`
export const REQUESTED_KEY = `${STATE}:requested`

/** A skill's current test run. Render run-dependent parts only once `loading` is false, keyed by run. */
export function useRun(goalId: string) {
  const [run, setRun, meta] = useRemoteState<number>(runKey(goalId), 0)
  return { run: run ?? 0, setRun, loading: meta.loading }
}

/** Whether a goal reads "secure" in Lazuli's mastery model: the gate in front of each proof. */
export function useReadiness(goalId: string) {
  const { progress } = useGoalProgress(goalId)
  const mastery = progress?.mastery ?? 0.5
  const confidence = progress?.confidence ?? 0
  const evidenceCount = progress?.evidenceCount ?? 0
  const band = statusBand(mastery, confidence)
  return { mastery, confidence, evidenceCount, band, ready: band.id === 'secure', known: !!progress }
}

/**
 * One skill's stored proof results (for one run) and current estimate. The hooks run in a fixed
 * order (the item lists are constants), so this is safe to call once per skill. Callers mount it
 * under a key that includes the run, so the state keys never change under a live hook.
 */
export function useSkillState(skill: Skill, run = 0): { state: SkillState; loading: boolean } {
  let loading = false
  const items: Record<string, ItemResult> = {}
  const proofItems = skill.proof.kind === 'items' ? skill.proof.items : []
  for (const item of proofItems) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const [value, , meta] = useRemoteState<ItemResult | null>(itemKey(item.id, run), null)
    if (meta.loading) loading = true
    if (value) items[item.id] = value
  }
  const [written, , wmeta] = useRemoteState<WrittenResult | null>(writtenKey(skill.goalId, run), null)
  if (wmeta.loading) loading = true
  const r = useReadiness(skill.goalId)
  return {
    state: {
      items,
      written: skill.proof.kind === 'written' ? written : null,
      estimate: r.known
        ? { mastery: r.mastery, confidence: r.confidence, evidenceCount: r.evidenceCount, band: r.band.id }
        : null,
    },
    loading,
  }
}

/** Every skill's current run number. SKILLS is constant, so the hook order is stable. */
export function useAllRuns() {
  const runs: Record<string, number> = {}
  let loading = false
  for (const s of SKILLS) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const r = useRun(s.goalId)
    runs[s.goalId] = r.run
    if (r.loading) loading = true
  }
  return { runs, loading }
}

/** Every skill's state for the given runs, keyed by goal id. Mount under a key built from `runs`. */
export function useAllSkillStates(runs: Record<string, number> = {}) {
  const states: Record<string, SkillState> = {}
  let loading = false
  for (const s of SKILLS) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const r = useSkillState(s, runs[s.goalId] ?? 0)
    states[s.goalId] = r.state
    if (r.loading) loading = true
  }
  return { states, loading }
}
