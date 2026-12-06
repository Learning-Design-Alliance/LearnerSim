# C1 draft: misconceptions (Misconceptions as intuitive fragments, and conceptual change)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: rivals not written with signatures for the in-world form`.

**Verdict: C1-READY DRAFT, with one finding about the conditions.** Signatures are written against both rivals.
Against the null they sit on existing targets (KP-a's framing difference, TK). Against coherent theory, the one
existing target is KP-g, whose band is judgement on a qualitative source. The sharpest signature against coherent
theory, cross-fragment association, has **no target and no analysis yet**. Data that might observe it exist (Eedi
2024 misconception labels), and no study has tried them. **The finding:** the in-world form is applied to school
maths, and for bounded procedural tasks the literature this mechanism cites favours the rival (rule-like coherent
states: K1 §2.4, Tatsuoka; K43 MV6). The conditions below say so.

## Blindness

Written from K1 (whole), K49 §1, K43/K44 as cited there, and the code that states the in-world form (`world.py`
docstrings v6c, v6c2 and v7c, constants l.535, 554, 576, 598, `mis_set`, the fragment set-up at l.940-966). No model
output for this mechanism was opened. Nothing under `out/` holding results was opened, nor any trace, STATUS table or
score file. Target definitions were read from `targets.yaml`, without the grading clauses.
**One exposure by accident, disclosed:** a `grep IL3 *.md` printed `PREREGISTRATION.md` l.2357, a before/after list
of model statistics. It includes KPa_*, KPg_gap, TK_trap, RF1_d and D1_trap values. I saw it before this file's
signatures were outlined. I did not use those values, and every threshold below is a source's number or one the
sources' own bands set (K1-a, K1-g). A reviewer should still treat this file as **not blind to those six values**.

## The in-world form being specified

- N_PRIM = 2 fragments per taught domain. A fragment is shared across misconception components (PRIM_OF_Q: components
  1 and 5 map to fragment 0, component 3 to fragment 1), so "a fragment shows up across topics". Each learner holds
  each fragment with probability MIS_PREV = .7, independently across fragments, at a priority mu ~ .9 Beta(2, 2), equal
  in both framings at the start.
- On a trap item the fragment answers when `sigmoid(MIS_K (mu - frac x cue)) > u`, where frac is the schema's share of
  limit and cue is the schema cue per learner x component x framing (1 school, CUE_EVERY = .7 everyday). **u is drawn
  once per learner x fragment x framing** (v6c2), so answers are deterministic within a framing for a fixed state.
- School practice is school-framed. Everyday items appear only in tests.
- Change: after a trap error the fragment's priority is multiplied by (1 - MIS_CORRECT frac (.5 + conf)), and the cue
  rises by SC_ERR (.5 + conf)(SC_MAX - cue) in that framing. SPILL = .3 of the change goes to the other framing. A
  teacher who knows the misconception raises the cue weekly in both framings. A refutation lesson adds RF_SC to the
  cue and weakens the fragment by RF_PRIM. Peers pass fragments (MIS_PASS).
- So the form claims: (i) wrong answers on trap items come from a held fragment and depend on framing through the cue;
  (ii) they are stable within a framing; (iii) fragments are independent of each other, and coupled only across the
  components that share one; (iv) change re-prioritises: the cue rises and the fragment weakens, never to zero
  (Potvin et al. 2015).

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no-misconceptions (null) | no fragments: trap errors are slips, guesses and elimination | in the record |
| coherent-theory | a framework theory (Vosniadou; Chi's ontological categories): one latent presupposition per learner x domain sets all its intuitive answers together. Inconsistency is a transitional by-product of instruction. K1's "framework-theory variant". | in the record |
| coherent-rule (proposed split) | for bounded procedural maths, learners hold a rule (Steinle & Stacey's L and S decimal codes; Jansen & van der Maas's balance-scale rules; Tatsuoka's signed-number rules). The rule is applied consistently across items and framings of that component, and transitions are rule switches. | proposed: it is the coherent view in the world's own domain, and it predicts differently from coherent-theory on S3 |

## Falsification signatures

### S1. Against the null: framing moves accuracy, and the lost points land on the intuitive answer (existing targets)

- **Observable.** The same learners on isomorphic trap items, school-framed vs everyday-framed. (a) The accuracy
  difference, school minus everyday (`KPa_diff`). (b) Among everyday-item errors, the share that are the intuitive
  answer (`KPa_intuitive`, band ≥ [sealed]).
- **Source.** Steinberg & Sabella 1997 via Bao & Redish (SECONDARY): 90% vs 54% correct, a difference of .36. 36 of
  the 46 lost points went to the intuitive answer (.78, derived). K1-a's bands are .20-.45 and ≥ .6.
- **The form predicts** a positive difference and an intuitive share well above what elimination gives. **The null**
  predicts a difference of about 0, because slips, guessing and elimination do not read framing. It also predicts an
  intuitive share near elimination's 1/3 + 2/3 x share of limit, which falls toward 1/3 for low attainers.
- **What sinks the form in favour of the null:** (a) a framing difference whose interval includes 0. (b) alone does
  not separate them, because elimination imitates part of it (K49 §1, EL1).
- **Level match, from the record's next step.** The KP-a band rests on *one item*, and the harness pools all everyday
  trap items over 10-11 components. Compute the item-level statistic (one isomorphic pair per component, reported per
  component) beside the pooled one before reading (b).

### S2. Against coherent-theory: answers switch with framing, not at random (existing target KP-g)

- **Observable.** Per misconception component: agreement of the intuitive/not indicator between two items of the same
  framing, minus agreement between items of different framings (`KPg_gap`, band ≥ [sealed]).
- **The form predicts** a clearly positive gap. There is a separate u per framing, the cue differs by framing, and
  answers are stable within a framing. **Coherent-theory** (and a single misconception plus response noise) predicts a
  gap of about 0: the presupposition applies wherever the content is relevant, and noise is the same within and across.
- **Sources.** diSessa, Gillespie & Esterly 2004 (ABSTRACT here; a FULL read of §4.2 is recorded in
  target-ages-verified): subjects "changed answers systematically based on these features". Table 2: 12 of 18
  responding subjects gave different answers for isomorphic tube and string situations. Smith & Wittmann 2008 (FULL)
  ask for within-context and across-context consistency to be computed separately, which is this statistic.
  Straatemeier et al. 2008 (ABSTRACT): no coherent naive classes on the EARTH test.
- **What sinks the form in favour of coherent-theory:** a gap ≤ .05, with its interval excluding .15. The .15 is
  judgement (K1-g), anchored on the direction only.
- **Limit.** The source is a qualitative interview study of force at ages 5-16, coded with 94-99% agreement and no
  kappa. The world's items are school-maths trap items. KP-g supports the sign, not the size.

### S3. Against coherent-theory, the sharpest test: are different fragments independent? (no target; data might exist)

- **Observable.** Within a domain, the association between a learner's misconception answers on components that map to
  *different* fragments, conditional on attainment (a residual or tetrachoric correlation). Compare it with the
  association between components that share a fragment.
- **The form predicts** about 0 across fragments, given attainment (fragments are drawn independently), and a high
  value within a shared fragment. **Coherent-theory predicts** a strong positive association across the whole domain:
  one presupposition sets every intuitive answer, giving latent classes of coherent naive learners. **Coherent-rule
  predicts** high association within a component across items and framings, and little across components that are
  different rules.
- **What sinks the form in favour of coherent-theory:** a cross-fragment conditional association about as large as
  the within-fragment one (ratio ≥ .7), or a latent-class analysis that finds coherent naive classes spanning
  fragments. Straatemeier et al. 2008 found none, but in earth astronomy, not maths. Bao & Redish 2006 report strong
  class states with a weak first factor (K1-c, K1-f), which fits mixed states better than one latent theory.
- **Finding: no target, and no analysis yet.** No registered target computes this. The Eedi NeurIPS 2020 release cannot
  link misconceptions between questions (K1 §3.6). The 2024 Eedi misconception labels
  (`a separate study`) might link them, and no study here has tried. The world also has only
  two fragments per domain and three misconception components, so the in-world statistic has few pairs per learner.
  **S3 stays unrunnable until a study tests whether the 2024 labels support the linkage. That takes weeks, on data
  the programme may already hold.**

### S4. Form check: within-framing stability (source via K44; report-only)

- **Observable.** Among learners whose answers show one misconception, the share with any inconsistent pair across
  isomorphic items of the same framing in one sitting.
- **The form predicts** about 0. The readout threshold is fixed per framing (v6c2), and the state changes little
  within a sitting because tests do not apply correction.
- **Source.** Braithwaite et al. 2019 via K44 SD5: in the whole-number perseveration group (one consistent
  misconception), 36% of children have any inconsistent pair of 8, and 78% of the variable-strategy children at the
  same low percentile do. Smith & Wittmann 2008 also report mixed models within a single physical context.
- **What sinks the form:** a within-framing inconsistent-pair share ≥ about .2 among one-misconception learners.
  Braithwaite's .36 already exceeds that, so **on that source the form is too stable**. This is report-only: the
  pair counts and the design have to be matched (K44 marks it shape-only). The world has one misconception per
  component and no strategy pool.

### S5. Against coherent-theory: does change spread? (no sized source)

- **Observable.** After a refutation lesson on component A, the change in trap accuracy on an untaught component B of
  the same domain: (i) B shares A's fragment; (ii) B has a different fragment.
- **The form predicts** some change in (i), because the fragment's priority falls (RF_PRIM, mis_set) and is shared,
  while the cue stays per component. It predicts about 0 in (ii). **Coherent-theory predicts** substantial spread to
  both, because reorganising a presupposition is domain-wide. Strict knowledge-in-pieces predicts less spread than the
  form, even in (i): the change stays local to its context.
- **What sinks the form:** a spread to (ii) of at least half the direct effect (coherent-theory), or no spread to (i)
  (strict pieces).
- **Finding: no target.** RF1 (Schroeder & Kucera 2022, FULL) measures only the refuted conception. No source read in
  this programme measures untargeted misconceptions in the same domain after a refutation. Report as a gap. A search
  of the conceptual-change literature for "transfer of conceptual change" designs is the step.

### Not a signature: the age and instruction trajectory (K1-d)

The form gives consistent-naive answers before instruction: with frac about 0 the fragment fires in both framings.
After that it gives a mixed middle (school framing correct, everyday still intuitive) and then consistent-correct
answers. Framework theory predicts the same shape: coherent, then synthetic or fragmented, then reorganised. Rising
consistency across framings does **not** separate the two, so it is not written as a signature against
coherent-theory. Within one fragment, before instruction, the form and coherent-theory agree. They part only across
fragments, which is S3.

## Conditions (to write into the record)

- **Assessment support:** isomorphic items differing in framing (FCI-style physics, one item pair: Steinberg & Sabella);
  interviews about force across contexts (diSessa et al. 2004); Eedi diagnostic MC (option concentration, C4, held
  out); classroom MC misconception items (Sadler et al. 2013, KR-20 .53-.71); refutation-text experiments, mostly
  science, maths k 5, g .32 (RF1).
- **Performance regime:** typical, unaided, mostly ungraded diagnostics.
- **Measurement:** observed MC choices or coded interview answers. KP-a and KP-g rest on secondary or abstract-level
  reads. `D1_trap` is a model-coded construct and must not be used as a target until it has an independent human
  reference (CLAUDE.md; the record's miss note says the same).
- **Temporal scope:** one sitting (framing), up to a school year (Sadler), and about 8 months for persistence (Steinle &
  Stacey; MI2, a calibration candidate).
- **Population and context:** university engineering physics (KP-a), ages 5-16 interviews (KP-g), grades 7-8
  physical science (TK), Eedi school maths (C4), Melbourne Years 4-10 decimals (MI2). The world runs school maths at
  ages about 8.5-10.5.
- **Domain moderator, the finding.** K1's synthesis: the direct tests favour fragmentation *for conceptual knowledge of
  the natural world*, and rule-like coherence *for bounded procedural tasks* (Jansen & van der Maas 2002; Tatsuoka
  et al. 1989; Steinle & Stacey's stable L and S codes). The world's misconception components are school maths, often
  procedural (decimal and fraction comparison, signed numbers). There the fragment form is an extrapolation in a
  domain where the literature favours the proposed coherent-rule rival. Each maths component's use of this mechanism
  should be labelled as one until S3 or a within-component consistency test (Steinle & Stacey's code stability, K43
  MV6) is run.
- **Claim support:** performance claims about answer kinds on trap items in a framing.

## Notes for the record

- `sources.read_level`: diSessa 2004 ABSTRACT (FULL §4.2 via target-ages-verified); Steinberg & Sabella SECONDARY via
  Bao & Redish 2006 (FULL preprint); Potvin et al. 2015 ABSTRACT; Butterfield & Metcalfe 2001: the term
  (hypercorrection) is from K7. Hypercorrection is a term of the change rule. It is not tested by any signature here
  and has no rival in the record.
- `rivals` should add coherent-rule. The two coherent views agree on S2 (both predict a gap of about 0). They part on
  S3: domain-wide association for coherent-theory, component-local association for coherent-rule.
- `construct_coverage` should add the facet "cross-fragment structure": represented (independent fragments), not
  observed by any target.

## Check

Checked 2026-11-06 by claude/unspecified (independent checker, no part in drafting), against the `misconceptions`
record in `mechanisms.yaml` (rivals `coherent-theory`, `no-misconceptions`; null `no_misconceptions`; blocker `C1:
rivals not written with signatures for the in-world form`) and PLAYBOOK.md l.314-360. Sources checked: K1 §2.2-2.5,
3.1, 3.3, 3.6, synthesis l.225 and the K1-a/c/d/f/g rows; K43 MV6 and the Steinle & Stacey read; K44 §2.2 (Braithwaite
et al. 2019); K49 §1 (l.27-30, 71); `targets.yaml` KPg_gap (estimand, Table 2, coder agreement), TK_trap (KR-20) and
RF1 (maths k 5, g .32); `world.py` l.576, 965-966, 1290-1305, 1523. No model output was opened.

**Sources: supported.** Steinberg & Sabella 90% vs 54% is secondary via Bao & Redish (K1 l.148, 270). The 36 of 46
lost points (.78) is derived and correct. diSessa et al. 2004 is ABSTRACT, with Table 2 (12 of 18 different) and
94-99% agreement with no kappa, as `targets.yaml` records. Smith & Wittmann is FULL, and Straatemeier ABSTRACT, with
no coherent naive classes. The 36% vs 78% figures (K44 §2.2), Sadler KR-20 .53/.64/.71, RF1 maths k 5 g .32, Potvin
ABSTRACT, and the domain moderator (K1 synthesis point 2) all match. Tatsuoka rests only on the wiki's coding of an
abstract (K1 l.274). The draft cites it through K1 and does not overstate it. In `world.py` the framing cue enters
only through the fragment test (`schema_cue` is defined but never called), so the null's predicted framing
difference of about 0 is correct for the in-world form. Elimination's 1/3 + 2/3 x share of limit matches K49 l.71.

**Null: stated (S1)**, observable, directional, separating on (a). The draft rightly says (b) alone does not separate
the form from the null. This passes.

**Rival `coherent-theory`: answered.** S2 (KP-g: within-framing minus cross-framing agreement; the form predicts a
positive gap, coherent-theory about 0) is observable, directional and separating, and it sits on an existing target.
Its .15 is judgement, and the draft labels it so. S3 (cross-fragment conditional association) is the sharper
signature. Its untestability is stated, with the data lead. S5 is written, with its gap named. This meets the blocker.

**Conditions: written.** The domain-moderator finding is the important part, and it is well supported: for bounded
procedural maths, the cited literature favours the rule-like coherent rival.

**Notes, not blocking:**
[sealed] The draft says it is **not blind** to six model values (KPa_*, KPg_gap, TK_trap, RF1_d, D1_trap). Its thresholds all
   trace to source bands set before this draft (K1-a, K1-g) or to the draft's own derivations, so the signatures
   stand. A reviewer applying this to the record should keep that disclosure with it.
2. The proposed `coherent-rule` rival has predictions on S2 and S3 but no sink condition of its own. Before it enters
   `rivals`, write one, for example: across components that share a fragment, the conditional association is about 0
   while within-component cross-item and cross-framing consistency is high. That sinks the form in favour of
   coherent-rule.
3. S4 already contradicts the form on Braithwaite's .36 (report-only). Carry that forward as an open miss candidate,
   not as a C1 item.

**Verdict: PASS.** It meets C1 as drafted. Notes 1 and 2 go with it when it is applied.
