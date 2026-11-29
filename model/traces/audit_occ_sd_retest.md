# Fresh-eyes audit, levels 1-4: item occ-sd-retest (fix-queue row 239)

21 Nov 2026 (UTC; 20 Nov America/Denver). PROCESS 28 / audit by an agent with no part in rows 238-239, the
source review or. Audited from the code and the committed records, not from the reports' descriptions.
Nothing was edited but this file. The only compute was reading the committed records of
`diag/out/row239/records/` (and rows 219 and 238's kept records) and recomputing paired statistics from them: no
simulation was run.

Work audited: `diag/row239_occ_sd.py` (pre-registration, Amendment 1, Amendment 2),
`diag/out/row239/` (records, report.json, runs.log; committed in an earlier commit), a file not in this repository "Row 239", the row 239
line of `a working note not in this repository`, `reviews/2026-11-05-occ-sd-source.md` and (ledger commit
).

## Rules, written before reading the work

- **L1 Target.** PASS if the band's centre and edges follow from the cited sources' own numbers, the statistic is the
  contrast the sources measure (same-day against a later parallel form), and the occasion-share to OCC_SD arithmetic
  reproduces 0.32 (0.22-0.37). FAIL if the band or statistic is invented, or the statistic's definition differs from
  the source design in a way that changes its expected value.
- **L2 Harness.** PASS if the two sittings the statistic compares draw occasion effects the way the source design
  implies (same-day forms share an occasion, different-day sittings do not), the SE is paired on the unit that varies
  (the seed), and the 33-target readout is the one the release is scored on. FAIL if observations treated as
  independent occasions share a draw, or the statistic cannot respond to OCC_SD as claimed.
- **L3 Arithmetic.** PASS if the headline, its paired SE, the pushed-out list and every printed comparison recompute
  from the committed records within rounding, with the right sign.
- **L4 Code.** PASS if OCC_SD is set where world.py reads it before it is read; the base is Vbc + G9_R102 1 as 
  says; OCC_SD 0 = base by digest and the plant reproduction were really checked; each amendment was committed before
  the records it covers; and Amendment 2's replacement checks still test what the floor was meant to test.

## Level 1: target

Checked:
- `targets.yaml` has **no OCC_retest_drop entry** (and `target_registry.py` none). The band [.03, .08] lives in
  `score_flight1.OCC_CHECK_BAND` (l. 66), in the diag script's `BAND`, and in `constants.yaml`'s OCC_SD entry
  (`quantity_measured`, `match.reason`). It is not one of the 33 C2 targets; keeps it report-only.
- The review's arithmetic, recomputed: Al-araida & Alshraifin f = .040 / (.495 + .040) = .0748; MAP (R_eq taken as
  the winter/spring mean) gr 3 (.955 - .89)/.955 = .068, gr 4 .0625, gr 5 .047, gr 6 .057; TR 1312 total-score
  .034/.416 = .082, .000, .032/.410 = .078. All match the review.
- Mapping OCC_SD = 1.28 sqrt(f / (1 - f)): f .06 -> 0.3226; f .03 -> 0.2251; f .08 -> 0.3775. 0.32 and 0.22 are
  right. **The upper edge is 0.38, not 0.37**: the review's own table prints 0.38 for f .08, and its text and the
  registered point P37 use 0.37. P37 therefore sits just inside the source edge rather than on it; nothing turns on it.
- Statistic against source design. With person (P), person x occasion (po) and form/item error (e) variance and no
  true change, r_same = (P + po)/(P + po + e), r_week = P/(P + po + e), so (r_same - r_week)/r_same = po/(P + po) = f,
  independent of test length. That is exactly the G-study share the sources report, and on the observed-score scale
  the sources used, so the review's choice of the score-scale check over the logit table (its caveat 2) is right.
  The design matches TR 1312 (two forms in succession, the same pair one week later); Al-araida's is two weeks with
  the same tasks, whose p x t x o part the simulator carries as per-item noise, not as OCC_SD (the review says so).
- Both the sources' one- or two-week p x o and the harness's one-week drop include any true differential change over
  the interval, so they are like for like. In the simulator that part is slightly negative: at OCC_SD 0 the drop reads
  -.005 (r_week .857 > r_same .853), so the in-band reading at 0.32 includes a small offset the other way.

