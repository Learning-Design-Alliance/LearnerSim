import { Lesson } from '../components/Lesson'
import { Callout } from '../components/Callout'

/**
 * Sets the scene from the storyboard: Dana's model estimate says identity and access management
 * is likely known, but no credential proves it. The next lesson is the check that can.
 */
export default function Welcome() {
  return (
    <Lesson
      title="Where Dana Stands"
      objective="Tell apart what an assessment proves from what a model estimates."
    >
      <p>
        Dana works full time in IT support and studies cloud computing about eight hours a week.
        Dana’s goal is a cloud security analyst role within 18 months. That role needs six
        competencies, and Dana’s record treats them in three different ways.
      </p>

      <figure className="ld-fig" aria-labelledby="ld-fig-cap">
        <table>
          <caption id="ld-fig-cap">Dana’s record before this check (synthetic data)</caption>
          <thead>
            <tr>
              <th scope="col">Competency</th>
              <th scope="col">Model estimate</th>
              <th scope="col">Credential</th>
              <th scope="col">What it means</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Network security fundamentals</td>
              <td>0.96</td>
              <td>Yes</td>
              <td>Proven</td>
            </tr>
            <tr>
              <td>Identity and access management</td>
              <td>0.91</td>
              <td>No</td>
              <td>
                <strong>Likely known, not proven</strong>
              </td>
            </tr>
            <tr>
              <td>Incident response</td>
              <td>0.48</td>
              <td>No</td>
              <td>Not yet</td>
            </tr>
          </tbody>
        </table>
      </figure>

      <p>
        A <strong>credential</strong> is a claim the university stands behind: it is signed, and
        the university can suspend or revoke it. A <strong>model estimate</strong> is a
        probability that Dana knows something, worked out from practice and assessment answers.
        It is useful for advising, but it goes stale, and it is never turned into a credential.
      </p>

      <Callout kind="info">
        Identity and access management is the gap between the two. The estimate is high, but
        nothing proves it. The next lesson is a short check that can close that gap.
      </Callout>

      <h2>What happens to your answers</h2>
      <ol>
        <li>You answer six questions, one attempt each.</li>
        <li>
          This course builds a <strong>claim packet</strong>: which items you answered, whether
          each was correct, and the claims those answers support. It holds no name, email or text
          you typed.
        </li>
        <li>
          If you pass (5 of 6 or better), the packet includes a <em>demonstrated</em> claim. A
          separate service checks it and sends it to LearnCard as an Open Badges 3.0 credential.
        </li>
        <li>
          The packet also carries the model’s estimate, labelled as an estimate. That part is
          never issued as a credential.
        </li>
      </ol>
    </Lesson>
  )
}
