# Cusp and stage signatures in learning: literature review (10 Nov 2026)

**Question.** The phase self-check (`out/phase-selfcheck/RESULT.json`, verdict SMOOTH; the pipeline separates the step
classes, 20 of 20, from the smooth ones, A, B, H, R and lesson split) shows the simulator is smooth at the learner
level. This review asks whether real learners are not. It looks for evidence of catastrophe or cusp dynamics in five
learning phenomena. The signatures are sudden jumps, bimodality, inaccessible middle states, hysteresis, divergence,
anomalous variance and critical slowing before a transition.

**Scope and method.** Searches: WebSearch, Europe PMC REST (title, author and DOI queries), the ERIC API, Crossref
(every DOI below was resolved there and matched on author, year, title and pages) and OpenAlex (abstracts and open
copies). Hosts refused from this session: sciencedirect.com, dare.uva.nl, learninganalytics.upenn.edu and core.ac.uk
(a Cloudflare challenge). Papers there were read from the abstract or from earlier reads in this repo. No corpus was
read, and nothing under the programme's private research folder was opened.

**Read levels.** These are given per study.
- FULL: read in full, by this review or by an earlier review in this repo, which is cited.
- ABS: the abstract only (Europe PMC, ERIC, OpenAlex or Crossref).
- SNIP: search-engine snippets only, or secondary descriptions. Treat these as leads, not as findings.
- REC: details from recall that no source here confirmed. They are kept to a minimum and always marked.

Age labels: **[8-11]** on-age; **[child]** other child ages; **[adol]** 12-18; **[adult]**; **[animal]**.
Domain labels: **[maths]**, **[sci]**, **[other]**.

## Summary

