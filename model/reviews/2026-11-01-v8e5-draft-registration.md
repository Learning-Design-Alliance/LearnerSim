# v8e5: value read in its consumers' units, quitting from both beliefs, w_B within its sourced bound (draft, before any test-seed run)

## 0. Counted-test stub
- Stub; amendment 1 (PISA/HSLS rows), amendment 2 (K38: c_π form, HT1), amendment 3 
  (choice channel kept as v8e4; **EV1 the only counted test**). Each committed alone before the runs it governs.
- Exploration scripts: `value_units_explore.py` (stubs every value / choice / self-concept statistic block; prints G2,
  G3, AT4, N2) and `v8e5_explore.py` (calibration rows; FORBIDDEN keys and state reads asserted on its source: never
  r(Ŝ, v̂), opt-in logits, r(volume, pre/post)). VP3/VP3b and r(π, volume) were computed as calibration rows for
  amendments 1–2's channel; they are report-only now.

## Problem
- v8e4 (seeds 14–18): NOT ADOPTABLE: w_B at its judgement-set bound .30. Under its registered harm rule AT4, G2, N2
  were harmed by count; under PROCESS §10's wording (which governs from v8e5; PREREGISTRATION "Harm rule") none were.
- G2 / G3 moved under v8e2–v8e4 because gaming read raw value after v8e2 re-scaled it.
- Quitting read value only (V8E2_QUIT .15, judgement); EVT and K35 make both beliefs protective (PE1/PE2 ORs < 1).

## Cause
- Gaming's start logit (`world.attempt`) and whole-task effort (`world.task`) read raw value, calibrated on the pre-v8e2
  scale (base: mean −.42, SD 1.05) while v8e2's value has mean 0, SD .59.
- w_B: ach → value sat at its band floor with w_B at .30; K37 sources a bound of .75.
- `world.quit_chance`: value's term only.

## Change (one switch, `V8E5`, default 0; requires V8E2 = V8E4 = VALUE_UNITS = 1, else ValueError)
1. `VALUE_UNITS = 1`: gaming and whole-task effort read VU_MU + VU_SD × cohort z(value) (−.42, 1.05: base pooled over
   calibration seeds 1–4, 9). Exploration (spent seeds 1–3, N 500; PREREGISTRATION "VALUE_UNITS"): G2_share .050 → .056
   (base .059), G3_value −.09 → −.16 (base −.33; band −.35 to −.12).
2. Quitting after a failure: − q_V z(value) − q_S z(self-concept) (replaces V8E2_QUIT .15 on value).
3. w_B's range 0–.75 (step .05; K37), with w_B and φ_I re-fitted (below).
4. The choice channel is v8e4's: max(0, .6π + .3) exp(goals + .12 z(value)); `V8E5_CPI` −1 (amendment 3). Its c_π form
   stays in the code, off, for v8e6.
No new random draws. Restatement: q_S = 0, q_V = V8E2_QUIT reproduce v8e4 + VALUE_UNITS exactly (checks.V8E5).
**Scope cuts:** (a) exit hazard per setting → S0 (no setting abstraction; a daily quit at ~10 is not an exit);
(b) the choice channel's rebuild → v8e6 (amendment 3: no per-learner time availability to calibrate against; K38's
r(C, value) .26–.50 and C → homework time .13 to be built with it).

## Seeds and runs (a working note not in this repository)
| Slot | Value | → Spec |
|---|---|---|
| Seeds read (never judge harm or count) | 0–22 | — |
| Calibration pool | {0, 1, 2, 3, 4, 9} | — |
| Counted, carried, no-harm | 23–27 (no output on 23–31 exists; the job stops if one does) | `seeds` |
| Re-test seeds | 28–31 (one pooled test over 23–31) | — |
| Harness switches | HARNESS_1101 = HARNESS_1101B = 1; COPY_NO_RETRIEVAL by default | — |
| Base | `base` (world.py defaults: V8E2 = 0) | `base` |
| Candidate | `v8e5` (V8E2 = V8E4 = VALUE_UNITS = V8E5 = 1) | `candidate` |
| Null for EV1 | `v8e4-null`: V8E2 = V8E4 = 1 at v8e4's constants (w_B .30, φ_I .90), VALUE_UNITS 0 | `null` |
| Further null | "base": `base` | `extra_nulls` |
| Other arm | `v8e5-q0`: q_V = q_S = 0 (reported only) | `other_arms` |

## Calibration (fitted, not tested; full size, pooled over {0, 1, 2, 3, 4, 9}; `reviews/v8e5-calc/WB*`)
- w_B (0–.75, .05) and φ_I (.707–.976, .01) on ach → value .09–.14 and value stability .31–.42, with v8e4's other rows
  held: r(SC readout, pre) .35–.45 and within-class, BF1, BF2, class support .16–.76, r(P, value) within .18–.29,
  SD(value) .50–.70, effort on value | SC .25–.45, K14 RE2 .03–.13, r(effort readout, pre) .25–.35 (condition); the
  self-concept rows from `explore_selfconcept.py` (tag v8e5cal, pooled): DC1 .047, DC2 far −.067, gap .114, DC3 near
  .094 (≤ .150; max seed .171), far −.130, DC4 .221, DV1 .203, BF1 −.177, BF2 −.39, RE1 .116, RE4 .508 / r .593, P2-SC
  .229 (flag only): every row in band. SLOW checks pass at these defaults.
