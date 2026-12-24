# C1 draft: item-memory (Item memory: a fast trace and a stability)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record. PLAYBOOK §5 step 6 applies: the derivation in §3.1 must be
re-derived by a second reader before anything uses it.

**Rung blocker addressed** (`certainty.rung_blockers`): "C1: rivals have no falsification signature against the
in-world form; v7p5 not in world.py".

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: anything under `out/`
  other than this folder, `traces/`, `STATUS.md` result rows, `facts.py` or `world.py` runs, `out/audit/memory*.md`.
  The simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `item-memory` record in `mechanisms.yaml`; the strand files
  `a literature note` §§1–3 and "Patterns", `H1-repo-forgetting.md` §§1a–1c, 3,
  `K7-errors-feedback-recognition.md` §5.1; `world.py` code only (lines 373–387 constants, 736–737 `retrievability`,
  1613–1653 `update_stability` and the `mem` line, 722–733 `drift_resp`); `PREREGISTRATION.md` 626 (SP2 row), 700–702
  (TC1/J1/J2 rows) and 844–859 (v7p5 design, before its run); `DATASETS.md` head.
- **Model output seen incidentally, not used:** K11 contains the strand author's scratch re-implementation of
  `facts.py`'s rule on SP2 ("The question from the simulator", the "(derived)" `facts.py` v7n row of its §3 table, and
  its cascade prototype); a grep of PREREGISTRATION.md showed one-line v7p/v7p5 result fragments (lines 717, 727); the
  record's own rival text cites "TC1, J1, J2 on the facts harness". None of these numbers is used below. Every
  threshold below comes from a published source or from the in-world equation itself.
- Line numbers in the record's `current_form` are stale (world.py has moved): `retrievability` is now l.736,
  `update_stability` l.1613, the `mem` line l.1653.

## 1. The in-world form (as coded, read from world.py)

- Attempt logit gets `mem = MEM_FAST·exp(−lag/MEM_FAST_DAYS) + MEM_DUR·R`, with MEM_FAST = 1.2, MEM_FAST_DAYS = 1.2
  days (e-folding 1.2 d, half-life 0.83 d = 20 h), **MEM_DUR = 0.3**, lag in calendar days since the item was last seen.
- R = (1 + F·t/S)^−C, F = 19/81, C = 0.5, t = days since the last review of that item.
- After a non-guess retrieval: success S ← S·(1 + G_STAB·S^−S_EXP·(e^{R_EFF(1−p)} − 1)) (S0 = 1 from zero); failure
  S ← FAIL_FRAC·S = S/2; with feedback a failure keeps at least FB_S·S0; study grows S by STUDY_FRAC of a success.
- The persistent learner×item term `w.idio` (IDIO_SD 0.35) is static in the base (RESP_PERSIST = 0) and belongs to the
  response mechanism, not to this one.

## 2. Rivals and null (unchanged from the record; one re-scoped)

| id | mechanism | what it changes |
|---|---|---|
| null | no item memory: MEM_FAST = MEM_DUR = 0 | item history adds nothing beyond the component level |
| multiscale | MCM cascade (Mozer et al. 2009; K11 2.3): K stores at geometric time scales, a review feeds the scales that have decayed, success multiplies the gain | durability depends on which time scales a gap fed |
| v7p5 | persistent accessibility u per learner×item, drifting with U_TAU = 1 day, plus fresh noise S_RET (PREREGISTRATION v7p5) | the learner×item part of recall noise is a state that persists about a day |

**Re-scope note on v7p5.** v7p5 is a rival to how *recall noise* is decomposed, not to the fast trace or the
stability. In world.py the persistent learner×item term lives in the response mechanism (`idio`, `RESP_PERSIST`). Its
signature (§3.4) is written here because the record names it, but a reviewer should consider moving it to the response
mechanism's record, or naming the pair (item-memory, response) as one block for this test.

## 3. Falsification signatures

Each row: the observable, the target or data, the direction that sinks the in-world form, and roughly what size counts.

### 3.1 In-world vs multiscale: height of the spacing ridgeline (analytic bound)

