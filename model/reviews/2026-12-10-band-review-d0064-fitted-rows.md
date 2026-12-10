# Band review: D0064's fitted rows become tuned (#489)

Written 10 Dec 2026 for the pull request that closes #489. It changes the **role** of nine target rows and the
`fitted_by` list of a tenth, so it carries a band review. **No band was set or changed.** No band edge, `band_from`,
type or clause (text, grade or role) was touched in `model/targets.py` or `model/targets*.yaml`, and no fast target,
seed SD, plant or reference.

## What D0064 did

`decisions/D0064-practice-observation-fit.md` fitted six constants jointly: `ATT_ETA0`, `G_LESSON`, `G_PRACTICE`,
`G9_M1_S1`, `ASK_DT` and `C4_ETA0` (with `C4S_DIAG` on). Its objective was the inference stance's rule (ii), the
second-largest implausibility over grouped targets, and it names its rows: KPbT_strong, KPbT_weak_e, C4S top / gap /
bottom, P13, P2, P1, P5 and M4_isolates, plus three practice-accuracy bands that have no registry row. Every one of the
ten rows therefore chose the six values, which is what the registry calls tuned ("a fit uses it"). `model/constants.yaml`
records the same ten rows as `fit.target_rows` of five of the constants; its `G9_M1_S1` entry still carries D0062's
earlier fit to P13 alone, but D0064's box ([15, 60]) and its candidate (33.6) show it was fitted with the other five.

## The change

| row | role before | role after | `fitted_by` |
|---|---|---|---|
| KPbT_strong, KPbT_weak_e | diagnostic (not credited, K24) | tuned | the six D0064 constants |
| C4S_top, C4S_gap, C4S_bottom | diagnostic (not credited) | tuned | the six D0064 constants |
| P1_gain | diagnostic (pre-review harness; the `_1101b` key decides) | tuned | the six D0064 constants |
| P2_achievement | diagnostic (pattern settled as calibration) | tuned | the six D0064 constants |
| P5_item_repeat | diagnostic (not credited) | tuned | the six D0064 constants |
| M4_isolates | diagnostic (retired, restated as M4N_isolates, D0071) | tuned | the six D0064 constants |
| P13_summer_loss | tuned | tuned | KC_HALF, G9_R102_AR, G9_R102_AS kept; the six D0064 constants added (G9_M1_S1 also citing D0062) |

Each changed `role_basis` keeps the previous reason after "Before D0064 its role was diagnostic:", so the reason the row
was not credited is still on the record.

What the review checked:

1. **The role follows the fit, not a preference.** The registry's rule is that a role is set before any fit and that
   a row a fit used is tuned. D0064 used these rows, so leaving them diagnostic understated what chose the release base.
   The alternative in #489, editing the fit record's `target_rows` so it no longer names them, would rewrite history:
   D0064's objective did read them.
2. **A tuned row can never count as a pass for the constants it fitted.** `score.apply_target_registry` refuses a
   registration that counts a row tuned by a constant the change fitted, and `target_registry.py --check`
   (`scorer_problems`) holds every registered scorer to it. After this change any later change to one of the six
   constants cannot count any of these ten rows as evidence for itself. The four registered scorers that build on
   held-out bands (`score_flight1.py`, `score_overlay1.py`, `score_overlay1b.py`, `score_v8h.py`) are checked only
   where the private band file is set; none of them fits a D0064 constant.
3. **Nothing becomes a counted test that was not one.** Every changed row except P13 is still `provisional: true`, so
   the scorer reports it and does not count it, and every one of them has a band clause graded report-only or
   fit-band, so graded scoring does not count it either. P13 was already tuned. Moving a row out of diagnostic does not
   credit a pattern listed in `score.NOT_CREDITED`; that list is unchanged.
4. **M4_isolates.** It is retired (D0071), but D0064's fit ran before the restatement and read it. D0071 says the fit
   records naming it "stay as written; a refit names M4N_isolates". So M4_isolates records the fit, and M4N_isolates,
   which no fit has read, stays diagnostic.
5. **No model output moves.** Roles are read by the scorer and the registry checks, not by the simulator; the fast tier
   is byte-identical (IDENTITY exact).

`python3 model/target_registry.py --check`: 51 problems before, 0 after (without the private band file).

Written from D0064, D0062, D0071, `model/constants.yaml` and the registry's own rules, without reading any simulated or
observed value of these statistics beyond those D0064 already prints.
