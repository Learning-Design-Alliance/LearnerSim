import '../components/Skills.css'
import { useMemo, useRef, useState } from 'react'
import { useRemoteState } from '@lazuli-ai/sdk/react'
import { Lesson } from '../components/Lesson'
import { Callout } from '../components/Callout'
import { REQUESTED_KEY, useAllRuns, useAllSkillStates } from '../components/SkillState'
import { CERTIFICATE, SKILLS, buildPacket, proofTally } from '../content/skills'

/** Reads each skill's current test run, then mounts the page for those runs. */
export default function AddToLearnCardPage() {
  const { runs, loading } = useAllRuns()
  if (loading) return null
  const key = SKILLS.map((s) => runs[s.goalId]).join('.')
  return <AddToLearnCard key={key} runs={runs} />
}

/**
 * Where proven skills become LearnCard credentials. Each proven skill has an "Add to LearnCard"
 * button; the certificate's button opens when all three are proven. The learner's choices make a
 * request (the claim packet); in this demo a coordinator runs the bridge on it, and LearnCard sends
 * a claim link. In production, Lazuli sends it on the university's behalf.
 */
function AddToLearnCard({ runs }: { runs: Record<string, number> }) {
  const { states, loading } = useAllSkillStates(runs)
  const [requested, setRequested] = useRemoteState<string[]>(REQUESTED_KEY, [])
  const [copied, setCopied] = useState<'idle' | 'done' | 'select'>('idle')
  const area = useRef<HTMLTextAreaElement>(null)

  const tallies = SKILLS.map((s) => ({ skill: s, t: proofTally(s, states[s.goalId]) }))
  const provenCount = tallies.filter((x) => x.t.passed).length
  const allProven = provenCount === SKILLS.length
  const isOn = (id: string) => requested.includes(id)
  const toggle = (id: string) =>
    setRequested(isOn(id) ? requested.filter((x) => x !== id) : [...requested, id])

  const statesKey = JSON.stringify(states)
  const reqKey = requested.join(',')
  const json = useMemo(
    () => JSON.stringify(buildPacket(states, requested), null, 2),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [statesKey, reqKey],
  )
  const issuable = requested.filter((id) => (id === 'certificate' ? allProven : tallies.find((x) => x.skill.goalId === id)?.t.passed))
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
      title="Add to LearnCard"
      objective="Choose which proven skills, and the certificate, to carry in your LearnCard."
    >
      <p>
        A proven skill can become a credential signed for the university. The estimate that
        unlocked each proof stays an estimate: it is never issued.
      </p>

      {loading ? null : (
        <>
          <div className="lc-grid">
            {tallies.map(({ skill, t }) => (
              <article key={skill.goalId} className={'lc-card' + (t.passed ? ' is-proven' : '')}>
                <span className="lc-card__tag">{t.passed ? 'Proven' : t.complete ? 'Not proven' : 'Not yet'}</span>
                <h3>{skill.name}</h3>
                <p className="muted-note">
                  {skill.proof.kind === 'items'
                    ? t.complete
                      ? `${t.correct} of ${t.total} proof items correct.`
                      : 'Proof not finished.'
                    : t.complete
                      ? `${t.met} of ${t.total} rubric criteria met (AI-graded written review).`
                      : 'Written proof not graded yet.'}
                </p>
                <button
                  type="button"
                  className={isOn(skill.goalId) ? 'btn-secondary' : 'btn-primary'}
                  disabled={!t.passed}
                  aria-pressed={isOn(skill.goalId)}
                  onClick={() => toggle(skill.goalId)}
                >
                  {isOn(skill.goalId) ? 'Added ✓ (remove)' : 'Add to LearnCard'}
                </button>
              </article>
            ))}
          </div>

          <article className={'lc-cert' + (allProven ? ' is-proven' : '')}>
            <span className="lc-card__tag">Certificate</span>
            <h3>{CERTIFICATE.name}</h3>
            <p>{CERTIFICATE.description}</p>
            <p className="muted-note">
              {allProven
                ? 'All three skills are proven.'
                : `${provenCount} of ${SKILLS.length} skills proven. The certificate opens when all three are.`}
            </p>
            <button
              type="button"
              className={isOn('certificate') ? 'btn-secondary' : 'btn-primary'}
              disabled={!allProven}
              aria-pressed={isOn('certificate')}
              onClick={() => toggle('certificate')}
            >
              {isOn('certificate') ? 'Added ✓ (remove)' : 'Add certificate to LearnCard'}
            </button>
          </article>

          <h2>Send your request</h2>
          {issuable.length === 0 ? (
            <p>Add at least one proven skill or the certificate above.</p>
          ) : (
            <>
              <p>
                Your request holds {issuable.length} credential{issuable.length > 1 ? 's' : ''}. It
                lists which items you answered correctly, which rubric criteria you met, and a
                fingerprint (SHA-256) of your written answer, but not the answer itself. It holds no
                name or email.
              </p>
              <Callout kind="info">
                In this demo, you pass the request to the coordinator, who checks it and sends it to
                LearnCard. You then get a claim link for each credential. In production, Lazuli
                checks its own records and sends it for the university, with no copy-and-paste.
              </Callout>
              <div className="cp-actions">
                <button type="button" className="btn-primary" onClick={copy}>
                  Copy request
                </button>
                <a href={href} download="learncard-request.json">
                  Download learncard-request.json
                </a>
                <span aria-live="polite" className="muted-note">
                  {copied === 'done'
                    ? 'Copied.'
                    : copied === 'select'
                      ? 'Copying is blocked here. The request is selected: press Ctrl+C or Cmd+C.'
                      : ''}
                </span>
              </div>
              <label htmlFor="lc-json" className="sr-only">
                LearnCard request JSON
              </label>
              <textarea id="lc-json" ref={area} className="cp-json" readOnly value={json} />
            </>
          )}
        </>
      )}
    </Lesson>
  )
}