**Derivation (from the equation; second reader required).** At a retention interval RI ≥ 7 days the fast trace is
1.2·e^{−RI/1.2} ≤ 0.004 logits, so between two spacing arms that differ only in gap, the item-memory term differs only
through MEM_DUR·R. Since 0 ≤ R ≤ 1, the logit difference between any gap and the zero gap is Δ ≤ MEM_DUR·(1 − R_zero)
< 0.3. For a logistic, d ln p / dη = 1 − p ≤ 1, so p_best / p_zero < e^{Δ} < e^{0.3} = **1.35**, at any baseline recall
and for any stability dynamics (G_STAB, S_EXP, R_EFF, FAIL_FRAC do not enter the bound). Other terms (component level,
`idio`, effort) are equal across arms in an item-level spacing design.

**Observable.** Cepeda et al. (2008) two-session design (session 1 to criterion, session 2 two retrievals with the
answer, final cued recall at RI 7/35/70/350 days): recall at the best gap ÷ recall at the zero gap.

**Target.** Registrable from the published table (K11 1.2; the pattern SP2-RI in K11's "Patterns" table; SP2 is already
registered for the facts harness, PREREGISTRATION l.626): observed ratios 1.10 / 1.59 / 2.11 / 1.77 at RI 7 / 35 / 70 /
350; Cepeda et al. 2009 Exp. 2, 6-month RI: 2.51 (K11 1.3). Pooled spaced vs massed retrieval practice g ≈ 0.74
(Latimier et al. 2021).

**Direction and size.** The in-world form is sunk (in favour of multiscale, which reaches these heights, K11 2.3) if
the observed ratio at any RI ≥ 35 days exceeds 1.35 by more than its sampling error. On the published values it does
at RI 35, 70 and 350 (1.59, 2.11, 1.77; per-cell N 23–75, so the band is wide but 2.11 is far outside). **So, if the
bound survives re-derivation, the in-world form is predicted to fail SP2-RI's height clause before any run.** This is a
statement about MEM_DUR's cap, not about the FSRS form: raising MEM_DUR above ln(2.11) ≈ 0.75 logits removes the bound
and leaves 3.2 as the test.

**Scope caveat.** Cepeda's material is adult trivia facts; the world's items are school maths problems. The record's
conditions claim "minutes to months" and "flashcard and platform recall logs", which brings this in scope. If the
claim is narrowed to platform maths items, the target becomes unobserved (no held corpus has randomised gaps; H1 §3:
"No randomised spacing data"), and 3.1 becomes a statement about where the mechanism may not be used.

### 3.2 In-world vs multiscale: location of the ridgeline as RI grows

**Derivation (structural, from K11 2.5 and the equation).** With one stability S′ after session 2, once RI ≫ S′,
R ≈ (F·RI/S′)^−C, so the ratio of recall between two gaps is (S′_g1 / S′_g2)^C, independent of RI: the ranking of gaps
stops changing and the optimal gap saturates. MCM's cascade predicts an optimum that keeps rising with RI while its
share of RI falls (K11 2.3, Mozer et al. 2009).

**Observable.** The same design: best gap at each RI, and best gap ÷ RI.

**Target.** Cepeda et al. 2008 interpolated optima 3 / 8 / 12 / 27 days at RI 7 / 35 / 70 / 350 (share 43% → 8%);
tested best gaps 1 / 11 / 21 / 21; Cepeda et al. 2009: ≈ 26–37 days at a 6-month RI (K11 1.2–1.3).

**Direction and size.** Sinks the in-world form (favours multiscale) if the observed optimum at RI 350 is at least
about 2× the optimum at RI 70 (observed 27 vs 12 interpolated) while the in-world form's optima at RI 70 and 350 are
within one grid step of each other. The tested-gap grid (best 21 at both RIs) cannot by itself separate them; the
interpolated optima or a registered finer grid (e.g. 14, 21, 28, 42, 56 days at RI 350) are needed. Sinks multiscale
(favours single stability) if the observed optimum stops rising beyond RI ≈ 70 on such a grid.

### 3.3 In-world vs null: the same-item advantage and its decay (data held)

**Observable.** Success on an item met before, over never having met it, at equal dosage and spacing, by lag
(the exposure study design; H1 §1a).

