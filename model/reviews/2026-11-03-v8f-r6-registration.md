# v8f r6: r5 redrafted with AT4 as a sign check (registration DRAFT, before any seed 37–41 run)

Redraft of v8f r5 (`reviews/2026-11-04-v8f-r5-registration.md`; result: NOT ADOPTED on 32–36, PREREGISTRATION "v8f r5:
result"). Everything in the r5 registration stands unless this file changes it: the candidate, the verdict rule, the
report-only DC rows, the disclosures, the harness and the arms. Dates are Denver (PROCESS §17).

## 1. What changes from r5, and only this
- **AT4_r is judged by a sign check (r > 0)**, not the band [sealed]–[sealed] (`targets.CORRECTED`; decision log;
  David, 3 Nov, option b). The blind target review (reviews/2026-11-04-at4-blind-target-review.md) found the band
  unsourced for this harness: Sisk et al. 2018 give r .19 for children (≈ .22 latent), above the band; .05 was a
  judgement; an independent mindset trait run one year cannot produce a cross-sectional r.
- **Seeds 37–41** (unspent: no output on them exists; the job's guard checks). Tags `base-r6h`, `v8f-r6`,
  `v8e5-null-r6h`, `v8f-r6-h30`, `v8f-r6-h78`, and a report-only mindset-off arm `v8f-r6-msoff` (MS_W 0); scorer `score_v8f_r6.py`, job `a working note not in this repository`.
- Nothing else: same stack (V8E2, V8E4, VALUE_UNITS, V8E5, V8F at b_V 0, b_I .25), same harness (HARNESS_1101,
  1101B, 1104), same calibration rows (14 patterns, 3 self-concept, 3 reciprocal, RE2, P2-SC), same matched H arms.

## 2. Disclosures (PROCESS §10)
- **Two corrections prompted by r5 now serve its redraft**, both decided by the project lead: the six DC rows
  report-only (option 1, 3 Nov) and AT4 as a sign check (option b, 3 Nov). If r6 is adopted, it is adopted partly
  because of them, and the label says so.
- **What r5's counted seeds showed about AT4:** positive on every seed in every arm (.007–.115). Under the sign check
  AT4 would not have decided r5. That is why the redraft goes on fresh seeds rather than re-scoring 32–36.
- **Why AT4 falls on this stack** (PREREGISTRATION "AT4 by route", diagnostic trace, spent seeds 0–4): on the base
  stack helplessness → effort carries ≈ 57% of AT4 above its null and the β route ≈ 43%; on r5 the β route carries
  nothing (V8E4 takes self-concept out of effort) and helplessness carries all of it (≈ .04 above the null of ≈ .02).
  The sourced route (K4: mindset as a prior on the ability-attribution weight) is intact.
- **The counterfactual** under the rules before 2026-11-02 is printed as in r5, with the DC rows at their old bands
  (review B1). Beside it, the scorer prints AT4_r per seed for every arm, counted against both the sign check and the
  old band (.05–.20), and against the mindset-off arm, so the verdict under the old AT4 band can be read off.

## 3. Risks on 37–41 (from r5's counted seeds 32–36 and the spent-seed screens)

| Pattern / row | Edge | r5 on 32–36 | Risk |
|---|---|---|---|
| TE1 (calibration) | ≥ .05 | pooled .081 | P(pooled < .05) ≈ .15 (spent-seed SD .04) |
| AT4 (carried) | > 0 (sign check) | .021–.086; h78 .007–.100 | low, **and the check is weak**: the mindset-off null is ≈ .02 (spent seeds 0–4), so with no mindset effect each seed passes with probability ≈ .78 at the measured null (≈ .5 only if the true null is 0; per-seed SE ≈ .026), and the harm rule (≤ 2 of 5) would then fire with probability ≈ .07; r5's AT4 sits ≈ .04 above the null. Reported beside it: AT4 against a mindset-off arm per seed (`v8f-r6-msoff`, report-only). A stricter rule would be a new target change for David |
| N2 (edge-sitting) | ≥ −.05 | 1/5, edge shift +1.1 SD | moderate: the edge rule (> 2 SD) decides |
| AT5 (edge-sitting) | AT5_d ≥ −[sealed] | 2/5, edge shift [sealed] SD | moderate |
| KP-b (not credited) | — | 3/5 | reported only |
| G2 | — | 4/5, G2_partial [sealed] SD | low–moderate |
| h30 / h78 match | same no-harm outcome | h30 same; h78 differed only on AT4 | lower than r5 now AT4 is a sign check |
| H-sensitive rows | — | h30 flips effort on value given SC; h78 flips EY4 and VS6 | named in the label, never blocking |

**Diff review** (independent, before the run): READY after fixes A and B (applied).

**Joint odds, rough:** calibration replicating ≈ .6 (r5 replicated all 22, TE1 the weakest), no credited harm ≈ .85,
H arms matching ≈ .85: **P(ADOPTED) ≈ .45**, recorded before the run.

## 3b. Also stated
- **P13 keeps its r5 role** (a deciding harness for its pattern). The blind review's summer-target verdicts were not
  applied (decision log) and are not applied here.
- **Seeds:** M1F's stub planned its counted seeds from 37–41; M1F is not registrable under David's decision B, so that
  claim is released (decision log) and a later memory stub takes seeds from 42 on. CHUNK_1104 and XFER register after
  r6, on the stack r6 leaves, from 42 on.
- **Harness and code:** as r5 (HARNESS_1101, 1101B, 1104); the batch runs at the commit recorded in
  `out/consolidate/v8f-r6-batch.started`, and the job refuses uncommitted changes to the batch's code.
- **Report-only arm:** `v8f-r6-msoff` (r6 with MS_W 0) on each seed, harm reported, never deciding.

## 4. Before the run
1. This draft and `score_v8f_r6.py` / `a working note not in this repository` reviewed against r5's registration and review (a diff
   review: what changed and nothing else).
2. `roles.py --check`, `doc_sync.py --check` pass; the batch's code is committed.
3. The prior above recorded in out/ledger before the batch starts.
