# Articles still needed (rewritten 23 Nov 2026)

This list holds only articles David has tried and could not get (David, 21 Nov). **A new article is asked for in the chat, with its full reference and DOI; it comes here only after David reports he could not get it.** Every article David has supplied is in `data/articles.json` (rendered as `data/ARTICLES.md`), the register of every article supplied, and is not repeated here. Received before 23 Nov and removed from this list: everything named in the 10 Nov version as received, the six precedence-sweep articles (11 Nov), Wu et al. 2021, Gais et al. 2006, Karpicke & Bauernschmidt 2011, Pyc & Rawson 2009, Wilhelm 2008, Snell 2007, Olds 2010 and Werchan & Gómez 2014. Received 23 Nov: Datu et al. 2025, Hagborg 1994 and Bacon & Bean 2006 (the reliability group, now empty); Van Keer 2004 (uploaded) and the five Part A PDFs, now in David's Drive folder (Liu et al. 2016, Möller et al. 2009, Patall et al. 2008, Wu et al. 2021, Vernon et al. 2010).

**How this version was checked (23 Nov).** Every DOI below was run through `python3 data/find_open_copy.py` (OpenAlex; Semantic Scholar answered HTTP 429 throughout, so only OpenAlex was read) and against `data/articles.json`. Each open copy not already fetched was tried once, to a working copy only (nothing is committed), and no CAPTCHA, bot or proof-of-work challenge was answered or worked around.

## 1. Still needed from David

Both have no open copy (`find_open_copy.py`: NO OPEN COPY, 23 Nov).

- Glenberg, A. M. (1976). Monotonic and nonmonotonic lag effects in paired-associate and recognition memory paradigms. *Journal of Verbal Learning and Verbal Behavior*, 15(1), 1-16. https://doi.org/10.1016/S0022-5371(76)90002-5 (the short-lag curve for the within-session memory trace; David could not get access, 21 Nov)
- Backhaus, J., Hoeckesfeld, R., Born, J., Hohagen, F., & Junghanns, K. (2008). Immediate as well as delayed post learning sleep but not wakefulness enhances declarative memory consolidation in children. *Neurobiology of Learning and Memory*, 89(1), 76-80. https://doi.org/10.1016/j.nlm.2007.08.010 (pages 78-80 only, the results: whether sleep straight after learning beats sleep after a day awake, and by how much; the copy David found holds pp. 76-77; David could not get the rest, 21 Nov)

Backhaus pp. 78-80 also decide whether Wilhelm et al. (2008) is coded as a feedback protocol, which stays unverified until they are read (release disclosures, section 20).

## 2. Open copies found on 23 Nov (no longer needed from David)

McMullen et al. 2015 was fetched (preprint, UTUPub). David saved the other four to the Drive folder on 23 Nov after the sites refused the automated fetch: Hornstra et al. 2017, Wolff et al. 2021 (the accepted manuscript), Quintero et al. 2022 and Tenison & Anderson 2016. All five are in `data/articles.json` with their open locations; nothing is owed.

Also listed open, already supplied by David (in `data/articles.json`; nothing owed): Barger et al. 2019, Renkl 1997 and Xia et al. 2022.

## 3. Optional: not needed for V1

David tried these and could not get them. None is needed for V1; each is kept so that it is not asked for twice. The reason given for each group is this session's reading of the group's role, not a recorded decision; any item becomes needed again if David or a study says so. `find_open_copy.py` found no open copy for any of them on 23 Nov except where noted.

**On-age evidence for a target (old priority 1).** Optional for V1: each target keeps its current band, and its source's age match is recorded in the target registry and disclosed (article Section 4.3). Reading one could tighten or move a band in a later version.
- Mason, L., & Tornatora, M. C. (2016). Analogical encoding with and without instructions for case comparison of scientific phenomena. *Educational Psychology*, 36(2), 391-[sealed] https://doi.org/10.1080/01443410.2014.953038 (TF_ratio)
- Lim, H., Kim, C., et al. (2018). Measurement and analysis of longitudinal networks in elementary students' friendship networks and help networks. *Journal of Educational Evaluation*, 31(1), 281-[sealed] https://doi.org/10.31158/jeev.2018.31.1.281 (M4_density; in Korean)
- Mendoza-Nápoles, C. A. (2022). Validation of learning adaptation patterns (PALS) scales in elementary Mexican school students. *Current Psychology*, 41(9), 5872-[sealed] https://doi.org/10.1007/s12144-020-01082-8 (G4_map)

**Follow-up designs (old priority 2).** Optional for V1: they would add follow-up designs, not change a band V1 scores against.
- Wolff, U. (2011). *Dyslexia*, 17. https://doi.org/10.1002/dys.438
- Wolff, U. (2016). *Dyslexia*, 22. https://doi.org/10.1002/dys.1529
- Larrain, A. (2018). *New Directions for Child and Adolescent Development*. https://doi.org/10.1002/cad.20263
- Hart et al. (2024) supplement on LDbase (doi 10.33009/ldbase.1719529626.152e): the per-study coding file only. The ERIC working-paper copy David found on 23 Nov (ED672310) carries Tables S1-S10 but not this file.

