# Stages panel: data lens

*2026-11-10. One of seven independent reviews. Written by Claude (claude-opus-5-5, the orchestrating session), in a
pass of its own, before any other lens file was read. Read: out/phase-selfcheck/RESULT.json and the README section
"Phase self-check"; phase_selfcheck.py's docstring; out/audit/cusp-literature-2026-11-10.md; data/ATLAS.md C29;
reviews/2026-11-10-p10-source-search.yaml; data/data-sources.json (xes3g5m entry); data/ingest/xes3g5m/flatten.py;
DATASETS.md (header, assist2012, XES3G5M); a separate study (the xes3g5m rows). No corpus
was opened. XES3G5M is not on this machine (`data_sources.py --status`: missing). Not opened: out/ledger/model-map.json,
out/discrimination.json, [PREREGISTRATION.md](../../../PREREGISTRATION.md), traces/. Lens: which dataset could falsify each candidate
explanation, and the pre-registered analysis with a synthetic floor.*

## Reading

The data expert's answer (C29) holds. Almost nothing reachable is dense enough per learner and component. XES3G5M is
the best first test for one question only: does correctness on a KC step or rise gradually, per learner. Two facts in
the registry change how that test must be built. 64% of its attempts share a timestamp, and the attempts file is our
reconstruction from sequences the release says were extended and truncated. Both bear directly on a change-point
test, which reads order.

## (a) Which candidates any held or reachable dataset can test at 8-11

| Candidate | Best reachable data | Can it be tested now? |
|---|---|---|
| 1. Conception, misconception replacement | None held with learner-level misconception tags (C9, C29). Eedi NeurIPS 2020 has `AnswerValue`, latest answer per question only, spent | **No.** Route: an Eedi all-attempt export; McLaren decimal ErrEx sets (G6-8) |
| 2. Growth and forgetting | `xes3g5m` (primary maths, about 304 attempts per learner, 866 KCs); `assist2012` (G6-8, about 16 rows per user x skill, censored at three right in a row) | **Acquisition: yes, at KC grain.** Forgetting: only path dependence, which the self-check already showed a smooth model produces |
| 3. Motivation forming | `assist-longitudinal` affect columns are detector outputs (boredom kappa .229) | **No** (a tipping found there would belong to the detector) |
| 4. Chunking, whole-task | `quop-l2` (G2, 8 waves, the same 46 items, per-item RT); `assist2012` `ms_first_response` (about 16 problems per skill) | **Weakly**: quop-l2 has 8 points at ages 7-8; XES3G5M has no RT |
| 5. Proficiency | No dense on-age panel; Math Garden is request-only | **No** |

So the answer to (a), from the data side: whatever the literature says, only candidate 2 (acquisition at KC grain)
is testable now, and candidate 4 weakly.

## (b) The XES3G5M test

**Positivity, before anything.** The per learner x KC density is NOT COUNTED (C29). The overlap atlas gives
XES3G5M a median learner x item-pair cell of 0, and "readable" 24.3%. That is a different quantity, but it warns that
most learner x unit cells are thin. The first pre-registered output is a count:
- the distribution of learner x KC series lengths;
- how many series have at least 10 attempts with at least 4 before the last error;
- how many questions recur within a learner's KC series.

The verdict is UNANSWERABLE, not GRADUAL, if fewer than a pre-set number of series qualify (for example 2,000 series
from 500 learners). The number is set from the floor's power, not after the count.

**What the rows are.**
1. *Shared timestamps (64%).* If a set of questions is submitted together, the learner had no feedback between them.
   The order inside the set is the release's sequence order. flatten.py writes rows in that order, unsorted. A
   change point inside a batch is not identifiable. Treat a batch as one occasion with k trials, and score it as a
   proportion. The occasion is the unit of the series.
