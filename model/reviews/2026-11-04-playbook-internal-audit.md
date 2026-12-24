# Audit of the whole-learner simulator's discovery process, from its own records (4 Nov 2026)

Scope: `model` (WM). Read: PROCESS.md (all of it, including §23, added at 14:11 UTC while this
audit was running), the discovery ledger (`out/ledger/discoveries-retro.ndjson`, 164 rows, and `discoveries.ndjson`,
120 rows; `discovery_ledger.py --summary`), the decision log (`the earlier decision log (not in this repository)`,–; `roles.py`,
`roles.py --check`), a working note not in this repository, STATUS.md, TRIAGE-LOG.md, mechanisms.yaml, constants.yaml (through
`constants_registry.py --check/--flags`), targets.py, target-ages.json and target_ages.py, score.py, checks.py, the
reviews/ folder (155 entries listed; sampled: AT4 blind target review, off-age batch 1 adversary, value-form design note,
memory read `out/audit/memory-value-stack.md`, REVIEWER-BRIEF, panel LEDGER, the v8f correction-sequence review),
traces/ (sampled: `v8fh_refit.md`, `v8faf_fit.md`), `.githooks/pre-commit`, and the
retention-floor study README (for the exposure-gate lesson). Nothing under the programme's private research folder or
`a separate study` was opened. Nothing was edited or committed.

**Entry ids.** Ledger rows carry no id field (the docstring's `led_to` "id of a later entry" is free text in all 44
rows that use it). Below, `X###` is the 0-based line of `discoveries-retro.ndjson` and `D###` the 0-based line of
`discoveries.ndjson`. Decision ids are the log's own (`R####`).

**Classification caveat.** Section 2's counts are this auditor's classification of all 284 ledger rows by primary root
cause (one class each). It is a judgement from the one-line findings plus their evidence paths, not a coding with a
second rater; treat the counts as ±10%.

---

## 0. Headline numbers

| Record | Count |
|---|---|
| Ledger rows | 284 (197 flagged `retrospective`, 69%; 157 with `cost_min` 0 or absent) |
| Effects | redirected 108, error-caught-before-run 60, target-corrected 40, record-corrected 29, no-change 21, mechanism-adopted 13, unblocked 13 |
| Actions | accepted 275, pending 7, partial 2, **rejected 0** |
| Reach | local 187, cross-cutting 50, tweak 25, hill-switch 20, none 2 |
| Gain score | 2,390 total; hill switches 40%; retrospective rows 72% |
| Recorded cost | 5,139 minutes, 4,282 runs (wind tunnel 2,620 of the runs) |
| Decision log | 86 events: 34 role, 52 decision; 78 set, 8 supersede, 0 retract; decided by David 26, review 22, agent 22, blind target review 11, audit 5 |
| Constants registry | 363 entries: judgement 236, structural 80, fitted 34, sourced 13; 354 `unverified`, 9 re-derived; flags: unsourced 226, load-bearing 17, off-age-band 11, edge-fit 9, wrong-quantity 7, fitted-to-restated-band 7 |
| Targets | `patterns.BANDS` 96; `targets.current()` 106; live (`bands()`) 73, excluded 33; CORRECTED 9, STAT_IN_DOUBT 11, TARGET_IN_DOUBT 10; plus V8F_CALIB 14, V8F_SC_ROWS 9, V8F_RE_ROWS 3; staged off-age batches 1–2 (41 rows, not applied) |
| Target ages | 105 keys: OFF 47, PART 46, ON 12; provenance repo 69, verified 31, ext 5 |
| mechanisms.yaml | 9 mechanisms: 8 `proposed`, 1 `screened`; `tests_run` empty on 7 |
| Value line (v8e–v8g, V8F_AF) | 97 ledger rows (34%), 3,354 of 5,139 recorded minutes (65%), 1,080 runs; 6 counted batches on seeds 32–61, none adopted |

All mechanised checks run here pass: `roles.py --check` ("code and log agree"), `constants_registry.py --check`
(363 entries, 0 problems), `target_ages.py --check` (0 verdict keys without an age), `doc_sync.py --check` (0 stale),
`--check` (0 missing).

---

## 1. The stages as practised

PROCESS.md draws one line: find → diagnose → literature → hypothesis → pre-checks → draft → review → implement →
calibrate → test → adopt → write up → retrospective. The records show two loops, not one, and a set of gates that
PROCESS added piecemeal (§13 rules 8, 8b, 8c, 9; §15–§23) but never re-drew into the diagram.

### Loop A: the target and harness loop (no model change)
Most of the gain comes from here (section 3).