**Age match and mapping for tuned targets (reviews/2026-11-10-tuned-age-match.yaml, reviews/2026-11-10-mapping-fill-tuned.yaml).** Optional for V1: the age-match rule cannot be applied to a target until its source is read, so each of these targets stays at its recorded age status (unspecified or off-age), which the release discloses. Reading one could change a tuned target's age status in a later version.
- Mägi, K., Lerkkanen, M.-K., Poikkeus, A.-M., Rasku-Puttonen, H., & Kikas, E. (2010). Relations between achievement goal orientations and math achievement in primary grades: A follow-up study. *Scandinavian Journal of Educational Research*, 54(3), 295-312. https://doi.org/10.1080/00313831003764545 (G1R_map, G1R_pap, G1R_pav)
- Lohbeck, A. (2019). Social and dimensional comparison effects on academic self-concepts and self-perceptions of effort in elementary school children. *Educational Psychology*, 39(1), 133-150. https://doi.org/10.1080/01443410.2018.1527018 (P2_self_concept, P2-SC; DC targets)
- Wolff, F., Nagy, G., Retelsdorf, J., Helm, F., Köller, O., & Möller, J. (2019). The 2I/E model: Integrating temporal comparisons into the internal/external frame of reference model. *Journal of Educational Psychology*, 111(7), 1131-1161. https://doi.org/10.1037/edu0000319 (P2_self_concept, P2-SC)
- Jansen, M., Lüdtke, O., & Robitzsch, A. (2020). Disentangling different sources of stability and change in students' academic self-concepts: An integrative data analysis using the STARTS model. *Journal of Educational Psychology*, 112(8), 1614-1631. https://doi.org/10.1037/edu0000448 (RE4_r)
- Kilp-Kabel, T., & Mädamürk, K. (2024). Expectancies, values, and task persistence can alleviate the negative effects of math anxiety on math performance. *European Journal of Psychology of Education*, 40(1). https://doi.org/10.1007/s10212-024-00928-0 (V8E5_effort_on_value_given_sc)
- Weidinger, A. F., Steinmayr, R., & Spinath, B. (2019). Ability self-concept formation in elementary school: No dimensional comparison effects across time. *Developmental Psychology*, 55(5), 1005-1018. https://doi.org/10.1037/dev0000695 (DC1_near, DC2_far, DC4_near_minus_far)
- Schneider, R., & Sparfeldt, J. R. (2020). Academic competence and affect self-concepts in elementary school students: Social and dimensional comparisons. *Social Psychology of Education*, 23(1), 233-257. https://doi.org/10.1007/s11218-019-09532-3 (DC1_near, DC2_far, DC4_near_minus_far)
- Guo, Y., Sun, S., Breit-Smith, A., Morrison, F. J., & Connor, C. M. (2015). Behavioral engagement and reading achievement in elementary-school-age children: A longitudinal cross-lagged analysis. *Journal of Educational Psychology*, 107(2), 332-347. https://doi.org/10.1037/a0037638 (V8E_r_effort_pre)

