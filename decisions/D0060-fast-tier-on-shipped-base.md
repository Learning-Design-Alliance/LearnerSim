# D0060 The fast tier reads the shipped base (R5 on)

Recorded 4 Dec 2026, on the maintainer's decision of 4 Dec 2026 ("rebuild the fast tier with R5 on ... rebuild the
fast-tier reference"): D0027's option (c), not taken then. Proposed and merged by the maintainer's agent.

**Waiver.** CONTRIBUTING makes a change meant to move the reference wait for the monthly validation. This change moves
every stored statistic of the fast tier's reference and ships in 1.1.0 under the same waiver as D0038 and D0044-D0047:
the maintainer's decision of 4 Dec 2026. The release base (`ee7be3200aeb46cd`, world.py's defaults) is unchanged; no
world setting, statistic or model output moves. What moves is the configuration the fast tier reads.

**Why.** Since D0027 the release base has carried the motivation stack R5, but the fast tier set R5 back off
(`fast_tier.R5_OFF`), so its reference, its seed SDs and its near misses were of a configuration that does not ship. It
could not see R5's effects: on the shipped base C4S_gap reads .106 at full size (below its band on every seed), which
the fast tier read as an in-band near miss; and P6_support, below its reviewed band with R5 off, is inside it on every
seed with R5 on, which is why D0044 held that band back.

**What changes.**
- `checks/fast_tier.py`: the runs read world.py's defaults as they ship (no `R5_OFF`); `read_digest()` is the release
  base's own digest, and BASE compares the reference's digest with it. `R5_OFF` stays as a named setting, with
  `r5_off_digest()`, for the state-estimator smoke (whose reference was made with R5 off and is not changed here) and
  for diagnostic scripts that reproduce R5-off reads. `--measure-sd` saves each seed as it ends and a relaunch skips
  the seeds saved (`checks/out/`, ignored; deleted once the SDs are written).
- `checks/reference/`: regenerated (`--update-reference`) on the shipped base. 478 paths of the reference move (every
  statistic R5 touches, and the stored verdicts read from them); 444 scalars compared, 102 held-out entries dropped as
  D0047. `base.json` digest `edaf43761f67e507` (R5 off) -> `ee7be3200aeb46cd`; REL is unchanged. Reference SHA-256
  9358be9a6f15ac474a7afd143ad0d2d655ac1213b73ca50cf6ce7320726d434d.
- `checks/fast-targets-sd.json`: remeasured (`--measure-sd`, 16 spent seeds, N 500) on the shipped base. The stored C4S
  SDs also predated D0038's thirds; they are now of the current statistic.
- **P6_support's reviewed band [0.45, 1.50]** (Lamborn, Fischer & Pipp 1994, Table 2 and Fig. 1, p. 502; D0044's
  review, held back there) is applied: `targets.CORRECTED` and its registry row (`band_review_2026_12_03`).
  `patterns.BANDS` keeps the band first registered. The size clause's text and grades still describe the registered
  band [0.20, 1.20] and its source (Kitchener et al. 1993); restating that clause needs two blind grades (PLAYBOOK 4.4)
  and goes in a later change.
- **Confirmed out: C4S_gap and C4S_bottom.** `checks/fast-targets.yaml` gains a `confirmed_out` list: a fast target
  confirmed outside its band at full size on the release base, with its D-record. The fast tier reads and prints it
  on every run ("CONFIRMED OUT"), does not gate it, and says so if it comes back inside its band. Its band is not moved.
  - C4S_gap: full size (1,500 learners, 16 spent seeds 0-16 without 12, on main before this record) .106, SD .018, 0 of 16 in
    [.26, .44] (registered rule: OUTSIDE; inference stance (ii), proposed: I 2.91). Fast world: seed 0 .069, 16-seed
    mean .102, 0 of 16 in band.
  - C4S_bottom: full size .514, SD .015, 0 of 16 in [.23, .44], from the same runs (`patterns.py` computes C4S_gap as
    C4S_top minus C4S_bottom per seed, so C4S_bottom = C4S_top − C4S_gap exactly). Fast world: seed 0 .509, 5.46 seed SDs
    above, 16-seed mean .509, 0 of 16. The same finding as C4S_gap: C4S_top is unchanged by R5 (full size .620, 15 of
    16 in band), so R5 raises the bottom third's systematic share. The brief named C4S_gap; C4S_bottom is its other
    side, recorded the same way, and is named for the maintainer.
  These are findings about the model on its shipped base. C4 stays carried, not credited (`score.NOT_CREDITED`, a note
  added there).

