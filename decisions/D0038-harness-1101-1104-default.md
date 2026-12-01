# D0038 The reviewed harnesses HARNESS_1101 and HARNESS_1104 are the default

Recorded 1 Dec 2026. Proposed by the programme's structural search (an agent), under the maintainer's instruction of
1 Dec 2026 to adopt what tests show improves the base model and bring it as a pull request he decides to push forward.
It takes effect when the maintainer merges it. The release base (world settings, ee7be3200aeb46cd) is unchanged; only
the statistics code's defaults change.

**Why.** Both switches carry harness corrections a blind review approved "from the next registration":
`HARNESS_1101` (PREREGISTRATION, "C4, LA and EE1", 1 Nov 2026: C4S on 30/40/30 leave-one-out thirds as the Eedi
analysis groups learners; LA on the registered 20 items; EE1 on deciles with a holdout half) and `HARNESS_1104`
(`reviews/2026-11-04-lc-z1-harness-review.md`: LC on midrank rho within constructed response; Z1 on the unit's own
test). The targets registry already reads LC under HARNESS_1104 (`targets.py`, `harness_switch`), and a source audit of
1 Dec found C4S computed on latent-level tertiles by default, which is not what its source measured.

**Test.** Full-size runs (1,500 learners), spent seeds 0, 1 and 2, the release base, the switches off against on:
- LC passes on all three seeds with the switches on, and fails on all three with them off.
- EE1 passes on two of three seeds on, none off.
- No other pattern check changes on any seed. Registered targets in band, summed over the three seeds: 176 off, 176 on.

**Decision.** `patterns.HARNESS_1101 = 1` and `patterns.HARNESS_1104 = 1` by default; 0 reproduces wave 1 and earlier
runs. `HARNESS_1101B` is unchanged (off).

**Checks.** Fast tier, reference regenerated (`--update-reference`): 11 statistics change (C4S_bottom, C4S_gap, C4S_top;
EE1's three decile statistics; LA_diff, LA_r, LA_r_raw; V6A's summary and its LC check, which now passes) and 41 are
added (the pre-review `_h0` keys kept for comparison, C4S_middle and its counts, and Z1's per-source and GPT-base
report-only keys); none is removed. RULE, BASE, IDENTITY (418 of 418 exact), PLANTS and TARGETS 43 of 43 pass. Readings
recorded before this record stay as they were; wave 2 of the structural search reads the new defaults.
