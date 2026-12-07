import { Lesson } from '../components/Lesson'
import { ClaimItem, useResults } from '../components/ClaimAssessment'
import { CUT_SCORE, ITEMS, tally } from '../content/iam'

/** The summative check. Six items, one attempt each, all tagged to the `iam` goal. */
export default function IamCheck() {
  const { results, loading } = useResults()
  const t = tally(results)
  return (
    <Lesson
      title="Identity and Access Management Check"
      objective="Apply identity and access management principles to cloud access decisions."
    >
      <p>
        Six situations a cloud security analyst meets every week. Pick the best response and
        submit it. You get one attempt per item, because a pass here can become a credential.
        You pass with {Math.ceil(CUT_SCORE * ITEMS.length)} of {ITEMS.length} correct.
      </p>

      {ITEMS.map((item, i) => (
        <ClaimItem key={item.id} item={item} n={i + 1} goals={['iam']} />
      ))}

      <div aria-live="polite">
        {!loading && t.complete && (
          <p className="ci__verdict">
            <strong>
              {t.passed ? 'Passed. ' : 'Not yet. '}
              {t.correct} of {t.total} correct.
            </strong>{' '}
            {t.passed
              ? 'Your claim packet now includes a demonstrated claim. Continue to see it.'
              : 'Your claim packet carries the model estimate only. Nothing will be issued as a credential.'}
          </p>
        )}
      </div>
    </Lesson>
  )
}
