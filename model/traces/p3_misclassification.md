# P3 under exposure misclassification: simulation-only readability check

Decision (`the earlier decision log (not in this repository)`). Simulator output only: no corpus outcome is read, nothing under
a private research file of the programme or `a separate study` is opened, and `world.py` defaults are not changed. Inputs read:
`reviews/2026-11-03-memory-trio-design.md` (§1, §7), `reviews/2026-11-04-adversary-memory-trio-rereview.md`,
`mechanisms.yaml` (`memory-forgetting`, `spacing`), `a separate study` (gate results and
positivity counts only), and `world.py`'s `space()`, `decay_to()`, `lessons()`, `restudy()` and the bottom-out branch
of `attempt()`. Script: `traces/p3_misclassification.py`. Output: `traces/p3_misclassification.json`.

## 1. The rule (written 4 Nov 2026, before the script was run)

**Question.** If a fraction 1 − π of flagged "failure followed by the answer" events had no real exposure
(π ∈ {.77, .85, .92, 1.0}), do the memory trio and its three rivals predict retention contrasts for those events
that differ by more than sampling error, after gaps of 7, 14 and 28 days, at the corpora's real sample sizes?

**The trio and the rivals do not exist as switches.** `MEM_FLOOR`, `MEM_SAV`, `MEM_INTF` and `MEM_C` are specified
(design note §1, §7.1; `mechanisms.yaml`) but not built; only the current form and `M1F`/`EPS_F` are in `world.py`.
So each model's P3 prediction is computed from its **closed form, stated below**, applied to **real simulator states**:
every new-day, non-guess failure on a single-component item, harvested by wrapping `space()` (read-only) in runs of
the current base (world defaults plus the `base-s2` harness flags `INSTR_2C, COMPOSITE_CR, HARNESS_1101,
HARNESS_1101B, PSTATE, GUESS_NO_RETRIEVAL, COPY_NO_RETRIEVAL` = 1, set in the trace's process, not in `world.py`) on
**spent seeds 0, 1, 2** (one core each), N 500, school days 0 to `SUMMER_AT` (term only, so the gaps are term gaps).

At each harvested event the trace records θ, θ0, peak, L, the component's half-life h, the days since the
component's previous session, and two counters it keeps itself: the trio's n_eff for that learner-component (§7.1 E4:
a lesson day, a non-rapid success day, or a failure day with the answer shown, which the wrapper identifies as a
failure whose gain is 0, i.e. a bottom-out answer; gaps capped at 56 d, gap_1 = 0; one count per day) and the number
of `SP_FAIL` shrinks applied so far. A return item is a fresh practice item on k (its `item_a`, `delta_item`).

**The contrast, per event.** Each event is evaluated twice, counterfactually, at the same state: **exposed** (the
failure was followed by the answer, non-rapid) and **unexposed** (a non-rapid failure without the answer; the
reference). The decay clock restarts at the event in both arms. No use of k occurs during the gap t. Return
probability p = σ(a·(ability(θ_t) − δ)), ability(θ) = 1.6 ln(θ/0.6) (`world.py` `ability`, `item_eta`); effort,
idiosyncratic, item-memory, overload, notice and observation-layer terms are left out (they are common to both arms;
stated simplification). Δ_M(t) = mean over events of p_exposed − p_unexposed.

**Models (closed forms).**
- **TRIO** (design §1(a) as revised in §7.1; M1F with EPS_F 0). h_T = h / SP_FAIL^(shrinks so far) (the failure
  shrinks undone; the lesson rule h = max(h, ·) is not reconstructed). f = σ(MF_B0 + MF_BN ln n_eff); exposure adds
  (1 + min(gap, 56))^(MF_BG/MF_BN) to n_eff and leaves h and θ unchanged. floor = min(peak, θ0 + f·max(0, peak − θ0));
  θ_t = floor + (θ − floor)/(1 + t/h_T) if θ > floor, else θ. Constants: the design note's Table 4 arithmetic
  (MF_B0 −4.51, MF_BN 1.03, MF_BG .55), **not a fit** (forbids one); the nine-cell arithmetic (−6.20, 1.67, .48)
  is a sensitivity.
- **R1, power law without floor** (`MEM_FLOOR 2`, f = 0, `MEM_C` = c). θ_t = θ0 + (θ − θ0)(1 + t/h_T)^(−c).
  Exposure changes nothing in this form (no floor, M1F EPS_F 0), so Δ_R1 = 0 for every c.
- **R2, storage/retrieval strength** (`MEM_SAV` on the trio: storage S multiplies practice and lesson gains while
  θ < peak by 1 + SAV_K S/L). The first return attempt precedes any relearning gain, and with no study gain at the
  exposure (s = 0) there is nothing for S to multiply, so Δ_R2 = Δ_TRIO.
- **R3, interference** (`MEM_INTF` on the trio: the clock advances by days × (1 + INTF_W × that day's new gain)/mean).
  Both arms face the same days, so Δ_R3(t) = Δ_TRIO(ρ t), ρ the term clock rate; primary ρ = 1 (mean normalised).
- **CURRENT** (reported, not in the verdict; the design note's P3 comparator). Both arms are non-guess failures, and
  `space()` applies SP_FAIL to both, so Δ_CURRENT = 0 under this reference. (The design note's episode contrast, an
  *added* failed-with-answer day, is a different reference; it is reported in §2 as a sensitivity, where the current
  form's added day shrinks h by SP_FAIL and adds no floor.)
- **Each rival differs from the target only in its named mechanism** (the design note's attribution logic). Building
  R2 and R3 on CURRENT instead would make them equal CURRENT for the same reason, so the R2–R3 pair is about zero
  under either base. This is stated before the run as an expected structural result, not hidden in it.
- **Sensitivity, study gain s > 0** (K7: a failure with the answer is a study; `world.py` `restudy()`:
  s = FAIL_LEARN·G_PRACTICE·ROLE_GAIN_FAIL·rate·(1 − θ/L)). Exposed θ += s (peak updated) in every model; R2 multiplies
  s by 1 + SAV_K S/L with S = max(0, peak − θ0) and SAV_K = 1 (no source; illustrative); R3 unchanged. Report-only.
  `world.py` itself gives a bottom-out answer no gain (`gen` 0), so s = 0 is the primary.

**Misclassification.** The flagged group is a mixture: a share π truly exposed, 1 − π not. Its expected return
accuracy is π p_exposed + (1 − π) p_unexposed, so the observed contrast against unexposed failures is C_M(π) = π Δ_M.
The separation of a model pair is |C_A(π) − C_B(π)| = π |Δ_A − Δ_B|.

**Sampling SE at the real n.** The positivity counts in `a separate study`:
ASSISTments Longitudinal 577 / 551 / 491 learners at ≥ 7 / 14 / 28 d (1,174 events at ≥ 7 d; events at 14 and 28 d
scaled by the learner ratio); EDM Cup 2023 14,845 / 11,355 / 6,832 learners (147,804 events at ≥ 7 d, scaled
likewise). SE of the flagged-group mean by simulation: 400 replicate datasets per corpus × gap × π, each sampling the
corpus's number of learners (with replacement from the harvested learners) and each learner's events (the corpus's
events-per-learner ratio, from that learner's harvested events), drawing y ~ Bernoulli(mixture p) under TRIO; SE = SD
of the replicate means. The reference group is treated as **infinitely large** (its SE 0), the most favourable case
for readability, so a NOT READABLE verdict cannot be an artefact of the reference's size.

**Statistic.** z_AB = π |Δ_A − Δ_B| / SE, per pair of {TRIO, R1, R2, R3}, per corpus, gap and π.

**Verdict (pre-stated).** A corpus × gap cell is **P3 READABLE** if every pair of {TRIO, R1, R2, R3} has z > 2.8
(80% power at two-sided α .05) at π = .77. P3 is READABLE on a corpus if any of its gap cells is; otherwise
**P3 NOT READABLE**. CURRENT is reported beside the four and does not enter the verdict. The verdict uses the primary
specification (s = 0, Table 4 constants, ρ = 1); the sensitivities are reported and cannot change it.
If READABLE: the misclassification-adjusted estimator is specified in §3 (not run). If NOT READABLE: P3 needs new data
or the memory test seeks another discriminating prediction.

## 2. Results (4 Nov 2026; spent seeds 0, 1, 2, N 500, term days 0–180; `traces/p3_misclassification.json`)

878,990 harvested non-guess failures from 1,500 learners. At those states the trio's n_eff has median 48 (quartiles
19–80), h_T median 564 days (quartiles 217–2,000, the cap), so t/h_T is .012 / .025 / .050 at 7 / 14 / 28 days.
Mean unexposed return probability .34.

**Verdict: P3 NOT READABLE**, on ASSISTments Longitudinal and on EDM Cup 2023, at every gap and every π, including
π = 1 (perfect exposure). The minimum pairwise z at π = .77 is 0.000 in every cell.

| gap | Δ TRIO = R2 = R3 | Δ R1 | Δ CURRENT | Longitudinal SE (π .77) / smallest readable model difference | EDM Cup SE / smallest readable | z TRIO–R1 at .77, Long. / EDM |
|---|---|---|---|---|---|---|
| 7 d | +0.000049 | 0 | 0 | .0156 / .057 | .0020 / .0074 | 0.002 / 0.019 |
| 14 d | +0.000097 | 0 | 0 | .0174 / .063 | .0023 / .0085 | 0.004 / 0.032 |
| 28 d | +0.000186 | 0 | 0 | .0171 / .062 | .0029 / .0106 | 0.008 / 0.049 |

(Δ in probability units per event; "smallest readable" = 2.8 SE / .77, the model difference that would clear the bar.)

Why, in two parts, neither of which misclassification causes:
1. **Two pairs are identical by construction.** R2 (savings) acts only on gains after the return attempt, and R3
   (interference) only on the calendar clock both arms share, so on the first return attempt each predicts the
   trio's P3 exactly (TRIO–R2 and TRIO–R3 z = 0; R2–R3 z = 0). This was stated in §1 before the run; it holds with
   R2/R3 built on CURRENT instead. P3 was designed (design note §7.2 table) to separate the trio from the *current
   form*, not from R2 or R3.
2. **The trio's own P3 is tiny at these gaps.** It acts only through the floor: one more session moves f by about
   bn·f(1 − f)·Δln n_eff at n_eff ≈ 48, and the floor matters only for the share of the gain already lost,
   ≈ t/h_T ≤ .05. The resulting Δ (≤ 0.0002) is 40–300 times below the smallest readable difference even on EDM Cup.
   Dilution by π = .77 changes it by a factor .77; it is not the binding constraint.

**Sensitivities (report-only, cannot change the verdict).** Nine-cell constants: Δ_TRIO 0.00005–0.00019, same
picture. R3 with ρ = 1.5: 0.00007–0.00027. A study gain at exposure (K7, `restudy()` size): every model gains about
+0.0076 (TRIO .0077, R1 .0074–.0076, R2 .0097 with SAV_K 1 and .017 with SAV_K 5, CURRENT .0034–.0047). The pairwise
differences stay below .0023 except R2 at SAV_K 5 (≈ .0098, which would clear EDM Cup's .0074 at 7 d against the
trio, but SAV_K has no source and R2–R3 is still ≈ .0098 while TRIO–R3 stays 0). The design note's episode contrast
(an *added* failed-with-answer day): CURRENT −0.0018 / −0.0026 / −0.0033 against TRIO +0.00005 / +0.0001 / +0.0002;
the difference (≈ .002–.0035) is below the EDM Cup bar (.0074–.0106) and far below Longitudinal's (.06).

**One bookkeeping fix after the first look at seed 0** (disclosed): `attempt()` adds a failure's gain to θ before
`space()` runs and peak catches up later, so the exposed arm's peak update produced a spurious CURRENT Δ of ~1e-5.
Both arms now start from peak = max(peak, θ), and h_T is capped at `HALF_MAX` as in `world.py`. No rule, threshold
or verdict changed; the verdict was NOT READABLE before and after.

**Limits.** The return probability uses only the ability-minus-difficulty core of `item_eta` (stated in §1). The SE
treats the reference group as infinite (favours readability). The states are the current base's, not a fitted trio's
(forbids a fit); a trio with far fewer sessions per component (n_eff near 1–5, as in training studies) would
have a larger P3, but the harvested school-practice histories are what the corpora's learners resemble.

## 3. Next step (NOT READABLE branch)

The adjusted estimator is not specified: there is nothing for it to recover at the corpora's n. Under P3 needs
new data, and that is not enough on its own: no sample size makes TRIO–R2 or TRIO–R3 separable on the first return
attempt. The memory test should seek another discriminating prediction: savings on attempts 2–3 after the return
(separates R2), term-versus-summer per-day loss at equal gaps (separates R3), and long-gap or few-session episodes
where the floor carries most of the retained gain (t/h_T of order 1, n_eff small), which is where the trio and R1
differ at all.
