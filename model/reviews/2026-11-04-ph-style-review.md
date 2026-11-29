# Review: PH swap from help counts to help style (4 Nov 2026)

Independent reviewer. I took no part in the triage, the stub or the run. I read the following, read-only:
- [`PREREGISTRATION.md`](../PREREGISTRATION.md): "PH: style, not counts" (stub) and "...: result";
- `out/PH-STYLE-RESULT.txt`;
- [`out/FAILING-TRIAGE-2026-11-03.md`](../out/FAILING-TRIAGE-2026-11-03.md) (priority 5 and the PH row);
- `patterns.py`: `ph_parents`, `ph_style`, the PH band (line 54) and the PH pass rule (line 2259);
- `world.py`: the parent assignment (lines 877–881), the help loop (1677–1680) and the answer/hint semantics (128–136);
- `a literature note`: J2 §5.1–5.3, K23 1.5, K49 6.1, 6.2 and PA2, and the K50 PA1 review.

I ran no simulation.

## 1. Does the new statistic match what the sources measured?

**In direction, mostly yes. In citation, no.**
- **The cited sources do not measure style against achievement.** Patall et al. 2008 splits involvement by *type*
  (rule-setting, direct aid, monitoring), not by supportive versus intrusive. The K50 review read its Table 12: direct
  aid is **+.10**, and Grades 1–6 are +.06. Pomerantz et al. 2007 is a narrative review with no estimate. Both are read
  from the abstract only (J2 5.1–5.2).
- **The studies that do measure style are Moroni et al. 2015 and Dumont et al. 2012** (J2 5.3). The library already
  names them as PH's sources (K49 PA2).
  - Moroni: Grade 6, N 1,685, longitudinal. Help perceived as supportive predicts achievement gains positively, and
    help perceived as intrusive negatively.
  - Dumont: Grade 8, two samples. Perceived interference is negative, and perceived support is positive.
  - Both control for prior achievement and family background.
- **Required:** the stub, the docstring comment in `ph_parents` and the registration must cite Moroni 2015 and Dumont
  2012 as the source. Patall and Pomerantz can stay as context.

**The mismatches that remain:**
- **Instrument.** The sources use the *student's perception* of help, from a questionnaire. The model uses the parent's
  true type, with no measurement error. Measurement error would shrink the sources' r relative to the model's.
- **Outcome.** The sources measure the development of achievement or grades, on tests not tied to the help. The model
  uses the residual of the maths end test on the pre-test.
- **Controls.** The sources adjust for prior achievement and family background. The model residualises on the pre-test
  only, and linearly. In the model, intrusive help is assigned more often to learners with low prior level
  (`world.py:878`). So any non-linearity of gain in prior level leaks into r. Adding home resources (`h`) and a
  quadratic pre-test term would be cheap.
- **Age.** The model runs Grades 3–8. The sources are Grades 6 and 8. Patall's signs flip by grade (elementary +,
  middle −) and by subject (maths −, verbal +). The model gives every age the same style effect. The key should be read
  only in the Grade 6–8 years of the cohort, if the harness can select them. Otherwise, say that the comparison pools
  ages the sources do not cover.
- **Size.** The sources' effect sizes have not been read; only the directions are known. The rule ("both < 0") tests a
  sign only.
- **The second key is not a second statistic.** A parent's type is fixed (`w.parent` is 0, 1 or 2), and each help event
  follows that type. So `par_int` and `par_sup` are never both above zero, and the "intrusive share of help" is
  exactly 0 or 1. `PH_share_intrusive_r` is therefore `PH_style_intrusive_r` restricted to learners helped at least
  once. The "share" construct the triage proposed does not exist in the model. Drop the key, or describe it as that
  restriction.
- **The count failure was not only an artefact.** The triage calls it "not a real miss". But Moroni, and Barger et al.
  2019 (r −.06, k 108), find help *frequency* negatively related to achievement, through evocation: parents help
  children who struggle.
  - In the model, help is drawn by home resources and falls only on optional slots. So the help count tracks how much
    optional practice a learner does, and nothing responds to the child's struggle. J2 5.3 asked for that response
    explicitly.
  - Swapping the statistic must not erase this. Register the frequency sign as its own report-only or mechanism item
    (the model lacks evocative help).

## 2. Is the parent style sourced, or does the statistic read back a built-in effect?

- **The existence of a supportive/intrusive split is sourced** (J2 5.3: "a simulated parent needs at least a
  supportive/intrusive setting").
- **Its effect is built in, not emergent.** Intrusive help is support `ANSWER_AI`: a handed answer, right 95% of the
  time, with no learning and no retrieval credit. Supportive help is `HINT_AI`, which teaches like a hint. Given those
  semantics, an intrusive parent must produce less residual gain than a supportive one at equal exposure. The sign of
  `PH_style_intrusive_r` is fixed by construction.
- **Two parts of the setup are unsourced.**
  - The slope of intrusive-help probability on prior level (0.8) has no source.
  - The size of the per-event learning difference is inherited from the AI-support mechanism, which is sized against
    Bastani, not against any parent study.
- **So PH under the new statistic is a calibration and propagation check, not a test.** It confirms that the built-in
  answer-versus-hint difference survives noise, exposure and the prior-level confound to show at the end test. It
  cannot count as independent evidence that the model reproduces the parent-style finding. The magnitude could become
  a test once a source effect size is read (Moroni's standardised coefficients), but the sign cannot.

## 3. Provenance

- **Clean.** The swap comes from the 3 Nov triage of every failing pattern (FAILING-TRIAGE priority 5 and the PH row).
  It was not proposed for a candidate model.
- **The stub was written before the run, with a fixed rule.** The run used spent seeds 0–4, on the base model.
- **The old keys were reproduced identically** (`old keys identical: True`).
- **The result matches the stub's rule:** pooled −.056 and −.058, with 4 of 5 seeds negative on the share key.
- **No seed selection or band tuning is visible.**

## 4. Verdict: APPROVE WITH CHANGES

Required before PH reads style in the next registration:
1. **Re-source.** Cite Moroni et al. 2015 and Dumont et al. 2012 as the measured source, and keep Patall and Pomerantz
   as context only. State the instrument mismatch (perceived style versus true type) and the age coverage (Grades 6–8).
2. **Classify PH as a calibration check, not a counted test.** Its sign is fixed by the `ANSWER_AI`/`HINT_AI`
   semantics. It should not count toward the number of patterns reproduced.
3. **Drop `PH_share_intrusive_r`, or relabel it.** It is the style indicator on a subset, not a share.
4. **Keep the frequency finding.** Register a separate report-only item for the sign of help frequency (source
   negative, model positive, because the model has no evocative help). Do not record it as resolved.

Recommended, not required:
- Add `h` and a quadratic pre-test term to the residualisation.
- Report the key for the Grade 6–8 years separately.
