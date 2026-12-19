# Band review: P9_testing's band against its sources (15 Dec 2026)

Written for the pull request that resolves the five entries #539 left pending because an entry and its learning-wiki
record disagree. P9_testing's band [.20, .90] does not contain the one-week d 1.26 that its cited source prints and
that the record `roediger-karpicke-2006-exp2/d-sttt-vs-ssss-1week` holds. This review asks whether the band is wrong,
the record holds a different contrast, or the band rests on sources that justify leaving 1.26 out. **No band, role,
type, clause, fast target, plant or reference changes.** The entry's source note (citation, DOIs, locator,
derivation) and its `wiki:` references change.

## What the sources print

- **Roediger & Karpicke (2006)**, doi:10.1111/j.1467-9280.2006.01693.x, re-read in full on 15 Dec 2026 (open copy on
  the Purdue learning lab's site). Experiment 1, p. 251, one week: ST 56% against SS 42%, t(39) = 6.41, d = 0.83.
  Experiment 2, p. 253, one week: STTT against SSSS t(58) = 4.78, d = 1.26; SSST against SSSS t(58) = 3.21, d = 0.82;
  STTT against SSST t(58) = 1.21, d = 0.31. Experiment 2 has 30 per cell, so the SE of d 1.26 is about
  sqrt(2/30 + 1.26^2/120) = .28 and its interval about [.70, 1.82].
- **Rowland (2014)**, doi:10.1037/a0037559, Table 1, p. 13: testing against restudy at a retention interval of one
  day or more, g .69 [.56, .81], k 56.
- **Adesope, Trevisan & Sundararajan (2017)**, doi:10.3102/0034654316689306: against restudy g .51 [.47, .55] (Table
  1, p. 672); retention interval 7 to 42 days g .69 [.62, .76] (Table 4, p. 679); grades 1 to 6 g .64 [.45, .83]
  (Table 3, p. 677).

The meta-analytic figures are the ones `model/ontology/claims.yaml` records for the known answer B1, each checked
against the paper there (`primary_check`, diag/SOURCE-CHECKS.md); they were not re-read for this review.

## Which contrast the harness copies

`patterns.p9_testing` studies 20 facts once, then gives half three retrieval rounds and half three restudy rounds, and
tests after 7 calendar days. Its arms are R&K Experiment 2's STTT and SSSS. So the record holds the right contrast:
the disagreement is not a contrast mismatch.

## Is the band wrong?

No. The band is a judgement of the general one-week testing effect, used as a plumbing check (P9 guards against the
direction reversing, as row 401's same-day switch once did), not as a test of size. Every meta-analytic delayed
estimate above lies inside it with its whole interval, as do R&K's own d .83 (Experiment 1) and .82 (Experiment 2,
SSST). R&K's 1.26 is one lab's estimate from 30 learners per cell, above the upper end of every meta-analytic delayed
interval (.81, .76, .83); its own interval reaches down to about .70, inside the band. The harness also differs from
it in ways that pull toward a smaller effect (children on isolated facts, not adults on prose; within learner; no
feedback, where Rowland's no-feedback delayed estimate is .53). A band widened to 1.3 to hold one study's point
estimate would weaken the check for no gain in what it guards.

What was wrong is that the source note named only R&K and called the band a judgement with no derivation. It now
names the sources whose figures the band holds, and the `wiki:` field carries them as pooled references (R&K
Experiments 1 and 2, Rowland's >= 1 day estimate, Adesope's against-restudy, 7-42 day and grades 1-6 estimates).

## Checks

`python3 tools/check_band_review.py --base origin/dev`: the diff changes no guarded field of P9_testing (its band,
band_from, type, role and clauses are unchanged; the source fields are not guarded). The release base's P9_testing in
the fast world is .41 (checks/reference/release-base-n500-seed0.json), inside the band before and after: no verdict
moves. `tools/check_wiki_refs.py --wiki <learning-wiki>`: P9_testing's six pooled references resolve and carry DOIs the
entry cites.
