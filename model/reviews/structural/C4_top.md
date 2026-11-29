# C4_top: design-match check before calling it structural

History matching (out/HISTORY.md:42, :48) lists C4_top as a structural candidate: band .50–.75, 0/360 runs in band, observed .055–.414.

## 1. Target
- Band: patterns.py:37 (`C4_bottom` .20–.40, `C4_top` .50–.75, `C4_gap` ≥ .15).
- Registered: PREREGISTRATION.md:83, as the share of wrong answers on misconception components that are the misconception's answer, by thirds of domain level. Source: "this programme, Eedi (30% → 61%)". Literature: J3-task-difficulty-zpd.md:553 and K1-pprims-knowledge-in-pieces.md:197 quote the 30% / 48% / 61% by third.
- What the source measured (the difficulty-sources study, :48, :221-229): Eedi four-option diagnostic maths questions, every distractor written for a misconception. The statistic is the **systematic share S = 1 − 3·s3** per question, where s3 is the least-chosen distractor's share of errors. It is error-weighted over questions with ≥ 30 errors in that third. Ability is leave-one-out overall accuracy, with thirds taken as deciles 1–3 / 4–7 / 8–10. A pure guesser has S = 0, not 1/3.
- Already corrected: PREREGISTRATION.md:557-569 ("Correction to C4's statistic", 2026-10-31). The model reports S as `C4S`. PROCESS.md:287 logs "C4 | statistic not Eedi's S". STATUS.md:79 says that under S, C4 passes on 5 of 5 seeds.

## 2. Harness that history.py scored
- `c4_misconceptions` (patterns.py:284-291) takes every wrong answer, logged from day ≥ 180, on a misconception component (`w.mis_comps`). That covers trap and non-trap items, MC and constructed response, and practice in all formats. It returns m, the share flagged `miserr`, for tertiles of latent `theta` averaged over the taught components.
- `miserr` can fire only on short trap items (world.py:1197-1207). Errors on non-trap items therefore dilute m. TRAP_SHARE is 0.4 of a misconception component's items (world.py:716).
- The corrected chain is `v7d_end` (patterns.py:987-999): C4t restricts to trap items, C4m restricts further to MC trap items, and C4S = (3m − 1)/2.
- Why the superseded statistic was used: history.py:49 scores `P.BANDS ∩ safe_stats()`. C4S is safe (out/WINDTUNNEL.md:22-24) but has no entry in BANDS (patterns.py:23-62), so it was silently dropped. The old C4_* entries stayed in. The v5a check (patterns.py:1412) also still uses the old statistic, as PREREGISTRATION.md:1277 notes.

## 3. Design differences (source against the C4_top harness)
| Difference | Effect on C4_top |
|---|---|
| Statistic: m (share on the misconception's option) instead of S = 1 − 3·s3 | Large. m and S are different quantities. The bands are in S. |
| Items: all items on a misconception component instead of diagnostic MC items only | Large, downward. Non-trap errors can never count. Base C4_top .12–.19 → C4t_top .46–.54 → C4m_top .69–.72 |
| Format: CR included, although S needs three distractors | Large. CR errors have no option spread. |
| Ability: latent θ tertiles instead of observed leave-one-out accuracy, 30/40/30 split | Small. Direction unclear: observed accuracy shares error with the errors measured. |
| S computed per question with count noise, instead of pooled m under the model's assumption of an even spread over the other two options | Small. Per-question S with finite counts sits a little above the pooled conversion (Eedi's M1 reports this null). |
| Attempts: Eedi keeps the single latest answer per learner and question; the model counts all year-2 practice | Small. The source notes this biases toward correct. |
| Population: Eedi UK maths users; the model's year-2 cohort | Not testable here. |

The first three differences account for the whole gap. Recomputed from the 360 history runs (out/patterns-v7k-ee-hm-*-seed0.json) and the 5 base seeds (wt500-base):
- C4S_top: base .538–.585 (in band on 5/5); history runs .111–.777, in band on 152/360.
- C4S_bottom base .30–.35, C4S_gap base .19–.26. All three C4 checks pass together on 103/360 runs.

## 4. Process (n/a)
The design does not match, so no missing mechanism is implied. Under S, the base already reproduces Eedi's rise with ability (about .32 → .56 against .30 → .61).

## 5. Verdict: TARGET/HARNESS MISMATCH
- The history study scored the superseded statistic. The correct statistic, C4S, is in band at base and in 152/360 runs.
- Proposed correction: add `C4S_bottom`, `C4S_top` and `C4S_gap` to BANDS with C4's bands, and retire the C4_*, C4t_* and C4m_* checks from history matching and the v5a check. Then rerun the history scoring, which needs no new simulations because C4S is already in every JSON.
- Disclosure: this applies the 2026-10-31 correction (PREREGISTRATION.md:557). Under the correction rule (PROCESS.md:252-258), it must be disclosed as prompted by this failure and apply from now on. The history result for C4_top stays as recorded.
- Remove C4_top, and C4_gap, from HISTORY's structural candidates. No new mechanism should be built for them.
