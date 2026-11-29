# Design note: a state estimator for the whole-learner simulator (2026-11-04)

Status: design only. No code, no runs, no commit. It is written to move the `state-estimation` record in
`mechanisms.yaml` (rung none, blocker "C0: no equation in world.py and no source in the record") to C0 and C1,
and to give `PLAYBOOK.md` §5b's state, performance, coverage and support rules something to run on.

Read for this note: `reviews/2026-11-04-memory-estimation-observation.md`, `mechanisms.yaml`
(`observation-measurement`, `state-estimation`), `PLAYBOOK.md` §5b, the READMEs of
earlier studies, and `world.py`'s
response model (`known`/`respond` 1174-1180, `ability` 1358, the attempt logit 1508, `answer_short` 1875,
`test_score` 2347). No other study was opened.

## 1. The problem

The simulator generates states and estimates nothing. Harnesses read the true state (`w.theta`, 18 reads in
`patterns.py`, e.g. `c4_misconceptions` 422, `m4_help_network` 773, `v5d_end` 855, `v7d_end` 1391, `ee_check`
1611) or the true state plus fixed noise (`readout(x, rel)`, patterns.py 540, at alpha .80-.90). A real
assessment system sees only answers. So every harness statistic built on a true or fixed-noise state answers a
question no source could have asked, and every state claim the harness reports has no posterior behind it.

The estimator below turns the simulator's observable answers into a posterior over each learner's state per
component plus a general level, as a real system would. It may read only what a platform would log: learner,
item, component tag (when the item announces it; `test_score(select=True)` items do not), format, options,
timestamp, correctness, and (where logged) assistance. It may not read `theta`, `L`, `delta_item`, `idio`,
`stab`, `tau`, `fam`, `lure` or any other world field.

## 2. The estimand, stated before the estimator

