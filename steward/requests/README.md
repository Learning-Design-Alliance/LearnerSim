# Data requests

Each folder here is one request to an outside data holder: a question that the corpora LearnerSim can read leave
open, and that the holder's data could settle. The holder does not send us data. The holder runs `drq.py` on its own
systems, and the script writes one JSON file of aggregates, which the holder reads and then returns on the request's
GitHub issue (label `kind:data-request`). The format of that file is the steward kit's `steward-aggregates-v1`
(`steward/README.md`).

| request | question | holder addressed | fields beyond an answer log |
|---|---|---|---|
| [`offer-log`](offer-log/README.md) | Is the short-gap advantage of learner-chosen practice a boost from choosing, or the scheduler's selection of what it serves? | Riiid (EdNet, Santa) | `chosen`, `prediction` (the scheduler's prediction when it served the item) |
| [`assigned-items`](assigned-items/README.md) | Is the forgetting curve a power law (the cascade) or exponential, once item choice is random? | ASSISTments (E-TRIALS) | `assigned` |
| [`long-retention`](long-retention/README.md) | Two exponentials or a power law over 7 days to 2 years, and does an item property carry the forgetting rate? | ALEKS; ASSISTments (reassessment); other tutors with delayed re-tests | none (`z` optional) |
| [`eedi-human-codes`](eedi-human-codes/README.md) | Does a rule-coded misconception proxy agree with human codes? | Eedi | human misconception codes per answer option |

## What every request shares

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
