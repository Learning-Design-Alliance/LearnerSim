# Audit interactions and implementation order (merged 4 Nov 2026 from the four area leads)

Sources: out/audit/{coupling,chunking,memory,beliefs}.md and their *-interactions.md, each with a cross-model adversary
review (reviews/2026-11-03-adversary-*-stub*.md).

## Shared statistics and mechanisms (who moves what)
- **The general factor across subjects** (P2_achievement; the DC rows via practice-accuracy generality .86–.89):
  - mostly memory's failure shrink (SP_FAIL = 1: .70; no_coupling: .834);
  - coupling's weak all-topic M0 and the shared learner factor;
  - chunked composite practice moves components together.
  Any memory, coupling or chunking change means re-reading the DC rows, and a DC move is not evidence about beliefs.
- **Practice accuracy feeds self-concept:** the chunked route triples practice accuracy (.66 vs .23). M1F and XFER both
  change accuracy levels and generality, so SC10's rule 8 must be redone after them.
- **HYPER is shared:** chunking's hyperedges and XFER's transfer map S both read it, so their results are not independent.
- **Decay of transferred gains:** gains XFER gives to topics never practised never decay until the topic is used, so
  memory's decay rule should land first.
- **Value decoupling (r5):** M1F assumes r5's decoupled value; on base-s2, G3 binds.

## Implementation order (one mechanism at a time, each against the base it follows)
1. **v8f r5 (value decoupling).** Waits on David's DC-rows decision (reviews/2026-11-04-QUESTION-FOR-DAVID.md); every
   other stub assumes it.
2. **M1F (memory):** a failure followed by the answer counts as study, replacing SP_FAIL (known-wrong; half-lives
   13–20 d vs 6.5 months).
   - Counted: DF1 (after a blind target review of its bound) and SU5 (on true scores too).
   - Guards: G3, P13 / P13r, M3, P1, P11.
   - Next memory defect queued: space() reads correctness, not recall.
