# Equation audit, area: chunking (lead draft, 4 Nov 2026)

Scope: the hyperedges (`HYPER`), readiness, the discovery hazard, the takeover of pK, the chunked route in `elements()`,
`rich_score`'s handling of chunks, and David's proposal (D) that the relations among components are a learnable
component inside the hyperedge. Nothing here edits world.py, patterns.py, targets.py or score.py. The traces ran on a
patched copy of world.py in a working copy (spent seed 0, N 500, two processes at once).

## 0. Memory (PROCESS §13 rule 8b)

The memory pass followed the session's repo-memory settings (not in this repository) and started from the 4 Nov repo-memory report (a working note not in this repository
"EQUATION AUDIT", "Chunking, repo-memory input"). Additions:
- **No chunk ablation exists.** `consolidate.py` ABLATIONS (l.27–48) has none, and no file outside world.py and the
  versions mentions `no_chunks`. The only runs that move a chunk constant are the sensitivity map (out/SENSITIVITY.md):
  CHUNK_LEVEL×[sealed] → T1_pass_share [sealed] → [sealed] (l.13); PROF0×[sealed] → P10_var_ratio [sealed] → [sealed] (l.21);
  PROF_RATE×0.5 → P2_achievement .829 → .799 (l.9), so chunking reaches the general factor; and
  out/NWH-CORRECTION.md l.161–162 (DISC_H0 ×0.5 / ×1.5 move one NW row).
- **Every pattern that tests chunking is already triaged as a target or readout problem, not a model miss**
  ([out/FAILING-TRIAGE-2026-11-03.md](../FAILING-TRIAGE-2026-11-03.md)): T1 (l.17, l.40) "base equals the no-change null" (binary 5-vs-5 with ties gives
  P(after < before) .34–.38 with no change); P10 (l.36) bands from no source number, daily variance with about one
  attempt a day is Bernoulli noise; D1 (l.19, l.27) "interactivity" is component count, the target is model-coded with
  no human reference. targets.py l.45: T1_pass_share "built in by response-time constants".
- **The theory documents describe a superseded rule.** page/model.html l.258 gives the chunk trigger as a threshold
  (min θ > θ*, n > n*); world.py's docstring l.31–33 says the same, and l.81–83 describes the v3 mixed-strategy sigmoid.
  The code (v5a, l.112–116 and 1581–1594) is a hazard, a logistic takeover and a proficiency.
- **Strand I3 (a literature note) proposed more than was built** (§(2),
  l.486–522): coverage evidence V_K, a comparison count, two chunk kinds (retrieval per item, schema per relation),
  three post-discovery stages, a lesson bonus in the mixture window, hysteresis, and chunk costs (12.1). The code has
  the hazard, the impasse term and the logistic takeover. I3's priors are "design suggestions" (l.546).
- **Real data on conjunctions** (l.553, `stage3_interaction.py`): 2,425 of 11,203 XES3G5M triples
  supported as conjunctive (median supported interaction +.100); the earlier "flat" reading (CHUNKING.md) was an
  aggregation artefact. CHUNKING.md's `NO EXPERTISE EFFECT` (novice − expert log-odds gap −.048, null hi +.329) stands
  for the gap; nothing tests per-triple shrinkage with expertise. So the data support hyperedges as such and say
  nothing yet about chunk formation.

## 1. What the code does, what the documents say, and whether they agree

