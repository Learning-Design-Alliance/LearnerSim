# D0045 Further bands, new targets and roles

Recorded 4 Dec 2026. Proposed by an agent for the maintainer from a band review written from the sources by reviewers
who saw no simulated value of the rows (`model/reviews/2026-12-04-band-review-further-rows.md`, which gives each row's
source, location and derivation). The derivations behind it are a separate study, to be reported in the next research
report. It takes effect when the maintainer merges it.

**Waiver.** CONTRIBUTING makes a change meant to move the reference wait for the monthly validation. These band edits
move stored verdicts in the fast tier's reference (below), and they ship in 1.1.0 under the same waiver as D0038 and
D0044: the maintainer's decision of 4 Dec 2026. The release base is unchanged, no world setting or statistic moves,
and every band applied was set by a reviewer who saw no model value of the row.

**What changes.**
- Bands, in the registry (`model/targets*.yaml`) and in `targets.CORRECTED`, from sources in the simulator's context
  (a union across contexts is refused and named as the rival): KPa_diff [−.20, .34], over the four concepts its source
  compares item to item rather than the largest pair; PS2_quit [.058, .14] and PS2_share [.063, .15], read on all
  pairs of the ASSISTments 2015 skill-builder data; M1_switch_rw [.05, .17] and M3_pairs [−.16, +.17], on
  misconception items only (Levin & Druyan 1993). `age_status` is set on all five (and in `model/target-ages.json`).
- New targets: G2_share_time [.002, .071] (gaming as a share of time, issue #374), SM_slope [−.025, −.001] (tuned:
  STAMINA's fit uses it) and M1_prevail_ratio [.5, 1.5] (its no-effect value, parity, added to
  `target_grades.NULL_VALUE`), each with clauses `pending-second-grade`; persistence_1y [.20, .55] as a draft
  (`targets.STAGED_DRAFT_1`, `effective: draft`): the model has no readout for it yet.
- KPa_diff, PS2_quit, PS2_share and AT2_r leave `targets.STAT_IN_DOUBT`; they stay diagnostic (hazy clauses,
  report-only) until a registration sets their roles.
- P2-SC is recorded as a duplicate of P2_self_concept (`duplicate_of`) and reads its discrimination from it (#251).
- Recorded on the entries, not applied: report-only for DC2_gap, DC3_near_ratio and G2_share (`role_review_2026_12_04`;
  a fit record binds each, so it stays tuned until the next calibration refits without it); DC2_far a component of
  DC3_far_angle; C4_gap already diagnostic; haze code ID on KPbT_weak_e, KPbT_weak_n and KPb_weak_e
  (`haze_codes_proposed`); a route check on C4S_bottom (`route_check`: C4G_bottom against .01-.25, reported, never
  scored).
- `model/ps_shares.py` computes the PS2 aggregates from the ASSISTments 2015 data, and
  `model/out/ps-shares/result.json` holds them. We acknowledge the ASSISTments TestBed, which provided the data
  (Heffernan & Heffernan, 2014, https://doi.org/10.1007/s40593-014-0024-x). Its terms allow research use only, with no
  redistribution and no commercial use; the data are not in this repository, and LearnerSim's CC BY 4.0 covers the
  aggregates, not the data. The corpus is registered in `data/data-sources.json` (`assist2015-skillbuilder`), whose
  `about` now says that corpora whose terms allow published aggregates and code are listed too.

**What does not change.** Clause grades in force (a grade needs two blind grades from two model families, PLAYBOOK
4.4); KPa_diff's and M3_pairs's `band_adequacy` is recomputed (both now admit the null; hazy, so report-only, as before).
`TARGET_IN_DOUBT` keeps M1 and M3, and `score.NOT_CREDITED` keeps PH, C4 and KP-b. `patterns.BANDS` keeps the bands as
first registered.

**Held back.** Three rows in the stage-5 sealed set that the reviews re-banded, added or coded keep their registered
records until stage 5 has read them. P6_support and D0044's three near misses (PH_supportive, C4S_top, C4S_gap) wait for
a full-size reading on spent seeds.

**Checks.** `target_registry.py --check`: 157 entries, 0 problems. Fast tier, reference regenerated
(`--update-reference`): no statistic changes; six stored values change, the KP-a pattern verdict in `v6c`, `v7c` and
`v7d` (KP-a now fails, on KPa_diff's band over all four concepts), each a verdict string and its check. No other path of
the reference moves; the PS2, M1, M3 and new-target bands move no stored verdict. RULE, BASE, IDENTITY and PLANTS pass;
TARGETS passes, 40 of 43 fast targets in band with D0044's three near misses (PH_supportive, C4S_top, C4S_gap, each within
2 seed SDs), unchanged. Reference SHA-256 90587b9e81b821f13ddc4bec30ac3f179efdbf7c1d7bf34bc8bc1401326fd7c3.
