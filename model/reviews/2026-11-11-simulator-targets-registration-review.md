# Simulator target registration: cross-family review, 11 Nov 2026

Reviewed: `reviews/2026-11-11-simulator-targets-registration-DRAFT.md` (draft), with the code it runs as of
origin/main (age_runs.py, target_adoption.py, world.py AGE_CYCLES / AGE_MS / V8_ADOL). PROCESS 46 and 48.
Prior, committed before any check: `out/ledger/prior-targets-reg-review.json`.

Reviewers: openai/gpt-6-sol (served by Azure) and deepseek/deepseek-v4-pro-0813 (pinned to DigitalOcean), through
shared/llm.py, read level EXCERPT (registration text, code excerpts, a source-side extract of targets.yaml; no model
output for these targets, nothing private, no corpus); and this Claude agent, who ran the reproducible checks and
reconciles the three readings. Both judges were blind to this reviewer's findings (prompts in
`reviews/tgreg-review-calc/*.prompt.txt`). Replies verbatim in the appendix. This review edits nothing it reviews.

**REVIEW: NOT APPROVED (2 blocking: the registration text does not name the model the code runs (pf2 + V8_ADOL=1;
sections 2, 3, 8.4 and 10 still describe the pre-state); the band each age-run verdict reads is not fixed for
B1_test, TG_routine and AT5_d)**

Both blocking findings are text fixes to the registration, with no model change: an amendment that takes them and the
conditions below verbatim needs no further review (PROCESS 46 addendum); one that adds a rule or mechanism of its own
does. The checks themselves pass: identity off holds on a stricter hash, `age_runs.py --check`, `target_adoption.py
--check` and `holdout.py --check` are clean, and seeds 102-106 are free and unread.

**(David, 11 Nov) applied.** N2_bottom and P4_novice keep their pooled bands, are recorded as not age-supported,
and leave the held list. Recomputed with `target_adoption.adopt` plus live state for the two keys: the funnel
reads **44 -> 40 -> 40 -> 18 age-matched -> 14 discriminating; test-capable 3 (AT4_r, P1_gain_1101b, P8_pre_post);
T4 4/4, T5 2/2**, with IL1_d1 and KPa_diff still held. It stays 18 / 14 if the review's recommendation on IL1_d1 below
(reject ON) is taken, and goes to 19 / 15 only if IL1_d1 is adopted ON. The draft's "as staged" line (21 / 15) can no
longer be reached and should not be the headline. The five new acceptance clauses (AT1_d dir, G4_skip dir, NWa_r dir,
P1_gain_1101b dir, P1_share_1101b size) involve neither key and are unchanged. One open point: sets the band and
the age status but does not say whether P4_novice's blind reconciled grades (dir and interaction, soft -> hazy:
fit-band -> report-only) apply; the amendment should say. N2_bottom's grade is hazy either way. also closes the
held-decision route for N2_bottom (finding C1 below), because the decision now predates the counted run.

## 1. Reproducible checks (this reviewer)

