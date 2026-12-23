# Request: a human reference for a rule-coded misconception proxy

**Addressed to:** Eedi. Issue label `kind:data-request`.

## The question

Our readings of the public Eedi NeurIPS 2020 Education Challenge data (tasks 1 and 2) code a learner's wrong answer as
showing "the question's misconception" when it is the question's most often chosen wrong option. That rule has no
human reference: its only check is its agreement with itself across two halves of the learners. Every result resting
on it (for example, whether a misconception shown on a topic carries to the next error on that topic weeks later) is
read at lowered confidence until the rule is checked against human codes. Eedi's content experts code distractors
for misconceptions; only Eedi holds those codes joined to the NeurIPS 2020 question ids.

## What we ask

For as many NeurIPS 2020 task 1-2 questions as you can (at least 50; about 200 gives kappa to within about 0.1):

1. for each wrong option, the misconception id it is coded with (blank if none);
2. for each question, the one wrong option a content expert would name as the question's **primary** misconception
   distractor, coded without looking at how often learners chose each option (or "none").

Then run the script on the public answers with your codes. If only (1) exists, the script still reports the share of
most-chosen options that carry any code and the carry statistic below; (2) is what gives the kappa.

## Fields

`answers.csv`, built from the public files by the script:

    python3 steward/requests/drq.py eedi-join --answers train_task_1_2.csv \
        --answer-meta answer_metadata_task_1_2.csv --question-meta question_metadata_task_1_2.csv \
        --subject-meta subject_metadata.csv --out answers.csv

(columns `learner`, `question`, `option`, `correct`, `time`, `leaf`; `leaf` is the question's level-3 subject).

`codes.csv`, from your codes:

| column | meaning |
|---|---|
| `question` | the NeurIPS 2020 `QuestionId` |
| `option` | the `AnswerValue` (1-4) of a wrong option |
| `misconception` | your misconception id for that option, blank if none |
| `primary` | 1 for the question's primary misconception distractor, else 0 |

## The statistics and the verdict

- `kappa_proxy_vs_primary`: Cohen's kappa between the rule (the most often chosen wrong option among a hash-defined
  half of learners) and the expert's primary option, over questions, with a bootstrap interval over questions; a
  deranged copy (codes moved between questions) is reported as the floor and should be near 0.
- `labelled_share_modal` against `labelled_share_other_distractors`; `proxy_split_half_kappa`.
- `carry_by_band`: for consecutive wrong answers by one learner on two questions of the same level-3 topic, by gap
  (10 min-1 d, 1-7 d, 7-60 d, 60 d+): how often the second carries the same human misconception as the first, minus
  the rate expected from the second question's spread of wrong answers; beside it, the rule's own version. Bands with
  fewer than 20 learners are suppressed.

Verdicts (`verdicts.json`): AGREES when the kappa interval lies above .60, DOES NOT AGREE when it lies below .40,
otherwise AGREES MODERATELY.

## Self-test

    python3 steward/requests/drq.py selftest eedi-human-codes

A synthetic Eedi-shaped file (1,500 learners, 160 questions) whose coder agrees with the planted misconception option
on 80% of questions. Expected: kappa 0.67 [0.57, 0.75], deranged floor -0.02, verdict "THE RULE-CODED PROXY AGREES
MODERATELY WITH THE HUMAN CODES (KAPPA INTERVAL REACHES BETWEEN .40 AND .60)".

## Run and return

    python3 steward/requests/drq.py score eedi-human-codes --input answers.csv --labels codes.csv --out results.json

Return `results.json` on the issue, or in a pull request as `steward/requests/eedi-human-codes/results/eedi.json`.
