# Coupling: rival-model test, design note (PROCESS 21; QUEUE "Coupling rival-model test")

Draft, 4 Nov 2026 (claude/unspecified). Nothing here is registered and no model or scoring code was changed. The rivals,
their discriminating predictions and the repo evidence on each are in `mechanisms.yaml` (entry `coupling`). This note
says which of them the current targets can tell apart, which corpus tests could, the switches to build, and the screen.

Inputs read: world.py 783–811, 1268–1308, 1706–1778, 2300–2330, 2470–2510; out/audit/coupling.md and
coupling-interactions.md; out/EQUATION-AUDIT.md §1 addenda 2–3 with traces/intervention_response.py and its six JSON
outputs; out/PARSIMONY.md; out/GENERAL-FACTOR-TRACE.txt; the identifiability and learners studies that mechanisms.yaml
cites; a literature note F1, K55, K56. `out/audit/c2-ablations.txt` does not exist. Only seed 0 of the c2
C_COUPLING-0 arm has been run (`out/patterns-v7k-ee-c2abl-coup0-seed0.json`), so the c2 numbers below come from that
seed against `r7psi0-ca0.30-bi0.40` seed 0. They show direction, not a scored move.

**Path correction for the queue item:** the reverse-reinforcement studies are in `a separate study`, not
`a separate study`.

## 0. What the simulator says about coupling before any rival is built

- **The network acts weakly.** R_INTRINSIC is .002, which is small beside practice. In the intervention trace, the
  boosted component keeps .46 of its effect (as is) and .53 (M = 0) at the end of year 2. Task partners gain +.080
  with M on and +.065 with M = 0, and distant maths and verbal gain ≈ 0 in every arm. Most spillover therefore does not
  run through M.
- **On the c2 stack, C_COUPLING 0 barely moves the cross-subject correlation.** On seed 0, P2_achievement goes from
  .851 to .833. The shared term of k̃ (.25b + .15h) carries it.
- **What does move, on seed 0:**
  - P13_summer_loss .269 → .347 (band .05–.35);
  - P13r .171 → .238;
  - P8_pre_post [sealed] → [sealed];
  - NWa_r [sealed] → [sealed];
  - P5_rich_pt [sealed] → [sealed];
  - LF_rt −[sealed] → −[sealed].
  Pass flips: KP-b, N2 and P1 are lost; B1 and W1 are gained. These moves come mostly through L = k̃ + Mθ in the θ/L
  readouts and the (1 − θ/L) gain factor. They do not come from growth passing between components.
- **The current form fails the one intervention contrast in the repo.** K55-a is .002, against .25–.80.

So the current targets mostly test whether M enlarges L. They do not test what kind of cross-component influence there
is. This is the main limit of any claim about coupling.

## (a) What the current target patterns can and cannot discriminate

These are the patterns that involve cross-component or cross-domain growth, from targets.py and patterns.BANDS plus
the trace harnesses:

| Pattern | What it measures | Rivals it separates | Rivals it cannot separate |
|---|---|---|---|
| P2_achievement (.55–.80) | r(maths, verbal) of test scores, end of year 2 | none in practice. Strong signed cross-domain coupling would lower it | current, common cause, shared opportunity, motivation, measurement overlap: all give a positive r. The k̃ shared term carries it in every arm (.851 → .833 at M = 0). Directed, AND and overlap act within a domain and leave it unchanged. **Known in advance: it passes under every rival that keeps k̃.** |
| P3 (\|d\| ≤ .10, chess) | far transfer from an isolated domain | nothing at current strength. Only M0 couples chess to anything, and P3 passes with and without M | all |
| P8_pre_post, P8_pre_gain | r(pre, post), r(pre, gain) | weakly, signed against the rest: time competition and interference push r(pre, gain) down, while amplification (current, directed gates) pushes it up | current vs common cause: a rate factor also gives a positive r(pre, gain), and on seed 0 M = 0 *raises* it (.074 → .102), so the amplification signature does not appear |
| P13 (.05–.35) | summer loss | presence and strength of M (+12.9 z in parsimony; .269 → .347 on seed 0); shared opportunity in its home-input form (summer is the period with no school input) | the form of M. P13 is confounded with memory (decay_to, FLOOR_FRAC), and its move comes through L, not influence |
| P10 / T1 | spurt, dip around a chunk | none. They are chunking statistics (XFER moves them through HYPER) | all |
| LE, TF, TG | transfer distance and span | none. They are gated by span (no_span is needed), and C_COUPLING 0 leaves TF and TG in band. LE is TARGET_IN_DOUBT | all |
| NWa_r, LF_rt, P5_rich_pt, G2, RG1 | capacity and readout rows | the readout route (θ/L with L = k̃ + Mθ) | every rival that leaves L alone looks like M = 0 here, so these rows cannot tell any of the eight rivals apart |
| DC rows, DV1, P2_self_concept (beliefs) | cross-domain self-concept | the sign of motivation-mediated spill across domains (the I/E negative path is calibrated) | motivation vs the others on achievement |
| K55-a / b / b′ (trace harness, not a counted pattern) | untaught neighbour / distant domain / same domain with no shared task | **overlap (XFER) vs current** (.50 vs .002); **overlap vs motivation and common cause** (a ≫ b′ against a ≈ b′ ≈ 0) | directed vs symmetric (the harness runs one way only); AND vs additive. **Known in advance under XFER:** K55-a has been read on seeds 0–4, and b′ is 0 by construction |
| Intervention persistence (trace; OTL-1 ≈ .53 at one year) | fade-out of a one-unit boost | none in the full simulator. About .5 is kept in every arm, because memory and the floor set persistence | current vs common cause (prior p .55 not borne out). **Known in advance** (EQUATION-AUDIT addendum 3) |
| Correlations growing with age | mutualism's core prediction | **no counted target.** The model also starts with correlated ceilings (k̃ at build), so even the current form does not make the manifold emerge | all. This is a gap for the age-as-input item |

