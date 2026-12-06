# Panel note: philosophical lens on the FLOOR_FRAC / AUTOMATED / G_PRACTICE clash

*2026-10-31. One of five independent reviews. Read: V6-DESIGN.md; world.py (docstring, `known`, `fires`,
`answer_kind`, `decay_to`, `attempt`); patterns.py (`lb_year`, `kp_end`); out/HISTORY.md, out/MANIFOLD.md;
a working note not in this repository; literature notes H2, K1, K3, F4. Ontology: what kinds of thing the model says exist.
Epistemology: what kind of knowing each measure reads.*

## The clash, read ontologically

KP-b needs *more* right answers at year end (strong .32 → .55–.75, weak .26 → .40–.60). The other five
need performance to be *less* a function of the practised scalar: LB [sealed] → ≥ 2, G1_map [sealed] → ≤ [sealed],
G4_skip −[sealed] → ≥ −[sealed], D1 [sealed] → ≤ [sealed], P5 [sealed] → ≥ [sealed]. One quantity cannot be both decisively acquired
and loosely expressed. The code shows why. `answer_kind` (world.py:1436) scores the Bao–Redish "expert"
answer as `respond(logistic(ability(theta)), known(theta/L))` unless the fragment fires, and `fires`
(world.py:1020) also reads theta/L. So *which model the learner uses* (KP-b) and *can they produce the
answer a year later* (LB) are the same variable at two times, joined by FLOOR_FRAC. Recognition shares
that floor (`floor_f = FLOOR_FRAC * fam_peak`, world.py:965). AUTOMATED does four jobs: the v7d known
state, element load (D1, P5), careless slips, and who explains.

