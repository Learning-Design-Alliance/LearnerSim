# Review of "Target corrections from the structural checks" ([PREREGISTRATION.md](../PREREGISTRATION.md), last section, DRAFT)

**What I read:**
- the draft section ([PREREGISTRATION.md](../PREREGISTRATION.md):1883–1919);
- the registered targets it corrects: P8 (:22), T1 (:82), M4 (:125), KP-a (:241), "Correction to P8" (:307–317), the v7q T1 (:914–947);
- PROCESS.md: "Corrections to targets", §5 Pre-checks, §10, the Log;
- `reviews/structural/*.md`; K16 in full; I3 §9.1 (lines 292–302);
- code: `targets.py`, `patterns.py` (BANDS, `inside`, `t1_transitions`, `m4_help_network`, `trap_items`, `kp_end`, the verdict dicts at :1302, :1411, :1432, :1472), `world.py` (friend graph :735–750, peer help :1135–1170, RT constants :409, :1240, `apply_overrides`), `consolidate.latest`, `checks.Targets`, `status.py` (head), `open_tasks.GEN_B`;
- `out/HISTORY.md`, and a working note not in this repository "In flight" and "Next" item 2.

**Not read:** any of the programme's private research folders, `a separate study`, other `out/` files, README, git history.

**Calculations:** working copy `specreview/calc/m4_null.py`, `m4_topk.py` (a stylised friend-graph null for M4; nothing in the repository was run or written).

---

## Blocking

### B1. KP-a (item 2): the new band .00–.20 is passed by the null and by nearly every run, and the strand does not support it for this statistic

- **The null passes.** A model with no framing effect gives KPa_diff ≈ 0, inside [.00, .20] on about half of seeds. PROCESS 5.1: a test counts only if the null fails it. A band whose lower edge is zero cannot test "everyday framing costs accuracy".
- **The correction flips the verdict wholesale, undisclosed.** Under .20–.45: 0/360 history runs in band. Under .00–.20: base +.039 passes, and the observed range −.009 to +.102 (`out/HISTORY.md`, KPa_diff row) puts essentially all 360 runs in band. The draft does not say this.
- **The source cannot place the gap away from zero.** K16 §2.1 has five contrasts (+36, +11, +14, −7, −2). Mean 10.4, SD 16.8, SE 7.5, t-based 95% interval −10 to +31 points (computed here). They are not independent either: the same 28 students sat four of the five, and two are the same concept. The authors warn the results "may not be statistically significant" (K16:79). The figures come from slides and secondary accounts; the published paper was not read (K16:169).
- **Stewart et al. 2007 is cited with a sign it does not have.** The draft says "a context-only change gives +3 on average", as if it were school minus everyday. K16 read the abstract only and says "which way each transformed context leaned (more or less everyday) was not read" (K16:101, :173). It is a size bound for any context change, not an estimate of this contrast.
- **The band was proposed for a different statistic.** K16 proposed .00–.20 for a new, level-matched statistic (K16:121). The draft keeps the old statistic ("Statistic unchanged"). The structural note (KPa_diff.md §3.1) shows the model's gap is capped by its trap accuracy (school ≈ .30 against the source's 50–90%). At matched level the model gives .12–.18 and leaves a .04–.08 shortfall that "looks like a missing mechanism". QUEUE "Next" 2 said "register a level-matched statistic". The draft does neither. It lowers the band until the level mismatch no longer shows.

**Fix.** Retire .20–.45, and move `KPa_diff` to "target in doubt": the source supports no band that excludes zero. Keep `KPa_intuitive` (≥ [sealed]; one item, [sealed], derived). Say whether KP-a then counts on `KPa_intuitive` alone or not at all. If a framing target is wanted, register the level-matched statistic from KPa_diff.md §3.1 as a new pattern, with a source-derived band whose lower edge is above the null's between-seed spread. Otherwise it is not a test.

## Major

### M1. M4 (item 4): reciprocity under the count-calibrated rule is nearly set by the friend graph and the calibration, not by who helps whom

- **Calibrating q on seed 0 is legitimate as a procedure.** The count, 2.47, is a source figure. Seed 0 is the calibration seed. Reciprocity would be tested on seeds 1–4, which the draft should say.
- **It is not independent.** Help can only go to friends (`world.py:1139–1147`). The friend graph is symmetric by construction (`tie |= tie.T`, :746), with about 3.6 friends who receive any help per learner. Fixing the number named per asker against a small symmetric candidate set fixes the chance that an arc is returned.
- **Stylised null** (`m4_topk.py`): world.py's friend-graph rule, 25 per class, 40 classes, no level-similarity in friend choice, help events spread over friends with weight exp(HELP_SEL × level).
  - Top-1/2/3 reciprocity is .26/.47/.67 at HELP_SEL = 0, .24/.48/.64 at 4 and .26/.48/.63 at 12.
  - The structural note's real-model figures are .291/.480/.660 (M4_reciprocity.md:95).
  - So the null with no ability-directed choice reproduces the model's numbers, and HELP_SEL does not move them.
