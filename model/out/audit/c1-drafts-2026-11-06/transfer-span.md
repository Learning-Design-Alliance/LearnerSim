# C1 draft: transfer-span (Transfer span and noticing)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: no written falsification signature against TAP`.

**Verdict: C1-READY DRAFT.** Signatures are written against the null (on existing targets) and against TAP (on a
target that has to be registered: Schwartz & Martin 2004, read at abstract level only, so its size has to be read
before it is registered). One more rival is proposed below. The vs-TAP test needs one new harness step. It needs no
new world construct.

## Blindness

Written from the theory, the sources and the code that states the in-world form: `world.py` docstring v6a/v6a2,
the constants at l.566-569, `case_lesson`, the span update in `attempt`, the notice gate in `attempt` and `test_score`.
No model output for this mechanism was opened. Nothing under `out/` that holds results was opened, nor any trace,
STATUS table or score file. Target definitions were read from `targets.yaml` (source, estimand, harness statistic,
mismatches; the grading clauses were not read).
**One exposure by accident, disclosed:** a `grep IL3 *.md` printed `PREREGISTRATION.md` l.2357, a before/after list
of model statistics (it includes TF_ratio, TG_ratio, TG_routine and P4_expert values). I saw it after this
mechanism's signatures were outlined and before this file was written. No threshold here comes from it. Every number
below is a source's number or derived from one.

## The in-world form being specified