| Phenomenon | Grade | Key studies | Best test design | Its main pitfalls |
|---|---|---|---|---|
| 1. Conceptual change and misconception replacement | **Mixed** (weak for misconception replacement proper) | Jansen & van der Maas 2001 (balance scale, ages 6-10: bimodality, inaccessibility, hysteresis, jump); Opfer & Siegler 2007 (grade 2 number line, abrupt after one feedback trial); against: Schneider & Hardy 2013, Kainulainen et al. 2017 (intermediate, inconsistent profiles; gradual), Shtulman & Valcarcel 2012 (old ideas coexist with new ones) | Within-session **hysteresis test**: the same items in increasing and decreasing order of a cue, against a control test with an irrelevant manipulation, randomised; latent-class test of an empty middle; repeated sessions for jump and variance | Latent class analysis always returns classes; continuous networks reproduce the flags (Schapiro & McClelland 2009); a threshold readout of a smooth latent state; transitions aligned on a point chosen from the same series |
| 2. Single-skill learning and forgetting | **Mixed** (strong in animal conditioning; none for hysteresis in relearning) | Gallistel et al. 2004 (individual curves are steps; the group curve is an artefact); Suppes & Ginsberg 1963 (pre-criterion stationarity, first-graders); Hofman et al. 2018 (Math Garden: some items mastered from one attempt to the next, others slowly); against: Underwood & Keppel 1962, Koedinger et al. 2023 (regular gradual rate), Nelson 1978 (savings for items not recalled) | Per learner × skill: **pre-criterion stationarity** plus a state-space or change-point model against a smooth logistic, with a planted step and a smooth-latent threshold-readout class as floors | Averaging over onset times; P(J) labels conditioned on later answers; alignment on first correct; adaptive item selection censors series; BKT parameters not identifiable |
| 3. Motivation and engagement | **Weak** | Hardy & Parfitt 1991 and Hardy et al. 1994 (hysteresis under high cognitive anxiety, N 8 each, adult athletes); Hardy et al. 2007 (letter task, N 32 and 20); Stamovlasis & Gonida 2018 and Alkhadim 2023 (cross-sectional cusp fits, grades 4-8); Janosz et al. 2008 (most engagement trajectories stable) | Within-person **ramp-up vs ramp-down** of task difficulty or effort required, under high vs low anxiety, in maths; dense diary or log data for warning signals, with Dablander-style power checks | Cross-sectional cusp regression cannot show a jump or hysteresis (Alexander et al. 1992); R² against a linear model is not a test; warning signals are sensitive to noise and sampling (Dablander et al. 2023) |
| 4. Chunking and whole-task change | **Strong** in adults at item level; **mixed** in children | Rickard 2004 (step-function speed-up per item); Delaney et al. 1998 (power law holds per strategy, not per task); Tenison & Anderson 2016 (HMM: three discrete phases); Donner & Hardy 2015 (25,280 curves, piecewise); children: Siegler & Stern 1998 (abrupt, unconscious discovery, grade 2); against: Lemaire & Siegler 1995 (grade 2 multiplication: gradual shifts in strategy mix) | **Item-level RT step test** (Rickard 2004) with trial-by-trial strategy probes, per child × arithmetic fact; HMM phase model against a smooth speed-up | The aggregate is smooth whatever the items do (Haider & Frensch 2002); strategy reports change the strategy; change points always find a piece; RT floors |
| 5. Proficiency and expertise level | **Mixed** | van der Maas & Molenaar 1996 (conservation, ages 6.2-10.6, jump in 24 of 31 transitional children); Hosenfeld et al. 1997 (analogies, ages 6-8: bimodality, jumps, variance and slowing near the jump); Sarnecka & Lee 2009 (knower levels, ages 2-4); against: Hofman et al. 2015 (online balance data favour information integration), McMullen et al. 2015 and Kainulainen et al. 2017 (rational number: slow, through intermediate concepts), Ganger & Brent 2004 | **Dense microgenetic panel** (sessions about 3 weeks apart or closer) with all flags pre-registered, **per-child model comparison** (step or logistic against smooth), and a taxometric check (categorical or dimensional) | Sparse sessions cannot tell a jump from a fast smooth rise (van der Maas & Molenaar's own caveat); selection of "transitional" children from the same data; item-difficulty gaps built into tests |

**For the simulator.** The strongest evidence for learner-level discontinuity comes from bounded, rule-governed tasks
in children aged 6-10: the balance scale, conservation and geometric analogies. It also comes from item-level
strategy shifts to retrieval in adults. Misconception replacement in school science and mathematics looks gradual and
passes through mixed states. So do motivation and proficiency as measured in schools. A smooth simulator is
contradicted only where its components are rule-like or retrieval-like at the item level. Section 4 is the most
testable place for a real-corpus check, at the item level, on tutor logs.

## Operational tests and their pitfalls (all phenomena)

**The flags** (van der Maas & Molenaar 1992, Psychological Review 99, 395-417, https://doi.org/10.1037/0033-295X.99.3.395,
FULL here). Catastrophe theory gives eight flags:
- three sudden-jump criteria: a jump, bimodality and an inaccessible region;
- hysteresis and divergence, which need a manipulated control variable;
- three dynamic flags near a transition: anomalous variance, divergence of linear response, and critical slowing down.

Hartelman, van der Maas & Molenaar (1998, *BJDP* 16, 97-122, https://doi.org/10.1111/j.2044-835X.1998.tb00751.x,
ABS) operationalise them for conservation and discuss how to fit canonical models.

**Fitting the cusp itself.** Two estimators exist.
- **Least squares on difference scores** (Guastello). Alexander, Herbert, DeShon & Hanges (1992, *Psych. Bull.* 111,
  366-374, https://doi.org/10.1037/0033-2909.111.2.366, SNIP) argue that this cannot tell data from a true cusp apart
  from data from a linear model. The usual evidence, a larger R² than a pre-post linear model, does not discriminate.
- **Maximum likelihood on the stationary density** (Cobb & Zacks 1985, *JASA* 80, 793-802,
  https://doi.org/10.1080/01621459.1985.10478184; Grasman, van der Maas & Wagenmakers 2009, *J. Stat. Softw.* 32(8),
  https://doi.org/10.18637/jss.v032.i08). This is better, but the density is not invariant to transformations of the
  measurement scale (Wagenmakers et al. 2005, *Physica D* 211, 263-276, https://doi.org/10.1016/j.physd.2005.08.014).
  Bimodality in a skewed or bounded score can come from the scale itself.

Most education-research cusp papers use one of these two estimators on cross-sectional data. Cross-sectional data can
show a bimodal conditional density. They cannot show a jump, hysteresis or slowing within a person.

**Averaging artefacts.**
- Estes (1956, *Psych. Bull.* 53, 134-140, https://doi.org/10.1037/h0045156) showed that group curves need not
  resemble any individual's.
- Siegler (1987, *JEP:G* 116, 250-264, https://doi.org/10.1037/0096-3445.116.3.250, REC on details) showed the same
  over strategies in children's addition: the mean RT fits a model that matches none of the strategies used.
- Heathcote, Brown & Mewhort (2000, *PBR* 7, 185-207, https://doi.org/10.3758/BF03212979, ABS): averaging biased the
  fit toward a power law in 40 data sets (475 subjects), while individuals were exponential.
- Myung, Kim & Pitt (2000, *Mem. Cogn.* 28, 832-840, https://doi.org/10.3758/BF03198418) explain why.
- Gallistel, Fairhurst & Balsam (2004, *PNAS* 101, 13124-13131, https://doi.org/10.1073/pnas.0404965101, ABS): the
  smooth curve is an averaging artefact across six animal paradigms.
- Haider & Frensch (2002, *JEP:LMC* 28, 392-406, https://doi.org/10.1037/0278-7393.28.2.392, REC) show the converse:
  abrupt individual changes still yield a power law in the aggregate.

The rule: test each learner (better, each learner × item) and never read shape off a mean.

**Threshold readouts of a smooth latent state.**
- A smooth latent strength read through a steep response threshold gives step-like accuracy. Gallistel et al. (2004)
  note that if behaviour reflects an underlying strength, "a negligible portion of the function ... is behaviorally
  visible".
- Schapiro & McClelland (2009, *Cognition* 110, 395-411, https://doi.org/10.1016/j.cognition.2008.11.017, SECONDARY
  via K44) reproduce the balance-scale flags with a continuous connectionist model.
- Savings for items not recalled (Nelson 1978, *JEP:HLM* 4, 453-468, https://doi.org/10.1037/0278-7393.4.5.453, title
  only) show that an all-or-none readout can hide a graded memory trace.

The self-check's class R (smooth latent, threshold readout) is this rival. A design passes only if it separates R
from a latent step.

**Regression and selection artefacts in a "moment of learning".**
1. *Labels from the future.* Baker, Goldstein & Heffernan's P(J) (2010, ITS, LNCS 6094, 25-34,
   https://doi.org/10.1007/978-3-642-13388-6_7; 2011, *IJAIED* 21, 5-25, https://doi.org/10.3233/JAI-2011-015; ABS
   and SNIP) is the probability of not knowing before step n and learning at n, given the next two actions. The
   training labels come from BKT and the student's later answers. A "spike" therefore partly restates that two
   correct answers followed. A regression to the mean follows any error run.
2. *Alignment on a transition chosen from the same series.* Aligning on the first correct answer, or on the session
   where a child crosses a cut, manufactures a step at the alignment point. This is Hayes's backward curve (1953,
   *Psych. Rev.* 60, 269-275, https://doi.org/10.1037/h0056308). Van der Maas & Molenaar (1996) choose transitional
   children and transition points from the same series, and they say themselves that the jump test "does not prove
   that this sharp increase is catastrophic" (FULL, `reviews/2026-11-10-p10-source-search.yaml`).
3. *Adaptive selection.* In adaptive systems, series length depends on performance. Hofman et al. (2018) found
   series length negatively correlated with learning slopes, because items stop being shown once they are learned
   (FULL, PMC6480732). Learned-then-dropped items truncate at the jump.
4. *Identifiability.* BKT's guess, slip and learn parameters trade off (Beck & Chang 2007, UM 2007, LNCS 4511, 137-146,
   https://doi.org/10.1007/978-3-540-73078-1_17). Comparable predictive fit of BKT and gradual models (Gong, Beck &
   Heffernan 2010, https://doi.org/10.1007/978-3-642-13388-6_8; Pelánek 2017, *UMUAI* 27, 313-350,
   https://doi.org/10.1007/s11257-017-9193-2) does not decide whether learning is all-or-none.

**The classic all-or-none test.** Suppes & Ginsberg (1963, *Psych. Rev.* 70, 139-161,
https://doi.org/10.1037/h0040894, SNIP of the Stanford corpus copy) gave the test. Before the last error, responses
should be stationary (no trend) and independent (binomial). This is the cleanest operational test of a step at the
learner × item level. It is also open to the alignment artefact above: the last error is itself chosen from the data.

**Warning signals (variance, autocorrelation, slowing).** Dablander, Pichler, Cika & Bacilieri (2023, *Psych.
Methods* 28, 765-790, https://doi.org/10.1037/met0000450, ABS) simulate a bistable system. Whether warning signals
appear "strongly depends on the specifics of the system", and they are "very sensitive to noise". Helmich et al.
(2024, *Nat. Rev. Psychol.* 3, 767-780, https://doi.org/10.1038/s44159-024-00369-y, title only) urge the same
caution. A second pitfall comes from the repo's own Hosenfeld read: inconsistency counts rise mechanically as accuracy
nears 50%. Anomalous variance at a transition needs a control matched on proportion correct.

**Bimodality from mixtures.** Two smooth subgroups give two modes (the self-check's Smooth-H). Bimodality without a
within-person jump is "MIXED at most" (self-check A1.4). Latent class analysis returns classes whether or not the
latent structure is categorical. A taxometric analysis (Stamovlasis et al. 2018) or a comparison of factor and
mixture models is needed before reading classes as states.

## 1. Conceptual change and misconception replacement

**Positions.**
- Carey's theory change: Smith, Carey & Wiser 1985, *Cognition* 21, 177-237,
  https://doi.org/10.1016/0010-0277(85)90025-3; Carey 2009, *The Origin of Concepts*, OUP, ch. 11
  https://doi.org/10.1093/acprof:oso/9780195367638.003.0011. The change is discontinuous in content
  (incommensurable concepts), but no temporal-abruptness claim was found tested.
- Vosniadou's framework theory: Vosniadou & Brewer 1992, *Cogn. Psych.* 24, 535-585,
  https://doi.org/10.1016/0010-0285(92)90018-W; Vosniadou 1994, *Learn. Instr.* 4, 45-69,
  https://doi.org/10.1016/0959-4752(94)90018-3. Coherent naive models change into "synthetic models". Synthetic
  models are populated intermediate states, which is the opposite of an inaccessible middle.
- diSessa's knowledge in pieces: diSessa 1993, *Cogn. Instr.* 10, 105-225,
  https://doi.org/10.1080/07370008.1985.9649008 (Crossref's DOI for this article); diSessa, Gillespie & Esterly 2004,
  *Cogn. Sci.* 28, 843-900, https://doi.org/10.1207/s15516709cog2806_1. Change is gradual reorganisation of many
  elements.
- Brown & Hammer, "Conceptual change in physics", in Vosniadou (Ed.), *International Handbook of Research on
  Conceptual Change* (Routledge, 2008; no DOI found; pages not verified). This dynamic-systems view treats conceptions
  as context-dependent, more or less stable attractors. It invites the cusp vocabulary but reports no flag test.
- Schnotz & Kürschner: the only matching paper found is "A reconsideration of cognitive load theory" (2007, *Educ.
  Psychol. Rev.* 19, 469-508, https://doi.org/10.1007/s10648-007-9053-4). It is on cognitive load, not conceptual
  change. No Schnotz & Kürschner test of stage or cusp signatures was found.

**Studies that tested stage or cusp signatures.**

| Study | Design | Ages, N | Flags tested | Finding |
|---|---|---|---|---|
| Jansen & van der Maas 2001, *Dev. Rev.* 21, 450-494, https://doi.org/10.1006/drev.2001.0530 (FULL, repo review) | Single session: pretest, then a hysteresis or a control test (control: greyness of weights), randomised; confirmatory latent class analysis | **[child/8-11]** Exp. 1: 314, mean 8;0; Exp. 2: 302, ages 5-10 | Bimodality, inaccessibility, hysteresis, sudden jump (within-test item pattern); anomalous variance not studied | Four flags "clearly observed"; among Rule-I users, .132 show the jump pattern; more jumps on the hysteresis test than on the control test. **[sci/proportional reasoning]** |
| Straatemeier, van der Maas & Jansen 2008, *JECP* 100, 276-296, https://doi.org/10.1016/j.jecp.2008.03.004 (ABS) | Paper test (EARTH), latent class analysis of mental models | **[child]** N 328 and 381 (ages not in abstract) | Coherent classes (a categorical state) | Vosniadou & Brewer's naive models **not supported**; knowledge is fragmented and becomes more consistent with age. **[sci]** |
| Nobes et al. 2003, *Dev. Sci.* 6, 72-85, https://doi.org/10.1111/1467-7687.00257 (ABS) | Forced choice with plastic models | **[child]** 4-8, N 167 | Distribution of response combinations | "No evidence that they had mental models"; looks fragmented. **[sci]** |
| Schneider & Hardy 2013, *Dev. Psych.* 49, 1639-1649, https://doi.org/10.1037/a0030976 (ABS) | 3 waves, latent profile transition analysis, agreement with incompatible statements | **[8-11]** third grade, N 161 | Coexistence of incompatible ideas (no empty middle) | 5 profiles, some combining inconsistent pieces; 63% on 7 pathways; integration rose, fell or stayed flat. **Against** an inaccessible middle. **[sci]** |
| Kainulainen, McMullen & Lehtinen 2017, *Cogn. Instr.* 35, 4-19, https://doi.org/10.1080/07370008.2016.1251287 (ABS) | 3 waves over 1 year, latent transition analysis | **[8-11]** grades 3-5 | Direct jump from natural-number to correct reasoning | Direct change "almost nonexistent"; children move through intermediate concepts: "slow and gradually developing". **[maths]** |
| McMullen et al. 2015, *Learn. Instr.* 37, 14-20, https://doi.org/10.1016/j.learninstruc.2013.12.004 (SNIP) | 3 waves over 1 year, latent transition analysis | **[8-11/adol]** ages 10-12 | Transitions between rational-number classes | Few students reach sustained understanding, especially of density. **[maths]** |
| Van Hoof, Verschaffel & Van Dooren 2015, *ESM* 90, 39-56, https://doi.org/10.1007/s10649-015-9613-3 (ABS) | Cross-sectional | **[8-11 to adol]** grades 4-12, N 1,343 | Disappearance of the natural-number bias | Gradual decline with grade; no disappearance except for size tasks. **[maths]** |
| Opfer & Siegler 2007, *Cogn. Psych.* 55, 169-195, https://doi.org/10.1016/j.cogpsych.2006.09.002 (ABS) | Microgenetic, feedback varied by how far the two representations' predictions differ | **[child]** second graders (log-like at pretest) | Sudden jump | Change "strikingly abrupt, often occurring after a single feedback trial", and broad (0-1000). **[maths]** |
| Barth & Paladino 2011, *Dev. Sci.* 14, 125-135, https://doi.org/10.1111/j.1467-7687.2010.00962.x (ABS); reply Opfer, Siegler & Young 2011, https://doi.org/10.1111/j.1467-7687.2011.01070.x | Model comparison | **[child]** | Is there a log-to-linear shift? | A proportion-judgment (power) model explains the "shift" as continuous change of one representation. **Against.** |
| Alibali 1999, *Dev. Psych.* 35, 127-145, https://doi.org/10.1037/0012-1649.35.1.127 (ABS; grades REC 3-4) | Pre/post with 5 instruction conditions; strategies coded in speech and gesture | **[8-11 REC]** | Abrupt vs gradual repertoire change | "Gradual change was most common; however, many children modified their repertoires abruptly." Abrupt change was commoner after procedural instruction and in children with low initial variability. **[maths: equivalence]** |
| Alibali & Goldin-Meadow 1993, *Cogn. Psych.* 25, 468-523, https://doi.org/10.1006/cogp.1993.1012 (ABS; ages REC 9-10); theory: Goldin-Meadow, Alibali & Church 1993, *Psych. Rev.* 100, 279-297, https://doi.org/10.1037/0033-295X.100.2.279 | Trial-by-trial speech and gesture over a problem series | **[8-11 REC]** | Transitional state, an analogue of anomalous variance | Most learners went concordant-wrong, then discordant (two procedures active at once), then concordant-right. The transitional state shows raised **variability** before the change. **[maths: equivalence]** |
| Stamovlasis, Papageorgiou & Tsitsipis 2013, *CERP* 14, 485-495, https://doi.org/10.1039/C3RP00042G (ABS) | Latent class analysis | **[adol]** 14-15, N 329 | Coherent mental models | Coherent models **not supported**. **[sci]** |
| Vaiopoulou, Tsikalas, Stamovlasis & Papageorgiou 2021, *NDPLS* 25, 335-355 (no DOI; ABS) | Cross-sectional cusp (difference-equation form) | **[8-11/adol]** 11-12, N 375 | Cusp against linear fit | Cusp R² .43-.44 against linear 0-.18; logical thinking as asymmetry, cognitive styles as bifurcation. **[sci]** |
| Stamovlasis, Vaiopoulou, Tsikalas & Papageorgiou 2023, *NDPLS* 27, 291-317 (no DOI; ABS) | Latent class analysis into 3 levels, then a cusp between levels | **[8-11]** grades 5-6 (N not in abstract) | Levels treated as attractors | A "punctuated equilibrium" reading. Cross-sectional, so no within-child jump or hysteresis. **[sci]** |
| Shtulman & Valcarcel 2012, *Cognition* 124, 209-215, https://doi.org/10.1016/j.cognition.2012.04.005 (ABS) | Speeded verification across 10 domains, fractions among them | **[adult]** science-educated adults | Replacement | Naive theories are "suppressed but not supplanted"; slower, less accurate on conflict items. **Against** replacement. |
| Edelsbrunner et al. 2018, *LID* 66, 38-53, https://doi.org/10.1016/j.lindif.2018.02.003 | Large-scale elementary study, floating and sinking | **[8-11]** | n/a | Abstract not retrieved (no abstract in Europe PMC, Crossref or ERIC); listed for retrieval. |
| Flaig et al. 2018, *LID* 62, 49-61, https://doi.org/10.1016/j.lindif.2017.12.008 | Latent transition analysis | **[adult]** university | n/a | Abstract not retrieved; listed. |

**Counter-evidence for gradual change.**
- Every latent-transition study of school misconceptions found intermediate, inconsistent profiles: Schneider & Hardy
  2013; Kainulainen et al. 2017; McMullen et al. 2015.
- Latent class tests of coherent naive models in astronomy and matter failed: Straatemeier et al. 2008; Nobes et al.
  2003; Stamovlasis et al. 2013.
- Adults keep the old idea alongside the new: Shtulman & Valcarcel 2012.
- The one abrupt result on a school-maths concept (Opfer & Siegler 2007) has a continuous rival (Barth & Paladino
  2011).
- Siegler's microgenetic work on number conservation (Siegler 1995, *Cogn. Psych.* 28, 225-273,
  https://doi.org/10.1006/cogp.1995.1006, ABS, age 5): understanding did "not lead to immediate rejection of less
  advanced forms of reasoning, even for a single problem presented several times". Variability predicted learning.

**Operational tests used.**
- Latent class or latent transition analysis for coherence and pathways. Pitfall: classes always appear, and
  taxometrics are needed.
- The within-session hysteresis manipulation of Jansen & van der Maas 2001, the only true hysteresis test in this
  phenomenon.
- Microgenetic feedback studies for abruptness. Pitfall: single feedback trials are aligned on the change.
- Gesture-speech mismatch as a transitional marker. Pitfall: it is coded by people, and its inter-rater agreement must
  be stated.
- Cross-sectional cusp fits. Pitfall: Alexander et al. 1992. No jump or hysteresis can be shown without within-person
  data.

**Grade: mixed.** Formal flags (bimodality, inaccessibility, hysteresis, jump) are established for one rule-governed
reasoning task in 6-10-year-olds. Misconception replacement in school science and mathematics consistently passes
through populated intermediate states, and old ideas survive, so for replacement proper the evidence is weak.

## 2. Learning and forgetting a single skill

**Studies.**

| Study | Design | Ages, N | Flags or tests | Finding |
|---|---|---|---|---|
| Rock 1957, *Am. J. Psych.* 70, 186-193, https://doi.org/10.2307/1419320 (title; REC on design) | Paired associates; failed items replaced by new ones | **[adult]** | One-trial (all-or-none) learning | REC: the replacement group learned as fast. This is the classic all-or-none claim. |
| Estes 1960, *Psych. Rev.* 67, 207-223, https://doi.org/10.1037/h0041624 (title) | Theory plus RTT (reinforce-test-test) experiments | **[adult]** | All-or-none | The all-or-none "mental chemistry" programme. |
| Bower 1961, *Psychometrika* 26, 255-280, https://doi.org/10.1007/BF02289796 (title) | One-element Markov model for paired associates | **[adult]** | Pre-criterion stationarity | REC: a good fit to paired-associate data. |
| Underwood & Keppel 1962, *JVLVB* 1, 1-13, https://doi.org/10.1016/S0022-5371(62)80013-9 (title) | Critique and replication of the drop-out designs | **[adult]** | One-trial learning | REC: item-selection artefacts in the RTT and drop-out designs (easier items survive). **Against.** |
| Suppes & Ginsberg 1963, *Psych. Rev.* 70, 139-161, https://doi.org/10.1037/h0040894 (SNIP) | Stationarity and binomial tests before the last error | **[child]** first-graders on identity of sets, plus animal and adult data | Pre-criterion stationarity | "Approximate confirmation" in the children's concept data (Suppes's later review). **[maths]** |
| Suppes 1966, *Am. Psych.* 21, 139-150, https://doi.org/10.1037/h0023233 (title) | Review | **[child]** | n/a | Mathematical concept formation in children. |
| Gallistel, Fairhurst & Balsam 2004, *PNAS* 101, 13124-13131, https://doi.org/10.1073/pnas.0404965101 (ABS) | Individual-curve analysis in 6 paradigms | **[animal]** | Sudden jump | Individual curves are abrupt, often step-like; the group curve is an artefact. |
| Smith, Frank, Wirth et al. 2004, *J. Neurosci.* 24, 447-461, https://doi.org/10.1523/JNEUROSCI.2908-03.2004 (ABS) | State-space smoother; the learning trial is the first with >.95 certainty above chance | **[animal]** | Locates the learning trial | A defined "moment of learning" with confidence bounds; earlier and more reliable than criterion runs. |
| Baker, Goldstein & Heffernan 2010, 2011 (DOIs above; ABS) | Machine-learned P(J) from BKT, trained on ASSISTments and Cognitive Tutor data | **[adol/adult]** | Eureka vs gradual KCs | Some skills show "eureka" moments and others are gradual. The labels depend on the next two actions (pitfall 1 above). |
| Baker, Hershkovitz, Rossi, Goldstein & Gowda 2013, *JLS* 22, 639-666, https://doi.org/10.1080/10508406.2013.836653 (ABS, SNIP) | 7 visual forms of P(J) curves, 2 coders (mean kappa .86, SNIP) | **[adult]** college genetics tutor | Spike shapes | Commonest: immediate drop, then single spike, then separated multi-spike. Forms correlate with robust-learning outcomes. A construct coded by people from a model-derived quantity. |
| Hofman, Jansen, de Mooij, Stevenson & van der Maas 2018, *J. Intell.* 6(1), 14, https://doi.org/10.3390/jintelligence6010014 (FULL, PMC6480732) | Person × item time series in Math Garden (1,040,321 and 2,090,822 responses; 1,169 and 740 items); transition matrices and logistic slopes | **[child, includes 8-11]** Math Garden users (ages not checked) | Item-level jump | "Some items seem to be learned slowly ... other items are mastered suddenly, from one attempt to the next"; others alternate without settling. Learning is "irregular, with both relapses ... and sudden changes". Series length correlated negatively with slope (adaptivity). **[maths]** |
| Koedinger, Carvalho, Liu & McLaughlin 2023, *PNAS* 120(13), https://doi.org/10.1073/pnas.2221311120 (ABS) | Individual AFM over 27 datasets, 1.3 M observations | **[child to adult]** elementary to college | None (assumes gradual) | Learning rate about 0.1 log-odds (2.5%) per opportunity and strikingly similar across students. Replicated on MATHia (Simpson, Norberg & Fancsali, EDM 2024, SNIP). The estimate is sensitive to how practice length depends on the learner (Lee, Lichand et al., arXiv 2605.01690, SNIP, unreviewed). Gradual by model form, not by a test against steps. |
| Corbett & Anderson 1995, *UMUAI* 4, 253-278, https://doi.org/10.1007/BF01099821 (title) | Two-state HMM | **[adol]** programming tutor | All-or-none assumed | BKT builds in a step per learner × KC; its fit is not a test of it (Beck & Chang 2007). |
| Martin, Mitrovic, Koedinger & Mathan 2011, *UMUAI* 21, 249-283, https://doi.org/10.1007/s11257-010-9084-2 (title) | Learning-curve evaluation of KC models | **[mixed]** | Curve smoothness as KC-model validity | Smooth power-law curves are used as evidence that a KC model is right. That convention presumes aggregate smoothness. |
| Nelson 1978, *JEP:HLM* 4, 453-468, https://doi.org/10.1037/0278-7393.4.5.453 (title; REC on result) | Savings in relearning | **[adult]** | Forgetting as all-or-none | REC: items neither recalled nor recognised are relearned faster. Forgetting is not all-or-none at the latent level. |

**Hysteresis and relearning.** No study was found that tests hysteresis in the sense the cusp means: learning and
forgetting following different paths at the same control value. Faster relearning (savings) is ordinary path
dependence, predicted by smooth trace models, as the self-check's A1.7 already concluded for F5.

**Counter-evidence.**
- Underwood & Keppel 1962: item selection in one-trial designs.
- Koedinger et al. 2023: regular gradual rates across 27 datasets. They are fitted under a gradual model, so they do
  not exclude steps.
- Nelson 1978: graded traces under an all-or-none readout.
- Hofman et al. 2018: many item series are irregular, with relapses as well as sudden gains, and some never settle.

**Grade: mixed.** Step-like individual acquisition is well established in animal conditioning. In human item-level
data there are both sudden and slow items (Math Garden), and pre-criterion stationarity held approximately for young
children's concept learning. But no study tested human steps against a smooth latent state with a threshold readout.
Nothing tests hysteresis.

## 3. Motivation and engagement

**Studies.**

| Study | Design | Ages, N | Flags | Finding |
|---|---|---|---|---|
| Hardy & Parfitt 1991, *BJP* 82, 163-178, https://doi.org/10.1111/j.2044-8295.1991.tb02391.x (ABS) | Within-person; arousal raised and lowered by exercise; high vs low cognitive anxiety | **[adult]** 8 basketball players | Hysteresis, divergence of extremes | Hysteresis under high but not low anxiety (p < .002); higher maxima, lower minima and larger drops under high anxiety. **[other: sport]** |
| Hardy, Parfitt & Pates 1994, *J. Sports Sci.* 12, 327-334, https://doi.org/10.1080/02640419408732178 (ABS) | Same design, ANOVA | **[adult]** 8 bowlers | Hysteresis | A three-way interaction consistent with hysteresis, but "did not provide unequivocal support". **[sport]** |
| Hardy 1996, *Sport Psych.* 10, 140-156, https://doi.org/10.1123/tsp.10.2.140 (title) | Tests of the cusp predictions | **[adult]** | Several | Not read. |
| Cohen, Pargman & Tenenbaum 2003, *JASP* 15, 144-159, https://doi.org/10.1080/10413200305393 (title) | Critical elaboration and test | **[adult]** | Several | Not read; its subtitle is "a lesson for practitioners". Listed. |
| Hardy, Beattie & Woodman 2007, *BJP* 98, 15-31, https://doi.org/10.1348/000712606X103428 (ABS) | Letter transformation; effort required (task difficulty) as the asymmetry factor | **[adult]** N 32 and 20 | Hysteresis | "Some support" (Study 1) and "strong support" (Study 2). A cognitive task, so closest to maths. |
| Wang et al. 2015, *Psych. Sci.* 26, 1863-1876, https://doi.org/10.1177/0956797615602471 (ABS) | Cross-sectional | **[adol]** young adolescent twins; **[adult]** college | Nonlinearity | Inverted U between maths anxiety and maths performance among students with high intrinsic motivation; no cusp test. **[maths]** |
| Guastello 1987, *J. Appl. Psych.* 72, 165-182, https://doi.org/10.1037/0021-9010.72.1.165; ERIC ED263846 (1985 report, ABS) | Butterfly difference equation over 4 exams | **[adult]** 455 introductory-psychology students | Model fit | The nonlinear model predicted better than linear alternatives; extrinsic instrumentality as bifurcation. The least-squares method (Alexander et al. 1992). |
| Stamovlasis & Sideridis 2014, *NDPLS* (no DOI; title) | Cusp on arousal under achievement situations | n/a | n/a | Not read. |
| Stamovlasis & Gonida 2018, *NDPLS* 22, 335-358 (no DOI; ABS) | Cross-sectional cusp, ML and least squares | **[8-11/adol]** grades 5 and 8, N 224 | Cusp fit | Mastery goals as asymmetry and performance-avoidance as bifurcation beat linear models for maths and language achievement. |
| Sideridis, Stamovlasis & Antoniou 2016, *JLD* 49, 631-643, https://doi.org/10.1177/0022219415576524 (ABS) | Cross-sectional cusp | **[8-11/adol]** grades 5-9, LD, N 62 | Cusp fit | A performance climate as bifurcation; cusp R² .54. Reading. |
| Alkhadim 2023, *Front. Psych.* 14, 1346232, https://doi.org/10.3389/fpsyg.2023.1346232 (ABS) | Cross-sectional cusp on PIRLS 2021 | **[8-11]** grade 4, N 2,420 (Saudi Arabia) | Cusp fit | Disruptive classroom behaviour as a "splitting" factor for reading engagement; cusp beat linear and logistic models. |
| Janosz, Archambault, Morizot & Pagani 2008, *J. Soc. Issues* 64, 21-40, https://doi.org/10.1111/j.1540-4560.2008.00546.x (ABS) | Growth mixture, accelerated longitudinal design | **[adol]** 12-16, N 13,300 | Unstable trajectories | 7 trajectories; most students on 3 stable ones. The tenth on 4 unstable ones account for most dropouts. |
| Bowers & Sprott 2012, *J. Educ. Res.* 105, 176-195, https://doi.org/10.1080/00220671.2011.552075 (title) | Growth mixture | **[adol]** | Trajectories to dropout | Not read. |
| Alexander, Entwisle & Horsey 1997, *Soc. Educ.* 70, 87-107, https://doi.org/10.2307/2673158 (title; REC) | Cohort from first grade | **[child to adol]** | n/a | REC: first-grade factors predict dropout; dropout as a long process, which argues against a sudden tip. |
| Baker, D'Mello, Rodrigo & Graesser 2010, *IJHCS* 68, 223-241, https://doi.org/10.1016/j.ijhcs.2009.12.003 (title; REC) | Affect observation in three learning environments | **[adol/adult]** | Persistence of states | REC: boredom is persistent ("vicious cycle"), a sticky state; no tipping test. |
| D'Mello & Graesser 2012, *Learn. Instr.* 22, 145-157, https://doi.org/10.1016/j.learninstruc.2011.10.001 (title) | Affect-transition dynamics | **[adult]** | Transitions | Not read. |
| Kizilcec, Piech & Schneider 2013, LAK '13, 170-179, https://doi.org/10.1145/2460296.2460330 (title) | Clustering MOOC engagement trajectories | **[adult]** | Subpopulations | Not read. |
| van de Leemput et al. 2014, *PNAS* 111, 87-92, https://doi.org/10.1073/pnas.1312114110 (ABS) | Experience sampling | **[adult]** | Critical slowing (autocorrelation, variance, correlation) | Raised before shifts into and out of depression. **[other: mood]** |
| Olthof et al. 2019, *Clin. Psych. Sci.* 8, 25-35, https://doi.org/10.1177/2167702619865969 (title) | Daily self-ratings in psychotherapy | **[adult]** | Critical fluctuations | Not read. **[other]** |

**Counter-evidence.**
- Large longitudinal engagement data show mostly stable trajectories, with instability confined to a minority (Janosz
  et al. 2008).
- Dropout is predicted from early grades (REC Alexander et al. 1997).
- The adult sport hysteresis results come from samples of 8 and were themselves called equivocal (Hardy et al. 1994).
- No study in education tested hysteresis, a within-person jump or warning signals for engagement or disengagement.
  The education cusp papers are all cross-sectional fits, with the Alexander et al. 1992 problem.

**Operational tests.** Within-person ramp designs with the direction of change manipulated (Hardy). Cross-sectional
cusp fits by least squares or ML. Growth mixture models. Warning signals in dense time series. Pitfalls: cross-sectional
data cannot show a jump; R² against a linear model is not a test; warning signals are noisy (Dablander et al. 2023);
growth mixture classes are not states.

**Grade: weak.** Hysteresis in the anxiety-performance relation has some support in small adult laboratory and sport
samples, one of them with a cognitive task. In school learners the evidence is only cross-sectional cusp fits by
methods that cannot show discontinuity. No test of tipping in disengagement or dropout was found.

## 4. Chunking, strategy shifts and practice curves

**Studies.**

| Study | Design | Ages, N | Flags | Finding |
|---|---|---|---|---|
| Rickard 1997, *JEP:G* 126, 288-311, https://doi.org/10.1037/0096-3445.126.3.288 (title) | Component power laws (CMPL): each strategy has its own power law, plus a shift | **[adult]** | Step at the strategy shift | Theory and data: the mixture "bends" the aggregate power law. |
| Rickard 2004, *JEP:LMC* 30, 65-82, https://doi.org/10.1037/0278-7393.30.1.65 (ABS) | Alphabet arithmetic; item-level RT; strategy probes | **[adult]** | Sudden jump per item | "Pronounced step-function decreases after moderate practice" per item. The shift to retrieval is item-specific. Probes agree with inferences from the RT steps. Calls smooth speed-up laws into question. |
| Bajic & Rickard 2009, *JEP:LMC* 35, 113-121, https://doi.org/10.1037/a0013647; 2011, *Mem. Cogn.* 39, 1147-1161, https://doi.org/10.3758/s13421-011-0114-z (titles) | Follow-ups | **[adult]** | n/a | Not read. |
| Delaney, Reder, Staszewski & Ritter 1998, *Psych. Sci.* 9, 1-7, https://doi.org/10.1111/1467-9280.00001 (ABS) | 4 mental-arithmetic experiments; curves per participant and strategy | **[adult]** | Discontinuity at strategy shifts | Fits per strategy beat one power function per task; the power law "applies by strategy within task". **[maths]** |
| Haider & Frensch 1996, *Cogn. Psych.* 30, 304-337, https://doi.org/10.1006/cogp.1996.0009 (ABS) | Alphabet-string verification | **[adult]** | n/a | Information reduction "develops gradually" over practice. |
| Haider & Frensch 2002, *JEP:LMC* 28, 392-406, https://doi.org/10.1037/0278-7393.28.2.392 (title; REC) | Comment and reanalysis | **[adult]** | Aggregation | REC: individual curves show abrupt reduction, yet the aggregate follows a power law. |
| Tenison & Anderson 2016, *JEP:LMC* 42, 749-767, https://doi.org/10.1037/xlm0000204 (ABS); Tenison, Fincham & Anderson 2016, *Cogn. Psych.* 87, 1-28, https://doi.org/10.1016/j.cogpsych.2016.03.001 (ABS) | HMM over practice on maths problems; fMRI | **[adult]** | Discrete phases | Three learning states. "The major speedups are produced by transitions between learning states", from calculation to retrieval to a single unit; hard to see because change points vary by problem. **[maths]** |
| Donner & Hardy 2015, *PBR* 22, 1308-1319, https://doi.org/10.3758/s13423-015-0811-x (FULL, PMC4577530) | 25,280 Lumosity curves of 500 points; piecewise vs single power law; windows of at least 50 | **[adult]** 18-80 | Discontinuity, dips | Piecewise fits better after penalising complexity. A brief **drop at each transition**, then better performance. Transition rate falls with age. |
| Evans, Brown, Mewhort & Heathcote 2018, *Psych. Rev.* 125, 592-605, https://doi.org/10.1037/rev0000105 (ABS) | Hierarchical Bayesian law-of-practice comparison | **[adult]** | Delayed onset | A delayed exponential (slow, then fast, then slow) won in most paradigms. |
| Gray & Lindstedt 2017, *Cogn. Sci.* 41, 1838-1870, https://doi.org/10.1111/cogs.12412 (ABS) | Reanalysis and change points | **[adult]** | Plateaus, dips, leaps | Dips mark exploration of a new method; leaps mark its adoption. |
| Stephen, Dixon & Isenhower 2009, *JEP:HPP* 35, 1811-1832, https://doi.org/10.1037/a0014510; Stephen, Boncoddo, Magnuson & Dixon 2009, *Mem. Cogn.* 37, 1132-1149, https://doi.org/10.3758/MC.37.8.1132 (ABS) | Gear problems; entropy of action or eye movements | **[adult]** | Analogue of anomalous variance (entropy peak) | A peak in entropy, then negentropy, predicted discovery of the alternation rule; adding environmental entropy sped discovery. |
| Boncoddo, Dixon & Kelley 2010, *Dev. Sci.* 13, 370-377, https://doi.org/10.1111/j.1467-7687.2009.00905.x (ABS) | The same task | **[child]** 3.4-5.7, N 32 | Precursors | Alternation-bearing actions predicted later discovery. |
| Siegler & Stern 1998, *JEP:G* 127, 377-397, https://doi.org/10.1037/0096-3445.127.4.377 (SNIP) | Microgenetic, 8 sessions, inversion problems (a + b − b), blocked vs mixed | **[child]** German second graders (N not retrieved) | Abrupt discovery | Almost 90% showed the shortcut implicitly (an abrupt latency drop) before reporting it. **[maths]** |
| Siegler & Jenkins 1989, *How Children Discover New Strategies* (Erlbaum; reissue https://doi.org/10.4324/9781315807744) (title) | Microgenetic, min strategy | **[child]** 4-5 | Discovery | REC: discovery is followed by slow generalisation. |
| Lemaire & Siegler 1995, *JEP:G* 124, 83-97, https://doi.org/10.1037/0096-3445.124.1.83 (SNIP) | 3 waves within the school year | **[child]** French second graders | Strategy-mix change | Four kinds of change (new strategies, more use of the best, better execution, more adaptive choice); multiple strategies at every wave. The overlapping-waves picture: **gradual**. **[maths]** |
| Siegler 1987 (DOI above; REC) | K-2 addition, trial-by-trial strategy reports | **[child]** | Averaging | REC: averaging over strategies gives a misleading model. **[maths]** |
| Siegler & Chen 1998, *Cogn. Psych.* 36, 273-310, https://doi.org/10.1006/cogp.1998.0686 (ABS) | Microgenetic balance-scale rule learning | **[child]** 4-5 | n/a | Learning decomposes into noticing, formulating, generalising and maintaining a rule. |

**Counter-evidence.**
- In children, Lemaire & Siegler 1995 and Siegler's overlapping-waves programme show gradual shifts in the strategy
  mix, with old strategies persisting.
- Haider & Frensch 1996 show gradual information reduction.
- The aggregate always looks smooth (Haider & Frensch 2002; Heathcote et al. 2000).

**Operational tests.**
- Item-level step-function against smooth fits (Rickard 2004), with overlays of averaged item fits on averaged data as
  a test of sufficiency.
- Fits per strategy (Delaney et al. 1998).
- HMMs (Tenison & Anderson 2016).
- Piecewise or change-point fits (Donner & Hardy 2015; Gray & Lindstedt 2017).
- Entropy precursors (Stephen et al. 2009).

Pitfalls: change-point and piecewise models find pieces in noise unless penalised and checked against a planted
floor. Strategy probes can alter strategy use. RT floors compress late steps. Self-report lags implicit change (Siegler
& Stern 1998).

**Grade: strong** for adult item-level and strategy-level discontinuity, from several independent designs and
converging RT, probe and fMRI evidence. **Mixed** for children aged 8-11: abrupt discovery is shown, but the population
strategy mix shifts gradually.

## 5. Proficiency and expertise: stagewise or continuous

**Studies.**

| Study | Design | Ages, N | Flags | Finding |
|---|---|---|---|---|
| van der Maas & Molenaar 1996, in von Eye & Clogg (Eds.), *Categorical Variables in Developmental Research*, 77-105, https://doi.org/10.1016/B978-012724965-0/50007-9 (FULL, repo review) | Computer conservation test, 11 sessions over 7 months | **[child/8-11]** 101 children, 6.2-10.6 | Sudden jump, anomalous variance | 31 transitional; in 24 the rise falls between two sessions about 3 weeks apart. Jump indicator t = 20.25 against a linear t = 1.565. The authors' own caveat: sparse sessions do not prove a catastrophe. **[sci/logic]** |
| Hosenfeld, van der Maas & van den Boom 1997, *JECP* 64, 367-395, https://doi.org/10.1006/jecp.1996.2351 (ABS; FULL in repo review) | Open geometric-analogies test, 8 times over 6 months | **[child]** 80 children, grades 1-2 (6-8) | Bimodality, inaccessibility, jump, anomalous variance, critical slowing | Strong bimodality, weaker inaccessibility, jumps in transitional children, and a temporary rise in inconsistency (quadratic trend peaking just before the jump, F(1, 347) = 9.04) and in solution time near the jump. **5 flags tested, all at least partly found.** **[other: analogy]** |
| Hosenfeld, van der Maas & van den Boom 1997b, *IJBD* 20, 529-547, https://doi.org/10.1080/016502597385261 (ABS) | Mixture models on 6 distributions, 4 samples | **[child]** elementary | Bimodality | Two components beat one in every data set; three in two. |
| Jansen & van der Maas 2001 | see §1 | | | |
| Jansen & van der Maas 2002, *JECP* 81, 383-416, https://doi.org/10.1006/jecp.2002.2664; Boom, Hoijtink & Kunnen 2001, *Cogn. Dev.* 16, 717-735, https://doi.org/10.1016/S0885-2014(01)00056-9 (titles) | Latent class analysis of balance-scale rules | **[child]** | Discrete rules | Not read; the debate is over rules vs classes vs strategies. |
| Hofman, Visser, Jansen & van der Maas 2015, *PLoS ONE* 10, https://doi.org/10.1371/journal.pone.0136449 (ABS; SUM in K44) | Rule-based LCA against information-integration and hybrid models | **[child to adult]** paper test N 779 (6 to over 16); Math Garden N 808 | Discrete rules | Rule-based model best on paper; the **hybrid** (item features matter) best in the online data. Fewer distinct rules where practice is adaptive and timed. **[maths: proportional reasoning]** |
| Quinlan, van der Maas, Jansen, Booij & Rendell 2007, *Cognition* 103, 413-459, https://doi.org/10.1016/j.cognition.2006.02.004 (ABS); Schapiro & McClelland 2009 (above) | Connectionist models of the balance scale | models | Rule classes, flags | Networks recover some human rules and invent others (Quinlan); a continuous network shows stagelike flags (Schapiro & McClelland). The flags do not prove a discontinuous mechanism. |
| Raijmakers, van Koten & Molenaar 1996, *Cogn. Sci.* 20, 101-136, https://doi.org/10.1207/s15516709cog2001_4 (title) | Catastrophe analysis of PDP networks plus an experiment | models plus **[child]** | Flags in models | Not read. |
| Sarnecka & Lee 2009, *JECP* 103, 325-337, https://doi.org/10.1016/j.jecp.2009.02.007 (ABS) | Give-N, analysis of wrong answers | **[child]** 2-4, N 280 | Discrete levels | Number words learned "one at a time and in order"; the cardinal principle generalised at once: supports discontinuity (knower levels). **[maths]** |
| Dawson-Tunik, Commons, Wilson & Fischer 2005, *EJDP* 2, 163-195, https://doi.org/10.1080/17405620544000011 (SNIP) | Rasch on developmental-level scores, pooled lifespan samples | **[child to adult]** | Gaps in the item-difficulty or person distribution | SNIP: step-like gaps between levels; plateaus. Cross-sectional. |
| Ganger & Brent 2004, *Dev. Psych.* 40, 621-632, https://doi.org/10.1037/0012-1649.40.4.621 (ABS) | Per-child logistic against quadratic | **[child]** infants, N 38 | Spurt | Only 5 of 38 show a spurt. **The model for a per-child test.** **[other: language]** |
| van Dijk & van Geert 2007, *ICD* 16, 7-33, https://doi.org/10.1002/icd.506 (ABS) | Bootstrap and resampling criteria (sub-pattern, peak, membership) | **[child]** 4 infants | Discontinuity, variability peaks | Some sign of discontinuity in all four, varying with the criterion. |
| Koedinger et al. 2023 | see §2 | | | Gradual, regular learning rate (model-based). |
| McMullen et al. 2015; Kainulainen et al. 2017; Van Hoof et al. 2015 | see §1 | **[8-11]** | | Gradual, through intermediate states. **[maths]** |

**Classic critiques.** Flavell 1971, *Cogn. Psych.* 2, 421-453, https://doi.org/10.1016/0010-0285(71)90025-9;
Brainerd 1978, *BBS* 1, 173-182, https://doi.org/10.1017/S0140525X00073842 (titles): stages lack abruptness and
concurrence. Fischer, Pipp & Bullock 1984, in Emde & Harmon (Eds.), *Continuities and Discontinuities in Development*,
95-121, https://doi.org/10.1007/978-1-4613-2725-7_5 (title): methods for detecting discontinuities (spurts and drops,
clusters, gaps).

**Counter-evidence.**
- Continuous models reproduce the flags (Schapiro & McClelland 2009).
- Online, adaptive, feedback-rich data look less rule-like (Hofman et al. 2015).
- Rational-number proficiency, the school-maths case at 8-11, develops slowly through intermediate concepts.
- Large tutor data show smooth, regular gains (Koedinger et al. 2023).
- Per-child tests of a spurt find one in a minority (Ganger & Brent 2004).

**Grade: mixed.** Dense longitudinal tests in children aged 6-10 found the jump, bimodality and dynamic flags (near
the jump, raised inconsistency and longer solution times) on conservation and analogy tasks. But these are bounded
reasoning tasks with known continuous rivals. School-maths proficiency at 8-11 shows gradual change wherever it has
been tested.

## What this means for the simulator, and the next real-data test

1. The one result that clearly contradicts a smooth learner-level model on school-maths content is at the
   item or strategy level: Math Garden's suddenly mastered items (Hofman et al. 2018), shifts to retrieval with step
   RTs in adults (Rickard 2004; Tenison & Anderson 2016), and Siegler & Stern's abrupt discovery (second graders). The
   self-check states that an abrupt strategy change at constant theta or L lives in the chunk route, whose statistics
   are held out (P10), so the self-check did not test it.
2. For a later study on a corpus, the design that best separates the classes the self-check uses is per learner × item
   (KC) in tutor logs:
   - pre-criterion stationarity (Suppes & Ginsberg 1963);
   - a state-space change point against a smooth logistic;
   - floors on synthetic data shaped like the corpus: a planted step, Smooth-A, B and H, and class R (a smooth latent
     state with a threshold readout);
   - controls for alignment (shuffle the alignment point within series) and for adaptive truncation (condition on
     series length).

   Positivity first: the corpus must have items repeated often enough per learner, and Math Garden-style adaptivity
   removes items once they are learned.
3. Hysteresis has no direct test in school learning. The only within-person manipulated-direction designs are Jansen
   & van der Maas 2001 (item order within a session) and Hardy's ramp designs (adults). A maths analogue, such as
   decimal comparison with a length cue that rises and then falls, is a laboratory study, not a corpus study.

## PDFs worth getting

In order of value for the questions above. Open copies, where found, are noted.

**Priority 1: designs that would shape a real-data test**
- Siegler, R. S., & Stern, E. (1998). Conscious and unconscious strategy discoveries: A microgenetic analysis. *Journal of Experimental Psychology: General*, 127(4), 377-397. https://doi.org/10.1037/0096-3445.127.4.377
- Rickard, T. C. (2004). Strategy execution in cognitive skill learning: An item-level test of candidate models. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 30(1), 65-82. https://doi.org/10.1037/0278-7393.30.1.65
- Baker, R. S. J. d., Goldstein, A. B., & Heffernan, N. T. (2011). Detecting learning moment-by-moment. *International Journal of Artificial Intelligence in Education*, 21(1-2), 5-25. https://doi.org/10.3233/JAI-2011-015
- Baker, R. S., Hershkovitz, A., Rossi, L. M., Goldstein, A. B., & Gowda, S. M. (2013). Predicting robust learning with the visual form of the moment-by-moment learning curve. *Journal of the Learning Sciences*, 22(4), 639-666. https://doi.org/10.1080/10508406.2013.836653 (author copy on learninganalytics.upenn.edu, refused here)
- Suppes, P., & Ginsberg, R. (1963). A fundamental property of all-or-none models, binomial distribution of responses prior to conditioning, with application to concept formation in children. *Psychological Review*, 70(2), 139-161. https://doi.org/10.1037/h0040894 (Stanford Suppes corpus copy)
- Tenison, C., & Anderson, J. R. (2016). Modeling the distinct phases of skill acquisition. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 42(5), 749-767. https://doi.org/10.1037/xlm0000204
- Lemaire, P., & Siegler, R. S. (1995). Four aspects of strategic change: Contributions to children's learning of multiplication. *Journal of Experimental Psychology: General*, 124(1), 83-97. https://doi.org/10.1037/0096-3445.124.1.83

**Priority 2: method critiques**
- Alexander, R. A., Herbert, G. R., DeShon, R. P., & Hanges, P. J. (1992). An examination of least-squares regression modeling of catastrophe theory. *Psychological Bulletin*, 111(2), 366-374. https://doi.org/10.1037/0033-2909.111.2.366
- Haider, H., & Frensch, P. A. (2002). Why aggregated learning follows the power law of practice when individual learning does not: Comment on Rickard (1997, 1999), Delaney et al. (1998), and Palmeri (1999). *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 28(2), 392-406. https://doi.org/10.1037/0278-7393.28.2.392
- Schapiro, A. C., & McClelland, J. L. (2009). A connectionist model of a continuous developmental transition in the balance scale task. *Cognition*, 110(3), 395-411. https://doi.org/10.1016/j.cognition.2008.11.017
- Hartelman, P. A. I., van der Maas, H. L. J., & Molenaar, P. C. M. (1998). Detecting and modelling developmental transitions. *British Journal of Developmental Psychology*, 16(1), 97-122. https://doi.org/10.1111/j.2044-835X.1998.tb00751.x
- Cohen, A., Pargman, D., & Tenenbaum, G. (2003). Critical elaboration and empirical investigation of the cusp catastrophe model: A lesson for practitioners. *Journal of Applied Sport Psychology*, 15(2), 144-159. https://doi.org/10.1080/10413200305393
- Underwood, B. J., & Keppel, G. (1962). One-trial learning? *Journal of Verbal Learning and Verbal Behavior*, 1(1), 1-13. https://doi.org/10.1016/S0022-5371(62)80013-9

**Priority 3: on-age conceptual change and cusp fits**
- Schneider, M., & Hardy, I. (2013). Profiles of inconsistent knowledge in children's pathways of conceptual change. *Developmental Psychology*, 49(9), 1639-1649. https://doi.org/10.1037/a0030976
- Kainulainen, M., McMullen, J., & Lehtinen, E. (2017). Early developmental trajectories toward concepts of rational numbers. *Cognition and Instruction*, 35(1), 4-19. https://doi.org/10.1080/07370008.2016.1251287
- McMullen, J., Laakkonen, E., Hannula-Sormunen, M., & Lehtinen, E. (2015). Modeling the developmental trajectories of rational number concept(s). *Learning and Instruction*, 37, 14-20. https://doi.org/10.1016/j.learninstruc.2013.12.004 (open copy at utupub.fi)
- Edelsbrunner, P. A., Schalk, L., Schumacher, R., & Stern, E. (2018). Variable control and conceptual change: A large-scale quantitative study in elementary school. *Learning and Individual Differences*, 66, 38-53. https://doi.org/10.1016/j.lindif.2018.02.003 (preprint https://doi.org/10.31234/osf.io/escqa)
- Alibali, M. W. (1999). How children change their minds: Strategy change can be gradual or abrupt. *Developmental Psychology*, 35(1), 127-145. https://doi.org/10.1037/0012-1649.35.1.127
- Alibali, M. W., & Goldin-Meadow, S. (1993). Gesture-speech mismatch and mechanisms of learning: What the hands reveal about a child's state of mind. *Cognitive Psychology*, 25(4), 468-523. https://doi.org/10.1006/cogp.1993.1012
- Opfer, J. E., & Siegler, R. S. (2007). Representational change and children's numerical estimation. *Cognitive Psychology*, 55(3), 169-195. https://doi.org/10.1016/j.cogpsych.2006.09.002 (open copy on figshare)
- Straatemeier, M., van der Maas, H. L. J., & Jansen, B. R. J. (2008). Children's knowledge of the earth: A new methodological and statistical approach. *Journal of Experimental Child Psychology*, 100(4), 276-296. https://doi.org/10.1016/j.jecp.2008.03.004
- Stamovlasis, D., Vaiopoulou, J., Tsikalas, T., & Papageorgiou, G. (2023). A punctuated equilibrium model for conceptual change and the role of neo-Piagetian constructs: Methodology, empirical evidence, and theoretical perspectives. *Nonlinear Dynamics, Psychology, and Life Sciences*, 27, 291-317. (no DOI)
- Stamovlasis, D., & Gonida, S. N. (2018). Dynamic effects of performance-avoidance goal orientation on student achievement in language and mathematics. *Nonlinear Dynamics, Psychology, and Life Sciences*, 22, 335-358. (no DOI)
- Dawson-Tunik, T. L., Commons, M., Wilson, M., & Fischer, K. W. (2005). The shape of development. *European Journal of Developmental Psychology*, 2(2), 163-195. https://doi.org/10.1080/17405620544000011
- Hardy, L. (1996). Testing the predictions of the cusp catastrophe model of anxiety and performance. *The Sport Psychologist*, 10(2), 140-156. https://doi.org/10.1123/tsp.10.2.140

Already open, no request needed:
- Alkhadim 2023 (Frontiers);
- Donner & Hardy 2015 (PMC);
- Hofman et al. 2018 (PMC);
- Hofman et al. 2015 (PLoS ONE);
- Gallistel et al. 2004 (PMC);
- Smith et al. 2004 (PMC);
- van der Maas & Molenaar 1992 (UvA);
- Koedinger et al. 2023 (PMC).

Already received: Jansen & van der Maas 2001 and the van der Maas & Molenaar 1996 chapter.
