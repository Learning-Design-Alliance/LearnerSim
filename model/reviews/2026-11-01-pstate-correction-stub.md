# PSTATE: one procedure state per component per probe sitting (correction stub, committed alone before any code)

Status: correction to the answer process of the model's no-learning probe sittings, under PROCESS §10. Follows the
c4f design review (REDESIGN; B1 option a). Nothing implemented at this commit; no PSTATE value of any statistic
exists. FRAG is not part of this correction: FRAG_H stays 0 in every run below. FRAG's verdict (not
registered) stands; any FRAG redraft comes after this correction is decided, with that counterfactual verdict stated.

## Why (sources, not the candidate)

K44: answers to near-identical items in one sitting share the learner's procedure. Testlet-size dependence
(σ² ≈ .5 logit²) leaves a learner at P .5 disagreeing on ≈ .45 of pairs; Siegler & Pyke's HA .11 needs a near-discrete
shared state; Genz (SD7) finds 6.3% disagreement on an identical item repeated in one sitting. The model draws every
probe answer independently given q (diagnosis, `traces/es1_decomposition.py`: base ES1 HA .28 against .11; the
known state is almost absent on these items, so the excess is the per-item draw).

## Rule (switch `PSTATE`, default 0; **no constant**)

In `answer_kind` and `answer_short` (both no-learning; one rule in one place, review N3), the right/wrong uniform for
learner i on an item of component k is one uniform U[i, k] shared by every item of k in the sitting: right iff
U < p_item, with p_item the probability each function computes now. P(right) per item is unchanged exactly; two items
of one component agree except where U falls between their p (disagreement |p₁ − p₂|). ρ = 1 on principle (K44
implication 2: one procedure state), so nothing is fitted (review B3).
- U from `default_rng([seed, 4343, day, sitting, k]).random(N_LEARNERS)[idx]`, indexed by learner id (N6); the main
  stream's draw is still made and discarded, so `w.rng` stays aligned and PSTATE 0 is bit-identical.
- A sitting is one harness call: each harness that answers items calls `W.new_sitting(w)` once at its start; HC1 calls
  it again after feedback (feedback is learning). The token is kept across `W.branch`, so counterfactual branches read
  on one day share U (common random numbers; RF1, N6).
- Explicit choices (N1, N2): the shared U applies to the final p, so slips and recognition guesses are tied too
  (knowers' pair disagreement ≈ |p₁ − p₂|, against K44 SD8's ≈ .022; unsized whether twin slips correlate, P(known)
  ≤ .11 on these items). The MC landing, the misconception readout and FRAG's decision keep their own draws.
- Out of scope, disclosed: `attempt` (practice: one attempt per component per occasion in most days; the review's
  learner-level alternative is a later item) and `test_score`. `RESP_PERSIST` (learner × item persistence across
  days, default 0) is unchanged and independent (N4).

## Checks (checks.py, mutation-tested, before any run)

PSTATE 0 bit-identical (regressions); per-item P(right) unchanged (Monte Carlo, both functions); pair disagreement
equals E|p₁ − p₂|; independence across components and sittings; same U across branches within a sitting; lemma: every
single-answer cohort mean and KP-b's density diagonal unchanged in expectation (B2). Mutants: U per item; U shared
across components; U indexed by position in `idx`; no new sitting after HC1 feedback.

## Evidence run (spent seeds 0–4 only, full size, W1b base, harness switches on; FRAG_H 0)

Arms `base` and `pstate`, common random numbers. Reported: every carried and failing pattern's deciding keys under the
standing scorer, both arms (symmetric scrutiny). **Check rows, fixed now:**
- ES1_HA at PSTATE 1 within **.062–.158** (S&P .11; SE ≈ .016 assumed from equal variances and a 35/65 split of ≈ 110
  children, rule a; review B4). ES1_gap and ES1_LA reported (FRAG off: no prediction of sign).
- Report-only: identical item twice in one sitting (Genz SD7 .063 at 87%, physics, an upper bound on dependence);
  K44 SD5 split (≥ 1 inconsistent pair among firers vs non-firing low attainers).
**Predicted directions** (review B2 toys, assumed numbers): KP-b keys unchanged; **KP-c l1 and ratio fall (a harm is
foreseeable: ratio 3.42 in band 3–5 may leave it)**; EE1_top_over_bottom falls (LOO deciles sharpen); RF1_d falls (SD
of per-learner accuracy rises); HC1 moves (direction not predicted); KP-g no predicted sign; TK, PS4, KPa_diff, EE2
unchanged in expectation.

## Decision

The correction is adopted iff (1) the checks pass, (2) ES1_HA lies in .062–.158 pooled over seeds 0–4, and (3) a blind
review of this stub and the evidence finds no asymmetry. It is adopted whichever way the carried patterns move; a
pattern it moves out of band becomes failing on the base (no demotion, no re-tuning; §10). If (2) fails, PSTATE is not
adopted and ρ is not tuned. Effective from the next registration.
