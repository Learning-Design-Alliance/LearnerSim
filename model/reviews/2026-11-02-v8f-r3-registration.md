# v8f r3: value as trait + state, redrafted on the current base (registration, before any seed 32–36 run)

Redraft required by PROCESS §10 ("a candidate whose adoptability depends on corrections made after its exploration
began is redrafted, and its registration states the counterfactual verdict under the old rows"), after the independent
re-review `reviews/2026-11-02-v8f-rereview.md` (PROCEED WITH CHANGES; B1–B3 blocking). Supersedes
`reviews/2026-11-01-v8f-registration.md` and its addendum `reviews/2026-11-02-v8f-rereview-addendum.md`; everything there
that is not changed here stands (stub, amendments, change, calibration record, degrees of freedom, B5 labels).

## 1. The candidate (unchanged)
Switch V8F on the stack V8E2 + V8E4 + VALUE_UNITS + V8E5, constants as world.py's registered P2 values (h .50, w_T .76,
w_C .12, c_P .30, c_S .20, φ_S .82, a_V .35, c_A .25, b_V .05, b_I .15, H 42). **Adopting v8f adopts that stack**, which
has never been adopted (v8e5 NOT ADOPTED, 2026-11-01: AT4 and NW-h harmed). Everything large that the screen shows comes
from the stack, not from V8F (v8f vs the v8e5 configuration moves nothing more than 1.4 base SDs).

## 2. Why the constants are not refitted (re-review m1)
PSTATE acts only through `probe_u` inside `answer_short` / `answer_kind` (probe sittings); `test_score` and practice
`attempt` are outside it, and the main stream's draws are kept, so learner trajectories are unchanged. On seeds 0–4 the
value rows are identical to three decimals between the calibration files and the screen (EY1, stability, C2, EY4,
VS6, ach → value). `explore_selfconcept` reads only `test_score`, so the self-concept rows are unchanged too. The
replication rule over 32–36 therefore means what it meant, apart from the base's probe-only harnesses.

## 3. Corrections since the exploration began, and the counterfactual (re-review B1)
Three decisions made after v8f's exploration began now decide its no-harm verdict. **All three loosen it in v8f's
direction:**

| Decision | Prompted by | Harm it removes from v8f's screen |
|---|---|---|
| C4 carried, not credited (David 2026-11-01; evidence amendment; reversal check 2026-11-02: bottom-third guessed .47–.51, stands) | C4 vetoing the value series (v8e5, v8f) | C4 5 → 0 |
| KP-b, EE1, EE3, S1 carried, not credited (standing right-reason audit, all 23 carried patterns) | partly the C4 veto; KP-b vetoed v8f's first screen | KP-b 5 → 2 |
| NW-h harness corrected (review) | NW-h at ±.001 of 0 deciding v8e5 and v8f | NW-h 3 → 2 under the old rule |

- **Counterfactual verdict under the rules at the 2026-11-01 registration: NOT ADOPTED.** C4 is harmed on the screen
  (0/5, C4S_gap +9.2 SD) and near-certain to be harmed on 32–36; KP-b and NW-h (old rule) were harmed on the screen too.
  The scorer computes and prints this counterfactual beside the verdict (`counterfactual_rules`).
- **v8f's NW-h pass is no evidence:** the corrected NW-h passes in nearly every arm (insensitive); the only
  credited-and-diagnostic pattern is G3.
- The v8f-screen NW-h keys were read before the NW-h correction stub was written (disclosed, as the NW-h review asked).
- The verdict label carries all of this (below). A reader who does not accept the redraft route under §10 should read
  the verdict as the counterfactual.

## 4. Verdict rule (t = 0; `score_v8f.py`, standing scorer)
**ADOPTED** iff all of:
1. every calibration row (14 patterns rows, 9 self-concept, 3 reciprocal, RE2, P2-SC; bands in `targets.V8F_*`, moved
   unchanged) replicates pooled over 32–36;
2. no carried, credited pattern is harmed (section10; carried list from the base re-run on 32–36);
3. **zero arm bv0** (b_V = 0): the same no-harm outcome, and every patterns calibration row passes or fails pooled as in
   v8f (`near_null_compare = "verdict+calibration"`; re-review B2: this now enters the verdict before anything is written);
4. **H arms h30, h78 (deciding on no-harm only; re-review B3):** each must have the same no-harm outcome as v8f. Their
   calibration rows are not fitted at those H, so a row that flips pass/fail is **named in the label as H-sensitive**
   rather than blocking.
Else NOT ADOPTED. Self-concept rows are taken from the v8f arm for every arm (they read `test_score`, which b_V moves
slightly through test effort; disclosed, re-review m9).
**Label if adopted:** "ADOPTED (calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F; two
mechanism amendments after HM misses; adoptable only under three post-exploration corrections, C4/KP-b not credited and
NW-h corrected; counterfactual under the registered rules: NOT ADOPTED)", plus any H-sensitive rows.
**Pinned (re-review M1):** the veto set {C4, KP-b, EE1, EE3, S1} and the NW-h rule are asserted by the scorer; it stops
if either has changed. Code: the batch runs at the commit recorded in `out/consolidate/v8f-batch.started`; world.py,
patterns.py, response.py and targets.py are not edited until it ends (re-review m10).

## 5. Risk table on the current base (re-review M3; spent seeds 0–4, screen)

