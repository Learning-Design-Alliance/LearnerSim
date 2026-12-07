Reviewed as code and text, not model output.

## 1. BLOCKING — Age rule mis-maps single-grade sources against the model’s grade clock

Property 1. The midpoint arithmetic itself is internally consistent, but it uses the **reading-window centre** `centre(c) = 10 + 2*c` (`age_runs.py`, `centre`/`rule_cycle`). The model’s own grade clock is `world.age() = 8.5 + 2*w.cycle + w.day/180`; cycle 1 days 180-360 are ages 11.5-12.5, which is **grade 6**, not grade 7. So:

- `IL1_d1` is `(([sealed],[sealed]), 1, ...)` in `AGE_SPEC`, but source grade 7 belongs to cycle 2 first half (age 12.5-13.5). The registered run reads it in the second half of cycle 1 = grade 6.
- `AT5_d` grade 9 is assigned cycle 2 (`AGE_SPEC`, cycle 2), whose reading window is grade 8.
- `H1_bottom_1101b`/`H1_top_1101b` age 14-15 is assigned cycle 2; UK Year 10 age 14-15 corresponds to the model’s grade 9/cycle 3 first half, not the cycle 2 grade 8 window.
- `G2_partial`/`G3_pap` (12-14) tie and go to cycle 1; cycle 1’s read window is grade 6, before the modelled middle-school move. This is harder to defend than the draft states.

Fix one line: replace the reading-window centre rule with grade-band assignment, e.g. grades 5/6→cycle 1, grades 7/8→cycle 2, grades 9/10→cycle 3, or add `MIDPOINT_OVERRIDE` for `IL1_d1`, `AT5_d`, `H1_bottom_1101b`, `H1_top_1101b` to force the correct cycle.

## 2. BLOCKING — Draft smoke section contradicts the registered model that will run

Property 5. `age_runs.override()` for the counted “model” stack returns:

```python
MODEL_SWITCHES + ",V8_ADOL=1" + f"AGE_CYCLES={c}" + MODEL_HARNESS
```

and `world.value_update` raises only when `w.adol and not V8_ADOL` (`world.py` refusal line). With `V8_ADOL=1`, the refusal does not occur. `value-adolescence-2026-11-11.json` run_2 also records NEG2 “runs a full pre-cycle; committed file refuses”.

But draft section 10 says: “Under the model (pf2 stack): 0 of 12 age runs execute … `ValueError: V8E with adolescence counts support twice (TV_W): out of scope`.” That is false under the current `override`. Section 3 also says part 3 “is not done”, while the code and build V8_ADOL.

Fix one line: update sections 3 and 10 to say V8_ADOL is built as part 3 and re-run/report the smoke under `--stack model`, or remove `V8_ADOL=1` from `override` if the registration still disallows it.

## 3. MINOR — Year-tally reset is incomplete for some non-counted harness statistics

Property 3. `age_precycles` zeroes `rapid_n`, `quit_days`, `prac_days`, `help_recv_year`, `help_given_year`, `f_summer`, `su_done`, and under the stack the V8E2 arrays. It does **not** reset `w.assigned`, `w.skipped`, or `w.attr_counts`. `patterns.v5b_patterns` reads them:

```python
skip_share = w.skipped[:, W.MATHS] / np.maximum(w.assigned[:, W.MATHS], 1)
```

for `G4_skip`, and `patterns.v6b_end` reads `w.attr_counts` for `AT1_d`/`AT2_r`. Those statistics accumulate pre-cycle history. No `AGE_SPEC` target and no `DESCRIPTIVE` read uses those three arrays, so the 12 counted age-run readings are not affected.

Fix one line: zero `w.assigned`, `w.skipped`, and `w.attr_counts` in `age_precycles` after the pre-cycles.

## 4. MAJOR — Middle-school timing leaves cycle 1 targets pre-transition

Property 4. In `age_precycles`, `to_middle_school` runs only when `w.cycle == 2` after `new_cycle`. Therefore:

- `AGE_CYCLES=1` (cycle 1 targets `G2_partial`, `G3_pap`, `IL1_d1`) never enters middle school at all.
- `AGE_CYCLES=2` (cycle 2 targets) does enter middle school at cycle 2 day 0, so readings on days 180-360 are roughly one year or more after the transition.

This interacts with Finding 1: for `G2/G3` and especially `IL1_d1`, the younger cycle assignment reads pupils in a model grade before the school change, although the sources are already in middle/secondary grades.

Fix one line: use the grade-correct assignments from Finding 1; then cycle 1’s pre-transition problem disappears for those targets, or document explicitly that cycle 1 is a pre-middle-school read.

## 5. MAJOR — Value-stack gaps affect specific descriptive reads and should be flagged

Property 6. Direct value-based descriptive reads are:

- `G3_value` (`patterns.v5b_patterns`: `corr(gaming, w.value[:, W.MATHS])`)
- `V8E5_effort_on_value_given_sc`
- `V8F_TE3_effort_given_sc`

These inherit the V8_ADOL gaps: LOW_W moderation of the support deviation is not carried, and under V8F value’s parts are cohort z-scores so age trend enters only through `f_adol`. None of the 12 `AGE_SPEC` targets is a direct value statistic, but behavioural targets like `G2_partial`/`G3_pap` can be indirectly value-dependent through effort/skip/optional choices.

The “support counted once” derivation is arithmetically consistent as written: the stack set point carries support deviations; `weekly_adolescence` adds only the cohort-level mean support, so there is no obvious double count. The LOW_W deviation moderation is a genuine gap, not a hidden double count.

Fix one line: in the counted run’s report, mark `G3_value`, `V8E5_effort_on_value_given_sc`, and `V8F_TE3_effort_given_sc` as “value-stack gap: report-only/caveat” rather than clean age-read readings.

## 6. Self-checks can pass while properties are false

Property 7.

- `age_runs.py --check` does not inspect `age_precycles` reset completeness or grade-clock mapping, so it can pass while Finding 1 and Finding 3 remain.
- The smoke check only tests presence and finiteness, so it can pass while value-based statistics are theoretically invalid under the V8_ADOL gaps.
- The identity hash / identity check can pass while `AGE_CYCLES` pre-cycles leave non-zero `assigned`/`skipped`/`attr_counts`, because identity tests byte-identity off, not correctness with `AGE_CYCLES>0`.

Fix one line: add explicit assertions to `age_runs.py --check` for grade assignments and reset arrays, and to smoke for the value-stack caveats.

## Held properties

- Byte-identity off at `AGE_CYCLES=0` and `V8_ADOL=0` holds: all changed paths are gated by those switches, and the no-stack V8_ADOL path is a no-op.
- `MODEL_SWITCHES`/`MODEL_HARNESS` are checked against `preflight2` in code; the conflict is textual/section 10, not the `override()` expression itself.
- The arithmetic of `rule_cycle` against its own `centre=10+2c` formula holds for the listed values, but that formula is not the correct grade clock.