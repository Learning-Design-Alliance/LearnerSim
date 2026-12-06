# v8f re-review (independent; before any seed 32–36 run), 2026-11-02

**Reviewed:** `reviews/2026-11-01-v8f-registration.md`, `reviews/2026-11-02-v8f-rereview-addendum.md`, the r2 stub and
amendments (`2026-11-01-v8f-r2-design-and-stub.md`), the design review and the first pre-run review
(`2026-11-01-v8f-design-review.md`, `2026-11-01-v8f-review.md`), PROCESS §§5–10, the brief's 25-item checklist.
Code: `score.py` (Spec, judge, harm_rule, harmed_of, NOT_CREDITED, run), `score_v8f.py`, `a working note not in this repository`,
`consolidate.py` (nwh_check, latest_corrected, out_path), `targets.py`, `world.py` (V8F constants, PSTATE block,
`probe_u`, test-effort motive), `patterns.py` (NW-h check line), `explore_selfconcept.py` (what it reads). Output:
`out/V8F-SCREEN-PSTATE.md` only. For the §10 prompted-by question I also read the prompted-by lines of
`reviews/2026-11-01-right-reason-audit.md`, `2026-11-01-nwh-correction-stub.md`/`-review.md` and
`2026-11-01-pstate-correction-stub.md` (headers and the §10 paragraph only; no results tables).

**Ran:** `score.py --selftest` OK (working tree unchanged by me). Pure-Python comparison of the six-seed calibration files
`reviews/v8e5-calc/v8fc-p2-seed{0..4,9}` with the screen's pooled rows; replication and AT4 error-rate calculations
(`calc/compare_old_new.txt`, `calc/rep.py`, `calc/rep.txt`). **Seeds 32–36 unspent:** no file with `seed3[2-9]` in
`out/`, `out/consolidate/` or any JSON under `reviews/`. No model run. Note: an HM batch (`hm-pd1-*`, seed 0) is
writing to `out/` right now.

## Verdict: PROCEED WITH CHANGES (blocking items are text and scorer only; fix before any 32–36 run, then a diff-only re-check)

The substance holds up better than the addendum argues for it. PSTATE leaves trajectories alone, so not refitting is
sound (F-1). The problem is procedural, and it decides the outcome. Under the rules as registered, the verdict on 32–36
is already known: NOT ADOPTED, because C4 goes 0/5 on the screen with C4S_gap moving +9.2 SD. Under the current rules
it is open, at roughly .3 odds. The addendum keeps the 2026-11-01 registration and swaps the rules under it. §10 does
not allow that (B1). The scorer also does not implement what the registration and addendum say it decides (B2, B3).

---

## Blocking

**B1. §10: three corrections made after v8f's exploration began decide its no-harm verdict. The addendum is not the
redraft §10 requires.**
- *Element:* addendum "Scoring changes" items 1–3 and "Proposed: keep t = 0 and the registered verdict rule; the result
  line states C4 and KP-b harm and the NW-h old-rule verdict".
- *Source:* PROCESS §10 says "A candidate whose adoptability depends on corrections made after its exploration began is
  **redrafted**, and its registration states the counterfactual verdict under the old rows". It also says corrections
  take effect "from the **next** registration after the one that prompted it", and that a harness correction "may never
  rescue the candidate whose diagnosis prompted it".
  - The right-reason audit discloses that it was set up partly because C4 vetoed v8e5 and v8f, and lists KP-b (v8f
    screen) and NW-h (v8e5, v8f screen).
  - The NW-h correction review argues that §10 is not breached only because "v8f is already being redrafted on a new
    base … which makes it the next registration". It requires the re-review to carry its B3 disclosures.
  - The addendum says "nothing in the registered spec is altered". So it is not a redraft, and the NW-h review's
    condition is not met.
- *What it does:*
  - The screen is NO-GO under the registered rules (C4 5 → 0, KP-b 5 → 2, NW-h old rule 3 → 2) and GO under the current
    rules.
  - The addendum's reading ("must report C4's harm beside it") turns "may not serve" into "may serve if disclosed".
  - Of the NW-h review's B3 list, the addendum does not state four items:
    - all three decisions loosened the screen in the value series' direction;
    - v8f's NW-h pass counts as no evidence (NW-h is now insensitive, and credited-and-diagnostic is G3 only);
    - the v8f-screen NW-h keys were read before the NW-h stub;
    - the counterfactual verdict for the **test** under the old rules. The screen's verdict is given; the test's is not.
