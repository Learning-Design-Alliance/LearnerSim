# Fresh-eyes audit, levels 1-4: the AT4_r miss

Written 12 Nov 2026 (Denver) by an agent with no part in the AT4_r test, its registration, its staged band or the
attribution-persistence mechanism (PROCESS 28; PLAYBOOK §1). Prior committed alone first:
`out/ledger/prior-at4r-miss-audit.json` (in an earlier commit). Half B, sealed data, a private research file of the programme, reserved seeds: not opened
or used. Diagnostics ran on spent seeds 0-4 only, one core, nice 19. $0 LLM spend.

The miss: full model AT4_r [sealed] [[sealed], [sealed]] on counted seeds 148-157 against the staged band [[sealed], [sealed]] (I 6.61;
`out/rival-attribution-rc/RESULT.json`, `intervals.json`). v8h read .061.

**Verdict: AUDIT DONE (lowest level: 1 target; the staged band [.16, .23] is a cross-sectional children's level r that
carries years of accumulation and the reverse path, set against a harness whose mindset starts independent of
attainment and whose end test is almost all in-run learning; this was found and decided once already (4 Nov) and the decision was lost when the staged view was built).**

## Memory read (what the repository already held)

- **-(3 Nov).** A blind target review (`reviews/2026-11-04-at4-blind-target-review.md`) put AT4_r to a
  sign check: "a cross-sectional estimand ... that a trait drawn independent of prior attainment and run for one year
  cannot produce". David chose option b, sign check (0, inf).
- **(4-5 Nov).** A blind band task copied Sisk's children interval [.16, .23] into `targets.yaml`
  `clauses[dir].band_task`, addressing only disattenuation.
- **(4 Nov), `traces/audit_AT4_P8.md`.** A fresh-eyes level 1-4 audit of the v8h miss (.061) found the same miss
  at level 1, for the same reason. AT4_r was to return to its sign band, fit-only and not counted, "until a source with
  the matching temporal scope (or a harness that initialises the cross-sectional association) exists". It was staged in
  `targets.STAGED_AUDIT_AT4P8` ("Nothing reads this dict"). The procedure fix it called for was a temporal-scope check
  in PLAYBOOK [sealed]. Flight 1 honoured it (`score_flight1.py` l. 153: "AT4_r not applied").
