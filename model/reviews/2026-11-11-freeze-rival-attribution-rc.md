# Freeze check: rival_attribution_rc (AT4_r single-mechanism test, Amendments 1-6)

Date 2026-11-11. Verifier: a model of a different family from the author (openai/gpt-6-sol, through shared/llm.py),
given the complete file, the cross-family design review and the mechanical outputs below, and asked only whether the
code does what the registered text says. It did not write any part of the study. **Limit, stated:** the verifier
cannot run code. The mechanical checks (hashes, selftest, refusals, seed scan, floor recomputation) were run by the
author and are recorded as the author's; the main session may want an agent with repository access to repeat them at
registration (registration decision (d) already requires the selftest re-run at the registered commit).

## Hashes

- Commit frozen: `an earlier commit`
- sha256 `rival_attribution_rc.py`: `0a98d2dd2f7793d002587593cb8fdc1c5f65a74c3d89b7efdb81304b3f29bc9d`
- sha256 `rival_coupling_cc.py` (frozen helper, imported for maximin_lhd, features, emulate): `6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab` (unchanged since an earlier commit)

## Verdict

**FROZEN at an earlier commit** (fifth pass). Passes 1-4 were NOT FROZEN; each list of minimum fixes was taken verbatim as code
changes (Amendments 3-6 in the file). No threshold, verdict, seed or design choice changed in those amendments, except
one vocabulary line (Amendment 4: several failing instrument checks are listed together).

## Pass history (minimum fixes asked; all applied)

### Pass 1: NOT FROZEN

Minimum fixes:

1. Enforce registration, complete required hashes and decisions, and an existing `fit.json` before any directly invoked counted `job`; remove the unlisted Q3 outcome and handle zero-variance paired differences consistently with section 7.
2. Carry Amendment 2’s full-model row exclusions through **all** stage-B calculations, ranking and GO choice, and record them in `fit.json`.
3. Run and report `msw0` even when no rival GO is found.
4. Enforce floor/identity outcomes, validate job-file phase, seed and required contents before decisions, gate each phase, and check the deadline before any resumed decision or verdict.

### Pass 2: NOT FROZEN

Minimum fixes:

1. Validate the required registration decisions affirmatively and bind an existing `fit.json` to that registration.
2. Exclude and record full-model rows unavailable at any applicable refit stage; handle an empty scored-row set without crashing.
3. Validate every run file’s required results, including counted diagnostics/grid structure and legitimate versus missing tuned rows.
4. Check the deadline before **every** phase decision, including fully cached refit phases.
5. Use `.195` for FL2’s stated reachability condition, and emit only a registered instrument-failure outcome when multiple floors fail.

### Pass 3: NOT FROZEN

Minimum fixes:
1. Enforce the marker and seven-hour deadline for directly invoked jobs and before any post-stop outcome.
2. Validate exact counted grid keys and finite decision inputs before treating files as complete or issuing verdicts.
3. Use `.195`, not `rf.mean()`, for each family’s reported FL2 target reachability.

### Pass 4: NOT FROZEN

Minimum fixes:

1. In `_valid`, require finite D1–D3 at every counted rival grid point before treating the phase as complete.
2. Recheck the deadline after `identity_checks` and before writing any instrument-failure outcome.

### Pass 5 (final)

1. **Verdict strings — PASS.** `q1_verdict`, `q2_verdict`, `q3_verdict` and `study_verdict` produce the section 7 outcomes, including Amendment 1’s “MOVED, FULL MODEL NOT REPRODUCED” and “AT SOME LOADING” wording. `run_all` uses Amendment 4’s listed multiple-floor form, “INSTRUMENT FAILED (FL<n>, FL<m>, ...).” I find no extra verdict string or missing listed outcome.

2. **Thresholds — PASS.** `CUT = 3`; `q2_verdict` uses signed `z >= 3`; `tuned_pass` uses `max(CUT, I_base + SLACK)` with `SLACK = 1`. `at4_record(True)` selects the staged record, and `imp` uses between-seed variance divided by seed count.