Notes:
- N1.1 The band is a spread of point estimates (zeros and near-zeros from short TR 1312 forms at the bottom, .075-.082
  at the top), not an interval on f; no child source prints one. The review grades it soft for that reason and 
  keeps the key report-only pending a second blind grade. Correctly handled; it is a fit band, not an acceptance test.
- N1.2 The review cites MAP grade 5 (.047) as part of the lower edge. MAP is an upper bound on f, so it shows values
  under .05 are possible, not where the lower edge is. The .03 edge rests on the TR 1312 near-zero estimates.
- N1.3 The 0.37 / 0.38 rounding above.
- N1.4 The brief points at a targets.yaml entry that does not exist. If OCC_retest_drop is to be scored beyond
  report-only, it needs a registry entry with its harness and mismatches like every other target.

**Verdict L1: PASS WITH NOTES.** The band is what the sources support (soft), and the statistic is defined as the
sources measure it.

## Level 2: harness

Checked, from `patterns.occ_retest` (l. 225-236), `world.test_score` (l. 3342-3343), `world.calendar` (l. 979-980),
`world.school_day` (l. 2584-2706) and the main loop (`patterns.py` l. 2203-2345):
- **Do the compared sittings share an occasion draw?** z is drawn from `default_rng([seed, 9971, calendar(w.day), d])`.
  f1 and f2 are given on the branch with no day step between them: same calendar day, **same z**. That is intended and
  is the source design (two forms in one sitting share the occasion). f3 follows five `school_day` calls, each of which
  does `w.day += 1` (l. 2706), so calendar(day + 5) = calendar(day) + 7 (one calendar week): a **different z**. The
  week correlations r(f1, f3) and r(f2, f3) therefore compare different occasions, as the source does. The pairing is
  right.
- z comes from its own stream, independent of the branch's `b.rng`/`obs_rng` and of the main run's draws, and is
  symmetric, so the mirror's centre-0 claim (FL4) holds: -0.32 z and +0.32 z have the same joint law with everything
  else.
- On the same calendar day the harness's f1/f2 also share z with the main run's P8 pre-test (`pre_maths`) and ST3's X2
  (both at the start of year 2, l. 2297-2303). Nothing compares the harness forms with those, so this is harmless here.
- SE: per-seed statistics over 1,500 learners, paired by seed across the four spent seeds (`h1_memory._paired`,
  `clone_lab.side_effects`): the seed is the unit that varies. Right.
- The 33-target readout is `clone_lab.readout_targets` (emulator_v2.narrow + explore_selfconcept with R5 and the 1101/
  1101B/1104 harnesses), the readout rows 219, 241 and 242 used; bands from the frozen tree's `emulator/fit-config.json`
  (unchanged between and HEAD).