- **How the decision was lost.** `target_uncertainty.py --staged` (`_staged_band`, l. 167) takes any clause
  `band_task` with status re-derived as the staged band. It reads neither `STAGED_AUDIT_AT4P8` nor the record's own
  `harness.mismatches` entry for contrast/timing (`handling: declared`), nor `uncertainty.declared_mismatch` ("no source
  sizes the design-matched (one-year, prior-independent) estimand; sign check only"). So the staged view made AT4_r an
  interval target, centre .195. `out/audit/core-candidates-2026-11-10.md` then rated it "on-age: Yes", and
  `rival_attribution_rc.py` §3 adopted that view through the registration. PLAYBOOK 4.4 holds no
  temporal-scope rule: grep finds "temporal scope" only at l. 240, in the model map. No decision supersedes.

## Level 1: target

**Rule (from the prior).** A level explains the miss if a correction argued from the source or the spec, not from the
model's value, closes the gap, or shows the comparison is not of like with like.

- **Source.** Sisk, Burgoyne, Sun, Butler & Macnamara (2018), Psychological Science 29(4), 549-571,
  doi 10.1177/0956797617739704, Meta-analysis 1, age moderator. Full text not reachable: publisher 403, no open-access
  copy (Unpaywall, Europe PMC). The PubMed abstract was read. The children figure was checked against its verbatim
  quote on the learning-wiki claim page `developmental-stage-moderates-mindset-correlation`: "r = .19, 95% CI =
  [.16, .23], p < .001, for children". Read level: SECONDARY (quote). The band transcribes the source correctly.
- **Estimand.** A pooled, mostly concurrent, between-learner Pearson r of a self-report mindset scale with mixed
  achievement measures (grades, exams, standardised tests), with no prior control. Its age is on-age (children; the
  harness runs ages 8.5-10.5). It is a **level** correlation in children who have held their beliefs, and been
  learning, for years, and it includes any effect of achievement on beliefs.
- **The harness estimand** (`rival_attribution_rc.py` §1 facts (a) and (b), `world.py` l. 1146). Mindset is drawn
  N(0, 1) independent of everything, never updated, and acts only through `attribute()`. The run lasts two school
  years.
- **New measurement (spent seeds 0-4, the lean loop of `rival_attribution_rc.lean` on the full model, N 1,500;
  `diag.py` in the scratch folder; 5 runs):**

  | | day 0 | day 180 | day 360 |
  |---|---|---|---|
  | r(mindset, latent maths level) | .001 [-.049, .050] | .087 [.072, .103] | .109 [.091, .127] |
  | r(mindset, observed maths test) | .026 [-.004, .055] | .068 [.051, .085] | .100 [.085, .114] |
  | between-learner SD of the latent maths level | .020 | .084 | .175 |

  Latent stability across the run is r(day 0, day 360) .032 [-.004, .068]; across year 2 it is .941. **The model's
  day-360 maths level is almost entirely in-run learning.** Learners start with about one-ninth of their end-of-run
  spread, and that start barely predicts the end. This also explains the test's FL2 finding that a static formation
  from entry attainment cannot exceed r .10. So the harness r is close to r(mindset, two years' gain from a common
  start). That is a different estimand from a cross-sectional level r in children with a history.
- **What the source estimand implies for this harness, by two conversions argued from the estimand alone.**
  1. planted arithmetic: a cross-sectional equilibrium r of .19-.21, reached from a fresh start after
     T = 2 years at annual stability .85-.90, gives .035-.078.
  2. The converse, written for this model's structure (end variance about all new; forward-only stationary
     accumulation, 2-year stability a, mindset acting for n two-year periods). The model's in-run r maps to a level r
     of r_model x sqrt(1 - a^2)(1 - a^n)/(1 - a). Children of 8-11 have about n = 2-3 periods of schooling:

     | a | n = 2 | n = 3 | n = 5 | n = inf (equilibrium) |
     |---|---|---|---|---|
     | .6 | .082 [.056, .106] | .100 [.069, .130] | .118 | .128 [.088, .166] |
     | .7 | .078 | .100 | .127 | .152 [.105, .198] |
     | .8 | .069 | .094 [.064, .122] | .129 | .192 [.132, .249] |
     | .9 | .053 | .076 | .114 | .279 [.192, .362] |

  Neither conversion is a band. Both are wide and rest on an unsourced stability and history. Both say the same thing:
  **a forward-only, prior-independent two-year harness cannot be held to the cross-sectional .16-.23.** The band adds
  both the reverse path and the years of accumulation, and the source cannot separate those from the forward effect.
  The model's .064 is what such a harness should read under forward-only accumulation over a short history (conversion
  1; conversion 2 at n 2-3). It reaches the band only under long histories at high stability.
- **Reliability.** It cannot explain the miss and pushes the wrong way. The model's mindset is latent and Sisk's scales
  are about .70-.80, so matching lowers the model reading to I 7.08-7.35 (RESULT.json). Equivalently, it raises the
  band to about [.18, .27].
- **AT4_r and AT5_d.** They are one source: the same paper, Meta-analyses 1 and 2, different study sets (correlational
  vs intervention) and different estimands. They count as one source in any core (UNCERTAINTY-DESIGN 7.1.6), as the
  test already says. This has no bearing on the miss.
- **Selection.** The base was partly selected on AT4 under the old band [.05, .20] (v8f r5). That rejected
  candidates that lowered AT4, so it pushes the base up, not down, and does not explain a low reading.

**Level 1 explains the miss, with the comparison voided.** No defensible band for this statistic comes from this
source. The miss is a lost decision, not a new finding about the model.

## Level 2: simulator statistic