**Data.** XES3G5M and ASSISTments 2012-13 (on hand; floor passed): XES3G5M item rung over skill rung +0.54
[+0.50, +0.57] logits; "+1 to +1.7 logits within half an hour and nothing after three days";
exponential half-life 13.9 h [9.7, 18.8]. ASSISTments: the item-rung curve is positive (half-life 91 h), but
the item rung over the skill rung (V3) is +0.01 [−0.03, +0.04], so there the advantage is the skill's, not the item's.

**Direction and size.** The null predicts an item-over-skill advantage of 0 at every lag; XES3G5M's +0.54 with a CI
excluding 0 sinks the null on a platform that re-serves items, and ASSISTments' +0.01 sinks the in-world form there
(its fast trace predicts about +1 logit item-specific at short lags, which the V3 contrast would see). So the mechanism
holds only where items are re-served: **a condition, not a defect** (§4). Calibration check,
not discrimination: the in-world half-life (20 h) sits just above XES3G5M's exponential CI (9.7–18.8 h) and inside the
grey-box e-folding of 24 h; a re-measurement placing the half-life below 10 h or above 2 days would sink the 1.2-day
constant (MEM_FAST_DAYS), not the form. Multiscale predicts the same fast decay, so 3.3 does not separate it.

### 3.4 In-world (with the static response term) vs v7p5: does learner×item consistency decay with lag?

**Observable.** Correlation of a learner's surprise (residual) on the same item met again, binned by the lag between
meetings: < 1 day, 1–7 days, > 7 days.

**Data.** Held: `a separate study` R1 (XES3G5M and ASSISTments; the estimates are withheld until the
study is published), pooled over lags; a lag-binned re-read is registrable on the same corpora. Literature:
TC1 (Estes, Hopkins & Crothers 1960, two tests 2 and 5 minutes apart without feedback: P(c2 | c1) ≈ .71, P(c2 | w1)
≈ .09; PREREGISTRATION l.700, registrable from the source).

**Direction and size.** v7p5 (u drifting with τ = 1 day) predicts the residual correlation at < 1 day exceeds the one
at > 7 days by most of its size (e-folding per day); the in-world base (static `idio`, no drifting state) predicts it
flat with lag. Sinks the in-world base (favours v7p5) if the < 1-day correlation exceeds the > 7-day one by ≥ 0.03 with
a CI excluding 0 (the pooled values are 0.03–0.06, so a decay to near zero is what would count); sinks v7p5 if the bins
agree within ±0.02. TC1's P(c2 | w1) ≤ .20 at a 3-minute lag is a second test: with persistent variance 0.35² against
fresh logistic variance 3.29 (share ≈ 4%), the in-world base can reach a low P(c2 | w1) only through heterogeneity of
the state logit across items and learners, not through a persistent state; whether that suffices is a run question
(not answered here). Note the fast trace raises both tests equally at a 3-minute lag, so TC1 is a test of the noise
decomposition, not of item memory proper (see the re-scope note).

### 3.5 Secondary (direction only; not yet derivable without a run)

Failure followed by the answer: the in-world rule halves S, then floors it at FB_S·S0; ACT-R (Pavlik & Anderson) and
MCM (ϵ = 1 for an unsuccessful recall that is then studied) treat it as a full encoding (K11 2.1, 2.3, conclusion 3).
Observable: Rowland's (2014) moderator with feedback, testing effect by initial-test success (K7 5.2: larger at low
success). Whether the in-world form predicts the opposite ordering depends on FB_S against S/2 and was **not derived**
here; flagged for the second reader rather than written as a signature.

## 4. Conditions (proposed rewrite of `certainty.conditions`)

- **assessment_support:** fast trace: platform logs that re-serve the same item (XES3G5M; absent in ASSISTments 2012-13
  skill builders, absent by design in Eedi). Durable store: adult fact-recall spacing experiments (Cepeda 2006/2008/2009,
  Karpicke & Bauernschmidt 2011, Latimier 2021) and self-scheduled flashcard logs (FSRS). No school-maths data on the
  durable store (H1 §3: "No slow, durable item trace has been measured or tested").
