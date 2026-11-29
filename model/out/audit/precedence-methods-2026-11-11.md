# Precedence sweep: validating a generative learner simulator against published findings (11 Nov 2026)

Purpose: the `precedence` check of for a planned methods release. For each element
of the method, the closest prior work, what it already does, what is new here, and a verdict. The method was read from
this study's committed files only (PLAYBOOK.md §1, §4, §5; UNCERTAINTY-DESIGN.md; target_registry.py and the
targets.yaml header; target_grades.py; the docstrings of rival_coupling_cc.py, rival_coupling_fadeout.py,
rival_coupling_widebox.py and discrimination_v2.py; out/audit/age-match-rule-2026-11-09.md; CLAUDE.md "How a study is
expected to behave"). Nothing private was read.

## How the sweep was done, and its limits

- Web search (standard mode only) with generic method terms. No repository content, names or private details went
  into any query.
- Every DOI below was resolved against Crossref, OpenAlex or DataCite metadata (title, authors, venue, volume, pages
  checked against the citation). arXiv items are cited by their DataCite DOI (10.48550/arXiv.*).
- **Read level: ABSTRACT for every source except six.** Claims about what a source does rest on its abstract, its
  publisher or repository record, or search-returned summaries of the abstract: PMC, PubMed, arXiv, RePEc and several
  author sites do not resolve from this session's network. Six sources were read in **FULL TEXT** later on 11 Nov from
  copies David supplied (kept out of the repository): Navarro et al. 2004, Wagenmakers et al. 2004, Vernon et al. 2010,
  Xiao & Shen 2026 (arXiv v1), Stout et al. 2009 (the NIH author manuscript, so page numbers are manuscript pages) and
  Oberauer et al. 2018 (the **submitted version** from the UNSW repository, 155 pages, not the published article, so
  page numbers are manuscript pages and wording may differ from print). What each full text settled, with locators, is
  given in a "Full text (11 Nov)" paragraph under each element it bears on: Stout et al. and Xiao & Shen under 1 and 3,
  Oberauer et al. under 1–3, Vernon et al. under 5, Wagenmakers et al. and Navarro et al. under 6. The verdicts and
  claim lists mark what full text confirmed or changed. Before the release cites
  any other source for a detail beyond its abstract, that detail has to be checked in the full text.
- "No precedent found" means not found in the searches listed, not that none exists. A specialist in each field could
  overturn it.

## Element 1. A registry of literature-derived targets, with roles, mapping records and harness mismatch declarations

**Closest prior work**
- Grimm, V., Revilla, E., Berger, U., Jeltsch, F., Mooij, W. M., Railsback, S. F., Thulke, H.-H., Weiner, J.,
  Wiegand, T., & DeAngelis, D. L. (2005). Pattern-oriented modeling of agent-based complex systems: Lessons from
  ecology. *Science*, 310(5750), 987–991. https://doi.org/10.1126/science.1116681
- Kramer-Schadt, S., Revilla, E., Wiegand, T., & Grimm, V. (2007). Patterns for parameters in simulation models.
  *Ecological Modelling*, 204(3–4), 553–556. https://doi.org/10.1016/j.ecolmodel.2007.01.018
- Oberauer, K., Lewandowsky, S., Awh, E., Brown, G. D. A., Conway, A., Cowan, N., et al. (2018). Benchmarks for models
  of short-term and working memory. *Psychological Bulletin*, 144(9), 885–958. https://doi.org/10.1037/bul0000153
- Anderson, J. R., & Lebiere, C. (2003). The Newell Test for a theory of cognition. *Behavioral and Brain Sciences*,
  26(5), 587–601. https://doi.org/10.1017/S0140525X0300013X
- Hourdin, F., Mauritsen, T., Gettelman, A., Golaz, J.-C., et al. (2017). The art and science of climate model tuning.
  *Bulletin of the American Meteorological Society*, 98(3), 589–602. https://doi.org/10.1175/BAMS-D-15-00135.1
- Schmidt, G. A., Bader, D., Donner, L. J., Elsaesser, G. S., et al. (2017). Practice and philosophy of climate model
  tuning across six US modeling centers. *Geoscientific Model Development*, 10(9), 3207–3223.
  https://doi.org/10.5194/gmd-10-3207-2017
- Stout, N. K., Knudsen, A. B., Kong, C. Y., McMahon, P. M., & Gazelle, G. S. (2009). Calibration methods used in
  cancer simulation models and suggested reporting guidelines. *PharmacoEconomics*, 27(7), 533–545.
  https://doi.org/10.2165/11314830-000000000-00000
- Vanni, T., Karnon, J., Madan, J., White, R. G., et al. (2011). Calibrating models in economic evaluation: A
  seven-step approach. *PharmacoEconomics*, 29(1), 35–49. https://doi.org/10.2165/11584600-000000000-00000
- Eddy, D. M., Hollingworth, W., Caro, J. J., Tsevat, J., McDonald, K. M., & Wong, J. B. (2012). Model transparency
  and validation: A report of the ISPOR-SMDM Modeling Good Research Practices Task Force-7. *Value in Health*, 15(6),
  843–850. https://doi.org/10.1016/j.jval.2012.04.012
- Fagiolo, G., Moneta, A., & Windrum, P. (2007). A critical guide to empirical validation of agent-based models in
  economics: Methodologies, procedures, and open problems. *Computational Economics*, 30(3), 195–226.
  https://doi.org/10.1007/s10614-007-9104-4
