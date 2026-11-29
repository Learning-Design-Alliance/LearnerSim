# Review: instrument per harness (QUEUE 2c), 2026-10-31

Plan `reviews/2026-10-31-instruments-plan.md`, evidence `out/INSTRUMENTS.md`, against world.py, patterns.py, response.py, checks.py (16 run, OK, 1 skipped) and the sources. No code edited, nothing run beyond checks.py.

**1. Source facts: the verified rows hold. HC1 and PS4 can now be marked verified. M1's option count is still unread. M2 and M3 must be fixed now.**
- KP-b/c: I read Table 1 of the Bao & Redish preprint (arXiv physics/0207069). Q5 d|abc|e, Q9 ad|bc|e, Q18 b|ae|cd, Q22 ad|bce|none, Q28 c|ade|b give expert/naive/null counts 1/3/1, 2/2/1, 1/2/2, 2/3/0, 1/3/1. A blind guess therefore lands 7/25, 13/25, 5/25 = .28/.52/.20, as the plan says.
  "(221)T/5" and "random guessing ... cannot be distinguished using an analysis based solely on scores" are quoted correctly. Fig. 3 shows options A–E.
- KP-a: K16 §2.1 has "exam = school-framed, open-ended, graded; FCI = everyday-framed, multiple choice, ungraded" and "36% choose (a)".
  .78 = 36/46 counts option (a) only, but Bao & Redish map Q18's naive model to **a and e**. So KP-a's `lures=1` and KP-b's `lures=2` on the same
  FCI item are both right, each for its own statistic. The registration should say so.
- TK: the Sadler et al. 2013 full text says "these five-option multiple-choice test items". RF1: PMC8784251 Table 3 gives Likert 5, mixed 13, MC 9, open 10, T/F 4,
  NR 3, and "the type of outcome test did not significantly influence the effectiveness" (Q_b(5) = 3.76, p = .58). EE: DIFFICULTY-SOURCES:157, from
  Wang et al. 2020, "Four options, one correct". All verified.
- HC1 is verified, but only from a secondary source (a search excerpt of a Metcalfe-lab paper). It was a short-answer test of general-knowledge questions (Nelson & Narens norms), with a 7-point
  confidence scale and feedback, and a retest after 5 minutes. The final test asked for "three responses", but the sentence is truncated. CR is right. Reading one answer at retest is
  the defensible reading. Mark it "V (secondary)".
- PS4 is verified from the full text (JPSP 36, p. 453): "a three-dimension, two-choice discrimination problem", 8 training and 4 test problems, with
  Levine blank trials. The source's outcome is strategy class (useful strategies vs stereotypes such as position perseveration), not trial accuracy.
  So `Instrument(True, 2)` matches only the answer format. PS4 stays a check.
- M1: still I. Smith et al. 2009 is described only as "usually multiple-choice", and no option count was found. Crouch & Mazur's notes record none either.
  M2: three outcomes (left, right, balance) is the balance-beam task, but the notes do not record Tudge's response format. His statistic is change in
  Siegler rule, a classification that filters guessing. M3: Becker 2017's numeric estimates are CR. The plan's "decide when un-doubted" leaves M3 open, and it has to be closed before the run.
- KP-b/c framing: yes, by the source. Bao & Redish's five items are FCI items, and the FCI is everyday-framed (K16: Saul, Redish). It is not feasible as
  written, though. P(trap and everyday) = .4 × .5 = .2 per item and there are 20 items per component, so a component has 4 everyday traps on average and five or more only
  about 37% of the time (binomial, calculated). Fewer items per learner also changes KPc's eigenvalues. Decide it in this registration, not after 2c's outputs.
  Either keep the mixed five and disclose the deviation, or register a world change that guarantees five or more everyday traps per misconception component.

**2. Design: right, with one fix (one place for the elimination formula). P4's change rests on the code, not on P4's source.**
- `c + (1 − c)(q + rec)` with c = keyed/options equals q + rec + (1 − q − rec)·keyed/options: an even guess over all options once production and recognition fail.
  Recognition targets the keyed answer, which on model-scored items is an expert option, so "recognition toward expert only" is already what the formula does.
  Q9 and Q22's second expert option ("having the correct model does not imply having the correct answer") is reached only by guessing. Disclose this; it needs no change.
- `lure_pick` does not double-count. It replaces the `1/3 + 2/3·frac` that sits inside the USE_ELIM branch and acts only on `~right`. `intuitive_fires` is drawn
  independently and OR'd in, as `pick` excludes `miserr` in `attempt`. At frac = 0 it equals a uniform wrong guess, so the blind split is reproduced.
  Disclose that `1 − lure[item]` stays one scalar per item, whatever `lures` is. Fix: `attempt` keeps its own literal `1 / 3 + 2 / 3 * fr` (world.py:1222), and the
  checks.py:171 guard catches neither copy. Route `attempt` through `RSP.lure_pick()` (exact, see 3) and add the pattern to the guard. Disclose the scale of the change: a blind wrong answer becomes naive in 13/18 = .72 of cases on FCI_FM, against 1/3 today.