3. **Seeds — PASS.** `job` asserts 148–157 for counted jobs and spent 0–31 otherwise; `lean` asserts spent pilot/floor seeds 20–27. Neither permits 92–147 or uses reserved 158–177.

4. **Leakage and ordering — PASS.** Outside counted jobs, `job` substitutes noise before `v6b_end` and retains only TUNED results. `run_all` writes `fit.json` before counted jobs; direct counted `job` requires `gate`, a registration-bound fit and the running clock. `gate` refuses missing registration and checks affirmative decisions and pinned hashes.

5. **Refit — PASS.** `fit_rival` follows section 6’s stage A then B: box, 24-point LHD and six held-out points, `.7` emulator gate, shift and variance, pool rule, eight maximin points, round two on 0–2, two confirmations on 0–4, GO rule and choice. It carries the amended full-model row exclusions through the applicable calculations and stops without a decision if none remain scored.

6. **Arms — PASS.** `ARMS`, `NO_ATTR_OV` and `check_narrow` implement section 5’s switches. `q2_verdict` supplies the bundle and wiring-check tags; `report` supplies Q1 status before “NECESSARY” can be issued. `msw0` receives a Q2 reading even without rival GO.

7. **Stop and completeness — PASS.** `deadline_from` writes the marker once. `check_deadline` covers cached phase decisions and resumed verdicts; counted `job` checks the clock directly. The fourth-pass fixes are present: `_valid` requires finite `r` **and D1–D3** at every counted rival grid point, and `run_all` rechecks the deadline after `identity_checks` before an instrument outcome. `require_complete` blocks incomplete phases.

8. **Other routes or silent seed loss — PASS.** `run_jobs` reports failed jobs, and `require_complete` blocks missing or invalid files rather than dropping their seeds. The floor/identity gate replaces verdicts with the registered instrument-failure outcome. I find no remaining unstated route to a verdict.

The first-pass minimum fixes remain in place; the subsequent completeness, FL2 target-size and stop fixes are also present. The author’s mechanical outputs are consistent with these findings, though I have not run the code.

FROZEN

## Mechanical outputs (author-run, recorded as such)

```
== mechanical outputs (run by the author at an earlier commit) ==
sha256 rival_attribution_rc.py 0a98d2dd2f7793d002587593cb8fdc1c5f65a74c3d89b7efdb81304b3f29bc9d
sha256 rival_coupling_cc.py 6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab
selftest PASS: helper hash, NO_ATTR_OV, seeds, every verdict string, tuned rule, formation, gate refusal; narrow switches {"path_quit": ["Q_AB"], "path_sc": ["AB_BETA", "AB_PAV", "EFF_TAU", "HELP_TAU"], "path_val": ["EXT_VAL"], "msw0": ["MS_W"], "bundle": ["AB_BETA", "AB_PAV", "EFF_TAU", "EXT_VAL", "HELP_TAU", "Q_AB", "Q_RUN"]}; identity {"hooks": 0, "inert_msw0": 0, "inert_rival": 0, "inert_bundle": 2, "live_full": 35} (differing fields)
run without registration: REFUSED: no registration (out/rival-attribution-rc/registration.json). The counted run waits for the main session's registration (section 11).
direct counted job without registration: REFUSED: no registration (out/rival-attribution-rc/registration.json). The counted run waits for the main session's registration (section 11).
floor.json: FL1_pass True FL2_fail False
seed scan 148-177: out/ names 0; seed fields 0
your pass-1 to pass-4 replies are below; Amendments 3-6 answer them. selftest PASS after Amendment 5; floor.json regenerated from the same runs: reaches_target_size R1 H inf False, H 180 True, H 60 True, H 20 True, R2 False; FL2_fail False.
```

## Disclosure

No AT4_r value of any model was computed, read or printed in writing, reviewing or freezing this study. Outside the
counted phase the code computes the AT keys on independent noise (Amendment 2). The floor read planted traits only.