| Check | Result |
|---|---|
| `age_runs.py --check` | 0 problems (12 targets, 3 configurations, 19 descriptive reads, 16 with no age run) |
| `target_adoption.py --check` | 0 problems (manifest current with targets.yaml) |
| `shared/holdout.py --check` | 0 problems (16 seed ranges, 10 corpora) |
| Funnel lines vs `target_registry.py --summary` | as-staged line equal (21 age-matched, 15 discriminating, same 15 keys; test-capable 3); held-kept-live line (18, 14) equals the manifest |
| Identity, extended hash (`working copy tgreview/ident.py`: every World field, every numpy Generator's state, nested lists and tuples, numpy scalars; the registration's hash skipped the other Generators and `weekly_ae`'s tuples) | T1 head vs pre-AGE_CYCLES world.py (git ^), defaults, 60 days: IDENTICAL. T2 the same under pf2: IDENTICAL. T3 head pf2 + V8_ADOL 1 at AGE_CYCLES 0 vs pre-AGE_CYCLES pf2: IDENTICAL. T4 head defaults + AGE_CYCLES 1 vs pre-V8_ADOL (^) + AGE_CYCLES 1, 20 days: IDENTICAL. DET the counted configuration (pf2 + V8_ADOL 1 + AGE_CYCLES 1) twice: IDENTICAL. NEG1 AGE_CYCLES 1 vs off: DIFFERENT. NEG2 counted configuration vs TV_W .0041: DIFFERENT |
| Seeds 102-106 | free in holdout.yaml; no file named seed102-106 and no `--seed 102..106` / `seeds 102` use on main, on any of the remote branches, in out/ or in the working copy (the only hits are memory-recovery's own seed namespace, 106-110, and the benchmark's test that refuses simulator seed 102); unread |

## 2. Findings, reconciled

Severity: BLOCKING breaks a stated property and is shown concretely; CONDITION must be met by commits descending from this
review before the counted run; NOTE is recorded only. Sources: C = this reviewer, G = gpt-6-sol, D = deepseek-v4-pro.

### Blocking

**B1. The registered model is not the model that runs** (C, G, D). Section 2 names the model as `preflight2.SIM_SWITCHES`
+ `SIM_HARNESS`; section 3 says part 3 "is not done"; section 10 reports 0 of 12 executing under that stack; section
8.4 asks which statistics to leave NOT READ "until it is" built. The code that will run (`age_runs.override(c, "model")`)
is `MODEL_SWITCHES + ",V8_ADOL=1"`, the switch, NOT REGISTERED in world.py, and smoke records 12 of 12
executing under it. `age_runs.py --check` compares only the pf2 strings, so it passes whatever is appended. gpt read the
stale section 10 at face value and called the run not executable; that is the same defect seen from the other side.
Fix: sections 2, 3, 8.4 and 10 name the model as pf2 + V8_ADOL=1 with its three stated gaps and the 12-of-12
smoke; `--check` asserts the full override string per cycle.

**B2. The band each age-run verdict reads is not fixed** (C, D blocking; G major). Section 6 reads "the source's live
band", section 3 "the source's own band", and section 6's last line applies the adopted view at the run for items not
held. Three age-run targets carry staged evidence that changes their band in the adopted view: B1_test [[sealed], [sealed]] ->
[[sealed], [sealed]] (Seol & Jung 2013, Korean grade 5), TG_routine [[sealed], [sealed]] -> [[sealed], [sealed]] (Ashman et al. 2020, Year
5, about age 10), AT5_d [[sealed], [sealed]] -> re-derived [[sealed], [sealed]] (the same Yeager source, a dose mapping). The two
readings give opposite verdicts on one value (TG_routine at [sealed] is OUT of the live band and IN the adopted one). For
B1_test and TG_routine the adopted bands are on-age evidence at about age 10, the model's default age, not at the age
the run reads, so the age run should read the original source's band; for AT5_d either choice is defensible but must
be made. Fix: a per-target column in section 6 naming the band (value and view) each of the 12 verdicts and their
uncertainty readouts read.

### Conditions (met by commits descending from this review, before the counted run)

**C1. Held decisions and a firewall** (C, G, D). IL1_d1 is both held and an age-run target (cycle 1); nothing stops its
decision being taken after its source-age value is printed (N2_bottom's route is closed by). And nothing bars a
later model change from reading the age-run values of held-out keys: three listed gaps are invitations to
refine V8_ADOL, and plans age-dependent constants. Fix: decide IL1_d1 and KPa_diff before any counted job (or
exclude them from the counted outputs until decided), and add a sentence that the age-run readings of held-out keys may
not inform any change to V8_ADOL, AGE_CYCLES / AGE_MS, an age-dependent constant, or a band, grade or age-status
decision, with the counted outputs kept outside `out/` paths any calibration reads. On IL1_d1 the review recommends
rejecting ON: the record's own verdict is NO-ON-AGE-ESTIMATE and its independence flag says Taylor 2008 is inside the
meta-analysis and from Rohrer's lab, so N does not lift. Its fresh blind reconciled grades (dir soft/hazy -> hazy; size
and interaction hazy; two families, after the blindness breach) are valid on their own and can be adopted separately;
holding the whole item leaves in force a live dir clause graded firm (acceptance) that the valid blind grades demote.

**C2. Year-tally reset is incomplete** (C, G, D). `age_precycles` and `new_cycle` leave `w.assigned`, `w.skipped`
(world.py 2062-2063) and `w.attr_counts` (2602) carrying from the pre-cycles. `patterns.v5b_patterns` reads the first
two as G4_skip's skip share; `v6b_end` reads `attr_counts` for AT1_d, AT2_r and fail_ability_share. None of the 12
age-run targets or the 19 descriptive reads uses them, so this run's readings are unaffected; but G4_skip dir and AT1_d
dir are two of the five new acceptance clauses, and any later age run of them would read cumulative counts. Fix:
correct section 2's sentence and either zero the three arrays in `age_precycles` (a code change needing its own
identity check) or mark those statistics cumulative under AGE_CYCLES.

**C3. The age rule against the model's own clock** (C, G, D; D blocking). The rule's arithmetic is right as coded
(centres 12, 14, 16; TK_trap's [sealed] override; ties younger). But `world.age()` puts grade g at ages g + [sealed] to g + 6.5,
and a harness reads only the second year of a cycle, so the model's grades 5, 7 and 9 are never in a read window. So:
IL1_d1 (grade 7) is read at the model's grade 6; AT5_d (grade 9) and H1 (UK Year 10, ages 14-15) at grade 8; G2_partial
and G3_pap (12-14) at [sealed]-[sealed], the youngest half-year of their range; and B1_test (grades 6/7-12) goes to cycle 2 by
the ages in AGE_SPEC (midpoint 14.75) but to cycle 3 by the model's grade clock (grades 6.5-12, ages 12.0-18.5,
midpoint 15.25). The stated rule is followed, so this does not break a stated property; it limits what "at the source's
age" means. Fix: say in section 3 that each reading is a partial-age match and name the overlap per target; read
B1_test at both cycles 2 and 3 (one counted, one descriptive, said which before the run), or state the clock the rule
uses.

**C4. School-change timing, flagged per target** (C, G, D). The cohort moves at the start of model grade 7 (cycle 2,
age [sealed]), and AGE_MS is not read at AGE_CYCLES 1: the cycle-1 targets (G2_partial, G3_pap and IL1_d1, all from middle
schools) are read in an elementary setting. H1 is read 1-2 years after the move where its UK pupils are about 3 years
past theirs; M4_density's Dutch years 1-2 match roughly; AT5_d's ninth graders have just entered high school, which the
model does not have, and nor does N2_bottom's (grades 10-11). Fix: one flag per target in section 3, reported beside each
reading; not NOT READ.

