# Review: RE2 tuned -> diagnostic (2026-12-02)

Reviewer: Claude (subagent), independent of the change. Reading only: no simulator run, and no simulated value of any
target was opened (`out/audit/sigtau-refit.txt` and the explore files were not read).

Read: the commit (`git show HEAD` of the RE2 -> diagnostic version) and `git diff origin/main` (model/targets.py, model/target_registry.py,
model/targets-2.yaml); the commit message of PR #390; `world.py` l.600-660 (switch and constant
defaults), l.1565-1580 (stack guards), l.2510-2560 (`effort`, `v8e2_motive`, `v8e2_floor_tau`, `v8e2_expectancy`) and
every other `V8E2_AS` reference in the repository; `release_base.py` l.30-60 (`REL`, `SOURCES`);
`decisions/D0027-r5-in-release-base.md` (opening); `constants.yaml` entries V8E2_AS, V8E2_SIGMA, V8E2_TAU, V8E2_PSI,
V8E4_ES and every entry naming RE2; `target_registry.py` docstring, `FIT_RECORDS`, `fit_records`, `propose_role`,
`skeleton`, `tuned_by`, `check`; `score.py` `calibration_rows` (l.283-296), the adopt rule (l.1432-1475),
`apply_target_registry` (l.1291-1331); `score_v8g_c2.py` l.50-60; `score_v8g_c3.py` l.62; `score_v8h.py` l.118;
`score_flight1.py` l.100-141, l.215-257; `traces/sigtau_refit.py` (code only); `traces/dc4_psi_grid.py` (code only);
`out/flight1-gated-rows.json` (row names and owners only); `checks/` (grep for RE2, V8F_RE2, V8E2_AS, the registry);
`model/checks.py` l.856, l.957; reviews 2026-11-01-c4-bands-review.md and 2026-11-04-nwi-band-blind-review.md (form).
Ran `python3 target_registry.py --check` in the worktree and a `python3 -c` comparison of registry roles against
`propose_role` for every banded key.

## Findings

1. **The stated reason is true: V8E2_AS cannot affect any output at the release base.** Verdict: confirmed.
   - V8E2_AS is defined at world.py:618 and read in exactly one place, world.py:2540, the last line of
     `v8e2_motive` (world.py:2536-2540). The line before it, world.py:2538-2539, returns
     `(V8F_AV if V8F else V8E4_AV) * v8e2_hat(w.value, ...)` whenever `V8E4` is on, so l.2540 is unreachable then.
   - At the release base `V8E4` is on: world.py:626 (`V8E4 = 1`) and release_base.py:42 (`"V8E4": 1`, D0027);
     `V8E2` likewise (world.py:614, release_base.py:42). world.py:1569-1570 refuses V8E4 without V8E2, so no base
     configuration reaches l.2540.
   - `v8e2_motive`'s callers are `effort` (world.py:2519) and `v8e2_floor_tau` (world.py:2546-2548, which itself
     returns before calling it under V8E4). No other module reads the constant into an output: model/checks.py:856
     (a test grid) and :957 (an assertion that V8E2_AV = V8E2_AS / 4) are tests; emulator/fit-config.json:995 and
     emulator_v3.py exclude it as "not read in the c2 stack"; mechanisms.yaml:910 lists it in a mechanism's constant
     names (see finding 3). constants.yaml flags it `inert-on-stack`, and `fit_records()` already drops it
     (target_registry.py:213-214, PR #390), so `fits` has no RE2 entry today.
   - The cited lines are right now; line numbers drift. Name the function as well (`world.py v8e2_motive`).

2. **The wider claim, "nothing at the base is fitted to RE2", is not true: a live constant's fit used RE2 to choose its
   value, and RE2 still decides adoption in the registered scorers.** Verdict: material; this is why the overall
   verdict is not APPROVE.
   - No live constant names RE2 in `fit.target_rows` (constants.yaml: only V8E2_AS does, l.2653-2654; V8E2_SIGMA,
     V8E2_TAU, V8E4_ES and RHO_SELF list RE2 under `drives`, which is not a fit). `FIT_RECORDS` does not name RE2.
     So the registry's own fit-record sources are silent, and the change passes `--check`.
   - But the live re-fit of V8E2_SIGMA and V8E2_TAU (constants.yaml `refit_3nov`, values 2.0 and 36.0 in world.py:615
     and on the release stack) is `traces/sigtau_refit.py`, whose rule admits a (sigma, tau) point only if **every**
     self-concept calibration row of `score_v8g_c2.SPEC` is in band (`rows = [r for r in C.SPEC.calibration if r.source
     == "selfconcept"]`; `out_rows`; `ok = {... if not v[1]}`), and `score_v8g_c2.py:57` makes RE2 one of those rows.
     The original v8e2 fit of both constants had the same gate: its selection rule is "every K14/K25 calibration row in
     band" (constants.yaml V8E2_SIGMA `selection_rule`), and RE2 is a K14 row (constants.yaml l.2654: "RE2 (K14)").
     RE2 was therefore used as a constraint in choosing two live constants. Whether it bound is beside the point
     (and was not checked: that would mean reading simulated values); it was consulted.
   - RE2 is also a calibration row of `score_v8g_c2.py:57`, `score_v8g_c3.py:62`, `score_v8h.py:118` and
     `score_flight1.py:228-229`. `score.calibration_rows` (score.py:283-296) requires each calibration row in band,
     and `adopt` (score.py:1473) needs `rep_ok`, so RE2's band decides those verdicts. `apply_target_registry` moves
     a diagnostic row only out of `spec.counted` (score.py:1315-1318), not out of `spec.calibration`, so the new role
     changes nothing there.
   - target_registry.py's docstring defines the roles as "tuned (a fit uses it), held-out (a test, never used to choose
     anything) or diagnostic (reported, never decides)". By that definition RE2 is used by a fit and does decide, so
     "diagnostic" misdescribes it, and `role_basis` ("nothing ... fitted"; "until a live constant is fitted to it")
     states something the code contradicts.
   - Consistency: P2-SC sits in exactly RE2's position (a self-concept calibration row in the same scorers and in the
     sigtau gate, no constant naming it in `target_rows`) and stays `tuned` through the calibration-row rule
     (target_registry.py:310-311). After this change the two are classed differently for no difference in use.
   - PR #390's own message framed the choice as "whether to name a live constant or re-role it". The first option is
     available: V8E2_SIGMA and V8E2_TAU, through the sigtau re-fit's gate. The maintainer's decision should be taken
     with this in front of it.