Findings:
- **OPEN-1 (harness, outside the headline).** Adopting OCC_SD exposes a same-day pairing that the source design does
  not imply. P13's summer sittings (`patterns.py` l. 2262-2266; the same in `emulator_v2.py` l. 317-319) give `before`
  at day SUMMER_AT, then `decay_to(w, calendar(day))` without advancing `w.day`, then `after`: both sittings draw the
  **same z**. The sources (A&M, Workman et al., Cooper et al.) compare a spring and a fall sitting months apart, which
  are different occasions. What it changes: P13_summer_loss's mean difference is unaffected in expectation (z enters
  both sittings and cancels apart from the nonlinearity), and SD(before) carries occasion variance as the sources' SDs
  do, so no banded target's verdict depends on it. But `after - before` loses the occasion variance it would have, so
  the report-only `SU5_obs_r` (and its guard `SU5_obs_more_negative`) understate the regression-to-the-mean artefact
  occasion error would add, and any later statistic on observed summer change would inherit it. `targets.yaml`'s P13
  harness text (l. 23419: "OCC_SD = 0") becomes stale at the same moment. Does not bear on basis; it needs a
  queue row (step the calendar for the after-sitting's z, or give it its own key) before OCC_SD ships in the default
  settings, and the P13 text updated with it.
- N2.1 V8E_r_value_pre is one of the 33 but has no band in this readout (its band [.168, .271] is read on
  `V8E_r_value_pre_gc4`, which the targets readout does not compute; `fit_config_bands` says so). So "no target pushed
  out" is over 32 banded targets, and the README and the script say so; wording ("no banded target") is
  accurate, the brief's "none of the 33" is not. Its raw key moves -.0065 (SE .0030) at 0.32, and row 219 read its
  _gc4 key at .291 on Vbc + G9_R102 (its tree, before ELIM_NO_CORRECT; above the band), so OCC_SD moves it toward its band, not out. Not checked
  directly here; worth one line in the README.
- N2.2 Occasion draws are independent across domains on the same day. The source review addresses maths only; whether a
  day's occasion is shared across maths and verbal (DV1_r_maths_verbal) is untested either way. Not a defect of this row.

**Verdict L2: PASS WITH NOTES** for the OCC_retest_drop harness and the target readout; OPEN-1 is a separate harness
defect in P13's summer sittings that the adoption makes live.

## Level 3: arithmetic

Recomputed from `diag/out/row239/records/` (paired by seed, SE = SD of the four differences / 2):

| key | REL | after | change | paired SE | report |
|---|---|---|---|---|---|
| OCC_retest_drop, 0.22 | -.00522 | .02599 | +.03121 | .00317 | match |
| OCC_retest_drop, 0.32 | -.00522 | .05698 | +.06219 | .00410 | match |
| OCC_retest_drop, 0.37 | -.00522 | .07827 | +.08349 | .00513 | match |
| OCC_retest_drop, -0.32 | -.00522 | .05811 | +.06333 | .00281 | match |
| mirror (M32 - P32) | .05698 | .05811 | +.00113 | .00479 | match (FL4) |
| ST3_r1b, 0.32 | .79472 | .74048 | -.05425 | .00260 | see OPEN-2 |

Per seed at 0.32: .0648, .0525, .0574, .0532 (all inside [.03, .08]); at REL -.0068, -.0124, .0055, -.0072.
Pushed-out rule (REL inside, point outside, |change| >= 3 paired SE, change = point - REL): no banded target qualifies
at any point; no "out but not clear" and no "away" either. Clear moves at 3 SE: 0.32 G1R_map .2256 -> .2173 (toward;
already above its band [.05, .21]); 0.37 G1R_map, P13_summer_loss -.0044, RE2 +.0182; -0.32 seven keys (G1R_pav, H1_top,
RE1, RE2, RE4_coef, V8E2_r_sc_pre, V8E_r_effort_pre), all inside or toward. Same as report.json, with the signs right.
FL4's 4-of-32 limit: P(|t_3| >= 3) = .0577 and P(Bin(33, .0577) >= 5) = .039 as stated.

Findings:
- **OPEN-2 (printed numbers, double rounding).** Two printed values were rounded from an already rounded number:
  ST3_r1b at 0.32 is .74048, printed **.741** (should be **.740**) in the README, the work queue line and text
  ("ST3_r1b .795 -> .741"); and the 0.37 change is +.08349, printed **+.084** (should be **+.083**) in the README table.
  CLAUDE.md names this error. Neither touches a verdict or basis (the margin to ST3_r1b's floor .71 is .030, not
  .031). Correct in place.
- N3.1 Power. With four seeds the 3-SE rule detects only large moves. The mirror shows it: against REL, M32 has seven
  clear moves and P32 one, though both are the same effect in distribution; P32's and M32's changes agree in sign on
  every one of them (e.g. V8E_r_effort_pre -.0045 against -.0122, V8E2_r_sc_pre -.0116 against -.0179). So "no target
  pushed out" means none crossed an edge clearly, not that the correlational targets are unmoved: they fall about .005-
  .018, as an occasion error should make them. The nearest edges at 0.32: V8E_ach_to_value .1056 against .09
  (seed SD .021), P2_self_concept .2361 against .25 (unmoved), V8E4_PF2_value_direct .0362 against .06 (+.0082, SE
  .0058). By one-SD margin these already sat near their edges at REL; OCC_SD barely changes that.

**Verdict L3: PASS WITH NOTES.** The headline (-.005 -> +.057, SE .004, inside [.03, .08]) and the pushed-out list
reproduce exactly; OPEN-2 is two misprinted side numbers.

## Level 4: code

Checked:
- **Where OCC_SD is set.** Both readouts pass the spec's `set` through `OVERRIDE` (`main_reads_103_104.main_readout`
  l. 147; `clone_lab.readout_targets` l. 276), which world.py applies at import, and both assert after import that
  `W.OCC_SD` took the value. `test_score` reads the module global at call time (l. 3342), so it is in force for every
  sitting of the run, the harness branch included. Right place, right time.
