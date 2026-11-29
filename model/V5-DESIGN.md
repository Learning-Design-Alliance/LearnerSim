> **Built (10 Nov 2026 note).** Every part of this design was built ([README-HISTORY.md](README-HISTORY.md) change log); it stays here as
> the design record that `world.py`'s docstring cites by part. The current model is described from [OVERVIEW.md](OVERVIEW.md).

# Version 5 design (draft, not yet built or registered)

*2026-10-30. Built from the maintainer's proposals and six reviews in
`a literature note/`: I1 (this programme on agency), I2 (goals, identity, agency,
deliberate wrong answering), I3 (attachment and transitions), J1 (multi-agent models), J2 (peers,
teachers, help, feedback, parents, wasted practice), J3 (task difficulty and the zone of proximal
development). A pattern becomes binding only when copied into [PREREGISTRATION.md](PREREGISTRATION.md) before the version
that adds it runs.*

## The parts

| Part | Mechanism | Main evidence | Our data that can check it |
|---|---|---|---|
| **A. Response times** | Each attempt takes time from its route (worked out or recalled), load, effort and rushing | Needed by B, C, D, E | XES3G5M, ASSISTments, EdNet times |
| **B. Transitions as a second route** | A chunk or schema is a second way to answer the same items. Discovery is a hazard raised by readiness, evidence the relation holds, comparing cases, impasses. A covert stage (time changes before accuracy), a mixture stage (logistic takeover), consolidation; the old route is kept weak. Retrieval chunks form per item, schema chunks per relation | Donner & Hardy 2015; Rickard 1997; Siegler & Stern 1998 (I3) | Dense step logs with times |
| **C. Attachment and misconceptions** | A lesson attaches only to active anchors; encoding rises with anchor strength; a dominant conflicting anchor creates a misconception component (right where frameworks agree, wrong where they conflict); gain saturates; retention is U-shaped in congruence; anchored knowledge forgets more slowly; correction suppresses, not deletes | Bransford & Johnson 1972; Brod 2018; Vosniadou & Brewer 1992; Simonsmeier 2022 (I3) | Eedi misconception-tagged answers |
| **D. Task profile** | A task's load at the learner's grain = intrinsic elements + extraneous elements (presentation, needless fidelity) + tool load (a tool that does not fit or breaks becomes a task) − elements supplied by supports (weighted by their quality and error rate) − elements offloaded to tools or people; plus access demands (motor, perceptual, time) that are not the skill claimed; plus misconception attraction and response format. Load acts through a soft hinge against capacity, its slope estimated, not assumed | J3 §1–6; this programme: misconception traps +0.22 logits/SD, interactivity +0.08, tags explain 8% of reliable difficulty | Item features we can code |
| **E. Zone of proximal development** | Two performances: unsupported and supported. A task is in the zone when the learner fails alone and succeeds with support while partly knowing the missing elements. Learning per supported attempt scales with the share of the processing the learner did: about 1 for hints the learner must act on and faded examples, about 0 for answer-giving help and gaming, with a dependence cost. Supported attempts logged as unsupported inflate the estimate | Bastani et al. 2025; Webb 1993; Feng et al. 2009; Barbieri 2023; Belland 2017 (J3) | DataShop (13.5–85.7% of passes were hint-assisted), ASSISTments hints |
| **F. Goals behind behaviours** | Per domain: mastery-approach, performance-approach, performance-avoidance, work avoidance, concern with appearing competent; trait plus state; failure raises performance-avoidance; class climate and classmates pull goals. Help avoidance and self-handicapping (performance-avoidance), cheating and incomplete work (work avoidance), gaming (low value, frustration, low prior knowledge; not performance goals), careless errors (confident concentration on mastered skills), rapid guessing | Van Yperen 2014; Baker 2004, 2008; Schwinger 2014 (I2) | ASSISTments gaming; times |
| **G. Deliberate wrong answering** | Answer harvesting, sandbagging (stakes), protest (low belonging). Detected by misfit, fast wrong answers, errors on what was shown known | Alexandron 2017; Northcutt 2016 (I2 §7) | Person-fit on any corpus |
| **H. Other agents** | Peers, teachers, parents and AI tutors as agents who give help and feedback with a kind (elaborated, answer-only, bottom-out, wrong, misconception-confirming) and a quality. Help-seeking: those who need help ask least; learners ask higher achievers within their circle. Peer discussion repairs best when about half are right; without feedback pairs regress as often as they improve; a plausible peer error is adopted more by learners who know little; a wrong central source raises group error. Teachers' knowledge of misconceptions drives gains. Intrusive parental help lowers achievement and supportive help raises it. Struggle before instruction helps on average but reverses in early grades; fully unguided discovery hurts | J1; J2; Sadler 2013; Smith 2009; Wisniewski 2020; Kluger & DeNisi 1996 | Almost none causal: this programme has not shown any peer or teacher action changing later knowledge |
| **I. Practice quality** | Practice on mastered skills, on tasks far too easy or too hard, or repetition without a goal and feedback builds little and uses the time budget | Cen, Koedinger & Junker 2007; deliberate-practice meta-analyses (J2) | Over-practice in tutor logs |
| **J. Belonging, identity and agency** | Belonging per domain, identity from belonging and recognition, the weight on the community's goals rising with identity, rejection when belonging is low; a learner's engagement changes the teacher's support with a lag; a class norm flips when a committed minority passes about 25% | Walton & Cohen; Hazari 2010; Reeve 2013; Centola 2018; Bursztyn & Jensen 2015 (I2). No study measures the whole chain in the same learners | None in our corpora |