**Cusp literature (out/audit/cusp-literature-2026-11-10.md).** Optional: none of these blocks a target (stated in the cusp review).
- Siegler, R. S., & Stern, E. (1998). Conscious and unconscious strategy discoveries: A microgenetic analysis. *Journal of Experimental Psychology: General*, 127(4), 377-397. https://doi.org/10.1037/0096-3445.127.4.377 (cusp review section 4)
- Rickard, T. C. (2004). Strategy execution in cognitive skill learning: An item-level test of candidate models. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 30(1), 65-82. https://doi.org/10.1037/0278-7393.30.1.65 (section 4)
- Baker, R. S. J. d., Goldstein, A. B., & Heffernan, N. T. (2011). Detecting learning moment-by-moment. *International Journal of Artificial Intelligence in Education*, 21(1-2), 5-25. https://doi.org/10.3233/JAI-2011-015 (section 2)
- Baker, R. S., Hershkovitz, A., Rossi, L. M., Goldstein, A. B., & Gowda, S. M. (2013). Predicting robust learning with the visual form of the moment-by-moment learning curve. *Journal of the Learning Sciences*, 22(4), 639-666. https://doi.org/10.1080/10508406.2013.836653 (section 2; author copy on learninganalytics.upenn.edu, refused here)
- Suppes, P., & Ginsberg, R. (1963). A fundamental property of all-or-none models, binomial distribution of responses prior to conditioning, with application to concept formation in children. *Psychological Review*, 70(2), 139-161. https://doi.org/10.1037/h0040894 (section 2; Stanford Suppes corpus copy)
- Lemaire, P., & Siegler, R. S. (1995). Four aspects of strategic change: Contributions to children's learning of multiplication. *Journal of Experimental Psychology: General*, 124(1), 83-97. https://doi.org/10.1037/0096-3445.124.1.83 (section 4)
- Alexander, R. A., Herbert, G. R., DeShon, R. P., & Hanges, P. J. (1992). An examination of least-squares regression modeling of catastrophe theory. *Psychological Bulletin*, 111(2), 366-374. https://doi.org/10.1037/0033-2909.111.2.366 (method critique)
- Haider, H., & Frensch, P. A. (2002). Why aggregated learning follows the power law of practice when individual learning does not: Comment on Rickard (1997, 1999), Delaney et al. (1998), and Palmeri (1999). *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 28(2), 392-406. https://doi.org/10.1037/0278-7393.28.2.392 (method critique)
- Schapiro, A. C., & McClelland, J. L. (2009). A connectionist model of a continuous developmental transition in the balance scale task. *Cognition*, 110(3), 395-411. https://doi.org/10.1016/j.cognition.2008.11.017 (method critique)
- Hartelman, P. A. I., van der Maas, H. L. J., & Molenaar, P. C. M. (1998). Detecting and modelling developmental transitions. *British Journal of Developmental Psychology*, 16(1), 97-122. https://doi.org/10.1111/j.2044-835X.1998.tb00751.x (method)
- Cohen, A., Pargman, D., & Tenenbaum, G. (2003). Critical elaboration and empirical investigation of the cusp catastrophe model: A lesson for practitioners. *Journal of Applied Sport Psychology*, 15(2), 144-159. https://doi.org/10.1080/10413200305393 (section 3)
- Underwood, B. J., & Keppel, G. (1962). One-trial learning? *Journal of Verbal Learning and Verbal Behavior*, 1(1), 1-13. https://doi.org/10.1016/S0022-5371(62)80013-9 (section 2)
- Schneider, M., & Hardy, I. (2013). Profiles of inconsistent knowledge in children's pathways of conceptual change. *Developmental Psychology*, 49(9), 1639-1649. https://doi.org/10.1037/a0030976 (section 1, on-age)
- Kainulainen, M., McMullen, J., & Lehtinen, E. (2017). Early developmental trajectories toward concepts of rational numbers. *Cognition and Instruction*, 35(1), 4-19. https://doi.org/10.1080/07370008.2016.1251287 (section 1, on-age)
- Edelsbrunner, P. A., Schalk, L., Schumacher, R., & Stern, E. (2018). Variable control and conceptual change: A large-scale quantitative study in elementary school. *Learning and Individual Differences*, 66, 38-53. https://doi.org/10.1016/j.lindif.2018.02.003 (section 1; preprint https://doi.org/10.31234/osf.io/escqa) Open preprint listed by OpenAlex on 23 Nov (PsyArXiv, osf.io/escqa); not fetched.
- Alibali, M. W. (1999). How children change their minds: Strategy change can be gradual or abrupt. *Developmental Psychology*, 35(1), 127-145. https://doi.org/10.1037/0012-1649.35.1.127 (section 1)
- Alibali, M. W., & Goldin-Meadow, S. (1993). Gesture-speech mismatch and mechanisms of learning: What the hands reveal about a child's state of mind. *Cognitive Psychology*, 25(4), 468-523. https://doi.org/10.1006/cogp.1993.1012 (section 1)
- Opfer, J. E., & Siegler, R. S. (2007). Representational change and children's numerical estimation. *Cognitive Psychology*, 55(3), 169-195. https://doi.org/10.1016/j.cogpsych.2006.09.002 (section 1; open copy on figshare) Open copy listed by OpenAlex on 23 Nov: KiltHub (Carnegie Mellon) repository, https://doi.org/10.1184/r1/6617924; not fetched.
- Straatemeier, M., van der Maas, H. L. J., & Jansen, B. R. J. (2008). Children's knowledge of the earth: A new methodological and statistical approach. *Journal of Experimental Child Psychology*, 100(4), 276-296. https://doi.org/10.1016/j.jecp.2008.03.004 (section 1)
- Stamovlasis, D., Vaiopoulou, J., Tsikalas, T., & Papageorgiou, G. (2023). A punctuated equilibrium model for conceptual change and the role of neo-Piagetian constructs. *Nonlinear Dynamics, Psychology, and Life Sciences*, 27, 291-317. (section 1; no DOI)
- Stamovlasis, D., & Gonida, S. N. (2018). Dynamic effects of performance-avoidance goal orientation on student achievement in language and mathematics. *Nonlinear Dynamics, Psychology, and Life Sciences*, 22, 335-358. (section 3; no DOI)
- Dawson-Tunik, T. L., Commons, M., Wilson, M., & Fischer, K. W. (2005). The shape of development. *European Journal of Developmental Psychology*, 2(2), 163-195. https://doi.org/10.1080/17405620544000011 (section 5)
- Hardy, L. (1996). Testing the predictions of the cusp catastrophe model of anxiety and performance. *The Sport Psychologist*, 10(2), 140-156. https://doi.org/10.1123/tsp.10.2.140 (section 3)

**Not articles.** Not found (David, 10 Nov): the Chelsea Diagnostic Mathematics Tests Teacher's Guide (1985) and Hart & Johnson (1983); the H1 pair keeps its current range. Not needed: the MCAS 2005 report (the 2006 alpha of .92 is inside the range) and Coe & Hodgen 2014 (low value).

