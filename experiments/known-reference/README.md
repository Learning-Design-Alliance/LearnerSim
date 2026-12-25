# What should knowing a skill be read against? Two references that a learner's other skills cannot move

Plan: `preregistration.md` (committed alone, before any run), `amendment-1.md` and `amendment-2.md` (committed before any
result was opened). Code: `run.py`. Results: `out/trial.json`, `out/stage1.json`, `out/stage2.json`. Simulation only; no
default, band or target changes here.

## Question

The simulator reads how well a skill is known as its level over its limit, theta / L, and L rises when linked skills
improve. So extra practice in one subject makes learners answer linked skills in another subject worse
(`experiments/coupling-membership-trial`, T -.019). `KNOWN_REF` replaces the limit in that reading, off by default:

| arm | knowing is read against |
|---|---|
| KR1 | the learner's own fixed limit for the skill |
| KR2 | that fixed limit, scaled each day to the other learners' average limit |

Part A asks whether the sign of the trial's effect turns. Part B asks which registry targets leave their bands.

## Result

| arm | part A: the membership trial, 1,500 learners, seeds 0-9 | part B: the targets, 1,500 learners, 8 seeds |
|---|---|---|
| KR1 | `KR1: T POSITIVE`; `NON-MEMBER CONTROL AT 0` | `KR1 TAKES TARGETS OUT OF BAND: refit the settings they depend on` |
| KR2 | `KR2: T POSITIVE`; `NON-MEMBER CONTROL NOT AT 0 (+)` | `KR2 TAKES TARGETS OUT OF BAND: refit the settings they depend on` |

- **Part A.** T: release -.019 [-.025, -.014]; KR1 +.017 [+.011, +.023]; KR2 +.058 [+.052, +.065]. T on the skills outside
  the linked group: release -.008, KR1 +.004 [-.003, +.011], KR2 +.021 [+.015, +.026].
- **Part B, KR1.** Ten targets leave: `P6_support` (.51 to .28), `C4_bottom` (.19 to .13), `M1_switch_rw` (.057 to .010),
  `KPb_strong` (.66 to .85), `KPb_weak_e` (.55 to .80), `KPbT_strong` (.73 to .84), `KPbT_weak_e` (.64 to .77), `KPc_ratio`
  (2.3 to 5.4), `G1R_pav` (-.31 to -.35) and `G1R_map` (.30 to .36). One enters: `M1_asymmetry` (3.1 to 14.6).
- **Part B, KR2.** Two leave: `P6_support` (.51 to .37, band from .45) and `C4S_bottom` (.433 to .468, band to .44). None
  enters.
- Stage 1 (500 learners, 15 seeds) gave the same verdicts. It differs in one target: `C4_bottom` does not leave there.
- `NWc_gap_sd` could not be read in either arm. It is often undefined in the release too, and says nothing about either.

## What this does and does not say

- The wrong sign comes from the reading of knowing, not from how practice moves learning: with either reference it turns.
- **Neither arm can be switched on as it is.** KR1 has no counterpart to the limit's growth through the year, so far more
  skills count as known, and it would need a wide refit.
- **KR2 looks close, and is not a sound choice.** It is scaled to the other learners, so practice given to one half of a
  cohort lifts the other half's reference. An exploratory run made afterwards (`exploratory-why-kr2.md`, six seeds) found
  that about nine tenths of its T is the untreated group falling. That is not transfer. It also found that the skills
  used as the control are not free of the practised subject, so the control's movement does not count against KR2 alone.
- The same run derives a reference that depends only on the skill and the time of year. It has its own plan and is not
  part of this study.

About 66 targets were read for each arm. Held-out statistics were dropped unread, so nothing is said about them.