| Piece | Code (world.py) | Documents | Agree? |
|---|---|---|---|
| Hyperedges | `HYPER` l.486: five fixed sets per taught domain, overlapping on one or two components ((1,2,3)∩(3,4), (4,5,6)∩(5,6,7)); composite items are one hyperedge each (l.1621) | theory.md l.52: "a set of components bound by one task" | agree |
| Readiness | l.1333–1336: (min share of limit / CHUNK_LEVEL) × min(1, together / CHUNK_COUNT); exceeds 1 (up to 1/.70 = 1.43) | model.html l.258: a threshold on min θ and n; I3: min mastery × coverage × (1 + comparisons) | **document wrong** (threshold); I3's coverage and comparison terms are **not built** |
| Discovery hazard | l.1583–1588: DISC_H0 · σ(DISC_K (ready − 1)) · (1 + IMPASSE · last_fail), per composite attempt; sets pK = PK0 .10, prof = PROF0 .60 | world.py l.112–113 "rises with readiness and after a failure"; I3 h = h₀σ(k_R(R − θ_R))(1 + γ_imp ...) | agree with both |
| Takeover | l.1590–1592: pK += TAKEOVER pK(1 − pK) on **every** later composite attempt on that edge | world.py l.114 "takes over logistically **with use**"; I3 l.505 "dp_K ∝ p_K(1 − p_K) **per use** ... must also beat the old route's strength" | **disagree: defect (a)** |
| Proficiency | l.1593–1594: prof += PROF_RATE (1 − prof) on attempts that used the route | l.115 "rising with use" | agree |
| Route choice | l.1322: chunked iff discovered and U < pK | l.114 | agree |
| Chunked level and load | l.1324: level = mean(θ) · prof; l.1328–29: one automated element, no unautomated; l.1367: item_ext dropped; l.1530: RT = RT_CHUNK | model.html l.261 "fewer elements"; theory.md l.178 "contracted into one node" | agree |
| Learning through the route | l.1543: gain ∝ exp(−GAMMA_L · overload); the chunked route has overload ≈ 0, so it trains the **components** more than the worked route | not stated anywhere | **unstated** (see §3) |
| "Formed" label | l.1704: chunked once pK ≥ .5, at end of day | l.116 | agree |
| Rich tasks | l.2308–2316: a chunked edge's components are set to their mean (no prof), then automation and unautomated elements are counted **per component**; overlapping edges are averaged in index order | model.html l.261: a chunked task "poses fewer elements" | **disagree: defect (b)** |
| Two chunk kinds | one `disc`, `pK`, `prof` per learner × edge | I3 l.490–492: retrieval chunks per item, schema chunks per relation | **not built** |
| Reset | l.2105–2110: every chunk state cleared at a cycle reset | — | — |

## 2. The three defect candidates

Trace: `trace.py` on a patched copy of world.py (working copy), spent seed 0, N 500, a full school year; arms: base,
`CHUNK_FIX=use` (pK grows only on attempts that used the route). Results below; the patched copy reproduces the unpatched world exactly when no flag is set (the base and the
base-with-rich-comparison runs gave identical statistics).

### (a) pK grows after discovery on every composite attempt — **defect**

Code and both design texts disagree (table above). It is not a harmless shortcut, because it changes how long the
mixture lasts. From discovery (pK .10, TAKEOVER .12), pK reaches .5 after exactly **19** composite attempts on the
edge under the code's rule (it draws nothing), and after a median **90** (10th–90th percentile 67–120) under the rule as written ("with use"), since a use occurs with probability pK
(a 20,000-run iteration of the update alone). Donner & Hardy (I3 9.1) place the recovery above the old trajectory within
about 50 practice opportunities; Rickard (8.3) about 60 exposures for item retrieval. The code's mixture is a third of
that; the rule as written is somewhat longer. Neither was calibrated.

Trace, seed 0, a full year (base → `use`; one spent seed, exploration, no counted statistic):

| | base | `use` |
|---|---:|---:|
| learner-edges discovered | .116 | .115 |
| formed (pK ≥ .5) by year end | .100 | .055 |
| median day formed | 117 | 233 |
| mean pK at year end, discovered edges | .86 | .52 |
| share of post-discovery attempts that grew pK without using the route | .22 | (.69 did not use it, and did not grow it) |
| chunked-route share of all composite attempts | .121 | .050 |
| accuracy, chunked route / worked route | .656 / .233 | .611 / .259 |

So under the code's rule 22% of pK's growth came from attempts that never used the route, and fixing it halves the
formed edges and the route share. Discovery itself is untouched (.116 vs .115), as it should be. The worked route's
accuracy is .23: composite items are very hard without the chunk, so the route carries most composite success.

Pattern statistics, base → `use` (bands from patterns.py):