- Simulated learners specifically: Käser, T., & Alexandron, G. (2024). Simulated learners in educational technology:
  A systematic literature review and a Turing-like test. *International Journal of Artificial Intelligence in
  Education*, 34, 545–585. https://doi.org/10.1007/s40593-023-00337-2 ; Aher, G., Arriaga, R. I., & Kalai, A. T.
  (2023). Using large language models to simulate multiple humans and replicate human subject studies. *ICML 2023*,
  PMLR 202, 337–371. https://doi.org/10.48550/arXiv.2208.10264 ; Xiao, B., & Shen, Q. (2026). Personality-driven
  student agent-based modeling in mathematics education: How well do student agents align with human learners?
  Preprint. https://doi.org/10.48550/arXiv.2603.21358

**What it already does.** POM validates a bottom-up model against several patterns from the literature at once and
uses them to filter parameter sets (Kramer-Schadt et al.: single patterns can be met by different models, not all at
once). Oberauer et al. curate a theory-neutral list of literature-derived benchmark findings for a whole field, with
selection criteria (reproducible, general across materials, theoretically informative), ratings on three levels, and
reference data sets. The Newell Test grades a whole architecture against a list of criteria. Climate tuning papers
call for documenting which targets were tuned to and which are left for evaluation, which is the tuned/held-out role
split. Health-model calibration guidance asks which targets were used and how (Stout et al. found target data named in
nearly all articles, fit metrics in 54%), and ISPOR-SMDM separates external and predictive validation from fitting.
Fagiolo et al. survey validation of ABMs against stylised facts. For simulated learners, Käser & Alexandron report that
almost half of 2010–2019 studies gave no evidence of validity; Aher et al. test LLM simulations against classic
published human findings; Xiao & Shen score LLM student agents against 13 published studies on 14 criteria
(Accurate / Partial / Not Met), the closest match to this release's framing.

**Full text (11 Nov) changes three of these descriptions.**
- *Stout et al.* (author manuscript, Figure 2 "Calibration Reporting Checklist", pp. 17–18; Table 1 glossary, p. 19).
  The checklist already asks, per calibration, for the **"corresponding model outputs"** of the target data (item 1),
  whether the target data **"span multiple years or ages"** (item 1), whether **uncertainty in target data** was
  incorporated in the acceptance criteria (item 4, yes/no plus details), and whether the **validation data were
  independent** of those used in calibration (item 6). So a target-to-output pairing, target uncertainty and
  tuned/held-out separation are all named as things to report. What the checklist does not ask for: a field-by-field
  match of the source's estimand to the output (population, instrument, timing, contrast, estimator), declared
  mismatches, or any check that the record agrees with the code. Its items are free-text or yes/no. The review figures
  quoted above (targets named in 95%, 83 of 87; fit metric in 54%, 47 of 87) are on manuscript p. 4, and model validity
  was mentioned in 52% (80 of 154) on p. 5.
- *Xiao & Shen* (arXiv v1, Table 1, p. 3; Appendix G, Tables 4–5, pp. 9–10; Limitations, p. 5). Thirteen studies in
  five research categories become 14 criteria. Each criterion is scored Accurate (1), Partial (0.5) or Not Met (0),
  "manually" by the authors, giving 10 of 14 (71.4%). For each study, Tables 4–5 give a verbal key finding, the sample
  size and the alignment score. There is no statistic on the agent side for each criterion, no mapping of population,
  age, instrument or contrast, and no declared mismatch. Sample size is listed but not used. The sources range from
  meta-analyses to upper-secondary and college samples, and agent age is not specified. Age comes up only after the
  fact, to explain a mismatch (extraversion matters more "in earlier schooling", p. 3). There is no tuned/held-out
  split, and no reliability or second-rater check of the scores. The authors themselves say the lack of a quantitative
  framework is "a key limitation" (p. 5). It remains the closest framing, but it is a qualitative checklist, not a
  mapping record.
- *Oberauer et al.* (submitted version, manuscript pp. 6–11): see element 2 for the ratings. For this element, two of
  its procedures come close. "Conditional benchmarks" (p. 7) state the measurement method a finding depends on, and ask
  modellers to apply that method to simulated data before comparing, which is a mapping step for a small set of
  measurement-laden benchmarks. Reference data sets are posted for each benchmark (p. 11). There is no per-benchmark
  record of estimand fields or mismatches, and no tuned/held-out split. The discussion (p. 81) points to Wills &
  Pothos's "irreversible" successes (parameters held constant across applications) as the way to stop refitting,
  which is a related idea, not a role split.

