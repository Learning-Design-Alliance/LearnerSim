# PSTATE correction: blind review, decision condition (3)

Date 2026-11-01. Review of the stub `2026-11-01-pstate-correction-stub.md`, the code, and
the evidence `out/PSTATE-EVIDENCE.md` with its ten json files (spent seeds 0–4).

**Verdict: ADOPT WITH A DISCLOSED SCOPE LIMIT.** Conditions (1)–(3) of the registered rule are met. The code is
adopted exactly as registered: ρ = 1, scope "every item of k in the sitting", guesses tied. KP-c becomes failing on the
base and is not demoted or retuned. The record must also say that the scope is sourced only for near-identical
same-cue items, and that three rows show it over-applied (B1).

**Read.** REVIEWER-BRIEF, PROCESS §10, the stub, the c4f design review, the last three PREREGISTRATION sections, the KP
rows (l. 243) and instrument choices (l. 2240–2265), K44, K41, K1 §3.2–3.3, the diffs, checks.py `PState`, and every
numeric key in the json files. **Not opened:** any of the programme's private research folders, `a separate study`,
anything for seeds ≥ 32. No model was run, so checks.py was read but not re-run. One toy used **assumed** numbers
(working copy only, no model import).

## 1. The registered rule

- **(1) Checks.** Every check and mutant named in the stub is in `PState` (bit-identity at 0, marginal, pair
  disagreement, independence across components and sittings, learner-id index, branch token, alignment, B2 lemma, HC1
  sitting). reports 118 OK. Not re-run here.
- **(2) ES1_HA** is .089 pooled, inside .062–.158: **PASS**. Seed 4 alone is .061, but the rule is pooled.
- **(3) Order.** Stub 13:01 → report script and job 13:10 (seeds 0–4 hard-guarded) → code 13:12 → M1 sitting 13:15
  → evidence 13:28. Nothing changed after results.
  - came before any run, and says no harness statistic was computed. Its only effect is on M1, which is
    in doubt and not live, so it cannot reach the decision.
  - The base arm reproduces the W1b carried list (24 rows) and KP-c's base values (.744, 3.42) quoted in the c4f review.
- **Symmetry.** I compared all 357 numeric keys across arms. 48 moved, all of them harness reads, and no main-world key
  moved. Every registered direction held:
  - KP-b unchanged (lemma); KP-c falls; EE1_top_over_bottom −[sealed]; RF1_d [sealed] → [sealed].
  - HC1, KP-g, TK, KPa_diff and EE2 within noise.
  - The largest unlisted move is PS4_other (−1.7 base SD, a report key).
  - M2's 4 → 3 is seed noise: the paired difference has SD .023, seeds flip both ways (1 and 3 lose, 2 gains), and M2
    is in doubt.
- **Asymmetry.** The report puts the unfavourable rows up front (KP-c harm, ES1_LA, PSTATE_repeat). The rows it leaves
  out lean against adoption, not for it: ES2 (N3) and SD5 (B2). **No asymmetry that favours adoption.**

## 2. KP-c: scope error, or a real base failure?

