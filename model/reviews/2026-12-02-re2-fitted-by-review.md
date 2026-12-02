# Review: RE2 fitted_by names V8E2_SIGMA and V8E2_TAU (2026-12-02)

Reviewer: Claude (subagent), independent of the change. Reading only: no simulator run, and no simulated value of any
target was opened (`out/audit/sigtau-refit.txt` and the explore files were not read).

Read: the commit (`git show HEAD`, 75e17c8) and `git diff origin/main` (model/target_registry.py, model/targets-2.yaml,
model/reviews/2026-12-02-re2-role-review.md); the previous review of this target (the committed
`2026-12-02-re2-role-review.md`, which judged the earlier RE2 -> diagnostic version, 79d5c6e, DO NOT MERGE); the parent
commit 2567255 (PR #390) message; `traces/sigtau_refit.py` (code only); `score_v8g_c2.py` l.1-75; `targets.py` l.160-184;
`world.py` l.615, l.1937-1938, l.3527-3530; `release_base.py` l.42; `constants.yaml` entries V8E2_SIGMA and V8E2_TAU
(l.2196-2300); `target_registry.py` `FIT_RECORDS`, `fit_records` (l.209-231), `tuned_by` (l.783-786), the calibration-row
rules (l.143-171, l.303-308, l.903-904); `score_flight1.py` l.71-74, l.103-141, l.236-250; `mechanisms.yaml` l.639,
l.706-707, l.817, l.910; `out/flight1-gated-rows.json` (row names and owners only); `checks/` (grep for the registry,
RE2 and the two constants); CONTRIBUTING.md l.100-101; reviews 2026-11-04-nwi-band-blind-review.md (form). Ran
`python3 target_registry.py --check` in the worktree, a YAML parse of targets-2.yaml, and a `python3` comparison of
`fit_records()` with and without the two added FIT_RECORDS entries.

## Findings

1. **The re-fit used RE2 as a constraint, and both constants are live at the release base.** Verdict: confirmed.
   - `traces/sigtau_refit.py:8` takes `rows = [r for r in C.SPEC.calibration if r.source == "selfconcept"]`; l.15 lists
     the rows out of band at each grid point; l.23 keeps only points with none out (`ok = {... if not v[1]}`), and l.24
     picks the nearest of those by a distance over RE1, RE4_coef and RE4_r alone (l.17). RE2 is a `selfconcept`
     calibration row of that spec: `score_v8g_c2.py:57` (`CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed")`).
     So RE2 is an admissibility constraint of the 3 Nov re-fit, not part of its objective. The registry record says
     exactly that ("a point qualifies only if every self-concept calibration row ... is in band").
   - The original v8e2 fit of both constants had the same kind of gate ("every K14/K25 calibration row in band",
     constants.yaml l.2222-2223 and l.2276), so RE2 has constrained these two constants since they were first set.
   - Live: `world.py:615` sets V8E2_SIGMA 2.0 and V8E2_TAU 36.0; they are read through `v8e2_sigma` (world.py:1937-1938)
     and the self-concept residual update (world.py:3528-3530), which runs whenever `V8E2` is on. `release_base.py:42`
     puts `"V8E2": 1` on the release base (D0027). constants.yaml gives both `role: fitted` with flags
     `fitted-to-restated-band`, `off-age-band`, `first-in-band` and `partial-grid-search`, and neither `off-stack` nor
     `inert-on-stack`, so `fit_records()` (target_registry.py:217, 224-227) keeps them.

2. **The change does only that.** Verdict: confirmed.
   - `--check` in the worktree: "153 entries, 67 provisional, 1 problem(s)", the one being the shallow-clone notice.
     targets-2.yaml parses.
   - The targets-2.yaml diff touches only RE2's `role_basis`, `fitted_by` and a new `fitted_by_superseded` (V8E2_AS, with
     its record unchanged). RE2's `band`, `role` (`tuned`), `provisional` and every clause are unchanged; no constant
     value, world default, targets.py band or check changes. targets.py is not in the diff (the earlier version's
     `FIT_RETIRED` and `propose_role` branch are gone).
   - FIT_RECORDS: with and without the two added entries, `fit_records()` differs on one key only, RE2 (gains
     V8E2_SIGMA and V8E2_TAU); no key is added or removed elsewhere, so no other row becomes newly tuned. RE1, RE4_coef
     and RE4_r already carried both constants.
   - `checks/` (the fast tier) has no code reading target_registry, targets-2.yaml, FIT_RECORDS, RE2 or the two
     constants; the only hits are prose in checks/EQUIVALENCE.md.

