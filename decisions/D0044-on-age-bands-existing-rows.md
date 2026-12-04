# D0044 On-age bands for 39 existing target rows

Recorded 4 Dec 2026. Proposed by an agent for the maintainer from a band review written from the sources by reviewers
who saw no simulated value (`model/reviews/2026-12-04-band-review-existing-rows.md`, which gives each row's source,
location and derivation). The reviews behind it are a separate study, to be reported in the next research report. It
takes effect when the maintainer merges it.

**Waiver.** CONTRIBUTING makes a change meant to move the reference wait for the monthly validation. These band edits
move stored verdicts in the fast tier's reference (below), and they ship in 1.1.0 under the same waiver as D0038: the
maintainer's decision of 4 Dec 2026. The release base (`edaf43761f67e507`) is unchanged, no world setting or statistic
moves, and every band was set by a reviewer who saw no model value.

**What changes.**
- Registry (`model/targets*.yaml`): 39 entries. Bands move on 29, `age_status` on 17 (and `model/target-ages.json`),
  clause texts are corrected where they described a quantity the code does not compute, and each entry gains a
  `source.band_review_2026_12_03` note with its citation and the review file.
- Code-side bands, so `target_registry.py --check` passes (0 problems): `targets.CORRECTED` (AT2_r, C4S_bottom, C4S_top,
  C4S_gap, G2_heavy, H1_bottom, H1_top, KPb_before, KPbT_weak_e, KPb_weak_e, KPbT_weak_n, KPc_l1, KPc_ratio,
  M3_right_hub, PH_intrusive, PH_supportive, TG_ratio), `V8F_CALIB` (five V8E rows), `V8F_SC_ROWS` (BF1_context,
  BF2_ratio), `V8F_RE_ROWS` (RE1, RE4_r), `V8F_RE2`, and `SCORED_ON` (DC1_near, DC4_near_minus_far). `SCORED_ON` gains a
  `registered` band for the two DC rows, the band v8h, flight 1 and the emulator's last registration scored, and
  `checks.ScoredOn` compares those copies with it. `patterns.BANDS` keeps the bands as first registered.
- M3_right_hub's sign band, which could not fail (the statistic is ≤ 0 by construction), becomes a magnitude band
  [−.75, −.05].
- The C4S bands are aggregates computed from the Eedi NeurIPS 2020 Education Challenge data (Wang et al., 2020,
  https://doi.org/10.48550/arXiv.2007.12061; CC BY-NC-ND 4.0, not redistributed). LearnerSim's CC BY 4.0 covers those
  aggregates, not the data. The registry rows and the band review carry the credit and the licence.

**What does not change.** Clause grades: the reviewers proposed 15 grade changes, but a grade in force needs two blind
grades from two model families (PLAYBOOK 4.4), so every existing clause keeps its reconciled grade and its
`band_adequacy` and `role` are recomputed for the new band. Three new size clauses (M3_right_hub, PH_intrusive,
PH_supportive) are `pending-second-grade`. Roles: the report-only recommendations (DC2_gap, DC3_near_ratio, G2_share)
go in a later change. The H1 pattern verdict in `patterns.py` still requires top > bottom; the registry's H1 rows are
out of the live bands, and the two-sided reading goes with the H1 role change.

**Held back.** Ten rows in the stage-5 sealed set that the reviews re-banded keep their registered bands until stage 5
has read them. P6_support's reviewed band [0.45, 1.50] is not applied: P6_support is a fast target and a built-in
plumbing check, and the fast tier does not pass it against that band (more than 2 seed SDs outside). It waits for a
full-size reading on spent seeds and a decision; its registered band stands.

**Checks.** `target_registry.py --check`: 153 entries, 0 problems. `checks.ScoredOn` passes. Fast tier, reference
regenerated (`--update-reference`): no statistic changes; eight stored verdicts change, all pattern verdicts read against
the new bands (`v5a` and `v7c`: C4 now fails, on C4S's on-age bands; `v5c`: M3 now fails, on M3_right_hub's magnitude
band; `v6c`: KP-c now passes, on KPc_l1's and KPc_ratio's on-age bands), each a verdict string and its check. No other
path of the reference moves. RULE, BASE, PLANTS pass; TARGETS passes, 40 of 43 fast targets in band with three near
misses (PH_supportive, C4S_top, C4S_gap, each within 2 seed SDs). The release base is not changing, so the near misses
need no full-size reading now; they are to be read at full size before any base is adopted against these bands.
Reference SHA-256 1d460cc59f5516ceeef96cb7082c1cd8f66834054f3cc444165aff681721588d.