**Rivals the targets cannot tell apart at all:**
- current vs common cause vs shared opportunity vs measurement overlap: every counted level correlation is positive under
  all four;
- directed vs symmetric: no target is directional;
- conjunctive vs additive: no target is at triple level;
- signed vs non-negative, beyond a weak pull on P8_pre_gain.

**Separable only by the K55 trace family:** overlap from current, and overlap from motivation and common cause.
**Separable from the rest by ablation:** motivation, using the MOT_FREEZE contrast on the M = 0 partner spill.

## (b) Corpus data tests that could discriminate

Each test has a floor that comes first. The floor plants the effect in synthetic data shaped like the corpus: the same
learners, the same attempt timing and missingness, the same item difficulties and the same curricular order. Only the
outcomes are simulated, as in conjunctive/STAGE3 §2. The floor also includes a world in which the rival produces the
same marginal pattern. The simulator itself can serve as the planting source: run world.py with a switch on, sample its
logs through the corpus's own observation process, and confirm that the instrument recovers the switch. Before any fit,
positivity is checked (the overlap study): the learners who hold estimates for both skills in at least three windows, and
for the asymmetry test, in both orders. Controls are learner-deranged and family-matched. Permutation is by learner,
the unit at which practice was "assigned".

1. **RI-CLPM on windowed skill estimates.**
   - *Data:* assist-longitudinal (multi-year), XES3G5M, Eedi, EdNet, Junyi (data/data-sources.json). The skill estimate
     is a per-learner, per-window ability on a KC cluster, from IRT or BKT with item difficulty held fixed.
   - *Pairs:* prerequisite pairs, same-domain pairs with no link, cross-domain pairs.
   - *Separates:*
     - common cause and shared opportunity: random-intercept correlation high, cross-lags ≈ 0;
     - current: symmetric positive cross-lags;
     - directed: asymmetric cross-lags that follow the prerequisite order;
     - signed: negative cross-lags on confusable pairs;
     - measurement overlap: a within-window residual correlation that is not lagged.
   - *Controls:* a slope per calendar window and per class (the H-MOVE lesson). A null not centred on 0 is the tell.
   - *Floor:* (i) a stable-trait world with no path must give ≈ 0 where a CLPM gives a positive path; (ii) a planted
     β of .05–.20 must be recovered at the corpus's own attempt density; (iii) a world where practice volume follows
     prior level (adaptive assignment) must not produce a cross-lag.
   - ECLS-K (named in DATASETS.md, not yet in data-sources.json) needs a data-sources entry before it is read.
     **Its cross-domain RI-CLPM is largely known in advance** (Bailey 2020, a nationally representative K–3 sample: paths
     "substantially reduced"), so it is a replication there, not a discovery.
2. **Asymmetry with the order controlled.**
   - Extend latent-edge/antisymmetry.py by splitting learners by the order in which they met each pair.
   - *Separates:* directed (the asymmetry holds in the non-curricular order) from shared opportunity / curricular
     sequence (the asymmetry follows teaching order).
   - *Floor arm needed and not yet built:* symmetric coupling plus a fixed curricular order. Does that alone produce
     antisymmetry? The existing floor shows a planted DAG at anti .822 and relatedness not leaking (−.004). It has no
     order-only arm.
   - Positivity is the binding risk: few learners meet a pair in both orders.
