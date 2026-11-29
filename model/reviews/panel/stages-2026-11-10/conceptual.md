# Stages panel: conceptual lens

*2026-11-10. One of seven independent reviews (question: do real learners change in stages, and what should the
programme do about it, given a smooth simulator?). Written by Claude (claude-opus-5-5, the orchestrating session), in a
pass of its own, before any other lens file was read. Read: out/phase-selfcheck/RESULT.json and the README section
"Phase self-check"; phase_selfcheck.py's docstring; out/audit/cusp-literature-2026-11-10.md; data/ATLAS.md C29;
reviews/2026-11-10-p10-source-search.yaml. Not opened: out/ledger/model-map.json, out/discrimination.json,
[PREREGISTRATION.md](../../../PREREGISTRATION.md), traces/. Lens: what the literature says links or separates the phenomena in real
learners.*

## Reading

The literature does not support stages or no stages. It supports **"it depends on grain"**. Discontinuity is
best documented at the grain of one learner on one item or one strategy: retrieval replacing computation (Rickard
2004; Tenison & Anderson 2016), a shortcut found abruptly (Siegler & Stern 1998, grade 2), and items in Math Garden
"mastered suddenly, from one attempt to the next" (Hofman et al. 2018). It is also documented on bounded rule tasks
in children aged 6-10: conservation, the balance scale and geometric analogies (van der Maas & Molenaar 1996; Jansen
& van der Maas 2001; Hosenfeld et al. 1997). At the grain of a school-maths concept or a proficiency level, every
on-age longitudinal test reports change that is gradual and passes through populated intermediate states
(Kainulainen et al. 2017; McMullen et al. 2015; Schneider & Hardy 2013; Van Hoof et al. 2015). The simulator's
self-check followed curriculum components (theta/L per component, 12 per learner). That is the grain at which the
literature itself finds smooth change. So the SMOOTH verdict is **not a contradiction of the literature**. It is
silent on the grain where the literature does find steps.

## (a) Which candidates plausibly involve stage dynamics at 8-11 in school maths

| Candidate | Plausible? | Grain at which it might be stagewise | Basis (cusp-literature review section) |
|---|---|---|---|
| 1. Conception building, misconception replacement | **Low** for replacement; **moderate** for a narrow representational switch | one problem type after targeted feedback (number line, equivalence) | §1: latent-transition studies at 8-11 all find intermediate profiles; Opfer & Siegler 2007's abrupt log-to-linear shift has a continuous rival (Barth & Paladino 2011); Alibali 1999: "gradual change was most common", abrupt change commoner after procedural instruction |
| 2. Growth and forgetting | **Moderate** for acquisition of a narrow item or fact; **low** for forgetting | learner x item | §2: Suppes & Ginsberg 1963 (first graders, approximate pre-criterion stationarity); Hofman et al. 2018 (both sudden and slow items, and relapses); Nelson 1978 (savings for items not recalled: forgetting is graded underneath) |
| 3. Motivation forming | **Low** (evidence weak, none within-person at this age) | none shown | §3: only cross-sectional cusp fits (Stamovlasis & Gonida 2018; Alkhadim 2023), which cannot show a jump (Alexander et al. 1992) |
| 4. Whole-task and chunking development | **High** at item x strategy grain; **low** at the population strategy mix | learner x fact or problem, strategy shift | §4: adult item-level steps strong; children: Siegler & Stern 1998 abrupt and implicit, Lemaire & Siegler 1995 a gradual mix in which old strategies persist |
| 5. Proficiency or expertise level | **Low** for school-maths proficiency; **moderate** for rule-governed tasks | bounded reasoning task | §5: conservation and analogy flags at 6-10; rational number gradual at 8-12; Koedinger et al. 2023 regular gains in tutors |

Two conceptual points the grades leave implicit:
1. **A stepwise item does not make a stepwise concept.** If each item or fact switches at its own time, a KC or
   component that pools them rises smoothly. This is Estes (1956), Haider & Frensch (2002) and Heathcote et al.
   (2000) applied to items within one learner, not to learners within a group. The two readings that matter, "the
   learner changes in stages" and "the learner's items change in stages", predict different things at KC grain.
2. **The transitional state is populated, not empty.** The on-age evidence that comes closest to a dynamic flag
   is Alibali & Goldin-Meadow 1993 (discordant gesture and speech before the change) and Hosenfeld 1997 (rising
   inconsistency). It describes a *mixed* state, two procedures active at once, rather than an inaccessible middle.
   That fits overlapping waves (Siegler) better than a cusp with a forbidden region. A stage rival built as a
   two-state switch with no mixed state would contradict the best on-age dynamic evidence it could cite.

## (b) Can the XES3G5M test be informative at its density?