H and J need learners who interact within a class (a network, a teacher agent, class norms); the
simulator has none. J1's lessons apply: copying-only classes can lock onto a shared error, results can
flip with parameters (so sweep them), and network models fitted to panel data separate choosing peers
from being influenced by them.

## Candidate patterns

| # | Pattern | Target | Source | Needs |
|---|---|---|---|---|
| T1 | Individual transitions dip, then pass the old curve; the average stays smooth | ≈78% dip; >80% pass within 50 attempts; R² > .99 | Donner & Hardy 2015 | B |
| T2 | Moving an item to recall takes about 60 exposures; route-split speed curves fit better | ≈60 | Rickard 1997; Delaney 1998 | A, B |
| C2 | An anchor's benefit grows with delay | d ≈ .21 → ≈ .38 | Luiten 1979 | C |
| C3 | Memory is U-shaped in expectedness | congruent > unrelated < strongly incongruent | Greve 2019; Brod 2018 | C |
| C4 | Misconceptions become more systematic as ability rises | 30% → 61% of errors | this programme (Eedi) | C |
| D1 | Load costs are small at item level and grow with fatigue | interactivity +0.08 logits/SD; tags explain about 8% of reliable difficulty | this programme | D |
| Z1 | Answer-giving help raises assisted and lowers unassisted performance; hint-only help raises assisted and leaves unassisted unchanged | +0.137 and −0.054; +0.361 and −0.004 (0–1 grade scale) | Bastani et al. 2025 | E, H |
| Z2 | Group or helped scores overstate individual competence | 0.95 against 0.63 | Webb 1993 | E |
| Z3 | Assistance counts carry information about unaided state | r .73 → .84 | Feng et al. 2009 | E |
| G2 | Gaming is rare and harmful | ≈3% of time; ≈24% ever; partial r ≈ −.34 | Baker 2004 | F |
| G3 | Gaming follows disliking the subject, not performance goals | r ≈ 0 against ≈ −.21 to −.26 | Baker 2008 | F |
| H1 | Those who need help ask least | 0.11 against 0.27 requests per error | J2 | F, H |
| H2 | Peer discussion gains peak when about half are right | largest in the 35–70% band; right-to-wrong ≈ 6% | J2 (Crouch & Mazur; Smith 2009) | H |
| H3 | About a third of feedback interventions lower performance | ≈ 1/3 | Kluger & DeNisi 1996 | H |
| S1 | Few learners lean on answer harvesting | ≈3% of credentialed learners | Alexandron 2017 | G |
| N1 | A committed minority flips a class norm at a threshold | ≈6% below 25%; 72–100% at 25% or more | Centola 2018 | J |
