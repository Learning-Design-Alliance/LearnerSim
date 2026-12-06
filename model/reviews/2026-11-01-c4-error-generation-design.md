# C4 error generation: fragmentary attempts (FRAG), calibrated on ES1, with C4 held out. Design note

Date 2026-11-01. Status: **design only**. Nothing has been implemented, and no model, `patterns.py` run, job or trace
has been run. The only code run was two small toys of the response rules, which import constants from `response.py` and
`world.py` and use **assumed** distributions (§6.2). Order of work: PREREGISTRATION, "v8f: go/no-go screen → NO-GO", step (1).

**Read:** K41 (all rows) and the strands it cites as already covered (K1 3.6, J3 R3); PREREGISTRATION sections "C4, LA and
EE1: blind target and harness review", "Harness fixes HARNESS_1101 and C4's recentred bands" (with "C4 bands: review
outcome") and "v8f: go/no-go screen → NO-GO", plus the earlier C4 corrections (v7d harness, the C4 statistic); QUEUE C5;
`traces/c4_error_composition.py`; `world.py` `attempt`, `fires`, `mis_get`, `correct_error`, `answer_kind`,
`answer_short`, `intuitive_fires`, `test_score`, `known`, `respond`; `response.py`; `patterns.py` `v7d_end`,
`c4_loo_thirds`, `ee_check`, `kp_end`, `tk_teacher`, `la_formats`, the H1 and P1 harnesses; `targets.py`; `score.py`'s
rules; and STATUS.md's rows. **Not opened:** any of the programme's private research folders, `a separate study`, and any
output for a seed ≥ 32.

---

## 1. The problem in the model's terms

C4's statistic (`v7d_end` with HARNESS_1101) is S = (3m − 1)/2, where m is the share of a third's multiple-choice trap
errors that land on the misconception option. A rapid guess counts toward that option at 1/3. Each wrong answer reaches
an option by one of four routes in `attempt`:

| route | how | option |
|---|---|---|
| fire | `fires()`: sigmoid(MIS_K(μ − frac·sc)) > `readout_u`, a threshold drawn once per learner, fragment and framing | misconception, always |
| elimination | not fired, wrong by p; `pick` with `RSP.lure_pick(frac)` = 1/3 + (2/3)·frac | misconception with chance 1/3 at frac 0, rising to 1 at frac 1 |
| rapid guess | `guess` (value floor or v7h rapid guess) | counted as 1/3 |
| gamed, harvested, protest | joins `guess` after the trap code | no misconception error (GUESS_NO_RETRIEVAL) |

The firing readout is **stable**: the same learner fires on every school-framed trap item of a component, on every
attempt, until μ, frac or sc move. Low attainers' effortful errors are therefore almost all fires. The misconception
share among non-guess errors is about .78 at every level (v8e trace), so m ≈ .78 + .22/3 ≈ .85 and **effortful-only
bottom S ≈ .78**. On the base, C4S_bottom .382 (STATUS, 5/5) comes from rapid guesses, which are .29–.50 of bottom-third
trap MC errors. Under decoupled value (the v8e5 stack) C4 goes 5 → 0.

**Target in the same terms.** S = 1 − (evenly spread share) (K41 scope), so the bottom third needs **d ≈ .59–.85** of its
errors spread evenly, against ≈ .22 of effortful errors now. That is a shift of about .4–.6 in composition.

## 2. Alternatives rejected, and why

- **Per-attempt readout (redraw `readout_u` each attempt).** The marginal chance of firing is sigmoid(·) either way, so
  S pooled over learners does not move at all. It only adds within-learner inconsistency (ES1). K41's implication 5 is
  that S pools over learners, so a mechanism must change the **mix of answer categories**, not only who gives which.
- **A misconception that needs knowledge (firing gated by frac, as Sadler).** This produces an inverted U in
  P(misconception option) by attainment. Eedi's in-domain curve is monotone (ES9, EE1), and the gate leaves the stable
  readout in place, so ES1 has nothing to calibrate it against.
