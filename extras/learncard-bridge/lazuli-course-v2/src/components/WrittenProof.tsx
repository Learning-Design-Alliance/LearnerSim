import './Skills.css'
import { useRef } from 'react'
import { useRemoteState } from '@lazuli-ai/sdk/react'
import type { GradeResult } from '@lazuli-ai/sdk'
import { FreeResponse } from './FreeResponse'
import type { Skill, WrittenResult } from '../content/skills'
import { checkId, writtenKey } from './SkillState'

/** SHA-256 of the answer as written (trimmed, NFC), as `sha256:<hex>`; null where unavailable. */
async function digestOf(text: string): Promise<string | null> {
  try {
    const bytes = new TextEncoder().encode(text.trim().normalize('NFC'))
    const hash = await crypto.subtle.digest('SHA-256', bytes)
    return 'sha256:' + Array.from(new Uint8Array(hash), (b) => b.toString(16).padStart(2, '0')).join('')
  } catch {
    return null
  }
}

/**
 * The AI-graded proof: a written task graded by the host against a rubric whose criteria all
 * evidence the skill's goal and are all required. What the claim packet keeps from it: which
 * criteria were met, whether it passed, the grading run's submission id, and a digest of the
 * answer. The answer itself stays in Lazuli with the graded submission.
 */
export function WrittenProof({ skill, run = 0 }: { skill: Skill; run?: number }) {
  const proof = skill.proof
  const textRef = useRef('')
  const [stored, setStored] = useRemoteState<WrittenResult | null>(writtenKey(skill.goalId, run), null)
  if (proof.kind !== 'written') return null

  const prompt = [
    proof.prompt,
    '',
    'Case file:',
    ...proof.caseFile.map((c, i) => `${i + 1}. ${c}`),
  ].join('\n')

  async function onGraded(result: GradeResult) {
    const r = result as GradeResult & { submissionId?: string; replayed?: boolean }
    const submissionId = r.submissionId ?? null
    // A restored grade fires this too: keep what is stored when it is the same grading.
    if (stored && stored.submissionId === submissionId && stored.digest) return
    const byName = new Map(r.perCriterion.map((c) => [c.name, c.met]))
    const text = textRef.current
    setStored({
      passed: r.passed,
      criteria: proof.kind === 'written' ? proof.criteria.map((c) => ({ criterion: c.id, met: byName.get(c.name) === true })) : [],
      submissionId,
      replayed: r.replayed === true,
      digest: text.trim() ? await digestOf(text) : (stored?.digest ?? null),
      attempt: stored && stored.submissionId !== submissionId ? stored.attempt + 1 : (stored?.attempt ?? 1),
      gradedAt: new Date().toISOString(),
    })
  }

  return (
    <div className="wp">
      <p className="wp__task">{proof.prompt}</p>
      <ol className="wp__case" aria-label="Case file">
        {proof.caseFile.map((c) => (
          <li key={c}>{c}</li>
        ))}
      </ol>
      <p className="muted-note">
        Graded by AI against three criteria, all required: {proof.criteria.map((c) => c.name.toLowerCase()).join('; ')}.
        You have two attempts.
      </p>
      <FreeResponse
        id={checkId(proof.assessmentId, run)}
        title="Access review (written proof)"
        prompt={prompt}
        promptContent={<span className="sr-only">Your access review</span>}
        rubric={proof.criteria.map((c) => ({
          name: c.name,
          description: c.description,
          goalId: skill.goalId,
          required: true,
        }))}
        threshold={0.67}
        maxAttempts={2}
        onGraded={onGraded}
        renderInput={({ text, setText, disabled, labelledBy }) => {
          textRef.current = text
          return (
            <textarea
              className="wp__box"
              aria-labelledby={labelledBy}
              value={text}
              disabled={disabled}
              rows={10}
              onChange={(e) => setText(e.target.value)}
              placeholder="Finding 1: …"
            />
          )
        }}
      />
    </div>
  )
}
