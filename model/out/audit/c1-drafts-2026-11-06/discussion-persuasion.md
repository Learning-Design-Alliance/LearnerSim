# C1 draft: discussion-persuasion (Discussion: confidence and reasons)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml`, `targets.yaml`, `world.py` or the decision log is changed; a reviewer moves the record.

**Rung blockers addressed** (`certainty.rung_blockers`): "C1: M1 and M2 targets in doubt". §3 writes each signature
against a target that does not depend on M1 or M2 as registered, and §5 names the two re-registrations
(PREREGISTRATION "Corrections to M1 and M2", 2026-10-31, promised the M2 one) that would let M1 and M2 carry them.

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: any `out/` or `traces/`
  file naming M1, M2, M3 or N1, the STATUS pattern table, `patterns.py` output, version scorecards for v5c–v5c3. The
  simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `discussion-persuasion` record; `a literature note/
  K6-persuasion-reasons-confidence.md` §2–§6, "Does the developmental hypothesis hold?", links, proposed mechanism,
  pattern table and Unverified; PREREGISTRATION.md "Corrections to M1 and M2"; `world.py` code only (docstring
  l.172–192; `reason()`, `revise()`, `discuss_pairs()`, `_discussion_learning()` l.2087–2140; constants l.556–557);
  `targets.yaml` entries M1_asymmetry, M1_switch_rw, M1_neither_gain, M2_ratio (band, source, estimand, harness
  statistic and mismatches only); `DATASETS.md`.
- **Model output seen incidentally, not used:** K6's scope paragraph says which of v5c, v5c2 and v5c3 passed M1 and
  M2, and the PREREGISTRATION correction quotes v5c3's M1 asymmetry (4.1–4.2). No threshold below uses them.

## 1. The in-world form (as coded)

- A learner's **reason** for an answer on a short item: share of limit on the component if right; MIS_ARG (0.5) × the
  misconception's strength if wrong on a trap item; 0 if wrong on any other item.
- **Pairs must agree.** If a and b differ, a takes b's answer with probability σ(SWITCH_K (3.0) · (c_b − c_a) + ARG (4.0)
  · follow · (R_b − R_a)), with c the judged confidence and follow the **pair's mean** share of limit; otherwise b takes
  a's. No disagreement survives.
- **Co-construction.** If both are wrong, both become right with probability CO_CONSTRUCT (0.15) × the pair's mean share
  of limit, whether or not their wrong answers differ.
- **Learning.** Moving to the right answer teaches like a hint and weakens the misconception (REFUTE); moving to a wrong
  answer on a trap item strengthens the misconception (MIS_PASS). No feedback condition and no demonstrability term exist.

Consequences from the rules alone: on non-trap items a wrong answer has no reason, so the right answer wins unless the
wrong partner is clearly more confident; on trap items a strong misconception can out-argue a partial understanding,
so change runs both ways. The correctness effect grows with pair knowledge (follow), symmetrically in both partners.

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null | discussion changes no answer and teaches nothing | the record (`null_model: no discussion effect`) |
| confidence-only | the more confident partner wins; reasons carry no weight (ARG = 0) | the record (K6; v5c) |
| truth-wins | demonstrability: whoever holds the right answer wins (Laughlin & Ellis 1986) | the record |
| listener-specific demonstrability (named in the sources, not in the record) | a reason's force depends on the listener's knowledge and the item's demonstrability | K6 proposed mechanism (1); the planned v7o |

## 3. Falsification signatures

### 3.1 In-world vs confidence-only: correctness wins net of confidence

**Observable.** On disagreement trials, the odds of keeping one's own answer given that it is correct, controlling own
and partner confidence (logistic model); at age 10, the share of groups the right-answer holder convinces when not the
most confident member.
**Targets.** Tullis & Goldstone 2020 (K6 5.5, FULL via fetch summary; 208 undergraduates): correct OR 4.48 (2.92–6.89)
with both confidences controlled; confidence OR 1.25 (own) and 1.19 (partner) per point. Trouche, Sander & Mercier 2014
Exp. 4 (K6 2.2, ABS; 10-year-olds, intellective problems): the right member "nearly always managed to convince the group
even when she was not the most confident"; rates not read.
**Direction and size.** Confidence-only predicts OR(correct | confidences) = 1 and, at age 10, the right member winning
no more often than confidence predicts (≤ .5 when less confident). The in-world form predicts OR > 1, larger in more
knowledgeable pairs. **Sinks the in-world form** if the OR's upper CI is ≤ 1.5, or if the age-10 right-but-less-confident
member wins ≤ .5 of the time; **sinks confidence-only** if the OR's lower CI is ≥ 2 (adults: 2.92, already met) or the
age-10 share is ≥ .7 (judgement threshold for "nearly always"). **At school age this is not yet observable**: every
child source confounds correctness, confidence and reason quality (K6 3.3, 3.4, 4.1), and Trouche's rates are unread
(its preprint sat behind a bot wall). No dataset with answers, confidence and discussion at any school age is held or
open (`DATASETS.md` gaps: "School-age peer-instruction revotes").