- **performance_regime:** practice and delayed cued recall of a seen item; not first exposures.
- **measurement_assumptions:** observed correctness; recall (CR) not recognition (Cepeda's recognition gains are smaller).
- **temporal_scope:** fast trace minutes to about 3 days (measured); durable store days to a year (literature only).
- **population_context:** fast trace: Chinese primary maths platform users; durable store: adults. School-age durable
  item memory is out of evidence.
- **claim_support:** performance claims (P(correct) on a re-met item at lag t). No state claim about memory structure.
- **Not in scope:** platforms that do not re-serve items (the null holds there, 3.3).

## 5. Verdict

**C1-READY DRAFT.** Rivals and null named; signatures written against each on registrable literature targets (3.1,
3.2, 3.4 TC1) and held data (3.3, 3.4 R1); conditions rewritten. Two findings for the reviewer: (a) the analytic bound
in 3.1 says the in-world form, with MEM_DUR = 0.3, cannot reach Cepeda's ridgeline height at RI ≥ 35 days whatever its
stability dynamics, which, if it survives re-derivation, is a C4-relevant prediction made before any run; (b) the v7p5
rival tests the response mechanism's noise decomposition, not item memory, and is better recorded there.

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `item-memory` record in `mechanisms.yaml`, world.py (constants l.373–387 and 655, `retrievability` l.736,
`update_stability` l.1613, the `mem` line l.1653), K11 §§1.2–1.3 and the FSRS derivation (l.258–280), H1 rows l.37–41,
PREREGISTRATION l.626, 700–702 and 844–859. No model output was opened and the simulator was not run.

**Verified.** The in-world form in §1 matches the code (MEM_DUR 0.3, MEM_FAST 1.2, MEM_FAST_DAYS 1.2 d, so the half-life
is 20 h; FSRS F 19/81, C 0.5; FAIL_FRAC 0.5; FB_S 1.0; RESP_PERSIST 0). The §3.1 bound holds as algebra:
d ln p / dη = 1 − p ≤ 1 gives p_best / p_zero < e^{0.3} = 1.35. The fast trace at RI 7 is 0.0035 logits. Cepeda's
ratios (1.10 / 1.59 / 2.11 / 1.77), the optima (3 / 8 / 12 / 27 interpolated, 1 / 11 / 21 / 21 tested) and the 2009 2.51
match K11. The XES3G5M and ASSISTments V3 and R1 values match H1. TC1's .71 / .09 and v7p5's U_TAU = 1 day match
PREREGISTRATION. The null and the conditions are written.

**Verdict: REVISE.** The gaps:
1. **§3.1 does not separate the form from multiscale.** The draft says so itself: raising MEM_DUR above about 0.75
   clears the bound. That makes §3.1 a test of the MEM_DUR cap, which belongs in calibration (C3), not a signature
   against the rival. The bound also assumes that "other terms are equal across arms". In world.py they are not: the
   component level θ learns from the session-2 attempts, whose success depends on the gap, and it forgets between
   sessions. So "predicted to fail SP2-RI's height clause before any run" holds only on a harness that holds θ fixed
   (the facts harness, if that is what it does). Scope the sentence to that harness, or bound the θ route too.
2. **§3.2 is the real multiscale signature, but its verdict depends on an unchosen estimator.** Table 1's interpolated
   optima give 27 / 12 = 2.25 (sinks the in-world form). Cepeda's own fitted surface gives 23.6 / 17.1 = 1.38 (K11 l.95,
   104–107: "the optimal gap for the 350-day RI is 23 days"), which does not. Name the estimator that counts before any
   run. State the in-world form's predicted optima as well: derive them, or name the harness and seeds that will produce
   them. K11's FSRS-6 derivation (best gap saturating near 17–20 days) supports the direction, but it is FSRS-6, not this
   update rule.
3. **The v7p5 rival is answered only in part.** The record names TC1, J1 and J2. §3.4 covers TC1 and leaves it open as a
   "run question"; J1 and J2 are not mentioned. The lag-binned R1 signature leaves out that v7p5 re-encodes u at study
   (PREREGISTRATION l.848). On a platform with feedback, a re-meeting can reset u whatever the lag, so the decay that
   v7p5 predicts with lag has to be stated net of re-encoding. The thresholds (≥ 0.03 decay, ±0.02 agreement) sit at the
   size of the pooled effect (withheld until its study is published), and they need a detection floor at a planted τ = 1 day before either
   side can be sunk. The re-scope proposal (move the rival to the response mechanism) is reasonable. It is a reviewer's
   decision, so the rung blocker "v7p5 not in world.py" stays open until it is made.
