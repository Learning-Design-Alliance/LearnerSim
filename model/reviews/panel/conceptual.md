# Panel review: conceptual lens on the KP-b clash

Question: in real learners, what links or separates KP-b (Bao–Redish class states) from LB, G1, G4, D1 and P5,
which in the model sit on one learning-rate/automaticity axis (FLOOR_FRAC, AUTOMATED, G_PRACTICE)?
Sources read this session are marked *(read: abstract/summary)*. Items marked *unverified* are from memory.

## 0. Why the model ties them (checked in code)

- A trap answer is expert when the item is answered right and the fragment does not fire (`answer_kind`,
  world.py:1436). "Right" uses the same `theta` and `known(theta/L)` that is pinned at AUTOMATED as the
  constructed-response test does (`test_score`, world.py:1803–1807). The schema cue (`sc`) only scales the
  share of limit against the fragment. Conceptual state, recall, fluency and practice-driven achievement all
  read one quantity, `theta/L`, and `decay_to` floors that quantity at FLOOR_FRAC × peak.
- KP-b is read at day 360 on components taught at day 225, so it partly measures retention. LB is read after a
  further 365 days. Bao & Redish read their post-test at the end of a semester in which force and motion were
  used throughout.
- **D1 does not oppose KP-b.** MANIFOLD gives cos(KPb, LB) = −.97 and cos(D1, LB) = −.89, so the angle between
  KPb and D1 is at most 14° + 27° = 41° (cos ≥ .75). The same holds for KPa_diff. The real split is
  {KP-b, KP-a, D1}, which need strong and coherent knowledge, against {LB, G1, G4, P5}, which need forgettable
  or uneven knowledge, or need behaviour to have little leverage on knowledge.

## 1. KP-b vs LB: different representations, different time scales

- **Conceptual-inventory gains barely decay.**
  - Deslauriers & Wieman 2011, PRST-PER 7, 010101: on the QMCS, scores showed "only a few percent decrease"
    6 and 18 months after the course, whatever the teaching method. The authors contrast this with factual
    knowledge, which is often forgotten soon after exams. https://www.sei.ubc.ca/bitstream/seima/2146/1/Deslauriers-Wieman_QuantumRetention_PRST-PER_2011.pdf *(read: summary)*
  - Francis, Adams & Noonan 1998, Phys. Teach. 36, 488: FCI gains from tutorial classes "persisted as many as
    four years". https://www.compadre.org/portal/items/detail.cfm?ID=9833 *(read: abstract)*
  - Wilcox, Pollock & Bolton 2020, PRPER 16, 010140: FMCE was given at the end of one course and the start of
    the next, 1 to 15 months apart. The shift was small, but on any item "roughly a fifth" of students switched
    answers in one direction or the other. Individual answers are unstable while the class state is stable.
    https://arxiv.org/abs/2002.07869 *(read: abstract)*
- **Specifics fade, schemas do not.**
  - Conway, Cohen & Stanhope 1991 (H2 §2.3, full text): names fade faster than concepts. General facts
    (about 65%) and methods (about 75%) do not vary with the retention interval.
  - Kintsch et al. 1990, JML 29, 133: surface form is lost within days, while the situation model is kept. Reder
    and colleagues model separate retention functions for each level. https://epub.uni-regensburg.de/13636/
    *(secondary for the figures)*
  - Fuzzy-trace theory (Brainerd & Reyna) holds that verbatim traces fade faster than gist. *(unverified)*
- **Construct the model lacks.** Choosing a model (which schema is cued: a coordination class or gist) is held
  apart from retrieval strength of specifics (verbatim, recall).
  - **Prediction:** if the trap answer is driven by the cue plus a low competence threshold, and not by
    `known(theta/L)` at AUTOMATED, then KP-b stops responding to FLOOR_FRAC and G_PRACTICE. LB could then be met
    by recall decay alone.
  - **Falsifiable in the model:** halving FLOOR_FRAC should move KPb_strong by less than .05 while LB_ratio rises.
- **Check the targets.**
  - Conway's 71% vs 32% are means over intervals of 3–125 months. Both measures fell over the first 36 months
    and then stabilised, so a ratio of 2 or more is near the asymptote, not a one-year value. Recognition also
    beats recall at every interval, so part of the ratio is a format effect present from the start, not
    differential forgetting.
  - The population (adult Open University students, cognitive-psychology terms) is far from school maths
    procedures. Bahrick & Hall 1991 (H2 §2.2) is the closer maths source.
  - KP-b should be read straight after a component's teaching and use, as in Bao & Redish, not after 135 days of
    possible disuse.

## 2. KP-b vs G1 / G4: conceptual change is not bought with practice volume, and goals act through volume

- **Practice volume does not buy conceptual change.**
  - Kim & Pak 2002, AJP 70, 759: there was "little correlation between the number of problems solved and
    conceptual understanding". https://www.compadre.org/portal/items/detail.cfm?ID=2752 *(read: abstract)*
  - Hake 1998, AJP 66, 64: across 62 courses (N = 6,542), interactive-engagement courses had a normalised gain
    ⟨g⟩ of .48 ± .14 against .23 ± .04 for traditional ones. Gains depend on teaching method, not on time on task.
    *(unverified this session)*
  - Shtulman & Valcarcel 2012, Cognition 124, 209: educated adults are slower and less accurate where intuition
    and science conflict. The scientific view suppresses the intuitive one rather than replacing it, which makes
    expertise on traps a matter of selection or inhibition, not strength.
    https://www.oxy.edu/news/science-fact-or-fiction *(secondary)*
