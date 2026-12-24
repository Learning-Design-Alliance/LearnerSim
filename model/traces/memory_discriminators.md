# Memory discriminators: separability check before any data search (PROCESS 26)

Decision (`the earlier decision log (not in this repository)`) retired P3 and named three candidate discriminating predictions; PROCESS
26 requires each to pass a separability check on simulated data, at the real candidate corpora's sample sizes, before
any corpus is sought or read. Simulator output only: no corpus outcome is read, nothing under the programme's private research folder or
`a separate study` is opened, and `world.py` defaults are not changed. Inputs read:
`traces/p3_misclassification.md` and `.py` (machinery reused), `reviews/2026-11-03-memory-trio-design.md` §7,
`reviews/2026-11-04-adversary-memory-trio-rereview.md`, `mechanisms.yaml` (`memory-forgetting`, `spacing`),
the maintainer's dataset index (§1a, §2.1, C1-C3) and `a separate study` (positivity counts only).
Script: `traces/memory_discriminators.py`. Output: `traces/memory_discriminators.json`.

## 1. The rule (written 4 Nov 2026, before the script was written or run)

**Models.** The four of: TRIO (`MEM_FLOOR` 1), R1 power law without floor (`MEM_FLOOR` 2, `MEM_C` = c),
R2 storage/retrieval (`MEM_SAV` on the trio), R3 interference (`MEM_INTF` on the trio). Six pairs. CURRENT (the
`world.py` form) is reported beside them and does not enter any verdict. None of the four is built, so, as in P3,
each model's prediction is its **closed form applied to real simulator states** harvested read-only.

**States.** Current base (world defaults plus the `base-s2` harness flags `INSTR_2C, COMPOSITE_CR, HARNESS_1101,
HARNESS_1101B, PSTATE, GUESS_NO_RETRIEVAL, COPY_NO_RETRIEVAL` = 1, set in the trace's process only), **spent seeds
0, 1, 2**, N 500, school days 0 to `SUMMER_AT` (term). A state is a learner-component **at the end of a day on which it
was used** (practised or taught), i.e. the start of a possible gap; a fixed 30% of them are kept (own stream). Each
records θ, θ0, peak, L, the world's half-life h, the number of `SP_FAIL` shrinks since the component's last lesson
reset, the trio's n_eff (P3's E4 counter, both constant sets), the raw count of counted session days, storage
S = the sum of the component's positive day-gains so far (never decays), `rate(w, i)`, and three fresh practice
items on k (`item_a`, `delta_item`) for return attempts 1-3. Wrappers on `decay_to`, `space`, `lessons` and
`school_day` call the originals unchanged and draw only from their own stream. The learner's new gain per school day
(sum over components of the positive day-change in θ) is recorded for R3's clock.

