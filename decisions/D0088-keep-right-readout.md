# D0088 M3_keep_right: how much being right helps a learner keep their answer in a pair

Recorded 23 Dec 2026. Proposed and tested by an agent for the maintainer. A report-only
reading in a module of its own; no default, output, registry band, target, fast target, plant or reference changes.

**Why.** When two learners disagree, the simulator settles the pair on one answer by two things: who is more confident,
and whose reasons are better (`ARG`, in `world.discuss_pairs`). The pair statistics it already reports (M1, M3) say which
answer prevails. None says whether being right helps once confidence is accounted for, which is what reasons add. Tullis
and Goldstone (2020, https://doi.org/10.1186/s41235-020-00218-5) measured that. In six college classes, students answered
alone with a confidence, discussed with a neighbour, and answered again. Among partners who first disagreed, being right
raised the log odds of keeping one's own answer by 1.50 (SE 0.22; Table 5, p. 7), with both confidences in the model.

**What changes.**
- `model/pair_keep.py` (new) gives sixteen short items to every learner, who answers alone, meets a random classmate and
  discusses. It then fits the source's model to the disagreeing cases: a logistic regression on own confidence, partner's
  confidence and being right, with random intercepts for question, student and class.
- It gives `M3_keep_right`, `M3_keep_right_se`, `M3_keep_right_plain` (the same coefficient without the random intercepts)
  and `M3_keep_n` (the cases): `python3 model/pair_keep.py --seed 0`, with `OVERRIDE` for other settings.
- The reading runs on a branch of the world and on its own stream, so it can be called inside a run without moving
  another statistic. It takes about 3 seconds at 1,500 learners. The pattern run does not call it yet; when it does, the fast
  tier's reference gains four keys.

**The band, not in the registry.** 1.50, from .67 to 2.33: a 95% prediction interval, set from the paper by a reader who saw
no simulated value (`model/reviews/2026-12-23-band-review-keep-right.md`). Age match OFF: every student was in college. The
review says to report the row and not to tune to it, so it gets no registry entry.

**Simulated values.** 1,500 learners, day 100, spent seeds 0 to 3, read after the band was set.

| setting | mean | per seed |
|---|---|---|
| defaults | 2.05 | 2.16, 1.95, 1.99, 2.10 |
| arguments off (`ARG` 0): only confidence settles a pair | .09 | -.02, .27, .08, .01 |

The default is inside the band, in its upper half. With arguments off the value is below it on every seed, so the reading
can tell the two apart. It cannot say that arguments are the reason: a rule that simply favours the right answer some of the
time would also give a value in the band. The random intercepts hardly matter here (2.03 without them), because simulated
learners have no lasting tendency to keep or give up an answer.

**What it leaves out.** The source's rows come in pairs, one for each partner, and its model does not allow for that; the
same is done here, so the two compare. The source's students were adults, chose their neighbours, and rated confidence from
1 to 10. The simulator's confidence is the learner's own judged chance of success.

**Rivals, not adopted.** A plain logistic regression would be simpler, but pools over questions and students, which the
source did not; it is reported beside. A registry entry would put an adult study among the targets for ages 8 to 11.

**Test.** `checks/test_pair_keep.py`, 20 of 20. Planted effects of 1.5 and 0 come back. The fit maximises the same likelihood
computed another way, and agrees to .01 with numerical integration. The world and its stream are unchanged by the
reading, and switching arguments off lowers it. An earlier version of the search stopped short of the maximum; the test
found it, and the slope is now computed with a step that suits the likelihood's size.