**C5. The value stack's gaps, flagged** (C, G, D). None of the 12 statistics reads value directly; value enters every
one through skipping and optional work (world.py 2057-2066 under V8E2), so all inherit V8_ADOL's gaps. The three
descriptive reads that read value itself, G3_value, V8E5_effort_on_value_given_sc and V8F_TE3_effort_given_sc, carry
them first: under V8F value's parts are cohort z-scores, so a cohort-wide age trend reaches value only through f_adol,
and LOW_W's moderation of the support deviation is not carried. All three readers find the "support counted once"
derivation sound (the set point's z-scores carry the deviation, and TV_W keeps only the cohort mean), with LOW_W's
moderation a gap, not a second count. Fix: a "value-stack gap" flag on those three and a one-line note on the 12; no
NOT READ, which section 6 reserves for an absent or non-finite statistic. Also: the six DC keys and RE4_coef / RE4_r are
not produced by these jobs (smoke reads none of them), so remove them from `DESCRIPTIVE` or declare them not
produced; and section 10's "13 of the 19 descriptive reads" is 11 of 19 by its own smoke record (G).

**C6. The uncertainty readout as computed** (G, C). Section 6 promises a 95% interval widened over the reliability
range via `target_uncertainty.implausibility`; for an off-age held-out key the record is direction-only (UNCERTAINTY 7.2)
and `implausibility` returns 0 or infinity. Section 6 also does not say whether the per-seed SD enters `model_var`, or
what happens when a counted seed's job fails partway (rerun on the same seed or AGE RUNS NOT READ). Fix: name the record
view and the variance input per key, call direction-only readouts that, and state the rerun rule.

**C7. TG_routine's reliability range and clause in the adopted view** (C; G, D in part). The range [.59, .73] is recorded
(targets.yaml `unreported[estimand.reliability].widening`; the review's extract omitted that field, which is why both
judges reported it absent). It is a Spearman-Brown projection of off-age undergraduate KR-20s (Oosterhof & Coats 1984)
to the length of Schwartz et al.'s grade-8 six-item test: defensible as a projection for that instrument, flagged as
ours. But in the staged view `target_uncertainty.record` applies it to Ashman et al.'s age-10 band, another
instrument: [[sealed], [sealed]] -> [[sealed], [sealed]]. And `adopt()` keeps TG_routine's `no-effect` clause on that band, which
excludes 0 (G); the restated clause is only a note. Both are report-only and descriptive, so nothing is scored on them.
Fix: the adopted TG_routine entry takes Ashman's reliability (unspecified, or a class default) and the restated clause;
the [.59, .73] range stays with the live band the age run reads.

**C8. P1's widened band rule does not cover its own corpora** (G, D blocking; C condition). The arithmetic is right:
P1_gain_1101b [sealed] +- max([sealed], [sealed]) = [[sealed], [sealed]] -> [[sealed], [sealed]]; P1_share_1101b [sealed] +- max([sealed],
0.03555) = [0.9645, 1.0355] -> [0.96, 1.04]. But a +- 1 SD rule over three corpora leaves out corpora it was computed
from: for P1_share, XES3G5M; for P1_gain, XES3G5M and ASSISTments (two of three). P1_gain's
acceptance clause is dir (gain > 0), which any width leaves intact; its size clause is a fit band. P1_share's size
clause becomes an acceptance clause on this band. The rule is David's decision (10 Nov), and no P1 key is read in this
registration's counted run, so this review does not block on it. Fix: David confirms the rule knowing the coverage, or
P1_share size stays a fit band until a prediction-interval form (for example t(2) x SD x sqrt(1 + 1/3)) is adopted.

**C9. Seeds and checks** (C, G, D). Reserve 102-106 in holdout.yaml in the commit that makes the registration final,
before any job is queued (the review's search found no use on any branch); `--smoke` on the counted run requires all
five seeds per cycle; `--check` per B1. Also MINOR (D): P1_share's `printed` [[sealed], [sealed]] vs `bands_as_printed`
[0.988, 1.01] (outward rounding; reconcile the record).

### Notes

- **N1** (C). `target_adoption.py` reads no model value of any target; through `target_registry.headline` it reads
  `out/discrimination.json` (which ablations moved a statistic at the default age), and through `target_uncertainty` the
  Monte Carlo SDs of `out/harm-reference.json`. Neither compares a value with a band; the docstring's "never a model
  output" should say this.
- **N2** (G, D). NWa_r's on-age match rests on the age-match rule's fallback (sample range 6-10, mean 8.0; covers
  8.5-10.5 only if "10" runs to 10;11). The rule was applied as registered; whether the fallback should admit an
  acceptance clause is for David, outside this review.
- **N3** (G). IL1_d1's re-derived dir band [[sealed], [sealed]] is not applied because its age-match block takes precedence in
  `_staged_band` although that block has no band. Documented in the draft, and IL1_d1 is held; settle it with C1.
- **N4** (C). The registration's identity hash skipped every Generator but `w.rng`, the tuples in `weekly_ae` and numpy
  integer scalars. The review's hash covers them, and identity holds.

### Judge findings rejected after checking

- D: "KPa_diff's re-sourced band is not adopted by `_band_of`." The manifest adopts it ([0.0, 0.11]); the review's
  extract left out `respecification_staged.clauses`, which `_band_of` reads. Wrong, from a gap in the review's packet.
- D, G: "TG_routine's reliability range is not in the record." It is (C7); same packet gap.
- G: "The registered counted run cannot execute." The code executes; the text is stale (B1).

## 3. Disagreements

| Item | gpt-6-sol | deepseek-v4-pro | This reviewer | Taken |
|---|---|---|---|---|
| Model stack text vs code | BLOCKING (reads the run as not executable) | BLOCKING | BLOCKING | B1 |
| Band each verdict reads | MAJOR | BLOCKING | BLOCKING | B2: the two readings give opposite verdicts on one value |
| Age rule vs grade clock | MAJOR | BLOCKING | MAJOR | C3: the stated rule is followed; the gap is in what it claims |
| P1 widened bands | BLOCKING | BLOCKING | condition | C8: David's recorded rule, no P1 key read in this run; to David |
| Year-tally reset | MAJOR | MINOR | condition | C2 (no registered read affected; two acceptance clauses later) |
| Held items: should any other be held? | NWa_r's age coverage (MAJOR) | none | none | N2, to David |
| KPa_diff adopted | (holds) | BLOCKING (not adopted) | holds | rejected (packet gap) |

The judges did not disagree on the identity, on the source-side adoption (both found no model-output read in the
excerpts), on the funnel line, or on the held items' reasons.

## 4. Answers to the brief's two questions

**Are the pass rules and verdict strings fully stated before any run?** Not yet. The verdict strings and the per-seed
rule (pooled mean in band and 4 of 5 seeds; sign 4 of 5; ordering for H1; NOT READ for absent or non-finite) are stated.
Three things are open: which band each verdict reads (B2), what the uncertainty readout computes for direction-only keys
and what model variance it uses (C6), and what a failed seed does (C6). The headline line also needs funnel.

**Could an age-run reading leak a held-out target's value into a tuning decision?** No route was found in the code: no
script reads the age-run outputs into a calibration, and the jobs write outside `out/` (`--out <dir>`), only passing
through it. In the procedure, three routes are open until C1 is met: a held item that is also an age-run target
(IL1_d1; N2_bottom's is closed by) decided after its value is printed; a later model change (V8_ADOL's listed gaps,
age-dependent constants) made with the age-run values of held-out keys in view; and the tuned descriptive
reads (G2_share, G3_value and others) in the same output files as the held-out readings, so a worker tuning on the
former sees the latter.

## 5. Spend

| Packet | Model | Provider | Finish | Cost |
|---|---|---|---|---|
| A_age_machinery | deepseek-v4-pro-0813 | DigitalOcean | stop | $0.1507 |
| A_age_machinery | gpt-6-sol | Azure | stop | $0.0887 |
| B_adoption_rules | deepseek-v4-pro-0813 | DigitalOcean | stop | $0.1335 |
| B_adoption_rules | gpt-6-sol | Azure | stop | $0.1057 |

Total $0.48, plus two preflights (gpt OK; deepseek's 8-token preflight returned empty because the model reasons before answering, and a 2,000-token probe on DigitalOcean answered `ok`, $0.0002). Both replies finished `stop`. Key from the ambient environment (no `.env` in the repository); its value never printed.

## Appendix: the judges' replies, verbatim

### A_age_machinery, gpt-6-sol

Prompt: `reviews/tgreg-review-calc/A_age_machinery.prompt.txt`.

**Findings**

- **BLOCKING — Registered model stack.** Draft §§2, 3 and 10 call the model the last-counted preflight2 stack, say part 3 is unfinished, and report that this stack refuses adolescence. But `age_runs.override` runs `MODEL_SWITCHES + ",V8_ADOL=1"` for every counted “model” job. That invokes the subsequently built, unvalidated value-adolescence path described in `world.py:614–643` and the value-adolescence record; it is not the stack whose refusal §10 reports. **Fix:** amend and review the registration as the pf2-plus-V8_ADOL model, including a current smoke result, or do not run it as registered.

- **MAJOR — Source-age rule.** `AGE_SPEC`/`rule_cycle()` implement the stated centre arithmetic, but the rule does not make several readings representative of their sources. G2_partial and G3_pap have midpoint 13: the tie selects cycle 1, which reads **[sealed]–[sealed]**, overlapping only the youngest half-year of their **12–14** range. IL1_d1, a grade-7 source, is likewise read in cycle 1’s grade 6; grade 7 begins in cycle [sealed] B1_test spans grades 6/7–12, whereas cycle 2’s read year is grade [sealed] `world.age()` confirms these grades and ages: `8.5 + 2*cycle + day/180`. **Fix:** specify a source-stratum or overlap rule and mark these readings as partial-age/grade matches rather than readings at the source’s age as a whole.

- **MAJOR — School-change timing.** `age_precycles()` calls `to_middle_school()` only on entering cycle 2, at age 12.5/grade 7. Thus cycle-1 G2/G3 and grade-7 IL1 readings are not in a middle school at all. Cycle-2 H1 pupils are observed roughly 1–2 years after the model’s change, rather than roughly 2–4 years after the UK change at 11–12; M4’s Dutch change is later in the model too. A US grade-6 transition would occur during cycle 1, not at cycle 2’s start. **Fix:** register source-specific transition timing or explicitly flag these school-context and time-since-transition mismatches.

- **MAJOR — Incomplete read-year count reset.** `world.py:2596–2604` increments `w.attr_counts`, but neither `new_cycle()` nor `age_precycles()` resets it. `patterns.py:1210–1222` reads it for `AT1_d`, `AT2_r` and `fail_ability_share`, so these purported current-year counts include pre-cycles. `w.assigned` and `w.skipped` also survive and enter `G4_skip`’s cumulative ratio (`patterns.py:604–625`). None is one of the **12 AGE_SPEC statistics or 19 DESCRIPTIVE reads**, so this does not directly corrupt those registered keys. **Fix:** reset these accumulators before the read year, or label their statistics as cumulative-history reads.

- **MAJOR — Value-dependent readings and interpretation.** Under the counted stack, `school_day()` uses value in skipping and optional work (`world.py:2041–2066`); that history can propagate into the 12 behavioural, attainment and intervention statistics, including G2_partial and G3_pap. Among descriptive reads, **G3_value** and **V8E5_effort_on_value_given_sc** explicitly read value; **V8F_TE3_effort_given_sc** and other effort/attainment reads can inherit its effects. `world.py:614–643, 2441–2473` acknowledges missing `LOW_W` moderation of *support deviation* and an age-level value route dependent on `f_adol`; its five base-default bookkeeping tallies remain an additional base-stack diagnostic gap, not a repair to the counted stack. “Support counted once” is a defensible accounting for the unmoderated deviation versus cohort mean, **not** a derivation that the missing moderated deviation has been represented. These gaps warrant flags on value-dependent results, not automatic `NOT READ` when a statistic exists and is finite; the draft’s `NOT READ` rule is for absent/non-finite statistics. **Fix:** name these limitations beside affected counted and descriptive readings and reserve `NOT READ` for the predeclared failure condition.

- **MINOR — Descriptive-read accounting.** Draft §10 says **13 of 19** descriptive reads work but identifies six DC keys plus `RE4_coef` and `RE4_r` as absent: eight absent would leave **11 of 19**. **Fix:** reconcile the count against the actual smoke manifest before reporting it.

**Checks that hold, and limits of checks**

- **Age arithmetic holds as coded:** centres are 12, 14 and 16 for cycles 1–3; the listed assignments follow midpoint distance with a younger tie (including TK_trap’s explicit [sealed] override). Correct arithmetic does not resolve the coverage objections above.
- **Switch-off paths shown hold:** at `AGE_CYCLES=0, V8_ADOL=0`, `build()` skips `age_precycles()`, and the excerpted value/weekly updates take their old paths. No default-changing path is visible in the excerpts.
- **Self-checks can pass while their broader claims fail.** `age_runs.py --check` compares pf2 strings but does not reject the extra `V8_ADOL=1` in `override()` or validate source-age representativeness. An identity hash of off-state runs cannot establish reset completeness in pre-cycles. `smoke()` accepts any existing matching files and checks finiteness, not that all five required seeds ran, that counts describe one year, or that the intended model stack produced the files. **Fix:** give each check an explicit, narrow claim and add separate stack, seed-completeness and read-year-reset checks.

### A_age_machinery, deepseek-v4-pro-0813

Prompt: `reviews/tgreg-review-calc/A_age_machinery.prompt.txt`.

Reviewed as code and text, not model output.

## 1. BLOCKING — Age rule mis-maps single-grade sources against the model’s grade clock

Property 1. The midpoint arithmetic itself is internally consistent, but it uses the **reading-window centre** `centre(c) = 10 + 2*c` (`age_runs.py`, `centre`/`rule_cycle`). The model’s own grade clock is `world.age() = 8.5 + 2*w.cycle + w.day/180`; cycle 1 days 180-360 are ages 11.5-12.5, which is **grade 6**, not grade 7. So:

- `IL1_d1` is `(([sealed],[sealed]), 1, ...)` in `AGE_SPEC`, but source grade 7 belongs to cycle 2 first half (age 12.5-13.5). The registered run reads it in the second half of cycle 1 = grade 6.
- `AT5_d` grade 9 is assigned cycle 2 (`AGE_SPEC`, cycle 2), whose reading window is grade 8.
- `H1_bottom_1101b`/`H1_top_1101b` age 14-15 is assigned cycle 2; UK Year 10 age 14-15 corresponds to the model’s grade 9/cycle 3 first half, not the cycle 2 grade 8 window.
- `G2_partial`/`G3_pap` (12-14) tie and go to cycle 1; cycle 1’s read window is grade 6, before the modelled middle-school move. This is harder to defend than the draft states.

Fix one line: replace the reading-window centre rule with grade-band assignment, e.g. grades 5/6→cycle 1, grades 7/8→cycle 2, grades 9/10→cycle 3, or add `MIDPOINT_OVERRIDE` for `IL1_d1`, `AT5_d`, `H1_bottom_1101b`, `H1_top_1101b` to force the correct cycle.

## 2. BLOCKING — Draft smoke section contradicts the registered model that will run

Property 5. `age_runs.override()` for the counted “model” stack returns:

```python
MODEL_SWITCHES + ",V8_ADOL=1" + f"AGE_CYCLES={c}" + MODEL_HARNESS
```

and `world.value_update` raises only when `w.adol and not V8_ADOL` (`world.py` refusal line). With `V8_ADOL=1`, the refusal does not occur. `value-adolescence-2026-11-11.json` run_2 also records NEG2 “runs a full pre-cycle; committed file refuses”.

But draft section 10 says: “Under the model (pf2 stack): 0 of 12 age runs execute … `ValueError: V8E with adolescence counts support twice (TV_W): out of scope`.” That is false under the current `override`. Section 3 also says part 3 “is not done”, while the code and build V8_ADOL.

Fix one line: update sections 3 and 10 to say V8_ADOL is built as part 3 and re-run/report the smoke under `--stack model`, or remove `V8_ADOL=1` from `override` if the registration still disallows it.

## 3. MINOR — Year-tally reset is incomplete for some non-counted harness statistics

Property 3. `age_precycles` zeroes `rapid_n`, `quit_days`, `prac_days`, `help_recv_year`, `help_given_year`, `f_summer`, `su_done`, and under the stack the V8E2 arrays. It does **not** reset `w.assigned`, `w.skipped`, or `w.attr_counts`. `patterns.v5b_patterns` reads them:

```python
skip_share = w.skipped[:, W.MATHS] / np.maximum(w.assigned[:, W.MATHS], 1)
```

for `G4_skip`, and `patterns.v6b_end` reads `w.attr_counts` for `AT1_d`/`AT2_r`. Those statistics accumulate pre-cycle history. No `AGE_SPEC` target and no `DESCRIPTIVE` read uses those three arrays, so the 12 counted age-run readings are not affected.

Fix one line: zero `w.assigned`, `w.skipped`, and `w.attr_counts` in `age_precycles` after the pre-cycles.

## 4. MAJOR — Middle-school timing leaves cycle 1 targets pre-transition

Property 4. In `age_precycles`, `to_middle_school` runs only when `w.cycle == 2` after `new_cycle`. Therefore:

- `AGE_CYCLES=1` (cycle 1 targets `G2_partial`, `G3_pap`, `IL1_d1`) never enters middle school at all.
- `AGE_CYCLES=2` (cycle 2 targets) does enter middle school at cycle 2 day 0, so readings on days 180-360 are roughly one year or more after the transition.

This interacts with Finding 1: for `G2/G3` and especially `IL1_d1`, the younger cycle assignment reads pupils in a model grade before the school change, although the sources are already in middle/secondary grades.

Fix one line: use the grade-correct assignments from Finding 1; then cycle 1’s pre-transition problem disappears for those targets, or document explicitly that cycle 1 is a pre-middle-school read.

## 5. MAJOR — Value-stack gaps affect specific descriptive reads and should be flagged

Property 6. Direct value-based descriptive reads are:

- `G3_value` (`patterns.v5b_patterns`: `corr(gaming, w.value[:, W.MATHS])`)
- `V8E5_effort_on_value_given_sc`
- `V8F_TE3_effort_given_sc`

These inherit the V8_ADOL gaps: LOW_W moderation of the support deviation is not carried, and under V8F value’s parts are cohort z-scores so age trend enters only through `f_adol`. None of the 12 `AGE_SPEC` targets is a direct value statistic, but behavioural targets like `G2_partial`/`G3_pap` can be indirectly value-dependent through effort/skip/optional choices.

The “support counted once” derivation is arithmetically consistent as written: the stack set point carries support deviations; `weekly_adolescence` adds only the cohort-level mean support, so there is no obvious double count. The LOW_W deviation moderation is a genuine gap, not a hidden double count.

Fix one line: in the counted run’s report, mark `G3_value`, `V8E5_effort_on_value_given_sc`, and `V8F_TE3_effort_given_sc` as “value-stack gap: report-only/caveat” rather than clean age-read readings.

## 6. Self-checks can pass while properties are false

Property 7.

- `age_runs.py --check` does not inspect `age_precycles` reset completeness or grade-clock mapping, so it can pass while Finding 1 and Finding 3 remain.
- The smoke check only tests presence and finiteness, so it can pass while value-based statistics are theoretically invalid under the V8_ADOL gaps.
- The identity hash / identity check can pass while `AGE_CYCLES` pre-cycles leave non-zero `assigned`/`skipped`/`attr_counts`, because identity tests byte-identity off, not correctness with `AGE_CYCLES>0`.

Fix one line: add explicit assertions to `age_runs.py --check` for grade assignments and reset arrays, and to smoke for the value-stack caveats.

## Held properties

- Byte-identity off at `AGE_CYCLES=0` and `V8_ADOL=0` holds: all changed paths are gated by those switches, and the no-stack V8_ADOL path is a no-op.
- `MODEL_SWITCHES`/`MODEL_HARNESS` are checked against `preflight2` in code; the conflict is textual/section 10, not the `override()` expression itself.
- The arithmetic of `rule_cycle` against its own `centre=10+2c` formula holds for the listed values, but that formula is not the correct grade clock.

### B_adoption_rules, gpt-6-sol

Prompt: `reviews/tgreg-review-calc/B_adoption_rules.prompt.txt`.

**Findings**

- **BLOCKING — The registered counted run must be executable.** Draft §10 reports that the specified pf2 stack executes **0 of 12** age runs: every configuration stops in `world.value_update`. Draft §§2 and 6 still prescribe that stack for seeds 102–106. **Fix:** do not start a counted run until the value-stack repair or a different stack has its own reviewed registration.

- **BLOCKING — A band used for acceptance must be adequate for its stated use.** Draft §4 adds acceptance clauses for `P1_gain_1101b` and `P1_share_1101b`, using the widened bands in `targets-extract.yaml`. For gain, `[sealed] ± max(([sealed]−.0598)/2, .01198)` is approximately `[.05052, .07448]`, consistent with the outward-rounded `[.05, .075]`; but the contributing XES3G5M estimate **is outside**. For share, `1.000 ± max((1.010−.988)/2, .03555)` is approximately `[.96445, 1.03555]`, consistent with `[.96, 1.04]`; its contributing XES3G5M estimate **is outside**. The arithmetic follows the declared rule; the rule does not cover the corpora used to set it. **Fix:** replace or explicitly narrow the cross-corpus band rule before either clause is an acceptance clause or `P1_share_1101b` becomes a firm on-age key.

- **MAJOR — Staged records must be applied as recorded.** `target_adoption.py`, `adopt()`, only copies `TG_routine`’s `clause_restatement` into an item note; it does not create or replace the staged `dir (age 8–11)` clause. Its old `no-effect` clause remains, although the extract records David’s decision to restate that clause to a negative direction band. **Fix:** apply the restated clause, text and band in the adopted entry, and check them against the staged record.

- **MAJOR — A re-derived band must not disappear because another staged block lacks an estimate.** For `IL1_d1`, `target_uncertainty._staged_band()` enters the age-match branch, finds no band (`NO-ON-AGE-ESTIMATE`), and never reaches the `dir` band task `[.07, .77]`. `target_adoption._band_of()` consequently leaves the as-staged entry at its live `[.20, .70]`, despite its re-derived band task. **Fix:** fall through to a re-derived band when an age match supplies no band; keep the entire item live only in the expressly held view.

- **MAJOR — An on-age acceptance grade needs an adequate age match.** `NWa_r` is not held, and draft §4 promotes its `dir` clause to acceptance. Its extract gives a replication with **range 6–10**, while its own age-match note says coverage of **8.5–10.5** is conditional on what “10” includes. That unresolved coverage cannot establish the full claimed age match. **Fix:** verify the recorded ages or limit the on-age claim and acceptance use to the supported ages.

- **MAJOR — A held decision must not be settled using its counted reading.** Draft §4 leaves `N2_bottom` and `P4_novice` for a later decision, while §§3 and 6 schedule and report a source-age `N2_bottom` model value. No rule blinds that value from the later choice between the no-clear-effect and pooled bands. This is a route from a held-out age reading to a held item’s band/age-status decision. **Fix:** irrevocably settle the holds before unblinding, or prohibit those readings from that decision with an auditable boundary.

- **MAJOR — Counted outputs need a tuning firewall.** Draft §4 says the descriptive tier informs calibration; draft §6 calls age-run rows report-only but does not bar their **future** use in tuning. The same `patterns.py` jobs produce held-out age readings alongside tuned and diagnostic descriptive reads (§3). A worker inspecting those outputs can tune on a held-out source-age value, including after this run. **Fix:** specify output separation, access and subsequent-calibration prohibitions before running.

- **MAJOR — Each age-run verdict needs one authoritative band.** Draft §6 says “source’s live band,” but also says the adopted view applies at that run; §§3 and 6 say “source’s own band.” These give different verdicts: `TG_routine` at **−[sealed]** is outside live `[−[sealed], [sealed]]` but inside its staged `[−[sealed], −[sealed]]`; `B1_test` at **[sealed]** is outside live `[[sealed], [sealed]]` but inside staged `[[sealed], [sealed]]`. **Fix:** list the exact band and view for all 12 verdicts and for their uncertainty readouts.

- **MAJOR — The uncertainty readout is not the stated computation for every key.** Draft §6 promises a 95% source-band interval widened for reliability, using `target_uncertainty.implausibility`. But `target_uncertainty.record(..., staged=False)` makes an off-age held-out finite band such as `G2_partial` **direction-only**, and `implausibility()` then returns `0` or infinity, not interval distance. Section 6 also does not fix whether its per-seed SD enters `model_var`. **Fix:** specify the record view and variance input per key, and describe direction-only readouts as such.

- **MAJOR — The reliability range needs a traceable application.** Draft §4 calls `TG_routine`’s `[[sealed], [sealed]]` a Spearman–Brown projection from off-age undergraduate KR-20s; the supplied extract lists `uncertainty_reliability_range: null`, and the stated source does not print that projection. The adopted age-match band is the *different* `[−.33, −.08]`, while the draft calls the range “live.” The supplied records therefore do not establish either a defensible age transport or whether widening applies to the live or staged band. **Fix:** record the inputs, projection and chosen band explicitly, or omit the projected widening.

- **MAJOR — Naming free seeds is not reserving unread seeds.** Draft §5 defers reservation of 102–106; `holdout.yaml` still marks 102 onward free, and its search basis expressly excludes sealed outputs and worker branches. Another job could claim them before review passes. **Fix:** reserve 102–106 now, verify unread status across the relevant branches and outputs, and cancel the reservation if review fails.

**Checks that hold on the supplied material:** The visible `target_adoption.py` build path loads `targets.yaml` through `R.load()` and does not read a model-output file. The four named holds have recorded reasons: `IL1_d1`’s contradictory age fields, `KPa_diff`’s owed harness, and unresolved decisions for `N2_bottom` and `P4_novice`. The draft’s **as-staged** headline funnel numbers and discriminating-key list match `registry-summary.txt`’s staged line.

### B_adoption_rules, deepseek-v4-pro-0813

Prompt: `reviews/tgreg-review-calc/B_adoption_rules.prompt.txt`.

Findings, in severity order.

## BLOCKING

### 1. Age-run verdict band is ambiguous for targets whose adopted band differs from live
Property 6. Draft section 6 says the band verdict reads “the source’s **live band**”, but the same section ends: “The **adopted view applies at that run** only for items not held”. For several age-run targets those two bands differ.

Evidence:
- `B1_test`: live `[[sealed], [sealed]]`; staged age-match `[[sealed], [sealed]]` in `targets-extract.yaml`.
- `AT5_d`: live `[[sealed], [sealed]]`; re-derived `[[sealed], [sealed]]`.
- `TG_routine`: live `[[sealed], [sealed]]`; staged/restated `[[sealed], [sealed]]`.

Case: a `B1_test` pooled mean of `[sealed]` is IN BAND under the live band, but OUT under the adopted band. The verdict string is not deterministic as written.

Fix one line: “Age-run band verdicts always read the live band in `targets.yaml`; adopted bands are used only for the adoption view, not age-run verdicts” (or state the opposite explicitly).

### 2. Age-run outputs can reach held-item decisions
Property [sealed] `IL1_d1` and `N2_bottom` are both HELD in section 4, and both are age-run targets in `age_runs.py` `AGE_SPEC`. The counted run produces their age-run values. Nothing freezes the held decisions before those values exist, and nothing forbids David or the review from reading them when deciding whether to accept the held items.

Evidence: draft section 6 says no calibration or tuning is re-read, but does not quarantine age-run values from the HELD decisions. A decision such as “accept IL1_d1’s on-age study” could be made after cycle 1 prints its fit row.

Fix one line: “All HELD items are decided and logged before seeds 102-106 are run, or held keys are excluded from counted outputs until the decisions are recorded.”

### 3. `KPa_diff` re-sourced band is not adopted by `_band_of`
Property 1. `target_adoption.py` `_band_of` only reads `respecification_staged.clauses` with `id == "size"`:

```python
s = e.get("respecification_staged") or {}
for c in s.get("clauses") or []:
    if c.get("id") == "size" and isinstance(c.get("band"), list):
        return [float(x) for x in c["band"]]
```

In the supplied `targets-extract.yaml`, the `KPa_diff` `respecification_staged` block has `printed`, `harness_owed`, `effective`, and `grades_reconciled`, but no `clauses`. Therefore `_band_of` falls through to `TU._staged_band`, which returns `None` because `KPa_diff` has no age-match and no re-derived band. The draft says `KPa_diff` band changes from `[.20, .45]` to `[0, .11]`; the code cannot make that change.

Fix one line: add `clauses: [{id: size, band: [0, 0.11]}]` under `respecification_staged`, or change `_band_of` to read the printed CI.

### 4. P1 widened bands do not cover the corpora they were computed from
Property 4. Arithmetic is correct, but coverage is not.

- `P1_gain_1101b`: estimate `[sealed]`; stratum half-width `([sealed] - [sealed])/2 = [sealed]`; between-corpus SD `0.01198`; max is `0.01198`; interval `[0.05052, 0.07448]`, rounded outward to `[0.05, 0.075]`. The extract says the XES3G5M primary estimate lies outside.
- `P1_share_1101b`: estimate `[sealed]`; SD `[sealed]`; interval `[[sealed], [sealed]]`, rounded outward to `[0.96, 1.04]`. The extract says XES3G5M primary `0.947` lies outside.

The rule is labelled a between-setting spread but excludes one of the three settings it was computed from.

Fix one line: use at least the observed max deviation or two SDs across corpora if cross-corpus coverage is required.

## MAJOR

### [sealed] TG_routine reliability range is unsupported and applied to the staged band
Property [sealed] Draft section 4 says TG_routine’s live reliability range is `[[sealed], [sealed]]`, a Spearman-Brown projection from off-age undergraduate KR-20s. But the source-side extract for `TG_routine` shows `uncertainty_reliability_range: null`. No derivation or printed source coefficient appears. `target_uncertainty.record` widens whatever band it selects with `R.widened_band`; in staged mode it would apply any such range to the staged band `[-0.33, -0.08]`. That is not defensible as written.

Fix one line: put the reliability range and its derivation in the source record, or set it to `null` for TG_routine.

### 6. Age-run descriptive outputs can reach later tuning
Property 7. `age_runs.py` `DESCRIPTIVE` includes tuned/diagnostic targets such as `G2_share` and `G3_value`. `--jobs` writes model outputs to a directory. After the counted run, a calibration script could read those same JSON files; no technical or process line forbids that.

Fix one line: make the counted age-run output directory read-only for calibration until the next registration, or omit tuned descriptive reads from counted outputs.

## MINOR

### [sealed] P1_share printed interval mismatch
Property [sealed] `P1_share_1101b` `printed:` says `[[sealed], [sealed]]`, but `bands_as_printed.size` says `[[sealed], [sealed]]`. The half-width is unaffected because the between-corpus SD dominates, but the record is inconsistent.

Fix one line: make `bands_as_printed` lower equal `0.989`.

### 8. Seeds named but not reserved
Property 8. `holdout.yaml` shows `first: 102, last: null, state: free`. Draft section 5 names 102-106 but does not reserve them until review passes. Another registration or worker branch could take 102 before the reservation row is committed.

Fix one line: reserve 102-106 immediately, or add a holdout lock preventing any other registration from starting at 102 while this review is open.

## Where properties hold

- **Property 1, model-output read:** `target_adoption.py` as shown reads `targets.yaml` via `R.load()`/`TU`/`TG`, no model output; the `KPa_diff` failure above is an adoption-application failure, not a model-output read.
- **Property 2, held items:** the four held items are justified by their records: `IL1_d1` NO-ON-AGE-ESTIMATE vs ON; `KPa_diff` `harness_owed`; `N2_bottom` and `P4_novice` unresolved `decision_flag`. I see no other item that should clearly be held on the supplied extracts.
- **Property 3, new acceptance clauses:** by the code, the five clauses become firm/soft on adopted bands and `TG.clause_role` would make them acceptance where grade is firm and band adequate; the bands are signed or finite and adequate, subject to the P1 coverage issue above.
- **Property 9, staged funnel line:** the draft’s “as staged” line, `44 -> 40 -> 40 -> 21 -> 15 -> 3 (AT4_r, P1_gain_1101b, P8_pre_post)`, equals `registry-summary.txt`’s staged count.

