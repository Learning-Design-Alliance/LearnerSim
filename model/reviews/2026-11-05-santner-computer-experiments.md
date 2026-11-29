# Santner, Williams & Notz, *The Design and Analysis of Computer Experiments*: what we can use

Written by claude/unspecified (a sub-agent of the main session), Denver date 5 Nov 2026, for David's question: "Can
you read this book https://www.asc.ohio-state.edu/santner.1/TJS-BJW-WIN/master-driver.pdf. Is there anything useful in
here you can apply?" Nothing under any of the programme's private research folders was opened. No simulation was run.

**The source.** Santner TJ, Williams BJ, Notz WI, *The Design and Analysis of Computer Experiments*. The PDF is a
**draft dated 18 February 2014** (title page; the PDF metadata says it was built from `master-driver.dvi` the same
day). It is an unfinished manuscript of what became the second edition (Springer, 2018; the published edition was not
checked here). It is unfinished in ways that matter: the preface and acknowledgements are still Springer template text,
Chapter 6 is missing from the table of contents, §2.2's GP model sections are headings with notes, §2.3 (qualitative
inputs) is presentation bullets, and §7.5 carries the author's note "tjs note-I have essentially stopped in 7.5 right
here" (p. 189). **No licence or terms appear anywhere in the PDF.** Read it as all rights reserved: it is publicly
posted on the first author's university page, and this review quotes only short phrases with page numbers. The PDF
was read in a working copy and is not committed. Page numbers below are the book's printed numbers (PDF
page = printed + 15).

## Bottom line

1. The book assumes a **deterministic, slow** code ("replication is unnecessary", p. 110). Ours is **stochastic and
   fairly fast**, so its design chapter's no-replicate rule does not transfer. Our history-matching protocol (several
   seeds per point) is right where it departs from the book.
2. We already use the book's core tools in some form: a Latin hypercube with an emulator (`history.py`), and a GP
   with a seed-count nugget (`hm_gp.py`, calibrated coverage .95 on study pc, not yet the default). The book mostly
   **confirms** those choices. It adds three cheap upgrades: **maximin LHDs**, **Morris elementary-effects screening**,
   and **Sobol´ main and total indices computed from the GP** (§7.5.3–7.5.4, which includes a noise term).
3. The highest-leverage item is the third. A GP we already fit gives, at no extra simulator cost, a number for "this
   knob does not move this row" and for "one knob moves two rows in a fixed ratio", the two PLAYBOOK §1 form signs we
   now read by eye from one-at-a-time steps.
4. The draft has **no calibration chapter** and **no multi-fidelity method**. Kennedy & O'Hagan (2000, 2001) are cited
   (p. 31, p. 37), not taught. For a discrepancy term or for linking N = 500 to full size, go to those papers, not to
   this draft.
5. Recommended pilot: on spent seeds, a 40-point maximin LHD over the four value-stack knobs the v8h re-fit steps one
   at a time, fitted with `hm_gp.py`'s GP. Sobol´ indices and main-effect plots come from that fit, behind a planted
   g-function floor and a pre-stated success rule (below).

## What we do now (so the mapping is honest)

- **Sensitivity map** (`sensitivity.py`, `out/SENSITIVITY.md`): every tunable float constant at 0.5x and 1.5x of its
  base, seed 0, N = 500 (about 378 runs). This is a local, two-point, one-at-a-time screen around one base point.
  PROCESS §9 already records its blind spot: in wave 1, all nine statistics that no single constant moved reached
  their bands in 80–244 of 360 joint runs.
- **History matching** (`history.py`): the top 20 constants from the map; a **random** LHD over multipliers 0.5–1.5
  in log scale (`design()`, a permutation and jitter, with no space-filling criterion); a ridge quadratic emulator per
  statistic; an implausibility cut at 3 with emulator and seed variance; a held-out R² ≥ .7 gate.