- **More rapid guessing.** K41: rapid guesses are about 1–25% of low attainers' dispersed errors, plausibly under a tenth
  (school-test rates of .004–.03, ES12). This is the wrong reason, and the reason C4 is lost when value is decoupled.

## 3. The mechanism: fragmentary attempts (switch `FRAG`, default 0)

**Theory.** Low attainers' knowledge of a component is fragmentary. On a given attempt it may come together into neither
the schema nor the misconception, and the learner assembles an answer from pieces. FARRA's variable-strategy learners
show this through low decision determinism, at percentiles 26–37 (ES4). So does Tatsuoka's rule-switching within a test
(K41 1.1–1.3). Sadler's DK class sits below the misconception (ES8). Such an attempt is effortful and slow, not a guess.
It can come out right, and when it is wrong the wrong answer has no preferred option.

**Rule.** On every effortful attempt at a short trap item, the same mask as the base `trap` (`is_short & item_trap &
support != ANSWER_AI & ~guess`), the attempt is **fragmentary** with chance

    h = FRAG_H · (1 − known(frac)),        frac = theta / limit of the item's component

`known()` is the model's existing known-state chance, sigmoid(KN_K (frac − auto_at(ROLE_AUTO_KNOW)))·USE_KNOWN.
Knowledge in the known state is coherent, and below it a share FRAG_H of attempts is fragmentary. The rule has **one new
constant, FRAG_H**. Its shape comes from `known()`, and no shape constant is added. A fragmentary attempt:
1. **does not read the fragment out**: fired_eff = fires(…) & ~frag. The misconception's coherent override is absent;
2. **keeps the production chance p** unchanged: y ~ p (with recognition, chance floor, confusion and hints as now). Most
   inconsistency is correct vs wrong (ES3 .65), and this is where that alternation comes from;
3. **lands a wrong multiple-choice answer with no elimination**: chance `RSP.lure_pick(0, options, keyed, lures)` of the
   misconception option. That is a uniform pick among unkeyed options: 1/3 on MC4, and the instrument's own value on
   FCI_FM and MC5. No new formula is written; the call is the existing one at frac 0.