**What is new here.** No source found, including the three read in full, keeps a structured mapping record for each
target, from the source's estimand (population and age, unit, instrument and reliability, timing, contrast, controls,
estimator, observed or latent) to the simulator statistic. Nor does any declare each field-level mismatch with a
conversion or as a known mismatch, or have a checker that fails when the record, the band in the code, the role and
the fit records disagree. Stout et al.'s "corresponding model outputs" item is the nearest precedent: it is one
free-text field. The three-way role (tuned / held-out / diagnostic), set before any fit, with the scorer refusing to
count a tuned row for the change it was fitted to, sharpens the tuning/evaluation split of the climate and
health-model literature (Stout et al.'s item 6 included). It is not a new idea.

**Verdict: partly new, confirmed by full text, wording narrowed. Claim only** the machine-checked estimand-to-harness
mapping record for each target, with declared field-level mismatches, enforced against the code. Say that reporting a
target's corresponding model output, its uncertainty and whether validation data are independent is already asked for
by Stout et al.'s checklist. Cite POM, Oberauer et al. and the tuning literature for the registry and the roles. Cite
Aher et al., Xiao & Shen and Käser & Alexandron as prior validation of simulated humans and learners against
published findings. Describe Xiao & Shen accurately: a manual three-level agreement score per criterion, with no
statistic on the simulator side.

## Element 2. Evidence grading of each band clause by two blind graders from different model families, reconciled by rule

**Closest prior work**
- Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P., & Schünemann, H. J. (2008).
  GRADE: An emerging consensus on rating quality of evidence and strength of recommendations. *BMJ*, 336(7650),
  924–926. https://doi.org/10.1136/bmj.39489.470347.AD
- Guyatt, G. H., Oxman, A. D., Kunz, R., Woodcock, J., et al. (2011). GRADE guidelines: 8. Rating the quality of
  evidence—indirectness. *Journal of Clinical Epidemiology*, 64(12), 1303–1310.
  https://doi.org/10.1016/j.jclinepi.2011.04.014
- Buscemi, N., Hartling, L., Vandermeer, B., Tjosvold, L., & Klassen, T. P. (2006). Single data extraction generated
  more errors than double data extraction in systematic reviews. *Journal of Clinical Epidemiology*, 59(7), 697–703.
  https://doi.org/10.1016/j.jclinepi.2005.11.010
- Oberauer et al. (2018), above: benchmark ratings by consensus of authors from rival theoretical camps, supported by
  an expert survey.
- Verga, P., Hofstätter, S., Althammer, S., Su, Y., et al. (2024). Replacing judges with juries: Evaluating LLM
  generations with a panel of diverse models. Preprint. https://doi.org/10.48550/arXiv.2404.18796
- Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations.
  *NeurIPS 2024*. https://doi.org/10.48550/arXiv.2404.13076
- Oliveira dos Santos, A., Belo, V. S., Mota Machado, T., & Silva, E. S. (2025). Toward automating GRADE
  classification: A proof-of-concept evaluation of an artificial intelligence-based tool for semiautomated evidence
  quality rating in systematic reviews. *BMJ Evidence-Based Medicine*, 31, 36–45.
  https://doi.org/10.1136/bmjebm-2024-113123

**What it already does.** GRADE grades a body of evidence on four levels by explicit downgrade domains (imprecision,
indirectness, inconsistency, risk of bias, publication bias); the release's codes CI0, N, ID, AGE and FORK map closely
onto those domains, and AGE is GRADE's indirectness of population. Dual independent extraction with reconciliation is
standard systematic-review practice, and Buscemi et al. show why. Verga et al. pool judges from disjoint model families
to reduce intra-model bias; Panickssery et al. show self-preference in same-model judging, which is the rationale for
the cross-family rule. Oliveira dos Santos et al. report that AI-assisted GRADE rating agrees only moderately with
human raters (63.2%, kappa 0.44) and advise against full automation.

**Full text (11 Nov): Oberauer et al. rate priority, not evidence** (submitted version; manuscript p. 2 abstract;
pp. 5–9 Methods). A, B and C are **"priority for explanation"** levels, defined by breadth (p. 9). A is general
across paradigms and content domains and is to be addressed with high priority. B holds for a narrower set of tasks or
paradigms. C is specialised and diagnostic in a narrow domain, and also covers robust findings that qualify a more
general finding (for instance by an interaction) and novel findings whose "robustness or generality still need to be
ascertained" (p. 9). Robustness is mainly an entry criterion: published replications, preferably from different labs,
alongside generality and theoretical leverage (pp. 8–9). Only the C level carries some of it. The procedure (pp. 6–8)
runs as follows. A team chosen to span theoretical views, a "heuristic of inclusiveness" for candidates, then each
team member rated every candidate independently on a four-point scale (A, B, C, not a benchmark). Next came an online
survey of other researchers (81 of more than 200 invited replied; each saw a random 71 items, and items the team rated
inconsistently were shown to everyone). Final ratings were agreed by consensus at a follow-up workshop, with the survey
as "one piece of information" (p. 8). Survey results are in Appendix A (p. 84 on). Main and subordinate findings are
listed separately (p. 6), so a qualifying interaction can carry its own, usually lower, rating. That is the nearest
thing to clause-level rating found. So, compared with this release: the ratings are not evidence grades (no downgrade
domains, no CI or N rule); raters were not blind to each other at the final step; and reconciliation was by
discussion, not by a table. *Xiao & Shen* (Table 1, p. 3) grade the **agent's agreement** with each finding, not the
evidence behind it, with one manual rater.

**What is new here.** Not found elsewhere: grading each clause of a simulator target separately (direction, size,
no-effect, interaction, ordering), with the key only as firm as its weakest band clause; keeping the evidence grade
apart from band adequacy (whether the scored band excludes the null); a deterministic reconciliation table (one step
apart takes the weaker; contested against hazy is hazy; further apart is contested); and a timing rule (a grade written
after a model value was read is in force only with two blind grades). These are a GRADE adaptation to calibration
targets, not a new grading theory.

**Caveat the release must carry.** Both graders are models. Under CLAUDE.md's coded-construct rule, a grade with no
human reference sample is a descriptive label, and the only agreement evidence for AI-assisted GRADE found here is
moderate. The release cannot call the grades validated.

**Verdict: partly new, confirmed by full text (Oberauer et al., Xiao & Shen). Claim only** these: clause-level
grading of the evidence behind simulator targets, the separation of evidence grade from band adequacy, and the
rule-based reconciliation with its timing condition. Cite GRADE for the grading frame, dual extraction for the
two-grader design, and Verga et al. and Panickssery et al. for the cross-family requirement. Cite Oberauer et al. for
rating literature findings with raters drawn from rival camps, independent first ratings, an outside survey, and
separate ratings for qualifying (subordinate) findings. Do not claim the cross-family panel as new. Do not describe
Oberauer et al.'s A/B/C as evidence grades: they rank priority for explanation.

## Element 3. Age matching of targets, and the ladder (counted -> credited -> age-matched -> discriminating -> test-capable)

**Closest prior work**
- Guyatt et al. (2011), GRADE indirectness, above.
- Pearl, J., & Bareinboim, E. (2014). External validity: From do-calculus to transportability across populations.
  *Statistical Science*, 29(4), 579–595. https://doi.org/10.1214/14-STS486
- Tipton, E. (2013). Improving generalizations from experiments using propensity score subclassification. *Journal of
  Educational and Behavioral Statistics*, 38(3), 239–266. https://doi.org/10.3102/1076998612441947
- Dahabreh, I. J., & Hernán, M. A. (2019). Extending inferences from a randomized trial to a target population.
  *European Journal of Epidemiology*, 34(8), 719–722. https://doi.org/10.1007/s10654-019-00533-2
- Hill, C. J., Bloom, H. S., Black, A. R., & Lipsey, M. W. (2008). Empirical benchmarks for interpreting effect sizes
  in research. *Child Development Perspectives*, 2(3), 172–177. https://doi.org/10.1111/j.1750-8606.2008.00061.x
- Kraft, M. A. (2020). Interpreting effect sizes of education interventions. *Educational Researcher*, 49(4),
  241–253. https://doi.org/10.3102/0013189X20912798

**What it already does.** GRADE downgrades evidence from a different population. Transportability and
generalisation methods formalise when and how a source estimate carries to a new population. Hill et al. and Kraft
show that education effect sizes depend on study features such as grade, so a pooled estimate is not an on-age
estimate.

**Full text (11 Nov).** Three sources touch age without giving a rule. Stout et al.'s checklist asks whether target
data "span multiple years or ages" (author manuscript, Figure 2 item 1, p. 17): age is a descriptor to report, with no
matching rule. Oberauer et al. tabulate, for each benchmark, the studies that show it in children (with age ranges)
and in older adults (submitted version, Appendix D, manuscript p. 116 on; described on p. 15). They note that many
benchmarks are established "only in young adults" (p. 79). That is age as **generality evidence**, not a choice of the
on-age estimate. Xiao & Shen use age only after the fact, to explain a mismatch (arXiv v1, p. 3).

**What is new here.** Not found: a rule, fixed before any stratum is opened, for choosing the on-age estimate for a
simulator target (narrowest printed stratum inside the simulated ages, never chosen by value, ties pooled by inverse
variance, band rounded once and outward); and reporting the eligible-target funnel (held-out -> counted -> credited ->
age-matched -> discriminating -> test-capable) as a headline beside pass counts, so pruning toward report-only is
visible. Searched: "age matching simulation targets", "calibration target population mismatch", "simulated learner
validation age", and the transportability and GRADE indirectness literature.

**Verdict: partly new, confirmed by full text (Stout et al., Oberauer et al., Xiao & Shen). Claim only** the
pre-stated, value-blind stratum rule for simulator targets and the funnel as a reporting device. Cite GRADE
indirectness and transportability for the principle that off-population evidence is weaker. Cite Hill et al. and
Kraft for the age dependence of education effects. Cite Oberauer et al.'s Appendix D as prior work recording age
coverage for each benchmark, and Stout et al. for asking that the age span of target data be reported.

## Element 4. Discrimination audit: ablate each mechanism and check which targets it moves

**Closest prior work**
- Grimm et al. (2005) and Kramer-Schadt et al. (2007), above: patterns are chosen for their power to reject
  alternative submodels and parameter sets.
- Grimm, V., & Berger, U. (2016). Robustness analysis: Deconstructing computational models for ecological theory and
  applications. *Ecological Modelling*, 326, 162–167. https://doi.org/10.1016/j.ecolmodel.2015.07.018
- Pitt, M. A., Kim, W., Navarro, D. J., & Myung, J. I. (2006). Global model analysis by parameter space partitioning.
  *Psychological Review*, 113(1), 57–83. https://doi.org/10.1037/0033-295X.113.1.57
- Roberts, S., & Pashler, H. (2000). How persuasive is a good fit? A comment on theory testing. *Psychological
  Review*, 107(2), 358–367. https://doi.org/10.1037/0033-295X.107.2.358
- Platt, J. R. (1964). Strong inference. *Science*, 146(3642), 347–353. https://doi.org/10.1126/science.146.3642.347

**What it already does.** POM, robustness analysis and lesion studies in connectionist modelling remove or alter
model parts to see which outputs depend on them. Parameter space partitioning maps which qualitative patterns a model
can and cannot produce. Roberts & Pashler argue that a fit is persuasive only when the theory could have failed, which
is the rationale for a target that does not move under any ablation being uninformative.

**What is new here.** Only bookkeeping: the ablation result is written back into each target's record as a
`discriminating` field that the registry headline consumes, and the re-run checks that each ablation switch does only
what it says (the exact-zero coupling arm was found to remove lesson encoding as well). That check is good practice
and worth reporting, not a methods contribution.

**Verdict: established — cite** POM, Grimm & Berger, Pitt et al. and Roberts & Pashler. No novelty claim.

## Element 5. Two-tier uncertainty: validation core vs descriptive tier, implausibility cut, reliability widening, age transport widening

**Closest prior work**
- Craig, P. S., Goldstein, M., Seheult, A. H., & Smith, J. A. (1997). Pressure matching for hydrocarbon reservoirs: A
  case study in the use of Bayes linear strategies for large computer experiments. In *Case Studies in Bayesian
  Statistics* (Lecture Notes in Statistics 121, pp. 37–93). Springer. https://doi.org/10.1007/978-1-4612-2290-3_2
- Vernon, I., Goldstein, M., & Bower, R. G. (2010). Galaxy formation: A Bayesian uncertainty analysis. *Bayesian
  Analysis*, 5(4), 619–669. https://doi.org/10.1214/10-BA524
- Andrianakis, I., Vernon, I. R., McCreesh, N., McKinley, T. J., et al. (2015). Bayesian history matching of complex
  infectious disease models using emulation: A tutorial and a case study on HIV in Uganda. *PLoS Computational
  Biology*, 11(1). https://doi.org/10.1371/journal.pcbi.1003968
- Williamson, D., Goldstein, M., Allison, L., Blaker, A., Challenor, P., Jackson, L., & Yamazaki, K. (2013). History
  matching for exploring and reducing climate model parameter space using observations and a large perturbed physics
  ensemble. *Climate Dynamics*, 41(7–8), 1703–1729. https://doi.org/10.1007/s00382-013-1896-4
- Pukelsheim, F. (1994). The three sigma rule. *The American Statistician*, 48(2), 88–91.
  https://doi.org/10.1080/00031305.1994.10476030
- Kennedy, M. C., & O'Hagan, A. (2001). Bayesian calibration of computer models. *Journal of the Royal Statistical
  Society: Series B*, 63(3), 425–464. https://doi.org/10.1111/1467-9868.00294
- Brynjarsdóttir, J., & O'Hagan, A. (2014). Learning about physical parameters: The importance of model discrepancy.
  *Inverse Problems*, 30(11), 114007. https://doi.org/10.1088/0266-5611/30/11/114007
- Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of
  Psychology*, 15(1), 72–101. https://doi.org/10.2307/1412159 ; Schmidt, F. L., & Hunter, J. E. (2015). *Methods of
  meta-analysis: Correcting error and bias in research findings* (3rd ed.). SAGE. https://doi.org/10.4135/9781483398105
- Higgins, J. P. T., Thompson, S. G., & Spiegelhalter, D. J. (2009). A re-evaluation of random-effects meta-analysis.
  *Journal of the Royal Statistical Society: Series A*, 172(1), 137–159. https://doi.org/10.1111/j.1467-985X.2008.00552.x
- Gneiting, T., Balabdaoui, F., & Raftery, A. E. (2007). Probabilistic forecasts, calibration and sharpness.
  *Journal of the Royal Statistical Society: Series B*, 69(2), 243–268. https://doi.org/10.1111/j.1467-9868.2007.00587.x
- Wagenmakers, E.-J., Wetzels, R., Borsboom, D., van der Maas, H. L. J., & Kievit, R. A. (2012). An agenda for purely
  confirmatory research. *Perspectives on Psychological Science*, 7(6), 632–638. https://doi.org/10.1177/1745691612463078
- Schuemie, M. J., Ryan, P. B., DuMouchel, W., Suchard, M. A., & Madigan, D. (2014). Interpreting observational
  studies: Why empirical calibration is needed to correct p-values. *Statistics in Medicine*, 33(2), 209–218.
  https://doi.org/10.1002/sim.5925
- Guyatt et al. (2011), GRADE indirectness, and Pearl & Bareinboim (2014), above, for age transport.

**What it already does.** History matching with emulators, implausibility measures, a cut at 3 justified by
Pukelsheim's rule, iterative waves, and observation-error, discrepancy and emulator variances in the denominator are
all established (Craig, Vernon, Andrianakis, Williamson). Keeping model discrepancy apart from measurement error is
Kennedy & O'Hagan and Brynjarsdóttir & O'Hagan. Reliability widening is attenuation correction (Spearman; Schmidt &
Hunter). Adding between-study heterogeneity to a target is a random-effects prediction interval (Higgins et al.).
Held-out scoring by PIT, proper scores, calibration and sharpness is Gneiting et al. Quarantining exploratory fits from
confirmatory claims is Wagenmakers et al. Calibrating an uncertainty default empirically from known pairs has a
precedent in Schuemie et al.'s empirical null. Downweighting off-population evidence is GRADE indirectness.

**Full text (11 Nov): Vernon et al. 2010** (Bayesian Analysis 5(4); page numbers are journal pages).
- *Statistic.* The univariate implausibility for each output has the emulator variance, the model discrepancy
  variance and the observation-error variance in its denominator (eq. 12, §3.5, p. 634). The paper defines the maximum
  I_M (eq. 13, p. 634), the second and third maxima I_2M and I_3M (eqs. 14–15, p. 635) and a multivariate form
  (eq. 16, p. 635). The second and third maxima are used because they are "less sensitive" to one emulator being
  inaccurate (p. 635).
- *Cuts.* The 3σ (Pukelsheim) argument gives 3 (p. 634). In practice, wave 1 kept points with I_2M < 2.7 **and**
  I_3M < 2.3, cuts chosen from diagnostics and the share of space removed and described as less conservative than 3
  (§6.1, pp. 646–647). Table 3 (p. 650) gives the cuts by wave: I_2M 2.7 and I_3M 2.3 in waves 1–4, a multivariate cut
  of 26.75 (the 0.995 χ² quantile on 11 df) added at wave 3, and I_M < 3.2 added at wave 4. So the paper does not use
  "the third-largest above 3" nor "the largest above 3". UNCERTAINTY-DESIGN.md §3 used the third-largest at 3, §6 item
  4 a joint largest, and §7 item 3 (the version to build) the largest at 3 for each target. The release must cite
  Vernon et al. for the order-statistic family and state that its own choice (largest, cut 3) is stricter than their
  early waves and close to their wave-4 I_M cut of 3.2. It must not say Vernon et al. used a cut of 3.
- *Budget for each output.* Model discrepancy splits into three uncorrelated terms (eq. 19, §5.1, p. 642). Two of them,
  for inactive inputs and for the unknown dark-matter configuration, are estimated from extra model runs as sample
  variances (pp. 642–643). The third, structural discrepancy, is elicited from the expert as a covariance with
  parameter ranges (eqs. 20–21, p. 644). The elicitation used constructed ("fictitious") outputs (p. 645), and the
  ranges were carried as a sensitivity analysis: a point is ruled out only if it fails for every value in the range
  (pp. 644, 647, 650). Observation error has four named contributions (§5.2, p. 646). One of them, the normalisation
  error, allows for the local sample being an under- or over-populated part of the universe. That is a
  representativeness term, close in role to an age-transport term. Figure 4 (bottom panel) plots the SD of each
  contribution for each output. So **a budget of named additive variance terms for each output, including a
  representativeness term, is established**. What Vernon et al. do not have: terms derived from the reported
  properties of a published estimate (printed CI, instrument reliability, printed age strata, between-study τ²); a rule
  that each term is fixed before any model value is read; and a transport term computed from the source's own strata.

**What is new here.** The assembly for literature-derived summary-statistic targets: a budget for each target, its
terms derived from the reported properties of the published estimate and fixed blind before any model value is read
(the decomposition into named additive terms is Vernon et al.'s, not ours); an age-transport variance taken from the
source's printed age strata or, failing that, a default per metric family computed from pooled-versus-on-age pairs
(for tuned targets only); and a validation core whose entry needs four registered conditions (on-age, independent source, a statistic two
implemented rivals predict differently, a separability simulation at the source's real N), with every other fit
labelled "consistent with". No source found applies history matching to targets read off published education or
psychology findings with this bookkeeping. Searched: history matching in agent-based and individual-based models,
calibration target uncertainty, transport or generalisation variance in calibration, "validation core" or confirmatory
subset in simulator validation.

**Verdict: partly new, narrowed by full text (Vernon et al.). Claim only** these: a budget for each target whose terms
come from the reported properties of the published estimate and are fixed blind; an age-transport term taken from
the source's printed strata or a metric-family default; and the validation-core eligibility rule with the
descriptive-tier quarantine. Do not claim the per-output additive budget itself, or a term for an unrepresentative
observed sample, as new: Vernon et al. have both (eq. 19, §5.2). Everything else is established and must be cited,
not presented as design: implausibility and its maximum, second- and third-maximum forms, the 3σ argument,
discrepancy, sensitivity over elicited ranges, attenuation, prediction intervals, PIT and proper scores.

## Element 6. Frozen pre-registered refits of rival models, emulator screens, planted-point coverage, independent freeze hash checks

**Closest prior work**
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *PNAS*,
  115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114 ; Chambers, C. D. (2013). Registered Reports: A new
  publishing initiative at Cortex. *Cortex*, 49(3), 609–610. https://doi.org/10.1016/j.cortex.2012.12.016
- Lee, M. D., Criss, A. H., Devezer, B., Donkin, C., Etz, A., et al. (2019). Robust modeling in cognitive science.
  *Computational Brain & Behavior*, 2, 141–153. https://doi.org/10.1007/s42113-019-00029-y ; Crüwell, S., & Evans,
  N. J. (2021). Preregistration in diverse contexts: A preregistration template for the application of cognitive
  models. *Royal Society Open Science*, 8, 210155. https://doi.org/10.1098/rsos.210155
- Wagenmakers, E.-J., Ratcliff, R., Gomez, P., & Iverson, G. J. (2004). Assessing model mimicry using the parametric
  bootstrap. *Journal of Mathematical Psychology*, 48(1), 28–50. https://doi.org/10.1016/j.jmp.2003.11.004
- Navarro, D. J., Pitt, M. A., & Myung, I. J. (2004). Assessing the distinguishability of models and the
  informativeness of data. *Cognitive Psychology*, 49(1), 47–84. https://doi.org/10.1016/j.cogpsych.2003.11.001
- Axtell, R., Axelrod, R., Epstein, J. M., & Cohen, M. D. (1996). Aligning simulation models: A case study and
  results. *Computational and Mathematical Organization Theory*, 1(2), 123–141. https://doi.org/10.1007/BF01299065
- Bastos, L. S., & O'Hagan, A. (2009). Diagnostics for Gaussian process emulators. *Technometrics*, 51(4), 425–438.
  https://doi.org/10.1198/TECH.2009.08019
- Cook, S. R., Gelman, A., & Rubin, D. B. (2006). Validation of software for Bayesian models using posterior
  quantiles. *Journal of Computational and Graphical Statistics*, 15(3), 675–692. https://doi.org/10.1198/106186006X136976 ;
  Talts, S., Betancourt, M., Simpson, D., Vehtari, A., & Gelman, A. (2018). Validating Bayesian inference algorithms
  with simulation-based calibration. Preprint. https://doi.org/10.48550/arXiv.1804.06788
- Irving, G., & Holden, J. (2017). How blockchain-timestamped protocols could improve the trustworthiness of medical
  science. *F1000Research*, 5, 222 (v3). https://doi.org/10.12688/f1000research.8114.3 ; Mazor, M., Mazor, N., &
  Mukamel, R. (2017). Using experimental data as a voucher for study pre-registration. *bioRxiv* 213439.
  https://doi.org/10.1101/213439

**What it already does.** Preregistration and registered reports fix the analysis before the result; Lee et al. and
Crüwell & Evans carry this to cognitive models. Model mimicry and landscaping fit each model to data generated by the
other to ask whether a design can tell them apart, which is the separability question of rival_coupling_cc.py.
Docking aligns two simulators before comparing them. Bastos & O'Hagan validate emulators on held-back runs; SBC and
Cook et al. check that inference recovers planted values with correct coverage. Hashing or timestamping a frozen
protocol is proposed by Irving & Holden and Mazor et al.

**Full text (11 Nov): the two mimicry papers.**
- *Wagenmakers et al. 2004* (J. Math. Psych. 48; journal pages). The data-informed PBCM (§2, steps 1–5, pp. 29–30)
  fits both models to the observed data (with a nonparametric bootstrap for parameter uncertainty), generates data
  from each fitted model, and fits **both models to each generated set**. That is cross-fitting each model to data
  generated by the other, from parameters first fitted to the same data. It is the structure of the refit studies,
  where the rival is first fitted to the reference model's calibration rows and then entered in a separability test.
  The data-uninformed version samples parameters from broad prior ranges and is identified with landscaping (§3.4,
  p. 42). A **pre-stated verdict table** already exists: Williams's four outcomes (true model A; true model B; "neither
  model is true"; A and B "cannot be discriminated"), set by bootstrap boundaries (§2.3, p. 36). The authors add an
  "ambiguous" label for an observed difference that falls between both distributions, which "casts doubt on both
  models" (§2.4, p. 38). Fits use fixed starting values and parameters constrained to [0, 1] (p. 37). **Not found:** any
  outcome for a model that cannot be fitted within its parameter box, any test of optima near a box edge, or any rule
  for widening bounds. "Neither model is true" is a verdict on fit adequacy, not on how far the search went.
- *Navarro et al. 2004* (Cognitive Psychology 49; journal pages). Landscaping generates data from one model and fits
  every candidate to it, 1,000 times, with parameters drawn from the parameterisation-invariant reference prior the paper names (§3.2, §4.1, pp. 52–55). Each fit is
  "repeated 10 times … using different initial conditions to avoid suboptimal results" (p. 55). Bounds appear as part
  of a model's definition: a bounded variant of the sum-of-exponentials model is introduced because the unbounded
  variant inflates fit (§2.1, p. 49). Representativeness analysis (§5.1, pp. 62–63) asks whether an empirical fit falls
  inside a model's landscape. If not, the data are very unlikely to have come from that model. For the Rubin et al.
  data the finding is that "none of these models could plausibly have generated these data" (§7, p. 75). That is a
  model-adequacy verdict, close in spirit to "the rival cannot reproduce the rows", but it comes from a landscape, not
  from an optimisation box. **Not found:** reporting a failed optimisation as a result bounded by the search box, an
  edge-proximity test, or a widening rule.

**What is new here.** Cross-fitting a rival that was first fitted to the same rows is the data-informed PBCM, and a
pre-stated table of verdicts including "neither model" is Williams's. Neither is new. What neither mimicry paper has
is a fit failure reported as a **bounded-search verdict**: RIVAL-NOT-FITTABLE, stated as conditional on a declared box.
It comes with an edge-proximity test (an influential constant within 5% of a box edge), a pre-stated, source-first
widening rule with one extension allowed, and an "edge-fitted" qualifier when the chosen point still sits at the edge.
Applying all this to a learner simulator with history matching is an application.

**Verdict: established — cite** preregistration, mimicry (PBCM, with Williams's verdict table) and landscaping,
docking, emulator diagnostics, SBC and hash timestamping. **Partly new, confirmed by full text of both mimicry papers:**
reporting a refit failure as a bounded-search verdict with its edge test and pre-stated widening rule. It is a
reporting rule, not a method, and should be presented as such.

## Element 7. Detection floors, positivity checks, deranged family-matched controls

**Closest prior work**
- Wilson, R. C., & Collins, A. G. E. (2019). Ten simple rules for the computational modeling of behavioral data.
  *eLife*, 8, e49547. https://doi.org/10.7554/eLife.49547 (parameter and model recovery on simulated data)
- Talts et al. (2018) and Cook et al. (2006), above.
- Petersen, M. L., Porter, K. E., Gruber, S., Wang, Y., & van der Laan, M. J. (2012). Diagnosing and responding to
  violations in the positivity assumption. *Statistical Methods in Medical Research*, 21(1), 31–54.
  https://doi.org/10.1177/0962280210386207
- Lipsitch, M., Tchetgen Tchetgen, E., & Cohen, T. (2010). Negative controls: A tool for detecting confounding and
  bias in observational studies. *Epidemiology*, 21(3), 383–388. https://doi.org/10.1097/EDE.0b013e3181d61eeb
- Winkler, A. M., Ridgway, G. R., Webster, M. A., Smith, S. M., & Nichols, T. E. (2014). Permutation inference for
  the general linear model. *NeuroImage*, 92, 381–397. https://doi.org/10.1016/j.neuroimage.2014.01.060
- Schuemie et al. (2014), above.

**What it already does.** Planting a known effect in simulated data and checking recovery before reading real data is
standard (Wilson & Collins; SBC). Positivity diagnostics before fitting are standard in causal inference (Petersen et
al.). Negative controls are standard (Lipsitch et al.), and calibrating against an empirical null is Schuemie et al.
Permuting within exchangeability blocks, at the level the treatment was assigned, is Winkler et al.

**What is new here.** No methods paper was found that argues for derangements (permutations with no fixed point)
over ordinary permutations for controls, on the ground that an ordinary permutation leaves about 1/n of the real
pairing in place. Searched: "derangement permutation test", "permutation with no fixed points control", restricted
permutation tests. Derangements are a standard combinatorial object and restricted permutation sets are established,
so this is a practical rule, not a method. The same holds for "a control must perturb as much as the treatment".

**Verdict: established — cite** for detection floors, positivity and family-matched (blocked) controls. State the
derangement rule as programme practice with its rationale, not as a contribution.

## Claims the release can safely make as new (each with the qualifier shown)

1. A machine-checked mapping record for each target, from the literature source's estimand to the simulator
   statistic, with every field-level mismatch declared as a conversion or a known mismatch, enforced against the code
   (element 1). *Confirmed by full text, narrowed:* Stout et al.'s checklist already asks for each target's
   "corresponding model outputs", its uncertainty and whether validation data are independent, so claim the
   field-level record and its enforcement, not the reporting of a target-output pair.
2. Clause-level evidence grading of simulator targets that keeps the evidence grade apart from band adequacy, with a
   deterministic reconciliation table and a rule that a grade written after a model value was read needs two blind
   grades, adapted from GRADE (element 2). It must be described as model-graded with no human reference sample yet.
   *Confirmed by full text:* Oberauer et al.'s A/B/C are priority levels agreed by consensus, and Xiao & Shen score
   agreement, not evidence.
3. A value-blind, pre-stated rule for choosing the on-age stratum of a simulator target, and the eligible-target
   funnel (counted -> credited -> age-matched -> discriminating -> test-capable) as a reported headline (element 3).
   *Confirmed by full text:* Oberauer et al. tabulate age coverage and Stout et al. ask for the age span, but neither
   chooses an on-age estimate.
4. A blind uncertainty budget for each literature-derived target, its terms derived from the reported properties of
   the published estimate, including an age-transport term from printed strata or a metric-family default, and a
   validation core with four registered entry conditions and a quarantined descriptive tier (element 5). *Changed by
   full text:* the per-output additive budget and a term for an unrepresentative observed sample are Vernon et al.'s,
   so the claim is limited to how the terms are sourced and fixed, and to the validation core.
5. Reporting a failed rival refit as a bounded-search verdict (RIVAL-NOT-FITTABLE, conditional on a declared box),
   with an edge-proximity test and a pre-stated, source-first widening rule (element 6). *Confirmed by full text* of
   Wagenmakers et al. and Navarro et al.: neither has it. Present it as a reporting rule, not a method.

Wording to use: "to our knowledge, not previously combined for validating a simulator of learners against published
findings", never "first" or "novel method".

## Claims the release must not make as new

- Validating an agent-based or generative simulator against several literature patterns at once (POM; Fagiolo et al.;
  for simulated learners and LLM humans: Aher et al., Xiao & Shen, Käser & Alexandron).
- A curated, rated list of benchmark findings for a field, chosen by stated criteria (reproducible, general,
  theoretically informative), rated by a panel spanning rival camps with independent first ratings and an outside
  survey, with qualifying findings rated separately (Oberauer et al., full text; Newell Test).
- Recording each target's corresponding model output, whether target uncertainty entered acceptance, whether the
  target data span several ages, and whether validation data are independent of calibration data (Stout et al.'s
  checklist, full text).
- Scoring a simulator's agreement with each published finding on a three-level scale (Xiao & Shen, full text).
- Separating tuned from held-out targets (climate tuning; health-model calibration guidance, Stout et al.'s item 6;
  ISPOR-SMDM).
- Evidence grading by downgrade domains, including population indirectness (GRADE).
- Two independent graders reconciled by rule (dual extraction), or a cross-family judge panel against self-preference
  (Verga et al.; Panickssery et al.).
- Ablating mechanisms to see which outputs depend on them (POM, robustness analysis, lesion studies, PSP).
- History matching, implausibility (maximum, second- and third-maximum and multivariate forms), the 3σ argument for a
  cut, emulators, waves, model discrepancy (Craig, Vernon, Andrianakis, Williamson, Pukelsheim, Kennedy & O'Hagan).
  Do not say Vernon et al. cut at 3: their cuts were 2.7 and 2.3 on the second and third maxima, later 3.2 on the
  maximum (full text, Table 3).
- A budget of named, additive variance terms for each output, part estimated from extra model runs and part elicited
  over ranges with a sensitivity analysis, including a term for the observed sample being unrepresentative (Vernon
  et al., full text, §5).
- Reliability correction (Spearman; Schmidt & Hunter), heterogeneity in prediction intervals (Higgins et al.),
  transportability (Pearl & Bareinboim; Tipton; Dahabreh & Hernán).
- Calibration and sharpness, PIT, proper scores for held-out targets and flights (Gneiting et al.).
- Preregistration of model analyses, separability by cross-fitting rivals (including fitting the rival to the same
  rows first: the data-informed PBCM), a pre-stated table of verdicts including "neither model" and "cannot be
  discriminated" (Williams, via Wagenmakers et al.), multi-start fitting, docking, emulator validation, SBC coverage,
  hash-timestamped protocols (Nosek; Chambers; Lee; Crüwell & Evans; Wagenmakers et al.; Navarro et al.; Axtell et al.;
  Bastos & O'Hagan; Cook et al.; Talts et al.; Irving & Holden; Mazor et al.).
- Detection floors by planted effects, positivity checks, negative controls, blocked permutation, empirical null
  calibration (Wilson & Collins; Petersen et al.; Lipsitch et al.; Winkler et al.; Schuemie et al.).
- Any claim that the model-made evidence grades are validated: the only agreement evidence found for AI-assisted
  GRADE rating is moderate (Oliveira dos Santos et al., kappa 0.44), and CLAUDE.md requires a human reference sample.

## Owed before the release relies on this sweep

- No full-text reads remain owed. All six were received from David on 11 Nov and read (see the read-level note at the
  top): Navarro et al. 2004, Wagenmakers et al. 2004, Vernon et al. 2010, Xiao & Shen 2026, Stout et al. 2009 (author
  manuscript) and Oberauer et al. 2018 (submitted version). Before the release quotes Stout et al. or Oberauer et al.,
  check page numbers and wording against the published versions, since only manuscripts were read.
- A specialist check of "no precedent found" for elements 3 and 5 by someone who knows the simulation-calibration
  literature in health economics and epidemiology, where target-uncertainty weighting is common.