3. **The record is complete and honest; the PR description should add one scope note.** Verdict: confirmed, with a
   note (not a fix to this change).
   - `role_basis` and both `record` strings state what the code does: RE2 is an in-band gate of the 3 Nov re-fit, not a
     row the choice was centred on, and V8E2_AS (inert at the base, PR #390) is kept as history. The FIT_RECORDS comment
     says the same. This is fix (a) of the previous review, as written there.
   - The same gate also took in BF1_context, BF2_ratio, DC1_near, DC4_near_minus_far (on their re-stated latent
     bands), DV1_r_maths_verbal and P2-SC (score_v8g_c2.py:53-58, with `SC_KEPT` and `RESTATED` at l.22-25). None is
     listed for V8E2_SIGMA/V8E2_TAU. Five of them are tuned by other live fits already (`fit_records()`: BF1, BF2 ->
     V8E2_LAM; DC1 -> V8E2_A; DC4 -> V8E2_PSI; DV1 -> V8E2_PHI). P2-SC has no fit record at all and is tuned only by the
     calibration-row rule (target_registry.py:303-308, exempt from "names no constant" at l.903-904). The PR description
     should say that the re-fit gated on these rows too and that this change records only RE2 (whose only named fit was
     inert), leaving the others as they are. Listing them would be a separate, wider change.

4. **What the previous review left open.** Verdict: closed, except one note on flight 1.
   - Findings 2 and 4 of the previous review (RE2 used by a live fit and still deciding calibration verdicts; the
     restore step and `FIT_RETIRED` check) fall away: RE2 stays tuned, which is what the registry's definition says it
     is, and there is no `FIT_RETIRED`. Its stance against P2-SC is now consistent (both tuned).
   - Flight 1: the frozen `out/flight1-gated-rows.json` gates RE2 on `effort-state`, which came from V8E2_AS
     (mechanisms.yaml:910, in `effort-state` at l.817). `score_flight1.build` (l.241-245) reads the frozen file, so the
     registered scorer is unchanged. But `gated_rows()` derives owners from `tuned_by` (l.120-122), and `tuned_by` reads
     `fitted_by` (target_registry.py:783-786). After this change RE2's owners are V8E2_SIGMA and V8E2_TAU's mechanism,
     `self-concept-comparison` (mechanisms.yaml:639, 706-707), which is outside flight 1's cone and in `MOTIVATION`
     (score_flight1.py:71). A recompute would therefore file RE2 as "owned by motivation only" and differ from the
     frozen set. Keeping RE2 tuned does not avoid this: the owner moves with `fitted_by`. `flight_readiness` is not in
     this repository, flight 1 is a closed registration, and PR #390 moved six rows' `fitted_by` the same way, so this
     is not a blocker; the PR description should say it.
   - The previous review is committed in this change as `2026-12-02-re2-role-review.md`. Its title and verdict concern
     the superseded commit 79d5c6e (not on this branch). Keeping it is right, as the record of why the change took this
     form, but the PR description should say that it judged the earlier version and that this review judges the current
     one, so a reader does not take its DO NOT MERGE as the verdict on this PR.

## Overall verdict

**APPROVE.** The change records a true edge (RE2 gated the live sigma/tau re-fit), names only live constants, moves
the inert V8E2_AS to history, and changes no band, role, value or model output; `--check` is clean apart from the
shallow-clone notice. Notes for the PR description, none of which needs a code change:

- the sigtau re-fit also gated on BF1_context, BF2_ratio, DC1_near, DC4_near_minus_far, DV1_r_maths_verbal and P2-SC;
  this change records only RE2 (finding 3);
- RE2's owner for flight 1's gating moves from `effort-state` to `self-concept-comparison`; the frozen gated set is
  unaffected, a recompute would differ (finding 4);
- `2026-12-02-re2-role-review.md` judged the superseded RE2 -> diagnostic version; this file is the review of this one.

Once this review is linked from the pull request, the author adds the `band-review` label (CONTRIBUTING.md l.100-101).
