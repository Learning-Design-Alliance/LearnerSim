<!-- Generated from the fix queue (a working note not in this repository section 0, read 16 Nov 2026); the JSON beside this file holds the same data. -->
# Fix-queue rows ranked by how much they could change design advice (16 Nov 2026)

David, 16 Nov: the simulator ships as a learning-wiki research release in about three weeks. The rows fixed before the end of week 2 come from the top of this ranking. The rest ship as OPEN with their weights (PLAYBOOK §12.0). **This is a decision aid, not a verdict. No row is dropped.**

## Method (written before the table)

**Scope.** Every row of the fix queue as it stood on 16 Nov: 168 table lines, numbered 1-158. Rows 18-27 are numbered twice, once for the judgement-parameter rows and once for the model questions of section 14b. The second set is written 18m-27m here. Each line is classified as OPEN, PARTLY DONE, IN PROGRESS, DONE, CLOSED, SUPERSEDED or DUPLICATE. The ranking covers the 133 lines that are OPEN, PARTLY DONE or IN PROGRESS. A duplicate is ranked under its canonical row, and the duplicates are listed below. No simulation was run. Every number comes from an existing output, and all of it is development evidence on spent seeds and targets.

**Advice impact.** This grades how much fixing the row could change what the simulator tells a designer: the sign and size of the evaluator comparisons E1-E10 (`emulator.EVAL_KEYS`), the known answers B1-B9 (`diag/known_answers.py`), and the recommendations the platform would draw from them. The sources were:
- the rival screen's EVA and KA records (`diag/out/rival-screen/screen.json`, `states.json`);
- the joint fit's advice spreads (`diag/out/joint-fit/result.json`; spread = largest change over the size of the recommendation);
- the known-answer battery and the source checks (`diag/README.md`, `diag/SOURCE-CHECKS.md`);
- the row 30, G9, row 58 (Vbc) and rows 55-57 results (`diag/README.md`);
- run 4's step 6 (`emulator/README.md`) and discriminate_v1;
- the judgement screen (`out/audit/judgement-parameters-2026-11-12.md`) and the stopping-hazard study.

Where none of these measured the row, the grade is a judgement. Its basis is which designs or known answers the mechanism feeds, read from world.py and the evaluator code. Each grade says which kind it is (`measured:` or `judgement:`). The grades were set as follows:
- **HIGH**: one of three conditions holds. (1) A measured change of sign in a known answer or a recommendation. (2) A measured size change of about half or more in an in-range comparison, clear at 3 SE. (3) The row fixes a known answer that is wrong at the shipped default.
- **MEDIUM**: one of four conditions holds. (1) A measured size change of about 15-50%, clear at 3 SE. (2) A known-answer size miss whose sign is right. (3) A HIGH-sized effect that appears only on a design outside the calibrated range (E10, adult vocabulary). (4) An enabler without which a HIGH fix cannot be checked.
- **LOW**: the measurements found no E change at 3 SE. Four seeds cannot exclude a change of about a quarter, so LOW is an upper bound, not zero. A row is also LOW when the mechanism feeds no evaluator design and no B1-B9.
- **UNKNOWN**: nothing has been measured and there is no basis for a bound. **UNKNOWN is never scored as LOW.** An UNKNOWN that is CHEAP to measure is scored just below HIGH, as *measure first*.

**Cost.**
- **CHEAP**: a document, readout, reclassification or lookup, under 3 agent-hours.
- **MEDIUM**: a clone switch or dial with its floor and a screen, 4-8 h including compute.
- **HEAVY**: a change to a pinned file (world.py, patterns.py, simulator statistics, score/history), which needs main-session integration and re-validation after flight 2.

Rented compute is named where it is needed. **Who** is one of: this session on clones, the evaluator (not pinned), the main session (pinned files and the registry), David (rules, licences, spend) or the data-expert.

**Release relevance.**
- **BLOCKS**: the release would otherwise publish one of these: a known answer with the wrong sign that a shipped recommendation rests on, a silent no-op lever, a printed number not taken from its primary source, a provenance gap the readiness gate's recompute would fail on, or a licence gap.
- **BLOCKS (disclosure)**: as above, but a stated disclosure in the release meets the block if the fix misses the cut-off.
- **IMPROVES**: the release is better with the fix.
- **OPEN-OK**: the row can ship as OPEN with its weight.

**Score, used for the order.** score = impact (HIGH 3, MEDIUM 2, LOW 1, UNKNOWN 2.5 if CHEAP else 1.75) + release (BLOCKS 2, disclosure 1.5, IMPROVES .5, OPEN-OK 0) − cost (CHEAP 0, MEDIUM .5, HEAVY 1) + .5 if the row is a stated precondition of a HIGH row. Ties are broken by cost, then by row number. The weights are judgement, set before the table was sorted. A heavy row ranks below a cheap row of the same impact on purpose: the cut-off is two weeks away, and heavy rows go through the main session's batch whatever their rank.

**Caution (CLAUDE.md).** Every grade, cost and release call here is **single-reader and model-coded**: one agent session read the evidence and set them, with no second blind reader and no human reference sample. They are not validated. They may order work. They may not be used as a predictor, target or gate in a later study until a second reader has graded a sample. Where a grade rests on a measurement, the measurement is cited and can be checked. Where it rests on judgement, the basis is written beside it so a reader can disagree.

## Counts (the 133 ranked lines)

| impact | CHEAP | MEDIUM | HEAVY | total |
|---|---:|---:|---:|---:|
| HIGH | 1 | 5 | 5 | 11 |
| MEDIUM | 10 | 14 | 5 | 29 |
| LOW | 16 | 15 | 24 | 55 |
| UNKNOWN | 6 | 9 | 23 | 38 |
| total | 33 | 43 | 57 | 133 |

Release relevance: BLOCKS 7, BLOCKS (disclosure) 12, IMPROVES 36, OPEN-OK 78. Measure first (UNKNOWN and CHEAP): 6.

## What would block the release

| blocker | route before the cut-off | rows |
|---|---|---|
| B1 has the wrong sign at the shipped default (g -.35) and E3 (massed restudy beats massed practice at 30 d) reads ROBUST (+) in every run-4 configuration, against the testing effect | 58 (Vbc) in heavy batch 1; if it misses the cut-off, the release must state the known-answer failure beside E3 | 52, 30, 46 |
| B7 (pretesting) has the wrong sign at default (g -.09) | Vbc gives +.04 (P 1.00); same route as above | 56, 58 |
| B9's order lever is a silent no-op (exactly 0, no hole logged) | 57: diag/vbc_57.patch, CHEAP, this session | 57, 100 |
| E1's spacing advice is carried entirely by quitting (+.016 -> -.001 with quitting off) | 12 in heavy batch 1, or a disclosure beside E1 | 12, 53, 89 |
| Printed known-answer sizes: B2's .80 is a conversion the paper does not support (Rohrer & Taylor 2007 gives d about .62); B1 is scored against the pooled .50 although it reads 7 days, where Rowland 2014 gives .69 | 82 (BLOCKS) and 85 (disclosure): CHEAP, this session | 82, 85, 83 |
| Provenance: MEM_FAST from dataset-derived programme work on by default; OPT0/OPT_SLOPE claim a fit with no record; judgement constants and the 9 hazy-fitted ones must be labelled; DC4_near_minus_far has two non-overlapping bands | 16, 17, 26, 15 (text), 33 (decision) | 16, 17, 26, 15, 33 |
| Licence: EdNet (CC BY-NC 4.0, no model training) needs a documented route, and every EdNet-derived setting or target listed | 158: the list is CHEAP (this session); the route is David's | 158 |
| Ablation-shift fingerprints in the release rest on no-op and over-broad arms | 3-6 in heavy batch 1, or the release names the affected fingerprints | 3, 4, 5, 6 |
| Wording that over-claims: 'insensitive' from one seed; design advice read as an intervention claim; single-reader rival codes | 114, 127, 43 (text) | 114, 127, 43 |

The readiness gate also requires a scope audit, a reproduction by agents with no part in the work, a precedence sweep, an AI-use disclosure and David's explain-back. Those are not fix-queue rows and are not ranked here.

## The ranking

Lane: `clone-w1` (this session, week 1), `clone-later` (this session, week 2 if reached, else OPEN), `heavy-b1` (main session, batch 1), `heavy-later`, `decision` (David or the registry), `data-expert`, `ship-open`.