- **Goal effects are weak because they are mediated.**
  - Van Yperen et al. 2014 found r = .13 / .10 / −.14. Senko et al. 2011 found that mastery goals predict
    interest more than performance (I2 §1.4–1.5).
  - Time on homework is weakly related to achievement at student level, while effort is related positively
    (Trautwein 2007, L&I 17, 372; *the direction of the time effect is unverified*).
  - Fan et al. 2017, Educ. Res. Rev. 20, 35 found a small positive overall relation, with the US at .283 and
    Asian studies at .075. https://scholar.xjtlu.edu.cn/en/publications/homework-and-students-achievement-in-math-and-science-a-30-year-m/
    *(secondary)*
  - Labor-in-vain (Nelson & Leonesio 1988): extra self-paced time on hard items yields little. *(secondary; a
    2024 replication found the opposite)*
- **Constructs the model lacks.**
  1. The return on optional practice should depend on its quality (strategy and item choice), not its quantity.
  2. Compensatory reverse causation: weaker learners spend more time.
  3. Most achievement variance comes from instruction and prior knowledge, which every learner shares.
  - **Prediction:** split the per-attempt gain on instructed work from the gain on self-chosen practice. Let
    goals raise volume but only weakly raise quality. G1 then falls and G4 falls (work skipped by those who had
    already mastered it costs little), and KP-b is unchanged, because KP-b comes from the instruction route of §1.
- **Target note.** G4's source, Schwinger et al. 2014, is self-reported self-handicapping (excuse-making). The
  model's statistic is behavioural non-completion, and homework-completion studies are the closer comparison.

## 3. KP-b vs P5: a coherent class state and large person × task variance coexist

- Shavelson, Baxter & Gao 1993 (JEM 30, 215; hands-on science in grades 5–6) is the source of the large p × t
  share. https://cresst.org/publication/sampling-variability-of-performance-assessments/
- Shavelson, Ruiz-Primo & Wiley 1999, JEM 36, 61: much of that "p × t" is p × t × occasion. Students'
  performance is volatile across occasions as well as across tasks.
  https://nepc.colorado.edu/publication/note-on-sources-sampling-variability-science-performance-assessments
  *(read: abstract; the variance shares were not seen)*
- Bao & Redish's density averages over mixed individuals. Wilcox et al. 2020 (§1) found per-item switching of
  about one fifth. Sherin et al. 2012 (K1 §1.7) show answers assembled at the moment they are asked for.
- **Construct the model lacks.** Per-occasion assembly of a rich response: knowledge-in-pieces activation, or
  strategy variability in the sense of Siegler's overlapping waves. It adds learner × task × occasion variance
  independent of mastery, plus task-specific knowledge (apparatus, procedure) outside the component set.
  - **Prediction:** P5 rises at any mastery level and KP-b is unmoved, because class density averages out
    per-occasion noise. Rich-task scores retested on a second occasion correlate well below 1. The existing
    `RESP_PERSIST` switch covers short items only.

## 4. KP-b vs D1: aligned, and the literature agrees

- Expertise reversal (Kalyuga, Ayres, Chandler & Sweller 2003, Educ. Psychol. 38, 23; *unverified*): the
  effect of element interactivity shrinks as schemas automate, so strong learning should weaken interactivity
  effects.
- D1's band comes from this programme's misconception-targeted diagnostic items. A bank built around
  distractors restricts the range of interactivity, so D1 is partly a property of the item bank. It needs no
  separate mechanism.

## 5. Are the targets from compatible populations and designs?

| Pattern | Population and design | Tension with KP-b |
|---|---|---|
| KP-b | US university intro physics, research-based tutorials, immediate post-test | an elite strong-course arm |
| LB | UK adult distance learners, 3–125 months, recall vs recognition means | asymptote, verbal content |
| G1 | meta-analysis across ages, self-report goals | small r everywhere |
| G4 | self-report self-handicapping | construct mismatch |
| P5 | grades 5–6 hands-on science, one occasion | p × t confounded with occasion |
| D1 | this programme's diagnostic multiple-choice items | bank property |

No study puts a strong conceptual course and long-run recall loss in the same learners. The physics retention
studies (§1) come closest, and they show both: stable conceptual states alongside forgotten specifics.

## 6. Constructs, ranked by how much of the clash they could lift

1. **Two kinds of knowledge with different decay:** model selection (cue or gist) vs retrieval strength of
   specifics (verbatim). This lifts KP-b vs LB (§1).
2. **Conceptual change by instruction route, not practice gain.** This lifts KP-b vs G1 and G4 (§2).
3. **Optional practice whose yield depends on quality and saturates (labor-in-vain).** This lifts G1 and G4 (§2).
4. **Per-occasion response assembly and task-specific knowledge.** This lifts P5 (§3).
5. **Target checks:** LB's interval and format; G4's construct; KP-b's timing (§1, §2).