**Both, and that is why the verdict is not DO NOT ADOPT.**
- **The scope is over-applied.** K44 sizes ρ ≈ 1 only for near-identical, same-cue pairs (SD4, implication 2). PSTATE
  ties every item of a component, across framings, difficulty and guesses. Three sourced rows that played no part in
  sizing it say this is too strong:
  - **K1-c (KP-c):** Bao & Redish's l1 .74–.82 and ratio 3–4 reflect learners mixing models across a concept's
    contextually different items. Smith & Wittmann (K1 §3.3) also find mixing within one context. PSTATE makes
    learners nearly pure on the right/wrong axis: ratio 1.99.
  - **K44 SD1:** same-stem, non-identical maths items carry only σ² ≈ .5 (ρ ≈ .4 by the c4f review's copula reading).
  - **K44 SD7:** an identical item repeated in one sitting shows .063 discordance (band .04–.09). PSTATE_repeat gives
    .020. As a share of discordance under independence that is ≈ .10, against ≈ .28 for Genz at 87% (derived; assumes
    homogeneous accuracy). Genz's switchers are mostly low scorers who guessed, and PSTATE ties guesses (stub choice N1).
    So ρ = 1 is too strong even for identical items.
- **Yet KP-c's base pass was not evidence for the base.** On the base, KP-c's mixing came from independent coin flips
  at p ≈ .5, the same local-independence artefact that put ES1_HA at .278, 2.5× the source and outside the band. This is
  the C4 lesson from the v8f screen: a pass for the wrong reason.
  - The base fits K1-c and fails K44-SD4; PSTATE does the reverse. Neither represents dependence that varies with item
    similarity, which is what the sources jointly describe.
  - The registered rule picks between these two mis-specifications, and it foresaw this exact harm (c4f B2, stub).
    Refusing now because the predicted harm happened would be deciding after results.
- **Toy (assumed numbers; 5 items, 3 school-framed + 2 everyday, misconception firing kept independent).**

  | Dependence | l1 | Ratio |
  |---|---|---|
  | Independent | .80 | 7.0 |
  | ρ = 1 on all five items | .67 | 2.5 |
  | ρ = 1 within each framing only | .75 | 4.1 |
  | Copula ρ .38 | .76 | 4.7 |

  So the scope question is real. But **ES1 reads school-framed items only, so a framing split leaves the ES1 check
  unchanged by construction and gives KP-c back for free.** That is the signature of a rescue, and it is why KP-c
  cannot be evidence for one.

**Under §10, what may follow:**
- **May.** Register a similarity- or framing-dependent dependence, or untie recognition guesses, as its **own
  correction**:
  - a new stub committed before code, stating that it was prompted by KP-c's loss under PSTATE;
  - its structure (which item relation gets which ρ) set from sources (K44 SD1, SD12; K1 §3.3; Genz's guess
    composition), not chosen because it restores KP-c;
  - constants fixed on principle or sized from a source row. SD7 may size; it is already seen, so it cannot test.
- **Evidence it could have.** Only rows not yet computed under PSTATE, sized and banded before any run. For example:
  - discordance between same-concept items in different contexts, from a source other than Bao & Redish 2006 (Singh
    2008 isomorphic pairs, which K44 did not reach; an FMCE cluster);
  - within-context against across-context consistency of correct-model use, once sized (K1-g is a judgement band);
  - SD1-type testlet dependence on same-component, different-stem items, as a check.
- **May not.**
  - Tune ρ, scope or guess-tying toward KP-c or SD7 inside this correction.
  - Count KP-c's return as evidence: in any later correction, KP-c is a no-harm or report row only.
  - Make FRAG's adoptability depend on such a correction (§3 F7).

## Blocking

- **B1. Record the decision with its disclosure** (PREREGISTRATION and STATUS, in the same commit as the adoption).
  - PSTATE adopted from the next registration.
  - KP-c moves to failing on the base (carried 24 → 23). The cause is PSTATE's scope, foreseen in c4f B2; KP-c is not
    demoted and its band is not touched.
  - Scope limit: ρ = 1 and guess-tying are sourced only for near-identical same-cue items. Their extension to all items
    of a component is unsourced and contradicted by K1-c, SD1 and SD7. The base's probe consistency is therefore
    overstated for dissimilar items and repeats.
  - Name the possible follow-up correction and its §10 limits (§2).
- **B2. Report the stub's registered SD5 split** (firers against non-firing low attainers with ≥ 1 inconsistent pair)
  on spent seeds 0–4, in both arms.
  - It is missing from the evidence.
  - It is report-only and cannot change this verdict.
  - It blocks the FRAG redraft, not the adoption: it is FRAG's mechanism baseline.

## Non-blocking

- **N1. The ES1_HA pass comes from item spread, not from a state.** With identical-item discordance at .020, the .089 is
  almost all E|p₁ − p₂| from δ (SD .6), idio and per-call effort, as c4f B3 foresaw. As an unfitted check it is
  legitimate, but it is weak evidence for a procedure state.
  - Like for like, the source's correct-vs-wrong part of HA is ≈ .11 × .67 ≈ .074 (K41 ES3; derived). The model's
    .089 is all correct-vs-wrong (ES3 = 1).
- **N2.** PSTATE_repeat at .020 lies below SD7's report band. Recorded; no action under this rule (§2).
- **N3. ES2 (unregistered, K41 report-only)** goes from LA .31 / HA .68 to .12 / .29, against .79 / .51 in the source.
  The model has 3–5 pairs per learner where the source had 8, so the levels are not comparable, but the overshoot runs in
  the same direction. Report it next time.
- **N4. M1's second sitting** ("discussion is learning") is not applied to M2 or M3, where discussion and
  revision also teach between items of one component. No check covers it.
  - Make it one rule in one place, prospectively: any learning call starts a new sitting, enforced in world.py rather
    than per harness.
  - It does not affect this decision, because M1–M3 are in doubt.
- **N5.** `pstate_report.py` silently skips keys that do not exist (PS4_r, TK_gap) and prints no deciding keys for
  failing patterns. Make missing keys an error, and print a full moved-key table so symmetry is on the record. The scan
  in §1 covers this run.

## 3. What the FRAG redraft must carry

- **F1.** The base is PSTATE as adopted. State the counterfactual verdict (c4e: not reached, not registered). The pstate
  arm here is the PSTATE-alone reference on 0–4; keep a FRAG_H 0 arm on every counted seed.
- **F2. Gap to close.** ES1_gap is −.057 against .10 (band .019–.181). LA must rise by ≈ .13–.15 while HA stays within
  .062–.158, and FRAG raises HA too (double fires; c4f Q3). Register a toy-derived H\* range, with predicted LA and HA,
  before running. If the gap is unreached, PSTATE is not retuned.
- **F3. ES1_LA is .032 against .21.** PSTATE removed most of the base's LA (.100), which was also coin flips.
  - By K41 ES3 (derived), the source's LA is ≈ .13 correct-vs-wrong plus ≈ .08 wrong-vs-wrong.
  - **ES3 = 1.000 in both arms**: the model produces no wrong-vs-wrong inconsistency at all, where the source has
    ≈ .65 correct-vs-wrong.
  - FRAG must predict ES3 for the bottom group (falling toward ≈ .65) and report it as the key mechanism check (K41
    implication 6). A FRAG that reaches LA only through correct-vs-wrong alternation passes ES1 for the wrong reason.
- **F4. FRAG's decision draws are per item**, so FRAG brings local independence back for firers. Decide on sources,
  before calibration, whether the fragment state is sitting-level (K44 SD5: perseverators 36% against variable learners
  78%). Use the SD5 baseline from B2.
- **F5. KP-c is failing on the base.** FRAG's per-item firing should raise l1 and the ratio. Predict that in FRAG's stub
  and report it, but never credit it or tune toward it. KP-b stays carried with c4f B6's prediction.
- **F6.** ES1 pairs number 3–5 per learner (source 8). ES2 is not comparable in level.
- **F7. Order.** If a PSTATE scope correction is to be drafted, decide that before FRAG's calibration starts. Otherwise
  FRAG's adoptability would again depend on a correction made after its exploration began, which §10 answers with a
  second redraft. A framing-only split would not move ES1; a similarity (δ) split or untying guesses would.