3. **Forward against backward transfer, same instrument.**
   - The reverse-reinforcement design run forward: does meeting a raise the next b answer among non-masters of b?
   - Run it on Eedi and on XES3G5M related pairs.
   - *Separates:* directed (forward positive, backward 0), symmetric (both positive), signed (backward negative), overlap
     (both positive in proportion to shared tags).
   - The backward half is **known in advance on Eedi** (null to slightly negative), so only the forward half and the
     XES3G5M replication are open.
4. **Conjunction in growth.**
   - Does the gain on C after a practice block depend on the product of A and B mastery? This is a different test from
     STAGE3's interaction in responses, which composite items produce anyway.
   - *Floor:* STAGE1-style planted conjunctions, with outcomes simulated at the real cell sizes.
5. **Shared opportunity.**
   - Split the cross-component gain covariance into within-class and between-class parts. This needs a class or group
     id: Eedi carries group ids; for assist-longitudinal, check whether it has a school id.
   - Change at a class move: H-MOVE's design with a slope per window.
   - Cross-domain correlation of summer change: ECLS-K fall and spring.
   - *Floor:* a planted class-by-term input of known variance.
6. **Measurement overlap.**
   - Does practising B move items tagged {A, B} but not items tagged {A} alone? Use Eedi's multi-level subject tags and
     XES3G5M's multi-KC questions.
   - *Floor:* plant a response that needs two latent skills on the multi-tag items only.
7. **Motivation-mediated spill.**
   - After a success run on A, do attempts, time per item and rapid guessing change on B, and does controlling them
     remove the gain on B?
   - assist-longitudinal may carry per-action affect estimates (check the file before planning on it).
   - HSLS09 holds maths only, so it cannot separate domains.
   - *Floor:* plant an effort-only route in synthetic logs.

**Cheapest first:**
- (3) forward transfer and (2) order-split antisymmetry reuse existing instruments, with corpora already on the
  recorded paths;
- (6) needs only item tags;
- (1) needs a new estimator and a new floor, so it is the most expensive, and the most discriminating.

## (c) Switches to build in world.py

Every switch is default-off and byte-identical when off. A checks.py switch-off regression covers each one. Each new
draw has its own stream (seed + a new offset), so the main stream and the pairing across arms are kept (PROCESS §8).
Each gets a constants.yaml entry in the same commit (PROCESS §20.1).

**Strength matching (CLAUDE.md: a control has to be the size of the thing it controls for).** Each rival's strength
parameter is set by one fixed rule: its contribution to the mean year-2 θ gain on taught components equals the current
form's contribution, which is the gain at C_COUPLING .8 minus the gain at 0, on spent seed 0. Without this, a rival
that "loses" may only be weaker.