- The key is `patterns.v6b_end` `corr(w.mindset, post)`. Its `post` is `W.test_score(w, W.MATHS)` on the main world
  after school day 360 (`patterns.py` l. 2327, 2368), on all 1,500 learners, and the counted value is the mean over 10
  seeds. It computes what the record says: latent mindset against one observed maths test at the end of two school
  years, concurrent, with no controls. `test_score` has no side effects on the world.
- Field by field against the source: maths test vs mixed measures (Sisk: standardised tests similar, exams lower;
  minor); latent vs self-report (the wrong way, above); concurrent in both. The record's "one simulated year" is two
  school years (noted by).
- **The paired check: the registered path and the lean loop agree.** The lean loop reads r(mindset, post) .100
  [.085, .114] on spent seeds 0-4. `patterns.main` run as `rival_attribution_rc.job` runs it (the registered harness,
  `pmain.py`) reads .098 [.091, .105] on the same seeds (per seed .093 .107 .097 .094 .101). The paired difference is
  -.001 [-.015, .012]. So the harness computes the world's correlation faithfully, and FL1, run on the lean loop,
  applies to the registered path.
- **Not resolved: a seed-set difference.** The counted seeds 148-157 read .064 [.044, .083], with a per-seed SD of
  about .028 back-computed from the printed interval. Spent seeds 0-4 read .098, with a per-seed SD of .006. The Welch
  t is 3.8. Per-seed counted values are not on disk, so this audit cannot say why. Two candidates: (i) sampling,
  together with a spread on 0-4 that is unusually small; (ii) selection. Seeds 0-4 are the spent seeds on which
  earlier candidates were screened, and AT4 served as a harm gate. A base kept for not lowering AT4 there could
  read high on exactly those seeds (a winner's curse). This must not be read as the model "really" being .10. It does
  not touch the verdict: .098 is still far below the band (I about 5).

## Level 3: mapping

- `w.mindset` is the implicit-theory construct, and its sign is right: growth lowers the ability logit (`-MS_W x ms`)
  and raises the effort logit. `post_maths` is maths attainment. The constructs match by name.
- **The concurring mapping point.** The world variable read as "achievement" behaves as a two-year gain from a
  near-uniform start (latent spread .020 to .175, stability .03), whereas the source measured accumulated attainment.
  This is the level-1 mismatch seen from the model's side. It is not a separate cause.

## Level 4: code

- **The claimed path.** `mechanisms.yaml` `attribution-persistence.claim` names "ability attributions of failure lower
  self-concept and effort; quitting after errors". Its rival `mindset-mediator` predicts "AT4 vanishes given
  attributions". The yaml does not claim that AT4_r runs through quitting. path_quit as the PRIMARY Q2 arm was the
  test's framing. path_sc carrying the correlation (+.077) is consistent with the yaml's claim and with
  r(self-concept, post) .759 [.741, .778] here.
- **The wiring of Q_AB** (`quit_chance`, `world.py` l. 2760-2771; `attribute`, l. 2725-2758). The quit logit reads
  `w.last_attr == 1`. `last_attr` is per learner, not per domain. It is set only on attributed outcomes (`free &
  is_short & behav == 0`, l. 2046-2048) and never cleared otherwise. Measured over every maths and verbal quit decision
  (seeds 0-4): of failure reads, .536 [.529, .543] were set by the same attempt, .236 [.232, .240] by an attempt in the
  **other domain**, and .228 [.224, .232] by an earlier attempt in the same domain. Of the ability reads, .690
  [.686, .695] were fresh. So about 30% of Q_AB's applications fire on a stale or cross-domain attribution. That is
  looser than "an ability attribution of this failure raises quitting". It is a wiring defect against the spec's
  wording, but it cannot explain the miss: the whole Q_AB path carries +.003 [-.005, .010].
- **Why the path is small.** path_quit (Q_AB 0) on seeds 0-1 cuts maths quit days by about 11% (65.0 to 57.7,
  70.0 to 62.2). Failure-attempt volume rises by about 1.5-2% (3.48M to 3.53M, 3.49M to 3.56M), and r(mindset, post)
  barely moves (.084/.100 to .101/.099). Mindset does move quitting (r(mindset, quit rate) -.167 [-.188, -.145]), but
  quitting removes too little practice to move maths. That is a parameter or form property of the dose-response from
  quitting to attainment, not a code fault.
- **Records out of date** (not code):
  - `mechanisms.yaml` `current_form` and `certainty.equation` give line numbers 2272-2316. The code is now at
    2725-2771.
  - `code_anchors.yaml` lists `value_units` under attribution-persistence. It is a value-stack helper that sat inside
    the old line range.
  - `performance.passing_targets` lists AT4_r, from the old base-s2 table under the old band.

## Priors against outcomes

| level | prior | outcome |
|---|---|---|
| 1 target | .35 | **yes (lowest)** |
| 2 statistic | .22 | no (the registered path equals the plain world, paired diff -.001; a seed-set difference .064 vs .098 is open and cannot close the gap) |
| 3 mapping | .15 | concurs with 1, not separate |
| 4 code | .08 | defect found (stale `last_attr`), does not explain |
| none of 1-4 | .20 | no |

Secondary priors: same source .40, yes. Band un-disattenuated .30, yes, but it pushes the wrong way and does not
explain. A level-4 defect found .15, yes.

## Proposed next steps

[sealed] Restore in the staged view. AT4_r becomes direction only (sign, fit-band or diagnostic) and leaves the core
   candidates. The fix should be made where the loss happened: `target_uncertainty._staged_band` should not take a
   `band_task` band on a record whose `harness.mismatches` declares contrast or timing (`handling: declared`), or that
   a decision has returned to a sign band (`STAGED_AUDIT_AT4P8`). Add the temporal-scope check asked for to
   PLAYBOOK 4.4.
[sealed] Do not start parameter, form or theory triage on AT4_r's magnitude. No band exists for it.
[sealed] AT4_r becomes a magnitude test only by routes: (a) a design-matched source, prospective and prior-controlled
   in children, with its interval mapped blind; or (b) a harness that runs mindset over a pre-history (or seeds it
   correlated with attainment) and declares the missing reverse path. stands: direction needs an AT5-type
   statistic.
4. Open the Q_AB staleness as a small code item (default-off switch: `last_attr` per domain and cleared on
   non-attributed attempts; byte-identity off). Separately, open the quitting-to-attainment dose question at the
   parameter level, for AT3 rather than AT4.
5. Settle the open seed-set difference (counted .064 with SD .028; spent 0-4 .098 with SD .006). The study should keep
   its per-seed counted values (`runs/counted` is not on disk). If the cause is selection on spent seeds 0-4, every
   spent-seed diagnostic of AT4 reads high and should say so.

## Proposed mechanisms.yaml text (not applied)

```yaml
# attribution-persistence
current_form: attribute world.py 2725-2758; quit_chance 2760-2771; helplessness decay (school_day, w.helpless *= HELP_DECAY)
# performance.passing_targets: drop AT4_r (passed only under the retired band [[sealed], [sealed]]); misses: add
#   {target: AT4_r, level: target, note: "staged band [[sealed],[sealed]] is a cross-sectional level r; harness is a 2-year,
#    prior-independent forward accumulation (out/audit/at4r-miss-audit-2026-11-12.md); comparison voided"}
# open item: "Q_AB reads a per-learner last_attr that is stale or cross-domain on ~30% of ability reads (audit 12 Nov);
#   inside the model AT4_r runs through self-concept/avoidance/effort (path_sc), not quitting (path_quit [sealed])"
```

And `code_anchors.yaml`: remove the `value_units` anchor from attribution-persistence.

## Files

- This audit; `out/ledger/prior-at4r-miss-audit.json`.
- Diagnostics (spent seeds 0-4; 12 runs, about 2.6 core-hours at nice 19): the scripts and per-run JSON are in
  `out/audit/at4r-miss-audit-2026-11-12/` (`diag.py`: lean loop, full and path_quit; `pmain.py`: the registered path).
  The scripts were run from a worktree at /dev/shm/wt-at4audit, whose path they hard-code.