3. **Chunk correction** (no_chunks on r5 at full size: harms nothing registered, so it is unconstrained there; P4 shows no reversal on r5 even with chunks; still a defect fix, so it stays in the order, but at low pattern priority): pK grows only with use; rich tasks contract formed chunks with a stated overlap rule.
   - Preceded by the `no_chunks` ablation, so we know what chunking carries (P4's expertise reversal, entirely).
   - Before XFER, because XFER's feasibility read ran on the defective takeover; XFER's rule 8 is redone after it.
4. **XFER (coupling from zero):** τ·S_AB·Δθ_B·(1 − θ_A/L_A) from HYPER partners.
   - Counted: K55-a on registered seeds at the source's dose.
   - Report rows: K55-b, K55-p, Erbeli γ (audit its harness first).
   - Risk: taught topics rising 31%.
5. **SC10 (self-concept structure at age 10):** a directed comparison map (Guo 2018).
   - Rule 8 redone after 2–4.
   - Predicted to fail C1 at the current A grid (stated).
6. **Later, each needing literature or data first:**
   - directed S, i.e. direction and interference;
   - K(t), opportunity to learn, with home shocks;
   - the chunk relation state (I3b; DataShop step logs);
   - self-concept fed by grades (teacher-grade object, K52);
   - space() reading recall, not correctness.

## Per-area interaction notes (as written by the leads)

### memory
# Memory: interactions of the M1F change (failure followed by the answer acts as a study)

For the orchestrator's `out/AUDIT-INTERACTIONS.md`. Change: in `space()` (world.py 1091) a failed new-day retrieval
multiplies the half-life by 1 + SP_G2·EPS_F·(1 − R), EPS_F .15, in place of SP_FAIL .85 (stub in `memory.md` §7).
Measured (scratch trace, r5 stack, N 500, spent seeds 0–1; `memory.md` §6) or reported from committed outputs (cited).

## Statistics the change would move

| Statistic | Evidence | Expected direction under M1F | Role in the stub |
|---|---|---|---|
| Effective half-life of maths components at the summer | trace: median 19.6 → 352 days (seed 0) | ×~18; the base forgets far faster than H2's 6.5 months | report (review B5) |
| Share of new-day retrievals failing | trace: .548 → .389 (seed 0) | down (memory lasts) | report |
| P2_achievement | trace: .860 → .790 (N 500, seed 0); SP_FAIL = 1 full size .82 → .70 (GENERAL-FACTOR-TRACE) | down, toward band | calibration only (read 31 Oct, 4 Nov) |
| DC1–DC4 on tests | SP_FAIL = 1: test-based DC rows move with the near-pair r (GENERAL-FACTOR-TRACE: near ratio .18/.20 vs .19/.16) | small | report; owned by beliefs (r5) |
| DC rows on practice accuracy / grades | did not move under SP_FAIL = 1 (r .86–.88) | none | not this change's lever |
| P13_summer_loss | trace: .201 → .193 | ≈ unchanged: the floor, not the half-life, sets summer loss | guard |
| DF1 (forgetting by ability), SU5, P13r | never computed anywhere (grep) | DF1 toward 0; SU5 more negative | counted tests (not read) |
| M3_pairs, P1, P11 | SP_FAIL = 1, seed 0 (31 Oct): M3 −.372 (out), P1 and P11 lost | harm risk | guards (standing harm rule) |
| H1, KP-c, NW-i, P9, RG1 | SP_FAIL = 1, seed 0: 0 → 1 | may gain; RG1 is noise (review §1) | report only (read) |
| LA_diff | forgetting ×[sealed] moves LA toward band (M1V-EXPLORATION, review §3); no_forgetting −8.6 SD | down; could undershoot .40 | guard / report |
| P7_level_ratio, LB_ratio_k, G4_skip | no_forgetting pushes them further out ([sealed], [sealed], [sealed] SD; PARSIMONY row 12) | risk of moving further out, since M1F moves toward the no-forgetting regime | report; possible harm |
| P8_pre_post | memory ×[sealed] drops it below band on v8f (M1V) | down | guard |
| G3_value | on the base it binds through value copying attainment (m1_g3 trace); on the v8f stack −.21 to −.24 under memory changes | small on r5; harmful on base-s2 | hard guard (review B2) |
| N2_bottom, G3_pap, P1_share | unsafe in wind tunnels, moved by memory (review N2) | unknown | report |

## Mechanisms shared with other areas

- **Coupling (general factor).** The cross-subject correlation has two routes: coupling through shared domains plus the
  learner factor (`general`, k_tilde), and memory's durability factor (SP_FAIL × ability-dependent success). no_coupling
  leaves P2 at .834 (31 Oct table); SP_FAIL = 1 lowers it to .70. So the general factor in tests is mostly memory's,
  not coupling's. If coupling's stub (growth from zero, direction) raises near transfer (K55), it raises P2 again:
  the two changes must be read together on P2, and M1F should go first because it removes an unsourced source of the
  factor before a sourced one is added.
- **Beliefs (value decoupling, v8f r5).** M1 was parked because G3 reads attainment through a value that copies it
  (r .70 vs .06–.32). The stub uses the r5 stack as its base; on base-s2 G3 would bind again. If r5 is not adopted,
  M1F needs B2's hard G3 guard on base-s2 and probably fails it. Self-concept is fed by practice accuracy, which M1F
  does not decorrelate across subjects (.86–.88 under SP_FAIL = 1), so the DC far rows are the beliefs lead's, not this
  change's. Gaming (bottom-out hint) attempts enter `space()` as failures: under SP_FAIL they shrink half-lives; under
  M1F (with the encoding mask, adversary §1) they leave them unchanged, so the gaming–attainment link behind G3
  weakens slightly.
- **A second defect in the same line (next memory stub, not this one).** `space()` reads correctness, not recall
  (world.py 1553 vs `via_recall` 1539): an MC success by recognition earns the full retrieval gain. Fixing it (K7 U7)
  moves LA_diff and LB_ratio (recall vs recognition) and shares FAM_HALF_X's patterns.
- **Chunking.** Chunk discovery and takeover are driven by composite attempts and their successes; longer component
  half-lives keep component levels above CHUNK_LEVEL longer, so more chunks may form (P10, T1). Not measured.
- **Item memory (facts.py, v7k/v7l).** The item layer already treats failure + answer as a study; M1F makes the
  component layer agree. No shared constant.
- **Summer (K15).** P13 is set mainly by FLOOR_FRAC: an 18-fold change in half-life moves it by .008. Any future
  change to FLOOR_FRAC (or summer use, K15's SU1–SU3) is the lever for summer, not M1F.

## Order

M1F changes one line of one mechanism and removes an unsourced constant (SP_FAIL) for a sourced one (EPS_F). It moves
P2 by about as much as coupling's or beliefs' changes would need, so it should not be implemented in the same round as
either. Suggested: after beliefs r5 settles the base (G3 visibility), before coupling's near-transfer stub.

### chunking
# Chunking: interactions with the other audit areas (lead draft, 4 Nov 2026)

What the chunking changes (§4.i of out/audit/chunking.md: pK grows only with use; rich tasks contract chunks; and the
`no_chunks` ablation) would move, and which mechanisms in the coupling, memory and beliefs areas share those
statistics. Numbers are from one spent seed (0, N 500, exploration); "moves" means the trace showed a change larger
than the stated noise, not a verdict.

## 1. Statistics the chunking changes move

| Statistic | Route through the code | Seed-0 evidence (base → `use`) | Notes |
|---|---|---|---|
| P4_novice, P4_expert | composite (3,4) science probe; the chunked route has no unautomated elements for assistance to remove (world.py l.1385) and halves practice on automated components (l.1573) | .189 → .449; −.013 → +.094; `no_chunks`: .091, **+.364** | the largest mover; the chunk route carries P4's whole expert-reversal direction |
| route share, formed chunks, formation day | pK update l.1590–1592 | .121 → .050; .100 → .055; day 117 → 233 | internal states |
| composite practice accuracy | the chunked route is .66 accurate, the worked route .23 | route share halves | feeds week_correct, so beliefs (§2.3) |
| component gains from composite practice | gain ∝ exp(−GAMMA_L · overload) (l.1543); the chunked route's overload ≈ 0 | not measured directly | feeds θ, so every test statistic and the general factor |
| LF_rt | short items only; θ is lower or later under the fix | −[sealed] → −[sealed] (band ≤ −.10) | still passes; .06 from its edge |
| P10, T1 | event lists keyed on chunk_day and disc_n | inside noise | readouts in doubt (FAILING-TRIAGE) |
| D1 | item size regressor, unchanged by chunking | .424 → .418 | does not move |
| P5, P6 | rich_score only (change 2) | P5 .474 → .466; P6 .488 → .476 | nearly inert today |
| P2_achievement | through θ: PROF_RATE ×0.5 moves it .829 → .799 (out/SENSITIVITY.md l.9) | not read in this trace | shared with coupling and memory |

## 2. Shared mechanisms

### 2.1 Load and capacity (with the response area and coupling)
Chunking acts on performance and learning **only through load**: one automated element in place of several, and
item_ext dropped (l.1367). `capacity()` (l.757) rises linearly with days (+0.25 per 180 days) for everyone, so a fixed
task's overload falls with time with or without chunks. A chunk change and a capacity change therefore move the same
P4 and composite statistics, and they cannot be told apart in P4 alone. GAMMA_L (learning) and GAMMA_R (response) are
the shared coefficients; any re-sizing of either (the response area, ordering item 5) changes what the chunk route is
worth. **Order:** chunking's correction before any re-sizing of GAMMA_L/GAMMA_R or capacity, or the size is fitted to
the defect.

### 2.2 Coupling
- Composite practice trains all the hyperedge's components (0.7 × gain, l.1574), and the chunked route trains them
  more (lower overload). Co-practice is therefore a route by which components move **together** that is not coupling:
  it produces cross-component correlation within a hyperedge, the same signature the coupling area reads as M's effect
  and the same one D(K55) near transfer would read. A coupling trace that does not hold chunking fixed (or run under
  `no_chunks`) attributes some within-edge co-movement to M.
- The redesign's relation state ρ (chunking §4.ii) is the second candidate, beside directed coupling, for "knowing A
  helps B": transfer of a relation to a new combination versus transfer of a level along M. K55-a (near transfer to an
  untaught neighbour) is a coupling test; transfer to a novel recombination is a relation test. They need separate
  instruments, and a joint data request (DataShop step logs, XES3G5M triples) should serve both.
- `HYPER` is within-domain and adjacent (components q, q+1, ...); the coupling M is within-domain too. The two
  structures overlap by construction, which is a confound for any identifiability reading of either.

### 2.3 Beliefs
Weekly self-concept reads class-referenced **practice accuracy** (week_correct, l.1873; BETA-TRACE: β ≈ 90% a 10-week
moving average of it). Composite attempts are 30% of practice in a domain once hyperedges are available (choose(),
composite_share .3), and the chunked route triples their accuracy (.66 vs .23). So the chunk correction lowers practice
accuracy and delays its rise for learners who chunk, which moves β and through β value (V8F_CS) and attribution: the
DC rows and P2_self_concept are exposed. The beliefs area's "perceived performance from grades" fork (b) would cut this
path; the order matters. **Chunking's correction should run on the same base as the beliefs candidate, not before and
after it**, or the DC-row change is double counted.

### 2.4 Memory
- Composite attempts write component spacing (`space()`, l.1578) and last_prac (l.1579), so a route change does not
  change forgetting directly (spacing reads attempts, not routes). The chunked route's learning gain is larger, so θ's
  peak, FLOOR_FRAC's floor and decay_to's targets shift up for chunkers.
- No chunk state forgets: disc, pK and prof are permanent within a cycle and cleared only at a cycle reset (l.2105–2110).
  The summer gap (SUMMER_DAYS 84) forgets components but leaves chunks intact, so a chunked edge after summer answers at
  mean(θ)·prof with a lower θ and an untouched pK. Whether chunks decay (Argote et al. 1990, theory.md l.201) is a
  memory-area question as much as a chunking one. Rickard's item-specific retrieval is already the memory area's
  per-item stability S; the redesign keeps the two separate (§4.ii).

### 2.5 LA, LF and P4 together
LA (MC vs CR) and LF (fluency after accuracy saturates) read short items only, so chunking reaches them only through θ;
neither is a chunk test. P4 is the one sourced pattern that reads the chunk route directly (Tetzlaff et al. 2025:
+.51 / −.43), so it is the guard most likely to move and the one any correction or redesign has to name in advance.

## 3. Proposed order (for AUDIT-INTERACTIONS.md)
1. `no_chunks` ablation on the consolidation seeds (no change to the model; tells the other areas what chunking
   carries in their statistics).
2. Chunk correction (§4.i) before any re-sizing of GAMMA_L, GAMMA_R, capacity or the coupling scale.
3. With the beliefs candidate on one shared base; DC rows read once.
4. The relation-state redesign only after the data and literature strand it names exist; coordinate its data request
   with coupling's K55 work.

### coupling
# Coupling: interactions of the XFER stub draft (coupling lead, 4 Nov 2026)

The change is shared-element gain transfer, Δθ_A += τ·S_AB·Δθ_B⁺·(1 − θ_A/L_A), with S taken from HYPER and τ = 1
(out/audit/coupling.md §2.2). The trace numbers below come from seed 0 at N 500 and a 10-day dose; they are directions,
not scored values.

## Statistics the change would move

| Statistic | Expected move | Why (trace or code) | Also moved by |
|---|---|---|---|
| **K55-a / K55-b / K55-b′** (new) | .002 → .395 / ≈ 0 / ≈ 0 | the counted test and its guards | — |
| **P8_pre_post** | up (taught levels [sealed] by day 100: [sealed] → [sealed]) | co-taught partners pass gains to one another: (0,1), (1,2,3) | memory (failure shrink, forgetting floor), beliefs (effort through value) |
| **P13_summer_loss** | likely down. Higher peaks raise the floor .5·peak, and transferred gains on components never practised never decay (`decay_to`: used = last_prac ≥ 0) | world.py 1174–1189; parsimony: coupling moves P13 by 12.9 z | **memory**: decay_to, FLOOR_FRAC, half-life. Its lead must decide whether a transferred gain stamps last_prac |
| **P2_achievement** (cross-subject r) | small. S is within domain; cross-domain routes (M0, the science/maths and history/verbal Ω overlaps) are unchanged | — | general factor (k̃), beliefs (value tracking attainment, COUPLING-TRACE), test τ (measurement share) |
| **P2_self_concept, DC rows** | indirect. Weekly practice accuracy rises, so class-referenced z changes only through spread; cohort z shifts | weekly_beliefs reads practice accuracy | **beliefs** (β update, the DC rows blocking v8f r5). They share the input |
| **LA** (spread and diff) | spread likely changes, because transfer saturates by (1 − θ/L) and helps low-θ receivers more | the additive form has no θ_A factor | memory (spacing), chunking |
| **G3** | possible; G3 is a "needed" guard under spacing | via taught levels | memory (spacing) |
| **P10 spurt, T1 dip** | chunks form earlier. Readiness needs every hyperedge member past CHUNK_LEVEL of L, and transfer raises co-members together | world.py 1305–1340; S is built from HYPER | **chunking**. The two areas reuse one structure, so their results are not independent |
| **LE** (far transfer) | ≈ unchanged. LE is span-gated, and no_coupling leaves it ≈ 0 | QUEUE 0d | chunking (span) |
| **KP-b / KP-c, C4, misconception firing** | small. frac θ/L enters known(), fires() and mis_which(); untaught components are unchanged | 1375, 1474–1489 | the C4 / PSTATE work |
| **Lesson encoding (anchors, organiser)** | anchor_strength reads θ·act; transferred θ raises a neighbour's anchor | 1225–1233 | (coupling itself: anchor_strength reuses M) |
| **P8b, value–attainment r** | slightly up through attainment → β → value | COUPLING-TRACE chain | **beliefs** |
| **Erbeli γ proxy** | negative in every arm (base −.07, XFER −.95). The harness needs auditing before it is read | the γ proxy in the trace | — |

## Mechanisms in other areas that share these statistics
- **Memory.** P13, P8_pre_post, G3 and LA. Its fix decides the fate of transferred gains, which never decay at
  present. **Order: memory's last_prac/floor rule should land before XFER**, or XFER's stub must state it.
- **Beliefs.** The DC rows, P2_self_concept and P8b move through practice accuracy and attainment. XFER only moves them
  indirectly. Land beliefs' DC fix first, so XFER is scored against a settled DC base.
- **Chunking.** Both read HYPER. The defect XFER would amplify is chunking's (a): pK rises on every composite attempt.
  Chunking's ablation (`no_chunks`) should be run with XFER off and on, so the two carriers of P10/T1 can be told
  apart.
- **K(t) (later, own stub).** It shares P13, the H-MOVE-like carry and the fadeout rows. It is independent of XFER's
  form.

## Suggested order (for the orchestrator)
1. Memory's transfer-relevant rule (last_prac / floor).
2. Beliefs' DC rows.
3. XFER: seeds 1–4 at the source dose first, then review.
4. Chunking redesign; it must re-check P10/T1 with XFER on.
5. Stub D (direction / interference / AND) and K(t), last.

### beliefs
# Beliefs: interactions with the other areas (4 Nov 2026; for out/AUDIT-INTERACTIONS.md)

Source: out/audit/beliefs.md (sections 1.3 and 5), from a trace on spent seeds 0–3 at N 500 (exploration; the script is
in the beliefs lead's working copy, to be committed as `traces/beliefs_far_contrast.py`). Nothing was changed in the model.

## 1. Statistics SC10 would move

SC10 stage A (a directed comparison map W in place of `FAMILY`, plus ψ's groups) changes β, and everything that reads β.

| Statistic | Why it moves | Direction expected |
|---|---|---|
| DC1–DC4, DV1, P2-SC (`explore_selfconcept`) | the map and ψ define them | re-defined; DC4 down (ψ off the old pairs) |
| BF1, BF2 | λ unchanged, but the contrast enters the own-standing weight (row sum S) | small; guard |
| RE1–RE4, r(SC, pre) | about half of β's matching path on tests is the reverse route (isolation arm .49 → .25) | guard; may need σ, τ refit |
| v8f's 14 value rows, TE1/TE3, AT4 | value reads β through T (β − f_bach averaged), c_S and c_A z(f_bach); f_bach carries the contrast | re-check; c_A carries W into value's cross-domain structure |
| AT rows, quitting, helplessness | attribution's cue is sigmoid(β); quitting reads β (V8E5_QS .17) | small, domain-specific |
| P2_achievement (maths–verbal test r) | the reverse route raises domain-specific accuracy where β is high; a contrast in β adds domain-specific effort | slightly down, if anything |
| DC far rows on tests | carried by the reverse route on the r5 stack, not by A | any change to β's downstream routes moves them |

Stage B (perceived performance from graded events) would also move every row that reads practice accuracy as
self-concept's input, and needs the teacher-grade object first (K52), which touches value (grade stakes) and effort.

## 2. Shared mechanisms

**Coupling (general factor) and memory (failure shrink) drive the DC rows through self-concept's input.**
- Practice accuracy correlates .86–.89 across domains in every arm traced (GENERAL-FACTOR-TRACE; this trace), above the
  model's own tests (.79–.83) and above the latent age-10 test correlations it should sit below (Guo et al. 2018
  plausible values .770–.854; the model's latent level .955, DC3-NEAR-TRACE).
- Because the input is that general, the own − far difference self-concept compares correlates only .46–.51 with the
  test difference. So the formation contrast is close to invisible on tests (positive far ratio on tests with the reverse
  route frozen), and the other tests leak own accuracy into the cross paths (+.15 to +.30).
- **Coupling** (M, L, mutualism, the shared learner factor `general` / k_tilde): any change that lowers the cross-domain
  generality of practice accuracy raises the test-visibility of the self-concept contrast. Expect the DC far rows on tests
  to move toward negative and DC3 near to fall. Re-read DC1–DC4 after any coupling change.
- **Memory** (SP_FAIL, failure shrink): SP_FAIL = 1 lowered the test r .82 → .70 but left practice-accuracy r at .86–.88
  and DC3 near on tests *rose* (pre-escalation review). So memory changes move the test side of the DC regression, not
  self-concept's input. A memory change can move DC3 near on tests with no change in self-concept's structure. Re-read
  the DC rows after any memory change, and do not read the move as evidence about beliefs.
- **Ordering advice:** SC10's stage A rule-8 arithmetic depends on the input's generality. If coupling or memory changes
  that generality, run them first and redo SC10's rule 8 after; if they do not, SC10 stage A is independent of them.

**Value decoupling (v8f r5).**
- β enters value three ways (T, c_S, c_A); the c_A route carries the dimensional contrast into value.
- The reverse route that carries the DC far rows on tests runs through value (T, c_S) and through quitting and the
  attribution cue. So v8f's settings move the DC rows (b_V .05 → 0 moved DC3 near .146 → .154), as already recorded.
- David's r5 options: option 1 (SC rows report-only) lets r5 be judged before SC10; option 2 makes r5 wait for SC10, and
  then needs its value rows recalibrated after SC10; option 3 is incompatible with SC10 (beliefs.md §5).

**Chunking:** no direct coupling found. Practice accuracy on composite items feeds week_correct, so a chunking change
that moves composite accuracy moves self-concept's input; small, not traced.

## 3. One correction for the orchestrator's merge

Section 8 of out/EQUATION-AUDIT.md says "effort reads self-concept (V8E2_AS .4/SD under the value stack)". On the r5
stack V8E4 removes self-concept from effort (`v8e2_motive`, world.py 1279–1280). β's live roles there are value,
the attribution cue and quitting. And a working note not in this repository line 88's "beta ≈ 90% accuracy" is the base model: on the r5 stack the
achievement shadow is about 15% of β's variance.
