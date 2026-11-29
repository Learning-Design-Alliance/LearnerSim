# P8 Amendment 2: response to the round-1 cross-family review (12 Nov 2026)

Review: reviews/2026-11-12-adversary-p8-amendment2.md (openai/gpt-6-sol, fresh, no part in the work). Two blocking
findings, both taken; two advisories, both taken. No counted value exists; nothing was re-run except the matched floor's
synthetic verdict rates (recomputed from the same F3m, labels only: every rate is unchanged).

## Blocking 1: the size and Q3 strings claimed more than their tests show. Fixed.
- The "carried by practice dose and quitting" labels are replaced by labels that say what the rule measures:
  "MATCHED EFFECT AT LEAST HALF THE ORIGINAL (point estimate)", "MATCHED EFFECT UNDER HALF THE ORIGINAL (point
  estimate)", "NO MATCHED LOWERING DETECTED (the matched CI does not lie below 0)". Section 2 says none is a causal
  share and that "no matched lowering detected" is a failure to detect (F4m (c): a true matched effect a fifth of the
  original reads so .68 of the time).
- "MATCHED RIVAL A INDISTINGUISHABLE FROM FULL" is now "MATCHED RIVAL A NOT SHOWN TO DIFFER FROM FULL" ("not
  equivalence"); "DISTINGUISHABLE" is now "DIFFERS".
- The rules that decide each label are unchanged (code q2m, q3m; selftest2 updated and passing).

## Blocking 2: the headline called the contrast equal-dose and half-life-only. Fixed.
- Section 2 now defines the matched pair as assignment-yoked (equal by construction per day, taught domain and
  learner), quitting off, and attempts within the practice rule (skips and optional practice the arm's own; +0.03%
  measured), and says it is neither an exactly equal-dose nor a half-life-only contrast.
- The headline string is now "P8 SUPPORTS SPACING OVER RIVAL A AT YOKED ASSIGNMENT WITH QUITTING OFF"; the partial one
  "... ONLY WITHOUT THE ASSIGNMENT YOKE (...)". Section 5 restates what a pass means in these terms.

## Advisory 1: learner-level and other-domain attempts. Taken.
Every matched job now also records attempts in every domain by year; the counted practice check reports per-learner r
of year-2 maths attempts and each other domain's relative volume beside the maths rule (report only, as pre-stated: the
rule stays on maths). Already measured on spent seeds: assigned items identical in every taught domain
(practice-check.json, rel_assigned_run_by_taught_domain 0); per-learner r .986.

## Advisory 2: the half-effect rule's uncertainty. Taken.
The size label now carries, in the same string, the ratio m_m / m_o and the 99% CI of d_m - d_o / 2 on the 10 shared
seeds.

## Round 2 (reviews/2026-11-12-adversary-p8-amendment2-rereview.md)

Both round-1 blocking items: resolved (the reviewer's reading). Two NEW blocking items, both fixed in text and NOT
re-reviewed (the brief allows one re-review; the amendment is therefore not registered):
1. "P8 SUPPORTS SPACING OVER RIVAL A ONLY WITHOUT THE ASSIGNMENT YOKE" isolated the yoke, though the matched pair also
   switches quitting off, and read a non-detection as an absence. Now "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN
   PAIR; NOT SHOWN IN THE MATCHED PAIR (<the matched readings that did not meet the rule>)"; section 2 already says a
   withheld headline does not show the effect absent.
2. Section 4 said the floor's P8 values were "never written", but each job's raw run file holds its seed's value
   (gitignored, read only in code, as the frozen floor's). The text now says exactly that, says no person or agent
   opened them, and the raw floor files were deleted at the end of the drafting task.
Advisories: the counted practice check keeps per-learner r and other-domain totals beside the maths rule (done in round
1); the size label's CI is now marked report-only, covering the 10 shared seeds.