| Pattern (credited, carried) | Statistic | Edge | Base mean ± SD | v8f screen mean (seeds) | Harm branch | Risk on 32–36 |
|---|---|---|---|---|---|---|
| **AT4** | AT4_r | ≥ [sealed] | [sealed] ± [sealed] | [sealed] ([sealed], [sealed], [sealed], [sealed], [sealed]); 4/5 | count (≤ 2 of 5) | **high**: three seeds sit on the edge; at a per-seed failure rate .3–.5, P(harm) ≈ .16–.50 |
| P1 | P1_gain_1101b | ≥ [sealed] | [sealed] ± [sealed] | [sealed] (all [sealed]–[sealed]); 5/5 | count | low (all seeds [sealed]–.009 above the edge) |
| G3 (edge-sitting) | G3_value | −.35 (sits), −.12 far | −.341 ± .022 | −.205; 5/5 | edge shift > 2 SD toward −.35, or far exit past −.12 | low (moves away from −.35; .085 inside −.12) |
| N2 (edge-sitting) | N2_bottom | ≥ −[sealed] | −[sealed] ± [sealed] | −[sealed]; 3/5 | edge shift > 2 SD toward −[sealed] ([sealed] SD on the screen) | moderate by count (3/5), low by the edge rule that decides |

No-harm error rates at 5 seeds for a count-judged pattern: false alarm (a truly unmoved pattern passing ≥ .9 per seed
judged harmed) ≈ .01; miss (a truly moved pattern failing .5 per seed judged unharmed) ≈ .50. **The registration's
earlier "Expected: AT4 not harmed" is withdrawn:** the stack harmed AT4 once on counted seeds (v8e5), and v8f sits on
AT4's edge on the screen.

## 6. Replication odds (re-review M4)
With the screen's `patterns.py` pooled means and the calibration files' seed SDs (predictive SE s·√(2/5);
`reviews/v8f-rereview-calc/rep.txt`): patterns rows jointly ≈ .60 (weakest: effort on value | SC .83, ach → value .85,
VS6 .88); with the self-concept risks of the first review (DC3 near .66, BF .93, P2-SC .96) ≈ **.35**. Instrument
offset: the calibration was selected on `v8e5_explore` statistics; replication is judged on `patterns.py` statistics,
whose readout draws differ (effort | SC .280 → .265, toward its .25 edge). Accepted by the author under David's
delegation of decisions (2 November): a .35 chance of replication is recorded as such; no re-test is declared.

## 7. Reported, not decided (re-review M5)
Pre-stated with direction and screen size; none is a falsifier (not attributable to V8F, and known from the screen,
so as tests they would be decided in advance):
- **P13 summer loss rises** .18 → .25 (base already about twice the real value): a known **worsening** away from the
  source, inside the band.
- P1_gain_1101b falls [sealed] → [sealed] (toward its [sealed] edge); AT4_r falls toward [sealed] (risk table); C4S_gap +9 SD (C4 not
  credited); KPbT_weak_n up (KP-b not credited); G3_value −[sealed] → −[sealed].
- KP-c (failing since PSTATE) is reported (KPc_l1, KPc_ratio), so the carried-list change hides no move (m3).
- NW-h keys reported raw; the old-rule verdict is in the counterfactual.

## 8. Struck from the earlier registration (re-review m8)
The A1 attribution arm `v8f-te` and the A4 report-only statistics (36-update carry-over, VS8, r(π, value)) were never
added to the job or scorer; they are struck. "DC3 near max" (a duplicate of DC3_near_ratio's upper bound) is struck;
P2-SC now prints OUT like every other row.

## 9. Zero and H arms screened on spent seeds 0–4 (re-review B3)
`a working note not in this repository` (bv0, h30, h78; full size, harness on, current base); `out/V8F-SCREEN-ARMS.md`.
**Result (2 November, before any 32–36 run):**
- **bv0 flips a patterns calibration row:** TE1 r(effort, score) .131 → **.039** (band ≥ .05; TE3 .068 → .038 stays in).
  No-harm outcome the same (no credited harm). Under §4 rule 3 the zero arm's verdict differs, so b_V is **not
  near-null**; the edge rule applies, and b_V = .05 sits one grid step from its natural zero: **NOT ADOPTABLE
  (calibration: b_V at an edge)**. On spent seeds the flip is far from noise (.039 against a .05 floor and v8f's .131).
- h30: same no-harm, no calibration flip. h78: same no-harm; three rows flip (EY4 .312, VS6 .161, ach → value .089:
  H-sensitive, label only).
**Decision (under David's delegation, 2 November):** the verdict on 32–36 is decided in advance by the zero arm
(checklist 9), so **32–36 are not spent**; v8f r3 is recorded as NOT ADOPTABLE pre-run. Reading: TE1 (sourced, K42) is
carried by subject value → test effort, the path K42 found unsourced, not by the test-importance trait m (b_I .15) that
r4 introduced for it. A redesign would size b_I's range so the trait carries TE1 with b_V at its natural zero, as its own
stub before any exploration.

## 10. Seeds and runs
Counted 32–36 (unspent: no output on them exists; the job's guard checks). Arms per seed: base, v8f (+ self-concept),
v8e5-null, v8f-bv0, v8f-h30, v8f-h78 (36 runs). `a working note not in this repository` (resume-safe after the guard), then
`score_v8f.py` → `out/v8f-RESULT.md`. Before the run: a diff-only check of this redraft and the scorer against the
re-review's findings.