**Fast tier, before and after** (seed 0, N 500; bands `targets.current()` after this change):

| target | band | R5 off (before) | shipped base (after) | after: 16-seed mean, SD, in band |
|---|---|---|---|---|
| P9_testing | [.20, .90] | .278 pass | .355 pass | .356, .055, 16/16 |
| P6_support | [.45, 1.50] (was [.20, 1.20]) | .411 pass on [.20, 1.20]; 2.56 SDs below [.45, 1.50] | .501 pass | .517, .019, 16/16 |
| P1_gain | [.02, .10] | .042 pass | .024 pass | .020, .006, 10/16 |
| P2_achievement | [.55, .80] | .748 pass | .796 pass | .798, .020, 10/16 |
| P5_item_repeat | [.02, .12] | .065 pass | .056 pass | .057, .003, 16/16 |
| P13_summer_loss | [.05, .35] | .186 pass | .256 pass | .281, .019, 16/16 |
| H1_bottom | [.03, .45] | .193 pass | .204 pass | .207, .006, 16/16 |
| H1_top | [.03, .45] | .275 pass | .259 pass | .284, .018, 16/16 |
| S1_harvesters | [.01, .06] | .030 pass | .034 pass | .027, .008, 16/16 |
| M4_isolates | [.02, .10] | .044 pass | .044 pass | .034, .011, 14/16 |
| PH_supportive | [.05, .35] | .000 near miss (1.17 SDs) | .090 pass | .085, .038, 14/16 |
| N1_low | (−inf, .20] | .008 pass | .010 pass | .014, .003, 16/16 |
| N1_high | [.60, inf) | 1.000 pass | 1.000 pass | .988, .018, 16/16 |
| NWi_wicked | [1.0, 3.0] | 2.011 pass | 3.046 **near miss** (0.07 SDs) | 1.695, .713, 12/16 |
| KPb_before | [.60, .95] | .757 pass | .749 pass | .760, .009, 16/16 |
| C4S_bottom | [.23, .44] | .357 pass | .509 **confirmed out** | .509, .013, 0/16 |
| C4S_top | [.60, .78] | .591 near miss (0.51 SDs) | .578 near miss (0.98 SDs) | .611, .022, 11/16 |
| C4S_gap | [.26, .44] | .234 near miss (0.60 SDs) | .069 **confirmed out** | .102, .026, 0/16 |
| KPbT_strong | [.55, .75] | .629 pass | .680 pass | .663, .022, 16/16 |
| KPbT_weak_e | [.40, .70] | .566 pass | .603 pass | .578, .027, 16/16 |

Before: 17 in band, 3 near misses (PH_supportive, C4S_top, C4S_gap), 20 gated. After: 18 gated targets, 16 in band,
2 near misses (NWi_wicked, C4S_top), 2 confirmed out. RULE, BASE, IDENTITY (444 scalars, all exact), PLANTS
(`SIG_retest_r` .859 -> .625 under the plant, floor .05) pass.

**Near misses.** C4S_top's is confirmed in band at full size on the shipped base (.620, 15 of 16; stance I 0.48).
NWi_wicked's is new: seed 0 reads 3.046 against [1.0, 3.0] (0.07 seed SDs); the fast world's 16-seed mean is 1.695
(12 of 16 in band) and its seed SD doubled with R5 on (.39 -> .71), so seed 0 is a high seed. It is not yet read at
full size; that reading is owed before the 1.1.0 D-record. P1_gain and P2_achievement pass at seed 0 but sit on a band
edge in the fast world (10 of 16 seeds in band each); they are reported, not changed.

**Rivals, not adopted.** (a) Keep R5 off and hold P6_support's band back (D0044, D0027 option b): the fast tier would
keep guarding a configuration that does not ship. (b) Drop C4S_gap and C4S_bottom from the fast targets: hides a
confirmed finding; `confirmed_out` keeps it printed. (c) Widen their bands: a band is not moved to make a model pass.

**What changes for other work.** Any branch from before this record runs the fast tier with R5 off and its old
reference; after merging main, IDENTITY, TARGETS and the seed SDs are of the shipped base. A switch that is off by
default must still leave the new reference identical. Candidates read with `--with` now read against R5-on SDs and
bands, so a candidate's TARGETS changes from what an R5-off run showed. Diagnostic scripts that read
`fast-targets-sd.json` as R5 off (`diag/at5d_diagnosis.py`) now read R5 on; their stored outputs stand.

**Checks.** `target_registry.py --check` (0 problems), the fast tier as above, and the band review
(`model/reviews/2026-12-04-band-review-fast-tier-r5-on.md`).