| Stage | Inputs | Outputs (artefacts) | Who or what decides |
|---|---|---|---|
| A1. Notice | a failing or fragile pattern in STATUS/DIAGNOSTICITY, a candidate's block, an implausible number, David's question | a working note not in this repository item; TRIAGE-LOG line | orchestrator |
| A2. Classify (§13 table) | the failure | TRIAGE-LOG class (not a real miss, wrong target, settings, form, conflation, heterogeneity, source as product, missing, surplus) | orchestrator; the log shows the class is often revised after the first tool (e.g. C4: conflation → heterogeneity → format → harness, TRIAGE-LOG 2–3 Nov) |
| A3. Memory read (8b) and, from 4 Nov, data-expert read (§23) | topic | MEMORY.md or `## Memory read` section; `out/audit/*.md` | repo-memory agent; the programme board's memory_gate.py (not in this repository) only for new corpus-study folders |
| A4. Target / harness check | band source, harness code, strand | blind target review (`reviews/*blind*`), measurement check (`out/audit/`, `traces/`), structural review (`reviews/structural/`), off-age batch | blind reviewer or orchestrator; adversary (8c) when structure or maths |
| A5. Adversary pass | review text | `reviews/*adversary*` (16 files) | cross-model, advisory; checked against code. It overruled the same-family reviewer twice (LC_rho band, N2_bottom; TG/T1 "reversals") |
| A6. Decide the role | review + adversary | `roles.py --add` event (corrected-band, in-doubt, report-only, not-credited, staged); code sets edited (`targets.CORRECTED`, `STAT_IN_DOUBT`, `score.NOT_CREDITED`) | computed: `needs_david()` flags candidate-prompted loosening and foundation changes; else the decider's authority. David decided 26 of 86 events |
| A7. Apply | event | prospective from the next registration; past verdicts unchanged (score_<v>.py pins) | rule (§10 corrections) |

### Loop B: the mechanism loop

| Stage | Inputs | Outputs | Who decides |
|---|---|---|---|
| B1. Diagnose | failing statistic | trace on spent seeds (`traces/*.py` + `.md`/`.txt`), ablation (`out/audit/c2-ablations.txt`), algebra | orchestrator |
| B2. Literature | gap | strand `a literature note##.md` (K36–K59 cited in the ledger) | orchestrator / literature agent |
| B3. Stub / design note | diagnosis + strand + memory read | `reviews/*-design-note.md`, `*-stub.md`, counted-test stub committed alone (§10, v8e4 rule) | orchestrator |
| B4. Feasibility (rule 8) | committed outputs | PREREGISTRATION "rule 8" paragraph; `out/audit/*.md` | orchestrator; 13 ledger rows, 8 caught before a run |
| B5. Design review + adversary | stub | `reviews/*-review.md`, `*-adversary-*.md` | same-family reviewer (REVIEWER-BRIEF checklist, 25 items) + cross-model adversary |
| B6. Implement behind a switch | design | world.py switch default off; `checks.py` class with byte-identity test (e.g. V8FAF: 791/791, 3957/3957; EXT_ALL_ROUTES 421/421); constants.yaml entry; mechanisms.yaml entry; doc-sync stamp | orchestrator; `checks.py`, `constants_registry.py --check` |
| B7. Fit by pre-stated rule (19b) | switch | fit rule written into `traces/*_fit.md` before the runs; decision event (decided_by agent) | orchestrator; reviewed afterwards |
| B8. Screen on spent seeds | fitted stack | GO / NO-GO (`out/audit/*-screen.txt`, `*-RESULT.txt`) under the gated harm rule | `score.py` |
| B9. Registration | screen | `reviews/*-registration.md`, `score_<v>.py`, job script, diff review(s), PRIOR row in the ledger (D053, D055, D059, D076) | reviewer READY; prior recorded |
| B10. Counted batch on fresh seeds | registration | `out/<v>-RESULT.md/json` | `score.py` |
| B11. Verdict | result | decision event (decided_by review), PREREGISTRATION section | the registered rule; David for foundation follow-ups |
| B12. Write up | verdict | PREREGISTRATION (done every time), QUEUE (done), STATUS (stale), README (stale), (stale), page/model.html (doc_sync) | — |
| B13. Retrospective | errors | PROCESS §12 log table (last row 1 Nov), PROCESS rules, ledger | orchestrator |

### What practice adds or drops relative to the diagram
- **Added stages:** triage classification (§13), memory read (8b) and data-expert read (§23), rule-8 feasibility,
  cross-model adversary (8c), pre-escalation review (9), screen GO/NO-GO before registration, prior recording,
  decision-log event, provisional adoption plus a confirmation batch, constants/mechanisms/doc-sync updates.
  The diagram in PROCESS has none of them.