### 3.2 In-world vs truth-wins: the higher partner regresses on a coherent wrong rule

**Observable.** Mean change in each partner's rule (or answer on an isomorphic item), by partner position, at a post-test
days after a no-feedback discussion; and the decline/improve ratio among pairs who argued.
**Targets.** Tudge 1986 (K6 4.1, FULL; 156 children aged 5–9, balance beam, forced agreement, no feedback): higher
partners −0.72 (treatment), −0.72, −0.65 (post-tests at about 4 and 34 days); lower partners +0.84, +0.68, +0.68;
arguing pairs declining/improving 24/33%, 22/22%, 27/29% (ratio 0.7–1.0); unsure higher with coherent lower partner:
6 of 13 declined, 1 improved. This is the re-specified M2 of the PREREGISTRATION correction; it is on-age.
**Direction and size.** Truth-wins predicts higher partners do not decline (mean change ≥ 0) and a decline/improve
ratio well under 0.5 among arguing pairs. The in-world form predicts both directions on trap items (a coherent wrong rule
carries a misconception reason, MIS_ARG × strength), so a higher-partner mean below 0 and a ratio near 1. **Sinks
truth-wins** if the higher-partner mean change is < 0 with CI excluding 0 (Tudge's −0.72 meets it, n per cell not
recorded in K6). **Sinks the in-world form** if, in the world's analogue of the design, higher partners' delayed change is
≥ 0 or the arguing-pair ratio is < 0.5. Mapping needed: "rule level" to the share of limit on the component, "coherent
wrong rule" to misconception strength, trap items only, delayed isomorphic item, pairs of different and equal level.

### 3.3 In-world vs truth-wins: the item type sets the direction

