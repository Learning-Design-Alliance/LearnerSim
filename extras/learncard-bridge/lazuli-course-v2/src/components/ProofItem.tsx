import './Skills.css'
import { useId, useState } from 'react'
import { useCheck, useRemoteState } from '@lazuli-ai/sdk/react'
import { Check, Cross } from './icons'
import type { Item, ItemResult } from '../content/skills'
import { checkId, itemKey } from './SkillState'

/**
 * One proof item: pick, then submit. One attempt per run, because a pass can become a credential.
 * The platform records goal evidence through `useCheck`; the same answer is also stored under its
 * own key for the claim packet. `run` > 0 (a test run) gives the check a fresh id and key.
 */
export function ProofItem({ item, n, of, goalId, run = 0 }: { item: Item; n: number; of: number; goalId: string; run?: number }) {
  const id = checkId(item.id, run)
  const { current, record, loading } = useCheck<{ chosen: string }>({
    id,
    kind: 'multiple-choice',
    goals: [goalId],
    title: item.question,
    maxAttempts: 1,
  })
  const [, setStored] = useRemoteState<ItemResult | null>(itemKey(item.id, run), null)
  const [pick, setPick] = useState<string | null>(null)
  const legendId = useId()
  const chosen = current?.chosen ?? null
  const answered = chosen !== null

  function submit() {
    if (!pick || answered) return
    const correct = pick === item.correctId
    const label = item.options.find((o) => o.id === pick)?.label
    record(correct ? 'correct' : 'incorrect', {
      current: { chosen: pick },
      summary: label,
      selection: { ids: [pick], ...(label ? { labels: [label] } : {}) },
    })
    setStored({ chosen: pick, correct, answeredAt: new Date().toISOString() })
  }

  return (
    <section className="pi" id={id}>
      <fieldset className="pi__set" aria-describedby={legendId}>
        <legend className="pi__q" id={legendId}>
          <span className="pi__n">
            Proof item {n} of {of}
          </span>
          {item.question}
        </legend>
        {!loading &&
          item.options.map((o) => {
            const state = !answered
              ? ''
              : o.id === item.correctId
                ? ' is-correct'
                : o.id === chosen
                  ? ' is-wrong'
                  : ' is-idle'
            return (
              <div key={o.id} className={'pi__opt' + state}>
                <label>
                  <input
                    type="radio"
                    name={id}
                    value={o.id}
                    checked={answered ? o.id === chosen : o.id === pick}
                    disabled={answered}
                    onChange={() => setPick(o.id)}
                  />
                  <span>{o.label}</span>
                  {answered && o.id === item.correctId && (
                    <span className="pi__mark">
                      <Check />
                      <span className="sr-only">, correct answer</span>
                    </span>
                  )}
                  {answered && o.id === chosen && o.id !== item.correctId && (
                    <span className="pi__mark">
                      <Cross />
                      <span className="sr-only">, your answer</span>
                    </span>
                  )}
                </label>
                {answered && <p className="pi__fb">{o.feedback}</p>}
              </div>
            )
          })}
      </fieldset>
      {!loading && !answered && (
        <div className="pi__actions">
          <button type="button" className="btn-primary" disabled={!pick} onClick={submit}>
            Submit answer
          </button>
          <span className="muted-note">One attempt.</span>
        </div>
      )}
      <div aria-live="polite">
        {answered && (
          <p className={'verdict' + (chosen === item.correctId ? ' is-good' : ' is-bad')}>
            <strong>{chosen === item.correctId ? 'Correct. ' : 'Not quite. '}</strong>
            {item.explanation}
          </p>
        )}
      </div>
    </section>
  )
}