- **Dropped or decayed stages:** the write-up. STATUS.md was last regenerated 3 Nov 06:46 UTC and still says "r5 in
  preparation … Seeds 32–36 unspent", while 30 counted seeds (32–61) and six batches have since been spent.
  the programme board's history.json (not in this repository)'s last whole-model entry is 2026-11-01, though repo CLAUDE.md requires an entry per study.
  README was last changed 2 Nov and has no v8g. The §12 retrospective table stops at 1 Nov (c4e), while 3–4 Nov
  produced the H-match, edge-fit, harm-null, memory-gate and gate-threshold lessons, which went into new PROCESS
  sections instead.
- **Diagnose-before-search** (§13 rule 1) is practised from 2 Nov on. Before that, HM studies pc and pd spent about
  1,000 runs (X132, X138; TRIAGE-LOG line 1).

---

## 2. Taxonomy of misses, by root cause (all 284 ledger rows)

| Class | n | Before a run | Most common finder | Examples |
|---|---|---|---|---|
| **Target wrong** | **34** | 3 | blind target review, literature, measurement check | |
| — age | 11 | 0 | blind target review (4), literature (3) | D051: 48 of 105 band keys from sources outside ages 8–11. D039/D050: DC4's re-stated band was age 14–15 on grades, applied to an age-10 model. X111: the value-stability row was a two-year latent path at ages 7–8 (K40). |
| — statistic / estimator mismatch | 10 | 1 | measurement check (5) | X031: C4 is Eedi's S = 1 − 3·s3, not the share on the misconception option (every harness was wrong). X055: P13's band came from Cooper 1996's raw-test-date estimator (K15). D110: TIMSS prints r(liking, maths) .21 on near error-free achievement. |
| — source / design mismatch | 7 | 1 | repo-memory, literature | X005: P7b target misattributed. X105: whether value or expectancy drives choice differs by sample (K37; CH2 dropped). X148: FRAG and c4m both failed on an unsized gradient. |
| — band derivation / joint feasibility | 6 | 1 | review, blind review | X071: PS1 and PS2 bands nearly infeasible together (a partition identity). X074: Conway's false-alarm rate recoverable (~.26), so LB_ratio_k failed across the source's whole FA range. D034: the AT4 band .05–.20 is unsourced for the harness (children r .19, latent ~.22). X066: KP-a's band was passed by the null (0/360 → ~360/360). |
| **Harness / instrument wrong** | **42** | 9 | measurement check, same-family review | |
| — estimand / design | 26 | 5 | measurement check (10), review (8) | X051: DC3 is a regression on noisy correlated tests, not an update weight. X073: G1 correlated true goals where the source used early self-reports. D010/D015: summer true scores must be expected scores on the taught form, and day-0 SD .04 makes spring-SD statistics incommensurable. D111: value→ach .077 is mostly pre/post-test measurement error. X128: right-reason audit, 5 of 23 carried patterns not credited. |
| — scoring / decision rule | 11 | 3 | measurement check, review, candidate run | D038: the H-match rule fails 70–80% of the time when H does nothing. D062/D064: the count harm rule false-alarms ~.26 per batch paired; 9 of 20 base-vs-base pairs "harm". X044: a raw pass count overstates the evidence (3 of 58 patterns diagnostic). |
| — reliability / noise | 3 | 0 | | X010: P9's item draw swung d from .08 to .74 between seeds. X130: single-seed HM round 2 failed the emulator gate; S1 unsafe in the wind tunnel. D109: r(value, pre) at source reliabilities .290 vs .31. |
| — sentinel / parse / key | 2 | 1 | measurement check, implausible number | X137: 14 HM runs crashed in kp_term_pooled while the job log showed no error. D041: the Z1 edge rule read the old test keys while its pass rule read the `_unit` keys. (D049, the inert w_B grid, is the same shape; classed as code.) |
| **Code wrong** | **16** | 7 | same-family review (10) | X067: a disengaged guess scored .25 on constructed response too (guess-floor bug). X103/X110: copied, guessed and gamed attempts were booked as retrievals and set `miserr`. X107: v8e2 rescaled value but gaming and effort read raw value (VALUE_UNITS). D049: the w_B re-fit screen was void (V8F never reads V8E2_WB) and neither orchestrator nor reviewer caught it. D046: job syntax error found in the c1 review. |
| **Arithmetic / derivation / built-in** | **21** | 14 | same-family review (8), adversary (6) | X047: v7t's premise ran the wrong way at the self-concept fixed point. X121: c4e assumed production noise cancels in the difference. D097: the memory-trio floor sat above the peak when peak < θ0. D042: the K40 φ derivation was a three-part fit stated as two-part. D119: κ sized to the gross TIMSS slope overshoots, because the form already rises +.016 a year. D003/D029: tests built in by construction (SU5 sign; P4 reversal by route definition). |
| **Parameter (calibration)** | **27** | 3 | candidate run (9), trace (9) | D057: v8g c1 failed on TE1 because b_I was the smallest passing value (edge fit by rule). X096/X100/X104: k_β at 0, then one step from 0; w_B at its upper bound (v8e2–v8e4 each blocked by a range edge). X132/X138: HM pc/pd, every confirmed point at a box bound or harming a credited pattern. |
| **Form (mechanism shape)** | **77** | 9 | candidate run (29), trace (20) | X037: item recall was a fresh coin flip per attempt (v7p–v7p3). X084/X088: value copied attainment (r .73), so C4, LA and EE1 passed for the wrong reason. D108: no constant achievement weight on a current input reaches r(value, pre) .21 with ach→value in band (cross-lag identity). D112: no V8F_H qualifies. |
| **Theory (rival mechanism)** | **7** | 0 | data study (3), trace (2) | D085: Eedi forward reinforcement NOT LINK-SPECIFIC (−.020 vs −.014 unrelated). D089: G2 hypothesis falsified (value is a common cause of gaming and post). D113: slow occasion-part rival contradicted by VS6. D116/D117: TIMSS rules out the reliability rival R4. D068: no current target discriminates coupling from a common cause. |
| **Data / positivity** | **12** | 5 | data study (7), repo-memory (3) | X094: the Eedi M4 holdout synthetic floor failed. D073: the Eedi forward pairs were not prerequisite pairs, so the study could not test its question. D103/D104: Junyi and ASSISTments answer-display fields undocumented. D106/D107: P3 UNANSWERABLE on both corpora under the pre-stated exposure gate. |
| **Process slip** | **20** | 10 | same-family review (10), David (4) | X085/X102: exploration computed a counted test; counted tests went into the draft a third time. X115: v8e6's four corrections all relaxed toward the candidate. D074: rule 8b skipped a second time. D063: 31 entries labelled 4 Nov re-dated (UTC after midnight). D021/D069/D092/D094/D095: the model page drifted from the code. C4's not-credited was logged as "prompted by triage" when it was prompted by the value series. |
| Not a miss | 28 | — | | priors (5 PRIOR rows logged as `candidate-run`/`no-change`), successful screens, David's rulings |

