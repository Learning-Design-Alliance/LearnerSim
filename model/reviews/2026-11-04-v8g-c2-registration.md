# v8g c2: c1 with b_I re-fitted (registration, before any seed 52–56 run)

Everything in the v8g c1 registration (`reviews/2026-11-03-v8g-c1-registration.md`, both reviews and their addenda in
`reviews/2026-11-03-v8g-c1-review.md`) stands unless this file changes it. Dates are Denver (PROCESS §17).

## 1. What changes from c1, and only this
- **b_I .40** (c1: .25), the test-importance trait's weight on test effort (K42). c1 failed on TE1 alone (.045 against
  ≥ .05; PREREGISTRATION "v8g c1: result"); r5 had chosen b_I as the smallest grid value passing TE1, which leaves TE1 near
  its floor (spent seeds .070; c1's counted seeds .045, a spent-to-counted drop of ≈ .025, TE3 .069 → .051). Value set in (plan). Re-fitted on spent seeds 0–4 at ψ 0, c_A .30 by a rule written before the screen (PREREGISTRATION "b_I
  re-fit"): TE1 and TE3 nearest their band centres, every other row in band, no harm. Result (`out/audit/bi-refit.txt`):
  .25 → TE1 .070 / TE3 .069 (distance 1.28); **.40 → .117 / .116 (0.50)**; .60 → .190 / .190 (0.91). Interior; every
  other patterns row unchanged to the third decimal; no harm. Self-concept rows at .40: `out/audit/bi-sc-check.txt`.
- **Seeds 52–56** (unspent; the job's guard checks). Tags `*-c2h`, `v8g-c2*`; scorer `score_v8g_c2.py`; job
  `a working note not in this repository`. The ψ .30 report-only arm stays the r7 stack (b_I .25, c_A .25).

## 2. Disclosures (PROCESS §10)
- **The b_I re-fit was prompted by c1's failure** (agent-decided). It changes the candidate's own constant, not a
  rule, target or harness; the fit rule now aims at the band centre, the rule c1's reviews asked for elsewhere.
  It is disclosed here and in the label. c1's counted seeds 47–51 are not reused.
- TE1's band is from students aged about 15 (`out/audit/target-ages.md`): an off-age band, unchanged here.

## 3. Verdict rule
c1's, unchanged (24 calibration rows with DC1/DC4 on the re-stated bands, latent; no credited harm; H arms by the
shift-gated match at k 2; the ψ .05 near-null arm's verdict and its own self-concept rows).

## 4. Risks on 52–56
From c1's counted seeds (47–51) and the spent-seed screens: TE1 ≈ .09 projected (spent .117 less c1's ≈ .025 drop; P(out) small, not 0); r(value, pre) .305 on c1
(≤ .32; P(out) ≈ .25); ach → value .104 (P(out) ≈ .15); within r(P, value) .260 (≤ .29; ≈ .07); EY4 H-sensitive on h78.
Calibration ≈ .6; no credited harm ≈ .85 (none on c1); H arms ≈ .9; ψ .05 verdict equal ≈ .8 (equal on c1).
**P(ADOPTED) ≈ .37**, recorded before the run (rows treated as independent, which slightly overstates the risk if
they co-move). Review findings 1–2 applied before the launch commit.

## 5. Before the run
Diff review of this file, `score_v8g_c2.py` and `a working note not in this repository` against c1's; `roles.py --check`,
`doc_sync.py --check`, `score.py --selftest`, `check_pins()` pass; the batch's code is committed; the prior is in out/ledger.

## v8g c2 diff review

Diff-only, 3 Nov (Denver). **Verdict: READY** (findings 1–2 are text; fix in the commit that launches, no code change).

Checked: `a working note not in this repository` against c1's differs only in text, `BI=0.40` (used by R5 and R05, so every candidate-side
arm, r5/sc/h30/h78/msoff/psi05/sc05, gets b_I .40), seeds 52–56, marker file, clean-tree guard (names `score_v8g_c2.py`
and the job) and c1→c2 tags; R7 (psi30/sc30) is unchanged (b_I .25, c_A .25, psi .30). Every job tag equals a scorer
tag (`v8g-c2`, `-h30`, `-h78`, `-msoff`, `-psi30`, `-psi05`, `base-c2h`, `v8e5-null-c2h`). The scorer diff is tags,
seeds, result paths and text; no leftover c1 file, tag or seed (only citations of the c1 registration). `sh -n`,
`check_pins`, `score.py --selftest` pass; no `seed5[2-6].json` in out/. Rule ("b_I re-fit", 01:25 UTC)
precedes `out/audit/bi-refit.txt` (first committed 01:49); distances recompute (1.28 / 0.50 / 0.91); .40 is
interior; TE1 moves .070→.117→.190, so the override reaches the model. Prior .37 is in `out/ledger/discoveries.ndjson`.

1. Registration §1 and §4, `score_v8g_c2.py:2`, job line 4: cite (the plan) but the value .40 was set in
   Fix: cite beside.
2. Registration §1/§4: "places TE1 at its floor" and "TE1 ≈ .09 projected (spent .117 less c1's ≈ .025 drop; P(out) small, not 0)". On spent seeds b_I .25 gave TE1
   .070, not the floor; c1's counted seeds gave .045, a spent→counted drop of ≈ .025 (TE3 .069→.051). Fix: say so,
   and project TE1 ≈ .09 on 52–56 (P(out) small, not 0).
3. P(ADOPTED) ≈ .37 is reasonable: .6 × .85 × .9 × .8 = .367; calibration .6 ≈ (1−.25)(1−.15)(1−.07) = .59 from c1's
   counted values (r(value, pre) .305, ach→value .104, within r .260) treating rows as independent, which slightly
   overstates it if they co-move. No change needed; note the independence assumption.