2. *Reconstruction.* attempts.tsv (5,492,238 rows, 7,651 questions) is rebuilt from the question-level files. The
   release's README says the training data "has also been truncated", with no unique interaction ids. A truncation
   point inside a learner's sequence cuts series at an arbitrary point. Check whether truncation boundaries can be
   found (a learner's sequence split across windows with a gap), and drop or flag series that span one.
3. *Multi-KC questions* (1.17 KCs per item). One response enters two KC series. Count it once in any pooled
   statistic, or cluster by question.
4. *Item selection.* Whether XES3G5M's platform serves questions adaptively is not recorded in the registry. Series
   length per KC is the visible trace. Following Hofman et al. 2018, test whether series length correlates with the
   learner's slope. If it does, condition on length (the proposed control). If questions are teacher- or
   course-assigned rather than adaptive, say so and drop the control's claim.
5. *Ages.* "primary maths, ~6-12" is the registry's description. The age of a learner is not in the rows. The test is
   at most PART on-age.

**The floor.** It is shaped like the corpus, from the counts above: the same series-length distribution, the same
batch structure, question difficulty offsets drawn from the corpus's own question p-values (cross-fitted), and the
same multi-KC overlap. Classes: STEP with slips (.05-.20), Smooth-A, Smooth-B, Smooth-H, class R (threshold readout,
KN_K 12) and an item-mixture class (items stepping at different times inside a KC, which pools to a smooth KC curve).
Pass rule, as in the self-check's A2.3: SMOOTH classes read STEP on at most 1 of 20 synthetic corpora, STEP classes at
least 16 of 20, at the corpus's own size.

**Analysis, pre-registered.**
- Primary statistic: the share of qualifying series in which a change-point model beats a logit-linear (AFM) model by
  a floor-calibrated margin. The threshold comes from the most extreme of the smooth nulls.
- Secondary: pooled backward curve before the criterion (last error, then k correct). Alignment control: the same
  with the criterion point shuffled within series. Length control: the statistic within length strata.
- Split: learners split at random into an exploration half and a confirmation half. The statistic is fixed on the
  first half and tested once on the second. (The seed rule's analogue for a corpus.)
- Verdicts, fixed now: STEP-IN-CORRECTNESS (share above the floor's 99th percentile on both halves), GRADUAL (share
  inside the null range and the floor's power at pi .2 is at least .80), LOW POWER (inside the null and power below
  .80), UNANSWERABLE (positivity).

**GO-WITH-CHANGES**, conditional on the positivity count. If the count fails, NO-GO, and the next data step is the
Math Garden request.

## (c)

From the data side: do not wire a stage rival into world.py before a dataset can discriminate it. Build its
generator now, as the floor's STEP class, because the XES3G5M floor needs one. The datasets that would discriminate a
rival, in order of value for effort:
1. **XES3G5M** for KC-grain acquisition (above).
2. **`assist2012` skill builders** as a natural all-or-none design. The series stop at three right in a row, which is
   Underwood & Keppel's drop-out design: easier items survive and the last three are forced. Use it only for the
   pre-criterion segment, and only with a floor that reproduces the stop rule.
3. **`quop-l2`** for RT at stable accuracy on repeated items (candidate 4). It has 8 waves, so a jump can be located
   only between waves.
4. **Math Garden / Prowise Learn** (request only, UNVERIFIED): daily RT-scored maths at 4-12, the cusp programme's own
   platform. It is the one dataset that could test candidates 2, 4 and 5 at the needed density. A request costs David
   an email. It is the highest-value request on this question.

## Findings to check

1. The per learner x KC length distribution in XES3G5M is unknown, and it decides the verdict before any model is
   fitted. Check: count it (C29 NOT COUNTED).
2. flatten.py keeps the release's sequence order inside a shared timestamp, unsorted. Check: read flatten.py (done
   here); confirm in the release whether that order is the answer order.
3. data-sources.json says attempts.tsv's generator is not committed, but `data/ingest/xes3g5m/flatten.py` is. Check:
   `git log` on flatten.py; correct the entry.
4. Whether XES3G5M's question selection is adaptive. Check: the NeurIPS 2023 paper (openreview Mn9oHNdYCE) and the
   README.
5. Math Garden has no open deposit (searches 5 and 10 Nov). Check: a request to the Oefenweb or UvA team.

## Where I may be wrong

- XES3G5M series may be long enough that batching does not matter much, if most batches hold one KC.
- The 64% shared-timestamp figure may come from KC-level expansion rather than batches. attempts.tsv deduplicates
  (uid, question, timestamp), so the figure should be about different questions. I have not checked how it was
  computed.
