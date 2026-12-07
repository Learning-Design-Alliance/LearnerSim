import '../components/Skills.css'
import { Lesson } from '../components/Lesson'
import { Callout } from '../components/Callout'

/** The path: three skills, each practised then proven, then the certificate. */
export default function Welcome() {
  return (
    <Lesson
      title="Your Path to Cloud Security Foundations"
      objective="See how practice, proof and credentials fit together in this course."
    >
      <p>
        Dana works in IT support and is aiming for a cloud security analyst role. Three of the
        skills that role needs are in this course. Each one follows the same path:
      </p>
      <ol className="path">
        <li>
          <strong>Practise.</strong> Answer and retry as often as you like. Each answer updates
          Lazuli’s estimate of how well you know the skill.
        </li>
        <li>
          <strong>Get ready.</strong> When the estimate reads secure, or every practice question is
          answered correctly, the proof opens.
        </li>
        <li>
          <strong>Prove it.</strong> For network security and cloud platforms, four new questions,
          one attempt each. For identity and access management, a short written access review graded
          by AI against a three-part rubric.
        </li>
        <li>
          <strong>Add it to LearnCard.</strong> Each proven skill can become a credential signed for
          the university. Prove all three and you can add the Cloud Security Foundations certificate
          too.
        </li>
      </ol>
      <Callout kind="info">
        The estimate decides when you are ready to try the proof. It is never issued as a
        credential: only a proof is.
      </Callout>
      <p className="muted-note">
        A demo with synthetic data, built for the HCP learner-continuity project. The university
        named in your credentials is a synthetic test issuer on LearnCard’s staging network.
      </p>
    </Lesson>
  )
}
