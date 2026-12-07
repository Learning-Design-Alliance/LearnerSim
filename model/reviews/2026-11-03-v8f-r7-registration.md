# v8f r7: r6 redrafted with the shift-gated H match (registration DRAFT, before any seed 42–46 run)

Redraft of v8f r6 (`reviews/2026-11-03-v8f-r6-registration.md`; result: NOT ADOPTED on 37–41, PREREGISTRATION "v8f r6:
result"). Everything in the r6 and r5 registrations stands unless this file changes it. Dates are Denver (PROCESS §17).

## 1. What changes from r6, and only this
- **Rule 3 (matched H arms) is the shift-gated match** (`score.Spec.match_rule = "shift-gated"`, `match_k` 2.0;
  `score.match_shift_gated`; decision log; David, 3 Nov, option a; review
  reviews/2026-11-03-h-match-rule-review.md). An H arm differs from the candidate only on a pattern whose harm verdict
  differs **and** whose paired shift from the candidate on one of its deciding statistics exceeds 2 SDs toward either
  finite edge of that statistic's band (SD = the base's between-seed SD, floored at the SD of the paired differences).
  Deciding statistics include the pattern's **orderings** (patterns.py pass rules: AT5 bottom > top, N2, NW-i, H1, TK,
  B1, IL1, NW-c), gated as "greater − lesser" with its edge at 0 (`score.ORDERINGS`). A pattern with no statistic to
  gate on differs on its verdict alone. H arms 30 and 78 are kept, as a judgement bracket inside the source's
  uncertainty. **Diff review fixes (before the run):** both edges, orderings gated, and planted self-test cases (a 3-SD
  shift toward the harm counts, 1 SD does not, a shift away from every edge does not, a 3-SD ordering flip counts; three
  broken variants are caught: `score.py --selftest`). **Second review fixes:** H1 is gated on the `_1101b` keys its verdict
  reads; Z1's tests on the `_unit` keys HARNESS_1104 reads, with its orderings (answer practice > 0, hint > answer); D1's
  trap ≥ 2 × interactivity; and a self-test that every gated ordering appears in that pattern's pass rule (a planted
  wrong H1 ordering is caught). Not carried on r6's stack: Z1, D1 (so they cannot decide r7 unless the base carries them).
- **Seeds 42–46** (unspent; the job's guard checks). Tags `base-r7h`, `v8f-r7`, `v8e5-null-r7h`, `v8f-r7-h30`,
  `v8f-r7-h78`, `v8f-r7-msoff` (report-only); scorer `score_v8f_r7.py`; job `a working note not in this repository`.
- Nothing else: same stack, harness, calibration rows, AT4 sign check, report-only DC rows and mindset-off arm.

## 2. Disclosures (PROCESS §10)
- **Three corrections prompted by this candidate's earlier drafts now serve it, each decided by the project lead:** the DC
  rows report-only (option 1), AT4 as a sign check (option b), and the shift-gated H match (option a). If r7 is adopted it
  is adopted partly because of them, and the label says so.
- **What r6's counted seeds showed under the new rule** (information only, computed after r6's verdict): no H-arm
  difference counts (largest +0.56 SD, AT5's ordering +0.07 SD with the corrected gate), so r6 would have been adopted, H-sensitive on EY4. That is why r7 goes on fresh
  seeds rather than re-scoring 37–41.
- **A caveat from the review:** across the borderline cases the candidate passes more often than either H arm (sign test
  p ≈ .03, mostly r6), so a small real cost away from H 42 is plausible. The shift-gated rule would let such a cost pass
  when it is under 2 SDs on every deciding statistic; the rule's miss rate for a real 2-SD shift is .31–.51 (≈ 0 at 3 SD).

## 3. Risks on 42–46 (from r5 and r6 on 32–41)
| Row / pattern | Risk |
|---|---|
| TE1 (calibration) | pooled .081 / .076 on 32–36 / 37–41; P(pooled < .05) ≈ .15 |
| Credited harm at the fitted H | none on either batch; fragile patterns AT5, G2 (base 3/5), N2, IL3, NW-i |
| H arms (shift-gated) | false alarm ≈ 0–.05 by the review; on r6's counted seeds the paired arm-vs-candidate shifts were at most [sealed] SD (G2_partial; the review's [sealed] SD for G2 is the shift against the base, not the candidate) |
| AT4 (sign check) | positive on every r5/r6 seed in every arm but h78 seed 39 (−.000); the check is weak against its ≈ .02 null |
| H-sensitive rows | EY4 (h78 on r5 and r6), VS6, effort on value given SC: named in the label, never blocking |

**Joint odds, rough:** calibration ≈ .6 (22/22 on both batches; TE1 the weakest), no credited harm ≈ .8, H arms ≈ .95:
**P(ADOPTED) ≈ .45**, recorded before the run.

## 4. Before the run
1. Diff review of this draft, `score_v8f_r7.py` and `a working note not in this repository` against r6's.
2. `roles.py --check`, `doc_sync.py --check` pass; the batch's code is committed; the prior is recorded in out/ledger.
