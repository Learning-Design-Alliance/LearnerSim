# v8f r5: value as trait + state, subject value's test-effort weight at zero (registration DRAFT, before any seed 32–36 run)

Supersedes v8f r3 (`reviews/2026-11-02-v8f-r3-registration.md`, NOT ADOPTABLE pre-run: b_V one step from its natural
zero carried TE1) and the r4 attempt. Everything in r3 not changed here stands (stub, mechanism amendments, change,
degrees of freedom, B5 labels, the counterfactual rule). Records: [PREREGISTRATION.md](../PREREGISTRATION.md) "v8f r5, step 1" (stub, result,
amendment), "DC rows: …" sections, "DC bands: blind target review"; David's decision in
`reviews/2026-11-04-QUESTION-FOR-DAVID.md` (option 1).

## 1. The candidate
Switch V8F on the stack V8E2 + V8E4 + VALUE_UNITS + V8E5, with the r3 constants except **b_V = 0** (subject value's
weight on test effort at its natural zero) and **b_I = .25** (the test-importance trait's weight, the route K42
sources), chosen by step 1's rule fixed before the sweep: the smallest grid value in {.15, .25, .40, .60} at which TE1,
TE3 and the other 12 patterns rows are in band pooled over spent seeds 0–4 (`out/V8F-BI-SWEEP.txt`). Interior (.15
fails TE1 at .040). **Adopting r5 adopts that stack.**

## 2. What changed since r3, and the counterfactual (PROCESS §10)
Decisions made after v8f's exploration began that now decide its verdict:

| Decision | By | Effect on r5's verdict |
|---|---|---|
| C4, KP-b, EE1, EE3, S1 not credited (2026-11-01/02) | David / standing audit | as r3 |
| NW-h harness corrected | review | as r3 |
| P5 and PH not credited (PH: 4 Nov, calibration check built in; prospective) | review | removes them from the veto set |
| NW-i band re-stated ([sealed], [sealed]); G2_partial corrected | blind target reviews (prospective) | carried-list membership |
| HARNESS_1104 on (LC midrank ρ within CR; Z1 on the unit's own test; PH on style) | reviews, "from the next registration" | deciding harnesses for LC, Z1, PH |
| P7_item_ratio, G2_heavy, AT2_r put in doubt (4 Nov) | blind target reviews | G2 (carried 4/5) is judged on the corrected G2_partial alone, which loosens its harm test; AT2 leaves the live set (it fails anyway) |
| **The six dimensional-comparison rows report-only** (DC1_near, DC2_far, DC2_gap, DC3_near_ratio, DC3_far_ratio, DC4_near_minus_far) | **David, 4 Nov (option 1)**, prompted by r5's block | removes DC3 (.154 against ≤ .15 on spent seeds) from the verdict |

- **A departure from PROCESS §10(iii), stated plainly.** Option 1 lets a correction prompted by r5 serve r5. The project
  lead decided it, as §10 allows; if r5 is adopted, it is adopted partly because of it, and the label says so.
- **What the counterfactual does not undo:** the 4 Nov statistics put in doubt, the NW-i and G2_partial bands, and
  HARNESS_1104. It undoes only the rules before 2026-11-02 (veto set, NW-h), as in r3.
- **Review B1:** the standing scorer's counterfactual reads only the kept calibration rows, so the r5 scorer re-states it
  with the DC rows at their old bands. **Expected counterfactual: NOT ADOPTED** (C4 harm on the screen; DC3 near .154
  against ≤ .15). The DC rows are also printed against the blind review's re-stated bands (DC1 −.06 to .08; DC4 −.05 to
  .15, where r5's .229 on spent seeds fails).
- **Not used:** David's 3 Nov "read grades" decision for the DC rows. It cannot work as intended unless self-concept is
  fed by grades, a design queued separately.
- **The claim is narrowed** (cross-model adversary, reviews/2026-11-03-adversary-v8f-r5-verdict.md): an adoption says
  nothing about dimensional comparison, which becomes a self-concept item of its own (age-10 bands and which domains
  are near; Guo et al. 2018).

## 3. Verdict rule (t = 0; `score_v8f_r5.py`, standing scorer)
**ADOPTED** iff all of:
1. every calibration row replicates pooled over 32–36: the 14 patterns rows (`targets.V8F_CALIB`), the three remaining
   self-concept rows (DV1_r_maths_verbal, BF1_context, BF2_ratio), the three reciprocal rows (RE1, RE4_coef, RE4_r),
   RE2 and P2-SC; bands unchanged;
2. no carried, credited pattern is harmed (section10; carried list from the base re-run on 32–36, harness as below);
3. **H arms h30, h78** have the same no-harm outcome as r5 (deciding on no-harm only); a calibration row that flips is
   named in the label as H-sensitive.
**No zero arm, and why (review):** b_V is fixed at its natural zero by design, not fitted, so the near-null rule does not
apply to it. b_I = .25 is one grid step above .15, but .15 fails TE1 (.040), so the fit is bracketed by a failing value
below and passing values above, not at a range edge; step 1's edge rule covered the top of the grid (.60).
**Report-only:** the six DC rows (old bands printed beside), the v8e5 configuration's harm table (attribution null),
and the keys listed in the scorer.
**Pinned:** the veto set {C4, KP-b, EE1, EE3, S1, P5, PH} and the NW-h rule are asserted by the scorer; it stops if
either has changed. The batch runs at the commit recorded in `out/consolidate/v8f-r5-batch.started`; world.py,
patterns.py, response.py, targets.py and score.py are not edited until it ends.
**Label if adopted:** "ADOPTED (calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F at
b_V 0, b_I .25; self-concept DC rows report-only by David's decision; adoptable only under post-exploration
corrections; counterfactual printed)", plus any H-sensitive rows.

