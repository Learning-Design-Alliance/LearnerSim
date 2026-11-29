# Gated harm rule: independent implementation review (4 Nov 2026)

Scope: `score.py`, (before the gated mode) to the working tree; reference, audit, null. Existing outputs only.
Scripts: `traces/gated_review_identity.py`, `gated_review_mutants.py`,
`gated_review_null_oos.py`, `gated_review_k.py`.

## Verdict: READY AFTER FIXES

The rule is right (no sign, edge or ordering error). Fixes 1 and 2 are needed before a candidate uses the rule. Findings 4 and 5 need a decision from David.

**What checks out**

- **Direction and edges.** d = arm − base. The shift is −mean(d)/SD toward the low edge and +mean(d)/SD toward the high
  edge, with SD = max(reference SD, paired-difference SD). Proximity is the arm's pooled mean, in reference SDs, negative
  past the edge. Infinite edges are skipped. Orderings g − l on (0, ∞) match the AT5, N2, IL3 and NW-i pass rules. A
  pattern is harmed if any statistic fires at any edge.
- **Existing modes.** Seven scorers (v8e4, v8e5, r5–r7, c1, c2), registered and standard, hash-identical to.
  v8e6 and v8f do not load either way. Against, the LC fix (spec item 1, all modes) changes the LC rows
  of r7's and c1's section10 tables (now edge-sitting). Verdicts are unchanged.
- **Self-tests.** `--selftest` passes. Two mutants of mine are caught: proximity measured from the base mean, and only
  the first statistic gated.
- **Null.** It stays at about zero out of sample. P(any credited harm), 600 draws:

  | Reference | ρ 0 | ρ .66 | ρ .8 |
  |---|---|---|---|
  | 20 seeds, base batch held out | .000 | .000 | .000 |
  | 15 seeds, both batches held out | .002–.005 | .000 | .000 |

  Same at CARRIED_SHARE .5 and .44. The review's .04–.05 came from 4-df batch SDs.

## Findings

1. **score.py:738 `_gated_cases` does not test item 4.** Two mutants survive: SDs taken from the batch base, and
   carried taken from the batch base. *Fix:* add a case where the batch base passes 2/5 and the reference carries the
   pattern (it must be judged). Add one where the batch SD is a third of the reference SD and a 4-batch-SD shift is
   1.3 reference SDs (no harm).

2. **score.py:625 and 602: some statistics go ungated silently.**
   - A zero reference SD drops the statistic. EE1_peak_decile is constant at 1.0, so a move past its edge (2) is never
     seen. EE1 is not credited; a credited pattern could have the same hole.
   - `load_harm_reference` checks bands, not statistic sets. A gate statistic or live pattern added after the build is
     skipped (l.653) or treated as uncarried (l.646). NW-c already lacks `NWc_gap_sd`.

   *Fix:* refuse a reference whose statistic names or live set differ from the current `_gate_stats(full=True)`. For a
   zero SD, veto when the pooled mean is outside the band (spec item 2 allows this).

3. **COUNT_FALLBACK (l.396): most entries are gateable.** All are thresholds or orderings at 0. Pooled distances to the
   edge:
   - B2r 9.3, 9.1 and 4.3 SD.
   - PS4 3.1 and 4.6 SD.
   - NW-h 2.1, 2.5 and 2.5 SD.
   - EE3 14.1 and 4.0 SD.

   P12, RG1, W1, B2 and C4t could be gated too; only P11 (a disjunction) is hard. The fallback follows wording
   and costs no false alarm (P(≤ 2/5) < .001 at 24–25/25), only power: NW-h could be eroded unseen. *Recommend:* gate B2r, PS4,
   NW-h and EE3, and keep the count rule for P11. Separately, l.672 does not require this batch's base to pass. *Fix:*
   add nb > COUNT_MAX.

4. **(5a) CARRIED_SHARE .6 (l.59) leaves AT5, N2 (14/25) and LC (12/25) unjudged.** A candidate could break them
   outright. ".6" reads "≥ 3 of 5" as a pooled rate, but the per-batch rule carried patterns at this rate often:
   - AT5 was carried in 4 of the 5 real batches, N2 in 3.
   - At the pooled rates, P(a batch carries) = .61 (AT5, N2) and .46 (LC).
   - 14 vs 15 of 25 is one seed: 4 of 10 leave-two-out references carry AT5.
   - The review assumed AT5 is judged pooled.

   Options:
   - (a) Keep .6: AT5, N2 and LC unprotected.
   - (b) .5: AT5 and N2 judged; out-of-sample null ≤ .005, AT5 power .43–.52 at 2 SD.
   - (c) .44 or 40%: LC judged too; null ≤ .003.

   *Recommend (b) or (c)*. Carrying costs almost no false alarm, because statistics, not counts, decide.

5. **(5b) H-match (l.984): the matched arms use `spec.harm_mode`, so gated on both sides.** is silent here. The
   review's "does not touch the H-match rule (r5, r6)" is now false. The only coherent alternative, section10 on both
   sides, keeps the old false alarm. Mixing rules fails on the rule difference alone (about .25 for
   two arms, estimated). False alarm per batch, two null arms, 300 draws:

   | ρ | section10, outcome match | section10, shift-gated match | gated, either match |
   |---|---|---|---|
   | .66 | .21 | .02 | .000 |
   | .8 | .19 | .01 | .000 |

   Under gated harm the shift-gated match is nearly redundant, and blind to AT5, N2 and LC (finding 4). *Recommend:* David records that the gated rule applies inside the H-match. r5 and r6 then read
   ADOPTED, for information only (past verdicts stand).

6. **k is now conservative.** At k 1.5, with pooled SDs and a 15-seed held-out reference:
   - Null ≤ .008.
   - Power at 2 SD: AT5 .85, G2 .86, NW-i .96 (k 2: .52, .21, .32).

   The review rejected k 1.5 on batch-SD numbers. fixes k at 2; changing it is David's call.