- **Base.** Every REL record's spec is {G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1}, the REL rows 241 and 242
  used, on the frozen tree (no edits; lab.json), where world.py has ELIM_NO_CORRECT 1 and
  G9_R102_AR/AS at row 209's point. That is Vbc + G9_R102 1 as define the release base.
- **FL0.** REL0 seed 0 equals REL seed 0 by digest and by stats on both readouts (rechecked). It is close to tautological
  (REL0 sets OCC_SD to its default 0.0), but it does show that the set path adds nothing and that 0 draws nothing.
- **FL1-FL3.** Rechecked from the records: RELE0's MAIN harness stats equal row 238's TVbcR seed 0; RELE0's TGT digest
  equals row 219's TVbcR seed 0; TVbcOE0's harness stats equal row 238's TVbcO on all four seeds (their whole digests
  and rest digests differ, as Amendment 2 says); the plant change +.054128 (SE .002236) reproduces exactly.
- **Order.** Pre-registration 01:32:55 UTC; lab frozen 01:34:07; the successful launch began about 01:34:40 (the first
  record, 302.7 s, finished 01:39:43); Amendment 1 01:35:13; last record 02:20:07; Amendment 2 02:21:05; records,
  report and README 02:22:59; 02:29:59. Amendment 1 is committed before any record existed, though about 30 s
  after the relaunch it documents; it is operational and changes nothing read. Amendment 2 is committed after every
  record and before the records, report or reads were committed.
- **Amendment 2's cause.** (C4t/C4m on `miserr & ~miserr_elim`) and (hooks, off by
  default) are both absent from row 238's tree and present in an earlier commit; changes only patterns.py
  readout statistics and a file not in this repository code. Between the two trees world.py also gained default-off switches,
  the `miserr_elim` log field and ELIM_NO_CORRECT, which RELE0/TVbcOE0 set to 0; the exact TGT tie and the bit-identical
  harness statistics are consistent with those being draw-neutral. Whether the rest-digest difference is due only to the
  C4 keys cannot be checked from the records (only `rest_digest` is kept); it is bounded by what this row reads, which
  is the harness statistics alone.
- **Do the replacement checks still test what the floor was for?** FL2's purpose was the tree's identity on what this
  row reads, and FL3's that the instrument sees a planted occasion effect. The harness statistics are the only MAIN
  statistics any read uses, and the world-wide tie is kept by the TGT digest, so FL2 still tests identity where it
  matters; FL3 still reproduces the plant bit for bit with its +3-SE sign. Yes.

Notes:
- N4.1 Amendment 2 was written after the failed report had printed P32's OCC value (.057, in band), which it discloses,
  and it relaxed a gate. I judge the relaxation justified on the code (above), but the claim that it was written "after
  the first report and before any point was read" cannot be checked from git: the first full report could only run
  after the last record (02:20:07), 58 s before Amendment 2's commit, and the README section and records followed 1 min
  54 s later. Nothing indicates misordering; the window is noted for the record.
- N4.2 The plant runs on Vbc with ELIM_NO_CORRECT 0 (row 238's base), not on REL. The detection floor is therefore shown
  on a neighbouring base; on REL itself the 0.32 move (+.062, 15 SE) makes detection moot.
- N4.3 Dates: the script and README label the row "21 Nov" (UTC); PROCESS 17 records America/Denver dates, which make it
  20 Nov, as is dated.

**Verdict L4: PASS WITH NOTES.**

## Closing

| level | verdict | open |
|---|---|---|
| 1 target | PASS WITH NOTES | none |
| 2 harness | PASS WITH NOTES | OPEN-1: P13's summer before/after sittings share one occasion draw (same `w.day`) |
| 3 arithmetic | PASS WITH NOTES | OPEN-2: ST3_r1b .741 should be .740; P37 change +.084 should be +.083 |
| 4 code | PASS WITH NOTES | none |

basis holds: at OCC_SD 0.32 on Vbc + G9_R102 1, OCC_retest_drop moves -.005 -> +.057 (SE .004), inside the
source's soft band, computed by a harness whose same-day and one-week sittings share and do not share the occasion
draw exactly as the source design does, and no banded target is pushed out. Neither OPEN finding changes that. OPEN-1
should be queued before OCC_SD ships in the default settings (it affects report-only SU5_obs_r and P13's harness text,
not a banded verdict); OPEN-2 is an in-place correction of the README, the work queue line and printed ST3_r1b.