| | base | `use` | band |
|---|---:|---:|---|
| P4_novice | [sealed] | [sealed] | [sealed]–[sealed] |
| P4_expert | −[sealed] | [sealed] | −[sealed] to −[sealed] |
| P10_spurt | −[sealed] | [sealed] | > [sealed] |
| P10_var_ratio | [sealed] | [sealed] | ≥ [sealed] |
| T1_dip_share | .329 | .360 | .60–.90 |
| T1_pass_share | [sealed] | [sealed] | ≥ [sealed] |
| D1_trap / D1_interactivity | [sealed] / [sealed] | [sealed] / [sealed] | [sealed]–[sealed] / 0–[sealed] |
| LF_rt | −[sealed] | −[sealed] | ≤ −[sealed] |

The defect matters most for **P4**: novices' benefit from assistance rises and experts' harm disappears (the
expert-reversal arm moves the wrong way). The mechanism is visible in the code: an expert on the chunked route has no
unautomated elements for assistance to remove (l.1385) and loses half the practice on automated components (l.1573),
so P4's expert harm runs largely through the chunk route; fewer formed chunks by day 270 means less expert harm. Each
P4 tercile × arm cell holds about 100 learners (SE of d ≈ .14), so the novice shift (+.26) is about 1.8 SE and the
expert shift ([sealed]) under 1 SE on one seed; P4_novice is not even monotone across arms (`no_chunks` gives [sealed]), so
only the expert direction is read from these runs. P10 and T1 move inside noise and stay far outside their bands, as
FAILING-TRIAGE predicts for readouts that cannot see the mechanism. D1 does not move (its regressor is item size).
LF moves slightly through θ (short items only) and still passes.

### (b) rich_score averages a chunk's levels but counts automation per component — **defect**

A chunked edge inside a rich task still poses each of its components as an element (`n_auto`, `n_un` l.2314–2316), so
chunking lowers a rich task's load only through the averaging (a weak component pulled toward the mean may cross the
automation threshold, a strong one may fall below it). `elements()` contracts a chunk to one automated element. The two
paths model the same claim differently. Further:
- it reads the "formed" label (`chunked`, pK ≥ .5) rather than drawing the route, and ignores prof, so a newly formed
  chunk is at full proficiency in rich tasks and absent from them the day before;
- overlapping chunked edges inside one task are averaged in index order (edge (1,2,3) then (3,4)), so component 3's
  value depends on the order of `HYPER`. Any contraction rule has to say how overlaps resolve: the trace's patched
  contraction subtracts a shared component twice (clipped at zero), which is one more reason the correction needs its
  own rule rather than a one-line fix.

Effect: rich_score is read only by `p5_p6_rich` (patterns.py l.1800–1809): P5 and P6, not P10, T1, P4, D1 or LF.
Measured on seed 0's year-end world (two branches of one world, so identical draws apart from the contraction):
P5_rich_pt [sealed] → [sealed] (band [sealed]–[sealed]), P6_support [sealed] → [sealed] (built in). Rich tasks draw three components from one
domain and two from another, so a whole chunked hyperedge is rarely inside a task and only 10% of learner-edges are
formed; the defect is real and nearly inert today. It becomes material if rich tasks are redesigned around hyperedges
or formed chunks become common.

### (c) The discovery hazard is positive at zero readiness — **intended design; negligible**

