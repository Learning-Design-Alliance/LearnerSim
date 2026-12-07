# Memory rivals carried as an uncertainty band (PROCESS 27, PLAYBOOK 7)

found the memory rivals not separable on open data; (David) rules that the model carries them side by side
and reports the spread instead of seeking a study. This trace runs the current form and the three rivals and marks
which outputs depend on the choice. Simulator output only: no corpus is read, nothing under the programme's private research folder or
`a separate study` is opened, `world.py` defaults are not changed and nothing is registered.
Script: `traces/memory_ensemble.py`. Output: `traces/memory_ensemble.json`.

## 1. The rule (written 4 Nov 2026, before any arm was run)

**Arms.** World defaults; harness as the base's 500-learner wind tunnel (`OVERRIDE=N_LEARNERS=500,
patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1`, as `wt500-s2-base`). The rivals are default-off switches in
`world.py`, built from the closed forms of `traces/memory_discriminators.md` §1. They act on recall θ only; familiarity
keeps its current rule in every arm. The memory trio (`MEM_FLOOR` 1) is not built, so each rival is built
against the **current** form, not the trio:
- **CURRENT**: every switch off.
- **R1, power law without floor**: `MEM_FLOOR=2`, `MEM_C=1`. The gain above θ0 decays by (1 + t/h)^(−c), with no floor.
- **R2, storage/retrieval savings**: `MEM_SAV=1`, `SAV_K=1`. Each attempt's or lesson's gain while θ < peak is multiplied
  by 1 + SAV_K·S/L, never past the old peak. S is the component's realised gains so far, and it never decays. Decay is
  the current form's.
- **R3, interference clock**: `MEM_INTF=1`, `INTF_WG=1`. Decay time advances per calendar day by (1 + W·g)/m, where g is
  the learner's new gain that day from attempts and lessons. W·g is set to INTF_WG·g/ḡ_d, with ḡ_d the population mean
  gain that day, so a mean-gain day ticks twice as fast as a gain-free day (the trace's primary W·ḡ = 1). Weekends and
  summer tick 1/m. m = 1 + INTF_WG·180/336 (school days over the calendar days of one term plus summer), so the
  population's mean clock over a cycle is 1. The floor is the current form's.
  - The task named this constant W. It is `INTF_WG` here because `W` is the module alias every harness script gives
    `world` (`import world as W`).
  - It differs from the discriminator trace in one way: there W was a fixed constant (W·ḡ = 1 at the harvest's mean),
    here ḡ is that day's mean. The term and summer means are the same.
  - `space()`'s retrievability still uses calendar gaps.

Seeds **0, 1, 2** (spent), N 500, at most 3 processes at once.

**Reported outputs.**
1. **Every banded target** that `target_registry.banded_keys()` holds (`targets.current()`, `BANDS_1101B` and the v8f
   rows) and that `patterns.py` writes on this configuration. A key the run does not produce is listed as not
   produced (the v8f rows, V8F being off).
2. **Design-relevant outputs** from `traces/memory_ensemble.py`, run on the pure world (`build` + `school_day`, no
   harness). Same arms and seeds.
   - **RET_1w, RET_4w, RET_12w**: retention after 7, 28 and 84 calendar days of no practice. The sample is every
     learner-component used on school day 99 with a gain (θ − θ0 > 1e-6). Each is copied at the end of that day and
     decayed with the arm's own `decay_to`. The rest of the learner's learning goes on, so R3's clock runs on the real
     days that follow. Retention is the mean share of the gain kept, (θ_t − θ0)/(θ − θ0). The 84-day gap ends inside term.
   - **RET_SUMMER**: the same share across the first summer, from the end of school day 179 to the start of day 180
     (86 calendar days). The sample is components used on days 175-179.
   - **SPACED_GAIN**: the gain from spaced over massed review. This is `patterns.py`'s SP1 harness (`SP1_means`):
     `SP1_means` at a 20-school-day gap minus at a 1-day gap, with the test 50 days after the second session. Also
     **SPACED_GAIN_10** (10 days against 1).
   - **Summer-loss figure**: `P13_summer_loss`, a banded target, reported with the targets, plus RET_SUMMER above.

**"Depends on the memory choice"** (per output).
- spread = max − min over the four arms of the arm's mean over seeds 0-2.
- SE = the standard error of a difference between two arms' 3-seed means: s·√(2/3), with s the pooled within-arm SD
  across seeds (4 arms × 3 seeds, 8 df).
- half-width = (hi − lo)/2 of the output's band. It is absent for a one-sided band and for a design output.
- **DEPENDS** if spread > max(half-width, 2·SE). Otherwise **DOES NOT DEPEND**.
- Report-only, it cannot change a verdict:
  - which rival is furthest from CURRENT, and each rival's paired difference from CURRENT;
  - whether the spread also exceeds 3.2 SE, the 5% critical value of the range of four 3-seed means under no
    difference (Monte Carlo, 400,000 draws).
- Stated before the run: with no band, the 2-SE rule flags about 26% of outputs whose arms do not differ at all (same
  Monte Carlo). A DEPENDS on a band-less output under 3.2 SE is therefore marked *within noise at 5%*.
- Expected structure, stated before the run:
  - R2 cannot change the retention outputs except through the levels it reaches (savings act on gains only);
  - R1 lowers long-gap retention most (no floor);
  - R3 speeds term-time decay for learners who gain more than the day's mean and slows the summer (summer rate 1/m = .65).

**Byte identity when off.** Before the switches were written, `patterns.py --seed 0` was run on the unchanged
`world.py` (tag `mem-ens-pre`). After the change, seed 0 is run twice: every switch off at defaults (CURRENT,
`mem-ens-cur`), and every switch off with its constant set to a non-default value (`MEM_C=1.5, SAV_K=5, INTF_WG=4`;
`mem-ens-inert`). Each output JSON must equal the pre-change one byte for byte once its two run-identity keys
(`version`, `seconds`) are removed.

## 2. Results (4 Nov 2026; spent seeds 0-2, N 500; `traces/memory_ensemble.json`)

**Byte identity when off: passed.** `patterns.py --seed 0` with every switch off (`mem-ens-cur`), and with every switch
off and its constant at a non-default value (`mem-ens-inert`: MEM_C 1.5, SAV_K 5, INTF_WG 4), wrote JSON identical to
the pre-change run (`mem-ens-pre`) once `version` and `seconds` were removed (`--identity`: True, True).

**One fix after the first run, disclosed.** R3's first `patterns.py` runs crashed in `lb_known`, which calls `decay_to` at
a fractional calendar day (months × 30.44). The clock now interpolates within a day (`_ic_at`), on the R3 path only, and
the three R3 runs were redone. No rule, threshold, output or verdict string changed. The probes use whole days and were
unaffected.

**129 outputs: 123 banded targets and 6 design outputs.** 15 banded keys are not
produced on this configuration: BF1_context, BF2_ratio, DC1_near, DC2_far, DC2_gap, DC3_far_ratio, DC3_near_ratio, DC4_near_minus_far, DV1_r_maths_verbal, NWc_gap_sd, P2-SC, RE1, RE2, RE4_coef, RE4_r.

**DEPENDS on the memory choice: 37 outputs; 32 of them also beyond 3.2 SE.**
- **R1 (no floor) drives almost all of it.** It is the rival furthest from CURRENT on 34 of the 37.
  - On 23 of them the three floored arms (CURRENT, R2, R3) agree within the threshold, so the dependence is
    on the floor alone: AT4_r, G1R_map, G1R_pav, G1_map, G1_pav, KPb_strong, KPb_weak_e, KPb_weak_n, KPc_l1, KPc_ratio, LA_diff, M3_pairs, M3_right_hub, N2_bottom, P10_var_ratio, P5_rich_pt, RET_1w, RET_4w, T1_pass_share, TK_trap, V8E2_r_sc_pre, V8E_r_effort_pre, V8E_r_value_pre.
- **The 14 that depend even without R1:** D1_interactivity, KPg_gap, LB_ratio, LB_ratio_k, LD_high, LF_rt, M1_asymmetry, M4_downhill, NWa_r, P2_self_concept, P8_pre_gain, P8_pre_post, RET_12w, RET_SUMMER.
  - Most of these have narrow thresholds: LB, KPg_gap and M4_downhill are one-sided bands judged on 2 SE; LF_rt has a
    small SE.
  - The design outputs RET_12w and RET_SUMMER are among them.

**Design-relevant outputs (seed means; CURRENT / R1 / R2 / R3).**
- **Retention of the gain, no practice:**
  - 1 week: .907 / .694 / .903 / .903.
  - 4 weeks: .804 / .511 / .794 / .792.
  - 12 weeks: .682 / .331 / .667 / .670.
  - All DEPEND. R1 halves 12-week retention. R2 and R3 sit .01-.02 below CURRENT, which clears the noise threshold at
    12 weeks (.0125).
- **Retention across the first summer:** .716 / .172 / .688 / .755. DEPENDS.
  - R1 keeps about a quarter of what CURRENT keeps.
  - R3 keeps more than CURRENT (+.039): the summer clock runs at 1/m = .65, and the term clock averages 1.119 a calendar
    day.
- **Summer loss P13** (band .05-.35): .165 / .241 / .209 / .137. DOES NOT DEPEND. The spread is .104 against the band
  half-width .15, and every arm stays inside the band.
- **Spaced over massed review** (SP1, 20 vs 1 day): −.016 / −.022 / −.014 / −.017. DOES NOT DEPEND. 10 vs 1 day:
  +.013 / +.009 / +.008 / −.003, also DOES NOT DEPEND (SE of a difference about .012).
  - The SP1 harness shows no spacing gain in any arm. R2's savings do not create one at SAV_K 1.
  - SP1 is a target in doubt (grain mismatch).

**What does not depend:** the other 92 outputs. These include every C4, G2, G3, G4, H1, P1, PS, M4 (other
than downhill), N1, TF/TG, Z1, Z3 and v8f row, the v8e rows other than the three pre-year correlations, P2_achievement, P4, P7, P9 and P13.

**Limits.**
- Each rival is built against the current form, not the trio (unbuilt), and at its primary constant only (c 1, SAV_K 1,
  W·ḡ 1). The band is the spread at those values, not over the constants' ranges.
- Three seeds. Under no difference, the 2-SE rule flags about 26% of band-less outputs. The DEPENDS rows within noise at
  [sealed] are AT4_r, G1R_pav, LD_high, N2_bottom and P2_self_concept.
- The retention probes run on the pure world, without harness branches.

**Full table** (seed means; threshold = max(band half-width, 2 SE of a difference)):

| output | band | CURRENT | R1 | R2 | R3 | spread | threshold | verdict |
|---|---|---|---|---|---|---|---|---|
| RET_12w | - | 0.6817 | 0.3311 | 0.6665 | 0.6695 | 0.351 | 0.0125 | DEPENDS |
| RET_1w | - | 0.9074 | 0.6943 | 0.9034 | 0.9034 | 0.213 | 0.0101 | DEPENDS |
| RET_4w | - | 0.8036 | 0.5105 | 0.7944 | 0.7917 | 0.293 | 0.0129 | DEPENDS |
| RET_SUMMER | - | 0.7161 | 0.1719 | 0.6883 | 0.7554 | 0.583 | 0.0123 | DEPENDS |
| SPACED_GAIN | - | -0.01609 | -0.02198 | -0.01412 | -0.01747 | 0.00787 | 0.0239 | DOES NOT DEPEND |
| SPACED_GAIN_10 | - | 0.01283 | 0.0086 | 0.007834 | -0.003372 | 0.0162 | 0.0247 | DOES NOT DEPEND |
| AT4_r | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS (within noise at 5%) |
| D1_interactivity | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| G1R_map | 0.05-0.21 | 0.2929 | 0.2226 | 0.3173 | 0.2787 | 0.0946 | 0.08 | DEPENDS |
| G1R_pav | -0.22--0.06 | -0.3173 | -0.2573 | -0.346 | -0.3331 | 0.0887 | 0.08 | DEPENDS (within noise at 5%) |
| G1_map | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| G1_pav | -0.22--0.06 | -0.4209 | -0.3071 | -0.4448 | -0.4262 | 0.138 | 0.08 | DEPENDS |
| KPb_strong | 0.55-0.75 | 0.4824 | 0.2986 | 0.5228 | 0.4527 | 0.224 | 0.1 | DEPENDS |
| KPb_weak_e | 0.4-0.6 | 0.3824 | 0.2213 | 0.4275 | 0.3545 | 0.206 | 0.1 | DEPENDS |
| KPb_weak_n | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| KPc_l1 | 0.7-0.85 | 0.6367 | 0.7301 | 0.6245 | 0.6508 | 0.106 | 0.075 | DEPENDS |
| KPc_ratio | 3-5 | 1.982 | 3.369 | 1.846 | 2.139 | 1.52 | 1 | DEPENDS |
| KPg_gap | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| LA_diff | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| LB_ratio | 2.0-inf | 1.848 | 3.686 | 1.725 | 1.911 | 1.96 | 0.155 | DEPENDS |
| LB_ratio_k | 1.69-inf | 1.297 | 2.01 | 1.235 | 1.309 | 0.775 | 0.0472 | DEPENDS |
| LD_high | 1e-09-inf | -0.01941 | -0.02902 | -0.1094 | -0.07492 | 0.09 | 0.0854 | DEPENDS (within noise at 5%) |
| LF_rt | -inf-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| M1_asymmetry | 5-inf | 2.409 | 1.612 | 2.885 | 1.915 | 1.27 | 0.263 | DEPENDS |
| M3_pairs | -0.3--0.03 | -0.1726 | -0.06875 | -0.2242 | -0.1381 | 0.155 | 0.135 | DEPENDS |
| M3_right_hub | -inf--1e-09 | -0.7663 | -0.8314 | -0.7583 | -0.7707 | 0.0731 | 0.022 | DEPENDS |
| M4_downhill | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| N2_bottom | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS (within noise at 5%) |
| NWa_r | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| P10_var_ratio | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| P2_self_concept | -0.05-0.25 | -0.1202 | -0.2278 | -0.143 | -0.2849 | 0.165 | 0.15 | DEPENDS (within noise at 5%) |
| P5_rich_pt | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| P8_pre_gain | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| P8_pre_post | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| T1_pass_share | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| TK_trap | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DEPENDS |
| V8E2_r_sc_pre | 0.27-0.44 | 0.6955 | 0.6189 | 0.705 | 0.6767 | 0.0861 | 0.085 | DEPENDS |
| V8E_r_effort_pre | 0.25-0.35 | 0.5337 | 0.4334 | 0.5437 | 0.5597 | 0.126 | 0.05 | DEPENDS |
| V8E_r_value_pre | 0.12-0.3 | 0.711 | 0.6104 | 0.7259 | 0.7056 | 0.115 | 0.09 | DEPENDS |
| AT1_d | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| AT2_r | -inf-0.35 | 0.3708 | 0.3686 | 0.3788 | 0.3639 | 0.0149 | 0.0737 | DOES NOT DEPEND |
| AT3_beta | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| AT3_quit | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| AT5_d | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| B1_test | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| C4S_bottom | 0.15-0.41 | 0.3734 | 0.4142 | 0.3681 | 0.3632 | 0.051 | 0.13 | DOES NOT DEPEND |
| C4S_gap | 0.15-inf | 0.2152 | 0.1988 | 0.2158 | 0.2258 | 0.0271 | 0.0772 | DOES NOT DEPEND |
| C4S_top | 0.45-0.77 | 0.5886 | 0.613 | 0.5839 | 0.589 | 0.0291 | 0.16 | DOES NOT DEPEND |
| C4_bottom | 0.2-0.4 | 0.1171 | 0.1375 | 0.1151 | 0.1175 | 0.0224 | 0.1 | DOES NOT DEPEND |
| C4_gap | 0.15-inf | 0.02929 | 0.01711 | 0.02203 | 0.02954 | 0.0124 | 0.0126 | DOES NOT DEPEND |
| C4_top | 0.5-0.75 | 0.1464 | 0.1547 | 0.1372 | 0.147 | 0.0175 | 0.125 | DOES NOT DEPEND |
| D1_trap | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| G1R_pap | 0.02-0.18 | 0.02483 | 0.02445 | 0.03073 | 0.007115 | 0.0236 | 0.08 | DOES NOT DEPEND |
| G1_pap | 0.02-0.18 | 0.04238 | 0.03716 | 0.04479 | 0.02275 | 0.022 | 0.08 | DOES NOT DEPEND |
| G2_heavy | 0.05-0.2 | 0.172 | 0.1847 | 0.1707 | 0.172 | 0.014 | 0.075 | DOES NOT DEPEND |
| G2_partial | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| G2_share | 0.01-0.06 | 0.05891 | 0.06139 | 0.0594 | 0.0578 | 0.00359 | 0.025 | DOES NOT DEPEND |
| G3_pap | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| G3_value | -0.35--0.12 | -0.3105 | -0.2959 | -0.3447 | -0.307 | 0.0488 | 0.115 | DOES NOT DEPEND |
| G4_map | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| G4_skip | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| G4_wa | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| H1_bottom | 0.05-0.2 | 0.2007 | 0.2223 | 0.1971 | 0.1975 | 0.0252 | 0.075 | DOES NOT DEPEND |
| H1_bottom_1101b | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| H1_top | 0.18-0.4 | 0.2914 | 0.306 | 0.2757 | 0.3013 | 0.0302 | 0.11 | DOES NOT DEPEND |
| H1_top_1101b | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| IL1_d1 | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| KPa_diff | 0.2-0.45 | -0.09227 | -0.1247 | -0.08044 | -0.101 | 0.0442 | 0.125 | DOES NOT DEPEND |
| KPa_intuitive | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| KPbT_strong | 0.55-0.75 | 0.5973 | 0.536 | 0.621 | 0.5843 | 0.085 | 0.1 | DOES NOT DEPEND |
| KPbT_weak_e | 0.4-0.6 | 0.5299 | 0.4717 | 0.5475 | 0.5172 | 0.0757 | 0.1 | DOES NOT DEPEND |
| KPbT_weak_n | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| KPb_before | 0.6-0.8 | 0.7524 | 0.7501 | 0.7499 | 0.7499 | 0.00248 | 0.1 | DOES NOT DEPEND |
| LA_r | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| LC_rho | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| LD_low | -0.1-0.1 | -0.08213 | -0.05796 | -0.1153 | -0.09638 | 0.0574 | 0.1 | DOES NOT DEPEND |
| LE_d | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| M1_neither_gain | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| M1_switch_rw | 0.02-0.12 | 0.07358 | 0.07634 | 0.06595 | 0.08382 | 0.0179 | 0.05 | DOES NOT DEPEND |
| M2_ratio | 0.6-1.6 | 0.6012 | 0.7646 | 0.5478 | 0.6329 | 0.217 | 0.5 | DOES NOT DEPEND |
| M3_wrong_hub | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| M4_density | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| M4_isolates | 0.02-0.1 | 0.03467 | 0.03467 | 0.03467 | 0.03467 | 0 | 0.04 | DOES NOT DEPEND |
| M4_reciprocity | 0.3-0.6 | 0.9488 | 0.9786 | 0.9335 | 0.961 | 0.0451 | 0.15 | DOES NOT DEPEND |
| N1_high | 0.6-inf | 0.9971 | 0.999 | 0.9971 | 0.998 | 0.00196 | 0.0046 | DOES NOT DEPEND |
| N1_low | -inf-0.2 | 0.01167 | 0.01167 | 0.0125 | 0.01083 | 0.00167 | 0.00791 | DOES NOT DEPEND |
| N2_overall | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| NWi_wicked | 1.0-3.0 | 1.888 | 2.518 | 2.05 | 2.085 | 0.63 | 1 | DOES NOT DEPEND |
| P10_spurt | [sealed]-inf | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P13_summer_loss | 0.05-0.35 | 0.165 | 0.2405 | 0.2085 | 0.1368 | 0.104 | 0.15 | DOES NOT DEPEND |
| P1_gain | 0.02-0.1 | 0.03918 | 0.03279 | 0.03782 | 0.04055 | 0.00775 | 0.04 | DOES NOT DEPEND |
| P1_gain_1101b | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P1_share | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P1_share_1101b | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P2_achievement | 0.55-0.8 | 0.8229 | 0.7932 | 0.8104 | 0.748 | 0.0749 | 0.125 | DOES NOT DEPEND |
| P3_d10 | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P4_expert | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P4_novice | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P5_item_repeat | 0.02-0.12 | 0.06496 | 0.06792 | 0.06577 | 0.06574 | 0.00297 | 0.05 | DOES NOT DEPEND |
| P6_support | 0.2-1.2 | 0.4873 | 0.5996 | 0.4463 | 0.5791 | 0.153 | 0.5 | DOES NOT DEPEND |
| P7_item_ratio | -inf-0.2 | 0.2734 | 0.2673 | 0.2629 | 0.2815 | 0.0187 | 0.0712 | DOES NOT DEPEND |
| P7_level_ratio | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| P9_testing | 0.2-0.9 | 0.2066 | 0.2378 | 0.2238 | 0.2194 | 0.0312 | 0.35 | DOES NOT DEPEND |
| PH_intrusive | -inf--1e-09 | 0.05984 | 0.03594 | 0.04864 | 0.03137 | 0.0285 | 0.067 | DOES NOT DEPEND |
| PH_supportive | 1e-09-inf | 0.04235 | 0.07732 | 0.06416 | 0.06154 | 0.035 | 0.0628 | DOES NOT DEPEND |
| PS1_spin | 0.005-0.12 | 0.1837 | 0.206 | 0.1802 | 0.1748 | 0.0312 | 0.0575 | DOES NOT DEPEND |
| PS2_quit | 0.04-0.2 | 0.2328 | 0.2442 | 0.228 | 0.239 | 0.0162 | 0.08 | DOES NOT DEPEND |
| PS2_share | 0.3-0.6 | 0.2909 | 0.3141 | 0.2846 | 0.2949 | 0.0295 | 0.15 | DOES NOT DEPEND |
| RF1_d | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| S1_harvesters | 0.01-0.06 | 0.02867 | 0.03067 | 0.02933 | 0.02733 | 0.00333 | 0.025 | DOES NOT DEPEND |
| SL1_err | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| T1_dip_share | 0.6-0.9 | 0.3421 | 0.3365 | 0.3354 | 0.3479 | 0.0124 | 0.15 | DOES NOT DEPEND |
| TF_ratio | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| TG_ratio | 1.8-inf | 2.505 | 2.349 | 2.366 | 2.309 | 0.196 | 0.259 | DOES NOT DEPEND |
| TG_routine | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| V8E4_PF2_value_direct | -0.1-0.06 | 0.06274 | 0.08208 | 0.05058 | 0.05402 | 0.0315 | 0.08 | DOES NOT DEPEND |
| V8E5_effort_on_value_given_sc | 0.25-0.45 | 0.2384 | 0.2262 | 0.2273 | 0.2204 | 0.0181 | 0.1 | DOES NOT DEPEND |
| V8E6_VS6_within_ar | 0.17-0.76 | 2.265 | 2.123 | 2.312 | 2.264 | 0.189 | 0.295 | DOES NOT DEPEND |
| V8E_C2_class_support | 0.16-0.76 | -0.098 | -0.09303 | -0.06641 | -0.127 | 0.0606 | 0.3 | DOES NOT DEPEND |
| V8E_ach_to_value | 0.09-0.14 | 0.1162 | 0.117 | 0.1047 | 0.04744 | 0.0695 | 0.0911 | DOES NOT DEPEND |
| V8E_r_P_value_within_a70 | 0.18-0.29 | 0.2406 | 0.1989 | 0.2379 | 0.208 | 0.0417 | 0.138 | DOES NOT DEPEND |
| V8E_r_value_beta | 0.59-0.85 | 0.9461 | 0.9334 | 0.9475 | 0.9429 | 0.014 | 0.13 | DOES NOT DEPEND |
| V8E_stab_value | 0.43-0.8 | 0.9164 | 0.8889 | 0.9175 | 0.9101 | 0.0286 | 0.185 | DOES NOT DEPEND |
| V8F_EY4_within_r | 0.33-0.77 | 0.6667 | 0.6451 | 0.6876 | 0.6813 | 0.0425 | 0.22 | DOES NOT DEPEND |
| V8F_TE1_r_effort_score | 0.05-0.3 | 0.7578 | 0.6481 | 0.7598 | 0.7374 | 0.112 | 0.125 | DOES NOT DEPEND |
| V8F_TE3_effort_given_sc | 0.015-0.21 | 0.5203 | 0.4496 | 0.5232 | 0.5163 | 0.0736 | 0.0975 | DOES NOT DEPEND |
| Z1_answer_test | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |
| Z1_hint_test | -0.03-0.03 | -0.002515 | 0.008817 | -0.02686 | 0.02623 | 0.0531 | 0.0685 | DOES NOT DEPEND |
| Z3_increase | [sealed]-[sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | DOES NOT DEPEND |

## 3. Prune check (PROCESS 27; rule written 4 Nov 2026 before anything below was computed)

Uses only the runs of section 2; nothing new is run.

**The rule.**
- **Scope.** The 37 DEPENDS outputs of section 2 that are scored targets with a band (one-sided bands included). Design
  outputs have no band and are out of scope.
- **Pass.** An arm passes a target when its mean over seeds 0-2 lies inside the band, edges included.
- **SE.** Distance to the band is counted in seed-SEs: s/√3, the standard error of one arm's 3-seed mean, with s the
  pooled within-arm SD of section 2.
- **A failure that counts.** For a rival X, a target counts against X when all of the following hold:
  - CURRENT passes it;
  - X's mean lies outside the band, by more than 2.8 seed-SEs from the nearest edge;
  - the target's role in `targets.yaml` (`target_registry`) is **held-out**.
- **Supporting only.** The same failure on a **tuned** target is supporting evidence and never counts, because the
  current form was fitted to those rows. A **diagnostic** row is reported and never counts.
- **Verdict.** X is **PRUNED** if at least 2 held-out targets count against it; otherwise **KEPT**. The rule is applied to
  R1, R2 and R3 alike.
- **If an arm is pruned:**
  - log it with `roles.py --add` (decided_by agent, prompted_by audit);
  - remove it from the band in `mechanisms.yaml`;
  - re-judge "depends" on the surviving arms with section 1's rule, from the same runs;
  - name every target still flagged.

### 3a. Result (from the section 2 runs; `traces/memory_ensemble.json` key `prune`)

**No rival is pruned. R1, R2 and R3 are all KEPT.** Nothing goes to `roles.py`, and the band stays at four arms.

- **Scope.** 33 of the 37 DEPENDS outputs are banded targets. By role they are 11 held-out, 6 tuned and 16 diagnostic.
- **CURRENT passes 9 of the 33.** On the 5 held-out targets among them, no rival is outside the band:
  - AT4_r, KPg_gap, LF_rt and TK_trap: every rival inside.
  - N2_bottom: R1 −[sealed] against the edge −[sealed], which is [sealed] seed-SE out.
- **The only counted-style failure is on a diagnostic row.** KPb_weak_n: R1 [sealed] against the top edge [sealed], [sealed] seed-SEs
  out, so it is reported and does not count.
- **Every rival has 0 held-out failures and 0 tuned supporting failures.**
- **Report-only: the reverse direction.** R1 is inside the band on 5 targets where CURRENT is outside: P8_pre_post
  (held-out), KPc_l1, KPc_ratio, LB_ratio and LB_ratio_k (diagnostic). P8_pre_gain is about [sealed] SE out under R1
  against [sealed] under CURRENT. R3 is inside on P8_pre_post. This cannot prune CURRENT under this rule. It does mean that
  where R1 moves a target, it moves it toward the band about as often as away.

**Targets still flagged as memory-dependent** (unchanged from section 2, all four arms kept):
- held-out: AT4_r, D1_interactivity, KPg_gap, LA_diff, LF_rt, N2_bottom, NWa_r, P10_var_ratio, P8_pre_gain, P8_pre_post,
  TK_trap;
- tuned: G1R_map, G1R_pav, P2_self_concept, V8E2_r_sc_pre, V8E_r_effort_pre, V8E_r_value_pre;
- diagnostic: G1_map, G1_pav, KPb_strong, KPb_weak_e, KPb_weak_n, KPc_l1, KPc_ratio, LB_ratio, LB_ratio_k, LD_high,
  M1_asymmetry, M3_pairs, M3_right_hub, M4_downhill, P5_rich_pt, T1_pass_share;
- design outputs: RET_1w, RET_4w, RET_12w, RET_SUMMER.