4. **The null is not reconciled with the record.** The record's own harness note says the literal null
   (MEM_FAST = MEM_DUR = 0) "is not a null for P9" (it reads .382 there), and rig 1 used "stability never written"
   instead. §2 copies the literal null unchanged. Say which null each signature uses: for §3.3 the literal null is
   right.
5. **Two smaller source points.**
   - §3.3 says the fast trace predicts "about +1 logit item-specific" in the V3 contrast. V3 is "first exposure a day
     earlier" (H1 l.39), and there the fast trace is 1.2·e^{−1/1.2} ≈ 0.52. The direction stands; correct the size.
   - The half-life calibration check ignores the exposure floor's bias: a planted 16.6 h was recovered as 20.0–24.2 h
     (H1 l.37). The measured 13.9 h therefore probably overstates the true half-life, and the "below 10 h" sinking rule
     should be stated on the floor-corrected scale.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml`, `world.py` (constants, `retrievability`, `update_stability`, the `mem` line), `facts.py` (its
docstring and `sp2`), K11 §1.2 (Cepeda 2008's table, fitted surface and verdict, l.86-107), H1 l.37-41 and
PREREGISTRATION l.626, 700-702 and 840-860. No model output was opened and the simulator was not run. Seen and
disclosed: PREREGISTRATION l.727 and l.787 carry one-line facts-harness results (SP2 under v7p; TC1 under v7p); they
set nothing below.

**1. §3.1 is a calibration bound, not a signature (check gap 1).** Re-classified as the check says: the bound
p_best / p_zero < e^MEM_DUR = 1.35 is a statement about MEM_DUR's cap, and raising MEM_DUR above about .75 removes it,
so it bears on C3 (the size of MEM_DUR), not on multiscale as a rival. Its scope is also narrowed: it bounds the
**item-memory term's** contribution, and so the whole prediction only on a simulator statistic that holds the
component level fixed. `facts.py` is such a statistic (facts carry a static per-learner ease, 1 logit per SD of the
learner's level, and no component θ that learns or forgets). In world.py itself the component level θ learns from the
session-2 attempts, whose success depends on the gap, and forgets between sessions, so the spacing mechanism adds a
gap-dependent term and the bound does not hold for the world's full prediction. "Predicted to fail SP2-RI's height
clause before any run" is withdrawn as a world statement and kept only for `facts.py`.

**2. §3.2, the estimator named and the form's optima produced by a named statistic (check gap 2).**
- **Estimator that counts:** Cepeda et al. 2008's **reported optima** (interpolated from their table: about 12 days at
  RI 70, about 27 at RI 350), not the fitted surface (17.1, 23.6). Reason, fixed before any run and taken from the
  strand's own verdict (K11 l.104-105: "the surface is a smoothing device, not data: it misses the observed ratios at
  35, 70 and 350 days ... Targets should use the reported gains and optima"). Both values are known to this reviser;
  the choice follows K11's verdict, written on 6 Nov before this signature. The fitted surface is reported beside it.
- **Statistic:** the growth of the optimum, opt(RI 350) ÷ opt(RI 70), with the authors' own gap grids.
- **The form's optima:** produced by `facts.py`'s `sp2` paradigm (two sessions, session 2 a retrieval with the answer)
  extended to RI 350 on the same gap grid as Cepeda's RI-350 arm (0, 1, 7, 21, 35, 70, 105 days), seeds 0-2, N as in
  facts.py, computed before registration. Its direction is derived (§3.2's argument): with one stability S′ after
  session 2, once RI ≫ S′ the ranking of gaps is independent of RI, so the form's optimum stops growing; how close
  RI 70 is to that regime is what the run gives.
- **Multiscale predicts** an optimum that keeps rising with RI while its share falls (Cepeda's third and fourth
  constraints, which their own ACT-R and SAM simulations could not meet; K11 l.101).
- **Rules:** with R_form the form's computed ratio (a degenerate optimum at gap 0 at both RIs is read as a ratio of 1,
  since nothing grows): a reported ratio ≥ 2 × R_form (Cepeda's 27/12 = 2.25 against an R_form near 1 would meet it)
  **sinks the form in favour of multiscale**; a registered finer-grid replication whose optimum ratio is ≤ 1.2 with
  the form's R_form inside its interval **sinks multiscale**. The reported optima carry no interval (the cell means are
  in a figure only), so on the published values the first rule is read on points and recorded as provisional until a
  replication with intervals; a ratio between 1.2 and 2 × R_form decides neither.

**3. v7p5 (check gap 3).** Kept as a rival of item-memory (no re-scope is assumed; the re-scope proposal stays a
reviewer's choice, now not needed for C1). "v7p5 not in world.py" is a matter of implementing the rival for a test
(C4), not of specifying it, and is moved out of the C1 blockers.
- **TC1.** The ordering is derived: at a fixed total noise SD (v7p5 sets U_SD so that u + e has the SD of a standard
  logistic) and the same L distribution, moving variance from fresh noise into a persistent state raises the
  correlation of two tests minutes apart, so **v7p5 predicts a lower P(c2 | w1) and a higher P(c2 | c1) than the base**
  (static `idio` SD .35, fresh logistic noise). Both values are produced by `facts.py`'s TC1 paradigm (one study, two
  cued tests 2 and 5 minutes later, no feedback; the harness's difficulty rule putting first-test recall near .45),
  base and v7p5 (S_RET .32, U_SD 1.71, U_TAU 1 day), seeds 0-2, before registration. **Rules:** with m the midpoint of
  the two computed P(c2 | w1): Estes et al.'s value (≈ .09) with an interval including v7p5's value and wholly below m
  sinks the base in favour of v7p5; an interval including the base's value and wholly above m sinks v7p5.
- **J1 and J2** test v7p5's judgement layer (fluency cues read L plus ENC × u). world.py has no item-level judgement
  of learning, so the in-world form makes no prediction for them: they are not signatures for item-memory and are
  recorded as belonging to a metacognition record if one is written.
- **R1 by lag, net of re-encoding.** v7p5 re-encodes u at study (u ← max(u, fresh draw), v7p3), and on a platform with
  feedback a re-meeting ends with the answer shown, so u is partly reset after every meeting. The residual at meeting
  2 then correlates with the residual at meeting 1 through the part of u that survived re-encoding, times the drift
  e^{−Δ/τ}: **c_enc × e^{−Δ/τ}**, where c_enc < 1 is the same at every lag. So re-encoding lowers the level, not the
  decay: the ratio of the > 7-day bin's correlation to the < 1-day bin's is e^{−Δ/τ} averaged over the bins' lags, near
  0 at τ = 1 day (e^{−7} against e^{−.5}). The base's residual correlation is flat with lag (static `idio`): ratio 1.
  **Rules (ratio form, replacing the ≥ .03 and ± .02 thresholds):** a ratio interval including 0 and wholly below .5
  sinks the base in favour of v7p5; a ratio interval including 1 and wholly above .5 sinks v7p5; both only after a
  detection floor recovers a planted τ = 1 day in synthetic data of each corpus's shape (meeting lags, feedback, the
  pooled R1 sizes .028 and .061).

**4. Which null each signature uses (check gap 4).** §3.3 uses the literal null MEM_FAST = MEM_DUR = 0 (no item
history beyond the component), which is right for the same-item advantage. §3.2 and §3.4 are against multiscale and
v7p5, not the null. The record's rig-1 null for P9_testing ("stability never written") is a different null for a
different statistic (P9 reads stability's effect, and the literal null reads .382 there); it is not used by any
signature here. The record's first rival ("no item memory beyond the component") is this literal null, signed by §3.3.

**5. Source points (check gap 5).**
- V3 ("first exposure a day earlier", H1 l.39): the fast trace at a 1-day lag is 1.2 × e^{−1/1.2} = **.52 logits**, not
  "about +1". ASSISTments' V3 +.01 [−.03, +.04] excludes .52, so the direction and the conclusion stand.
- The half-life check on the floor-corrected scale: the exposure floor recovered a planted 16.6 h as 20.0-24.2 h (H1
  l.37), an upward bias of ×1.20 to ×1.46, so XES3G5M's measured 13.9 h [9.7, 18.8] corrects to about **9.5-11.6 h
  [6.6, 15.7]** (dividing by the two factors). The world's MEM_FAST_DAYS half-life of 20 h lies above that corrected
  interval: on the corrected scale it is a calibration miss (C3) for MEM_FAST_DAYS, not a sink of the form. The rule is
  restated on the corrected scale: a corrected half-life interval wholly below 10 h or wholly above 2 days sinks the
  constant; the corrected interval found here is neither, but excludes 20 h.

**Verdict after revision: C1-READY.** Gap 1: §3.1 re-classified and scoped; gap 2: estimator named, the form's optima
produced by a named statistic and seeds, direction derived; gap 3: TC1 ordered and sized by a named statistic, J1/J2
outside the form, R1 net of re-encoding with a floor, and the v7p5 blocker moved to C4; gap 4: nulls reconciled; gap 5:
both corrected.

**Revision round 2 (answering the first cross-family check, below).**
- **§3.2, a defined statistic with the form's value computed.** The optimum's ratio is dropped (0/0 where the surface
  has no interior optimum). The statistic is **ΔLR = ln[recall(gap 21) / recall(gap 1)] at RI 350 minus the same at
  RI 70**, gaps 1 and 21 being in both of Cepeda's grids: it asks whether longer gaps gain on shorter ones as the RI
  grows, which is what a rising optimum means, and it is defined whatever the surface's shape. The form's value is
  computed on the named statistic (`diag/c1_itemmem_optima.py`: `facts.py`'s sp2 paradigm and constants, Cepeda's
  RI-70 and RI-350 gap grids, seeds 0-9, N 1,500 a seed): **ΔLR = +.041, 95% [+.005, +.077]**. (The same run shows the
  form's surface nearly flat at both RIs, best/zero 1.00-1.12, so its "best gap" is sampling noise; that is why the
  optimum itself is not the statistic.) Multiscale predicts longer gaps gaining clearly more as RI grows (Cepeda's
  third constraint; their reported optima 12 → 27 days). **Rules:** a data ΔLR interval wholly above **+.077** (the
  form's upper bound) sinks the form in favour of multiscale; an interval that includes the form's +.041 and lies
  wholly below +.077 sinks multiscale. Data: Cepeda 2008's cell means are in their Figure 3 only (K11 l.94), so reading
  the statistic needs them extracted (C4); the reported optima (estimator item 2 above) stay as direction-only support.
- **R1 by lag, re-encoding derived from the rule as coded.** In facts.py v7p5 drift is AR(1): u ← ρu + √(1 − ρ²) U_SD ε,
  ρ = e^{−Δ/τ} (facts.py l.66-70), and re-encoding at a study is u_after = max(u_before, z), z a fresh draw (l.74-75).
  So u at the next meeting is u_2 = ρ^Δ u_after + (noise independent of u_before), and **cov(u_before, u_2) = ρ^Δ ×
  cov(u_before, u_after)** exactly; cov(u_before, u_after) depends on the max rule but not on Δ. The statistic is
  therefore stated on **covariances** of the residuals, not correlations (u_2's variance relaxes with Δ after a max, so
  correlations are not exactly proportional): the ratio of the residual covariance in the > 7-day bin to that in the
  < 1-day bin is the bins' mean of ρ^Δ under v7p5, near 0 at τ = 1 day, and 1 under the base (static `idio`; the
  fresh noise is independent across meetings). The rules of the first revision stand on this covariance ratio.

**Revision round 3 (answering the second cross-family check, below).** Two corrections first: (a) `facts.py` reads
an item as logit(R), not world.py's MEM_DUR × R, so it is not world.py's form, only a relative of it; the computations
below run both, plus the rival. (b) Round 2's ΔLR is withdrawn: computed for the rival as well (`cascade.py`'s
CFacts, the multiscale cascade with its committed constants), it gives about +.04, the same as the form's +.041, so it
does not separate them.
- **§3.2, an order statistic whose two predictions are computed.** Design: the two-session paradigm with a common gap
  grid at both RIs, 7, 14, 21, 28, 42, 56 and 105 days, final recall at RI 70 and at RI 350, the component level fixed.
  Statistic: whether any pair of gaps (a < b) **reverses order** between the RIs in the longer gap's favour (recall(a) >
  recall(b) at RI 70 and recall(b) > recall(a) at RI 350). Values (`diag/c1_itemmem_order.py`, expected recall pooled
  over seeds 0-9, each gap run on the same learners and facts):
  - world.py's form (MEM_DUR × R on a fixed component): flat to the fourth decimal at both RIs (.3343-.3342 at RI 70,
    .3230-.3229 at RI 350); no reversal. The MEM_DUR cap leaves the item term almost no gap dependence.
  - facts.py's form (logit R): recall falls with the gap at both RIs, the same order at both (7 best: .353 → .312 at
    RI 70, .184 → .165 at RI 350); no reversal.
  - multiscale (CFacts): optimum 28 days at RI 70 (.2863), 56 at RI 350 (.1416); **the pair (28, 56) reverses**
    (.2863 > .2837 at RI 70; .1399 < .1416 at RI 350), as does (28, 42).
  - Why the form gives none: with the component fixed, a gap acts on final recall only through the stability after
    session 2, and retrievability rises with stability at every RI; the computed values confirm it holds in expectation
    here despite the spread of stabilities across learners.
  - **Rules:** a registered paired design (gaps within learner on separate facts, the common grid above) in which some
    pair reverses in the longer gap's favour, both differences' intervals excluding 0, sinks the form in favour of
    multiscale; every pair's order preserved, with the (28, 56) difference at RI 350 having an interval that includes
    0 or favours 28, sinks multiscale on this statistic. The predicted differences are small (about .002-.003), so the
    design needs a detection floor at a planted reversal of that size. Cepeda's published grids share only 0, 1, 7, 21
    and 105, so the published table cannot read it (C4: a new design).
- **R1 by lag: demoted, not counted.** The check is right that cov(u_before, max(u_before, z)) depends on u_before's
  distribution, which depends on each pair's own history, so it need not be equal across lag bins; and the base's flat
  ratio also needs bins with comparable histories. R1-by-lag is kept as a further design with that caveat, and the
  counted signature against v7p5 is **TC1** (no feedback, two tests minutes apart after one study, so no re-encoding
  between the tests and drift of e^{−3 min / 1 day} ≈ .998), as in the first revision.

**Revision round 4 (answering the third cross-family check, below).**
- **§3.1 and facts.py.** The 1.35 bound is a statement about world.py's MEM_DUR × R on a fixed component only.
  Revision item 1's sentence keeping the "predicted to fail SP2-RI's height clause" for `facts.py` is withdrawn:
  facts.py reads logit(R), for which the bound does not follow. §3.1 is a calibration bound on world.py's MEM_DUR and
  nothing else.
- **§3.2, the rival's pairs named and the rules made two-sided on them.** The pairs multiscale predicts to reverse are
  **(28, 56)** and **(28, 42)** (computed, round 3). The statistic for each is the RI-350 difference d = recall(56) −
  recall(28) (and recall(42) − recall(28)), in a design where the same pair's RI-70 difference favours 28 (the rival's
  and the form's shared RI-70 order; if the RI-70 order already favours the longer gap, the pair is not a reversal test
  and is not read). Predicted RI-350 differences: multiscale **+.0017** for (28, 56) and **+.0013** for (28, 42); the
  world's form 0 to four decimals for both, facts.py's form **−.0055** and **−.0032** (shorter better).
  **Rules, per named pair:** an RI-350 interval wholly above 0 that includes the rival's predicted difference sinks the
  form in favour of multiscale; an interval that excludes the rival's predicted difference and includes the form's (0
  for world.py's form) sinks multiscale on that pair; any other outcome decides neither. A detection floor recovering a
  planted +.0017 comes first, which at these sizes means a very large paired design: recorded as the cost of this
  signature, not hidden.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the pass
used; $0.03-.05 a call). Four rounds:
1. REVISE: the form's optima not stated, and a 0/0 ratio; the R1 re-encoding factor not constant. Round 2.
2. REVISE: ΔLR did not separate (multiscale computed to the same value); cov(u_before, max(u_before, z)) depends on each
   pair's history. Round 3 (an order-reversal statistic, computed for both forms and the rival; R1 demoted, TC1
   counted).
3. REVISE: §3.1 still claimed for facts.py; the reversal rule had to name the rival's pairs and exclude its predicted
   difference before sinking it. Round 4.
4. **PASS**: all five gaps answered; new problems none ("the world-form difference rounded to zero should be read at
   its stated four-decimal precision, not as an exact algebraic zero").