| Switch | Rival | Parameters | Grid (screen) |
|---|---|---|---|
| COUP_DIR | directed | COUP_DIR_A (mix of M toward its HYPER-order lower triangle, ρ held at C_COUPLING); COUP_DIR_GATE w, COUP_DIR_T (a logistic gate on the prerequisites' θ/L multiplying lesson and practice gains); COUP_DIR_REV (direction against the teaching order) | A ∈ {.5, 1}; w ∈ {0, .5, 1}; T ∈ {.3, .5}; REV ∈ {0, 1} at A 1 |
| COUP_NEG | signed: confusion | weight of a negative block on adjacent same-domain pairs; ρ held; L ≥ .1 k̃ | {.05, .10} (×ρ) |
| MIS_SPILL | signed: misconception spill | added firing probability on a neighbour | {.1, .2} |
| TIME_COMP | signed: time competition | a fixed daily practice budget per domain, shared across its components | {1} |
| COUP_AND | conjunctive | AND_FORM (min \| product); AND_SHARE (share of 3-edges made conjunctive, own stream) | form × share {.25, 1} |
| RATE_G_SD | common cause | lognormal learner rate factor on all gains, run with C_COUPLING 0 | strength-matched, and ×½ and ×2 |
| OPP_CLASS_SD, OPP_HOME | shared opportunity | class-by-term multiplier on lesson gains; summer home input ∝ h | strength-matched; OPP_HOME {0, .02} |
| XFER_MAP | overlap | hyper \| omega, run with C_COUPLING 0, XFER 1, τ 1 (existing) | both maps |
| MOT_FREEZE | motivation (ablation) | beta, value and effort inputs held at build | {1}, with M on and M = 0 |
| MOT_X | motivation | cross-domain value spill weight from success | strength-matched |
| TEST_MIX | measurement overlap | share of a domain's test items that also need a component of another domain; pair (maths ← verbal) | {.2, .4} |

The **minimum set** for a first screen is 8 switches: COUP_DIR, COUP_NEG, COUP_AND, RATE_G_SD, OPP_CLASS_SD,
XFER_MAP, MOT_FREEZE, TEST_MIX. MIS_SPILL, TIME_COMP, OPP_HOME and MOT_X wait until their sibling shows a separable
signature.

New harnesses go in traces/. They measure, so they change nothing in world.py:
- **K55-rev**, the reverse ratio: teach the later component of a HYPER edge, test the earlier one, against the forward
  direction;
- **K55-p**, proportionality to S (already a report row);
- **delayed spill**: the neighbour's gain from the end of the boost to +90 school days;
- **AND boost**: boost one prerequisite of a 3-edge, and read the dependent's gain by tertile of the other prerequisite;
- **simulated RI-CLPM**: three or more waves of latent θ and of tests on the model, with the corpus floor's estimator;
- **within-class vs between-class** gain covariance;
- **mixed vs pure** test items.

## (d) Screen on spent seeds, and predictions stated now

**Design.**
- Spent seeds 0–4, N 500 in the wind tunnel for the pattern harness, and N 1500 for the trace harnesses.
- Arms: the current stack (c2: r7psi0-ca0.30-bi0.40); C_COUPLING 0; each rival at its grid centre, strength-matched;
  then the grid.
- At most as many runs at once as there are free cores, with process IDs captured at launch (PROCESS §9).
- Exploration only. Nothing is counted, and the counted seeds wait for a registration.
- The c2-ablation seeds 1–4 for C_COUPLING 0 are owed first: there is only seed 0 now.

**Predictions (sign or relation; written before any run).** An entry marked **K** is known in advance or fixed by
construction (rule 8), and it cannot count.

| Statistic | current | directed | signed | AND | common cause | shared opp. | overlap | motivation | meas. overlap |
|---|---|---|---|---|---|---|---|---|---|
| K55-a | ≈ 0 **K** | > 0 forward only | < 0 on confusable pairs | ≈ 0 unless the other prerequisite is held | ≈ 0 | ≈ 0 | .25–.80 **K** | > 0, small | ≈ 0 latent; > 0 on mixed items |
| K55-a − K55-b′ | ≈ 0 | > 0 | < 0 | > 0 conditional | ≈ 0 | ≈ 0 | > 0 **K** | ≈ 0 | ≈ 0 |
| K55-rev / K55-a | ≈ 1 **K** (symmetric) | ≈ 0 | — | — | — | — | set by S's asymmetry | ≈ 1 | ≈ 1 |
| delayed spill (end of boost → +90 days) | > 0 if M acts (weak at r .002) | > 0 once the dependent is taught | < 0 then recovers | > 0 only in learners holding the other prerequisite | 0 | 0 | ≤ 0 (fades with the source) | > 0 while effort is raised | 0 |
| simulated RI-CLPM cross-lag | > 0, symmetric | asymmetric | < 0 | > 0 in the interaction | ≈ 0 with a high RI r | ≈ 0 once class is modelled | > 0 symmetric, only during teaching | > 0 within the domain | ≈ 0 lagged; contemporaneous > 0 |
| between/within-class share of gain covariance | low | low | low | low | low | **high** | low | moderate (class incentive) | low |
| test r − latent r (cross-domain) | < 0 (noise) **K** | < 0 | < 0 | < 0 | < 0 | < 0 | < 0 | < 0 | **> 0 at TEST_MIX .4** **K** (algebra) |
| P2_achievement in band | yes **K** | yes | lower | yes | yes **K** | yes | yes | yes | higher |
| P13 | as base **K** | ≈ base | ≈ base | ≈ base | toward M = 0 (.35 edge) | lower if OPP_HOME > 0 | ≈ base | ≈ base | ≈ base |
| partner spill with MOT_FREEZE, M = 0 | — | — | — | — | — | — | — | **falls to ≈ 0** (the open test of the M = 0 route) | — |

**Decision rule for the screen (stated now).** A rival goes forward to registration only if at least one statistic
without a **K** separates it from the current form by more than the spread across seeds 0–4, in the predicted direction.
The comparison is signed, never `abs()`. A rival whose signatures all carry **K**, or appear only on the trace harnesses
and not in any corpus test with a passed floor, is reported as **not discriminable by this programme's data yet**. That
is a limit of the coupling claim, not a pass.

**What a registration can claim, from today's targets:** whether M enlarges L, through P13 and the readout rows. It cannot
claim which kind of cross-component influence the data favour. That claim needs at least one of tests (1)–(3) in (b),
with its floor passed.
