# D0064 Practice accuracy: the observation intercept, C4S on its source's instrument and the help-ask shift, fitted jointly (adopted)

Recorded 5 Dec 2026. Proposed and tested by an agent for the maintainer. Four switches in `model/world.py`, first merged
off by default with their fitted candidate recorded here. **Adopted 5 Dec 2026** for the 1.1.0 release base: the
candidate's settings are the defaults (`model/world.py`, `model/release_base.py`), see *Adoption* below.

**Why.** On the 1.1.0 base the simulated learners answer tutored practice correctly about half the time (curriculum
practice accuracy .50) and first attempts .35. Three tutor-log corpora put practice accuracy at .74-.87 and the first
attempt at .61-.66. Section-by-section screens showed the gap is mostly the observation: the attempt logit has no
intercept for how the tutor's items are pitched, so every item is too hard as attempted.

**The switches.**

| switch | off | what it does |
|---|---|---|
| `ATT_ETA0` | 0.0 | a constant on `attempt()`'s response logit (every item as attempted shifted by -ATT_ETA0, 1PL) |
| `ATT_ETA0_OBS` | 0 | screen only: applies `ATT_ETA0` to the recorded outcome only (not used by the candidate) |
| `C4S_DIAG`, `C4_ETA0` | 0, 0.0 | C4S read on its source's instrument: a second, draw-free outcome `correct_diag` at the diagnostic quiz's own intercept `C4_ETA0` in place of `ATT_ETA0`; `patterns.v7d_end` reads C4S (and reports `C4S_diag_acc`) from it |
| `ASK_DT` | 0.0 | shifts the help-ask rule's judged-success threshold and its cut-off together (.5 and .6) |

C4S's source answered diagnostic multiple-choice questions (Eedi), a different instrument from tutored practice; the
thirds' questions ran at error rates .386 / .366 / .352 there. With `C4S_DIAG` 1 at `C4_ETA0` 0 and `ATT_ETA0` 0 the
readout equals the release's (checked: the identity holds key for key). H1's source (Wood & Wood 1999, p. 163) is
help-seeking in a tutor log; its source-matched readout is a held-out statistic, so H1 is reported, not fitted.

**The fit.** Six constants jointly: `ATT_ETA0` [0.5, 3.5], `G_LESSON` x[.4, 1.1], `G_PRACTICE` x[.3, 1.1],
`G9_M1_S1` [15, 60], `ASK_DT` [0, .3], `C4_ETA0` [-1.5, 1.5], with `C4S_DIAG` 1. Objective: the inference stance's
rule (ii), the second-largest implausibility over grouped targets (KPbT_strong, KPbT_weak_e, C4S top/gap/bottom, P13,
P2, P1, P5, M4_isolates, plus practice accuracy [.742, .870], first-attempt accuracy [.605, .656] and the diagnostic
accuracy [.614, .648], each band the range of its sources). A 64-point maximin design, a quadratic emulator per
statistic (leave-one-out R^2 >= .97 for the practice and C4S statistics), then 13 exact points; all on spent seeds at
N 500. The rule, its gate and its selection were registered before any run, with one amendment before round 2 was
read (P13 inside [.05, .35] at N 1500, the memory form's guard).

**The candidate.**

| constant | 1.1.0 base | candidate |
|---|---|---|
| `ATT_ETA0` | 0 | 3.40 |
| `C4S_DIAG`, `C4_ETA0` | 0, 0 | 1, 1.34 |
| `ASK_DT` | 0 | 0.22 |
| `G_LESSON` | .35 | .160 (46% of the base) |
| `G_PRACTICE` | .04 | .0417 |
| `G9_M1_S1` | 30 | 33.6 |

**Evidence: eight fresh seeds** (the 1.1.0 base and the candidate, N 500, the full-size P13 at N 1500; registered
before the run). Verdict CONFIRMED:
- practice accuracy .789 (base .504); every fitted target's implausibility below 3, the largest C4S_gap 2.73;
- P13 at N 1500 .330 (base .264), inside [.05, .35];
- no fast target newly implausible (largest C4S_top 1.05);
- the known-answer battery no worse than the base: B2 paired against the base +.033 [-.019, +.085], DC-SP I 1.25
  (base 1.20), the testing effect's sign +, worked examples novice +.21 and reversal -.11.

**Disclosed with it.**
- First-attempt accuracy .576 stays below its band (.605-.656); not implausible under the stance's discrepancy.
- C4S_gap is the binding target at every point tried: about .12 against [.26, .44]. No setting in the box opens it;
  the constants move the top and bottom thirds together.
- Band-inside set of the ten fitted targets against the base: 8 against 7, not a superset. C4S_top leaves (.537,
  band [.60, .78]); C4S_bottom (.417) and P1_gain (.035) enter. Practice and diagnostic accuracy enter their bands.
- `G_LESSON` falls to 46% of its value. The candidate sits near a corner of the box (ATT_ETA0 and C4_ETA0 near their
  upper bounds, G_LESSON near its lower), on no edge. Widening the box would mean an intercept beyond 3.5 logits and
  lessons teaching under 40% of the base's gain; it was not widened.
- `G9_M1_S1` moves from 30 to 33.6, within the range where D0062's guards held (30 and 45).
- Help asked after an error (engaged learners, report-only) rises to .60 / .69 for the bottom / top halves (base
  .28 / .36).
- Every constant above is fitted on simulated statistics against published bands; none is read from a source directly.
  The three practice corpora are fitting-only.

**Adoption (5 Dec 2026).** The release session adopted the candidate as the 1.1.0 default, on top of D0063. The
defaults in `model/world.py` and `model/release_base.py` are the candidate's values; `model/constants.yaml` records the
four learning and observation constants as fitted (`G_LESSON` flagged: .160 is below its registered range [.175, .7]).
`checks/fast_tier.py` keeps the base before this decision reachable as `PRACTICE_OFF` (the four switches off, `G_LESSON`
.35, `G_PRACTICE` .04, `G9_M1_S1` 30), and `FORMS_OFF` now includes it, so the state-estimator smoke still reads the
1.0 base. The fast tier's reference and seed SDs are remade on the new base
(`model/reviews/2026-12-05-band-review-practice-observation-fit.md`, *Adoption*; base digest
`c6e49e9e1f3fa037`). C4S_top moves to the fast
tier's `confirmed_out` (in band on 1 of 16 spent seeds; the C4S_gap finding seen from the top); the fast tier passes,
17 of 17 gated targets in band.

Rivals not taken:
- **The 1.1.0 base as D0063 left it** (every switch off). Practice accuracy .504 against a real .74-.87 and first
  attempts .35 against .61-.66; the candidate brings practice accuracy into its band with no fitted target implausible
  and the known-answer battery no worse.
- **The runner-up exact point of round 2.** Its first-attempt accuracy was lower than the candidate's, its rule (ii)
  objective higher, and its P13 .370 at N 500, outside [.05, .35], which the registered amendment refuses. The selection
  rule (highest first-attempt accuracy, then the lowest objective within one standard error) was registered before the
  round was read.