From the decision log, the same picture holds. 34 role events changed what counts: corrected-band 9 (+1 superseded),
in-doubt 11, not-credited 8, report-only 6. Thirteen more decisions re-stated or staged bands: AT4 (–40), DC rows
(–33), r(value, pre) (–72), off-age batches (–78, 41 rows), value-to-ach. So about 60%
of logged role and band decisions are target or harness corrections, not model changes.

**What the misses look like in aggregate.** Form is the largest class (77), but it is also the class the loop is
built to produce. Every candidate run that fails reads as "form". The targets and harnesses that judge the model
account for 76 rows (34 target + 42 harness), and most of the 20 hill switches sit there: X043, X063, X128, X161,
D015, D062 and D064 are target or instrument rows, against no candidate-run row (D081: "candidate runs 0 hill
switches in 514 runs").

---

## 3. Which checks found which misses: yield, cost, false alarms

### Yield as the ledger reports it, and as it is once retrospective rows are removed

| Source | `--summary` gain/h (all rows) | gain/h, non-retro rows only (n) | Main classes found |
|---|---|---|---|
| blind-target-review | 160.3 | 63.9 (5) | target age/statistic/band |
| repo-memory | 77.3 | 52.2 (6) | prior work, data design, target source |
| david | 72.1 | 46.8 (6) | rules, scope, page drift |
| same-family-review | 115.7 | 29.2 (8) | code, arithmetic, process slips, scoring rules |
| measurement-check | 60.6 | 23.5 (14) | harness estimand, statistic, scoring rule |
| literature-strand | 29.8 | 9.8 (6) | target source/age, missing mechanisms |
| ablation-consolidation | 38.2 | 6.1 (2) | surplus/form |
| data-study | 7.4 | 4.7 (7) | rivals, positivity |
| candidate-run | 9.9 | 3.9 (11) | form, parameter |
| diagnostic-trace | 13.8 | 3.5 (20) | form, parameter |
| adversary | 45.4 | 9.0 (1) | arithmetic, built-in tests |
| rule-8-feasibility | 12.8 | — (all retro) | parameter reach, arithmetic |
| wind-tunnel | n/a (0 min) | — | parameter |

**The ledger's yield table is biased, and strategy reads it** (§16; the overnight plan, D099). 69% of rows are
retrospective, with priors reconstructed after the outcome was known (hindsight lowers `prior_p` and raises
surprise). 157 rows carry no cost. Retrospective rows hold 72% of the gain score. A source whose findings are mostly
reconstructed therefore gets gain with no minutes: same-family review shows 116/h overall but 29/h on recorded
rows; blind target review 160 vs 64. The ranking survives the correction (target and memory checks > reviews >
measurement > literature > data, candidate runs and traces), but the gaps shrink by a factor of 2–4. Two more
biases:
- **Priors cluster at round numbers.** 41 of the 87 non-retro rows have `prior_p` .5. Only the five PRIOR rows show
  a prior recorded before the run.
- **Adversary and review costs count the model call** (3 min each), not the checking against code that PROCESS 8c
  requires.

### Cheapest check per miss kind (median cost of rows that found it, rows with a cost)
- Target age / statistic / band: blind target review, 3–14 min, 0 runs; adversary 3 min.
- Harness estimand: measurement check 35 min, 0 runs; trace 20 min, 4 runs.
- Scoring rule: measurement check 20 min, 0 runs. A candidate batch finding the same thing costs 110 min and 35 runs.
- Code: adversary 3 min; same-family review 15 min.
- Arithmetic / built-in: adversary 3 min; same-family review 30 min.
- Parameter reach: rule-8 feasibility 30 min, 15 runs; trace 60 min, 10 runs. A counted batch costs 220 min and 45 runs.
- Form: pre-escalation 5 min; trace 30 min, 5 runs; candidate batch 140 min, 35 runs.
- Rival: data study 30 min (TIMSS microdata 20 min; Eedi forward 300 min); trace 33 min.
- Data positivity: repo-memory 10 min; data study 20 min.

### False-alarm rates, where measured
- Count harm rule: paired false alarm ~.26 per batch (D064); 9 of 20 base-vs-base pairs (D062). Over the six v8f/v8g
  batches that implies P(at least one false alarm) ≈ 1 − .74⁶ ≈ .84.
- H-match rule 3: 70–80% when H does nothing (D038). Gated replacement ~0–.05; k 1.5 worst case .107.
- Gated harm rule: ~.04–.05 at k 2, power ~.5 at 2 SD and ~.96–.98 at 3 SD (D064, D070).
- Exposure gate (P3): no false-alarm rate. Its thresholds were never calibrated (section 4).
- **Reviews and adversary: not measurable from the ledger.** It records 0 rejected findings of 284. Either every
  objection was accepted, or rejected objections are not logged. The adversary files say "advisory … checked against
  the code"; the outcome of that check is not a ledger row. §10b requires no-change rows but not rejected-objection
  rows.

---

## 4. Recurring failure modes and the rules they prompted

| Failure mode (recurrences) | Rule | Mechanised? |
|---|---|---|
| A null that cannot see the effect (X066 KP-a null passes; X094 Eedi floor; forward floor) | null first (§5.1); synthetic floor (repo CLAUDE.md, DATASETS.md) | partly: `score.counted_rule(use_null=True)`; floors are per-study code |
| Tests implied by calibration or construction (X048, X049, X050, D003, D029, X142) | degrees-of-freedom count (§4), null first, REVIEWER-BRIEF 8–10 | no (review checklist) |
| Exploration spends counted statistics (X085, X102, "third time") | counted-test stub committed alone; exploration must not compute counted statistics (§10) | partly: FORBIDDEN asserts in exploration scripts; the git order is checked by the reviewer (checklist 11), not by code |
| Seed-shopping (X056 v7w4; the v8f r5→r6→r7 sequence, flagged by `reviews/2026-11-03-v8f-correction-sequence-review.md` §3) | re-test once, pooled (§10); provisional adoption plus confirmation; no rule-only redrafts | no. Seeds are allocated by decision events; no check refuses a second registration of the same candidate on fresh seeds alone |
| Corrections prompted by a candidate relaxing toward it (X115 v8e6; v8f #3–#5) | §10 "corrections … do not serve that candidate"; `needs_david` | partly: `needs_david` is computed, but `prompted_by` is self-declared (mis-declared, fixed by), and PENDING / NOT_ADOPTED are hand-kept sets |
| Edge fits (v8e–v8e4 range edges; D057 TE1 at its floor; c3's r(value, pre) .321 vs .32; c_A .27 edge on both sides) | range-edge rule, near-null rule (§10), centre rule (§20 rule 2) | partly: `edge-fit` flag in constants.yaml (9); the chooser now refuses an inert grid (D049); centre-aim is in the fit-rule text, not checked |
| Harm rule coin-flips (five v8f/v8g failures, each on a different marginal pattern: D033, D036, D057, D061, D080) | harm-rule null; gated rule (–) | yes: `score.py --selftest` (mutants), `harm_mode="gated"`, pooled 25-seed reference. But REVIEWER-BRIEF item 18 ("no-harm error rates at the seed count") existed from 1 Nov, and the null was first run after the fifth failure |
| Byte-identity of switches off | §8; `checks.py` Regressions and per-switch classes | yes (`checks.py`, SLOW=1), e.g. V8FAF 791/791 |
| One rule in one place (format formulas written four times) | §"One rule in one place" | yes: `checks.py FORMAT_FORMULA` token scan; `Targets.test_tools_read_one_source` |
| Targets read from the wrong list (X065: HM scored the bands as first registered) | `targets.py` is the one source | yes: `checks.py Targets` |
| Memory not consulted (3 Nov twice: item-type coding; D074 Eedi forward study) | §13 rule 8b, made mechanical | partly: the programme board's memory_gate.py (not in this repository) skips every `a separate study` folder (where stubs and candidates live), checks only that MEMORY.md exists (not that it predates the design), and keys on the git first-commit date |
| Serial data discovery; uncalibrated gate thresholds (4 Nov: the 30 s / 90% exposure bar set with nothing to calibrate it, failing in the same shape on ASSISTments 2012-13 at 85.0% and EDM Cup at 81.7%; two corpora spent for P3) | §23 (data expert, atlas, field status, gate thresholds from a pilot or documentation) | no: agent brief and the maintainer's dataset index; no check that a gate names its threshold source |
| Dates (UTC vs Denver; D063, PROCESS §17) | Denver date | yes: `check_date` in both ledgers |
| Docs drift from code (D021, D069, D092, D094, D095) | §14 doc-sync | yes for listed anchors (`doc_sync.py --check`, warns in pre-commit). 13 default-off flags have no document entry, by design |
| Constants of unknown provenance (D060, D065) | §20 registry, independent re-derivation | registry presence and value: yes. Re-derivation: 9 of 363 done; `verified_by` cannot be set by the check |
| Rivals untested (D068) | §21 mechanisms.yaml | **no checker exists.** PROCESS says "checked like the constants registry", but only world.py names the file; 8 of 9 entries are `proposed` and 7 have empty `tests_run` |
| Pass for the wrong reason (C4, KP-b, EE1, G3, LA) | right-reason audit (§10), NOT_CREDITED | the set is checked against the log; the audit itself is periodic, not mechanised |
| Stale outputs read as current (TRIAGE-LOG 4 Nov reference self-check; repo CLAUDE.md "artefact that parses") | delete stale outputs before a check | no |

Rules that exist only as text (the reviewer checks them, or nobody does): degrees-of-freedom count; design match per
counted test; joint feasibility of bands; prediction under the exact rule (rule 8b); review-before-escalation (rule
9); never idle on a pending decision (§18, §22, run by the heartbeat checking `ps`); re-test pooling; "every
mechanism names its rivals"; field-status gating (§23.3); write-up obligations (STATUS, README).

---

## 5. Where time was lost

1. **The v8e/v8f/v8g value line.** Sixteen attempts from 31 Oct to 4 Nov: v8e, v8e2–v8e6, v8f screen, v8f r3, r5,
   r6, r7, v8g c1, c2, c3, then V8F_AF rounds 1–2. None adopted (r7 was provisional, then superseded by).
   That is 97 ledger rows, ~3,350 recorded minutes (65% of all recorded minutes) and 1,080 runs. The six counted
   batches alone (D033, D036, D039, D057, D061, D080) cost ~985 min, 255 runs and 30 fresh seeds (32–61). Each
   failed on a different single marginal row or pattern: AT4, AT5/G2, DC4, TE1, AT5, G2 plus r(value, pre) by .001.
   - **Root causes, in order of cost:** (a) a harm rule near a coin flip for 3/5-carried patterns. It was knowable
     from REVIEWER-BRIEF item 18 before r5 and was measured only after c2 (D062). (b) Fit rules that placed rows at
     band edges ("smallest passing value", D057; first-in-band σ, τ, D065). (c) Bands transferred from other ages
     (DC4 age 14–15, D039/D050; TE1 age 15) and re-stated mid-line. (d) The value form itself: D108 and the design
     note's cross-lag identity show that no constant weight on a current input can meet both value rows. That is
     the §13 "form" signal (two statistics trading in a fixed ratio), visible from onward and arguably from
     v8e2 (X096–X098).
   - **The line was judged hill-climbing by its own memory read (D081) only after c3.** The correction-sequence
     review (3 Nov) found that 6 of 7 blocks were resolved by changing a rule, and that r7 re-tested r6 on fresh
     seeds alone.
2. **History matching before diagnosis.** Studies pb, pc and pd (X130, X132, X138): about 1,750 wind-tunnel runs, and
   ~1,000 of them "found no setting and did not say why" (TRIAGE-LOG line 1). A 10-run coupling trace found the block
   (X146).
3. **C4 serial redesigns.** FRAG/c4e, c4f, c4m, c4m r2, C4o, C4r (X121–X127, X151, X157): six stubs and two screens.
   C4 ended "parked as a disclosed miss" (TRIAGE-LOG 3 Nov). The heterogeneity finding (X149, X150) arrived after
   four of them.
4. **Serial data discovery for P3** (§23 preamble). Junyi → ASSISTments 2012-13 → EDM Cup → ASSISTments Longitudinal,
   one at a time overnight (D101–D107). Two corpora were spent under an uncalibrated bar, and the last option is
   waiting on David (QUEUE FOR DAVID).
5. **Memory trio stalls.** M1F → M1G → M1S → summer_use → trio design → adversary → re-review (D003–D026, D056, D088,
   D097, D098). This was blocked correctly, but the summer instrument had to be rebuilt twice
   (D010, D011, D015, D017).
6. **Rework and re-derivation.** The guess / miserr defect was fixed in three passes (X067, X095, X110). Calibration
   rows inherited from defects were re-fitted (`fitted-to-restated-band` ×7). C4's statistic was retracted after
   v7e (X023, X031). The value-stack units defect ran through two candidates (X107). The w_B grid was inert (D049).
   Off-age bands were re-reviewed in batches only after six counted batches had been scored on them.
7. **Waiting and machine loss.** Container reclaims killed detached jobs (PROCESS §9: three on 1–2 Nov; HM pc at
   252/360), a "lost restart" (TRIAGE-LOG 3 Nov), and waiters that waited on themselves for two hours (§9). Questions
   to David blocked counted work several times (r5 DC rows, AT4, H-match, harm rule). §18/§19/§19b were written on
   3 Nov to stop that.

---

## 6. How targets are identified, sourced, age-checked, classified and mapped

**Identified.** From literature strands (K## patterns tables), registered per version in PREREGISTRATION and copied
into `patterns.BANDS` ("copied from [PREREGISTRATION.md](../PREREGISTRATION.md)"). Value-line rows sit separately in `targets.V8F_CALIB`,
`V8F_SC_ROWS` and `V8F_RE_ROWS`. Re-statements go through blind target reviews and decision events. Data-derived
targets are newer (PISA/HSLS X131, Eedi C4 X153, TIMSS age slope).

**Sourced.** There is no per-band source field in `targets.py`. The source lives in PREREGISTRATION prose, the
strands, code comments on CORRECTED entries, and `target-ages.json` (`source` text). target-ages.json was compiled by
the repo-memory agent: 69 entries rest on a repo file's text, 31 were verified against sources (34 checked: 27
confirmed, 2 match codes and 6 age texts corrected, D066), and 5 are known only to the agent (`ext`).

**Age-checked.** `target-ages.json`: OFF 47, PART 46, ON 12 of 105 keys. `target_ages.py --check` verifies only that
every verdict key has an entry, not that the age is right. Step 2 (reading each band at its source's age) is
not built. The off-age blind reviews are staged, not applied, so the current verdicts still read 47
off-age bands. In batch 2 no row was validated; nine are "disclosed transfers".

**Classified.** Shape is implicit in tuple bounds: two-sided 80, lower-only 19, upper-only 6, sign-only (0, ∞) 1
(AT4_r), plus several one-sided ±[sealed] bands that act as sign checks (TK_trap, PH_*, LD_high, M3_right_hub), and 9
ordering checks in `score.ORDERINGS`. Roles are recorded by role events and code sets: counted, calibration (V8F_*,
P2 self-concept), report-only, in-doubt, corrected-band, not-credited, staged. **There is no target type for a
distribution or a function.** The §13 "collapsed heterogeneity" class and rule 7 ("ask whether it should be one
number") have no target-side representation. The first function-of-age target, the TIMSS slope, entered as a
fitted calibration row, which spends it.

**Mapped to harness statistics.** The mapping (same age, outcome, unit, contrast, statistic, latent or observed,
reliability) is argued in prose in each blind review and in REVIEWER-BRIEF items 2–4. No record says, per band, what
conversion was applied. The gaps this left are all in the ledger: the AT4 band (D034), DC rows (grades vs tests,
X161), r(value, pre) (latent vs observed and reliability, D109/D110), G2_partial (pre only vs pre + general
achievement, D081/D083), LC_rho (Pearson with p-correct vs Spearman on logit difficulty) and KP-b/c (densities
as properties of an item set).

**The adversary's source-to-harness mapping proposal (QUEUE FOR DAVID)** is the missing record. It proposes a
`mapping` block per band in target-ages.json (age, outcome, unit, contrast, statistic, conversion), with any band
lacking one labelled provisional in every result. The evidence supports it:
- 34 target-class and 26 harness-estimand ledger rows were found one at a time by reviews.
- 41 off-age rows had to be re-read in batches.
- The value line's failures were partly on unmapped bands.

What it would need to be checkable: a closed vocabulary for `statistic` and `estimand`, a required `conversion`
(none / stated formula) and `reliability_basis`, and `target_ages.py --check` failing on a counted band without a
mapping. That would make the target side as mechanised as constants.yaml is.

---

## 7. How downstream effects are tracked, and how pruning happens

**Downstream effects.**
- **Harm rule.** Each candidate and arm is judged on every carried, credited pattern (`score.judge` / `judge_gated`).
  The gated rule reads every statistic a pass rule reads, uses a pooled 25-seed reference for the carried list and
  SDs, falls back to counts for P11, and leaves failing and not-credited patterns out of any veto. The standard harm
  table (pattern × arm) goes into every RESULT. Consequence: patterns carried on fewer than half the pooled seeds
  (AT5, N2, LC under the pooled reference, D070) are no longer judged at all.
- **Pattern screens** on spent seeds before registration: GO/NO-GO against all patterns (X119, X134, D024, D025),
  ablation screens (D067, D077), and LARGE_MOVE_SD = 5 report-only flags.
- **Internal-state checks.** The fan ablation (X080) and value-ladder (D087) read latent correlations against
  sourced sizes. This is a rule (§13 rule 2) but not a standing screen.
- **Not tracked mechanically:** how calibration rows and constants depend on one another. One change ripples into
  others: ψ → ach→value (D045); memory constants → value and misconception rows (D077); the guess fix → G2 (X110).
  Each such link was found by a trace. constants.yaml has a `drives` field, but nothing checks it against runs.

**Pruning targets.** Targets leave the count by role events: report-only, in-doubt, not-credited, staged
report-only, or restated. Of 106 current bands, 33 are excluded from live targets. Six DC rows and 41 staged
off-age rows are on the way out. The prospective rule (past verdicts stand, `score_<v>.py` pins) and `needs_david()`
govern this.

The pruning runs one way. Almost every target event loosens: in-doubt, report-only, sign-only. Exceptions are rare:
the r(value, pre) re-statement tightened, and the LC_rho sign was newly carried. The correction-sequence
review saw the same pattern for v8f (both tightenings that bit were later relaxed). As report-only grows, fewer
counted tests discriminate anything. Only G3 is "credited and diagnostic" (STATUS), and the passing set "constrains
little" (§10 strategy notes). Nothing tracks the count of discriminating, counted, age-matched tests as a metric
the process must not shrink.

**Pruning model elements.** These follow the parsimony classes (`out/PARSIMONY.md`: 6 needed, 6
calibration-supported, 7 unconstrained, X141) and a tested removal stub (§13 table "Surplus mechanism"). Cases:
- S1, task-class growth: removed on scope (X142).
- S2, day-level state: removal withdrawn because it was not inert (X144).
- Ablations showing memory constants are not inert (D067).
- SP_FAIL kept and disclosed as a compensating constant.

Constants flagged `inert-on-stack` (3), `inert` (1) and `superseded` (3) in constants.yaml are pruning candidates
with no scheduled removal. mechanisms.yaml has a `rejected` status that no entry uses.

---

## 8. Recommendations (process only; for the coordinator)

1. **Correct the ledger's yield table.** Report gain/h on non-retrospective rows separately. Require `prior_p` to be
   recorded before the check (a PRIOR row, as for candidates). Log rejected objections as rows with action
   `rejected`, so that false-alarm rates of reviews and the adversary become computable.
2. **Make the source-to-harness mapping a required record** (the adversary's proposal), with a checker. It addresses
   the largest class of non-form misses.
3. **Add a checker for mechanisms.yaml** (rivals named, discriminating test or "cannot", tests_run filled at
   registration), as PROCESS §21 already claims.
4. **Mechanise the harm-rule and gate calibration.** No rule or gate threshold enters a registration or data study
   without a recorded null false-alarm rate and a named calibration source (REVIEWER-BRIEF 18; PROCESS §23.3).
5. **Extend memory_gate** to stubs and registrations under `model/reviews/`. Check that the
   memory read's commit predates the design's.
6. **Add a convergence stop rule for a candidate line.** After N counted batches failing on different single
   marginal rows (here 3 would have saved ~3 batches), the next step is a harness/target null and a form
   diagnosis, not a redraft. does this by ruling; make it a rule.
7. **Restore the write-up obligations or retire them explicitly:** STATUS regeneration with each verdict,
   entries per registration, and the §12 retrospective table.
8. **Track the number of counted, credited, age-matched, discriminating tests** as a headline beside pass counts, so
   that one-way pruning is visible.