Conceptually it can be informative about **candidate 2 at KC grain**, and about little else.
- XES3G5M has no response times (C29), so it cannot see candidate 4's signature, an RT step at stable accuracy.
  Candidate 4 is where the literature is strongest. The test therefore runs where the prior for a step is moderate,
  and it cannot see the place where the prior is highest.
- It has no learner-level misconception tags (C29), so candidate 1 is out of reach.
- KC grain sits between item and concept. A KC series mixes different questions. If items step at different times,
  the KC series looks gradual (point 1 above). A **gradual** verdict at KC grain therefore does not refute item-level
  steps. A **step** verdict at KC grain would be the stronger and more surprising finding, since it would mean the
  whole KC moved at once. The registration should say this asymmetry before the run.
- What would make it mislead, conceptually: reading a KC-grain gradual result as "learners are smooth" (wrong
  grain), and reading a step as a conceptual change. A step in correctness on one KC is equally consistent with a
  strategy or procedure being adopted (candidate 4) or with an instruction event (the lesson split the self-check
  already models as an input step). The literature shows instruction type changes abruptness (Alibali 1999).

**GO-WITH-CHANGES**, as a test of candidate 2 at KC grain only:
1. State the asymmetry in the pre-registration: GRADUAL at KC grain is not evidence against item-level steps.
2. Where a question recurs within a learner's KC series, run the same test per learner x question as well; report how
   many such series exist (positivity) before reading either.
3. Tag each detected change point by whether it falls next to a new-KC introduction or the learner's first exposure to
   a harder question type. Steps that sit on such boundaries are input steps, not transitions.
4. Report the share of learner x KC series classified as step, with its floor-calibrated interval, rather than a
   yes/no. The literature's own per-child tests find steps in a minority (Ganger & Brent 2004: 5 of 38; van der Maas &
   Molenaar 1996: 24 of 101 children were transitional with a jump). A heterogeneous population is the expected
   answer, and the target is the share.

## (c) Should the programme build a stage-model rival now?

**Not a whole-model stage rival.** The literature gives no on-age, school-maths support for stagewise proficiency,
conception or motivation at the component grain the model uses. A rival that made components stepwise would be
built against the weight of the on-age evidence.

**A narrow rival, yes, at the grain the evidence supports**: an item- or strategy-level switch (compute to retrieve,
or old procedure to new) that sits under smooth component growth. Its minimal form is Rickard's component power laws:
each item has two strategies, each with its own smooth speed and accuracy curve, and a per-item switch time. Component
accuracy stays smooth on average; item-level series step. It needs a transitional mixed phase (both strategies
active, raised inconsistency) to match Alibali & Goldin-Meadow and Hosenfeld.

Discriminating designs, in the order the literature backs them:
- Item-level RT steps at stable accuracy (Rickard 2004). Needs RT: `quop-l2` (G2, 8 waves, the same 46 items), or
  Math Garden on request. Not XES3G5M.
- P10_spurt and P10_var_ratio, which are held out, but whose only empirical sources are conservation and analogy
  tasks (P10 source search), not school maths. Their harness aligns on latent chunk formation, and the sources align
  on a transition detected in the same series. They can discriminate a stage rival only after that mismatch is
  declared, and on task content that is itself the rule-governed kind.
- Within-session hysteresis (Jansen & van der Maas 2001's item-order design) for a rule-like maths task, such as
  decimal comparison with a length cue. This is a laboratory study, not a corpus study.

## Findings to check

1. The self-check's followed grain (curriculum components) is the grain at which on-age longitudinal studies report
   gradual change. Check: list the grain of each study graded "against" in the cusp review's §1 and §5.
2. Candidate 4 is the only one graded strong, and XES3G5M cannot test it (no RT). Check: C29 row 3.
3. Item-level steps at different times produce a smooth KC curve. Check: synthetic, with KC series pooled from
   stepwise items (the computational or data lens floor can include this class).
4. The best on-age dynamic evidence describes a mixed transitional state, not an empty middle. Check: Alibali &
   Goldin-Meadow 1993 and Hosenfeld 1997 full text (the latter is read in the P10 review: inconsistency peaks before the
   jump).
5. Abruptness depends on instruction type (Alibali 1999). Check: the full text, for effect size and ages (grades are
   REC in the review).

## Where I may be wrong

- Most "against" studies used 3 waves a year apart, which cannot see a jump between waves. Their "gradual" may be the
  sparse-session artefact van der Maas & Molenaar warn about, running in the other direction: sparse sessions make
  steps at different times look like a slow mixture. If so, the on-age evidence against stages is weaker than the
  grades say.
- I rely on abstracts for most of §1 and §4 (read levels ABS and SNIP), and Alibali's ages are REC.
- The balance-scale and conservation tasks may be closer to school proportional reasoning and number sense than I
  allow. Hofman et al. 2015 found fewer distinct rules in adaptive online data, which suggests the opposite.