**Observable.** Wrong→right against right→wrong changes, or joint against individual accuracy, on items where the common
answer is wrong versus items where it is right.
**Targets.** Koriat 2015 (K6 5.4, FULL; 40 adult dyads): joint answers more accurate on consensually correct items (d =
0.66) and **less** accurate on consensually wrong ones (d = 0.66); disagreements follow the more confident member 58–65%.
Levin & Druyan 1993 (K6 4.2, ABS; grades 6, 8, 10): progress on the Piagetian speed problem, bidirectional change,
mainly regression, on the misconception problem (rates not read). Miller & Brownell 1974/75 (K6 3.4, FULL; age 7,
conservation): right answer wins 52 of 60 resolved pairs; on no-right-answer controls 41 vs 38.
**Direction.** Truth-wins predicts discussion helps on both item types. The in-world form predicts help on non-trap
items and a smaller gain, or a loss, on trap items with strong misconceptions. **Sinks truth-wins** if discussion lowers
accuracy on consensually wrong items (Koriat's adults already show it); **sinks the in-world form** if the trap-item
asymmetry wr/rw is at least as large as the non-trap one. Note that the registered `M1_asymmetry` harness reads trap
items only against a source pooling all ConcepTests, so **M1 as registered cannot carry this signature**; a
stratified M1 must be registered.

### 3.4 In-world vs null: discussion without feedback moves answers and later knowledge

**Observable.** Mean rule change with a partner against alone, no feedback; individual accuracy on an isomorphic item
after discussion among pairs where neither knew the answer.
**Targets.** Tudge & Winterhoff 1993 (K6 6.1, FULL; ages 6–8): no feedback with partner +0.70 / +0.57 against alone
+0.20 / −0.50 at the two post-tests (n 23 and 10); Tudge 1990: alone declined slightly, with a partner improved about
half a rule. `M1_neither_gain` (Smith et al. 2009, ABS): a gain "even when none of the students in a discussion group
originally knows the correct answer" (sign only).
**Direction and size.** The null predicts partner − alone = 0 and no neither-knew gain. **Sinks the null** if partner −
alone ≥ 0.3 rule levels with CI excluding 0 (the source gives +0.50 and +1.07, small cells). **Sinks the in-world form**
if the world's no-feedback partner effect at a delayed post-test is ≤ 0. The feedback × partner interaction (partner
halves feedback's effect, +1.80 alone against +1.05 with a partner) cannot be represented: the world has no feedback
condition.

### 3.5 Against the coded co-construction term (no rival in the record)

**Observable.** Rate at which an all-wrong pair or group reaches the right answer, when their wrong answers differ
against when they are the same.
**Targets and data.** Schwarz, Neuman & Biezuner 2000 (K6 4.3, ABS; grade 10 decimals): different-wrong pairs 7 of 7
had at least one become right, same-wrong pairs 0 of 3 (with a calculator to test). **On hand:** DeliData (adults, Wason
task, answers before and after group discussion) can split all-wrong groups by whether their selections differ.
**Direction.** The coded term depends only on both being wrong and their mean share of limit, so it predicts equal rates.
Sinks it if different-wrong groups reach the right answer at least twice as often as same-wrong groups, with a floor
passed on DeliData's group counts.

## 4. Conditions (proposed)

- **assessment_support:** dyad and group experiments: children 5–9 on the balance beam (Tudge 1986, 1990, 1993),
  7-year-olds on conservation (Miller & Brownell), adolescents on speed (Levin & Druyan), undergraduates in Peer
  Instruction (Crouch & Mazur 2001; Tullis & Goldstone 2020) and on general knowledge (Koriat 2012, 2015).
- **performance_regime:** experimental pairs on a single item, low stakes; forced agreement (as coded), which matches
  Tudge and Miller & Brownell but not Peer Instruction (66% keep their own answer on disagreement, Tullis & Goldstone).
- **measurement_assumptions:** observed answers; confidence self-rated where measured; "rule level" mapped to share of
  limit only by declaration.
- **temporal_scope:** immediate answer change; learning at post-tests 4 to 34 days later.
- **population_context:** children 5–9 and adults; ages 9–12 only through Trouche et al. (direction) and Levin & Druyan
  (from age 11, direction).
- **claim_support:** performance claims (answers after discussion; rule change at a delayed post-test).

## 5. Verdict

**C1-READY DRAFT, provided two targets are re-registered before any run.** Rivals and null are named; truth-wins and the
null have on-age, sized signatures from Tudge 1986 and 1993 (3.2, 3.4), and the coded co-construction term has one on held
data (DeliData, 3.5). The "M1 and M2 in doubt" blocker is addressed by not resting any signature on them: what is
needed is (a) the re-specified M2 (delayed rule or isomorphic-answer change by partner position, no feedback; Tudge 1986),
which the 2026-10-31 correction already promised, and (b) an item-stratified M1 (trap against non-trap items) with its
band taken from the undergraduate range (≈ 3:1, Tullis & Goldstone) rather than ≥ 5. **The weak point is confidence-only
at school age** (3.1): it is sunk for undergraduates (OR 4.48) but no source read separates confidence from correctness
in children with a number, and no school-age dataset exists. Reading Trouche et al. 2014 Exp. 4's rates is the cheapest
step that would size it; until then the vs-confidence-only signature is adult-only, which the conditions allow.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `discussion-persuasion` record, and K6 (Trouche 2014, Miller & Brownell 1974/75, Tudge 1986, Levin & Druyan,
Schwarz et al. 2000, Koriat 2015, Tullis & Goldstone 2020, Tudge & Winterhoff 1993/1996, and the pattern rows), and
DATASETS.md (DeliData). No model output was opened and the simulator was not run.

**Verified.**
- The figures match K6:
  - Tullis & Goldstone: correctness OR 4.48 (2.92–6.89), confidence OR 1.25 and 1.19, and 66% kept their own answer;
  - Tudge 1986: higher partners −0.72, −0.72, −0.65 and lower partners +0.84, +0.68, +0.68; arguing pairs 24/33%,
    22/22%, 27/29%; 6 of 13 declined against 1 improved;
  - Koriat: d .66 both ways and 58–65% follow the more confident member;
  - Miller & Brownell: 52 of 60 conservation trials and 41 vs 38 on controls;
  - Tudge & Winterhoff: +0.70 / +0.57 against +0.20 / −0.50, and feedback +1.80 alone against +1.05 with a partner;
  - Trouche Exp. 4: "nearly always", with rates not read.
- DeliData is listed in DATASETS.md.
- The null and all three rivals have signatures that are observable, directional and separating. Each sink rule could
  go either way:
  - 3.1: OR(correct | confidences) = 1 under confidence-only, > 1 under the form;
  - 3.2 and 3.3: the higher partner's regression and the item-type reversal, which truth-wins cannot produce;
  - 3.4: partner minus alone, against the null;
  - 3.5: different-wrong against same-wrong.
- The conditions are written. The blocker ("M1 and M2 targets in doubt") is answered by resting no signature on M1 or
  M2 as registered, and by naming the two re-registrations.

**Verdict: PASS.** It meets C1 as drafted. Notes to carry when it is applied:
1. Miller & Brownell's 52 of 60 are *trials* ending in agreement (50 pairs, two tasks), not "resolved pairs".
2. 3.1's sink for the form (OR upper CI ≤ 1.5) is a judgement. The form's own OR can be derived from the coded pull.
   On a non-trap item a wrong answer carries no reason, so the reason term is about ARG × follow × R (≈ 1.2 logits at
   follow .5 and R .6, an OR of about 3). Record that value beside the threshold.
3. The M1 and M2 re-registrations in §5 are still owed before any run reads 3.2 or 3.3 on targets.
