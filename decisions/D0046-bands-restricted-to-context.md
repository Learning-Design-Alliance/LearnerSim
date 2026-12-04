# D0046 Bands restricted to the simulator's context

Recorded 4 Dec 2026. Proposed by an agent for the maintainer from a band review written from the sources by a reviewer
who saw no simulated value of the rows (`model/reviews/2026-12-04-band-review-context-rows.md`, which gives each row's
source, location and derivation). The review behind it is a separate study, to be reported in the next research
report. It takes effect when the maintainer merges it.

**Why.** D0044 widened seven rows by taking the union of sources that differ from the simulator in age, measure or time
order. A band is the band of the sources that share the simulator's context: school mathematics, ages 8-11, the
statistic's own measure and time scale. Where sources differ in context, the band comes from the matching ones, and the
union across contexts is named as the rival and refused.

**Waiver.** CONTRIBUTING makes a change meant to move the reference wait for the monthly validation. These band edits
may move stored verdicts in the fast tier's reference, and they ship in 1.1.0 under the same waiver as D0038, D0044
and D0045: the maintainer's decision of 4 Dec 2026. The release base is unchanged, no world setting or statistic moves,
and every band applied was set by a reviewer who saw no model value of the row.

**What changes.**
- Bands, in the registry (`model/targets*.yaml`) and in `targets.py` (`V8F_CALIB`, `V8F_SC_ROWS`, `V8F_RE_ROWS`,
  `V8F_RE2`), with D0044's band named as each row's rival:
  - RE1 [.12, .22] and RE2 [.03, .13]: Wu et al. 2021's childhood stratum (tests); the teacher-judgement cells are
    dropped.
  - V8E_ach_to_value [−.01, .15]: Lichtenfeld et al. 2023's test paths over one year.
  - V8E_stab_value [.43, .80]: the latent on-age estimates (Lichtenfeld et al. 2023; Paschke et al. 2025).
  - V8E_r_effort_pre [−.02, .22]: Putwain et al. 2019 (achievement measured before engagement).
  - BF2_ratio [−.90, −.45] (BF2_angle [−0.733, −0.423]): Guo et al. 2018, grade 4; `age_status` PART → ON.
  `model/target-ages.json` follows.
- TG_ratio goes report-only (`targets.STAT_IN_DOUBT`): no on-age source shares the simulator's design. Its band
  [.5, 2.6] stays on the entry, reported and not counted, and it leaves `checks/fast-targets.yaml`.

**What does not change.** Clause grades in force (a grade needs two blind grades from two model families, PLAYBOOK
4.4). `band_adequacy` and `role` follow the new bands: V8E_ach_to_value's and V8E_r_effort_pre's bands now hold zero, so
their clauses admit the null; V8E_r_effort_pre's firm direction clause becomes a fit band, with a `band_task` recording
that no on-context band clear of zero can be derived. Fit records and `patterns.BANDS` keep the bands as first
registered; registrations before this one scored the bands as they stood then, and their verdicts stand.

**Held back.** None of these rows is in the stage-5 sealed set.

**Checks.** See the pull request: `target_registry.py --check`, the fast tier and its reference.
