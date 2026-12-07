import { useMemo, useRef, useState } from 'react'
import { useGoalProgress } from '@lazuli-ai/sdk/react'
import { Lesson } from '../components/Lesson'
import { Callout } from '../components/Callout'
import { useResults } from '../components/ClaimAssessment'
import { buildPacket, tally } from '../content/iam'

/**
 * Shows the claims the learner's answers support, then (with the learner's say-so) the claim
 * packet to hand to the LearnCard bridge. The packet is built here in the browser; the bridge
 * re-checks every number in it before anything is issued.
 */
export default function ClaimPacket() {
  const { results, loading } = useResults()
  const { progress } = useGoalProgress('iam')
  const [consent, setConsent] = useState(false)
  const [copied, setCopied] = useState<'idle' | 'done' | 'select'>('idle')
  const area = useRef<HTMLTextAreaElement>(null)
  const t = tally(results)

  const estimate =
    progress && typeof progress.mastery === 'number'
      ? {
          mastery: progress.mastery,
          confidence: progress.confidence ?? 0,
          evidenceCount: progress.evidenceCount ?? 0,
        }
      : null
  // Rebuilt when the answers or the estimate change, not on every render (the time stamp would move).
  const resultsKey = JSON.stringify(results)
  const json = useMemo(
    () => JSON.stringify(buildPacket(results, estimate), null, 2),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [resultsKey, estimate?.mastery, estimate?.evidenceCount],
  )
  const href = 'data:application/json;charset=utf-8,' + encodeURIComponent(json)

  async function copy() {
    try {
      await navigator.clipboard.writeText(json)
      setCopied('done')
    } catch {
      area.current?.select()
      setCopied('select')
    }
  }

  return (
    <Lesson
      title="Your Claim Packet"
      objective="See which of your claims can become a credential, and which stay an estimate."
    >
      {loading ? null : t.answered === 0 ? (
        <Callout kind="info">
          Answer the check in the previous lesson first. Your claims appear here.
        </Callout>
      ) : (
        <>
          <div className="cp-claims">
            <article className={'cp-claim' + (t.passed ? ' cp-claim--proven' : '')}>
              <span className="cp-claim__tag">{t.passed ? 'Proven' : 'Not yet proven'}</span>
              <h3>Demonstrated: identity and access management</h3>
              {t.passed ? (
                <>
                  <p>
                    {t.correct} of {t.total} items correct. The assessment backs this claim, so the
                    bridge can issue it as an Open Badges 3.0 credential to your LearnCard.
                  </p>
                  <p className="cp-route">Route: claim packet → bridge checks → LearnCard inbox</p>
                </>
              ) : t.complete ? (
                <p>
                  {t.correct} of {t.total} correct, below the pass mark. There is no demonstrated
                  claim, so nothing will be issued as a credential.
                </p>
              ) : (
                <p>
                  {t.answered} of {t.total} items answered. Finish the check to see whether this
                  claim holds.
                </p>
              )}
            </article>

            <article className="cp-claim cp-claim--likely">
              <span className="cp-claim__tag">Likely (model estimate)</span>
              <h3>Estimate: identity and access management</h3>
              {estimate ? (
                <p>
                  The platform’s mastery estimate is {estimate.mastery.toFixed(2)}, from{' '}
                  {Math.round(estimate.evidenceCount)} observations. It expires after 90 days.
                </p>
              ) : (
                <p>No estimate is available on this host.</p>
              )}
              <p className="cp-route">
                Route: never a credential. A later phase stores it as context Dana controls.
              </p>
            </article>
          </div>

          <h2>Hand the packet to LearnCard</h2>
          <p>
            The packet lists each item, whether you answered it correctly, and the claims above. It
            holds no name, email or text you typed. You add your email or LearnCard ID when the
            bridge sends it.
          </p>
          <label className="cp-consent">
            <input
              type="checkbox"
              checked={consent}
              onChange={(e) => {
                setConsent(e.target.checked)
                setCopied('idle')
              }}
            />
            <span>Show my claim packet so I can pass it to the LearnCard bridge.</span>
          </label>

          {consent && (
            <>
              <div className="cp-actions">
                <button type="button" className="ci__submit" onClick={copy}>
                  Copy packet
                </button>
                <a href={href} download="iam-claim-packet.json">
                  Download iam-claim-packet.json
                </a>
                <span aria-live="polite" className="ci__note">
                  {copied === 'done'
                    ? 'Copied.'
                    : copied === 'select'
                      ? 'Copying is blocked here. The packet is selected: press Ctrl+C or Cmd+C.'
                      : ''}
                </span>
              </div>
              <label htmlFor="cp-json" className="sr-only">
                Claim packet JSON
              </label>
              <textarea id="cp-json" ref={area} className="cp-json" readOnly value={json} />
            </>
          )}
        </>
      )}
    </Lesson>
  )
}
