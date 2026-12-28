# Data requests

Each folder here is one request to an outside data holder: a question that the corpora LearnerSim can read leave
open, and that the holder's data could settle. There are two kinds. The second kind asks a study's authors or a
platform to share data ([Requests to share data](#requests-to-share-data), at the end). In the first kind, which the
rest of this page describes, the holder does not send us data. The holder runs `drq.py` on its own systems, and the script writes one JSON file of aggregates, which the holder reads and then returns on the request's
GitHub issue (label `kind:data-request`). The format of that file is the steward kit's `steward-aggregates-v1`
(`steward/README.md`).

| request | question | holder addressed | fields beyond an answer log |
|---|---|---|---|
| [`offer-log`](offer-log/README.md) | Is the short-gap advantage of learner-chosen practice a boost from choosing, or the scheduler's selection of what it serves? | Riiid (EdNet, Santa) | `chosen`, `prediction` (the scheduler's prediction when it served the item) |
| [`assigned-items`](assigned-items/README.md) | Is the forgetting curve a power law (the cascade) or exponential, once item choice is random? | ASSISTments (E-TRIALS) | `assigned` |
| [`long-retention`](long-retention/README.md) | Two exponentials or a power law over 7 days to 2 years, and does an item property carry the forgetting rate? | ALEKS; ASSISTments (reassessment); other tutors with delayed re-tests | none (`z` optional) |
| [`eedi-human-codes`](eedi-human-codes/README.md) | Does a rule-coded misconception proxy agree with human codes? | Eedi | human misconception codes per answer option |

## What every `drq.py` request shares

**Nothing identifying leaves your machine.** The output holds counts, means, covariances over groups of learners,
and intervals. It holds no row, no learner, item or response id, no timestamp, and no value for any one learner. A
cell (a gap bin, a group, a band) that rests on fewer than 20 distinct learners is suppressed, and the script refuses
to run on fewer than 20 units. Please read the file before you send it, and apply your own disclosure rules as well.

**The statistic is the one the request was sized with.** The requests were sized by simulation: for each question,
two rival worlds that the corpora we can read cannot tell apart were simulated with the holder's kind of data, and the
number of rows at which the identifiability screen (version 2, described below) separates them was found. The script
computes the same screen on your data. For each pair of worlds it:

1. builds the design from your log: every answer on a skill the learner has answered before is a re-attempt row; its
   gap is the time since the learner's previous answer on that skill, in 12 logarithmic bins from 60 seconds to 694
   days; learners are ordered by a salted hash of their id and grouped into units of about 5,000 re-attempt rows;
2. plants each of the two worlds on your design: new outcomes drawn from your learners' and items' own accuracy plus
   the world's forgetting law (or boost), so the planted data keep your learners, items, skills and gaps;
3. computes the request's per-unit statistic (a vector per unit) for each planted world, whitens it by their pooled
   covariance, and computes the screen: the noise-corrected discriminant per unit A, its guard G, and whether
   n (A - 1.645 G) exceeds 7.85, where n is your number of units (80% power at a 5% test). This is the **floor**: if
   your data cannot separate the two planted worlds, or a fresh draw of each world does not score on its own side,
   the verdict is "UNANSWERABLE AT THIS SIZE" and nothing else is read;
4. scores your real data on the linear discriminant between the two planted worlds: +0.5 at the first world's mean,
   -0.5 at the second's, with a 95% bootstrap interval over units. The verdict strings, fixed before any run, are in
   each folder's `verdicts.json`.

**The sizes are upper bounds.** The simulation that sized each request has no sessions and no scheduler on the gaps,
so a real log, which carries selection the simulation lacks, may need more rows than stated. The script's own floor
tells you whether your data are enough.

**Rehearse first.** `python3 steward/requests/drq.py selftest <request>` builds a synthetic log shaped like the
holder's, runs the whole request on it, and compares the result with the folder's `selftest.expected.json`. It prints
`SELF-TEST PASS` when your machine reproduces it. Standard library only, Python 3.9 or later; about 40 seconds and
600 MB of memory per million rows.

## Running a request

    python3 steward/requests/drq.py selftest long-retention
    python3 steward/requests/drq.py score long-retention --input your-export.csv --out results.json \
        --map student_id=learner skill_id=skill problem_id=item timestamp=time is_correct=correct

Times may be seconds since 1970 or ISO 8601 (a time without a zone is read as UTC). `correct` is 0 or 1. Every other
column is ignored. Then return `results.json` as a comment on the request's issue (paste it, or attach it), or in a
pull request that adds it as `steward/requests/<request>/results/<holder>.json`. Issues and pull requests here are
public.

## Requests to share data

These go to the authors of one study, or to one platform. There is no script to run and no self-test: each
folder is a README that says what is asked, why, and what we would compute.

| request | question | holder addressed |
|---|---|---|
| [`transfer-distance`](transfer-distance/README.md) | How much of a practice gain is left on near and far transfer problems, and does the amount of practice change that? | Schwerter, Lauermann, Dimpfl & Bernacki (2026) |
| [`unit-test-export`](unit-test-export/README.md) | How much less does tutored practice say about an unaided test than about more practice? | ASSISTments |
| [`answer-exposure`](answer-exposure/README.md) | Does having been shown the answer after a mistake still help a week or more later? | Eedi; Riiid (a statement only) |
| [`topic-order`](topic-order/README.md) | Does practising one skill make another easier to learn, and does the order matter? | Prowise Learn; University of Amsterdam |
| [`arrival-label`](arrival-label/README.md) | After a mistake, do learners act differently on exercises they picked than on suggested ones? | Junyi Academy Foundation |
| [`work-progress`](work-progress/README.md) | Is work put off because later rewards count for less, because it is unpleasant, or because of perfectionism? | Zhang & Ma (2024) |
| [`homework-help`](homework-help/README.md) | Is it the amount or the kind of parental homework help that goes with lower achievement? | Moroni et al. (2015) |
| [`self-explanation-logs`](self-explanation-logs/README.md) | Does explaining a step add anything beyond the time and effort it takes? | Scheitz et al. (2025) |
| [`course-forgetting`](course-forgetting/README.md) | How fast does course knowledge fade over several delays, on questions new to the student, and what protects it? | The schools of the Dutch Progress Test of Medicine; others that re-test course content |
| [`weekly-support`](weekly-support/README.md) | How much of one week's felt support from a teacher carries to the next week? | Michou et al. (2021) |
| [`after-hard-days`](after-hard-days/README.md) | After a run of failures, how much worse does a learner do on known skills over the next few days? | ASSISTments (E-TRIALS); any group that set difficulty at random |
| [`version-tests`](version-tests/README.md) | How often do two versions of one course truly differ in what learners know afterwards, and by how much? | Any platform or organization that compares versions of its course and keeps every result |

### How the data would be used and protected

- **Only aggregates are published:** counts, estimates and their intervals, with any cell under 20 learners suppressed. No row, no learner id and no free text.
- **The data are not redistributed.** They stay out of every repository and go to nobody else. They are kept, and deleted, as your terms say.
- **Your terms come first,** including any agreement, ethics approval or limit on use that you set. Pseudonymous ids are enough; please send no names, schools or birth dates.
- **AI agents write and run much of our analysis code,** in cloud sessions directed by a person. If your terms or your learners' consent rule that out, say so: we can send a script for you to run instead, and you would return only its aggregates.
- **The analysis is written down first.** The question, the statistic and the rule for reading it are committed before any outcome is opened.

### What we offer

- Credit in the form you prefer: citation of your paper and dataset, and a named acknowledgement.
- The results before anyone else sees them, with time to correct us, whichever way they come out.
- The analysis code, open, so that you can rerun it.

### How to answer

Comment on the request's issue to say whether this is possible, under what terms, and how you would like to be reached. **Please do not attach data: issues are public.** A person at the Learning Design Alliance will then arrange the transfer with you privately. "Not possible", or "we never logged that", is a useful answer too.
