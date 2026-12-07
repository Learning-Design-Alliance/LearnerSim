import './Skills.css'
import type { ReactNode } from 'react'
import { useCheckState } from '@lazuli-ai/sdk/react'
import { Lesson } from './Lesson'
import { MultipleChoice } from './MultipleChoice'
import { ProofItem } from './ProofItem'
import { WrittenProof } from './WrittenProof'
import { useReadiness, useSkillState } from './SkillState'
import { proofTally, type Item, type Skill } from '../content/skills'

/** Whether a practice item's latest answer is correct (read from the check's own saved state). */
function usePracticeCorrect(item: Item): boolean {
  const { value } = useCheckState<unknown>(item.id, null)
  const chosen = (value as { current?: { chosen?: string } } | null)?.current?.chosen
  return chosen === item.correctId
}

/**
 * A skill lesson: a short explanation (children), practice that moves Lazuli's mastery estimate,
 * a readiness gate, then the proof. Mastery says the learner is ready; only the proof makes the
 * skill proven.
 */
export function SkillLesson({
  skill,
  title,
  objective,
  children,
}: {
  skill: Skill
  title: string
  objective: string
  children: ReactNode
}) {
  const r = useReadiness(skill.goalId)
  const correct = skill.practice.map((i) => usePracticeCorrect(i)) // constant length
  const allCorrect = correct.every(Boolean)
  const ready = r.ready || (allCorrect && r.evidenceCount > 0)
  const { state, loading } = useSkillState(skill)
  const t = proofTally(skill, state)
  const proof = skill.proof

  return (
    <Lesson title={title} objective={objective}>
      {children}

      <h2>Practice</h2>
      <p>
        Practice as much as you like: you can retry each question. Each answer moves Lazuli’s
        estimate of how well you know this skill.
      </p>
      {skill.practice.map((item) => (
        <MultipleChoice
          key={item.id}
          id={item.id}
          question={item.question}
          options={item.options}
          correctId={item.correctId}
          explanation={item.explanation}
          goals={[skill.goalId]}
        />
      ))}

      <section className="gate" aria-labelledby={`${skill.slug}-gate`}>
        <h2 id={`${skill.slug}-gate`}>Ready for the proof?</h2>
        <p>
          Lazuli’s estimate: <strong>{r.band.label}</strong>
          {r.evidenceCount > 0 && <> ({r.evidenceCount} answers so far)</>}. Practice:{' '}
          {correct.filter(Boolean).length} of {skill.practice.length} currently correct.
        </p>
        {!ready ? (
          <p className="muted-note">
            The proof opens when the estimate reads secure, or when every practice question is
            answered correctly. The estimate is a guide, not a credential: it only decides when you
            are ready to show the skill.
          </p>
        ) : (
          <p className="verdict is-good">
            <strong>Ready.</strong> The proof below is what can become a credential.
          </p>
        )}
      </section>

      {ready && (
        <section className="proof" aria-labelledby={`${skill.slug}-proof`}>
          <h2 id={`${skill.slug}-proof`}>Proof</h2>
          {proof.kind === 'items' ? (
            <>
              <p>
                Four new questions, one attempt each. You prove the skill with{' '}
                {Math.ceil(proof.cutScore * proof.items.length)} of {proof.items.length} correct.
              </p>
              {proof.items.map((item, i) => (
                <ProofItem key={item.id} item={item} n={i + 1} of={proof.items.length} goalId={skill.goalId} />
              ))}
            </>
          ) : (
            <WrittenProof skill={skill} />
          )}
          <div aria-live="polite">
            {!loading && t.complete && (
              <p className={'verdict ' + (t.passed ? 'is-good' : 'is-bad')}>
                <strong>{t.passed ? 'Skill proven. ' : 'Not proven yet. '}</strong>
                {t.passed
                  ? 'You can add it to your LearnCard on the “Add to LearnCard” page.'
                  : proof.kind === 'written'
                    ? 'Every criterion must be met. Revise and resubmit if you have an attempt left.'
                    : 'The proof is one attempt per item, so this skill stays unproven in this demo.'}
              </p>
            )}
          </div>
        </section>
      )}
    </Lesson>
  )
}