- **GP emulator** (`hm_gp.py`): a ridge mean plus an ARD squared-exponential GP; noise n²/k at points averaged over k
  seeds. With noise fixed at the replicate seed variance, study pc gives coverage .95, z-SD 1.03 and 24 of 36
  statistics trusted against ridge's 23 (`out/HM-GP-COMPARE-pc-repnoise.md`). Proposed as the default from the next
  wave (PROCESS §9 "Open"; QUEUE).
- **Constant-level re-fits** (for example `traces/v8h_refit.md`): grids stepped one constant at a time, with the other
  constants fixed, under a rule written first. The GO margin of one between-seed SD is applied afterwards.
- **Constants**: 377 entries in `constants.yaml`: 243 judgement, 83 structural, 34 fitted, 17 sourced.

## Methods that apply

Costs assume about 2 minutes a run at N = 500 and about 4 minutes at full size on one core (PLAYBOOK §5d). "Agent
time" means hours of one agent's work.

### 1. Global sensitivity indices from the emulator (Sobol´ main and total effects)

- **Where.** §7.4.1–7.4.3, pp. 171–181 (main-effect functions, the functional ANOVA, first-order S_i and total T_i; the
  T_i shortcut (7.4.26) needs only 2d variances, p. 181). §7.5.2–7.5.4, pp. 189–197: estimating them from a GP fit,
  in closed form for separable Gaussian or cubic kernels (Theorem 7.1; Gaussian-kernel integrals (7.5.30), p. 197).
  §7.5.3 allows **an arbitrary design** (p. 193) and an **additive noise term** z_sim = Y + ε_sim (7.5.25, p. 194),
  which "can be thought of as a means of explicitly modeling non-deterministic behaviour of the computer output".
- **What it is.** For each statistic, the share of its variance over the box that each constant explains alone (S_i)
  and through all its interactions (T_i). The estimate integrates the GP's smooth part, not the noisy runs, so seed
  noise is held in ε_sim and does not count as signal.
- **What it improves.** (a) The PLAYBOOK §1 sign "the knob barely moves the row" becomes T_i, together with the
  main-effect range relative to the between-seed SD. (b) The sign "one knob moves two rows in a fixed ratio" becomes
  two rows whose main-effect functions u_cA(·) (p. 171) are almost collinear, with S_cA large for both, so no other
  knob can separate them. (c) `history.py params` ranks constants by one-at-a-time moves; T_i from a first round
  ranks them by joint effects, which PROCESS §9 says the map misses.
- **Concrete change.** Add a `sobol` mode to `hm_gp.py`. For each trusted statistic, compute S_i and T_i from the fitted
  GP (Monte Carlo on the posterior mean is enough at d ≤ 20; Theorem 7.1 when exact values are wanted) and plot the
  main-effect functions. Report them beside each wave's `HISTORY*.md`, and only for statistics that pass the emulator
  gate. Before any real number is read, check the floor: the book's g-function (7.4.27, p. 181) has analytic S_i and
  T_i, so plant it on the same design with matched noise.
- **Cost.** No simulator runs on waves already finished (pb, pc, pd have designs and GP fits). About 1 core-minute per
  statistic, and 2–3 hours of agent time including the planted check.
- **Risk.** The indices describe the **emulator inside the box**. The box's range and weighting set them (the weight
  is uniform by default; p. 171 allows independent densities, which is the right choice for a sourced constant with an
  interval). They mean nothing for a statistic whose emulator fails the gate. They are not causal pathway
  attributions.

### 2. Morris elementary-effects screening in place of the two-point map