| rank | row | what | state | impact | basis | cost | who | depends on | release | lane | score |
|---:|---|---|---|---|---|---|---|---|---|---|---:|
| 1 | 158 | release decisions; EdNet licence route | OPEN | UNKNOWN (measure first) | judgement: no advice readout; if an EdNet-derived setting had to be withdrawn, the advice it feeds would move. Listing them is a lookup (measure first), and a licence gap blocks publication outright | CHEAP | this session (list) + David (route) | - | BLOCKS | clone-w1 | 4.5 |
| 2 | 16 | MEM_FAST, MEM_FAST_DAYS dataset-derived from a separate programme study, on by default | OPEN | MEDIUM | measured (by family): item memory changes E10 by x4.81 (rival screen, item-memory/none); E10 is out of the calibrated range; evaluator product_safe mode exists | CHEAP | release text (this session) + David | row 158 (data route) | BLOCKS | clone-w1 | 4.0 |
| 3 | 26 | influential constants with no published estimate | OPEN | UNKNOWN (measure first) | judgement: per-constant advice share is row 114's measurement; the release must state each as judgement (constant-provenance audit exists) | CHEAP | release text (this session) | a file not in this repository | BLOCKS (disclosure) | clone-w1 | 4.0 |
| 4 | 57 | B9: fact engine ignores order, no hole logged | OPEN | MEDIUM | measured: B9 reads exactly 0 vs g -.39; a silent no-op lever; patch diag/vbc_57.patch (applies to HEAD) makes it NOT EXPRESSIBLE with the hole logged | CHEAP | evaluator (compile.py, not pinned) | - | BLOCKS | clone-w1 | 4.0 |
| 5 | 82 | B2 published size .62 (not .80) | OPEN | MEDIUM | measured: changes B2's z (and Z, W) for every configuration; no Amendment 3 verdict depends on it | CHEAP | clone (diag/known_answers.py PUBLISHED, as a new amendment) | - | BLOCKS | clone-w1 | 4.0 |
| 6 | 143 | joint fit rerun at 8 seeds with per-seed records | IN PROGRESS | HIGH | measured: the 4-seed joint floor failed (power .30), so every joint label is NOT READ and 10 of 14 advice labels are UNRESOLVED (spreads .39-1.13); the rerun reads them | CHEAP | clone (another session is running it: Amendment 2 code; records-8seed being written) | - | IMPROVES | clone-w1 | 4.0 |
| 7 | 58 | G9 F1 Vbc: storage per block + R on the trace, with restudy's design fix | OPEN | HIGH | measured: B1 -.35 -> +.08 [+.05, +.12] (sign at 7 d), B7 -.09 -> +.04 (P 1.00), row 30 sign pattern met (g -.08 at 7 d, -.31 at 30 d), Z 7.50 -> 5.86, W 2.84 -> .30; side effect: summer loss .25 -> .37 (band edge .35) | HEAVY | main (world.py: diag/g9_f1_timescale.patch; evaluator: g9_f1_design_fix.patch after known_answers_fix.patch) | stage 2 first: rows 104 (report-only callers), 40, 42; re-tune P13_summer_loss; batch with 10, 11, 18, 50, 55, 56 | BLOCKS | heavy-b1 | 4.0 |
| 8 | 85 | B1 size .69 at >= 1 day (not pooled .50) | OPEN | MEDIUM | measured: B1 reads 7 d; resizing widens B1's miss (Vbc +.08 against .69); the pooled .50 understates the miss the release would print | CHEAP | clone (diag/known_answers.py PUBLISHED) | - | BLOCKS (disclosure) | clone-w1 | 3.5 |
| 9 | 107 | out-of-range age and domain: report distance as uncertainty | OPEN | MEDIUM | judgement: E10 (adult Italian vocabulary) is one of run 4's four ROBUST comparisons and the most constant-sensitive (G_STAB 31 SDs), yet out of range by age and domain | CHEAP | evaluator (hole remedy and report) | - | BLOCKS (disclosure) | clone-w1 | 3.5 |
| 10 | 127 | attribution gate has no targets | OPEN | MEDIUM | judgement: keeps intervention claims out of scope; the release must present design advice as simulator output, not a validated intervention claim | CHEAP | data-expert; release text | - | BLOCKS (disclosure) | data-expert | 3.5 |
| 11 | 12 | quit rule: no position term, error-run term too steep; design comparisons carried by quitting | OPEN | HIGH | measured: E1 spaced-massed at 30 d +.016 falls to -.001 with quitting off (the spacing advice is all quitting); 74% of retrieval learners quit in B1; Q_RUN, Q0 are the only constants moving completion (judgement screen C 4.4, 4.1); stopping-hazard study (12 Nov): rule UNDER-PREDICTS long-session stopping (the study's position odds ratios, withheld) and its error-run step is too steep (against 1.20) | HEAVY | main (world.py quit rule); spec: the stopping-hazard study out/candidate_quit_curve.json, a working note not in this repository | interacts with 58's design fix (restudy quits at retrieval's hazard), 8, 88; floor: the stopping-hazard ORs reproduced on a simulated log | BLOCKS (disclosure) | heavy-b1 | 3.5 |
| 12 | 17 | OPT0, OPT_SLOPE claim a calibration with no fit record | OPEN | LOW | judgement: self-concept optimism with age (world.py 2349); no evaluator design reads it directly | CHEAP | release text / constants.yaml relabel (main for the registry) | - | BLOCKS | clone-w1 | 3.0 |
| 13 | 33 | reconcile registry bands with last-registered bands | OPEN | LOW | judgement: DC4_near_minus_far's two bands do not overlap, so the default reads in band on one and out of reach on the other | CHEAP | registry (main) / David decision | - | BLOCKS | decision | 3.0 |
| 14 | 40 | caller search at loop stage 2 | OPEN | MEDIUM | measured: row 30's LE_d moved [sealed] and was found only after the 33-key run; every heavy-batch fix needs the caller list | CHEAP | clone (lab/clone_lab.py) | - | IMPROVES | clone-w1 | 3.0 |
| 15 | 42 | known-answer designs as a clone_lab readout | OPEN | MEDIUM | measured: row 30's failure held in all 8 run-4 configurations and its fix left the 33 targets bit-identical; rival_screen already runs known_answers.battery_job through clone_lab, so a standard Readout is small | CHEAP | clone (lab/clone_lab.py) | - | IMPROVES | clone-w1 | 3.0 |
| 16 | 103 | P4_expert [sealed] at HEAD on the vbc readout, outside its band | OPEN | UNKNOWN (measure first) | judgement: readout defect or base failure on the expertise-reversal target that B6 and E7 lean on | CHEAP | clone (compare with patterns.main at the registration's N and seeds) | - | IMPROVES | clone-w1 | 3.0 |
| 17 | 104 | G9 report-only callers (LE_d, tf_tg, il_interleaving, rf1_refutation, sp1_spacing) for F1 and Vbc | OPEN | MEDIUM | measured: LE_d moved [sealed] under row 30's fix, found late; this is Vbc's stage 2 and gates row 58 | CHEAP | clone (target job) | row 40 | IMPROVES | clone-w1 | 3.0 |
| 18 | 31 | world ensembles (emulator_v5): advice probability over weighted worlds | OPEN | HIGH | judgement: the instrument that turns OPEN rows into the weights and advice spreads the release ships (PLAYBOOK 12.0, 12.5); run 4 cost 4 h 50 min for 8 configurations | MEDIUM | clone (emulator/, not pinned) + compute 5-10 h | registry fields 32, 36; categorical kernel 105; inputs 109, 110 | IMPROVES | clone-later | 3.0 |
| 19 | 80 | SIGNATURE UNRESOLVED: readouts for 5 rivals | OPEN | HIGH | measured: chunking/none changes E1 by -53% (MATTERS, clear at 3 SE); memory/storage-retrieval moves B2 +.023 at 5.6 SE (the largest B2 move of any class-A rival); parental/none spread .82; none can be judged without its readout | MEDIUM | clone (evaluator designs, zero-event values on a clone readout) | - | IMPROVES | clone-w1 | 3.0 |
| 20 | 92 | discrimination/spacing-only: B5 in the joint fit; Kang & Pashler design | OPEN | HIGH | measured: B5 g +.14 -> -.03 (8.7 SE): the interleaving recommendation disappears; E9 sign change on a null base (MATTERS) | MEDIUM | clone (read the paper, add the design) | row 143; band for B5 with spread (12.5) | IMPROVES | clone-later | 3.0 |
| 21 | 93 | discrimination/none: B5 and the category-similarity moderator | OPEN | HIGH | measured: B5 g +.14 -> .00 (9.3 SE): interleaving advice lost | MEDIUM | clone (read Brunmair & Richter; design) | row 143 | IMPROVES | clone-later | 3.0 |
| 22 | 102 | B1 and B2 sizes after Vbc: fit G9 mapping constants | OPEN | HIGH | measured: Vbc B1 +.08 against .69 (row 85), B2 +.03 against .62 (row 82): retrieval and spacing advice a fraction of the published size | MEDIUM | clone (the Vbc patch on a clone; compute a few hours); adoption main | rows 58, 82, 85 | IMPROVES | clone-later | 3.0 |
| 23 | 114 | 104 constants dismissed at one seed | OPEN | UNKNOWN | measured: 33 constants exceed Tmax95 against about 7 expected, so 'insensitive' is not established; release wording must not claim it | MEDIUM | clone (multi-seed re-screen) / release text CHEAP | - | BLOCKS (disclosure) | clone-later | 2.75 |
| 24 | 5 | no_task_class is a no-op (G_TASK 0) | OPEN | LOW | judgement: arm tests nothing; a release fingerprint for it would be empty | CHEAP | main (consolidate.ABLATIONS) | batch with 3, 4, 6 | BLOCKS (disclosure) | heavy-b1 | 2.5 |
| 25 | 43 | adopt the rival audit as stage 1; second blind reader | OPEN | LOW | judgement: process; the audit codes are single-reader and must be disclosed as such | CHEAP | David (rule) / clone (--check) | - | BLOCKS (disclosure) | decision | 2.5 |
| 26 | 81 | inert switch effort/no-rate-drift: screen drift on vs off | OPEN | UNKNOWN (measure first) | judgement: drift (RIVAL 'C') has never been read on advice | CHEAP | clone (one rival run) | - | OPEN-OK | clone-w1 | 2.5 |
| 27 | 91 | transfer/no-span: score TG_ratio | OPEN | UNKNOWN (measure first) | measured: B6_reversal -.15 (4.7 SE); spread .85 UNRESOLVED; TG_ratio separates now (base 2.50 in, rival .94 out) | CHEAP | clone (add TG_ratio to a clone_lab readout) | row 143 | OPEN-OK | clone-w1 | 2.5 |
| 28 | 95 | goals/no-harvest-link: score G4_wa | OPEN | UNKNOWN (measure first) | measured: B6_reversal [sealed] ([sealed] SE); spread [sealed] UNRESOLVED; G4_wa separates (base in, rival out); construct check needed | CHEAP | clone (add G4_wa readout) | row 143 | OPEN-OK | clone-w1 | [sealed] |
| 29 | 18 | SP_FAIL .85 shrinks half-life after a failed retrieval with feedback (R18) | OPEN | HIGH | measured: design (a) spaced arm +.021 at 30 d from the SP_FAIL part (E1's base is +.017, so the size of the spacing advice more than doubles); RK testing-vs-restudy D -.007 (small); 11 of 33 targets move > 1 seed SD | HEAVY | main (world.py space(); patch diag/known_answers_fix.patch) | re-tune 11 targets; interacts with G9 (58) and m1f (73): read on Vbc before adoption | IMPROVES | heavy-b1 | 2.5 |
| 30 | 55 | B6: worked examples do not help novices | OPEN | HIGH | measured: B6 novices g +.04 (no effect); E6 worked-then-faded UNSETTLED (-.006 to 0) and E7 top third clear (-) in run 4; R55_WE level 2 on Vbc gives novices -.04 (worse), level 1 alone +.17 but flips the reversal | HEAVY | main (world.py attempt/assist); patch diag/vbc_55.patch (flag off) | after row 50 (FAIL_LEARN split) and on Vbc (58); open: F1's A_S for a studied solution | IMPROVES | heavy-b1 | 2.5 |
| 31 | 15 | calibration treats hazy tuned bands as hard constraints | OPEN | UNKNOWN | judgement: 9 constants fitted only to hazy rows (V8E2_A, V8E2_PSI, V8F_*, GAME_BASE); GAME_BASE may feed E10; no advice readout taken | HEAVY | main (score.py:1456, history.py:66; refit) | release part CHEAP: relabel the 9 as judgement | BLOCKS (disclosure) | heavy-later | 2.25 |
| 32 | 32 | fit_config on every tuned row | OPEN | LOW | judgement: process; the pilot emulator ran the wrong configuration for want of it | CHEAP | registry (main): draft emulator/fit-config.json | - | IMPROVES | decision | 2.0 |
| 33 | 36 | tuned_under field per tuned row | OPEN | LOW | judgement: process; every row was tuned with no switch | CHEAP | registry (main): draft emulator/target-switch-config.json | - | IMPROVES | decision | 2.0 |
| 34 | 88 | attribution/error-run-quitting: design search; AT3_quit target | OPEN | MEDIUM | measured: E3 x0.81 (clear), E4 completion [sealed]; the stopping-hazard study already measures the error-run step (OR [sealed] for k 2 vs 1), a ready candidate for AT3_quit | CHEAP | clone (lookup of the stopping-hazard study (s1)) + data-expert | row 12 | OPEN-OK | clone-w1 | 2.0 |
| 35 | 6 | over-broad ablation arms (no_goals, no_belonging, ...) | OPEN | LOW | judgement: necessity claims not specific; release fingerprints | MEDIUM | main (consolidate.ABLATIONS) | narrow arms specified (ablation-specs s2); batch with 3-5 | BLOCKS (disclosure) | heavy-b1 | 2.0 |
| 36 | 19 | G_STAB 3.0 is 2-20x below FSRS | OPEN | MEDIUM | measured: most influential judgement constant, E10 by 31 SDs (judgement screen); but E10 is out of range (adult vocabulary) and in range it moves one held-out key | MEDIUM | clone (vary in emulator_v5 or a dedicated E10 check, row 109); adoption main | row 109; row 107 (out-of-range label) | IMPROVES | clone-later | 2.0 |
| 37 | 56 | B7: no potentiation of later study | OPEN | MEDIUM | measured: Vbc alone already gives B7 +.04 (P 1.00); R56_POT on Vbc +.12 but moves held-out B8 away (+.04 / +.09 vs reversal at 8-11) | MEDIUM | clone (re-read on Vbc after row 83) + main (flag-off patch diag/vbc_56.patch in H1) | row 83 (constant), row 58 | IMPROVES | heavy-b1 | 2.0 |
| 38 | 101 | B5 size: dial sweep of SIM_MAX, DISC_G | OPEN | MEDIUM | measured: B5 +.13 against d 1.21 (z -2.3), sign right; the interleaving advice is right in sign, a tenth in size | MEDIUM | clone (OVERRIDE, clone_lab) | rows 40, 42 for side effects | IMPROVES | clone-later | 2.0 |
| 39 | 105 | G9 F2/F3 states and a categorical kernel | OPEN | MEDIUM | measured: F3 passes B7 but worsens B1 (-.42); F2/F3 move 18 targets each and summer loss to 1.4-1.5 (records exist); states CHEAP, kernel MEDIUM | MEDIUM | clone (emulator kernel; diag/g9_memory.py) | row 59 for F2 | IMPROVES | clone-w1 | 2.0 |
| 40 | 109 | vary G_STAB and S0 for E10's spread | OPEN | MEDIUM | measured: G_STAB moves E10 by 31 SDs, S0 by 14 (judgement screen); run 4 held both fixed; E10 out of range | MEDIUM | clone (dedicated E10 check, about 1-2 h) | - | IMPROVES | clone-later | 2.0 |
| 41 | 38 | targets that see the clean switches (T-REP, T-REVIEW, T-CHUNK-RT) | OPEN | HIGH | measured: item-memory/none changes E10 by x4.81 (+381%, clear at 3 SE) and no registered target sees it; switches carry <= .04 of any target's variance (run 4) | HEAVY | data-expert + registry (main) | T-REP needs a corpus with same-day repeats (ASSISTments 2012, EdNet KT1: licence, row 158) | OPEN-OK | data-expert | 2.0 |
| 42 | 50 | split constants doing several jobs (FAIL_LEARN, MIS_PASS, ANSWER_AI_P, no-goals) | OPEN | MEDIUM | judgement: bit-identical at default, so no advice moves on adoption; FAIL_LEARN is restudy's and failure's rate (B1, B7, E3) and the worked-example gain (B6), so the split is the precondition for rows 55, 56 and KT_FAIL_CREDIT (134) | HEAVY | main (world.py, bit-identical patch) | floor: bit-identical at default | IMPROVES | heavy-b1 | 2.0 |
| 43 | 115 | 44 evaluator and spec defaults never screened for advice | OPEN | UNKNOWN | judgement: evaluator defaults (session length, dose, N) interact with the quitting that carries E1 (row 12); a direct advice readout | MEDIUM | evaluator (this session; sweep of 18 defaults on E1-E10) | - | IMPROVES | clone-later | 1.75 |
| 44 | 70 | START_SCALE, START_H constants (patch ready) | OPEN | UNKNOWN | judgement: bit-identical at default; the starting level sets the novice/expert thirds of B6 and E7 and class composition, never screened | HEAVY | main (diag/start_level.patch, applies to HEAD) | plumbing group; floor: bit-identical | IMPROVES | heavy-b1 | 1.75 |
| 45 | 113 | 10 in-function literals to constants | OPEN | UNKNOWN | judgement: choose()'s newest_share .7 and composite_share .3 are curriculum policy every design runs under; never screened | HEAVY | main (patch on a clone, as row 70) | plumbing group; bit-identical | IMPROVES | heavy-b1 | 1.75 |
| 46 | 59 | G9 F2 constants recalled, not read | OPEN | LOW | judgement: F2 was not chosen; its constants must be read before F2 is weighed or reported (CLAUDE.md wiki/recall rule) | CHEAP | clone (read Pavlik & Anderson 2005) | - | IMPROVES | clone-w1 | 1.5 |
| 47 | 63 | value/R4: which reliability V8E_r_value_pre uses | OPEN | LOW | judgement: a reading decision; TIMSS alpha .93 reads .326 against band [.06, .32] | CHEAP | David / registry (main) | - | IMPROVES | decision | 1.5 |
| 48 | 64 | M4 rows read on nominations | OPEN | LOW | measured: reciprocity .974 -> .673 toward band [.30, .60]; no advice readout (a reading) | CHEAP | registry (main; patterns.py statistic) | - | IMPROVES | decision | 1.5 |
| 49 | 83 | potentiation constant x1.317, range 1.00-1.43 | OPEN | LOW | measured: small change from 1.331; row 56's B8 verdict to be re-read | CHEAP | clone (diag/vbc_55_57.py) | - | IMPROVES | clone-w1 | 1.5 |
| 50 | 72 | spacing/v7f switch fix | OPEN | MEDIUM | judgement: a spacing rival; once G9 gives week-scale forgetting it bears on B2's size and E1 (screen as built: E13 +8%, no B2 move) | MEDIUM | clone (on the Vbc patch) | row 58 patch on the clone | OPEN-OK | clone-later | 1.5 |
| 51 | 73 | spacing/m1f switch fix | OPEN | MEDIUM | judgement: failure-as-study; the same lever as row 18 and B7 | MEDIUM | clone (on the Vbc patch) | row 58, row 18 | OPEN-OK | clone-later | 1.5 |
| 52 | 77 | memory/interference switch fix | OPEN | MEDIUM | judgement: forgetting form feeds every delayed comparison; screen as built moved B7 -.046 (4.4 SE) | MEDIUM | clone | after row 58 | OPEN-OK | clone-later | 1.5 |
| 53 | 79 | value/R3-realism-rises switch fix | OPEN | MEDIUM | measured (switch, not rival): E1 -41% clear at 3 SE (MATTERS FOR ADVICE in the joint fit) without moving its own signature | MEDIUM | clone | - | OPEN-OK | clone-later | 1.5 |
| 54 | 89 | summer/use: design search; SU2 target | OPEN | MEDIUM | measured: E1 -30% (MATTERS FOR ADVICE, clear at 3 SE); E1's base is itself quitting-carried (row 12) | MEDIUM | clone (search) + data-expert | row 143 | OPEN-OK | clone-later | 1.5 |
| 55 | 100 | B9: an order mechanism in the fact paradigm | OPEN | MEDIUM | judgement: one known answer, fact paradigm only (adult words, out of range); after row 57 the hole is logged | MEDIUM | evaluator (run_facts, compile.py; not pinned) | row 57; read Brunmair & Richter, Kang & Pashler | OPEN-OK | clone-later | 1.5 |
| 56 | 108 | E2, E6, E7, E9 UNSETTLED: advice spread with more seeds | OPEN | MEDIUM | measured: run 4: E2 -.001 to +.004, E6 -.006 to 0, E7 -.011 to 0, E9 near 0; E2 and E6 are form misses (rows 53, 55) more than noise | MEDIUM | clone (emulator_v5 step 6; compute) | row 31 | OPEN-OK | clone-later | 1.5 |
| 57 | 110 | vary KC_HALF, V8F_H, GAME_BASE | OPEN | MEDIUM | measured (partial): KC_HALF/2 moved neither B2 nor row 30; its share of target variance never measured | MEDIUM | clone (emulator_v5 inputs; priors from papers) | row 31 | OPEN-OK | clone-later | 1.5 |
| 58 | 152 | item-memory/none: ensemble and discriminating design | OPEN | MEDIUM | measured: E10 +381% (MATTERS, clear at 3 SE); E10 is out of range (row 107); targets that see it are row 38 | MEDIUM | clone (ensemble, design search) | rows 38, 31 | OPEN-OK | clone-later | 1.5 |
| 59 | 3 | no_forgetting ablation does not stop forgetting | OPEN | LOW | judgement: ablation arms feed the release's per-mechanism fingerprints (SCOPE: V1 reports ablation shifts), not design advice | HEAVY | main (consolidate.ABLATIONS / world.py) | ablation-specs s2-s3; same batch as 4-6 | BLOCKS (disclosure) | heavy-b1 | 1.5 |
| 60 | 4 | no_misconceptions leaves half the errors | OPEN | LOW | judgement: as row 3 (misconception fingerprint) | HEAVY | main (world.py fires()) | batch with 3, 5, 6 | BLOCKS (disclosure) | heavy-b1 | 1.5 |
| 61 | 10 | restudy() does not update item stability | OPEN | MEDIUM | measured (partial): row 30 classed item memory NOT A CAUSE of the B1/E3 sign; restudy arms reading item memory (fact paradigm, E10) are still wrong; the evaluator workaround is an approximation | HEAVY | main (world.py restudy()) | same function as row 58's G9 patch and row 30's: one batch | IMPROVES | heavy-b1 | 1.5 |
| 62 | 25 | FLOOR_FRAC keeps a share of peak, not of gain above prior | OPEN | MEDIUM | measured: memory/power-no-floor changes E3 by x0.92 (clear at 3 SE) and brings G1R_map, G1R_pav into band; row 30 classed the floor form NOT A CAUSE | HEAVY | main (world.py decay_to) | K57 4.1 gives the sourced form; interacts with G9 forgetting (58) | IMPROVES | heavy-later | 1.5 |
| 63 | 34 | item teaching value: candidate term | OPEN | UNKNOWN | measured (statistic only): corpora +.20 on the 2b statistic, simulator -.05 to -.14; no advice readout | MEDIUM | clone (problem-level check on spent data); world.py later | - | OPEN-OK | ship-open | 1.25 |
| 64 | 60 | TWO_STORE labile store ages only in school_day | OPEN | UNKNOWN | judgement: any rival built on v7i is invisible to the known-answer battery | MEDIUM | evaluator (run_arm) or main (day_start/day_end) | - | OPEN-OK | clone-later | 1.25 |
| 65 | 75 | effort/short-day-state switch fix | OPEN | UNKNOWN | measured (indirect): advice spread .57 UNRESOLVED; the readout X_day_carry may be the problem | MEDIUM | clone (readout check first) | - | OPEN-OK | clone-later | 1.25 |
| 66 | 78 | response/common-rate switch fix | OPEN | UNKNOWN | measured (switch, not rival): KA-AWAY B1, B1_0d -.19 (6.1 SE), 13 targets moved; rate spread barely moved | MEDIUM | clone (IAFM readout first) | - | OPEN-OK | clone-later | 1.25 |
| 67 | 90 | lesson/curriculum-ceiling: joint-fit dial | OPEN | UNKNOWN | measured: B5 +.054 (6.7 SE); advice spread .52 UNRESOLVED | MEDIUM | clone (emulator_v5 input) | row 143, 31 | OPEN-OK | clone-later | 1.25 |
| 68 | 99 | known-state/logistic-only: joint fit; target | OPEN | UNKNOWN | measured: largest UNRESOLVED advice spread of any rival (1.13 on E9); B8 toward (P .06 -> .89); H1_bottom away | MEDIUM | clone (joint fit) + data-expert | row 143 | OPEN-OK | clone-later | 1.25 |
| 69 | 106 | seven known-answer candidates unbuildable (feedback, item sets, ...) | OPEN | UNKNOWN | judgement: feedback designs are among the commonest a designer asks about; today the evaluator cannot test them | MEDIUM | evaluator levers (this session); learner-chosen timing needs world.py | - | OPEN-OK | clone-later | 1.25 |
| 70 | 7 | 13 mechanisms with no own switch | OPEN | UNKNOWN | judgement: their advice share cannot be measured until each has a switch; specs written (ablation-specs s1) | HEAVY | main (world.py) | 3 structural ones need constants first | IMPROVES | heavy-later | 1.25 |
| 71 | 41 | plant size checked against resolution in every floor | PARTLY DONE | LOW | judgement: clone_lab.plant_visible and planted_floor(size=) exist; PREREGISTRATION.md does not yet require them | CHEAP | clone (PREREGISTRATION.md text) | - | OPEN-OK | clone-later | 1.0 |
| 72 | 68 | E3 non-linear link: grid edge | OPEN | LOW | measured: +.0002 nats, k at the grid edge; | CHEAP | clone (widen grid) | - | OPEN-OK | clone-later | 1.0 |
| 73 | 76 | observation/2pl-items switch or readout | OPEN | LOW | measured: E12 level -7% clear; comparisons unresolved (.87); observation changes what a test reads, not learning | CHEAP | clone (planted-spread readout check) | - | OPEN-OK | clone-later | 1.0 |
| 74 | 97 | value/R4 on TIMSS 2023 longitudinal | OPEN | LOW | judgement: a reading; advice NOT READ | CHEAP | clone (data on disk) | row 63 | OPEN-OK | clone-later | 1.0 |
| 75 | 126 | write rival forms for GOAL_SCALE and V8E2_A | OPEN | LOW | judgement: rival_audit.yaml entries; no simulation | CHEAP | clone (rival_audit.yaml) | - | OPEN-OK | clone-later | 1.0 |
| 76 | 131 | PLAYBOOK section 7 / PROCESS 27: 'flag' as an end state | OPEN | LOW | judgement: rule text | CHEAP | David (rule structure) | - | OPEN-OK | decision | 1.0 |
| 77 | 2 | C_COUPLING=0 arms also switch off anchor encoding | OPEN | LOW | judgement: confounds coupling's common-cause evidence (traces/), no evaluator design reads it | MEDIUM | clone (traces/, a working note not in this repository not pinned) | - | IMPROVES | clone-later | 1.0 |
| 78 | 111 | DC2/DC3 rows: no fitting configuration | OPEN | LOW | judgement: four targets out of every match | MEDIUM | registry (main) | - | IMPROVES | decision | 1.0 |
| 79 | 139 | KT readouts and design D-INTF | OPEN | LOW | judgement: enabler for 132-138; no advice by itself | MEDIUM | clone (diag/kt_mechanisms.py) | - | OPEN-OK | clone-later | 1.0 |
| 80 | 25m | within-task learning: fixed .5/.5 blend and FAIL_LEARN .5 | OPEN | MEDIUM | measured: FAIL_LEARN is restudy's rate (row 30: it scales restudy too, so it is not the B1 cause) and the worked-example gain (row 55); splitting it is row 50 | HEAVY | main (form) | row 50 (split) first | OPEN-OK | heavy-later | 1.0 |
| 81 | 51 | targets for the class-A rivals already buildable | OPEN | MEDIUM | judgement: the storage-retrieval return-attempt test and the success-vs-failure spacing contrast would weigh memory/spacing rivals that bear on E1-E3 | HEAVY | data-expert + registry (main) | 44 of 64 candidates have a corpus (the maintainer's dataset index) | OPEN-OK | data-expert | 1.0 |
| 82 | 13 | anxiety has no state or output | OPEN | UNKNOWN | judgement: no current evaluator design is timed or high-stakes; the leaderboard remedy names anxiety outcomes (levers.yaml) | HEAVY | main (world.py new state) | a source for the state first | OPEN-OK | ship-open | 0.75 |
| 83 | 21m | known-state: one fixed slip | OPEN | UNKNOWN | measured (indirect): known-state/logistic-only has the largest UNRESOLVED advice spread of any rival (1.13 on E9) and moves B8 toward; the context-dependent slip itself is unbuilt | HEAVY | main (form) | row 99 (joint fit) and row 143 first | OPEN-OK | ship-open | 0.75 |
| 84 | 23 | GOAL_SCALE cannot reach G1/G1R | OPEN | UNKNOWN | judgement: goals feed help-seeking, quitting, peer board; goals/no-harvest-link advice spread .75 UNRESOLVED (joint fit) | HEAVY | main (form) | row 126 writes its rival first (CHEAP) | OPEN-OK | ship-open | 0.75 |
| 85 | 44 | gap G2: items and options with attributes | OPEN | UNKNOWN | judgement: unlocks content-driven quitting and gaming, which could move quitting-carried advice (row 12) | HEAVY | main (new state) | with KT soft loading (row 138) | OPEN-OK | ship-open | 0.75 |
| 86 | 45 | gap G8: traits formed from history | OPEN | UNKNOWN | measured (indirect): parental/none advice spread .82 (E9) UNRESOLVED; the edges themselves unbuilt | HEAVY | main (new edges) | ECLS-K:2011 half B use is David's decision | OPEN-OK | ship-open | 0.75 |
| 87 | 47 | gap G3: day-scale state for effort, attention, value | OPEN | UNKNOWN | measured (indirect): effort/short-day-state advice spread .57 UNRESOLVED (switch not yet expressible); STATE_HALF_LIFE outside the published range | HEAVY | main (new state) | row 75's readout check first | OPEN-OK | ship-open | 0.75 |
| 88 | 49 | gap G4: directed, conjunctive, signed coupling | OPEN | UNKNOWN | measured (indirect): coupling/no-intrinsic-growth E3 x1.07 clear, spread .80 UNRESOLVED | HEAVY | main (coupling) | KT_CROSS_SIGNED (137) is its setting | OPEN-OK | ship-open | 0.75 |
| 89 | 87 | coupling/no-intrinsic-growth: design search; IAFM_theta base failure | OPEN | UNKNOWN | measured: E3 x1.07 clear at 3 SE; advice spread [sealed] UNRESOLVED; base outside IAFM_theta's band ([sealed] vs [[sealed], [sealed]]) | HEAVY | main (base fix on IAFM_theta) + clone (search) | row 143 read first | OPEN-OK | ship-open | [sealed] |
| 90 | 112 | 112 switch-gated constants never screened | OPEN | UNKNOWN | judgement: influence under their own switches unmeasured | HEAVY | clone (compute-heavy screen) | start with rival switches | OPEN-OK | ship-open | 0.75 |
| 91 | 116 | 30 class-B rivals unbuilt | OPEN | UNKNOWN | judgement: 7 seen by a registered target, 14 partly, 9 not | HEAVY | clone patches, then main | response/pfa rival covered by row 134 | OPEN-OK | ship-open | 0.75 |
| 92 | 117 | gap G1: within-attempt step process | OPEN | UNKNOWN | judgement: the audit codes 'changes advice: yes' (single reader) | HEAVY | main (new state) | - | OPEN-OK | ship-open | 0.75 |
| 93 | 118 | gap G5: learner-specific process parameters | OPEN | UNKNOWN | judgement: five rivals; random-slope targets | HEAVY | main | - | OPEN-OK | ship-open | 0.75 |
| 94 | 121 | gap G11: transfer representation | OPEN | UNKNOWN | measured (indirect): transfer/no-span spread .85 UNRESOLVED; audit codes 'changes advice: yes' | HEAVY | main | - | OPEN-OK | ship-open | 0.75 |
| 95 | 130 | close the loop: a policy that reads E3 | OPEN | UNKNOWN | judgement: until the simulated platform acts on E3, no estimator rival can be read on advice | HEAVY | main (world.py policy) | David's sequencing | OPEN-OK | ship-open | 0.75 |
| 96 | 132 | KT K1+K2: discrete BKT mastery state | OPEN | UNKNOWN | judgement: discrete mastery would change mastery-based designs (E10 game-based mastery) | HEAVY | clone first (MEDIUM), then main | row 139 readouts | OPEN-OK | ship-open | 0.75 |
| 97 | 133 | KT K4: logit linear in opportunities | OPEN | UNKNOWN | judgement: response form | HEAVY | clone first, then main | row 139 | OPEN-OK | ship-open | 0.75 |
| 98 | 135 | KT K5b: sub-day clock and forgetting | OPEN | UNKNOWN | judgement: within-day forgetting bears on massed vs spaced within a session and same-item repeats (B2, B3, T-REP) | HEAVY | clone first, then main | row 139; after row 58 | OPEN-OK | ship-open | 0.75 |
| 99 | 136 | KT K6b: similarity-weighted interference | OPEN | UNKNOWN | judgement: bears on interleaving (B5, B9) through interference | HEAVY | clone first, then main | row 139 | OPEN-OK | ship-open | 0.75 |
| 100 | 138 | KT K8: soft loading of items | OPEN | UNKNOWN | judgement: joins G2 (row 44) | HEAVY | clone first, then main | row 139 | OPEN-OK | ship-open | 0.75 |
| 101 | 20 | FAIL_FRAC .5 vs FSRS post-lapse [sealed]-[sealed] | OPEN | LOW | measured: judgement screen rank 22, I [sealed], moves LA_r, E10, E7 at /z/ >= 3 | MEDIUM | clone (emulator_v5 input) | row 109/110 | OPEN-OK | ship-open | 0.5 |
| 102 | 39 | move scripts onto clone_lab | PARTLY DONE | LOW | judgement: done for row 30 and discriminate_v1 (reproduced); left: emulator_v5 (row 31) and known_answers.py's own copy | MEDIUM | clone | - | OPEN-OK | clone-later | 0.5 |
| 103 | 67 | E3 per-learner practice slope | OPEN | LOW | measured: +.0005 nats; no design advice reads E3 while the platform ignores the estimate | MEDIUM | clone (corpus check) | row 130 | OPEN-OK | ship-open | 0.5 |
| 104 | 69 | E3 day state (low-dimensional rival disfavoured) | OPEN | LOW | measured: +.0007 nats; | MEDIUM | clone | row 130 | OPEN-OK | ship-open | 0.5 |
| 105 | 71 | belonging/standing-only switch fix | OPEN | LOW | judgement: belonging reaches advice only through skipping, a second-order path to quitting (row 12 is the first-order one) | MEDIUM | clone | - | OPEN-OK | clone-later | 0.5 |
| 106 | 74 | belonging/none switch fix | OPEN | LOW | judgement: as row 71 | MEDIUM | clone | - | OPEN-OK | ship-open | 0.5 |
| 107 | 96 | discussion/confidence-only: base fails M1_asymmetry | OPEN | LOW | measured: EVA bit-identical (DOES NOT change advice); candidate SETTLED FOR ADVICE once confirmed over configurations | MEDIUM | main (base fix) + data-expert | - | OPEN-OK | ship-open | 0.5 |
| 108 | 98 | estimation/class-prior on a corpus | OPEN | LOW | measured: +.0008 nats not clear; no advice reads E3 | MEDIUM | clone (edmcup2023 class_id; raw in scratch) | - | OPEN-OK | ship-open | 0.5 |
| 109 | 125 | 20 candidate targets with no corpus | OPEN | LOW | judgement: search work | MEDIUM | data-expert | - | OPEN-OK | data-expert | 0.5 |
| 110 | 129 | week-scale effort untestable | OPEN | LOW | judgement: data search | MEDIUM | data-expert | - | OPEN-OK | data-expert | 0.5 |
| 111 | 140 | KT latent remainder probes | OPEN | LOW | judgement: estimator probe; B1, B7, B8 unprobeable | MEDIUM | clone | - | OPEN-OK | ship-open | 0.5 |
| 112 | 8 | help_ok=False also disables guessing, gaming, attribution | OPEN | LOW | judgement: evaluator advice already uses the tested workaround; 5 patterns.py simulator statistics still use it, so tuned targets carry it | HEAVY | main (world.py, patterns.py) | port a file not in this repository; interacts with row 12 (attribution quitting) | IMPROVES | heavy-b1 | 0.5 |
| 113 | 9 | test_score ignores the world's item table | OPEN | LOW | judgement: workaround test_score_items bit-identical on the default table; only designs setting check difficulty differ | HEAVY | main (world.py) | port workaround; bit-identical on default table | IMPROVES | heavy-b1 | 0.5 |
| 114 | 11 | two lesson paths set half-lives differently | OPEN | LOW | judgement: evaluator uses one path (workaround); report-only callers il_interleaving, sp1_spacing, LE_d go through case_lesson (row 104) | HEAVY | main (world.py) | G9 touches case_lesson callers: batch with 58 | IMPROVES | heavy-b1 | 0.5 |
| 115 | 14 | SPILL frozen as a default argument of mis_set | OPEN | LOW | judgement: misconception spill between framings; but the judgement screen varied SPILL (out/judgement-screen runs SPILL@hi), so that row is partly unread | HEAVY | main (world.py, one line) | bit-identical at default; plumbing group | IMPROVES | heavy-b1 | 0.5 |
| 116 | 18m | familiarity-recognition: threshold vs signal detection | OPEN | LOW | measured: familiarity/none TESTED: DISFAVOURED (weak); no E comparison sign moves (E12 level -18%) | HEAVY | main (form) | - | OPEN-OK | ship-open | 0.0 |
| 117 | 22m | summer-break: uniform decay vs measurement artefact | OPEN | LOW | judgement: the evaluator designs sit within term; summer/use (a different rival) matters for E1 (row 89) | HEAVY | main (a test-scale piece, row 65) | row 65 | OPEN-OK | ship-open | 0.0 |
| 118 | 24 | V8E2_A cannot move the far DC rows | OPEN | LOW | judgement: self-concept form; suppression-artefact rival spread .42, no E clear at 3 SE | HEAVY | main (form) | row 126 | OPEN-OK | ship-open | 0.0 |
| 119 | 27 | ANSWER_AI_P one constant for AI, friend, parent | OPEN | LOW | measured: judgement screen rank 16, moves E7 only | HEAVY | main | same split as row 50 | OPEN-OK | heavy-b1 | 0.0 |
| 120 | 27m | peer misconception transmission unsourced | OPEN | LOW | measured: peers/teacher-only TESTED: DISFAVOURED (weak); no E sign moves | HEAVY | main | a source first | OPEN-OK | ship-open | 0.0 |
| 121 | 35 | target for item teaching value | OPEN | LOW | measured: row 28 found raw T2b separates none of the three switches; dataset-derived, unpublished | HEAVY | main (patterns.py readout, targets.yaml) | row 34 | OPEN-OK | ship-open | 0.0 |
| 122 | 48 | gap G7: age within the grade | OPEN | LOW | judgement: evaluator designs fix one age; matters for out-of-range ages (row 107) and relative age (row 128) | HEAVY | main (new state) | - | OPEN-OK | ship-open | 0.0 |
| 123 | 62 | suppression artefact: NOT YET EXPRESSIBLE | OPEN | LOW | measured: advice spread .42, no E clear at 3 SE; needs a measurement piece | HEAVY | main (measurement piece) | - | OPEN-OK | ship-open | 0.0 |
| 124 | 65 | summer measurement artefact: NOT YET EXPRESSIBLE | OPEN | LOW | judgement: needs a test-scale piece; designs sit within term | HEAVY | main (scale model) | - | OPEN-OK | ship-open | 0.0 |
| 125 | 94 | options/misconception-only: base fails C4S_gap | OPEN | LOW | measured: advice spread .39; base .094 against >= .15 | HEAVY | main (world.py options, base fix) | - | OPEN-OK | ship-open | 0.0 |
| 126 | 119 | gap G6: class-by-term growth input | OPEN | LOW | judgement: one rival; class-level shared input | HEAVY | main | - | OPEN-OK | ship-open | 0.0 |
| 127 | 120 | gap G10: raters as entities | OPEN | LOW | judgement: observation layer; blocked by | HEAVY | main | blocker | OPEN-OK | ship-open | 0.0 |
| 128 | 122 | gap G12: stage-like change | OPEN | LOW | judgement: one rival; phase self-check found no stage-like change | HEAVY | main | joins row 132 | OPEN-OK | ship-open | 0.0 |
| 129 | 123 | gap G13: realised activity, significance | OPEN | LOW | judgement: no corpus observes either | HEAVY | main + data-expert | - | OPEN-OK | ship-open | 0.0 |
| 130 | 124 | gap G14: cross-domain and cross-construct edges | OPEN | LOW | judgement: audit codes 'changes advice: unlikely' | HEAVY | main | - | OPEN-OK | ship-open | 0.0 |
| 131 | 128 | subgroup and relative-age invariance | OPEN | LOW | judgement: no groups in the simulator | HEAVY | main | row 48 | OPEN-OK | ship-open | 0.0 |
| 132 | 141 | KT recovery matrix | OPEN | LOW | judgement: estimator choice, not design advice; about 108 deep fits | HEAVY | clone + compute (or rented) | - | OPEN-OK | ship-open | 0.0 |
| 133 | 142 | KT benchmark as a target (rented 45-135 pod-hours) | OPEN | LOW | judgement: estimator margins; spend above this month's $100-200 ceiling is David's decision | HEAVY | rented compute (David) | - | OPEN-OK | ship-open | 0.0 |

## Proposed lists

### (a) This session's week-1 clone queue, in order

1. **Rows 143.** Read the 8-seed joint-fit rerun as it lands (another session runs it); re-state rows 87-99 from it. Measures the 10 UNRESOLVED advice labels.
2. **Rows 82, 85, 83.** Source corrections in one written-first amendment: B2 .62 (spread .32), B1 .69 at >= 1 day, potentiation x1.317 (range 1.00-1.43). Re-print Z, W and row 56's B8 reading. Release-blocking (printed known-answer sizes).
3. **Rows 57.** Apply diag/vbc_57.patch to [evaluator/compile.py](../../evaluator/compile.py) (not pinned): B9 becomes NOT EXPRESSIBLE with the hole logged instead of a silent 0. Release-blocking.
4. **Rows 158, 16, 17, 26, 15, 114, 127, 43.** Release disclosure pack (text only, drafted for the release; nothing published): list every EdNet-derived setting and target (158); MEM_FAST's dataset-derived programme basis (16); OPT0/OPT_SLOPE relabelled judgement (17); the judgement constants (26) and the 9 hazy-fitted ones (15); 'not detected at one seed' in place of 'insensitive' (114); design advice stated as simulator output, not an intervention claim (127); the rival-audit codes as single-reader (43).
5. **Rows 40, 42.** clone_lab: caller search for stage 2, and the known-answer battery as a standard Readout. Both are needed before any heavy-batch fix can be checked.
[sealed] **Rows [sealed]** Vbc's stage 2: run the report-only callers (LE_d, tf_tg, il_interleaving, rf1_refutation, sp1_spacing) for F1 and Vbc against head. Gates row 58.
[sealed] **Rows [sealed]** P4_expert: compare the vbc readout with patterns.main at the registration's N and seeds (readout defect or base failure).
8. **Rows 81.** Screen drift on (RIVAL 'C') against off: one rival run, measure first.
9. **Rows 88.** Lookup: the stopping-hazard study's error-run step (s1, OR [sealed] for k 2 vs 1) as the candidate AT3_quit target.
10. **Rows 59, 105.** Read Pavlik & Anderson 2005 for F2's constants; give F2 and F3 their step-2a states from the records that exist (out/g9/targets-F2.json etc.).
[sealed] **Rows 91, [sealed]** Add TG_ratio and G4_wa to a clone_lab readout and score two OPEN rivals that a banded target already separates.
12. **Rows 107.** Evaluator: report an out-of-range design's distance from the calibrated range (E10 is out by age and domain) beside its advice.
13. **Rows 80.** Readouts for the five SIGNATURE UNRESOLVED rivals, starting with chunking/none (E1 -53%) and memory/storage-retrieval (B2 +.023, 5.6 SE).

Week 2 for this session, if week 1 clears: 102 (G9 mapping constants fitted to B1 and B2 at their primary sizes, on a Vbc clone), 109 (E10 spread over G_STAB and S0), 92 and 93 (B5 in the joint fit; Kang & Pashler and the category-similarity design, papers read first), 101 (B5 dial sweep), 72 and 73 (v7f and m1f switches on the Vbc clone), 56 (re-read on Vbc after 83), 115 (evaluator defaults on E1-E10), 89 (summer/use design search). Anything not reached ships as OPEN with its grade.

### (b) Heavy batch 1 for the main session (after flight 2 releases the pins)

Fourteen pinned-file changes in four groups. Changes that interact go in the same group and are validated together. Within a group, every flag goes in off and is checked bit-identical first, then turned on one at a time as in rows 55-56. **Order: H3, then H1, then H2, then H4.** H3 is bit-identity only, so it lands first and leaves a clean base. H1 holds the release-blocking known answers. H2 changes every comparison whose arms differ in length, so it is read after H1 and on top of it. H4 changes no advice, so it can go last.

**H1 memory and retrieval (one world.py batch; the pieces act on the same restudy, failure and memory paths)**

| row | change | patch or spec that exists | floor and checks |
|---|---|---|---|
| 58 | G9 level with F1, Vbc settings (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True) and restudy's design fix | diag/g9_f1_timescale.patch (world, applies to HEAD); diag/g9_f1_design_fix.patch (evaluator, after diag/known_answers_fix.patch) | flags off bit-identical on the battery, row 30 and the 33 targets (passed on the clone); flags on: B1-B9, row 30's sign pattern, the 33 targets and the report-only callers (row 104); re-tune P13_summer_loss (.25 -> .37, band edge .35) |
| 10 | restudy() writes item stability | a file not in this repository (an approximation) and its test in test_workarounds.py | the workaround's test as the acceptance test; B1, row 30 and E3 re-read |
| 11 | one lesson path | a file not in this repository lesson/_lesson_direct (bit-identical copy of lessons()) | bit-identical on lessons(); LE_d, il_interleaving, sp1_spacing re-read |
| 50 (with 134, 27) | split FAIL_LEARN (failure, restudy, recognition), MIS_PASS, ANSWER_AI_P; narrow no-goals switch | spec: RIVAL-AUDIT.md, rival_audit.yaml; KT_FAIL_CREDIT spec in kt_mechanisms.yaml (no patch yet) | bit-identical at every default |
| 18 | R18: a failed retrieval with feedback acts at least as a study (flag, off) | diag/known_answers_fix.patch (R18_FB, SP_FAIL 1.0) | flag off bit-identical; read on Vbc before turning on (11 targets moved > 1 SD on HEAD) |
| 55 | R55_WE worked example as a studied solution (flag, off) | diag/vbc_55.patch | flag off bit-identical; not recommended on Vbc (novices -.04); carried as a candidate |
| 56 | R56_POT potentiation (flag, off) at x1.317 | diag/vbc_56.patch with row 83's constant | flag off bit-identical; B8 moves away when on |

**H2 quitting (interacts with H1's design fix, where restudy quits at retrieval's hazard)**

| row | change | patch or spec that exists | floor and checks |
|---|---|---|---|
| 12 | quit rule: a position (or elapsed-time) term and a flattened error-run step, behind a flag | spec: the stopping-hazard study out/candidate_quit_curve.json, out/posthoc.json; a working note not in this repository (no patch yet) | flag off bit-identical; flag on: a simulated log reproduces the within-learner ORs (the study's position ratios at attempts 9-96; about 1.2 for k 2 vs 1); then E1 with quitting on and off, B1, the 33 targets |
| 8 | help_ok split: hints off keeps guessing, gaming and attribution | a file not in this repository with its test | the workaround's test; the 5 patterns.py simulator statistics re-read |

**H3 plumbing (bit-identical at default; floor is bit-identity alone)**

| row | change | patch or spec that exists | floor and checks |
|---|---|---|---|
| 14 | SPILL read at call time, not frozen as a default argument | one-line change (spec in work queue section 7) | bit-identical at default; then SPILL's judgement-screen row re-read |
| 70 | START_SCALE, START_H | diag/start_level.patch (applies to HEAD) | bit-identical at default |
| 113 | the remaining literals as constants (omega loadings, ceiling common cause, self-concept draws, choose() shares, practice_game's 40 days) | spec in row 113; pattern of diag/start_level.patch | bit-identical at default |
| 9 | test_score reads the world's item table | a file not in this repository (bit-identical to W.test_score on the default table) | bit-identical on the default table |

**H4 ablation arms (the release reports ablation shifts, so its fingerprints rest on these)**

| row | change | patch or spec that exists | floor and checks |
|---|---|---|---|
| 3, 4, 5, 6 | no_forgetting stops forgetting; no_misconceptions removes trap firing; no_task_class replaced or removed; narrow arms for no_goals, no_belonging, no_teacher_refute, no_coupling/no_anchor_encoding, no_attribution | out/audit/ablation-specs-2026-11-11.md s2-s3; out/audit/ablation-scope-verify.json | each arm changes only its owner's constants (scope check) and moves its own signature; the release's fingerprint table re-run |

Stage-2 inputs this session prepares in week 1: the caller list (row 40), the known-answer readout (row 42), Vbc's report-only callers (row 104), and the corrected known-answer sizes (rows 82, 85, 83). With these in hand, the main session can run each group's checks without rebuilding them.

Not in batch 1, and why:
- 25 (FLOOR_FRAC form): it interacts with G9's forgetting, so it waits until Vbc is in.
- 15 (calibration with hazy bands): it needs a refit.
- 87, 94, 96 (base failures on IAFM_theta, C4S_gap, M1_asymmetry): no patch or spec exists.
- 7 and the structural gaps 44-49, 117-124: these are new state. Each ships as OPEN.

### (c) Ship as OPEN, each with its grade

These rows are not proposed for the two weeks. Each ships as OPEN under §12.0, with its grade, the measurement that exists and its next action. Rows in the `clone-later` lane join this list if week 2 does not reach them. Rows 15, 127 and 38 also have a CHEAP part in week 1: the disclosure text for 15 and 127 is in the release pack (list (a), item 4), and 38's T-REP corpus check waits on row 158's licence route. The weight each OPEN row carries in the release is its joint-fit or ensemble weight where one is read (rows 143, 31), and otherwise this grade.

| row | what | impact | next action holder |
|---|---|---|---|
| 127 | attribution gate has no targets | MEDIUM | data-expert; release text |
| 15 | calibration treats hazy tuned bands as hard constraints | UNKNOWN | main (score.py:1456, history.py:66; refit) |
| 38 | targets that see the clean switches (T-REP, T-REVIEW, T-CHUNK-RT) | HIGH | data-expert + registry (main) |
| 25 | FLOOR_FRAC keeps a share of peak, not of gain above prior | MEDIUM | main (world.py decay_to) |
| 34 | item teaching value: candidate term | UNKNOWN | clone (problem-level check on spent data); world.py later |
| 7 | 13 mechanisms with no own switch | UNKNOWN | main (world.py) |
| 25m | within-task learning: fixed .5/.5 blend and FAIL_LEARN .5 | MEDIUM | main (form) |
| 51 | targets for the class-A rivals already buildable | MEDIUM | data-expert + registry (main) |
| 13 | anxiety has no state or output | UNKNOWN | main (world.py new state) |
| 21m | known-state: one fixed slip | UNKNOWN | main (form) |
| 23 | GOAL_SCALE cannot reach G1/G1R | UNKNOWN | main (form) |
| 44 | gap G2: items and options with attributes | UNKNOWN | main (new state) |
| 45 | gap G8: traits formed from history | UNKNOWN | main (new edges) |
| 47 | gap G3: day-scale state for effort, attention, value | UNKNOWN | main (new state) |
| 49 | gap G4: directed, conjunctive, signed coupling | UNKNOWN | main (coupling) |
| 87 | coupling/no-intrinsic-growth: design search; IAFM_theta base failure | UNKNOWN | main (base fix on IAFM_theta) + clone (search) |
| 112 | 112 switch-gated constants never screened | UNKNOWN | clone (compute-heavy screen) |
| 116 | 30 class-B rivals unbuilt | UNKNOWN | clone patches, then main |
| 117 | gap G1: within-attempt step process | UNKNOWN | main (new state) |
| 118 | gap G5: learner-specific process parameters | UNKNOWN | main |
| 121 | gap G11: transfer representation | UNKNOWN | main |
| 130 | close the loop: a policy that reads E3 | UNKNOWN | main (world.py policy) |
| 132 | KT K1+K2: discrete BKT mastery state | UNKNOWN | clone first (MEDIUM), then main |
| 133 | KT K4: logit linear in opportunities | UNKNOWN | clone first, then main |
| 135 | KT K5b: sub-day clock and forgetting | UNKNOWN | clone first, then main |
| 136 | KT K6b: similarity-weighted interference | UNKNOWN | clone first, then main |
| 138 | KT K8: soft loading of items | UNKNOWN | clone first, then main |
| 20 | FAIL_FRAC .5 vs FSRS post-lapse .1-.3 | LOW | clone (emulator_v5 input) |
| 67 | E3 per-learner practice slope | LOW | clone (corpus check) |
| 69 | E3 day state (low-dimensional rival disfavoured) | LOW | clone |
| 74 | belonging/none switch fix | LOW | clone |
| 96 | discussion/confidence-only: base fails M1_asymmetry | LOW | main (base fix) + data-expert |
| 98 | estimation/class-prior on a corpus | LOW | clone (edmcup2023 class_id; raw in scratch) |
| 125 | 20 candidate targets with no corpus | LOW | data-expert |
| 129 | week-scale effort untestable | LOW | data-expert |
| 140 | KT latent remainder probes | LOW | clone |
| 18m | familiarity-recognition: threshold vs signal detection | LOW | main (form) |
| 22m | summer-break: uniform decay vs measurement artefact | LOW | main (a test-scale piece, row 65) |
| 24 | V8E2_A cannot move the far DC rows | LOW | main (form) |
| 27m | peer misconception transmission unsourced | LOW | main |
| 35 | target for item teaching value | LOW | main (patterns.py readout, targets.yaml) |
| 48 | gap G7: age within the grade | LOW | main (new state) |
| 62 | suppression artefact: NOT YET EXPRESSIBLE | LOW | main (measurement piece) |
| 65 | summer measurement artefact: NOT YET EXPRESSIBLE | LOW | main (scale model) |
| 94 | options/misconception-only: base fails C4S_gap | LOW | main (world.py options, base fix) |
| 119 | gap G6: class-by-term growth input | LOW | main |
| 120 | gap G10: raters as entities | LOW | main |
| 122 | gap G12: stage-like change | LOW | main |
| 123 | gap G13: realised activity, significance | LOW | main + data-expert |
| 124 | gap G14: cross-domain and cross-construct edges | LOW | main |
| 128 | subgroup and relative-age invariance | LOW | main |
| 141 | KT recovery matrix | LOW | clone + compute (or rented) |
| 142 | KT benchmark as a target (rented 45-135 pod-hours) | LOW | rented compute (David) |

## Rows done or settled but still marked open, and stale statuses

Status cells fixed in the fix queue in this commit, because the evidence is plain:

| row | was | now |
|---|---|---|
| 1 | open (section 2) | done: (patterns-empty-es1 APPLIED, 11 Nov); patterns.py returns not-computable instead of raising |
| 8 | workaround in progress (evaluator) | workaround done ([evaluator/workarounds.py](../../evaluator/workarounds.py), test_workarounds.py); world.py fix open |
| 9 | workaround in progress | workaround done (as row 8); world.py fix open |
| 10 | workaround in progress | workaround done (as row 8; an approximation); world.py fix open |
| 11 | workaround in progress | workaround done (as row 8); world.py fix open |
| 12 | study running (stopping-hazard) | study done 12 Nov (the stopping-hazard study UNDER-PREDICTS LONG-SESSION STOPPING; candidate curve out/candidate_quit_curve.json; a working note not in this repository); world.py fix open |

Settled or superseded, with the status cell left as written (it already says so, or the row is a parent):

- **28**: done as a search (16 Nov); its residual targets are row 38.
- **29**: first battery run done (16 Nov); follow-ups are rows 52-57, 100, 106.
- **37**: fixed in emulator code (16 Nov); the remaining cost (more seeds per world) is row 108.
- **39**: done for row 30 and discriminate_v1; left: emulator_v5 (row 31) and known_answers.py's own machinery.
- **41**: plant_visible and planted_floor(size=) exist in clone_lab; only the PREREGISTRATION.md rule is left.
- **84**: closed: no change (already marked).
- **30, 46, 52**: superseded by row 58 (the Vbc fix) and row 102 (sizes).
- **53**: superseded by row 102 (B2's size) and row 72 (the spacing rival).
- **61**: parent; superseded by rows 62-82 and 87-99.
- **86**: parent; superseded by rows 132-142.

## Duplicate rows

- **Rows 18-27 are numbered twice.** The judgement-parameter rows and the model questions of section 14b both use 18-27. The second set is written 18m-27m here. Renumbering the queue is the main session's call.
- Ranked as row **5**: 26m.
- Ranked as row **44**: 19m.
- Ranked as row **45**: 20m.
- Ranked as row **47**: 21, 22.
- Ranked as row **48**: 23m.
- Ranked as row **49**: 137.
- Ranked as row **50**: 134.
- Ranked as row **64**: 156.
- Ranked as row **87**: 148.
- Ranked as row **88**: 146.
- Ranked as row **89**: 149.
- Ranked as row **90**: 151.
- Ranked as row **91**: 150.
- Ranked as row **92**: 153.
- Ranked as row **93**: 144.
- Ranked as row **94**: 145.
- Ranked as row **95**: 147.
- Ranked as row **96**: 154.
- Ranked as row **97**: 155.
- Ranked as row **98**: 66, 157.
- Ranked as row **101**: 54.
- Ranked as row **121**: 24m.
- Rows 144-157 restate rows 87-99 (and 64) after the joint fit. The sink-audit row carries the next action, and the joint-fit row carries the newest state. Read them together with row 143.
- Overlaps kept as separate rows because the actions differ: 63 (reading decision) and 97 (TIMSS reading); 23/24 (form limits) and 126 (write their rivals); 47 (G3 state) and 75 (the rival's readout check); 44 (G2) and 138 (soft loading).

## Files

- `advice-impact-ranking-2026-11-16.json`: the same data, one record per fix-queue line.
- Sources: as listed under Method. Nothing was run.