## 4. Harness and code state
- Every patterns run: HARNESS_1101 = HARNESS_1101B = HARNESS_1104 = 1 (the self-concept runs import no harness; flags have no effect there).
- The job refuses to start with uncommitted changes to the batch's code (`git diff --quiet` guard; review note).
- world.py carries default-off flags added since r3 (M1F, M1S, SUMMER_USE, CHUNK_1104, XFER); each was checked
  byte-identical when off (out/patterns-v7k-ee-{m1foff,suoff,choff}-seed0.json against the reference). patterns.py's
  added keys (SU*, DF1, P13r) are report-only and read on branches (draw-neutral; checked).

## 5. Risks on 32–36 (full-size screen with HARNESS_1104 on spent seeds 0–4, `out/patterns-v7k-ee-r5h1104-seed*.json`)

| Pattern / row | Statistic | Edge | r5 on spent seeds 0–4 | Risk |
|---|---|---|---|---|
| TE1 (calibration) | V8F_TE1_r_effort_score | ≥ .05 | .063 .111 .084 .005 .079 (pooled .069) | P(pooled < .05) ≈ .15 |
| AT4 (carried) | AT4_r | ≥ [sealed] | [sealed] [sealed] [sealed] [sealed] [sealed] | **high**: three seeds within [sealed] of the edge; at a per-seed failure rate ≈ .3, P(harm by count) ≈ .16 |
| AT3 (carried) | AT3_beta | ≥ [sealed] | [sealed] [sealed] [sealed] [sealed] [sealed] (pooled [sealed]) | moderate (one seed at [sealed]); the N 500 screens' .06 overstated it |
| LC (carried under HARNESS_1104) | LC_rho_cr_mid | −.20 to .20 | .083 .113 .066 .117 .127 (pooled .101) | low |
| N2 (edge-sitting) | N2_bottom | ≥ −[sealed] | −[sealed] −[sealed] [sealed] [sealed] −[sealed] | moderate by count (3/5), decided by the edge rule |
| P1 (carried) | P1_gain_1101b | ≥ [sealed] | [sealed]–[sealed] | low |
| G3 (edge-sitting) | G3_value | −.35 | −.184 to −.234 | low (moves away) |
| PH (carried, not credited) | PH_style_intrusive_r | < 0 | −.051 to −.129 | reported only |

Against the base re-run with the same harness (base-s2i) on those seeds, the credited patterns lost on at least one seed
are G2, LD, N2, SL1, RG1, AT5 and M2, each on at most two of five (C4 and KP-b are not credited). NW-h passes in nearly
every arm, so it cannot fire; G3 remains the only credited, diagnostic pattern at an edge (as r3 said).
**h30 / h78 at r5's constants** (spent seeds 0–4, `r5h-h30`, `r5h-h78`, against r5 with the same harness):
- h30: no calibration row flips; patterns lost on any seed: AT4 and G2 on 2 of 5, M2, N2, NW-i, P9, Z3 on 1. None on
  3 or more, so the no-harm outcome is expected to match; AT4 is the risk (the match rule fails if h30 harms AT4 on
  32–36 and r5 does not).
- h78: three rows flip, as at r3 (EY4 .360 → .312, VS6 .191 → .161, ach → value .101 → .088): **H-sensitive, named in
  the label if adopted**. Lost: N2 and P9 on 2 of 5, AT5, P1, SP1 on 1.
**Joint odds, rough:** patterns rows replicating ≈ .55–.6 (r3's calculation, TE1 the weakest), AT4 not harmed ≈ .84,
AT3 ≈ .97, the kept self-concept rows ≈ .9: **P(ADOPTED) ≈ .4**. Recorded as such; no re-test is declared.

**Code state (review):** one bi-025 seed reproduced at today's code: 365 of 365 patterns statistics identical, and every
self-concept value identical (the file adds only report-only keys since). The flags added since r3 are inert on this
stack.

## 6. Seeds and runs
Counted 32–36 (unspent: no output on them exists; the job's guard checks). Arms per seed: base-r5h (base re-run,
harness as §4), v8f-r5 (+ self-concept), v8e5-null-r5h, v8f-r5-h30, v8f-r5-h78 (25 patterns runs + 5 self-concept).
`a working note not in this repository` (resume-safe after the guard), then `score_v8f_r5.py` → `out/v8f-r5-RESULT.md`.
**Reviews:** independent review reviews/2026-11-04-v8f-r5-review.md (PROCEED WITH CHANGES; changes applied, see §7);
cross-model adversary reviews/2026-11-03-adversary-v8f-r5-verdict.md. Before the run: the full-size screen and the
reproduction in §7, then a diff-only check of this draft and the scorer against the review.