The simulator's state per component is two quantities, `theta_lk` (ability through `A(theta) = 1.6 log(theta /
0.6)`) and `frac_lk = theta_lk / L_lk` (the known-state chance `kappa = USE_KNOWN sigmoid(KN_K (frac -
AUTOMATED))`). Answers also carry effort (`ZETA tau`), item memory (`mem`), load (`GAMMA_R over`), assistance,
the learner x item term (`idio`, SD .35), guessing and recognition (`response.py`). No answer separates
`theta` from `frac`, or the state from typical effort. So the estimator does not target `theta`. It targets
a **reference success logit**, a deterministic function of the true state that the recovery test can compute:

```
s*_lk = logit P(correct | component k, reference item delta = 0 (the component's mean offset), CR format,
                         mem = 0, idio = 0, no load, no assist, tau = learner's typical practice effort)
      = logit[ kappa(frac_lk)(1 - SLIP) + (1 - kappa(frac_lk)) sigmoid(A(theta_lk) + ZETA tau_ref) ]
```

This is the honest estimand: it is what a response model fitted on practice answers can identify. It includes
practice-condition effort by construction, which is why a performance claim under exam conditions (§6) needs a
context term the estimator does not have. A mastery criterion is written on this scale: `s* > c`, with `c`
set per claim (default: the `s*` of a learner at `frac = AUTOMATED`, at median `theta` and `L`, computed once
from the world's population and frozen).

## 3. The primary estimator: higher-order state with a moment-matching filter

| term | equation | source |
| --- | --- | --- |
| state | `s_lk(t) = mu_k + lambda_k g_l + u_lk(t)` | grey-box M1 (S3's smallest adequate model, `{u_lk, g}`); higher-order IRT (de la Torre & Douglas 2004; de la Torre & Song 2009; read level: from memory, check before C0) |
| general level | `g_l ~ N(0, 1)`, static | grey-box (g JUSTIFIED on three corpora; g dynamics NOT JUSTIFIED, UNCALIBRATED); dynamic-level (STATIC LEVEL ADEQUATE at H3 where answerable) |
| skill-local prior | `u_lk ~ N(0, D_k)` at first encounter | grey-box (D_k fitted per skill); graph-state C2g (one general factor carries nearly all of the coupled gain, filter-recheck) |
| practice gain | `+ beta x_lk(t)`, `x = log(1 + earlier attempts on k)` | grey-box M1 (beta 0.036-0.183 on the corpora) |
| forgetting / change | a skill's evidence decays by `(1 + 0.1 days)^(-0.5)` before it is read or updated; equivalently Kalman process noise on `u_lk` | engine-decay (DECAY IS RIGHT for forecasting); grey-box; Kalman (1960) for the process-noise form |
| observation | `P(y=1) = c_i + (d_i - c_i) sigmoid(a_i (s_lk - b_i))` | 4PL (Barton & Lord 1981); guessing-gaming G1 (median c .20-.31 on MC4, slip ~.01); an earlier calibration study (per-item a, b worth 97-98% of the calibrated gain) |
| predictive | `P(y=1 | m, v) ~ c + (d - c) sigmoid(a (m - b) / kappa)`, `kappa = sqrt(1 + pi a^2 v / 8)` | probit approximation of the logistic-Gaussian integral (MacKay 1992); grey-box's predictive line |
| update | each answer is a Gaussian pseudo-measurement of `s` set by **moment matching** (assumed-density filtering: match the mean and variance of the tilted distribution, propagate to `(g, u)` through the joint covariance) | Minka (2001, ADF/EP); Opper (1998); grey-box CHANGE 3 and filter-recheck (Laplace step biased: 201-224 nats behind exact in W3, forecasts 0.6-0.8 points low; moment matching 26-31 nats, residual within 0.0002 of exact) |
| item calibration | `a_i, b_i, c_i, d_i` and `mu_k, lambda_k, D_k, beta` fitted by marginal ML (EM) on a separate calibration cohort of simulated learners; never read from `delta_item` | Bock & Aitkin (1981); an earlier calibration study E5 and S2's EM |

The joint posterior per learner is Gaussian over `(g_l, u_l1, ..., u_lK)` with K = 48 components, held as
mean plus an arrow-shaped covariance (g couples every u; the u are conditionally independent), which is
`gstate.run_gauss`'s arrow case. The filter is the one in an earlier study with
the step set to moment matching; it is reused, not rewritten (a rule in one copy is a rule the next caller
does not have; if the harness needs it, it moves to `shared/`).

## 4. Rivals and a null

| arm | state | what it would show if it wins |
| --- | --- | --- |
| **E0 null: prior only** | `s_lk ~ N(mu_k, lambda_k^2 + D_k)`, no update (the record's own null, "a static level (no update)") | the answers carry no usable information at these counts; every claim is prior |
| **E1 BKT per component** | binary known state with `P(L0)_k, P(T)_k, P(G)_k, P(S)_k`, fitted per component by EM (Corbett & Anderson 1995) | the simulator's known-state switch (`kappa`, SLIP) dominates answers, so a binary state per skill is the adequate summary. Its posterior `P(known)` is a state claim on a different estimand (§8) |
| **E2 Elo / IRT filter with g** | `s_lk = g_l + u_lk`, Elo updates with Pelánek's uncertainty function `K_n = c / (5 + n)` (Elo 1978; Pelánek 2016; Klinkenberg, Straatemeier & van der Maas 2011); interval from a Glicko-style variance (Glickman 1999) | point accuracy is enough and the Gaussian bookkeeping buys nothing; expected to under-cover, since Elo has no real posterior |
| **E3 the primary** | §3 | |
| **E3-L Laplace step** | §3 with the extended-Kalman step | control for the step: should lose in exactly the way filter-recheck found (forecasts low, spurious general learning) |
| **E3-0 no g (cut the links)** | §3 with `lambda_k = 0` and the marginal prior kept (grey-box CHANGE 5's form) | control for coupling; also the support-tier computation (§7) |
| **E4 full coupling** | low-rank + diagonal covariance over components (graph-state C2), moment matching | the simulator has structure beyond one general level (prerequisites `M`, domain-level `k_tilde`); expected to add little, as on the corpora |

Falsification signature for E3 (C1): on simulator answers with planted states, E3's 80% intervals for `s*`
cover at 0.75-0.85 at every answer-count bin from 1 to 50 and beat E0, E2 and E3-0 on held-out answer log
loss at a lower bound above 0. A world where E1 beats E3 on held-out answers (binary state adequate) or where
E3-0 matches E3 (g carries nothing in this world) falsifies its adoption here.

## 5. Recovery test (pre-stated; written before any estimator output is read)

**Worlds.**
- **W0, native.** Answers drawn from E3's own generative model at its calibration-fit parameters. Tests the
  code, not the model. Must pass before W1 is run; if it fails, the code is wrong.
- **W1, simulator, planted static states.** A world branch with `learn=False` answering (`answer_short`,
  `test_score`): for a planted subset, set `theta_lk` (and through it `frac_lk`) on a grid spanning `s*` from
  2 logits below to 2 above the criterion, densest within ±0.5 of `c`. Every nuisance term stays on as the
  simulator generates it (effort, idio, memory, guessing, recognition, intuitive traps). True `s*_lk` is
  computed from §2.
- **W2, simulator, moving states.** The ordinary run with learning (`attempt(learn=True)`), truth = the
  trajectory of `s*_lk(t)` read at each answer. Tests the dynamics terms; failure here with W1 passing is a
  forecast-step failure, not an observation-model one.
- **W3, misspecification probes.** W1 with one nuisance term switched off at a time (memory, effort
  variation, guessing), to say which term breaks recovery when W1 fails.

**Answer counts.** Bins of direct answers on the component: 0, 1, 2-3, 4-7, 8-15, 16-31, 32+. The
"realistic" set is the per-component count distribution of the harness's own logs (`lg`) at the time point
each target reads, tabulated before the test and written into the registration with the corpora's per-skill
distributions beside it (graph-state's and grey-box's `out/` hold them).

**What counts as recovered, per arm, per count bin, seeds 2, 2,000 learners (W3's size):**
1. **Coverage.** Central 50 / 80 / 95% posterior intervals for `s*` cover at 0.45-0.55 / 0.75-0.85 /
   0.92-0.97 (graph-state's calibration bands, widened by the bootstrap half-width).
2. **Bias.** Mean `(posterior mean - s*)` within ±0.10 logits; slope of `s*` on the posterior mean in
   [0.90, 1.10] for bins with 4+ answers (shrinkage below that is expected and is reported, not failed).
3. **Calibration of the state claim.** `P(s* > c | y)` in 10 bins: expected calibration error ≤ 0.03, and
   the realised share above `c` among claims at ≥ 0.95 is ≥ 0.93.
4. **Better than the null.** Held-out next-answer log loss below E0 with a lower bound above 0 for 1+
   answers.
5. **Sign.** Bias and coverage failures are reported with their direction (over- or under-confident;
   shrinkage toward `mu_k` or away), never on `abs()`.
Verdict strings, written now: `RECOVERED` (1-4 pass in every bin with 1+ answers), `RECOVERED ABOVE n`
(pass from bin n up; claims below n are labelled insufficient), `NOT RECOVERED` (fails at 16+ answers), and
`UNCALIBRATED` if W0 fails.

## 6. What the harness reports, per claim type

**State claim** (`PLAYBOOK` §5b): `P(state > criterion | evidence)` with its aggregation named.
- Component: `P(s_lk > c | y) = Phi((m_lk - c) / sqrt(v_lk))`.
- **Compensatory** (weighted average, weights stated, e.g. curriculum share): `w's_l` is Gaussian with mean
  `w'm` and variance `w'Σw`. The cross-covariances through g must be kept; treating components as
  independent understates the variance of the aggregate.
- **Conjunctive** (minimum over an essential set E): `P(min_{k in E} s_lk > c)` by Monte Carlo draws from the
  joint posterior (correlation through g again matters).
- Where the two disagree (high average, one essential component below), both are reported with the
  disagreement flagged.

**Performance claim:** the posterior predictive for a stated task distribution D, context C and lag t:
```
P(correct | D, C, t) = E_{item ~ D} E_{s ~ p(s(t) | y)} [ P(y = 1 | s, a_i, b_i, c_i, d_i, C) ]
```
with `p(s(t) | y)` the forecast step run forward t days (decay, no new evidence), and items drawn from D
(components, format, distance `dist`, fresh items' difficulty from the calibrated distribution, not the
practised items). C enters only as an offset estimated from observed answers in that context (e.g. a
`test_score` sitting). Without such answers the claim is labelled "practice context only", because `s*`
includes practice effort and the simulator's test effort differs (`V8F`, K42). A performance claim may not
pass the `observation-measurement` blocker: until that mechanism reaches C3, every performance claim says so.

## 7. Support tier (`PLAYBOOK` §5b)

For each claim, three posteriors from the same answers:
- `V0`: prior only (E0), precision `P0 = 1 / V0`;
- `Vd`: direct only, the filter run on the component's (or the aggregate's components') own answers with the
  links cut (E3-0's form, marginal prior kept);
- `V`: full (E3).

Precision shares of `1/V`: prior `P0`, direct `1/Vd - P0`, links `1/V - 1/Vd`. They are order-dependent
(direct entered first), so the links-first order (`1/V_links-only - P0` with the component's own answers
removed) is reported beside it, as grey-box reports forward shares beside leave-one-out. Under moment
matching the pseudo-measurements are Gaussian, so the decomposition is exact for the approximate posterior
and approximate for the true one; that is stated with it.

**Cut-the-links check.** Recompute the claim's decision (e.g. `P > 0.95`) under `Vd` and under a widened
prior (`D_k x 4`, `Var(g) x 4`).
- **Direct**: the decision holds under both, and the direct share is at least `x`.
- **Inferred**: it holds only with the links or the prior, however narrow `V` is.
- **Insufficient**: it fails under the full posterior, or the claim lies outside the conditions (a facet not
  observed, a context not observed, a count bin below W1's `RECOVERED ABOVE n`).
`x` is set per claim type from W1, before any real harness claim is read: the smallest direct share at which
the direct-only posterior's 80% coverage is within the band of §5.1 at that count bin. It is written into the
registration with the W1 record it came from.

## 8. Coverage statements

Produced from the log per claim, never hand-written:
- **observed facets:** for each component in the claim, direct answers by format (MC with its options, CR),
  by item type (short, composite, trap), by distance (`dist`), by context (practice, test sitting), with counts;
- **represented:** whether the estimator has a state dimension for the facet. Every component has `u_lk`.
  Format, transfer distance, item memory, recognition, misconceptions and rater facets do not, so they read
  "represented: no";
- **external validation:** in the simulator, the true `s*` (the recovery record and its verdict for this count
  bin); for any claim carried to a real system, "none" until an independent outcome is checked.
Beyond coverage the claim reads "not established", and the posterior width is never carried to unobserved or
unrepresented facets.

## 9. Switching the harness from true states to the estimator

One flag per target, `STATE_SOURCE = true | readout | posterior`, default unchanged (`true` or `readout` as
now), so every switch is byte-identical off. With `posterior`:
- group statistics (correlations, top versus bottom thirds, deciles) use **plausible values** (draws from each
  learner's posterior; Mislevy 1991), not posterior means, because EAP shrinkage biases group statistics in a
  different direction from classical error;
- individual claims use the posterior with §6-§8 reported beside it.

**Targets whose estimand changes by the switch:**
- **Grouped by true level** (`c4_misconceptions` 422, its `C4t_*`/`C4m_*` rows; `m4_help_network` 773;
  `ee_check` 1611 deciles and thirds). The estimand moves from "learners at a true level" to "learners at an
  estimated level". The sources grouped by an observed score, so the posterior version is usually the one
  their mapping asks for. Where the current mapping assumes true level, that is a level-2 (harness)
  mismatch, recorded in the target's mapping before the switch, not discovered by it.
- **Classified by true known state** (`v5d_end` 855 `auto`, `v7d_end` 1391 `know`, `frac > AUTOMATED`). The
  estimand moves from "masters" to "classified masters": misclassification enters. The posterior version
  needs E1's `P(known)` or E3's `P(s* > c)`; the two are different estimands and the target says which.
- **True-θ diagnostic companions** (`ST3_true_*` and other rows labelled "true"). Not switched: they exist to
  show the true value beside the observed one.

**Targets that do not change:** those built from answers or `test_score` already (observed by construction);
and the `readout` targets on non-cognitive constructs (value, self-concept, effort; patterns.py 1898, 1938,
2058). This estimator covers component states only. Those constructs need a survey measurement model, which is
a separate mechanism, and their fixed-alpha readouts stay until one exists.

**Order of work.** W0, then W1, then the target-mapping review of every switched target (estimand recorded,
level-2 mismatches named), then one switched target at a time, each a registered change with its before and
after values. A target whose pass or fail flips on switching is reported as such, with the switch named as
the cause.

## 10. What this would move in `mechanisms.yaml`

- `state-estimation`: C0 once §3's equation and sources are in the record with read levels checked; C1 with
  §4's rivals, null and falsification signature and §5's conditions (simulated answers, practice context, the
  W1 count bins, no exam context); C2 when the filter reused from `fstep.py` is checked byte-identical
  against filter-recheck's synthetic record; C4 needs W1 to separate E3 from E1, E2 and E3-0.
- `observation-measurement` stays the blocker for every performance claim. The estimator's 4PL is fitted to
  the simulator's 1PL-plus-nuisance answers, so W1 also measures how far a 4PL can stand in for that
  response model: a useful number for that record, not a validation of it.

---

## Amendment 1, 4 Nov

This answers `reviews/2026-11-04-adversary-state-estimator-design.md`. Sections 1-10 above are unchanged. Where
this amendment conflicts with them, the amendment governs. It is still design only: no code, no runs, no
commit.

The reviewer's central objection is accepted: §5 could recover and calibrate a practice-success score defined by
the simulator and still make wrong mastery claims. Five changes follow.

### A1. Mastery is validated against an external criterion that is specified separately

`s*` remains the estimand. `P(s* > c | y)` is accepted as a **mastery claim** only if it predicts the criterion
below. Otherwise it is labelled a **reference-practice-performance estimate**, wherever it is reported.

**The criterion, specified now and before any run.** It is generated by the simulator, separately from `s*`
and from every answer the estimator sees:
- **Delay.** At the claim time t, branch the world (`W.branch`) and advance it by 30 days with no practice
  (`decay_to`), which is grey-box's and dynamic-level's H3 horizon. A 7-day version is reported beside it and
  does not decide.
- **Items.** 10 fresh constructed-response items per component, drawn from a **held-out item pool**: the
  `test_score` difficulty draw (component offset N(0, .3) plus N(0, .6) per item), on its own seeded stream.
  None of these items is used in item calibration or appears in practice. `dist = 0`, and a second version
  at the harness's transfer distance is reported beside it.
- **Conditions.** No assistance, no learning, no item memory (the items are fresh), and test-sitting effort as
  the simulator sets it for a sitting (`V8F` test-effort rule). Recognition does not apply, because the
  format is CR.
- **Criterion.** The learner masters component k if at least 8 of the 10 items are correct. This is the
  conventional 80% mastery-learning standard (Bloom 1968; Guskey 2007; read level: from memory, to be
  checked). It was chosen as a standard, not tuned to `c`.
- **Aggregates.** The compensatory version is a weighted share correct of at least 0.8, over the stated
  weights. The conjunctive version is at least 8 of 10 on every component in the essential set E.
- **Its ceiling.** The oracle `P(criterion | true state)`, computed by simulating the criterion 200 times per
  learner from the true state, sets the best any estimator can do. Every criterion result is reported beside
  it, because a 10-item outcome is itself noisy.

**What the recovery test now reports, on held-out learners and held-out items.** The calibration cohort for
the item and prior parameters and the evaluation cohort are different learners. Criterion items are never
calibrated. Reports:
- **Decision calibration.** Among claims with `P(s* > c | y)` in each of 10 bins, the share that pass the
  criterion, with the oracle's share beside it.
- **Error rates near the cutoff,** for learners whose oracle `P(criterion)` lies in [0.2, 0.8] and for all
  claims at `P >= 0.95` and `P <= 0.05`:
  - false mastery: claimed at `P >= 0.95` and the criterion failed;
  - false non-mastery: claimed at `P <= 0.05` and the criterion passed;
  - each with its signed direction.
- **Strata.** Every rate is reported by format of the answers observed (MC share: none, some, all), by
  exposure (share of answers on items already seen: lowest and highest tercile), by effort and load (`tau`
  tercile; any answer with `over > 0`; any assisted answer) and by answer-count bin (§5).
- **Too-few rule.** A cell with fewer than 200 claims, or fewer than 30 claims at `P >= 0.95`, reads TOO
  FEW and decides nothing. This answers the objection that a "≥ 0.95 share" can rest on a handful of claims.
- **Against the rivals.** Brier score and log loss on the criterion, against E0 (prior only), E1, E2 and
  E3-0, with learner-bootstrap 95% intervals.

**Accepted as a mastery claim** (pre-stated) when all of the following hold:
1. ECE on the criterion is within 0.03 of the oracle's.
2. False mastery at `P >= 0.95` is at most 0.07 in every stratum not reading TOO FEW.
3. E3 beats E0 and E3-0 on criterion Brier score with a lower bound above 0.

A stratum that fails is excluded from the claim's conditions, and claims there carry the practice label. A
held-out next-answer log loss remains a reported diagnostic and no longer decides anything (§5.4 is demoted).

### A2. What W1 and W2 cannot show

W0 checks only the implementation. In W1 and W2 the simulator both generates the answers and defines the truth
(`s*`, and now the criterion). Passing them shows only that the estimator recovers the simulator's own
construct, under the simulator's response model, at the simulator's answer counts and item-selection policy.
It does not show:
- that `s* > c` means mastery in any learner outside the simulator;
- that the simulator's link from state to delayed fresh-item performance (`decay_to`, test effort, the item
  draw) is right;
- that the simulator's nuisance terms are the real ones.

The criterion in A1 is external **to the estimator**, not to the simulator. Testing the link between
criterion and claim on real data, with a delayed unassisted test of fresh items given to learners whose
practice logs were filtered, is a later step. It needs a corpus with both: a horizon of *months* (a data
request) or *years* (collection). It is recorded as the next step for the state-estimation rung beyond C4.
Until it is done, every mastery claim carries "validated against the simulator's criterion only".

### A3. Support arithmetic, made well defined

§7's `1/V - 1/Vd` compared two **reruns** of the filter. Moment-matched sites depend on the state at which
they were formed, so the difference is not an amount of information attributable to the links, and it can
take either sign. It is replaced as follows.

**Fixed-site decomposition (primary).** Assumed-density filtering leaves, for each answer j, a Gaussian
site (precision `r_j`, location `m_j`), and the approximate posterior is exactly prior × Π sites. Run the full
filter once and keep its sites. Then, by Gaussian algebra on those **fixed** sites, with no rerun:
- `V0`: the prior marginal of the claim's quantity;
- `Vd`: prior times the sites on the claim's own components;
- `Vl`: prior times the sites on all other components (the links route their information through g);
- `V`: prior times all sites.

Reported shares:
- direct-first: direct `1/Vd - 1/V0`, links `1/V - 1/Vd`;
- links-first: links `1/Vl - 1/V0`, direct `1/V - 1/Vl`;
- the **interaction** (the difference between the two orders), reported rather than split.

When every site precision is non-negative, adding sites cannot raise a Gaussian marginal variance, so every
share is non-negative.

**When a share can be negative.** The 4PL with guessing (`c_i > 0`) or slip (`d_i < 1`) is not log-concave.
A moment-matched site can then carry negative precision: a correct guess on an MC item that pulls the
posterior wider. Any share involving such sites can be negative. Negative sites are counted and reported per
claim, and a claim whose direct share is negative is never "direct".

**Rerun sensitivity.** The direct sites were formed at linearisation points that the links influenced. So the
filter is also rerun on the direct answers alone (`lambda_k` fixed at 0, marginal prior kept). Where the
rerun's claim decision differs from the fixed-site `Vd` decision, the tier is the lower of the two, and the
disagreement is reported.

**Information on the claim, not only on the variance.** For every claim, the tier also reports the claim
probability under each subset: `P_prior`, `P_direct`, `P_links`, `P_full`. The cut-the-links check uses
`P_direct`, and the widened-prior check uses `P_full` recomputed under the widened prior.

**Conjunctive claims are reported by probability, not by a variance.** No single variance summarises
`P(min_{k in E} s_lk > c)`. Support is the 4-tuple of claim probabilities above, each computed by Monte
Carlo from the corresponding fixed-site joint posterior, plus the tier of each component in E.
- A conjunctive claim is **direct** only if it holds under `P_direct` and every component in E is direct.
- It is **inferred** if it holds only under `P_full`.
- It is **insufficient** otherwise.
A compensatory claim, `w's`, is one-dimensional, so its precision shares are reported as well as its
probabilities.

### A4. Plausible values: their correct use for group statistics

§9's "plausible values debias group statistics" was too strong. Plausible values give unbiased group
statistics only when the model they are drawn from conditions on every variable the statistic involves
(Mislevy 1991; Mislevy, Beaton, Kaplan & Sheehan 1992; read level: from memory). The rules:
1. **Conditioning model.** Draw from a posterior whose population model includes every grouping or outcome
   variable in the comparison as a covariate: for example the misconception-error rate for `c4_misconceptions`,
   or help-network degree for `m4_help_network`. Without it, the association is attenuated toward zero.
2. **No circularity.** Where the outcome is itself made of answers (C4's misconception errors are wrong
   answers in `lg`), those answers are **held out of the state posterior**. The level is estimated from the
   other answers, and the outcome enters only as a conditioning covariate in the population model. A
   statistic that cannot be separated this way reads NOT ESTIMABLE FROM ANSWERS.
3. **Per draw, then combined.** At least 20 draws per learner. The statistic, including any tercile or decile
   cut, is recomputed within each draw, and the draws are combined by Rubin's rules: point = mean over draws;
   variance = mean within-draw variance + (1 + 1/M) × between-draw variance.
4. **Individuals never get plausible values.** Individual claims use the posterior (§6). Plausible values
   are for population statistics only, and a learner's draw is never reported as their score.
5. **Floor.** Each switched target is first run in W1 with a planted group difference, against the
   true-state value. It is accepted only if the plausible-value estimate recovers the planted difference
   within its Rubin interval in at least 4 of 5 seeds.

### A5. Structural assumptions: what the design would miss, and the rival that would catch it

| assumption | what it would miss | rival (added to §4) and how it is caught |
| --- | --- | --- |
| static g | a shared, transient change across components, such as a sitting-level load or effort drop (the simulator's capacity cap `over`, sitting effort, `v8e4_es`) | **E5 sitting shift**: `g_l + h_ls` with `h_ls ~ N(0, tau_s^2)` per sitting (grey-box M3'); **E6 dynamic g**: dynamic-level's Elo and recency arms. Caught by A1's effort/load strata. A sitting-level drop would show as false non-mastery concentrated there |
| fixed item effects; success a function of one state | item memory: repeated items improve without fresh-item gain (`mem`, `stab`) | **E7 item memory**: `alpha exp(-hours / tau_m)` on repeated items (grey-box M2). Caught directly by A1, because the criterion uses fresh items: false mastery in the high-exposure stratum is the signature |
| a monotone, positive-discrimination 4PL | trap or recognition items that reverse the ordering of learners (`intuitive_fires`, `FAM_REC`), and the split between `theta` and `frac` | **E8**: a two-class item model on items flagged as traps by their item-rest correlation (negative or near zero), with free sign on `a_i`; **E1** (BKT) for the binary `frac` switch. Caught by A1's MC stratum and by bias by trap share |
| `beta log(1 + attempts)`, comparable across learners | attempts are endogenous: struggling learners get more, so the count proxies low state and the gain is mis-estimated | **E3-RW**: no count-based gain, only random-walk process noise. Caught by W2 bias by attempt-count tercile within true-state strata, and by criterion error by tercile |
| decay of evidence | §3 called it "equivalent" to process noise. **It is not, and that word is withdrawn.** Decay discounts old evidence; process noise widens the state; neither is a declining expected state | **E3-RW** (above), and **E3-F**: a mean that declines with the gap at a fitted rate. Caught by the 30-day criterion versus the 7-day one |
| scale and identification | a fitted logit on a different scale or sign from `s*` | Anchors: `g ~ N(0, 1)`, `lambda_1 > 0`, `sum_k mu_k` fixed to the calibration cohort's. Scale bias against `s*` is reported raw and is not equated away. The mastery decision rests on A1's criterion, which does not need the scale to match |

These rivals are scored on A1's criterion, not on next-answer log loss. E3 is kept only where no rival beats it
on criterion Brier score with a lower bound above 0. Where one does, that rival's term joins the estimator for
that stratum's conditions, or the stratum is excluded from them.