- Grid: w_B .30/.35/.40/.45 at φ_I .90; then w_B .40/.45 × φ_I .86/.88. **Set: w_B .40, φ_I .86**: ach → value .101,
  stability .394, r(SC, pre) .422 / within .426, BF1 −.163, BF2 −.380, class support .425, r(P, value) .257, SD(value)
  .583, effort on value .337, RE2 .064, r(effort, pre) .344. w_B .45 brings ach → value nearer its centre (.120) but
  r(effort, pre) leaves its band (.351–.356); w_B .35 with φ_I .90 leaves r(effort, pre) at .354.
- Edges: w_B 8 steps from 0 and 7 from .75; φ_I 15 steps above .707, 11 below .976: interior. k_β remains at 0 but its
  term is absent under V8E4 (as v8e4). e_S 0 as v8e4 (near-null; v8e4's es0 arm judged it; not re-run).
- q_V, q_S = .17 each, held: −ln .84 from K35 PE1/PE2 (first-year university dropout OR per SD given GPA); a sourced size
  from a mismatched setting, in f. HSLS (amendment 1) gives .87 for self-efficacy given theta (any dropout).
- **Degrees of freedom:** fitted w_B, φ_I (+ v8e4's set, re-checked, not re-fitted) against v8e4's rows; t = 1.
- **Failure rule:** a row missing on replication over 23–27 or a constant at an edge → NOT ADOPTABLE (calibration).

### Natural zeros and zero arms
| Constant | Why a natural zero | Zero arm |
|---|---|---|
| q_V, q_S | no source has higher belief raising quitting (K35 PE1/PE2; K37 2.1, 4.1; HSLS EX2) | `v8e5-q0` (held, not fitted: run as a check) |
| w_B, w_Pc, w_Pu, a_V | carried from v8e4; interior | none needed |

### Sourced upper bounds
| Constant | Bound | Source | Prompted by a failure? |
|---|---|---|---|
| w_B | .75 | K37 §5: r(SC, intrinsic value) .62 / √(.80 × .85) | yes (v8e4's edge); v8e4's verdict stands |

## Counted test: none (t = 0; stub amendment 4, review B1)
EV1 r(Ŝ, v̂) is report-only: predictable from spent outputs (≈ .35 at w_B .40 against a .41 floor) and age-mismatched
(sources 13–15, model ~10). **Recorded predictions:** v8e5 ≈ .35 (.30–.40), v8e4 null ≈ .29, base ≈ .78; reported
against .41–.67 (scales) and .41–.73 (incl. PISA single items). The verdict is calibration and no-harm only.

## Adoption and no-harm
Standard (`score.py`, `harm_mode="section10"`, as amended by review B3): carried = base passes ≥ 3 of 5 on 23–27; a
pattern with an edge-sitting statistic is harmed by a paired shift toward that edge > 2 base SDs, by leaving its band
through the far edge, or by one of its other (non-edge) statistics failing by count (base in band ≥ 3, arm ≤ 2);
other patterns by ≤ 2 of 5; failing patterns never veto. Calibration replication (review B2) includes the conditions
r(effort readout, pre) .25–.35 (`V8E_r_effort_pre`; calibrated .344, at its edge: v8e4 replicated .368, so a miss is
likely and would make v8e5 NOT ADOPTABLE (calibration)), effort on value | SC .25–.45 and RE2 .03–.13. The q0 arm is
reported, never decides (q is held, not fitted near 0). **Adopt iff** the calibration replicates
pooled over 23–27 and nothing carried is harmed. Label "ADOPTED (calibration and no-harm only; EV1 report-only; choice
channel as v8e4, quit weights held from K35)". Re-test (28–31) only if the only miss is one calibration row within a tenth
of its band's width; one pooled test over 23–31 (`RETEST=1`, scored with V8E5_SEEDS); no-harm is not re-opened.

## Reported, not counted
CC2/CC3 joint and single-belief ORs (signs fixed by the held o_V; HSLS 1.27 for reference), VP3/VP3b (PISA .063/.064),
r(π, volume) (K38 .13), HT1 r(volume, post) (K23 .05): the choice channel is v8e4's, with the conscientiousness
over-coupling K38 documents, so these describe the defect v8e6 addresses. V8E4 PE1/PE2 quit ORs, PF2, r(value, β),
G2_share, G3_value, P8_pre_gain.

## Known caveats and expected result
- EV1: at w_B .40 the latent r(β, value) is about .40 plus the other sources' links; with readout attenuation
  (√(.80 × .85) ≈ .82) the observed r may sit near or below .41. Expected: EV1 near its lower edge, pass uncertain. The
  v8e4 null (w_B .30) should be lower, so the null rule is unlikely to bind.
- VALUE_UNITS should move G2/G3 toward base; AT4 and N2 are edge-sitting and judged by shift.
- Quitting from self-concept lowers quit days for high-SC learners; PS4 / N2 could move; judged by the harm rule.

## Review (reviews/2026-11-01-v8e5-review.md): ACCEPT WITH CHANGES, applied
B1 → EV1 report-only, predictions recorded (amendment 4, 4519290). B2 → r(effort, pre), effort on value | SC
(`V8E5_effort_on_value_given_sc`, new in v8e5_stats, drawn after EV1's readouts) and RE2 replicate. B3 → section10
judges far-edge exits and non-edge statistics (score.stat_flags, self-tested; v8e4's verdict unchanged). Advisory: q0
reported only; the job's guard checks every tag; re-test scored over 23–31; harm-rule note says it was prompted by v8e4.
