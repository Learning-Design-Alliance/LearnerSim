# Three corrections to the code: do any targets leave their bands?

Plan: `preregistration.md` (committed alone, before any run) and `amendment-1.md` (committed while stage 1 ran, before any
run was opened). Code: `study.py`. Results: `out/stage1.json`, `out/stage2.json`. Simulation only; no default, band or
target changes here.

## Question

Three faults in the code were corrected behind switches that are off by default. The release's settings were fitted with
the faults in place. Does switching a correction on take any registry target out of its band?

| arm | setting | what it corrects |
|---|---|---|
| RECALL | `RECALL_SPLIT=1` | a lucky guess is no longer credited as recall |
| SMALL | `EXPLAIN_EACH=1`, `ELIM_OWN_ONLY=1` | a friend gains from each explanation; a wrong answer handed over is not logged as the learner's own error |

## Result

| arm | judged on | verdict (fixed in the plan) |
|---|---|---|
| SMALL | stage 1: 500 learners, 15 seeds | `SMALL KEEPS THE BAND SET: no registry target leaves its band` |
| RECALL | stage 2: 1,500 learners, 8 seeds | `RECALL NOT SETTLED: a target could not be read`; `P2 STAYS` |

- **No target leaves its band under either correction, at either size.** None enters. The targets already out at the base
  (18 of 66 read in stage 1, 17 in stage 2) stay out.
- **Why RECALL is not settled.** One target, `NWc_gap_sd`, gave a number in both arms on fewer than the 5 seeds needed. It
  is unreadable without the correction too: 2 of 8 base runs at full size, and 3 of 15 on the fast world, against 2 and 1 with it.
  It divides by a fitted slope that is often near 0, and is undefined when the slope is not positive (`model/open_tasks.py`).
  Where it is defined it runs from -46 to 233 on the fast world, for a band of 2 to 4. It cannot say anything about this or any
  change. That is our reading, made after the result; the registered verdict stands as written.
- **What RECALL moved** (|d| / SE of 3.5 or more). Full size: `MF_longgap_drop` -.037 to -.043 and `MF_longgap_vs_short`
  -.041 to -.046, both toward their bands ([-.17, -.072] and [-.12, -.049]) and neither inside. Fast world: `PS2_quit`
  .059 to .063 and `PS2_share` .061 to .065. The two sizes do not agree on which targets move: the full-size run does not show
  the `PS2` shifts, and by the plan full size stands.
- **SMALL moved nothing.**
- `P2_achievement` under RECALL: .787 to .785 (fast), .782 to .787 (full size), band .58 to .85. The one-seed look that
  prompted the check (.786 to .804) was noise.
- `P2-SC` is unread in every arm: it is retired in the registry (`DV1_r_maths_verbal` replaces it).

## What this does and does not say

With these targets there is no sign that either correction needs a refit. It does not show that a target cannot move: small
shifts are inside the intervals in `out/`. About 66 targets were read for each arm, so a shift or two past 3.5 SE is a lead, not a finding.
Held-out statistics were dropped unread, so nothing is said about them. The corrections are right or wrong as code whatever
the targets do; adopting them is the monthly validation's decision.

`LESSON_KEEPS_HALF`, a fourth correction, is not tested: it acts only when a practised skill is taught again, which the
school year never does.

## What went wrong

- The reader first ignored targets that could not be read, and would have printed `KEEPS THE BAND SET` for RECALL. A
  review of another study found the gap; amendment 1 closed it before any result was opened.
- The amendment did not allow for a target that is often undefined at the base. A rule asking whether the correction makes a
  target harder to read than the base does would have been better.
