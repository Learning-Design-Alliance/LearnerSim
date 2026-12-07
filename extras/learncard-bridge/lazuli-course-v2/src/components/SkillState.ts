import { useGoalProgress, useRemoteState } from '@lazuli-ai/sdk/react'
import { statusBand } from '@lazuli-ai/sdk'
import { SKILLS, STATE, type ItemResult, type Skill, type SkillState, type WrittenResult } from '../content/skills'

/** Remote-state keys: one per proof item and one per written proof, so writes never collide. */
export const itemKey = (itemId: string) => `${STATE}:item:${itemId}`
export const writtenKey = (goalId: string) => `${STATE}:written:${goalId}`
export const REQUESTED_KEY = `${STATE}:requested`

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
 * One skill's stored proof results and current estimate. The hooks run in a fixed order (the item
 * lists are constants), so this is safe to call once per skill.
 */
export function useSkillState(skill: Skill): { state: SkillState; loading: boolean } {
  let loading = false
  const items: Record<string, ItemResult> = {}
  const proofItems = skill.proof.kind === 'items' ? skill.proof.items : []
  for (const item of proofItems) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const [value, , meta] = useRemoteState<ItemResult | null>(itemKey(item.id), null)
    if (meta.loading) loading = true
    if (value) items[item.id] = value
  }
  const [written, , wmeta] = useRemoteState<WrittenResult | null>(writtenKey(skill.goalId), null)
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

/** Every skill's state, keyed by goal id. SKILLS is constant, so the hook order is stable. */
export function useAllSkillStates() {
  const states: Record<string, SkillState> = {}
  let loading = false
  for (const s of SKILLS) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const r = useSkillState(s)
    states[s.goalId] = r.state
    if (r.loading) loading = true
  }
  return { states, loading }
}