- *Fix:*
  - Commit a redraft as a new registration file (v8f on the current base). It states:
    - **counterfactual verdict under the rules at the 2026-11-01 registration: NOT ADOPTED** (C4, KP-b and NW-h harmed
      on the screen; C4 is near-certain on 32–36);
    - each correction, its prompt, the harm it removed, and that all three loosened in v8f's direction;
    - that v8f's NW-h pass is no evidence.
  - Put this into the label, e.g. "ADOPTED (calibration and no-harm only; two mechanism amendments after HM misses;
    adoptable only under three post-exploration corrections, C4/KP-b/NW-h; counterfactual NOT ADOPTED)".
  - If the maintainer reads §10 as forbidding the redraft route for a candidate with unchanged constants, the
    alternative is to score under the registered rules, which means withdrawing without spending 32–36. That ruling
    belongs to the maintainer, before the run.

**B2. The zero and H arms' calibration comparison is not part of the verdict.**
- *Element:* registration "the bv0 arm gives the same verdict"; B3/B4 as applied in `score_v8f.py`.
- *Code:* `main()` calls `SC.run(SPEC)` first, and that call **writes** `out/v8f-RESULT.md` and `.json` with
  `adopt`/`label`. `calib_same()` runs afterwards. Its "verdict differs" line is only printed to stdout (to
  `out/consolidate/v8f-score.log`). It never reaches the label, `adopted` or the RESULT files.
- *Consequence:* if bv0 flips a near-edge row, the RESULT file still says ADOPTED. Rows that could flip are ach → value
  (.100 against ≥ .09), effort on value | SC (.265 against ≥ .25) and r(value, pre). b_V then fails the near-null rule,
  and the edge rule should block.