- Per learner x component, one scalar span s in [0, 1], start SPAN0 = 0.3. It is not a vector over context
  dimensions (K3's proposal), and it has no processing type.
- On a short item at distance d, success is multiplied by a notice gate
  `sigmoid(NOTICE_K (s - d) + NOTICE_0)`, with NOTICE_K = 8 and NOTICE_0 = 2. Tests use TEST_DIST.
- s grows by SPAN_G d (1 - s) after a success at distance d > 0. Lessons add SPAN_CASE (tell), 2 SPAN_CASE
  (separate), SPAN_CMP (compare) or SPAN_INV (invent), each times (1 - s). They all give the same theta gain.
- So the form claims: (i) a transfer barrier that is about *noticing*, read out on every far item of the component,
  whatever the item asks for; (ii) the barrier is lowered by a standing state that lessons and far successes build;
  (iii) routine items (d = 0) barely read the span. At s = 0.3 and d = 0 the gate is sigmoid(4.4), about .99.

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no-span (null) | no barrier: notice = 1; lesson kinds differ in nothing | in the record |
| tap | transfer-appropriate processing (Morris, Bransford & Franks 1977): what transfers is the processing done at study. A test is passed when it asks for that processing. There is no standing span. | in the record |
| pfl (proposed) | preparation for future learning (Bransford & Schwartz 1999; Schwartz & Martin 2004): invention prepares the learner to *learn* from a resource at transfer. It does not widen unaided application. | proposed as a split of tap. The two predict different things on the TAP test below, and the sources name it separately (F4 §3.1) |

## Falsification signatures

### S1. Against the null: equal routine performance, unequal far transfer (existing targets)

- **Observable.** After two lesson kinds with the same knowledge gain: the difference on routine items, and the ratio on
  far items. Targets: `TG_routine` (band [sealed] to [sealed], held-out) with `TG_ratio` (diagnostic) and `TF_ratio`
  (held-out; staged sign-only).
- **Sources' values.** Schwartz et al. 2011 (FULL): routine 70.1 vs 75.2% (Exp. 1) and 64.8 vs 66.4% (Exp. 2), so the
  differences are -5.1 and -1.6 points. Far-transfer ratios 2.33 (spring, Exp. 1), 2.18 (Exp. 2) and 2.55 (surface
  pressure). These are derived from Table 1 and rounded once. Gentner et al. 2003 Exp. 2 (FULL): 48% vs 19%, a ratio of 2.53.
- **Span predicts** a ratio clearly above 1 with |routine difference| ≤ .08. **The null predicts** a ratio near 1 at
  equal theta gain. That is the record's "TF and TG ratios collapse".
- **What sinks the form in favour of the null:** a TF or TG ratio whose interval includes 1.2 or less, with the routine
  difference inside ±.08. Read TF as sign-only (compare > separate), as stages it. The harness's unit is a
  ratio of mean accuracies, and the source's is a ratio of shares using the principle once. The ratio's level moves
  with the separate arm's base rate, so only the sign is a fair test. The other result that sinks the form is a
  routine difference outside ±.08 *in the invent arm's favour*. That would mean the lesson kinds differ in theta,
  which the form denies.
- **Limit.** This separates span from the null, not from TAP. Both span and TAP predict the S1 pattern, because
  comparison and invention are relational processing and the far tests ask for relational processing.

### S2. Against TAP and PFL: does the advantage depend on what the transfer test lets the learner do? (registrable target)

- **Observable.** The far test is given in two versions, unaided and with an embedded learning resource (a worked
  case on the target structure given at the start of the test). The statistic is the invent-minus-tell difference on
  far items in each version, and their interaction.
- **Span predicts** an advantage on the unaided test at least as large as on the resourced one. The span is a standing
  state, and its gate acts on any far item. A resource adds the same small span and theta to both arms, so the ratio
  shrinks toward 1 and does not grow.
- **PFL predicts** no advantage on the unaided test and an advantage only with the resource: a positive interaction.
- **Source.** Schwartz & Martin 2004, two classroom studies in 9th-grade statistics: tell-and-practice and invention
  gave "the same transfer results ... when there was no learning resource, but the invention condition did better
  ... when there was a learning resource", replicated with classroom teachers (F4 §3.1, ABSTRACT).
- **What sinks the form in favour of PFL:** the unaided difference is ≈ 0 (its interval excludes the size S1 asks of
  span, d ≈ .3 as in Schwartz et al. 2011's d .27-.33), while the resourced difference is positive. The abstract
  already reports this direction, so on that source **the form predicts the wrong sign of the interaction**. It is
  not yet a counted result, because the effect sizes were not read.
- **The sources disagree, and that has to be recorded.** Schwartz et al. 2011 found the invention advantage on an
  *unaided* far test three weeks later (TG_ratio). Schwartz & Martin 2004 found none unaided. Same research group,
  different domain (density/speed vs statistics) and different instruction. The span form fits 2011 and not 2004.
  A signature that both sources pass needs a moderator the form does not have, for example how much the invention
  task made the structure explicit.
- **Harness, no world change.** Run the TG branch twice: once as now, and once with `case_lesson(w, idx, k, "tell")`
  for both arms just before the far test. The gap between the two is the matched statistic.
- **To register it:** read Schwartz & Martin 2004 in full (Cognition and Instruction 22(2), 129-184), for the arm
  means, SDs and n per test version. It stays report-only until that read is done.

### S3. Against TAP: a crossover by test processing at matched distance (no target exists)

- **Observable.** Two study conditions (A: relational comparison; B: surface or verbatim study of the same cases) and
  two far tests at the same distance, one asking for relational mapping and one asking for surface or verbatim
  recognition of case features.
- **Span predicts** no crossover. The span is one scalar per component, so any lesson that widens it helps every far
  item, and none can hurt one. At matched distance the order of the arms is the same on every test.
- **TAP predicts** a crossover: A > B on the relational test and B > A on the surface test (the Morris et al. 1977
  shape: semantic study better on a standard recognition test, rhyme study better on a rhyming one).
- **What sinks the form:** both simple effects reliable and opposite in sign (each |d| ≥ .2), at matched distance.
- **Finding: nothing can observe this now.** The world has no processing-type attribute on items or lessons, so the
  in-world form cannot even state the surface test. No registered target, and no dataset held here, crosses study
  processing with test processing on a component-level transfer task. Morris et al. 1977 is the canonical crossover,
  but it is item memory (word recognition), outside this mechanism's conditions. Pan & Rickard 2018's
  response-congruency moderator is a TAP signature for retrieval practice, not for span. **S3 is written, and cannot
  be tested until a source with this design is found and the world gets a processing attribute.** S2 is the
  testable vs-TAP signature meanwhile.

### S4. A form check: noticing versus schema quality (proposed; registrable)

- The form puts the whole compare/separate difference in the *notice* gate, multiplied onto success. So a hint at
  test that tells the learner the trained component applies (notice = 1) should close the compare/separate gap. All
  lesson kinds give the same theta.
- A schema-quality reading (Gentner's analogical encoding: comparison yields a better abstracted schema, not only
  better noticing) predicts that the compare advantage partly survives the hint.
- **What sinks the form:** with a hint, compare > separate with an interval excluding 0. The form predicts a hinted
  ratio of about 1.
- **Target:** none registered. Gick & Holyoak-style hint conditions are the classic design. No hinted-versus-unhinted
  compare/separate numbers were read in this programme, and K3 does not cite one. Report as a gap.

## Conditions (to write into the record)

- **Assessment support:** far-transfer *use of a principle or structure* on one or a few transfer tasks: a
  negotiation case (Gentner Exp. 2, judge-rated, agreement .90), ratio use on spring-constant and surface-pressure
  cases (Schwartz et al. 2011, coded, agreement > 98%), and routine word problems. Unaided ("sequestered") tests
  only. Resourced transfer tests (Schwartz & Martin 2004) went the other way, and the form does not cover them.
- **Performance regime:** typical, unaided, in one session (Gentner) or one instructional unit (Schwartz: 8 days of
  instruction).
- **Measurement:** observed, coded, binary per participant per case (Gentner) or a share of cases (Schwartz). The
  harness reads mean accuracy, a different unit, so only the sign is comparable.
- **Temporal scope:** same session (Gentner); 1 week to 21 days (Schwartz et al. 2011). Nothing beyond a month.
- **Population and context:** undergraduates (Gentner) and Grade 8 in one US middle school (Schwartz). The world runs
  at ages about 8.5-10.5, so the TF and TG rows are off-age. Star & Rittle-Johnson 2009 (Grades 5-6, ABSTRACT)
  supports the sign of comparison > separate, not its size.
- **Claim support:** performance claims about far-transfer *use*. A claim about the span itself is a state claim
  with no direct observable.
- **Outside the conditions:** distance gradients (no source scales distance), span growth from successes at distance
  (SPAN_G: no source tested it), and the scalar-span assumption across context dimensions (Barnett & Ceci's
  dimensions, read only at secondary level).

## Notes for the record

- `performance.held_out_targets` lists `P4_expert` (expertise reversal, Tetzlaff et al. 2025). That is a test of
  assistance, not of transfer, and no source of this mechanism predicts it. Check whether it belongs to another
  mechanism (cognitive load or known-state) before it counts as a miss here.
- The record's `sources` give `read_level: unspecified`. From K3: Gentner et al. 2003 was SECONDARY in K3 and FULL in the
  TF_ratio registry entry. Schwartz et al. 2011 is FULL. Morris et al. 1977 is ABSTRACT. Schwartz & Martin 2004 is ABSTRACT.
- `construct_coverage` should add a facet, "transfer with a learning resource (PFL)": not represented, not observed.

## Check

Checked 2026-11-06 by claude/unspecified (independent checker, no part in drafting), against the `transfer-span`
record in `mechanisms.yaml` (rivals `tap`, `no-span`; null `no_span`; blocker `C1: no written falsification signature
against TAP`) and PLAYBOOK.md l.314-360. Sources checked where readable: K3 §7.1, §8.1, §8.2; F4 §3.1; `targets.yaml`
TF_ratio, TG_ratio, TG_routine (source, estimand, reliability, timing); `world.py` constants l.566-569 and the span and
notice lines (1496, 1647, 1837, 2532-2571). No model output was opened.

**Sources: supported.** Schwartz et al. 2011 values, Exp. 1 and 2, match K3 §8.2 and the TG registry entries (grade
8, d .27-.33, coder agreement > 98%, delayed transfer at 21 days). The ratios recompute from the unrounded table
values: 53.5/23.0 = 2.33, 50.9/23.3 = 2.18, 35.2/13.8 = 2.55, 48/19 = 2.53. Gentner et al. 2003 is SECONDARY in K3 and
FULL in the TF_ratio grades, with judges' agreement [sealed], as the draft says. The Schwartz & Martin 2004 quotation matches
F4 §3.1 (ABSTRACT, 9th-grade statistics). The in-world form matches `world.py` (SPAN0 .3, NOTICE_K 8, NOTICE_0 2,
separate = 2 x SPAN_CASE, gate sigmoid(4.4) at d = 0, about .99).

**Null: stated (S1)**, observable, directional, on existing targets, with the sign-only reading stages. This
signature passes.

**Conditions: written**, and they correct the record (adults and one session become Grade 8, 1 to 21 days, unaided
tests only), with what is outside them. This passes.

**Rival `tap`, the blocker: not yet met.**
1. **S3 is the only signature against TAP, and its surface arm falls outside the form's own conditions.** The
   "surface or verbatim recognition of case features" test is item memory. The draft sets Morris et al. 1977 aside on
   exactly that ground, and its conditions limit the form to far-transfer *use of a principle*. So span can answer a
   crossover on S3 with "that test is not a far item of the component", and the signature does not sink it. To
   separate span from TAP, both tests have to be far-transfer uses of the same component at matched distance that
   differ only in the processing they ask for (for example, a far task solved by relational mapping against one solved
   by the surface-feature procedure the B arm practised), and the in-world mapping of each test has to be stated.
   Untestable now is acceptable at C1. A signature the form can step outside of is not.
2. **S2 is headed "Against TAP and PFL" but states no TAP prediction.** Only span and PFL are given predictions, and
   the claim at the end of S3, "S2 is the testable vs-TAP signature meanwhile", is not supported by the text: S2
   separates span from PFL. Either write what TAP predicts on the resourced-versus-unaided contrast and show it
   differs from span's prediction, or retitle S2 as against PFL and drop that claim.

**Minor (fix in the same pass):** S2's observable is a difference and span's prediction is stated as a ratio. Use one
unit. "A resource adds the same small span ... to both arms" is not exact: `case_lesson` adds SPAN_CASE (1 - s), less
to the invent arm, so the form predicts the resourced gap is *smaller* than the unaided gap. That is the same
direction, stated more strongly. The proposed `pfl` rival is a sound addition. Its signature (S2) is observable,
directional and separating, and its sink condition is written.

**Verdict: REVISE.** The null, the conditions and the PFL signature meet C1. The record's blocker, a signature against
TAP, does not: S3's surface test lies outside the form's conditions, and S2 gives no TAP prediction.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record and
`world.py` (`case_lesson`, the notice gate, SPAN_CASE .05, SPAN_CMP = SPAN_INV .25, NOTICE_K 8, NOTICE_0 2). No model
output was opened. S1, S4, the conditions and the notes stand as drafted and checked.

**1. S3 replaced: a crossover between two far-transfer uses of the same component (against TAP).**
- **Design.** Two study arms on the same cases with the same knowledge gain: A, relational comparison of the cases
  (`compare`); B, practice of the surface-feature procedure the cases share (`tell` or `separate`, the procedure
  without the structure). Two far tests of the *same component at the same distance* (same novelty of cover story,
  matched by judges blind to arm), which differ only in the processing that solves them: T-rel, a far problem solved
  only by mapping the relational structure; T-proc, a far problem solved by running the practised surface procedure in
  a new cover story. Both are far-transfer *uses* of the component, inside the form's conditions; neither is
  recognition of case features (the old S3's surface arm, which was item memory and is dropped).
- **In-world mapping.** Both tests are far items of component k at one distance d (`test_score` with the same `dist`).
  The world has no processing attribute, so both read the same gate sigmoid(NOTICE_K (s - d) + NOTICE_0) on the same
  span s. **The form predicts no crossover:** A's span exceeds B's (SPAN_CMP .25 against SPAN_CASE .05 or 2 SPAN_CASE,
  each times (1 - s)), and the gate is increasing in s, so A >= B on both tests, with the same sign.
- **TAP predicts a crossover:** A > B on T-rel and B > A on T-proc.
- **What sinks the form in favour of TAP:** both simple effects reliable and opposite in sign (each |d| >= .2) at
  matched distance. A > B on T-rel with A = B on T-proc does not sink the form (both tests read the same gate, so the form
  allows a smaller gap on T-proc only through a different base success chance of the two test items). B > A reliably on T-proc *without* A > B on T-rel contradicts the form's A >= B but is not the
crossover TAP predicts: it sinks the form in favour of an unnamed route, recorded as such, not credited to TAP.
- **Data route: none now.** No source read in this programme crosses study processing with a processing-matched far
  test of one component (Morris et al. 1977 is item memory; Pan & Rickard 2018 is retrieval practice). It is a
  written, untestable-now signature, which C1 allows; finding a source with this design is a C4 step.

**2. S2 retitled "Against PFL".** TAP makes no stated prediction about a learning resource embedded in the test, so S2
is a signature against PFL only, and the sentence "S2 is the testable vs-TAP signature meanwhile" is withdrawn.

**3. S2 in one unit, with the form's prediction derived (the minor note).** The statistic is the invent-minus-tell
difference in far-item accuracy, unaided and resourced. With a resource (`case_lesson(..., "tell")` for both arms before
the test) each span moves to s + .05 (1 - s), so the span gap between arms becomes .95 of the unaided gap. In accuracy
the resourced gap is .95 x g'(s_resourced)/g'(s_unaided) of the unaided gap, to first order, where g' is the gate's slope;
computed exactly over starting spans .3-.8 and test distances .3-1.2 (tell against invent arms, both given the tell
resource), the ratio of the gate's resourced to unaided gap lies in .766-1.19. Far accuracy is the gate times the base
success chance q of the component, and the resource also gives both arms the same theta gain (case_lesson: "the same
knowledge gain"), so the accuracy ratio is (q_resourced / q_unaided) x the gate ratio, with q_resourced / q_unaided >= 1
(the cross-family check of 20 Nov raised this). **So the form predicts an unaided difference that is not zero, and a
resourced difference of the same sign and of the same order (at least .766 of the unaided gap, scaled up by the common
theta gain, for starting spans .3-.8 and distances .3-1.2; the TG harness tests at dist 0.9, inside that range).** The decisive contrast with PFL is the unaided arm: the form cannot produce an unaided gap of about 0
alongside the S1 gap, because in the world the unaided gap is S1's TG gap (invent against tell, the TG_ratio harness; S1's TF
arm is compare against separate).

**4. PFL's sink restated on the form's own predicted gap (second cross-family round).** The drafted sink excluded
"d about .3", Schwartz et al. 2011's size, which the form does not by itself require. The excluded value is now the
form's own prediction: before any run, the unaided invent-minus-tell far-accuracy gap is computed from the in-world form
at the test's distance, arms' spans and base success (the TG harness unaided, registered with its seeds). **Sinks the
form in favour of PFL:** the observed unaided gap has an interval that includes 0 and excludes that predicted gap,
while the resourced gap is positive. **Sinks PFL:** a reliable positive unaided gap (PFL predicts none). PFL predicts an unaided difference of about 0 and a positive resourced difference.

**Verdict after revision: C1-READY.** Against TAP: S3 as rewritten (untestable now). Against PFL: S2. Against the null:
S1.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0; prompt
`c1_crosscheck.py`), given the record, the draft, the 6 Nov check and this revision. Eight rounds, about $0.20:
1. REVISE: the gate-only .77-1.19 ratio ignored that the resource also raises theta (base success). Qualified (item 3).
2. (empty reply at the token cap; re-run with a larger cap.)
3. REVISE: the PFL sink excluded d .3, a size the form does not require. Restated on the form's own predicted gap
   (item 4).
4. REVISE: a leftover sentence still kept the old PFL sink. Deleted.
5. REVISE: S3 had two sink rules; B > A on T-proc alone is not TAP's crossover. Now credited to an unnamed route.
6. REVISE: the bound is .766, not .77, and S2's gap is S1's TG arm (invent against tell), not S1 as a whole. Corrected.
7. REVISE: "the gate is flatter" cannot hold when both tests read the same gate; the .766 bound is conditional on its
   range. Both corrected.
8. **PASS**: every gap of the 6 Nov check answered; new problems none.