The fragment, its readout threshold and its priority are untouched. Off trap items there is no fragment and no
elimination, so FRAG does nothing there by construction (SL1's non-trap items included).

**Placement (one place).** In `world.py`, beside `known`/`respond`:
- `frag_share(frac)`: the only place h is computed;
- `readout(w, i, k, item, frac)` → (fired_eff, frag): calls `fires()` and, with FRAG on, draws the frag decision.
  `attempt` (trap block), `answer_kind` and `intuitive_fires` (so `answer_short`) call `readout` instead of `fires`.
  The peer-passing line in `attempt` (a helper's own readout when passing an answer on) keeps calling `fires()`: FRAG
  governs answering, not telling. This boundary is disclosed and fixed by check C3.
- `test_score` has no trap or fire logic, so FRAG does not touch it (LA, P8 and the like change only through learning).

**Streams and exact reproduction.**
- FRAG = 0: the code path is the base's. No draw is added. Outputs are byte-identical (check C1).
- A new field `w.frag_rng = np.random.default_rng([seed, 4141])` is made in `build` without drawing from `w.rng`, and
  `branch` copies it as it copies `rng`. With FRAG on, each `attempt` call draws n decision uniforms and n landing
  uniforms from it, and each `answer_kind`/`answer_short` call draws n decision uniforms. The fixed counts per call keep
  the frag stream aligned across FRAG_H arms (common random numbers for calibration).
- **Main-stream counts are preserved per call.** The `y` draw is unchanged (n). The `pick` draw runs over the *base*
  mask (`is_short & mc & trap & ~y_base & ~fired & ~guess`, with y_base = (u < p) & ~fired), so its size equals the
  base's given the same state. A fragmentary attempt in that mask uses the same uniform against `lure_pick(0)`. A
  fragmentary attempt by a learner who would have fired, and is wrong, takes its landing from the frag stream.
  `answer_kind` already draws n landing uniforms, so the same reuse applies there. FRAG_H = 0 with FRAG = 1 therefore
  reproduces the base exactly, apart from the new log column (check C2). Once states diverge the streams de-align, as
  in every arm.
- Log: a `frag` bool column, written only with FRAG on. `miserr` keeps its meaning (the answer is on the misconception
  option), so a fragmentary landing there sets it and triggers `correct_error`, as elimination's landing does now. With
  GUESS_NO_RETRIEVAL, `miserr &= ~guess` applies as before.

**Second-order effects, disclosed.** (a) Bottom learners make fewer `miserr` errors, so `correct_error` raises their sc
less often (SC_ERR does not scale with frac). Coherent attempts therefore keep firing longer, which partly offsets the
effect over a year. (b) A fragmentary correct answer is a successful retrieval and learns as one, so bottom trap accuracy
and learning rise slightly. LOO thirds by observed accuracy re-sort a little. (c) Under the `no_known` ablation
(USE_KNOWN = 0), h = FRAG_H at every level.

## 4. Calibration on ES1 (C4 is held out)

**Row.** ES1, Siegler & Pyke 2013: inconsistent near-identical pairs, low − high achievers. Point .10, band
**.019–.181** (rule a). It is counted-eligible in K41, and is spent here as **calibration**.

**Harness `es1_pairs(w, pre_maths)`** (new in patterns.py, reported in every run):
- **Sitting:** one, on a branch `b = W.branch(w)` at the end of year 2, after the last school day, beside `kp_end` and
  `ee_check`. Answers come from `W.answer_kind` (no learning or memory update between items), so both items of a pair
  are answered from the same state.
- **Items, "near-identical":** for each **maths** misconception component (`comp(MATHS, q)`, q = 1, 3, 5; fractions are
  maths), its **school-framed trap items** (`trap_items(b, k, 0)`, in item order), paired as disjoint consecutive pairs
  (1–2, 3–4, …). An odd item is dropped. Both items share component, trap status, framing and instrument, and differ
  only in item difficulty and the learner × item noise, as S&P's pairs differ in their numbers. Expected count ≈ 2 pairs
  per component, ≈ 6 per learner (S&P: 8). The count is reported per seed.
- **Instrument:** `RSP.CR` for both items, because S&P's problems were free response. On CR the answer kinds are
  strategy routes, not options: **0 correct, 1 misconception (fired_eff), 2 other wrong** (schema failed, or a
  fragmentary wrong answer). On MC4 a fragmentary landing on the misconception option would pass for a strategy.
- **"Different answer category":** kind(item 1) ≠ kind(item 2). S&P's codes were correct, whole-number, wrong operation
  and none/other, with none/other as one code, so kind 2 is not split.
- **Groups:** S&P's split, **bottom 35% vs top 65%** of `pre_maths` (the maths test at the start of year 2, "the previous
  year's state test" relative to an end-of-year-2 sitting). Ties at the cut go to the bottom group.
- **Statistic:** per learner, the share of their pairs that are inconsistent. `ES1_gap` = mean over bottom − mean over
  top. Reported with it: `ES1_LA`, `ES1_HA`, the gap by pre_maths thirds (K41's model form), and the number of pairs.
- **Known mismatch (disclosed):** the model's production is Bernoulli per attempt, and a known-state slip lands in kind 2.
  Level inconsistency is therefore well above S&P's (11% HA): a slip counts as a strategy change. The gap is a
  difference, so a level offset shared by both groups cancels.

**Range and rule (fixed before any run).**
- FRAG_H ∈ [0, 1]. It is a probability, so the range is set on principle.
- Grid {0, .05, .1, .15, .2, .3, .4, .5, .6, .8, 1}, on **spent seeds 0–4**, full size, current base (deciding harnesses
  on). FRAG_H* is the **smallest** H at which the 5-seed mean ES1_gap reaches **.10**, by linear interpolation between
  grid points. The candidate is confirmed at H*, with one secant refinement if it misses by > .02.
- ES1_gap is **hump-shaped in H**: when nearly every attempt is fragmentary, firers become as noisy as non-firers (§6.2).
  So there can be two roots. The rising-branch root is fixed in advance for two reasons: it departs least from the base,
  and on the falling branch the consistent low-attaining misconception holders the sources report disappear (ES5:
  Whole Number Perseverators at percentiles 26–34; Cox's systematic errors).
- **Edge rules.** If base ES1_gap(0) ≥ .10, then H* = 0: FRAG adds nothing its calibration row asks for, and is not
  registered. If no grid H reaches .10, the calibration row fails at argmax, the result is reported, and nothing goes to
  test. The band edges are never used as targets. Choosing the edge .181 would admit more H, and that would be chosen
  for C4's sake (§6.2).
- **Null first:** ES1 at H = 0 is computed and reported first (calibration data, spent seeds).
- **FORBIDDEN during calibration:** the driver (`c4e_calib.py`) builds the world, runs the school days and calls only
  `es1_pairs`. It monkeypatches `v7d_end`, `c4_misconceptions`, `ee_check`, `kp_end`, `kp_before`, `tk_teacher` and
  `la_formats` to raise, and asserts that no output key starts with C4, EE, KP, TK, LA, P1, H1, SL1 or RG. The C4
  composition trace is also forbidden before the test: its route shares determine m and so C4S.
- Its stub (counted tests, harness, rule, this note's toy disclosure) is committed **alone, before any exploration**
  (checklist 11).

## 5. Rows: counted, held out, report-only

**Counted (registration via `score.py` Spec, version `c4e`; test seeds = the next unspent block found by inventory;
32–36 stay reserved for v8f):**
1. **C4 on the base (held out; no-harm row).** The band rule on C4S_bottom / top / gap (HARNESS_1101 keys). The base
   already passes C4 (5/5), so under the null rule it counts only if the paired candidate − null shift goes the
   predicted way on ≥ 4 of 5: **C4S_bottom down and C4S_gap up**. Without that it is only a no-harm row.
2. **C4 without value copying attainment (held out; the "right reason" test).** Arm `c4e-dv`: the v8e5 stack (V8E2 =
   V8E4 = VALUE_UNITS = V8E5 = 1, as the C4 trace's `v8e5` arm) with FRAG at H*, against the same stack without FRAG
   (null; 0/5 in the spent-seed screen). The band rule on C4S_*, with ≥ 4 of 5 seeds and the pooled mean in band.
3. **Calibration replication:** pooled ES1_gap on the test seeds inside .019–.181.
4. **No-harm:** the standing harm rule on every carried pattern (§6.1).

**Report-only:**
- **ES3:** share of inconsistent pairs that are correct vs wrong, by group (source .65; LA .64, HA .67). This is the key
  check on mechanism: an inconsistency carried by guessing would give a different split, and here it should be correct
  vs wrong at LA.
- **ES13 sign:** slope of logit P(rapid guess) on z(attainment). FRAG does not touch the guess route, so this is not a
  test of FRAG.
- **ES12:** rapid-guess share of attempts, against .004–.033 (school tests) and ≈ .10 (PISA).
- ES2: learners with ≥ 1 inconsistent pair; it depends on the number of pairs.
- ES4 and ES5: built in, because h falls with knowledge and coherence is complete in the known state. They are
  construction checks, not counted.
- ES8: by attainment decile, the order of P(dispersed wrong), P(misconception option) and P(correct).
- ES9 / EE1 curve: P(misconception option | trap) by decile; monotone is expected.
- **Composition trace** (`traces/c4_error_composition.py` plus a `frag` column): bottom-third MC trap errors by route
  (fire, fragmentary, elimination, guess), and the **guess share of dispersed errors**, against K41's < .10 (≤ .25).
- **C4S_eff_***: C4S with guesses excluded. If K41 is right, this should sit within about .1 of C4S.
- C4S_middle.

## 6. Predictions

### 6.1 Direction by carried or error-reading pattern (calibrated H*, base)

| pattern | path | predicted | risk |
|---|---|---|---|
| C4 | bottom firers' errors partly dispersed | S_bottom ↓ (≈ −.03 to −.10 with guesses still diluting), S_top ↓ slightly, gap ↑ | low on base; S_bottom .382 is far from .15 |
| C4, decoupled arm | as above, without guesses | S_bottom ↓ from ≈ .78, **probably still > .41** (§6.2) | **likely FAIL**: the informative outcome |
| EE1 | bottom-decile attraction ↓ | top/bottom ↑ (toy .13 → .15–.17 at H*), peak stays in decile 1 | low at H*; ≥ .28 only at H ≥ .8 |
| EE3 | low-confidence bottom errors move to "other" | popular − other ↑ | none |
| KP-a | everyday framing fires more (CUE_EVERY), FRAG bypasses fires | KPa_intuitive ↓ (lands 1/4 on MC5-1-lure); KPa_diff ↓ | moderate (KP-a already failing, cannot veto) |
| KP-b | day 220, untaught: h ≈ H | KPb_before ↓ ≈ 0.2·H (.76 → ≈ .69–.74); weak_e ↓ | moderate; carried, not credited |
| KP-c | within-learner mixing makes the u vectors alike | direction uncertain (l1 may rise) | **edge-sitting: l1 .744 vs .70**; flagged |
| KP-g | per-attempt mixing lowers within-framing consistency more than across | gap ↓ from .373 | low–moderate (edge .15) |
| TK | FRAG dilutes the teacher's cue effect on fires | TK_trap ↓ by ≈ the mean h ([sealed] → ≈ [sealed]–[sealed]); TK_other < TK_trap holds | low |
| LA | no trap logic in `test_score` | ≈ 0 (learning only) | none (failing; cannot veto) |
| P1 | first attempts at q = 3, 5 traps get noise unrelated to predictors | P1_gain ↓ slightly | low |
| H1 | help is decided before answering; bottom trap errors fall a little | ≈ 0 | none (failing) |
| SL1 | non-trap items only | 0 by construction | none (in doubt) |
| also | RF1 (failing): refutation effect on traps ↓. HC1: more kind-1 errors fixed by chance. D1_trap ↓ (traps easier) | report | |

### 6.2 What the toys and K41's own numbers say about C4 (disclosed now, so C4 is not decided after the fact)

**Toy** (working copy, not committed; the rule as in §3, 16 assumed worlds: frac distribution shifted, μ scaled .6 or 1,
production slope 3 or 6, sc 1.0 or 1.4; no guesses, no slips at the top):
- ES1_gap rises then falls in H, peaking at H ≈ .5–.6. The point .10 is reached at **H ≈ .05–.36**, where **bottom S ≈
  .45–.74** in every world.
- Bottom S ≤ .41 needs H ≈ .5–.6, where ES1_gap ≈ .11–.26. That is inside the band in half the worlds, but never at the
  point.
- ES3 at LA ≈ .70–.80 (source .64) and at HA ≈ .95 (source .67: the model's high-attainer inconsistency is
  slip/Bernoulli, not strategy).
- P(misconception option) stays monotone, with the peak in decile 1, at every H.

**Derived from K41 alone.**
- S&P's LA learners: 21% of pairs inconsistent, 36% of those wrong vs wrong, so ≈ **.08 of LA pairs are wrong vs
  wrong**.
- If Eedi's bottom-third dispersion (d = .59–.85) were within-learner and per attempt, LA learners (accuracy .36, e²
  ≈ .41) would show ≈ .41 × (.48–.65) ≈ **.20–.27** wrong-vs-wrong pairs. That is 2.5–3.5× the source.
- So within-learner instability at ES1's size can carry roughly a third of the bottom's dispersion. The rest must be
  **between learners**: different low attainers holding different wrong strategies on the same question (K41
  implication 5; ES16: whole-number errors LA 32% vs HA 10%). Eedi cannot see this, because answers are not linked
  across questions.
- Caveats: fractions vs Eedi's mixed topics; free response vs MCQ; S&P's codes are coarser than options.

**Registered expectation.** On the base, C4 holds and moves in the predicted direction. In the decoupled arm, C4 probably
fails at H*, because the bottom is still too systematic.
- **Failure rule:** H stays at H*. Raising it to rescue C4 would spend C4.
- A failure in the decoupled arm is read as evidence that FRAG is necessary for ES1 and ES3 but not sufficient for C4.
  It points to a second, separately registered mechanism: heterogeneity of wrong strategies between learners at low
  attainment, with a second wrong strategy per trap item held more often at low knowledge, calibrated on a row other
  than C4 (ES16 becomes computable once the model has two).
- A pass in the decoupled arm would contradict both the toy and the derived arithmetic, and the reviewer should check
  the harness for a leak first.

## 7. Check plan (`checks.py`; each check names the mutant it must kill)

| # | check | mutant it kills |
|---|---|---|
| C1 | FRAG = 0: a short run (N 200, 40 days, seed 0) gives byte-identical logs, `w` arrays and pattern outputs to the base | `frag_rng` seeded from a `w.rng` draw in `build`; `readout` drawing when off |
| C2 | FRAG = 1, FRAG_H = 0: identical to the base apart from the `frag` column | frag decision drawn from `w.rng`; `pick` drawn over the new mask (count changes) |
| C3 | Source scan: `fires(` occurs only in `readout` and on the peer-pass line; `known(frac)`·FRAG_H only in `frag_share`; `lure_pick(` only in RSP calls | h or the landing restated in `answer_kind`; `attempt` bypassing `readout` |
| C4 | Constructed world, one trap item, μ = .9, frac = 0, FRAG_H = 1: on CR no kind 1; on MC4 the misconception share of wrong answers = 1/3 ± 3 SE (N 20,000); on FCI_FM item 1, 3/4 | landing at `lure_pick(frac)`; landing always on the misconception option; fragment still read out |
| C5 | Same world: the frag share equals FRAG_H·(1 − known(frac)) ± 3 SE at frac ∈ {0, .5, .75, .95} | h rising with frac; h ignoring `known` |
| C6 | Same world: P(correct \| frag) = p ± 3 SE | fragmentary answers always wrong, or always right |
| C7 | Guesses, ANSWER_AI and non-trap attempts are never `frag`; with GUESS_NO_RETRIEVAL a gamed attempt has `miserr` False | frag applied before the guess mask; trap mask dropped |
| C8 | `es1_pairs` on planted kinds: all-consistent → 0; a planted LA group at .3 vs HA .1 → .2 exactly; the 35/65 cut by `pre_maths` with ties low; CR instrument asserted; the branch's `theta` unchanged across the two items | thirds instead of 35/65; MC4 instrument; learning between items |
| C9 | `c4e_calib.py` FORBIDDEN: patched C4/EE/KP/TK/LA functions raise if called; output keys asserted against the forbidden prefixes | a calibration driver that also scores C4 |
| C10 | `score.py --selftest` still passes; the `c4e` Spec's null rule fails a planted "base passes, no shift" C4 | counted C4 credited without a shift |

## 8. Files an implementation touches

- `world.py`: FRAG, FRAG_H, `frag_share`, `readout`, the `frag_rng` field, `attempt`, `answer_kind`, `intuitive_fires`,
  and the log column.
- `patterns.py`: `es1_pairs`, C4S_eff_*, the ES report keys.
- `checks.py`: C1–C9.
- `traces/c4_error_composition.py`: the `frag` column.
- `c4e_calib.py`, `score_c4e.py` and `a working note not in this repository`.
- PREREGISTRATION: the stub, then the registration after independent review (REVIEWER-BRIEF).
- After a verdict: K41's model-mapping notes, QUEUE C5 and STATUS.

## 9. Questions for the reviewer

1. Is the smallest-root rule (§4) a principled choice, or a degree of freedom? The ES5 reason is given; the alternative
   is to register both roots and report both.
2. Should the ES1 sitting use CR (the strategy-route match) when C4 and EE read MC4? This design says yes. MC4 kinds
   would mix options with strategies.
3. Is the decoupled arm (§5 test 2) the right "right reason" test, given that the v8e5 stack is not adopted?
   Alternatives: C4S_eff_* on the base, or the v8f configuration once re-reviewed.
4. The peer-pass boundary (FRAG governs answering only): should a fragmentary helper also not pass the fragment on?
