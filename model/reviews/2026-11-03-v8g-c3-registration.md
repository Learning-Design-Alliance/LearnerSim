# v8g c3: the c2 candidate under the gated harm rule (registration, before any seed 57–61 run)

Everything in the c2 registration (`reviews/2026-11-04-v8g-c2-registration.md`) and c1's (with both reviews) stands
unless this file changes it. Dates are Denver.

## 1. What changes from c2, and only this
- **Harm rule: gated** (`harm_mode="gated"`, `harm_reference="harm-reference.json"`; David, David, review
  fixes in `out/audit/gated-harm-rule.md`): a carried, credited pattern is harmed iff a statistic its pass rule reads
  shifts > 1.5 reference SDs toward a band edge (SD floored at the paired-difference SD) AND the candidate's pooled mean
  ends within one reference SD of that edge or past it; carried = the pooled base (seeds 32–56) passes on ≥ 50%; the
  matched H arms are judged by the same rule; count fallback for P11 only (B2r, PS4, NW-h and EE3 gated, applying principle once the implementation review showed they can be gated; disclosed here). Out-of-sample null ≤ .03 at ρ 0 (unpaired
  worst case), 0 at the measured pairing ρ .66–.80; power at 2 SD AT5 .82, G2 .84, NW-i .97, N2 .78.
- **The candidate is unchanged** (r7 stack + V8E2_PSI 0, V8F_CA .30, V8F_BI .40). c2 failed under the count rule on AT5
  alone (calibration 24/24); the harm rule was then reviewed and changed (§10: a rule change prompted by a candidate
  may not serve it unless the project lead decides; David decided, and c3 runs on fresh seeds).
- **Seeds 57–61** (unspent; the job's guard checks). Scorer `score_v8g_c3.py`; job `a working note not in this repository`.

## 2. Disclosures
- **Prompted by the candidate:** the harm rule change follows c2's AT5 failure; decided by the project lead with an
  off-candidate null and two independent reviews. The label says so. c2 stands NOT ADOPTED.
- **Known on c2's own seeds, information only:** scored with the gated rule at k 1.5 on 52–56, c2 would harm G2 on
  **G2_partial** (shift [sealed] SD toward −[sealed], against k [sealed], ending [sealed] SD inside the edge, within the 1-SD proximity),
  and its ψ .05 near-null arm would not match (one event: G2 harmed in the candidate, not in ψ .05). c2 reads NOT
  ADOPTED under the gated rule too, so the gated rule is not more lenient on this candidate. The margin is thin.
- **Counterfactual printed:** the verdict under the old rule (section10 counts and edges).

## 3. Verdict rule
c2's (24 calibration rows; ψ .05 near-null with its own self-concept rows; H arms by the shift-gated match), with harm
by the gated rule for the candidate and the matched arms.

## 4. Risks on 57–61
Calibration ≈ .6 (c2 24/24; r(value, pre) .291–.305, ach → value .104 across c1/c2). Gated harm and the ψ .05 match are
one event on c2's seeds (G2_partial at [sealed] SD against [sealed]), so they are not multiplied: P(no gated harm and ψ [sealed]
matches) ≈ .4 (diff review's .4–.5, taking its low end). H arms ≈ .9. **P(ADOPTED) ≈ .6 × .4 × .9 ≈ .2**, recorded
before the run; derivation stated after the diff review (finding 3).

## 5. Before the run
Diff review of score.py's fixes and this registration, scorer and job; `--selftest`, `check_pins()`, `roles.py
--check`, `constants_registry.py --check` pass; the code is committed; the prior is in out/ledger.

## Diff review

Independent, 3 Nov 2026. score.py..HEAD; c3 against c2. Checked: `--selftest` OK; all new mutants caught; THRESHOLDS_match patterns.py and `nwh_check`; GATE_K 1.5, CARRIED_SHARE .5, `judge_matched` implement; existing modes hash-identical before and after (`traces/gated_review_identity.py`, 7 scorers, both modes); `out/harm-reference.json` (…) equals an in-memory rebuild, `reference_problems` empty; c3 differs from c2 only as registered; job tags = scorer tags; `sh -n`, `check_pins` pass; no seed 57–61 output; guard covers every local module imported.

**Verdict: READY AFTER FIXES** (1–4 before the run).

1. **a working note not in this repository:19, score_v8g_c3.py:41.** The verdict depends on `out/harm-reference.json`'s SDs and carried list, but the guard omits it and `load_harm_reference` checks structure, not values. *Fix:* add `out/harm-reference.json` to the `git diff --quiet` list and pin its sha256 in `check_pins()`.
2. **Registration §1 ("count fallback for P11 only"); score.py:420.** (David) reads "count fallback for NW-h, P11, B2r, PS4". Gating B2r, PS4, NW-h, EE3 follows the review's *recommendation*; no decision records it, and does not mention it. Under this is rule structure. *Fix:* a ledger entry by David (or one the registration cites), and a disclosure.
[sealed] **Registration:22 and §[sealed]** On c2's seeds, G2 fires on **G2_partial** (shift [sealed] SD toward −[sealed], ending [sealed] SD inside the edge), not G2_share. *Fix:* correct this and print the margin (1.83 against k 1.5). The prior of .2 is defensible. But G2 harm and the ψ .05 mismatch are one event on c2's seeds (the mismatch is the candidate harmed on G2 and ψ .05 not), so the components are not independent. G2's thin margin argues for P(no gated harm) nearer .4–.5 than .6. State how .2 is derived.
4. **score_v8g_c3.py:70** label "c2 redrafted under the gated harm rule" misdescribes c3. *Fix:* "c2's candidate re-run on fresh seeds and judged by the gated harm rule, prompted by c2's AT5 failure". **a working note not in this repository:2** names `2026-11-04-v8g-c3-registration.md`; the file is dated 11-03.
5. (Minor) **score.py:653** builds `now_live` from the reference's stored `universe`, so a pattern added to patterns.py later is never seen. **score.py:1087** silently drops a carried pattern missing from the batch. **score.py:739** treats a non-finite batch value as no-fire. *Fix:* compare against the batch's pattern set, raise on a missing carried pattern, and raise on non-finite values.

## Addendum: diff review findings addressed (3 Nov)
1. The harm reference is in the clean-tree guard and its sha256 (…) is pinned in check_pins. 2. records
the P11-only fallback (agent, parameter of principle) and §1 discloses it. [sealed] §2 names G2_partial with its
margin; §4 derives the prior without multiplying the joint event. 4. The adoption label and the job's path corrected.
5. score.py: a carried pattern absent from the batch raises; a statistic the arm cannot compute while the base can
counts as firing; selftest passes. (The "pattern added after the reference" gap stays: the reference names its live
set and refuses a mismatch, so a new pattern forces a rebuild.)