- **Under the draft's q-rule** (`m4_null.py`), q calibrated to a mean of 2.47 named gives reciprocity .64–.67 at every HELP_SEL. The outcome is decided by N_FRIENDS and the calibration, not by help dynamics. The level is stylised; the insensitivity is the point.
- **Density is implied outright.** Density per class = mean named / (n − 1) = 2.47/24 ≈ .10, inside .03–.29 by calibration. The draft does not say how density and isolates are computed under the new harness.
- **The rule's spread does not match the source.** The stylised q-rule gives an outdegree SD ≈ 1.0–1.25 and 2–6% naming nobody, against the source's 2.73 and 18.5–21.9%. In the source pupils can name any of about 21 classmates; in the model, only about 4 mutual friends. This candidate-set difference is the design mismatch that matters, and the draft does not mention it.
- **The band .30–.60 is kept although K16 supports .40–.50** (K16:70, :160). Not adjusting an already-registered band is defensible, but the draft should say so, and why.

**Fix (all before the harness change is applied):**
- (a) On seed 0, compute M4 reciprocity under the frozen q both at base and at a null: HELP_SEL = 0, and also count-matched random nominations on the actual friend graph.
- (b) If base minus null is within 2 between-seed SDs, M4 reciprocity is a reported check, not a counted test.
- (c) State that density (and isolates, if computed on nominations) follows from the calibration and is not counted.
- (d) Freeze q: one value, fixed for all later runs and history rounds, stated with N and model version.
- (e) Report outdegree SD, the zero share and the maximum against 2.73 / ~20% / 14, as a design-match check of the rule.
- (f) List as a known bias the candidate set (friends only against the whole class), and K16's population and help-type mismatch (Dutch 12–14-year-olds, general help; K16:72).
- (g) State that reciprocity is tested on seeds 1–4 only.
- (h) Define the M4 verdict now that downhill is out (`patterns.py:1432` is a conjunction of all four).

### M2. T1 (item 5): the speed-inclusive pass share is built in, and "reported as a check" is not yet a mechanism; the dip half must use the same score

- **Built in.**
  - RT_CHUNK = 3 s against t_alg = 4 + 3 × elements (≥ 10 s for a two-element composite) (`world.py:409`, :1240). The route is used in [sealed] of window attempts (T1_pass_share.md:99), and accuracy moves only [sealed].
  - Expected throughput therefore rises about 2.4× (10 / (.83·3 + .17·10)), and a pass is near certain wherever discovery is logged. The note's .95 confirms it.
  - The non-trivial content, that the route is adopted within 20 attempts, is itself a set logistic from pK = .10.
  - The pseudo-point null (.43/.57) shows the statistic detects the route change. It does not show that the size is emergent, as the note says (:104–106).
- **"Reported as a check" must keep T1_pass_share out of everything that counts.**
  - As drafted, `targets.bands()` would still include it as a live target.
  - History matching would add it to the set of passing statistics that constrains the compatible region.
  - The T1 verdict (`patterns.py:1411`) would read it. Treat it like the built-in P6 and P9 (`patterns.BUILT_IN`): reported, excluded from `bands()` and from pass totals.
  - The T1 pattern then counts on its dip half alone, which fails.
- **The dip half.** The draft says it is "unchanged", meaning still on accuracy. The rationale for the correction (Donner & Hardy scored speed-inclusive sessions; I3:300, :302) applies equally to the dip: the "immediate drop in 78%" is on the same score. Put both halves on Σcorrect/Σrt per window. On that score the dip is .40/[sealed], still a fail (T1_pass_share.md:113), so the outcome is unchanged but the design matches. Name the estimator: ratio of sums per window, not the mean of per-attempt ratios.
- **ID collision.** "T1" is two patterns: transitions (PREREGISTRATION:82, `patterns.py:1411`) and learner control (:914, `choice.py:204`). `consolidate.latest` keeps one check per pattern ID, from the latest version. Name the corrected pattern unambiguously, and check that the bookkeeping counts both.

### M3. P8 (item 3): P8b's status is mis-stated and silently changed

- The registered correction says "**P8b** ... stands. The model's +.13 to +.18 is a real discrepancy" (PREREGISTRATION:316–317).
- P8b dropped out of every tool only because `targets.TARGET_IN_DOUBT` is keyed by pattern ID ("P8"), which takes P8_pre_gain out along with P8_pre_post.
- The draft says "P8b *stays* in doubt", citing the structural note. That note only says the raw-versus-normalised-gain mismatch "should be checked separately" (P8_pre_post.md:51), and QUEUE "Next" 2 says "P8b ... separately".
- Taking a failing statistic out of the targets is a correction. It needs its own numbered item, a strand that checks Simonsmeier's design (normalised gain, instruments), and the disclosure.