3. **The code change does what it says and touches nothing else.** Verdict: confirmed, with one downstream effect to
   record.
   - `propose_role` (not `role()`: the function is target_registry.py:295) returns `diagnostic` for keys in
     `targets.FIT_RETIRED` before the `fits` test and the V8F calibration-row rules (l.301-302); `FIT_RETIRED` holds
     only RE2 (targets.py:66-67), so no other row's proposal changes. `propose_role` is called only by `skeleton`
     (l.336), i.e. for new entries; `check()` never compares an entry's role with it, so the registry's stored role
     is what counts, and it was edited by hand to match.
   - `--check` in the worktree: one problem, the shallow-clone notice only. YAML parses. RE2's `band` [.03, .13] equals
     targets.V8F_RE2 (checked by `--check`); no band, value, constant or world default changes; `provisional` unchanged.
     Over every banded key, the registry role differs from `propose_role` on nine rows (K55a_*, SS*, TREP*,
     T2b_item_value_lrr: registry diagnostic, proposal held-out); none is touched by this change, and RE2 now agrees.
   - No model output changes: the fast tier (`checks/`) reads neither RE2, V8F_RE2, V8E2_AS nor the registry, and runs
     with R5 off (D0027), where V8E2_AS is not read either. `score.apply_target_registry`'s refusal reads
     `tuned_by`, but RE2 is a counted test in no scorer.
   - Downstream effect: `tuned_by` (target_registry.py:783-786) drops RE2, and `score_flight1.gated_rows`
     (l.119-121) derives a row's owners partly from `tuned_by` and the mechanisms owning those constants
     (mechanisms.yaml:910 lists V8E2_AS). The frozen `out/flight1-gated-rows.json` gates RE2 on `effort-state`, which
     probably came through V8E2_AS. Where `flight_readiness` exists (it is not in this repository), a re-run of flight
     1's scorer could find its cone moved and refuse to score. Flight 1 is a closed registration and this mirrors
     PR #390, so it is not a blocker; say it in the record.

4. **The record lacks what a reader needs to restore or police it.** Verdict: fix if the role change goes ahead.
   - `role_basis` should say how RE2 returns to tuned: add a live constant's fit with RE2 in `fit.target_rows` (or a
     `FIT_RECORDS` row) **and remove RE2 from `targets.FIT_RETIRED`**. Without the second step, `propose_role` keeps
     returning diagnostic while `check()` reports "a fit record ... uses this row, so it is tuned, not diagnostic"
     (target_registry.py:908-909); that loud failure is good, but the record should name the step.
   - It should say that RE2 still sits in the calibration lists of the c2, c3, v8h and flight-1 scorers and in the
     sigtau re-fit's gate (finding 2), so a reader does not take "diagnostic" to mean it decides nothing.
   - `check()` does not enforce that a `FIT_RETIRED` key is registered diagnostic; a later edit back to `tuned` with no
     `fitted_by` would pass (V8F_RE2 is exempt from "tuned but fitted_by names no constant", l.903-905). A one-line
     check would close that.
   - The `fitted_by_superseded` comment ("off at the release base (an audit of the inert settings)") is copied from PR #390
     and fits; the `record` string is unchanged. Fine.

## Overall verdict

**DO NOT MERGE as written.** Finding 1 holds: V8E2_AS is inert at the release base, and moving it to
`fitted_by_superseded` is right. But the role change rests on "nothing at the base is fitted to RE2", and finding 2
shows that the live V8E2_SIGMA/V8E2_TAU re-fit used RE2 as an admissibility gate and that RE2 still decides adoption as
a calibration row. By the registry's own definitions that is a tuned row, not a diagnostic one. This goes back to the
maintainer, with one of two fixes:

- **(a) Preferred: keep RE2 tuned and name the live fit.** Drop `targets.FIT_RETIRED` and the `propose_role` branch;
  set `role: tuned`, `fitted_by` V8E2_SIGMA and V8E2_TAU (record: `traces/sigtau_refit.py`, the 3 Nov re-fit, RE2 as a
  constraint row of score_v8g_c2's self-concept calibration set), keep V8E2_AS under `fitted_by_superseded`, and add
  RE2 to the two constants' `FIT_RECORDS` rows (or their `fit.target_rows`) so `--check` holds the edge. This is the
  same shape as PR #390.
- **(b) If the maintainer keeps diagnostic with finding 2 in view:** correct `role_basis` to say RE2 still gates the
  sigtau re-fit and the c2/c3/v8h/flight-1 calibration verdicts and that the maintainer chose diagnostic regardless;
  add the restore step and the FIT_RETIRED check from finding 4; note the flight-1 gating effect (finding 3); and
  decide P2-SC the same way, or say why it differs.

Either way the change alters no band, value or model output, and still needs its `band-review` label once this review
is linked.