- **Where.** §7.3, pp. 166–169. Elementary effects d_j(x) are secant slopes taken at many random base points (7.3.1).
  Plot their mean against their SD (Morris 1991's reading, p. 167): small mean and small SD means inert; large mean
  with small SD means linear; large SD means nonlinear or interacting. One-at-a-time "tours" cost (d+1) runs each
  (p. 168), and Campolongo et al. (2007) spread the tours (p. 169).
- **What it replaces.** `sensitivity.py`'s two runs per constant at a single base point. The map's "nothing moves it"
  verdicts are local; Morris's are global, and the SD column flags exactly the joint effects that wave 1 found the
  map had missed.
- **Concrete change.** A `morris` mode in `sensitivity.py`. Inputs are the judgement and fitted continuous constants
  (about 270; switches, sizes and other structural entries are excluded, as the map's SKIP list already does). Use r
  tours with Δ set to a fraction of the log box. Our addition, not the book's: run each tour on **one seed**, so the
  differences inside a tour share their random numbers and seed noise largely cancels.
- **Cost.** r(d+1) runs: about 1,100 at r = 4, so roughly 37 core-hours at N = 500, against 378 runs now. That is
  about 10 hours on four cores, or a rented machine under the HM protocol's six-hour rule. Agent time is about 2
  hours.
- **Risk.** Only statistics safe in the wind tunnel can be screened at N = 500 (132 of 225). Shared seeds within a
  tour make the effects correlated, so the SD column needs several seeds of tours before it is trusted. The result
  depends on Δ and on the box.

### 3. Maximin Latin hypercubes in `history.py`

- **Where.** §5.2.2, pp. 114–119: a random LHD can lie along a diagonal (Fig. 5.3) and is not necessarily
  space-filling. §5.4, pp. 132–138: the maximin criterion, Morris–Mitchell tie-breaking, and projection versions that
  keep 2-D projections spread (pp. 135–137), which matters when only a few inputs are active (factor sparsity, p.
  114). Chapter 3's simulation comparison concludes that "Maximin distance LHDs produce good predictors with Sobol´
  designs a close second" (p. 81). Sample size: 10d is a reasonable initial size for d ≤ 5, and up to d ≈ 20 when
  few inputs matter (Loeppky et al. 2009, p. 111). Box et al.: put "not more than one quarter" of the budget in the
  first design (p. 112).
- **What it improves.** The design step of every history-matching wave. Our TOP = 20 and 300–360-point first rounds
  already sit inside the 10d guidance, and our refocus rounds already match the one-quarter rule. Only the space-filling
  criterion is missing.
- **Concrete change.** In `design()`, draw K random LHDs and keep the one with the largest minimum distance in the
  log-multiplier space (or the projection criterion with J = {2}), all from a fixed generator seed. The held-out
  uniform points stay as they are. Make the change between waves, never during one.
- **Cost.** No runs; under an hour of agent time. **Risk.** Very low. A design change during a wave would break the
  wave's fixed design, so the change waits for the next wave.

### 4. GP prediction as the default emulator (Chapters 3–4)

- **Where.** §3.3 and §3.4, pp. 67–81: EBLUPs. The recommendation is REML or MLE with a power-exponential (Gaussian)
  correlation; cross-validation estimates are worse; "five observations per dimension appears to be adequate" (p.
  81). Chapter 4 (pp. 93–105) gives predictive distributions. The book's emulator **interpolates** with no noise term
  (p. 99), so for us its noise part comes from §7.5.3 (eq. 7.5.25), not from Chapter 3.
- **What it improves.** The book supports what `hm_gp.py` already showed: a GP with ARD length scales and an explicit
  nugget gives honest error bars where ridge's are about 1.6x too wide. Using the GP's predictive variance in the
  implausibility turns the "Open" item in PROCESS §9 into practice.
- **Concrete change.** Adopt `hm_gp.py` with the noise fixed at the replicate seed variance as the default from the
  next wave, as QUEUE already proposes. It needs at least two seeds at some design points. Keep ridge as the GP's
  mean.
- **Cost.** No runs; about an hour of agent time to wire it into `history.py report`. **Risk.** With a fitted rather
  than fixed nugget, coverage was .85 (over-confident), so use the replicate-noise variant only.

### 5. Rival forms as a qualitative input (§2.3, pp. 27–37)

- **What it is.** One emulator over continuous constants plus a T-level qualitative factor, with a cross-correlation
  τ between levels (Qian et al. 2008; Han et al. 2009). Naive indicator coding forces a structure on τ (pp. 30–31).
- **What it would improve.** A history-matching wave could span the rival switches (memory rivals) jointly,
  and report each region's prediction spread across rivals, which is what PROCESS 27's "flag" asks for. Today a rival
  is a switch screened arm by arm.
- **Cost and risk.** Moderate agent time (a new kernel). The section is lecture notes in this draft, with open
  questions listed as such (p. 37). Defer until items 1–4 have been used.

### 6. Duplicate a design point as a sentinel (§5.1.2, p. 110)

The book's one exception to no-replication: when a code may change during a sequential design, rerun a design point
to verify it has not. Our harness flags and world defaults do change between rounds. A cheap guard is to repeat round
1's centre point, at a fixed seed, in every refocus round, and stop the wave if it does not reproduce exactly
(PROCESS's determinism rule makes exact the right test). Cost: one run per round.

## What the book offers less than hoped, and what does not fit

- **Bayesian calibration with a discrepancy term (Kennedy & O'Hagan 2001).** Listed as an objective (pp. 14, 16) and
  cited (p. 37), but not developed in this draft. Our bands, the margin and the PROCESS 27 flags are not a
  crude version of it: with a few hundred target rows and hundreds of constants, full KOH calibration is out of reach.
  History matching (Craig et al. 1997; Vernon et al. 2010) is the method built for that case, and we already use it.
  One idea worth taking from KOH, though not from this book: give each target an explicit **discrepancy variance**
  in the implausibility, set before the wave. The PLAYBOOK §1 sign "a match needs a large inflated discrepancy" then
  becomes a number written in advance.
- **Multi-fidelity (N = 500 versus full size).** Only one bullet (p. 31, citing Kennedy & O'Hagan 2000). Our safe list
  (r ≥ .8 between N = 500 and full size, 132 of 225) is already the cross-fidelity correlation that an
  autoregressive link would need. Statistics that are unsafe, such as S1 at r −.48, are where such a link would fail.
  Worth a separate read of the 2000 paper; this draft adds nothing to it.
- **Stochastic output.** The draft treats noise only as ε_sim in §7.5.3. Replication design, heteroscedastic noise
  and stochastic kriging are absent. Our seed-mean and replicate-nugget practice is ahead of the draft here.
- **A GP over all 377 constants.** The 10d rule implies about 3,770 full-size runs (about 250 core-hours) for one
  design, and a few hundred length scales cannot be identified from that. Loeppky's caveat (p. 111) is that 10d holds
  up to d ≈ 20 **only** when few inputs are active. So screen first (Morris, item 2), then emulate the top 20 or so,
  which is what `history.py`'s TOP = 20 already does.
- **Sobol´ indices on structural constants or switches.** Sizes, flags and rival switches are not continuous inputs
  over a box. Use item 5 for rivals.
- **Uniform weights on sourced constants.** An index taken over a 0.5–1.5 box treats a sourced constant with a tight
  interval as freely movable. Weight it by its interval, or hold it fixed.
- **Optimisation-oriented sequential design** (global optimisation of the output, pp. 15–16, citing Jones et al.
  1998) aims at an optimum. Our goal is a
  band, and refocusing on the non-implausible region already does that job.
- **Orthogonal-array LHDs, OLHs and uniform designs** (§5.3, §5.7) exist only for restricted run sizes or give small
  gains once an LHD is maximin. Not worth adopting.

## Recommended pilot: Sobol´ indices of the value stack from one maximin design

**Why this one.** The v8h re-fit (`traces/v8h_refit.md`) steps V8F_CA, then V8F_CP (and, before, V8F_AV), and
GOAL_SCALE in a separate block, one at a time, with the others fixed. Its own form-sign checks (c_A moving two rows in
a fixed ratio; a choice at a grid end) are joint questions that a one-at-a-time path cannot answer. One small joint
design answers them, tests items 1, 3 and 4 together on a live problem, and costs about as much as two re-fit
rounds.

**Timing and data rules.** Run the pilot only after the re-fit's Results section is written, or read nothing of it
until then, so that it cannot steer that pre-stated fit. Use spent seeds 0–4 only. AT4_r and P8_pre_post are never
read (the re-fit's hard rule applies). The pilot is exploration: it stages nothing and registers nothing.

**Design.** d = 4: V8F_CA on [0, .50], V8F_AV on [.15, .60], V8F_CP on [0, .50], GOAL_SCALE on [.15, .80] (the re-fit's
grids). The rest of the stack is exactly as `a working note not in this repository`. Use a 40-point maximin LHD (10d), the best of 1,000
random LHDs by minimum distance, with generator seed fixed in the job file. Add 10 uniform points held out. Run every
point on seeds 0 and 1 at full size, patterns and self-concept, so the replicate nugget has two seeds everywhere:
about 100 runs, or 7–13 core-hours, which is about 3–4.5 hours on the re-fit's 3 cores. The re-fit's `v8hrf-*` runs
join as extra training points (the method allows any design, p. 193). Rows: V8E_r_value_pre_gc4 (scored on the 
union band), V8E_ach_to_value, r(effort, pre), r_P_value_within_a70, DV1_r_maths_verbal, G1R_map, G1R_pap, G1R_pav,
G2_share, H1_bottom, H1_top, S1_harvesters.

**Success rule (written before any pilot run).**
0. **Floor.** On the same 50-point design, the Sobol´ code fed the g-function (7.4.27) with c = (0, 1, 9, 99), plus
   white noise at each row's measured noise-to-signal ratio, must recover the analytic T_i within ±.10, order the
   four inputs correctly, and give a fifth, inert dummy column T < .05. If it fails, stop: no real index is read.
1. **Gate.** For each row: held-out R² ≥ .7 and 2-SD coverage between .80 and 1.0 on the 10 held-out points
   (`hm_gp.py`'s measures). A row that fails is listed, and none of its indices are read.
2. **Verdict.** The method **earns a place in the calibration process** (proposed as a standing step before any
   multi-knob re-fit, logged under 19b) if, for gated value rows, either holds:
   (a) it settles a form sign that the one-at-a-time path left open. Either a knob the fit block assigns to a row
       has T_i < .05 with its main-effect range under one between-seed SD (the knob does not move the row), or two
       rows have S_cA ≥ .7 each and main-effect functions in c_A correlated ≥ .95 (fixed ratio, confirmed). Or the
       reverse of either: the joint design shows the sign does **not** hold where the stepping suggested it did.
   (b) the emulator predicts an interior point, not evaluated by the re-fit, with every gated calibration row at
       least one predictive SD inside its band. Run on all five spent seeds, that point lands within two predictive
       SDs of the prediction on every gated row.
   **It fails** if the gate fails on more than half of the value rows, or if (b)'s confirmation misses on any row. It
   then stays an exploration tool, and the process ledger records the use as `no-effect` with its cost.
3. Either way, the result is compared with the re-fit's own conclusion and both are reported side by side. If they
   disagree, neither overrides the other; the disagreement is a question for the next fresh-eyes audit.

**Cheaper first step, with no runs.** Before the pilot's runs start, write the `sobol` mode and pass the floor (step 0)
on study pc's stored design and GP fits. Then check that its T_i ranking agrees in sign and rough order with
`out/SENSITIVITY.md` for the constants both cover. That is about 2 hours of agent time on one core. If the code
cannot pass the floor, the pilot is not worth its runs.

Bears on: calibration process,