**Fix.** Restore P8_pre_gain as a live target, as registered, until such an item is written. Make doubt per statistic in `targets.py` (`pattern_id` cannot separate P8a from P8b, or M4_downhill from the rest of M4). Define the P8 verdict (`patterns.py:1302` is a conjunction).

### M4. Item 1 (and every item): the pattern verdicts still read `patterns.BANDS`

- `patterns.inside` reads `BANDS` directly (`patterns.py:1288–1290`), and every verdict dict uses it. `checks.Targets` checks only `history.py` and `sensitivity.py`.
- So the claim "from now on every tool reads targets.py" is false for the verdicts that status, consolidation and adoption use. That is the same class of failure item 1 discloses.
- `targets.py` says BANDS holds "the bands as first registered", but BANDS already carries P13's correction (`patterns.py:35`).

**Fix.** Make `inside` and the verdicts read `targets.bands()` plus a per-statistic exclusion list. Extend `checks.Targets` to assert it. Correct the docstring. The disclosure should also say that round 2 sampled a region computed in round 1 against stale bands. That is exploration only and no test is affected, but its coverage is biased.

## Minor

- **P8a edge-sitting.** Base [sealed]–[sealed] against [sealed]–[sealed] is at or above the upper edge (P8_pre_post.md:41), so §10's edge-sitting rule applies from the start. The model has no occasion-level error (TEST_SD only under rival A), which inflates r. Disclose both. The grade choice is fair: the model's year 2 ≈ grade 4 (age = 8.5 + grades, `world.py:285`), and MAP grade 4 is .87, the band centre.
- **P8 history.** The 2026-10-30 correction wrote "the model's .82–.85 ... sits inside that" (.85–.89). .82 does not. Note it, since the MAP band was adopted after that output had been seen. The anchor is external, so this is not disqualifying.
- **M4 downhill to "in doubt".** Supported (K16:71: no figure in any source; direction ambiguous, since achievement does not predict being named). Add that the M4_downhill-vs-M1 clash in HISTORY.md:52 is now moot, as both are out.
- **Unverified marks.** Carry K16's read levels into the draft: the Steinberg & Sabella figures are from slides and secondary accounts, the third-law percentages are derived, and Stewart is from the abstract only.
- **Stale line references** in the structural notes: PROCESS.md:252–258 and :280–285 for the correction rule; it is now at :314–320. Not in the draft.

## Spot-checks of cited figures (all consistent unless noted)

- van Rijsewijk 2016: outdegree 2.47 (SD 2.73); 18.5/20.3/21.9% naming none; reciprocity 49.1/43.5/44.5%, per class and averaged; unlimited nominations (K16:32–36). ✓
- KP-a contrasts +36/+11/+14/−7/−2, mean ≈ +10 (10.4) ✓. Stewart N = 647, mean +3 ✓, but the sign is not established (B1).
- MAP Table 7.10, maths fall–spring grades 3–8 .85–.89 ✓ (K16:133–154).
- T1 dip .40/[sealed] on throughput, pass .953/[sealed], null .43/[sealed] ✓ (T1_pass_share.md).
- `open_tasks.GEN_B` is overridable through `world.apply_overrides` (`open_tasks.py:226`) ✓.

## Verdicts

1. History-matching disclosure: **ACCEPT WITH CHANGES**. Make `patterns.inside` and the verdicts read `targets.bands()` with per-statistic exclusions, extend `checks.Targets`, fix the docstring, and note round 2's region was drawn against stale bands (M4).
2. KP-a .00–.20: **BLOCK**. The null passes it, it flips 0/360 to about 360/360 undisclosed, the source cannot place the gap away from zero, Stewart's sign is unknown, and the band was proposed for a level-matched statistic the draft did not register. Move KPa_diff to "target in doubt" and keep KPa_intuitive (B1).
3. P8a .85–.89: **ACCEPT WITH CHANGES**. Restore P8b as a live target, as registered on 2026-10-30, unless a separate numbered correction with its own strand puts it in doubt. Make doubt per statistic. Define the P8 verdict. Disclose P8a's edge-sitting and the missing occasion error (M3, minor).
4. M4 nomination harness: **ACCEPT WITH CHANGES**. Run the seed-0 null (HELP_SEL = 0, and count-matched random nominations on the friend graph) before applying. If the null is within 2 SDs, reciprocity is a check, not a test. Density is declared implied. Freeze q. Report outdegree SD and the zero share against the source. List the friends-only candidate set as a bias. Test on seeds 1–4 only. Define the M4 verdict (M1).
[sealed] T1 speed-inclusive pass share: **ACCEPT WITH CHANGES**. Classify T1_pass_share as built in, out of `bands()`, pass totals and history matching. Put both halves on Σcorrect/Σrt. Count T1 on the dip alone. Resolve the T1 ID collision (M2).
[sealed] NWa_r / GEN_B: **ACCEPT**.

**Overall: BLOCK until item 2 is reworked.** Items 1 and 3–5 can be applied with the stated changes. Item 1's fix (M4) must land before any re-scoring, or the verdicts keep reading stale bands.