**Method: an identity test (Leibniz's law).** Where one constant plays several roles, give each role its
own copy and add the copies to a history round: FLOOR_FRAC → FLOOR_THETA, FLOOR_FAM; AUTOMATED →
KNOWN_MID, AUTO_LOAD, AUTO_SLIP; G_PRACTICE → a theta gain and a cue (`sc`) gain. If the copies want
different values, the model has merged distinct entities, and the KP-b vs LB/G1/G4 cosines (−0.92 to
−0.97) should move toward 0. If they stay, the clash is a real trade-off. No new mechanism needed.

## Commitments, alternatives, tests

**1. Choosing a model = knowing how much.** Alternative: an expert concept is a coordination class,
read-out strategies whose reliability across contexts is what grows (diSessa & Sherin 1998, *IJSE* 20(10);
K1 §1). A Bao–Redish model state says which model a learner activates, not how well (Bao & Redish 2006,
*PRST-PER* 2, 010103), and practice volume does not deliver it: over 1,000 textbook problems left FCI
misconceptions in place (Kim & Pak 2002, *Am J Phys* 70, 759). *Change:* `fires` compares the fragment
with the cue (`mis` vs `sc`, perhaps plus a storage term from 2), not with `frac * sc`; theta decides only
whether a chosen expert model is executed. *Resolves:* KP-b vs G1/G4 (teacher-driven cue, not goal-driven
practice, raises KP-b, so G_PRACTICE can fall) and KP-b vs LB (model choice need not decay with recall).
*Tell:* register a within-class correlation of trap-item model state with procedural score: modest in
data (Kim & Pak), near 1 in the current model.

**2. One stock that forgets.** Alternative: Bjork's new theory of disuse, storage strength (not lost) and
retrieval strength (decays, gains most when low) (Bjork & Bjork 1992; Soderstrom & Bjork 2015, H2 §6.2,
which already set this form). Kinds of knowing persist differently: concepts and schema-level facts
barely decay while names and recall fall (Conway, Cohen & Stanhope 1991, H2 §2.3; Semb & Ellis 1994, H2
§2.4); conceptual gains last 6–18 months (Deslauriers & Wieman 2011, *PRST-PER* 7, 010101). *Change:*
FLOOR_FRAC goes; storage S accumulates, retrieval A decays toward 0. Recall and the known state read A;
recognition and relearning savings read S; model choice reads the cue plus S. *Resolves:* LB (recall
collapses, recognition holds) without lowering the year-end level KP-b needs. *Tell:* a year on, cr
recall falls while trap-item model state and relearning speed hold.

**3. "Automated" as a state of the component.** Alternative: automaticity is not unitary; its features
(fast, effortless, unintended, unaware) dissociate and are graded and condition-relative (Moors & De
Houwer 2006, *Psych Bull* 132(2)); automatisation is retrieval of stored instances bound to practised
items (Logan 1988, *Psych Rev* 95(4)). The v7d known state is a third thing: being in a position to know
(reliable, not fast). *Change:* a learner × component × item-family instance count drives speed and load
relief; the known state reads A (2); slips read speed. *Resolves:* D1 and P5 vs KP-b (load relief becomes
family-specific, adding person × task variance in rich tasks; KP-b stops depending on crossing
AUTOMATED). *Tell:* speed on practised items should not carry to a new item family of the same component;
the model now predicts full carry.

**4. Achievement as a property read off theta.** Alternative: a performance is a manifestation that needs
the task and setting as partners; knowing is learner × task × setting (Greeno 1998, *Am Psych* 53(1); F4
§1.4); abilities are multi-track dispositions (Ryle 1949). Measured counterpart: person × task dominates
performance assessments (Shavelson, Baxter & Gao 1993, *JEM* 30(3)). *Change:* a learner × task-type
attunement, built by experience with that kind of task rather than component practice, enters rich tasks
and the end test. *Resolves:* P5; G1 and G4, as goal-driven practice explains less end-test variance.
*Tell:* if goal correlations fall only by noise that also breaks LA_r or P5_item_repeat, reject this.

**5. Learning as acquisition only** (Sfard 1998, *Ed Researcher* 27(2)). KP-b splits by whether the
*teacher* knows the misconception: a fact about classroom participation, not practice volume. Conceptual
and procedural knowledge are distinct and iterative (Rittle-Johnson, Siegler & Alibali 2001, *J Ed Psych*
93(2)). A participation channel (cue raising, refutation, discussion) for model choice beside the
practice channel for fluency lets G_PRACTICE serve G1/G4 while KP-b moves through SC_REF. *Tell:* KP-b's
Jacobian column for G_PRACTICE falls near 0.

**6. The level as a within-person cause.** Theta is licensed by between-person covariation; that does not
make it one quantity inside each learner (Borsboom, Mellenbergh & van Heerden 2003, *Psych Rev* 110(2);
Molenaar 2004, *Measurement* 2(4)). The failing targets are of mixed kinds (format contrast, model-state
distribution, correlations, variance components); one within-person scalar is the strongest commitment
across them, and 1–4 are ways to weaken it.

## What the measurements can and cannot tell

- **KP-b reads the wrong channel.** Bao–Redish items are multiple choice, classified by the model each
  option expresses; an answer chosen by recognising the expert option counts as expert. `answer_kind`
  has no recognition route for a right answer (familiarity enters `attempt` and `test_score`, not `answer_kind`), so KP-b is scored
  through recall alone, the channel LB says must be weak. Adding the `fam` route on MC trap items is a
  measurement correction, not a mechanism, and should be tested first.
- **LB borrows its band across kinds of recall.** Conway et al. tested verbal recall of psychology terms,
  low (≈ 32%) at every interval, so part of the 2× is a format gap that exists without forgetting. A cr
  maths item is executing a procedure. Check the 2× at year end with no extra year: if needed already at
  T, it is a format property (2's A vs S), not a FLOOR_FRAC matter.
- **Framing.** Only the misconception has a school/everyday index (`sc`, v7c), the resources-and-framing
  view (Hammer, Elby, Scherr & Redish 2005); theta, `fam` and span have none. If KP-b's five items mix
  framings, model state partly measures framing.
- **Cannot tell:** history matching shows the constants cannot satisfy both sides, not which entity is
  missing. Only the identity test and the tells above can.

**Order:** KP-b recognition route → identity test → 1 → 2 → 3, 4.