- P4: the source row is I (a meta-analysis, posttests "mixed"). `fmt="cr"` is justified because a composite item should never be MC (see 5). Use that as the grounds. KP-g on its own CR branch is right. Kind 1 then comes from `intuitive_fires` alone, which matches coded interview answers.

**3. Exact defaults: the formulas are exact, but the plan's exactness claim does not hold as written.** chance() = 1/4 is 0.25 exactly, and 1 − c = 0.75 exactly. In
`lure_pick`, `1/3` and `(3−1)/3` are the same doubles as the literals 1/3 and 2/3, and `(2/3)*frac` matches Python's left-to-right `2 / 3 * x`. `floor` and
`np.where` on a Python bool are unchanged. Branches are deep copies (world.py:1902–1907), so the extra elimination draws cannot move other harnesses.
The problem is that "with every `inst` unset the step-3 file is reproduced" does not hold. Seven changes are not gated by `inst`: the EE and HC1 confidence lines, `_retrieve`, EE dropping its `item_mc`
filter (more items, so the rng(7801) draws shift), the KP-g branch, P4's `fmt` and the RF1 alternation. Gate them all behind one switch (e.g. `RESP_INSTRUMENT`, 0 = step 3) and record its state in the output.

**4. Tuning risk: no parameter is fitted, but twelve choices are discretionary. Fix each by argument, in the registration, before any run.**
(1) FCI_FM item order: Q5, 9, 18, 22, 28 onto `trap_items[:5]` in index order, with no permutation tried. (2) KP-b/c framing: see 1. (3) KP-a's `lures=1`: fixed by the
band's own count of option (a). (4) RF1: half and half because "mixed" is the plurality category (13/44). Which items take which format is fixed by item-index parity. The pure
arms are diagnostics, not verdicts. (5) Unread option counts (RF1's MC, M1): one declared rule, "unread → 4, the model default", not a per-harness choice.
(6) M2, MC3 vs CR: one principle for all harnesses, "a harness takes the format of the answer it reads; test scores stay CR as latent stand-ins". Under that rule M2 is MC3.
(7) M3 CR now. (8) PS4 MC2 now (verified). (9) EE item set: all trap items (Eedi has no CR). The EE2 framing doubt is resolved separately and not revisited on 2c's
outputs. (10) HC1: CR at both first answer and retest. (11) `_retrieve`: factor order as in `answer_short`. (12) Whether the composite fix (see 5) joins this batch.
Pre-commit: no instrument is revisited after outputs, unless a source misreading is found by reading and is documented.

**5. Side finding: a bug.** The rest of `attempt` treats composites as non-MC. The forced path masks `& is_short` (1122), `kn` = 0 and `notice` = 1, and `pick` and the trap checks
require `is_short`. Only the `fmt=None` path leaks `item_mc`. Recognition then uses `w.fam[idx, 0]` (1121, 1124), the familiarity of global component 0. For P4's
science composite that is a maths component. No source supports MC composites. Fix: `mc = (w.item_mc[item] if fmt is None else np.full(n, fmt == "mc")) & is_short`,
behind a switch (0 reproduces), registered as a bug fix like "the guessing floor". It moves practice, and through learning every statistic. Batch it into the single re-baseline only with its
own switch-off diagnostic on seed 0, and check 2c's exactness with that switch off.

**6. The registration and adoption plan must contain:** (a) the switch(es) and their recorded state, with the claim that switch 0 reproduces the step-3 file bit for bit,
and that every statistic outside the moved list is identical with the switch on. (b) The plan's checks.py tests (a)–(c), plus four more. The lure split under FCI_FM with q = rec = frac = 0 must be exactly 7/25, 13/25, 5/25. The guard
must reject `1 / 3 + 2 / 3` and `keyed / options` outside response.py. `INSTRUMENT` must cover every listed harness, with no run-time override. Switch 0 must equal step 3 for
`answer_kind`/`answer_short`/`_retrieve` and the EE/HC1 confidence on a fixed branch. (c) ONE re-baseline batched with step 3: wind tunnel seeds 0–4 and full base 0–8,
with old runs kept as `*-pre2c`. Seeds 1–4 give each moved pattern's verdict, whichever way it falls, and KP-b is reported as an instrument correction. (d) Pre-2c marks on KP-a/b/c/g, TK,
RF1, P4, EE, HC1, M1–M3, PS4 and LDf in status, diagnostics, history, `design_checks.py` and `explore_confidence.py`. (e) The registration text extended to name EE MC4,
HC1 CR, M1 (default 4), M2 MC3, M3 CR, PS4 MC2, the option-count rule and the format principle in 4(6). State that KPa_diff now carries the source's own format confound.
(f) The KP-b/c framing decision and the composite-fix decision. (g) INSTRUMENTS.md updated to show HC1 and PS4 as V.

**Verdict: PASS WITH CHANGES.** (1) One switch gating every 2c change, and the exactness claim restated against it (3). (2) `attempt` routed through `lure_pick`, with the guard extended (2). (3) The twelve choices in 4 fixed in the registration, with the format principle and the unread-option-count rule. M3 and the KP-b/c framing
decided now. (4) P4 grounded on the composite bug, and that bug registered as its own switched fix (5). (5) The adoption items (a)–(g) in 6.