DISC_H0 σ(8(0 − 1)) = .05/(1 + e⁸) = 1.7 × 10⁻⁵ per attempt (3.4 × 10⁻⁵ after a failure). Readiness is never exactly
zero at an attempt (`together` is incremented before the hazard, l.1575), and I3's own form h₀σ(k_R(R − θ_R)) is
positive at R = 0 as well, so the floor is the chosen functional form, not a slip. Over ~100 composite attempts at
readiness ≤ .3 it gives at most a few-per-thousand chance of discovery. In the seed-0 trace .17% of discoveries came before 5 joint attempts
(median discovery at 37). The real limits sit elsewhere: readiness saturates in practice at CHUNK_COUNT 25, can exceed 1, and rises
with practice of any kind, with no evidence that the relation holds (I3's V_K). Document it; no stub.

### (d) Docstrings and model.html describe superseded rules — **documentation**

world.py l.31–33 (threshold), l.81–83 (v3 sigmoid); model.html l.258 (threshold). Correct the documents to the code
(EQUATION-AUDIT.md, cross-cutting). world.py's docstring is the orchestrator's to change (no edits to world.py here).

## 3. Audit section (for EQUATION-AUDIT.md §2)

**What it is.** A learner × hyperedge has three states: discovered (a flag set by a readiness hazard), pK (the chance
of choosing the chunked route) and prof (that route's accuracy multiplier). The chunked route answers at mean(θ)·prof
with one automated element and a fixed fast time.

**What it rules out (concrete cases):**
- **A relation known apart from its parts (D).** A learner who knows the fraction-addition procedure (find a common
  denominator, then add numerators) but is weak on one sub-skill cannot be represented: the route's level is mean(θ)·prof,
  so relational knowledge is a scalar on the components' mean.
- **A relation that is wrong.** Applying the steps in the wrong order, or adding across (ds1190's add-across), cannot be a
  chunk; prof < 1 scales accuracy down uniformly, with no characteristic error.
- **Transfer of a relation to new components.** The relation lives on one fixed set; learning "common denominator
  first" for edge (1,2,3) gives nothing on (4,5,6).
- **Groupings the modeller did not list**, and a retrieval chunk beside a schema (I3).
- **A chunk that costs.** Using the route can never be worse than its accuracy multiplier; there is no decomposition
  failure (Knoblich 1999, I3 12.1), no inflexibility, no U-shape (Taatgen & Anderson 2002, I3 9.5).
- **Unlearning or competition.** pK and prof only rise after discovery (l.1590–1594); a chunk cannot be abandoned
  after misleading practice, and the old route never competes back (I3 9.5 asks that the new route beat the old one's
  strength).
- **Evidence that the relation holds.** Readiness reads the weakest share of limit and a joint count (l.1333–1336), so
  consistently wrong co-practice raises readiness as much as correct co-practice (I3's coverage term V_K is not built).
- **A new schema that is slow.** The route is always one automated element at RT_CHUNK; a schema that is new, correct
  and still effortful cannot exist.
- **Hysteresis and bimodality.** The takeover is a smooth logistic, so the catastrophe flags (I3 11.1) cannot appear
  except through noise.
- **Practice through the route training the route.** Using the chunk trains the components (more than working it out,
  since overload is near zero), and trains prof only a little; under ACT-R's production compilation (I3 9.5) use
  strengthens the compiled rule, not the parts.

**Sourced?** The phenomenon is sourced (Chase & Simon 1973; Chi et al. 1981; Gobet et al. 2001); the second-route
structure, the hazard and the logistic takeover follow I3 §(2), itself built from Rickard 1997, Siegler & Stern 1998,
Donner & Hardy 2015 and Taatgen & Lee 2003. **No constant is sourced**: CHUNK_LEVEL .70, CHUNK_COUNT 25, DISC_H0 .05,
DISC_K 8, IMPASSE 1, TAKEOVER .12, PK0 .10, PROF0 .60, PROF_RATE .05, RT_CHUNK 3 s. The one number a source gives
for the takeover's length (~50–60 opportunities) is not matched by the code's rule (exactly 19).

**Patterns that depend on it.** P10 (spurt, 0/5), T1 (dip, 0/5), D1 (interactivity, 0/5), P4 (expertise reversal on
the science (3,4) edge, 0/5), P5 and P6 (rich tasks); LF reads short items only and touches chunking only through θ.
P2_achievement moves with PROF_RATE (SENSITIVITY.md l.9), so chunking feeds the general factor through practice gains.
Under `no_chunks` (seed 0, §5): P4_expert −[sealed] → **[sealed]** (assistance helps experts) and P4_novice [sealed] → [sealed];
P10 and T1 have no events; D1 .424 → .421; LF −.180 → −.158; P5 .474 → .476. So the model's expertise-reversal
direction in P4 is carried entirely by the chunked route, and nothing else registered depends on chunking.

**P4 is a guard, not evidence.** The route is defined with no unautomated elements and assistance removes only
unautomated ones, so P4's expert reversal is built by that definition (`no_chunks`: P4_expert [sealed]). It is cognitive
load theory's redundancy account in kind, but its size is set by unsourced constants; a P4 pass may never be cited as
evidence that chunks form.

**Can its tests fail?** Not as built. T1's dip share at base equals the no-change null, and its pass share is built in
by the RT constants; P10's bands have no source number and its readout is Bernoulli noise; D1's target is model-coded
and its regressor is the component count, which chunking does not change per item. "Formed" (pK ≥ .5) is a label the
model sets, so a test that formation follows practice passes by construction. A test that could fail needs either
the source's instrument (changepoints on a continuous, speeded score: FAILING-TRIAGE T1) or a prediction the mechanism
does not build in (transfer to novel recombinations, §4.ii).

**Class.** Phenomenon **sourced**; rule and constants **plausible-unsourced**; the pK update (a) and the rich-task
contraction (b) **known-wrong** against the model's own design text; (c) intended.

**Next.** (1) The `no_chunks` ablation (§5) on the consolidation seeds, to learn what chunking carries. (2) The
correction stub (§4.i), after (1), with its own test. (3) The redesign (§4.ii) waits for the evidence it names; it is
not a candidate for constants now.

## 4. Stubs (DRAFTS; not in [PREREGISTRATION.md](../../PREREGISTRATION.md))

### 4.i Correction stub DRAFT: "chunk route takes over with use; rich tasks contract chunks"

**Status.** A mechanism change, not a pure correction: it changes draws (route choices, discovery hazards, practice
gains) and the trajectory of every learner-edge, so it is tested like any candidate (PROCESS §10; the rule
"corrections prompted by a candidate do not serve that candidate" does not apply because no candidate prompted it).

**Change, behind a flag `CHUNK_1104` (off by default, byte-identical when off):**
1. pK += TAKEOVER pK(1 − pK) only on attempts that **used** the chunked route (world.py l.1590–1592: `old = found &
   route[m]`). Success-conditioning (`& y`) is not part of this stub: neither design text says it, and it would add a
   second change to one mechanism (rule 6). It is reported as a side arm.
2. rich_score contracts each chunked edge to one element: its components' level becomes mean(θ)·prof (as `elements()`),
   and it poses one automated element in place of its components'. **Overlap rule:** a component in two chunked edges
   within one task is assigned to the edge with the higher pK (ties: the larger edge); the other edge is contracted over
   its remaining components. This is a stated rule, not a sourced one; it removes the dependence on `HYPER`'s order.
   The rich path keeps reading the formed label, not a per-task route draw, as now (a further change would be a
   separate stub).

**Feasibility (rule 8), from the trace and the update's own algebra:**
- Under the code's rule the takeover length is **deterministic**: exactly 19 composite attempts from discovery to
  pK ≥ .5 for every learner-edge (pK's growth draws nothing). Under the corrected rule it is a distribution: median 90,
  10th–90th percentile 67–120 (20,000 iterations of the update alone, TAKEOVER .12).
- Seed 0, a full year (section 2a): formed learner-edges .100 → .055; median formation day 117 → 233; route share of
  composite attempts .121 → .050; discovery unchanged (.116 → .115).
- Calibration row, reachable inside a plausible grid: if the takeover should match Donner & Hardy's ~50 opportunities,
  TAKEOVER ≈ .21 under the corrected rule gives median 53 (10th–90th 36–79); .24 gives 48. That is a calibration of one
  constant to one sourced length. **Report-only** (adversary, §6): the stub is registered with TAKEOVER unchanged, and
  no chunk constant is fitted before the relation-state comparison of §4.ii.
- Guards that can fire on the comparator (rule 8c): P4 can (it moves +.26 / +.11 on seed 0); LF can (−.180 → −.164,
  .06 from its edge); P5 and P6 only through change 2, and barely (.474 → .466, §2b); P10, T1 and D1 cannot carry a verdict (their
  readouts are in doubt) and are reported only.

**Predictions under the exact rule (rule 8b):**
- Takeover length from deterministic 19 to median ≈ 90 (67–120) at TAKEOVER .12.
- About half as many formed chunks by year end (seed 0: .100 → .055) and formation about four months later.
- P4: novices' benefit from assistance rises and experts' harm shrinks (seed 0: .189 → .449; −.013 → +.094). P4's
  expert arm therefore moves **away** from its band; the stub must say so in advance, not discover it.
- T1_dip_share and P10 do not become testable: their readouts are the problem (FAILING-TRIAGE). The stub claims no
  pattern.

**Its own test.** Two parts, and only the second can fail for a reason other than a coding error:
1. *Implementation check (not counted):* the takeover-length distribution on a spent seed matches the iteration above
   (median within 80–100 at TAKEOVER .12). This can fail only if the code is wrong.
2. *Counted test (once T1's harness is on the source's method, FAILING-TRIAGE T1: changepoints on a continuous, speeded
   score):* among learner-edges with a detected transition and ≥ 50 later attempts, the share whose post-transition
   performance exceeds the pre-transition trajectory within 50 attempts is ≥ .70 (Donner & Hardy: > 80%). The same
   statistic is reported on every logged discovery with ≥ 50 later attempts (blind to the detector), with the censored
   share; a gap between the two is a finding about the detector (adversary, §6). The corrected
   rule makes the mixture last longer, so this can fail; the current rule's 19-attempt switch would pass it more easily,
   which is exactly why the comparison is informative. Until T1's harness exists, the stub has no counted test and is
   judged by its guards only, and it says so.

**Guards.** Every currently passing pattern within its band on 5 seeds (the standing harm rule); P2_achievement
reported (it moves with PROF_RATE); P4, P5, P6, D1 reported.

**What it does not do.** Make chunks learnable relations, add costs, or source any constant.

### 4.ii Redesign sketch: a learnable relation state per hyperedge

**Idea (D, and the adversary's item 4).** Each hyperedge e carries, per learner, a **relation state** ρ_ie: how well the
learner knows how the components combine (the order of steps, which output feeds which input, which rule applies).
It is separate from the components' proficiency θ_ik and from item retrieval (stability S per item). Three stores,
three updates:
- **item retrieval** (per item, already in the model): answers a familiar composite item fast and specifically;
- **components** θ_ik: the parts;
- **relation** ρ_ie, with an optional **order** or **binding** sub-state (a permutation or a sign per step pair), so
  "knows the parts, wrong order" is a state.

A composite answer then needs the parts **and** the relation: η = f(θ_i,e) + g(ρ_ie) − overload, with the chunked route
available when ρ is high (load contracts). Errors become characteristic: a wrong order produces a specific wrong
answer; a misconception in ρ is a buggy procedure (links to C4's procedural items). The existing psi (task-class
knowledge, world.py l.2319) is a whole-task relation already; ρ is its per-hyperedge analogue, and the two should
share one form.

**What updates ρ.** Practising the composite (co-activation); explicit relational instruction ("find a common
denominator first"); comparing two instances of the same relation over different components (Gick & Holyoak 1983;
Alfieri et al. 2013, d = .50 [.44, .56], I3 13.2); failure at an impasse (Knoblich 1999). Repetition of one item builds
item retrieval, not ρ (Rickard 1997: "highly specific to the practiced problems").

**What it predicts that the current model cannot, and so the evidence that would test it:**
1. **Transfer to novel recombinations.** After practice on (a,b,c) items, a new item with the same relation over
   different components transfers in proportion to ρ; after rote practice on fixed items it does not. Held-out item-level
   data with new combinations are needed (the adversary's settling test).
2. **Order changes.** Presenting the same components with the steps reordered (or a problem needing the reverse
   relation) separates ρ from θ: high-θ, low-ρ learners fail; the current model predicts no change.
3. **Overlaps.** A component shared by two edges gives a learner two relations through one part; ρ predicts selective
   transfer between overlapping edges that share a relation, none between edges that share only a component.
4. **Instruction contrast.** Co-practice versus explicit rule instruction, at matched time, should differ on ρ-dependent
   items (new combinations) and not on familiar items.
5. **Response times.** Item retrieval: RT variability falls only (race; Compton & Logan 1991); relation (schema)
   chunk: variability rises then falls (mixture; Rickard 1997). Two kinds, two RT signatures.

**What is needed before any constant:**
- a literature strand (proposed: I3b) on relational and procedural knowledge as separable from component skills:
  Rittle-Johnson & Schneider (procedural vs conceptual, already the C4 item-type rubric), Gentner's structure mapping,
  ACT-R production compilation (Taatgen & Lee 2003), VanLehn's repair theory of bugs, the knowledge-component
  literature on conjunctive vs compensatory composition; with sizes for transfer to new combinations and order changes;
- data with **new recombinations and timed steps**: DataShop step logs (ds1190 fraction addition has the add-across
  bug as an order/relation error; timed steps for the RT signatures), XES3G5M triples (stage 3 already finds conjunctive
  structure in 21.6%; a per-triple expertise reading is the next instrument), Eedi diagnostic questions for relational
  misconceptions. Each reading needs its detection floor and positivity check (CLAUDE.md);
- a decision about overlap (one relation per edge vs relations shared across edges).

**Not now.** It is a redesign of a mechanism whose tests cannot yet fail; sizing it before the instruments exist would
fit constants to nothing.

## 5. `no_chunks` ablation (text for consolidate.py; not edited)

```
"no_chunks": ("chunk discovery and the chunked route", "DISC_H0=0.0"),
```

With DISC_H0 = 0 no learner-edge is ever discovered, so `disc` stays False, the route is never drawn (`elements()`
l.1322 requires `disc`), pK never leaves 0, `chunked` is never set (so rich_score's averaging and T1/P10's event lists
are empty), and every composite is worked out. **It is not draw-neutral:** the discovery draw at l.1585 still consumes
`w.rng.random(len(i))` (so the stream is unchanged by the hazard's value, which is good), but the route draw at l.1322
also still runs, and composite outcomes, gains and therefore all later draws differ, which is the point of an
ablation. P10 and T1 then return NaN (no events) and must be read as "not computable", not as a fail or a pass;
consolidate's report should list them as such. A second arm, `chunks_instant` (`PK0=1.0,PROF0=1.0`), isolates the
transition from the contraction: chunks still form, but there is no mixture and no accuracy dip.
Seed 0 (real world.py, `OVERRIDE=DISC_H0=0.0`): no learner-edge discovered; worked-route composite accuracy .273
(base [sealed]); P4_novice [sealed], P4_expert [sealed]; P10 and T1 NaN (0 events); D1_interactivity [sealed]; LF_rt −[sealed];
P5_rich_pt [sealed], P6 [sealed]. P4 is the one pattern chunking carries.

## 6. Cross-model adversary on these drafts

Review: reviews/2026-11-03-adversary-chunking-stubs.md (openai/gpt-6-sol). Its objections, checked against the code,
and what changed:

1. **P4's dependence on chunks is bookkeeping, not evidence of chunk formation.** Accepted. The chunked route is
   *defined* with no unautomated elements (l.1328–29), and assistance only removes unautomated elements (l.1385) and
   halves practice on automated ones (l.1573), so `no_chunks` flipping P4_expert to [sealed] shows the reversal is built
   by that definition. Cognitive load theory's account of expertise reversal (redundancy for learners who hold a schema)
   is the same mechanism in kind, so the design is not arbitrary, but its size is set by unsourced constants. Added to
   §3: P4 is a guard on this mechanism, never evidence that chunks form. The ablation's trajectories diverge after the
   first would-be discovery, as the reviewer says; §5 already says it is not draw-neutral, and `chunks_instant` is the
   arm that isolates the transition from the contraction.
2. **The counted test selects detected transitions with ≥ 50 later attempts.** Partly accepted. Donner & Hardy selected
   by changepoint too, so matching their selection is the point of using the source's instrument; but selection can
   favour clear, early cases. The stub now requires the same statistic on **every logged discovery** with ≥ 50 later
   attempts (blind to detection) beside the detected set, and the censored share (discoveries with fewer than 50 later
   attempts) reported. A gap between the two is itself a finding about the detector.
3. **pK and prof are monotone; no unlearning, competition or reversal.** Accepted; added to "rules out" in §3.
   (Within a cycle no chunk state ever falls; chunk-interactions §2.4 notes that summer does not touch them either.)
4. **Readiness rises with practice of a wrong procedure.** Accepted: readiness reads min share of limit and a joint
   count only (l.1333–1336), so co-practice that is consistently wrong still raises it. Added to §3. This is I3's
   missing coverage term V_K (9.3), and it goes into the redesign, not the correction.
5. **A chunk is always cheap and fast** (one automated element, item_ext dropped, RT_CHUNK). Accepted; it is the
   "no costs" point in §3, now with the newly-acquired-but-slow case named.
6. **The 2,425 conjunctive triples support interactions, not discovery, takeover or these hyperedges.** Agreed; §0
   says the data support hyperedges as such and nothing about formation.
7. **Most important: represent and test the relation before tuning the takeover; otherwise the fix improves the timing
   of a structurally wrong mechanism.** Partly accepted. The correction stays, because the code contradicts its own
   design text and P4, the one pattern the route carries, moves with it: shipping a model whose takeover runs on
   attempts that did not use the route is a known defect whatever replaces the mechanism later. But the TAKEOVER
   calibration row (≈ .21 for Donner & Hardy's ~50) is **demoted to report-only**: no chunk constant is fitted until the
   relation-state comparison (§4.ii) has been run, and the correction is registered with TAKEOVER unchanged.

Not accepted: none outright. The reviewer's settling design (randomised fixed-example practice vs explicit relational
instruction or varied examples; familiar, recombined and reordered items, timed, with error types) is adopted as the
evidence list in §4.ii.

## Orchestrator: no_chunks on the r5 stack at full size (4 Nov 2026; out/NOCHUNKS-R5.txt; spent seeds 0–4, comparator bi-025)

- **No credited carried pattern is harmed**, and none not credited either. AT5, G2, KP-b and NW-i become carried
  (noise-level patterns).
- **Largest moves:**
  - P10 and T1 lose all their events (they become "not computable");
  - P1_gain_1101b [sealed] → [sealed] (−[sealed] SD; P1 still passes);
  - small moves in RG_rate, EE1 and P8_pre_gain.
- **P4 on the r5 stack has no expertise reversal even with chunks:** novice .297, expert .340; without chunks .258 and
  .274. The lead's finding that "the reversal comes entirely from chunks" came from a base-model trace (N 500, seed 0).
  On the value-decoupled stack the reversal is already gone, which is a separate problem for P4 (failing on both
  stacks).
- **Parsimony class on r5: unconstrained.** Removing chunks harms nothing registered. The chunk correction is still
  worth making (it is a defect against the design), but it is low priority for the patterns, and P4's reversal is a
  question for the beliefs or value side on r5.

## Orchestrator: CHUNK_1104 implemented and screened (4 Nov 2026; out/patterns-v7k-ee-{choff,ch1104}-seed*.json)

- `world.CHUNK_1104` (default 0): (1) `old = found & route[m]`, so pK grows only on attempts that used the chunked route;
  (2) `rich_contract()`: each formed chunk in a rich task is one automated element of level mean(θ)·prof, overlap by pK
  then size. Flag off: 371 of 371 statistics identical (N 500, seed 0).
- r5 + CHUNK_1104 vs r5, spent seeds 0 / 1, N 500 (a screen; the harm rule needs 5 full-size seeds): lost AT5, M2, N2 /
  G2, N2, NW-i, P1, P9; gained AT4, W1 / G4, M2. Only N2 is lost on both, and N2 is carried on 4/5 with N2_bottom
  near its edge (STATUS 88); M2 flips sign between seeds. P4 at N 500 is noise-dominated (novice .297 → .027 on seed 0,
  .285 → .408 on seed 1). No counted test (§4.i: none until T1's harness exists).
- **Ready to register with guards only, on the r5 stack, once r5 is decided** (David); five full-size counted seeds
  from the unspent set.
