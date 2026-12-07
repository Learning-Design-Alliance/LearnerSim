import './ClaimAssessment.css'
import { useId, useState } from 'react'
import { useCheck, useRemoteState } from '@lazuli-ai/sdk/react'
import { Check, Cross } from './icons'
import { ITEMS, STATE_KEY, type Item, type ItemResult, type Results } from '../content/iam'

const keyFor = (itemId: string) => `${STATE_KEY}:${itemId}`

/**
 * Every item's stored result, read back for the claim packet. One remote key per item (not one
 * shared map), so two answers in quick succession can never overwrite each other. ITEMS is a
 * constant, so the hooks below are called in the same order on every render.
 */
export function useResults(): { results: Results; loading: boolean } {
  const results: Results = {}
  let loading = false
  for (const item of ITEMS) {
    // eslint-disable-next-line react-hooks/rules-of-hooks
    const [value, , meta] = useRemoteState<ItemResult | null>(keyFor(item.id), null)
    if (meta.loading) loading = true
    if (value) results[item.id] = value
  }
  return { results, loading }
}

/**
 * One summative item: pick an option, then submit. One attempt only, because this answer can end
 * up inside a credential. The platform records goal evidence through `useCheck`; the same answer
 * is also stored under its own key for the claim packet.
 */
export function ClaimItem({ item, n, goals }: { item: Item; n: number; goals: string[] }) {
  const { current, record, loading } = useCheck<{ chosen: string }>({
    id: item.id,
    kind: 'multiple-choice',
    goals,
    title: item.question,
    maxAttempts: 1,
  })
  const [, setStored] = useRemoteState<ItemResult | null>(keyFor(item.id), null)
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
    <section className="ci" id={item.id}>
      <fieldset className="ci__set" aria-describedby={legendId}>
        <legend className="ci__q" id={legendId}>
          <span className="ci__n">Item {n} of {ITEMS.length}</span>
          {item.question}
        </legend>
        {!loading &&
          item.options.map((o) => {
            const isChosen = answered ? o.id === chosen : o.id === pick
            const state = !answered
              ? ''
              : o.id === item.correctId
                ? ' is-correct'
                : o.id === chosen
                  ? ' is-wrong'
                  : ' is-idle'
            return (
              <div key={o.id} className={'ci__opt' + state}>
                <label>
                  <input
                    type="radio"
                    name={item.id}
                    value={o.id}
                    checked={isChosen}
                    disabled={answered}
                    onChange={() => setPick(o.id)}
                  />
                  <span>{o.label}</span>
                  {answered && o.id === item.correctId && (
                    <span className="ci__mark">
                      <Check />
                      <span className="sr-only">, correct answer</span>
                    </span>
                  )}
                  {answered && o.id === chosen && o.id !== item.correctId && (
                    <span className="ci__mark">
                      <Cross />
                      <span className="sr-only">, your answer</span>
                    </span>
                  )}
                </label>
                {answered && <p className="ci__fb">{o.feedback}</p>}
              </div>
            )
          })}
      </fieldset>
      {!loading && !answered && (
        <div className="ci__actions">
          <button type="button" className="ci__submit" disabled={!pick} onClick={submit}>
            Submit answer
          </button>
          <span className="ci__note">One attempt. Your answer can become part of a credential.</span>
        </div>
      )}
      <div aria-live="polite">
        {answered && (
          <p className={'ci__verdict' + (chosen === item.correctId ? ' is-correct' : ' is-wrong')}>
            <strong>{chosen === item.correctId ? 'Correct. ' : 'Not quite. '}</strong>
            {item.explanation}
          </p>
        )}
      </div>
    </section>
  )
}