- *Fix:* compute `calib_same` before the label and fold it into `adopt`. Either add a `near_null_compare =
  "verdict+calibration"` mode to `score.py` with a self-test mutant (the first review's B4 option), or have
  `score_v8f.py` build the label itself and write the RESULT files after it. Add a mutant in which the zero arm differs on
  one row, and show that the verdict changes.

**B3. The H 30/78 rule is undefined in consequence and only half implemented.**
- *Element:* r2 stub ("report-only arms at H 30 and 78, verdict must not differ"); first review B3 ("the same no-harm
  outcome **and** the same pooled pass or fail on every patterns calibration row").
- *Code:* `other_arms` gets a harm table but no no-harm comparison. `calib_same` covers calibration only, and (B2) it does
  not decide.
- *Problem:* the registration does not say what follows if an H arm differs: NOT ADOPTED, or a qualified label. "Report-
  only" and "verdict must not differ" contradict each other. The H arms are also unfitted. EY1, stability, VS6, EY4 and
  ach → value were fitted at H 42, and VS6 (.191 against .17) and ach → value sit near edges. Holding unfitted arms to
  pass/fail identity on edge rows makes "differs" likely for reasons unrelated to whether H is identified. That
  outcome is unscreened, so it may already be decided.
- *Fix:*
  - Pre-state the consequence. My recommendation: the H arms must match v8f's no-harm outcome (decides). Their
    calibration rows are reported with paired shifts, and a row that changes pass/fail is named "H-sensitive" in the
    label. Or keep calibration identity, but then call it deciding and screen it.
  - Either way, run bv0, h30 and h78 on spent seeds 0–4 as part of the go/no-go screen (10–15 full-size runs), so the
    near-null and H outcomes are not first seen on 32–36.

## Major

**M1. The no-harm veto set is mutable between now and scoring.**
- *Code:* `harmed_of` reads the module-global `score.NOT_CREDITED` when the scorer runs, and `passes` reads
  `consolidate.latest_corrected` and `targets.current()` at that time too.
- *Problem:* a standing audit is ongoing, and an HM batch is running. If AT4 (the live risk, M3) were moved to not
  credited before scoring, that would serve v8f silently.
- *Fix:* in `score_v8f.py`, assert `set(SC.NOT_CREDITED) == {"C4", "KP-b", "EE1", "EE3", "S1"}`, assert the NW-h rule (a
  hash or a check on `consolidate.nwh_check` on a fixed input), and record the commit of
  `score.py`/`targets.py`/`consolidate.py` in the registration. Fail if any of them differs.

**M2. The scorer computes none of the disclosures the result line must carry.**
- *Element:* addendum "the result line states C4 and KP-b harm and the NW-h old-rule verdict".
- *Code:* `harmed_of` with the global NOT_CREDITED is the only harm verdict. `patterns.py` (l. 2181) now stores the
  **corrected** NW-h check, so the old-rule verdict is no longer in the stored check strings. It has to be recomputed
  from `NWh_*` keys, which nothing in `score_v8f.py` does.
- *Fix:* add a "rules as registered" block that calls `SC.judge`/`harmed_of(rec, not_credited={})`, plus the old NW-h
  rule taken from the same function the screen used (one place, not restated). Print the counterfactual label beside
  the verdict in RESULT.md and JSON.

**M3. The first review's B1(iv) was not done: no edge, risk and error-rate table on the current base.**
- *Element:* first review B1(iv) ("add the table … with the screen's values, edges and false-alarm rates to the
  registration"); checklist 17–18.
- *What the screen shows* (credited and carried, moved > 5 SD toward an edge by the stack): AT4_r [sealed] toward [sealed] (v8f
  **4/5**), P1_gain_1101b [sealed] toward [sealed], G3_value [sealed] SD away from −[sealed], i.e. toward the far edge −[sealed] (far-exit harm
  branch).
- The registration still says "Expected: AT4 … not harmed". The NW-h review records **v8e5 NOT ADOPTED on AT4
  (inherited)**, so the stack has already harmed AT4 on counted seeds once.
  - At a per-seed AT4 failure rate of .2, .3 or .4, P(harm by count on 5 seeds) is .06, .16 or .32 (`calc/rep.txt`).
- *Fix:* add the table: base mean ± SD on the current base (0–4), edge, v8f screen mean, and both harm branches for
  G3 and N2 (edge-sitting) and for AT4 and P1 (count). Add false-alarm and miss rates at 5 seeds, and correct the AT4
  expectation.

**M4. Replication risk not restated on the current base or instrument.**
- *Computed:* using the screen's patterns.py pooled means with the calibration files' seed SDs (predictive SE
  s·√(2/5)), the patterns rows' joint ≈ **.60**. The weakest are effort on value | SC .83, ach → value .85 and VS6 .88.
  With the self-concept risks from the first review (DC3 near .66, BF .93, P2-SC .96), the joint is ≈ **.35**.
- *Instrument offset:* on the same seeds 0–4, the value-only rows are identical to 3 decimals between the calibration
  files and the screen (EY1, stability, C2, EY4, VS6, ach → value). The readout rows differ: effort | SC .280 → .265
  (−.6 seed SD, toward its edge), r(SC, pre) −.006, r(value, pre) +.007, PF2 −.007, TE3 −.007. So the calibration was
  selected on `v8e5_explore` statistics, and replication is judged on `patterns.py` statistics with different readout
  draws.
- *Fix:* state ≈ .35 and the per-row table, and name effort | SC with the instrument offset, DC3 near and ach → value.
  Record that the maintainer accepts these odds (the first review asked for that decision explicitly).

**M5. Adoption brings in an unadopted stack; the label and the large moves must say so.**
- v8f vs the v8e5 configuration moves nothing more than 1.4 SD. Every large move (P13 summer loss, C4S_gap, P1_gain,
  AT4_r, G3_value) belongs to V8E2+V8E4+VALUE_UNITS+V8E5, which has never been adopted (v8e5 NOT ADOPTED).
- P13_summer_loss moves −13.6 in the "toward the nearer edge" metric. The base is .18, the nearer edge is .05, so the
  loss **rises**, away from the source's value (PROCESS §10: the base .18 is already about twice the real value).
- *Fix (answer to the addendum's question 6):* make none of them a falsifier of v8f. They are not attributable to V8F,
  and their direction and size are already known from the screen, so as tests they would be decided in advance
  (checklist 9). Pre-state each instead as a **report with its predicted direction and screen magnitude**, with
  P13's direction relative to its source stated as a known worsening. Add P13_summer_loss, P1_gain_1101b, KPbT_weak_n
  and the NW-h keys to `report_keys`, and write the label as adopting the stack.

## Minor

- **m1 (point 1, sound but undisclosed reason).**
  - Not refitting is justified, but not by "the rows still hold on 0–4". PSTATE acts only through `probe_u` in
    `answer_short`/`answer_kind`, and `test_score` and `attempt` are out of scope. The main stream's draw is kept, so
    trajectories are unchanged. The identical value rows confirm this. `explore_selfconcept` reads only `test_score`, so
    the self-concept rows on 0–4 are unchanged too.
  - State this as the ground. Then the replication rule over 32–36 means what it meant, apart from the base's
    probe-only harnesses.
- **m2.** The `NOT_CREDITED["C4"]` text says ".29–.50" guessed. The addendum says ".47–.51 on the current base". Make the
  record agree.
- **m3.** KP-c left the carried list with PSTATE. Report v8f's KP-c shift as report-only, so the change to the carried
  list does not hide a move.
- **m4.** The v8e5 null is loaded but appears in no harm table, so "harms it shares are inherited" cannot be read from
  the RESULT. Add `"null": "v8e5-null"` to `other_arms`, or a second `judge` against the null's carried list as in the
  screen.
- **m5.** `calib_same` restates the pooled calibration rule rather than calling it. Call `SC.run(write=False)` on a spec
  copy with `candidate=<arm>` and compare `summary["calibration"]`.
- **m6.** Resume safety: the stop guard exits if any output exists, so after a container restart mid-batch (PROCESS §9)
  the job cannot resume. Someone would then run seeds by hand. Write a batch-start marker, and let the guard pass
  only this batch's own tags when the marker is present (`a working note not in this repository`).
- **m7.** `SEEDS` (job) and `V8F_SEEDS` (scorer) are separate environment overrides. Assert they agree, or drop the
  overrides.
- **m8. Repeats from the first review, not done.**
  - Bands still live in the spec, not `targets.py` (checklist 22).
  - P2-SC still has `flag_out=False`.
  - "DC3 near max" is still mislabelled.
  - The A1 attribution arm `v8f-te` and the A4 report-only statistics (36-update carry-over, VS8, r(π, value)) are
    absent.
  - Strike these from the registration or add them.
- **m9.** Self-concept rows are taken from the v8f arm for bv0/h30/h78 (stated in the docstring). Put that in the
  registration text, since b_V moves test effort and therefore `test_score`, which those rows read.
- **m10.** Code freeze: an HM batch is writing to `out/` now. State the commit the v8f batch runs at, and do not edit
  world/patterns/response/targets until it ends (PROCESS §8).

## Checklist (25 items)

| # | Item | Result |
|---|---|---|
| 1 | Band derivation | ✓ unchanged from the first review (EY4 stricter than K39's rule b; kept) |
| 2 | Source's estimator | ✓ as before (VS6 FD, immaterial) |
| 3 | Design match per counted test | n/a (t = 0) |
| 4 | Harness as the source measured | ✗ calibration on explore statistics, replication on patterns statistics (M4) |
| 5 | Chance floors | ✗ r4's attribution arm still absent (m8) |
| 6 | Undisclosed harness deviations | ✗ the base's harness changes (PSTATE, NW-h) are disclosed, but not their scope for the rows (m1) |
| 7 | Null first | ✓ screen run with the v8e5 null and the base |
| 8 | Built in | ✓ nothing counted. Large moves would be built in if counted (M5) |
| 9 | Decided in advance | ✗ under the registered rules NOT ADOPTED is known (B1); H and zero arms unscreened (B3) |
| 10 | Degrees of freedom | ✓ disclosed (B5 of the first review applied) |
| 11 | Stub alone | ✓ as before |
| 12 | Exploration computes no counted statistic | ✓ |
| 13 | Seeds unspent | ✓ (inventory) |
| 14 | Ranges before calibration | ✓ (a_V move disclosed earlier) |
| 15 | Sourced upper bounds | ✓ |
| 16 | Natural zeros, zero arm | ✓ arm present. ✗ its calibration comparison does not decide (B2) |
| 17 | Edge-sitting listed | ✗ G3, N2 on the current base not tabled (M3) |
| 18 | No-harm error rates | ✗ AT4 risk .06–.32 not stated (M3) |
| 19 | Bookkeeping | ✓ IDs once; ✗ v8e5 null not in the result (m4) |
| 20 | Failing patterns never veto | ✓ (KP-c dropped; report its shift, m3) |
| 21 | Re-test | ✓ none |
| 22 | One source of targets | ✗ bands in spec (m8, fourth time) |
| 23 | Exactness | ✓ SC.run called. ✗ calib_same restates; NOT_CREDITED unpinned (M1, m5) |
| 24 | Source numbers in full text | ✓ unchanged |
| 25 | Corrections | ✗ prompted-by partly stated; redraft and counterfactual missing (B1) |

## On the addendum's six proposals

1. Keep t = 0 and the registered verdict rule: **only as a redraft** (B1), with the counterfactual in the label.
2. Self-concept rows on 32–36 unchanged: **accept**, on the ground in m1.
3. B3/B4 "as already applied": **not accepted**. They are not wired into the verdict (B2), and the H consequence is
   undefined (B3).
4. No refit: **accept** (m1). The rows are unchanged because PSTATE does not touch trajectories, not because they "still
   hold".
5. Large moves: **pre-stated reports, not falsifiers** (M5). AT4 and P1_gain go in the risk table (M3).
6. Seeds 32–36: unspent ✓. Do not spend them before B1–B3 are closed and bv0/h30/h78 have been screened on 0–4.
