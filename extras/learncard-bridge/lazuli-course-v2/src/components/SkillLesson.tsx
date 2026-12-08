import './Skills.css'
import type { ReactNode } from 'react'
import { useCheckState } from '@lazuli-ai/sdk/react'
import { Lesson } from './Lesson'
import { MultipleChoice } from './MultipleChoice'
import { ProofItem } from './ProofItem'
import { WrittenProof } from './WrittenProof'
import { useReadiness, useRun, useSkillState } from './SkillState'
import { TEST_RUNS, proofTally, type Item, type Skill } from '../content/skills'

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
  const { run, setRun, loading: runLoading } = useRun(skill.goalId)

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

      {ready && !runLoading && (
        <ProofSection key={run} skill={skill} run={run} onNewRun={() => setRun(run + 1)} />
      )}
    </Lesson>
  )
}

/** The proof for one run. Mounted under key={run}, so its state keys never change while mounted. */
function ProofSection({ skill, run, onNewRun }: { skill: Skill; run: number; onNewRun: () => void }) {
  const { state, loading } = useSkillState(skill, run)
  const t = proofTally(skill, state)
  const proof = skill.proof
  const started = proof.kind === 'items' ? Object.keys(state.items).length > 0 : !!state.written

  return (
    <section className="proof" aria-labelledby={`${skill.slug}-proof`}>
      <h2 id={`${skill.slug}-proof`}>Proof</h2>
      {proof.kind === 'items' ? (
        <>
          <p>
            Four new questions, one attempt each. You prove the skill with{' '}
            {Math.ceil(proof.cutScore * proof.items.length)} of {proof.items.length} correct.
          </p>
          {proof.items.map((item, i) => (
            <ProofItem key={item.id} item={item} n={i + 1} of={proof.items.length} goalId={skill.goalId} run={run} />
          ))}
        </>
      ) : (
        <WrittenProof skill={skill} run={run} />
      )}
      <div aria-live="polite">
        {!loading && t.complete && (
          <p className={'verdict ' + (t.passed ? 'is-good' : 'is-bad')}>
            <strong>{t.passed ? 'Skill proven. ' : 'Not proven yet. '}</strong>
            {t.passed
              ? 'You can add it to your LearnCard on the “Add to LearnCard” page.'
              : proof.kind === 'written'
                ? 'Every criterion must be met. Revise and resubmit if you have an attempt left.'
                : TEST_RUNS
                  ? 'The proof is one attempt per item. In test mode you can start a new run below.'
                  : 'The proof is one attempt per item, so this skill stays unproven in this demo.'}
          </p>
        )}
      </div>
      {TEST_RUNS && started && !loading && (
        <div className="test-run">
          <p className="muted-note">
            <strong>Test mode{run > 0 ? `, run ${run + 1}` : ''}.</strong> A new run gives this proof
            fresh questions to answer and a fresh grade, with the same rules. Requests made in test
            mode are marked as tests and go to the LearnCard staging network only.
          </p>
          <button type="button" className="btn-secondary" onClick={onNewRun}>
            Start a new test run of this proof
          </button>
        </div>
      )}
    </section>
  )
}