**Common closed-form pieces** (P3's, unchanged unless said).
- Return probability p = σ(a·(1.6 ln(θ/.6) − δ)); effort, overload, idiosyncratic and observation terms left out.
- No use of k during the gap; the clock starts at the state.
- TRIO: h_T = min(2000, h / .85^shrinks); f = σ(MF_B0 + MF_BN ln n_eff), Table 4 arithmetic (−4.51, 1.03, .55),
  not a fit; floor = min(peak, θ0 + f·max(0, peak − θ0)); θ_t = floor + (θ − floor)/(1 + τ/h_T) if θ > floor, else θ.
- R1: θ_t = θ0 + (θ − θ0)(1 + τ/h_T)^(−c) if θ > θ0; primary c = 1 (`MEM_C` default); c .5 and 1.5 sensitivities.
- R2: the trio's decay; every practice gain while θ < peak is multiplied by 1 + SAV_K·S/L. SAV_K has no source;
  primary 1 (as P3), sensitivity 5, and the SAV_K at which each R2 pair would reach 2.8 SE is reported.
- R3: the trio's decay on an interference clock: calendar day d advances τ by (1 + W·g_i,d)/m, g_i,d learner i's new
  gain that day (0 at weekends and over the 84-day summer, `SUMMER_USE` off), m the population mean of (1 + W·g) over
  one cycle (term calendar days plus summer), so the yearly mean loss is held fixed. Learner i's term clock rate
  r_i = its mean over term calendar days; summer rate 1/m. W has no source; **primary W·ḡ = 1** (ḡ the mean school-day
  gain: a mean gain day ticks twice as fast as a gain-free day); sensitivities W·ḡ = .25 and 4, and pure interference
  (rate ∝ g). In term, τ = r_i·t; P3's ρ = 1 is not used here (the derived r_i replaces it).
- Relearning gain after an attempt (for A): `attempt()`'s short-item rule with effort at τ = 0 and no overload:
  success G_PRACTICE·rate·σ(1.5)·(1 + RE_C(1 − p))/(1 + RE_C/2)·(1 − θ/L), failure the same with FAIL_LEARN in place of
  the effort bonus. R2 multiplies it (above); R1, R3 and TRIO do not. Same-day attempts: no decay between them.
- CURRENT (report): floor max(θ0, .5·peak), the world's h, calendar clock.

**Candidate A, savings.** Gaps t = 7, 14, 28 d. Return attempts 1-3 on three fresh items, same day.
- Statistic A0: mean accuracy on attempts 2 and 3 among episodes whose first return failed,
  E[(Y2 + Y3)/2 | Y1 = 0] (expectations exact over Y1 and Y2 per state; Y3 conditions on Y2).
- A1 (same given Y1 = 1) and the history contrast A0(top tercile of S/L) − A0(bottom tercile) are report-only.
- Expected structure, stated before the run: R2 differs from TRIO through the multiplier; TRIO–R1 differs only
  through the floor's effect on θ at the return (P3 showed this is tiny at these gaps); TRIO–R3 only through r_i ≠ 1.

**Candidate B, term vs summer loss.** Matched gaps G = 90 and 120 d. The same state is evaluated twice: a gap wholly in
term (τ = r_i·G) and a gap holding the 84 summer days (τ = 84/m + r_i·(G − 84)).
- Statistic B = mean p(summer gap) − mean p(term gap); the per-day-loss difference is −B/G, so the verdict on B is
  the same.
- Two independent arms of equal size at the real n (no infinite reference).
- Expected structure: TRIO, R1 and R2 are time-based, so B = 0 for each and their three pairs are 0 by construction;
  B can separate only R3 from the others.

**Candidate C, floor vs power law.** Gaps short 14 d, long 90 d (§7.2's final-gap bins 14-29 and 90+). Session bins
from the raw session count: few 1-3, many 8+ (§7.2's bins).
- C1 = mean p(few) − mean p(many) at the long gap.
- C2 = mean p(long) − mean p(short), all states; episodes split half short, half long (favourable: balanced).
- C3 = the interaction (few: long − short) − (many: long − short), report-only.
- Expected structure: R2 acts only after the first return, so TRIO–R2 = 0 by construction, and R1–R2 = TRIO–R1.

**Sample sizes.** Unit: learners, resampled with their own episodes (P3's machinery). Two levels per corpus:
- **Counted**: the positivity counts that exist. These are returns after a failure-with-answer
  (`retention-floor/README.md`), a subset of all returns, so for A and C they are lower bounds.
  - ASSISTments Longitudinal: 577 / 551 / 491 learners at ≥ 7 / 14 / 28 d, 1,174 events at ≥ 7 d (2.03 per learner).
  - EDM Cup 2023: 14,845 / 11,355 / 6,832 learners, 147,804 events at ≥ 7 d (9.96 per learner).
  - Gaps beyond 28 d use the ≥ 28 d count, an upper bound. Eedi: 2,692 readable pairs at ≥ 7 d (design note §7.2),
    taken as 2,692 learners with one episode each.
  - No count exists for B, or for Junyi 2018-19 and ASSISTments 2012-13.
- **Ceiling**: every learner in the corpus (atlas §1a/§2.1), each with 9.96 episodes, the largest events-per-learner
  ratio in any count. Learners: Longitudinal 1,709; EDM Cup 34,580; ASSISTments 2012-13 29,018; Junyi 72,630;
  Eedi 118,971.
- Which corpus enters which candidate (atlas):
  - A needs attempts 2-3 on one component after a gap: Junyi, ASSISTments 2012-13, EDM Cup, Longitudinal. Not Eedi
    (latest answer per question only).
  - B needs a summer inside a learner's span, at component level: Longitudinal (two summers inside; summer use NOT
    FOUND) and EDM Cup 2023 (2018-10 to 2023-01, so summers fall inside; per-learner summer returns NOT FOUND).
    Not Junyi (the year starts at the end of the summer), ASSISTments 2012-13 (one school year), Eedi (span not in
    the atlas), and not ECLS-K, TIMSS or NWEA (domain level, not component).
  - C: all five; Eedi is recognition at construct level (report the same closed form, a stated limit).
- **SE.** By simulation: 400 replicate datasets drawn under TRIO at a reference size of 2,000 learners, with that
  corpus level's episodes per learner, scaled by √(2000 / n_learners) (the SE of a mean over independent learners).
  For B the SE of the arm difference is √2 times the one-arm SE.

**Statistic per pair.** z = |S_A − S_B| / SE, S the candidate's statistic under each model, at each corpus level.

**Verdict (pre-stated, per candidate statistic, per corpus).**
- **SEPARATES** if every one of the six pairs of {TRIO, R1, R2, R3} has z > 2.8 at the corpus's ceiling n, using the
  primary constants (c 1, SAV_K 1, W·ḡ 1, Table 4), at some gap. Otherwise **NOT**.
- Per pair, the same rule gives a pair verdict (SEPARATES-PAIR / NOT). A pair verdict at the ceiling is
  **conditional on positivity** unless it also holds at the counted n.
- Sensitivities (c, SAV_K, W, nine-cell constants) are reported and cannot change a verdict.
- **Battery** (secondary, informational): the union of pairs that some candidate separates on some corpus able to
  carry it. A candidate whose pair verdict rests on an unsourced constant (SAV_K, W) says so.
- Expected before the run: no single candidate SEPARATES, because each has at least one pair that is zero by
  construction (A: none by construction, but TRIO–R1 is expected tiny; B: three pairs; C: TRIO–R2). This is stated so
  that a NOT is not read as a surprise and a battery is not passed off as a single prediction.

**If any statistic separates any pair:** name the corpora that could carry it (atlas) and what the data expert must
verify before a read. Nothing is read in this trace.

## 2. Results (4 Nov 2026; spent seeds 0, 1, 2, N 500, term days 0-180; `traces/memory_discriminators.json`)

540,090 harvested states from 1,500 learners. h_T quartiles 220 / 433 / 1,502 days; trio n_eff quartiles 21 / 46 / 83;
8.1% of states have 1-3 sessions, 82.2% have 8 or more. R3 term clock rate (primary W) quartiles .92 / 1.13 / 1.33,
summer rate .65. One bookkeeping fix after the first analysis, disclosed: the counted level was applied to B, which
the rule says has no count (EDM Cup's 28-d P3 count had been used). Fixed to ceiling only; no threshold, statistic
or verdict string changed, and the per-candidate verdicts were NOT before and after.

**Per-candidate verdict (every pair > 2.8 SE at the ceiling): NOT, for A, B, C1 and C2 on every corpus.** As stated
before the run, each candidate has a pair that is zero or near zero by construction (A: TRIO-R3; B: TRIO-R1, TRIO-R2,
R1-R2; C: TRIO-R2).

**Population values (primary constants).**

| statistic | TRIO | R1 (c 1) | R2 (SAV_K 1) | R3 (W·ḡ 1) | CURRENT (report) |
|---|---|---|---|---|---|
| A0, 7 / 28 d | .3576 / .3528 | .3572 / .3509 | .3622 / .3578 | .3576 / .3527 | .3478 / .3317 |
| B, 90 / 120 d | 0 / 0 | 0 / 0 | 0 / 0 | +.0119 / +.0101 | 0 / 0 |
| C1 (few − many, 90 d) | −.2713 | −.2586 | −.2713 | −.2731 | −.2168 |
| C2 (90 d − 14 d) | −.0230 | −.0338 | −.0230 | −.0264 | −.0498 |

**Per pair: largest z, ceiling n (counted n where a count exists).** * = clears only at the ceiling, so conditional on
positivity.

| pair | A0 (best gap) | B (90 d) | C1 | C2 |
|---|---|---|---|---|
| TRIO-R1 | Junyi 3.1* (28 d); EDM 2.2 | 0 | Junyi 7.3*, Eedi 9.4*, EDM 5.1* (counted 2.3), 2012 4.6* | Eedi 11.8*, Junyi 9.2*, EDM 6.4 (counted 2.83), 2012 5.8* |
| TRIO-R2 | Junyi 8.5*, EDM 5.9 (counted 3.6), 2012 5.4* | 0 | 0 | 0 |
| TRIO-R3 | ≤ 0.2 | EDM 6.4* (no count exists) | ≤ 1.4 | Eedi 3.7*, Junyi 2.9* |
| R1-R2 | Junyi 11.6*, EDM 8.0 (counted 3.9) | 0 | as TRIO-R1 | as TRIO-R1 |
| R1-R3 | Junyi 2.9* | EDM 6.4* | Eedi 10.8*, Junyi 8.4* | Eedi 8.1*, Junyi 6.4* |
| R2-R3 | Junyi 8.7*, EDM 6.0 (counted 3.6) | EDM 6.4* | ≤ 1.4 | Eedi 3.7*, Junyi 2.9* |

**ASSISTments Longitudinal separates no pair on any candidate**, even at its ceiling (largest z 1.8, A0 R1-R2 at
28 d; B 1.4). Its 1,709 learners are too few for every contrast here.

**Sensitivities (report-only; they cannot change a verdict).**
- **R1's exponent.** With c free, R1 can match the trio's C2: c .5 gives −.0173 and c 1 gives −.0338, against the
  trio's −.0230, so some c between .5 and 1 equals it. C2 does not separate TRIO from R1 once c is fitted (P5's stated
  limit). C1 holds across c .5-1.5 (R1 −.252 to −.262 against the trio's −.271). C1 is the TRIO-R1 discriminator.
- **SAV_K.** A0's R2 gap scales with it: R2 − TRIO at 7 d is +.0046 at SAV_K 1, +.021 at 5 and +.067 at 20. SAV_K has no
  source, so A's R2 pairs measure a size nobody has stated. At SAV_K 1 they already clear on EDM Cup's counted n.
- **W.** B for R3 is +.0040 (W·ḡ .25), +.0119 (1), +.0236 (4), +.0356 (pure). On EDM Cup's ceiling SE (.0019), W·ḡ
  .25 gives z 2.2 (NOT), so B's verdict rests on an unsourced W ≥ about .3.
- **Nine-cell constants** give the same picture: TRIO C1 −.274, C2 −.022.

**Battery (secondary, informational).** On EDM Cup 2023 every one of the six pairs is separated by some candidate:
- C1 for the TRIO-R1 pairs;
- A0 for the R2 pairs;
- B for the R3 pairs.
At a counted n only A0's three R2 pairs clear, plus C2's TRIO-R1 and R1-R2 (z 2.83, which a free c absorbs). The R3 pairs rest on B, which has no count and an unsourced W. On
Junyi every pair clears at the ceiling (TRIO-R3 only through C2's clock rate, which depends on W). That is a battery of
three predictions, each separating different pairs. It is not one discriminating prediction.

**Limits.**
- These are level statistics. The 2.8 SE bar counts sampling error only; the error of the measurement mapping
  (item difficulty and the link) is ignored. So clearing it is necessary for a read, not sufficient (adversary
  re-review, point 3).
- States are the current base's, evaluated counterfactually at every gap, with no selection on which components
  actually go unused.
- The return probability uses only the ability-difficulty core of the model.
- The ceiling n assumes every learner in a corpus contributes 9.96 qualifying episodes.

## 3. What could carry a read, and what the data expert must verify first

Nothing was read. Under PROCESS 26 a pair verdict marked * is not a licence to read. It is a positivity question.

- **A (savings; separates R2 from the others): EDM Cup 2023** (clears at the counted n), then Junyi 2018-19 and
  ASSISTments 2012-13 (ceiling only). Verify:
  - that attempts 2-3 on the same skill follow a failed first return in one sitting, and in what order. EDM Cup's
    action times are monotone in only 87.4% of problem logs;
  - what first-attempt correctness is, and whether the first return involved a hint or answer request (that would be
    study, not savings);
  - positivity of failed first returns at gaps of 7-28 d, counted on no outcomes;
  - on Junyi, the meanings of `is_correct` and `problem_number` (NOT FOUND) and the CC BY-NC-SA licence;
  - on 2012-13, mastery-exit selection, since skill builders stop when learners succeed.
  - SAV_K must be given a source, or A is a test of direction only.
- **B (term vs summer; separates R3): EDM Cup 2023 only, ceiling only.** Verify:
  - that learners hold same-skill returns across a summer, and term returns at matched gaps of 90-120 d (atlas:
    per-learner summer returns NOT FOUND);
  - summer use of the platform;
  - each school's calendar;
  - the 2020 disruption inside 2018-10 to 2023-01.
  ASSISTments Longitudinal, the atlas's C3 carrier, cannot carry B at any W.
- **C1 (few vs many sessions at long gaps; separates the floor from the power law, robust to c): Junyi, Eedi, EDM
  Cup, ASSISTments 2012-13, all ceiling only.** Verify:
  - positivity of 90-day-or-longer returns after 1-3 day-sessions against 8+;
  - that a session counts by the E4 rule (rapid filter);
  - on Eedi, that construct-level repetition is a return (latest answer only; recognition).
  C2 is not a TRIO-R1 test once c is free.
