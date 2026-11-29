# Updating a calibrated simulator: what other fields already do

A literature review for a team building an agent-based simulator of children's learning (cognition, memory,
motivation, self-concept) that is calibrated against published statistical targets and open datasets.
Compiled 2026-11-04.

## How to read the citations

Every DOI below was resolved against `api.crossref.org/works/<doi>` on 2026-11-04. The first author and the
title Crossref returned were checked against the reference. One candidate failed the check and was dropped:
10.1016/j.envsoft.2017.03.010 resolves to Sheikholeslami 2017 (progressive Latin hypercube sampling), not the
ABM-replication paper it was meant to be.

Each source has a **read level**:

- **FULL**: the full text was retrieved this session (Europe PMC). The passages cited here were read; the rest of
  the paper was not read end to end.
- **ABS**: the abstract was read this session (from Crossref).
- **SECONDARY**: the source was not read this session. The text states only the source's widely documented,
  central contribution, from prior knowledge. Check it against the source before anyone relies on a detail.

Standards with no DOI (ASME V&V 10/20/40, JCGM GUM/VIM) are cited by their designation and are SECONDARY.

---

## 1. Engineering and physics verification and validation (V&V)

**Sources**

- Oberkampf, W. L., & Roy, C. J. (2010). *Verification and Validation in Scientific Computing*. Cambridge
  University Press. doi:10.1017/CBO9780511760396 (ABS for the book description; SECONDARY for its content).
- Oberkampf & Trucano (2002), Verification and validation in computational fluid dynamics, *Prog. Aerospace
  Sci.* doi:10.1016/S0376-0421(02)00005-2 (SECONDARY).
- Roache (2002), Code verification by the method of manufactured solutions, *J. Fluids Eng.*
  doi:10.1115/1.1436090 (ABS; Crossref dates the record 2001).
- Salari & Knupp (2000), Code verification by the method of manufactured solutions, Sandia SAND2000-1444.
  doi:10.2172/759450 (SECONDARY).
- Roache (1994), A method for uniform reporting of grid refinement studies (the Grid Convergence Index).
  doi:10.1115/1.2910291 (ABS).
- Oberkampf & Barone (2006), Measures of agreement between computation and experiment: validation metrics,
  *J. Comput. Phys.* doi:10.1016/j.jcp.2006.03.037 (SECONDARY).
- Roy & Oberkampf (2011), A comprehensive framework for VVUQ in scientific computing, *CMAME*.
  doi:10.1016/j.cma.2011.03.016 (SECONDARY).
- Oberkampf, Pilch & Trucano (2007), Predictive Capability Maturity Model for computational modeling and
  simulation, Sandia report. doi:10.2172/976951 (SECONDARY).
- ASME V&V 10 (computational solid mechanics), V&V 20-2009 (CFD and heat transfer), V&V 40-2018 (credibility
  of models for medical devices) (SECONDARY; no DOI).

**Practice**

The field splits the work in three:

- **Verification** asks whether the equations are solved right. It is mathematics and needs no data.
- **Validation** asks whether these are the right equations for the intended use. It is a comparison with
  observations that were *not* used to fit the model.
- **Calibration** adjusts parameters to data. It is kept separate because a calibrated match is not evidence
  of validity.

Verification itself has two parts:

- **Code verification** compares the code with exact solutions. The method of manufactured solutions picks an
  analytic solution, derives the source term that makes it exact, and checks that the observed order of
  accuracy matches the theoretical order as the grid is refined. Roache's abstract describes this as producing
  "strong Code Verifications with a theorem-like quality and a clearly defined completion point".
- **Solution verification** estimates the numerical error of one particular run, for example by Richardson
  extrapolation or the GCI.

**Validation metrics** give a quantitative distance between a simulated and an observed quantity, each with
its own uncertainty:

- a confidence-interval metric (Oberkampf & Barone);
- an area metric between CDFs (Roy & Oberkampf);
- V&V 20's comparison error E = S − D, judged against a validation uncertainty that combines numerical, input
  and experimental uncertainty.

**V&V 40** makes the rigour risk-informed. One first states a *question of interest* and a *context of use*,
then sets credibility goals from model influence × decision consequence.

**PCMM** scores maturity levels 0–3 on six elements: representation and geometric fidelity, physics and
material model fidelity, code verification, solution verification, model validation, and UQ/sensitivity
analysis.

**Problem it solves**

It stops "it matches the data" from standing in for "it is correct". It locates error in the code, the
numerics or the physics. It ties how much checking is enough to the decision the model will support.

**Adaptation**

- **Manufactured cases.** Build a set of cases where an agent's behaviour has a closed form. Examples: noise
  switched off, exponential forgetting with a known half-life, a fixed practice schedule, a motivation process
  frozen at a constant. Assert that the simulator reproduces the analytic recall curve or learning curve.
- **Order of accuracy for a stochastic simulator.** The analogue of grid refinement is Monte Carlo
  convergence. With N simulated children, the standard error of a target statistic should fall as N^−1/2. A
  slope that departs from −1/2 signals dependence between agents, a seeding bug, or a statistic that is not a
  mean.
- **Solution verification.** Report, for every simulated statistic, its Monte Carlo error at the production N
  (the "ensemble variability" term in §2).
- **Context of use.** Write a V&V 40-style context-of-use sentence for each output, for example "used to rank
  two practice schedules by 1-week retention". Set the bar from that sentence.
- **Maturity table.** Keep a PCMM-like table per module (memory, motivation, self-concept) with code
  verification, solution verification, validation and SA as columns, so it is visible which modules are only
  calibrated.

---

## 2. Bayesian calibration with model discrepancy; history matching; emulators

**Sources**

- Kennedy, M. C., & O'Hagan, A. (2001). Bayesian calibration of computer models. *JRSS B*.
  doi:10.1111/1467-9868.00294 (ABS).
- Brynjarsdóttir & O'Hagan (2014), Learning about physical parameters: the importance of model discrepancy,
  *Inverse Problems*. doi:10.1088/0266-5611/30/11/114007 (SECONDARY).
- Bayarri et al. (2007), A framework for validation of computer models, *Technometrics*.
  doi:10.1198/004017007000000092 (SECONDARY).
- Higdon et al. (2008), Computer model calibration using high-dimensional output, *JASA*.
  doi:10.1198/016214507000000888 (SECONDARY).
- Sacks, Welch, Mitchell & Wynn (1989), Design and analysis of computer experiments, *Stat. Sci.*
  doi:10.1214/ss/1177012413 (ABS).
- Craig, Goldstein, Seheult & Smith (1997), Pressure matching for hydrocarbon reservoirs: a case study in the
  use of Bayes linear strategies for large computer experiments. doi:10.1007/978-1-4612-2290-3_2 (SECONDARY).
- Goldstein & Rougier (2006), Bayes linear calibrated prediction for complex systems, *JASA*.
  doi:10.1198/016214506000000203 (SECONDARY).
- Goldstein & Rougier (2009), Reified Bayesian modelling and inference for physical systems, *JSPI*.
  doi:10.1016/j.jspi.2008.07.019 (SECONDARY).
- Vernon, Goldstein & Bower (2010), Galaxy formation: a Bayesian uncertainty analysis, *Bayesian Analysis*.
  doi:10.1214/10-BA524 (ABS).
- Andrianakis et al. (2015), Bayesian history matching of complex infectious disease models using emulation:
  a tutorial and a case study on HIV in Uganda, *PLoS Comput. Biol.* doi:10.1371/journal.pcbi.1003968 (FULL).
- Williamson et al. (2013), History matching for exploring and reducing climate model parameter space using
  observations and a large perturbed physics ensemble, *Clim. Dyn.* doi:10.1007/s00382-013-1896-4 (SECONDARY).

**Practice**

*Kennedy & O'Hagan.* Observations are modelled as the simulator at the best input, plus a discrepancy function
δ(x), plus observation error. Gaussian-process priors are placed on the simulator (an emulator) and on δ, and
θ is calibrated with all uncertainties carried through. Their abstract describes ordinary practice as "ad hoc
fitting", followed by prediction "with the fitted input values".

*Brynjarsdóttir & O'Hagan.* Ignoring discrepancy biases the parameter estimates and makes them over-confident.
Even with a generic GP discrepancy, the physical parameters are recovered only when there is real prior
information about the form of δ.

*History matching (Craig, Goldstein and colleagues).* Instead of seeking the best θ, rule out the inputs that
cannot match. The implausibility of an input x is

I(x) = |z − E[f(x)]| / √(Var_emulator + Var_obs + Var_discrepancy [+ Var_ensemble]).

Inputs with I above a cutoff are discarded. Andrianakis et al. take the cutoff of 3 from Pukelsheim's
three-sigma rule. The process runs in **waves**: refit the emulator on the shrinking non-implausible space,
then add outputs that were too hard to emulate early. Andrianakis et al. note "often some of the outputs are
difficult to emulate in the first few waves".

Andrianakis et al. separate four uncertainty terms: observation uncertainty, **ensemble variability** (the
simulator is stochastic), model discrepancy, and emulator uncertainty. They give a diagnostic: "vary the size
of the model discrepancy to determine how large it would have to be to obtain a match: a very large model
discrepancy would suggest that the simulator is inadequate … and that further model development is required."
Vernon et al. apply the same approach to Galform, which has many inputs and is expensive to run. Williamson et
al. apply it to a climate model's perturbed-physics ensemble.

*Emulators.* Following Sacks et al., a GP (or another cheap statistical surrogate) is fitted to a designed set
of runs, with uncertainty on its predictions.

**Problem it solves**

- It keeps "the model is structurally wrong" from being absorbed into parameters.
- It handles expensive stochastic simulators with many inputs.
- It returns a *set* of acceptable inputs, or the empty set, rather than one best fit. An empty
  non-implausible space is an informative result: no setting reproduces the targets within the stated
  uncertainties.

**Adaptation**

- **Implausibility as the default fitting step.** For each target, carry four variances: the source's
  sampling SE (observation); the simulator's Monte Carlo variance at the production N (ensemble); a
  *declared* discrepancy written down before fitting; and the emulator's variance.
- **Waves by module.** Start with targets the simulator emulates well, such as forgetting curves and
  spacing-effect sizes. Add motivation and self-concept targets in later waves.
- **Discrepancy-inflation test.** When a target cannot be matched, increase that target's discrepancy until a
  match appears. Record the size it needed. That size is the evidence for a form or theory problem (§10)
  rather than a parameter problem.
- **Empty space.** If the non-implausible space is empty, stop tuning parameters. That is the exit to
  structural revision.

---

## 3. Climate model tuning practice

**Sources**

- Hourdin et al. (2017), The art and science of climate model tuning, *BAMS*.
  doi:10.1175/BAMS-D-15-00135.1 (ABS).
- Mauritsen et al. (2012), Tuning the climate of a global model, *JAMES*. doi:10.1029/2012MS000154 (ABS).
- Schmidt et al. (2017), Practice and philosophy of climate model tuning across six US modeling centers,
  *GMD*. doi:10.5194/gmd-10-3207-2017 (ABS).
- Golaz, Horowitz & Levy (2013), Cloud tuning in a coupled climate model: impact on 20th century warming,
  *GRL*. doi:10.1002/grl.50232 (ABS).
- Baker et al. (2015), A new ensemble-based consistency test for the Community Earth System Model (pyCECT
  v1.0), *GMD*. doi:10.5194/gmd-8-2829-2015 (ABS).

**Practice**

*What is tuned.* Mauritsen et al. tune uncertain, "or even non-observable", parameters of unresolved processes
toward a few observables. They name the top-of-atmosphere radiation balance, the global mean temperature, sea
ice, clouds and wind fields, and describe how MPI-ESM closed its radiation balance.

*Why it matters.* Hourdin et al. argue that tuning is an essential part of modelling that is "probably not
advertised enough", and that it raises questions about whether tuning constrains the model's results.

*Documentation.* Schmidt et al. say the targets and the reasons for them must be made transparent, "to
avoiding possible misattributions of skillful predictions to data accommodation".

*Compensating errors.* Golaz et al. built two alternative configurations that reach the same radiation balance
through different plausible cloud parameters. Their present-day climates were "nearly indistinguishable", yet
their aerosol indirect effects differed by up to 1.2 W m⁻², which gave different 20th-century warming.

*Regression control.* Baker et al. use an ensemble to describe the model's natural variability. A new build is
then tested for whether it is statistically distinguishable from that ensemble.

**Problem it solves**

It makes tuning visible as a scientific choice. It separates targets that were tuned to from targets that were
held out, so a held-out target can count as evidence. It detects when one error is hiding another. It catches
changes that have nothing to do with science: compilers, refactors, seeds.

**Adaptation**

- **Tuning register.** Keep a register listing, for every parameter, the targets it was tuned to. Every target
  is tagged `tuned`, `held-out` or `diagnostic`. Only `held-out` targets may be cited as validation.
- **Rival configurations.** Before freezing a release, find at least two well-separated parameter sets that
  both pass (from the history-matching space, §2). Run both on the *decision* outputs. If they disagree on the
  decision, report that the model is equifinal on it, as Golaz did.
- **Consistency test.** Adopt a pyCECT-style ensemble consistency test as a CI check. A code change that is
  meant to be behaviour-neutral must not move the output distribution beyond its ensemble spread.

---

## 4. Ecology: pattern-oriented modelling, ODD, TRACE, evaludation

**Sources**

- Grimm et al. (2005), Pattern-oriented modeling of agent-based complex systems: lessons from ecology,
  *Science*. doi:10.1126/science.1116681 (ABS).
- Railsback, S. F., & Grimm, V. *Agent-Based and Individual-Based Modeling: A Practical Introduction*.
  Princeton University Press, 2012; 2nd ed. 2019 (SECONDARY; no DOI checked).
- ODD:
  - Grimm et al. (2006), A standard protocol for describing individual-based and agent-based models, *Ecol.
    Model.* doi:10.1016/j.ecolmodel.2006.04.023.
  - Grimm et al. (2010), The ODD protocol: a review and first update. doi:10.1016/j.ecolmodel.2010.08.019.
  - Grimm et al. (2020), The ODD protocol … a second update, *JASSS*. doi:10.18564/jasss.4259.
  - All SECONDARY.
- TRACE:
  - Schmolke et al. (2010), Ecological models supporting environmental decision making: a strategy for the
    future, *TREE*. doi:10.1016/j.tree.2010.05.001.
  - Grimm et al. (2014), Towards better modelling and decision support: documenting model development,
    testing, and analysis using TRACE, *Ecol. Model.* doi:10.1016/j.ecolmodel.2014.01.018.
  - Both SECONDARY.
- Augusiak, Van den Brink & Grimm (2014), Merging validation and evaluation of ecological models to
  'evaludation', *Ecol. Model.* doi:10.1016/j.ecolmodel.2013.11.009 (SECONDARY).

**Practice**

*Pattern-oriented modelling (POM).* Use several patterns, observed at different scales and levels of
organisation, as filters:

- to decide the model's structure (what must be in it for the patterns to appear);
- to reject submodels (rival theories of agent behaviour);
- to narrow parameters (inverse modelling).

No single pattern constrains much. Several weak patterns together do.

*ODD* (Overview, Design concepts, Details) is a fixed template for describing a model.

*TRACE* is a documentation template that runs from problem formulation to output corroboration.

*Evaludation* (Augusiak et al.) replaces the one word "validation" with six elements, each with its own
evidence: data evaluation, conceptual model evaluation, implementation verification, model output
verification, model analysis, and model output corroboration.

**Problem it solves**

- POM addresses equifinality and overfitting in ABMs that have many free parameters.
- ODD and TRACE address models that cannot be reproduced or audited.
- Evaludation addresses the ambiguity of "validated".

**Adaptation**

- **Pattern list.** Classify every target as a *pattern* with its level: individual child (a learning curve,
  a forgetting curve), classroom or cohort (a distribution of gains), or population (achievement gaps,
  fade-out of intervention effects). Require each submodel to be tested against patterns from at least two
  levels.
- **Rival submodels by POM.** For example, for motivation: expectancy-value updating, a self-efficacy feedback
  loop, a no-motivation null. Each is run against the same pattern set. A submodel is kept only if it
  reproduces a pattern its rivals cannot.
- **ODD description.** Maintain an ODD description as the single specification of the model.
- **TRACE document.** Maintain a TRACE document whose six evaludation sections map onto the stage model
  (§11). Data evaluation corresponds to the target ledger; implementation verification to the manufactured
  cases; model output corroboration to the held-out targets.

---

## 5. Economics: calibration versus estimation; indirect inference; simulated moments

**Sources**

- Kydland & Prescott (1982), Time to build and aggregate fluctuations, *Econometrica*.
  doi:10.2307/1913386 (SECONDARY).
- Kydland & Prescott (1996), The computational experiment: an econometric tool, *JEP*.
  doi:10.1257/jep.10.1.69 (ABS).
- Hansen & Heckman (1996), The empirical foundations of calibration, *JEP*. doi:10.1257/jep.10.1.87 (ABS).
- Gourieroux, Monfort & Renault (1993), Indirect inference, *J. Appl. Econometrics*.
  doi:10.1002/jae.3950080507 (SECONDARY).
- McFadden (1989), A method of simulated moments for estimation of discrete response models without
  numerical integration, *Econometrica*. doi:10.2307/1913621 (SECONDARY).
- Pakes & Pollard (1989), Simulation and the asymptotics of optimization estimators, *Econometrica*.
  doi:10.2307/1913622 (SECONDARY).
- Andrews, Gentzkow & Shapiro (2017), Measuring the sensitivity of parameter estimates to estimation moments,
  *QJE*. doi:10.1093/qje/qjx023 (ABS).
- Canova & Sala (2009), Back to square one: identification issues in DSGE models, *J. Monetary Econ.*
  doi:10.1016/j.jmoneco.2009.03.014 (SECONDARY).

**Practice**

*Calibration in Kydland & Prescott's sense.* Parameters are set from outside evidence (micro estimates,
long-run averages). The model is then judged on other moments. Their 1996 essay specifies the steps of a
"computational experiment" addressed to "some well-posed quantitative question".

*Hansen & Heckman's critique.* They "question that there is a ready supply of micro estimates", ask that
"measures of parameter uncertainty and specification sensitivity should be routinely reported", and propose
that calibration should signal "gaps in knowledge".

*Estimation by simulation.*

- The simulated method of moments (McFadden; asymptotics in Pakes & Pollard) chooses θ to bring simulated
  moments close to data moments under a weighting matrix.
- Indirect inference (Gourieroux et al.) matches the parameters of an *auxiliary* model fitted to both the
  real and the simulated data.

*Moment selection and identification.* Andrews et al. give a cheap local measure of which moments drive which
parameter estimates, so readers can see how a violated assumption would move the results. Canova & Sala show
that DSGE parameters are often weakly or partially identified by the moments used.

**Problem it solves**

It makes the fitted-versus-imported distinction explicit. It gives a formal estimator, with standard errors,
for simulators that have no likelihood. It exposes which targets actually pin which parameters.

**Adaptation**

- **Provenance of each parameter.** Every parameter is `imported` (from a cited estimate, with its own SE),
  `fitted` (to named targets), or `free` (not identified; reported as such). Never `fitted` and `imported`
  at once.
- **Moment sensitivity.** After fitting, compute an Andrews-Gentzkow-Shapiro-style sensitivity matrix
  (parameter × target). It shows which target a given parameter really answers to, and which targets do no
  work and are candidates for pruning (§10).
- **Auxiliary models.** Where a source reports regression coefficients rather than raw moments, for example
  "prior achievement predicts gains with β = …", use indirect inference. Run the *same* regression, with the
  same covariates and the same sample restrictions, on simulated children.

---

## 6. Metrology: define the measurand before measuring

**Sources**

- JCGM 100:2008, *Evaluation of measurement data: Guide to the expression of uncertainty in measurement*
  (GUM), BIPM. doi:10.59161/JCGM100-2008E (resolves in Crossref to BIPM, 2008; the record has no personal
  author) (SECONDARY).
- JCGM 200:2012, *International vocabulary of metrology* (VIM), 3rd ed. (SECONDARY).
- Lundberg, Johnson & Stewart (2021), What is your estimand? Defining the target quantity connects statistical
  evidence to theory, *ASR*. doi:10.1177/00031224211004187 (ABS).

**Practice**

*The GUM.* A measurement begins by specifying the measurand, the method and the procedure. An uncertainty
budget then lists every input quantity, its standard uncertainty (Type A from statistics, Type B from other
information) and its sensitivity coefficient, and combines them into a combined and an expanded uncertainty.

*The VIM.*

- The measurand is "the quantity intended to be measured".
- *Definitional uncertainty* is the floor that comes from an incompletely defined measurand.
- *Metrological traceability* means the result is related to a reference through a documented, unbroken chain
  of calibrations, each contributing uncertainty.

*Lundberg et al.* make the same point for social science. State a theoretical estimand "outside of any
statistical model", link it to an empirical estimand under identification assumptions, and then learn from the
data.

**Problem it solves**

It prevents a well-computed number for the wrong quantity, and it makes an uncertainty claim auditable term by
term.

**Adaptation**

The calibration harness is a measuring instrument, and each target is a measurand. **Harness estimand = source
estimand** means that each target record states the following, copied from the source:

- the population (age or grade band, country, selection);
- the unit (child, classroom);
- the instrument and its scale (raw score, IRT theta, standardised d, proportion correct);
- the timing (lag since intervention, test delay);
- the contrast (versus which comparison);
- the estimator (mean difference, regression β with covariates, correlation, ICC).

The harness computes *that* quantity from simulated children, not a convenient neighbour. For example, a
d against an active control at a 1-week delay is not a d against no-treatment at an immediate test.

Each target then gets an uncertainty budget:

- the source SE (Type A);
- definitional uncertainty for each mismatch the harness cannot remove (Type B, declared);
- the simulator's Monte Carlo error;
- the reference instrument's reliability, which caps the attainable correlation.

The traceability chain is target → table or page in the source → harness function → commit. A broken link
means "untraceable", not "matched".

---

## 7. Sensitivity analysis, identifiability, equifinality

**Sources**

- Saltelli et al. (2008), *Global Sensitivity Analysis: The Primer*, Wiley. doi:10.1002/9780470725184
  (SECONDARY; Crossref gives 2007).
- Saltelli et al. (2019), Why so many published sensitivity analyses are false, *Env. Model. Softw.*
  doi:10.1016/j.envsoft.2019.01.012 (SECONDARY).
- Morris (1991), Factorial sampling plans for preliminary computational experiments, *Technometrics*.
  doi:10.1080/00401706.1991.10484804 (SECONDARY).
- Sobol′ (2001), Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates.
  doi:10.1016/S0378-4754(00)00270-6 (SECONDARY).
- Raue et al. (2009), Structural and practical identifiability analysis of partially observed dynamical models
  by exploiting the profile likelihood, *Bioinformatics*. doi:10.1093/bioinformatics/btp358 (ABS).
- Gutenkunst et al. (2007), Universally sloppy parameter sensitivities in systems biology models, *PLoS
  Comput. Biol.* doi:10.1371/journal.pcbi.0030189 (FULL).
- Transtrum et al. (2015), Perspective: sloppiness and emergent theories…, *J. Chem. Phys.*
  doi:10.1063/1.4923066 (ABS).
- Transtrum & Qiu (2014), Model reduction by manifold boundaries, *PRL*. doi:10.1103/PhysRevLett.113.098701
  (SECONDARY).
- Beven (2006), A manifesto for the equifinality thesis, *J. Hydrol.* doi:10.1016/j.jhydrol.2005.07.007
  (SECONDARY).
- Beven & Binley (1992), The future of distributed models: model calibration and uncertainty prediction
  (GLUE), *Hydrol. Process.* doi:10.1002/hyp.3360060305 (ABS).

**Practice**

*Global sensitivity analysis.*

- Morris screening computes elementary effects. Their mean (or mean absolute value) and SD flag influential
  and interacting inputs cheaply.
- Sobol′ indices split the output variance into first-order and total effects.
- Saltelli et al. (2019) criticise the one-at-a-time analyses common in published work.

*Identifiability.* The profile likelihood detects *structural* non-identifiability (functionally related
parameters) and *practical* non-identifiability (data too limited). Gutenkunst et al. found that "every model
we examine has a sloppy spectrum of sensitivities": the eigenvalues are spread over many decades, so only a
few parameter combinations are constrained. Transtrum et al. use manifold boundaries to reduce sloppy models to
simpler effective ones.

*Equifinality.* Beven argues that many model structures and parameter sets can be equally acceptable. GLUE
keeps multiple behavioural parameter sets weighted by a likelihood measure. The 1992 abstract states that
"different sets of values may be equally likely as simulators".

**Problem it solves**

It identifies which parameters matter, which can be learned from these targets, and which are pinned only by
the prior or by the optimiser's starting point.

**Adaptation**

1. Run Morris on all parameters against all targets. Drop parameters with negligible effect from fitting:
   fix them and record them as `free`.
2. Run Sobol′ on the survivors.
3. Profile each fitted parameter over its implausibility or loss. A flat profile is reported as
   unidentified, never as a point estimate.
4. Compute the eigen-spectrum of the target Jacobian. Stiff directions are what the targets constrain. Sloppy
   directions are candidates for reparameterisation or removal (§10).

---

## 8. Agent-based models in social science and epidemiology: validation, docking, reproducibility

**Sources**

- Axtell, Axelrod, Epstein & Cohen (1996), Aligning simulation models: a case study and results, *Comput.
  Math. Organ. Theory*. doi:10.1007/BF01299065 (SECONDARY).
- Wilensky & Rand (2007), Making models match: replicating an agent-based model, *JASSS* 10(4):2,
  https://www.jasss.org/10/4/2.html (SECONDARY; no DOI checked).
- Fagiolo, Moneta & Windrum (2007), A critical guide to empirical validation of agent-based models in
  economics, *Comput. Econ.* doi:10.1007/s10614-007-9104-4 (SECONDARY).
- Hazelbag et al. (2020), Calibration of individual-based models to epidemiological data: a systematic review,
  *PLoS Comput. Biol.* doi:10.1371/journal.pcbi.1007893 (FULL).
- McCulloch et al. (2022), Calibrating agent-based models using uncertainty quantification methods, *JASSS*.
  doi:10.18564/jasss.4791 (SECONDARY).
- Thiele, Kurth & Grimm (2014), Facilitating parameter estimation and sensitivity analysis of agent-based
  models: a cookbook using NetLogo and R, *JASSS*. doi:10.18564/jasss.2503 (SECONDARY).
- Hartig et al. (2011), Statistical inference for stochastic simulation models: theory and application, *Ecol.
  Lett.* doi:10.1111/j.1461-0248.2011.01640.x (SECONDARY).
- van der Vaart et al. (2015), Calibration and evaluation of individual-based models using Approximate
  Bayesian Computation, *Ecol. Model.* doi:10.1016/j.ecolmodel.2015.05.020 (SECONDARY).

**Practice**

*Docking (Axtell et al.).* Two independently built models are aligned to see whether they produce the same
results. The paper distinguishes levels of equivalence: numerical identity, distributional equivalence and
relational equivalence. Wilensky & Rand report how hard replication from a published description is.

*Calibration reporting (Hazelbag et al.).* The review of 84 articles found poor reporting:

- only 14 (17%) gave a rationale for their calibration method;
- "model validation was reported in 31 (37%) articles";
- the number of target statistics was explicitly stated in 3 (3%);
- most articles presented a single best parameter combination rather than parameter distributions.

*Likelihood-free inference* (Hartig et al.; van der Vaart et al.): summary statistics, synthetic likelihood
and ABC.

**Problem it solves**

Docking separates conceptual-model errors from implementation errors. The reporting standards let others
reproduce the calibration, not only the model.

**Adaptation**

- **Docking.** Have a second implementation of each core submodel (memory, motivation) written from the ODD
  text alone, by someone who did not write the first. Dock the two at the distributional-equivalence level:
  run the same seeds and inputs, then compare the output distributions with a two-sample test sized to the
  Monte Carlo error.
- **Calibration report.** Report, as Hazelbag et al. found missing: the number of targets, the number of
  fitted parameters, the search method and its rationale, the goodness-of-fit measure and its weights, the
  simulated population size, and the distribution of accepted parameters rather than a single best set.

---

## 9. Cognitive modelling: parameter and model recovery, falsification, predictive checks

**Sources**

- Wilson & Collins (2019), Ten simple rules for the computational modeling of behavioral data, *eLife*.
  doi:10.7554/eLife.49547 (FULL).
- Palminteri, Wyart & Koechlin (2017), The importance of falsification in computational cognitive modeling,
  *TICS*. doi:10.1016/j.tics.2017.03.011 (SECONDARY).
- Roberts & Pashler (2000), How persuasive is a good fit?, *Psych. Rev.* doi:10.1037/0033-295X.107.2.358
  (SECONDARY).
- Pitt & Myung (2002), When a good fit can be bad, *TICS*. doi:10.1016/S1364-6613(02)01964-2 (SECONDARY).
- Lee et al. (2019), Robust modeling in cognitive science, *Comput. Brain Behav.*
  doi:10.1007/s42113-019-00029-y (SECONDARY).
- Schad, Betancourt & Vasishth (2021), Toward a principled Bayesian workflow in cognitive science, *Psych.
  Methods*. doi:10.1037/met0000275 (SECONDARY).
- Gabry et al. (2019), Visualization in Bayesian workflow, *JRSS A*. doi:10.1111/rssa.12378 (ABS).
- Guest & Martin (2021), How computational modeling can force theory building in psychological science,
  *Persp. Psych. Sci.* doi:10.1177/1745691620970585 (ABS).
- van Rooij & Blokpoel (2020), Formalizing verbal theories, *Social Psychology*.
  doi:10.1027/1864-9335/a000428 (ABS).
- Platt (1964), Strong inference, *Science*. doi:10.1126/science.146.3642.347 (SECONDARY).

**Practice**

*Wilson & Collins.* The rules run in order:

- design a good experiment;
- design good models;
- "simulate, simulate, simulate!";
- fit the parameters;
- "check that you can recover your parameters";
- "can you arbitrate between different models?";
- run the experiment and analyse the actual data;
- "validate (at least) the winning model";
- analyse the winning model;
- report.

They state: "just as parameter fitting should be validated by parameter recovery on simulated data, so model
comparison should be validated by model recovery on simulated data". A confusion matrix with large
off-diagonal entries means a model-recovery problem. They also note that all the earlier steps measure only
*relative* goodness of fit.

*Palminteri et al.* argue that a model that wins on fit must also be falsifiable: simulated from its fitted
parameters, it has to reproduce the behavioural signatures that distinguish it from its rivals.

*Roberts & Pashler.* A good fit persuades only if the model could have failed to fit.

*Pitt & Myung.* Flexibility inflates fit, so judge models on generalisability.

*Prior and posterior predictive checks* (Gabry; Schad et al.):

- simulate from the prior before seeing the data, to check the prior implies plausible behaviour;
- check computation, for example with simulation-based calibration;
- check the posterior predictive against the data.

*Theory to algorithm.* Guest & Martin and van Rooij & Blokpoel treat formalisation as forcing verbal theory to
be specified, and describe how that is done.

*Platt.* Generate multiple hypotheses, then design the crucial observation that separates them.

**Problem it solves**

It catches mechanisms that cannot be told apart, parameters that cannot be recovered, models that fit but do
not generate the phenomenon, and theories too vague to implement.

**Adaptation**

Run the following for every new mechanism:

1. **Theory → algorithm.** Write a one-page formalisation: state variables, update rule, inputs, outputs, and
   the qualitative signature the theory predicts. Do this before writing code.
2. **Prior predictive.** Simulate across the declared parameter ranges. If the declared ranges cannot produce
   the target pattern, the problem is the form, not the parameters.
3. **Parameter recovery.** Plant known parameters, simulate a synthetic corpus shaped like the real source (its
   N, number of time points and instrument noise), refit, and plot true against recovered.
4. **Model recovery.** Simulate from each rival and fit all rivals. Proceed only if the confusion matrix is
   close to diagonal *at the source's sample size*.
5. **Falsification.** Check that the winning mechanism reproduces the signature that the losing ones cannot.

This is the "detection floor" rule already in the programme's CLAUDE.md, generalised from a single statistic
to a whole mechanism.

---

## 10. Supporting practice for the remaining playbook steps

**Sources**

- Kanewala & Bieman (2014), Testing scientific software: a systematic literature review, *Inf. Softw. Technol.*
  doi:10.1016/j.infsof.2014.05.006 (SECONDARY).
- Chen et al. (2018), Metamorphic testing: a review of challenges and opportunities, *ACM CSUR*.
  doi:10.1145/3143561 (ABS).
- Hill, Bloom, Black & Lipsey (2008), Empirical benchmarks for interpreting effect sizes in research, *Child
  Dev. Persp.* doi:10.1111/j.1750-8606.2008.00061.x (ABS).
- Bailey, Duncan, Cunha, Foorman & Yeager (2020), Persistence and fade-out of educational-intervention
  effects, *PSPI*. doi:10.1177/1529100620915848 (ABS).
- Frank et al. (2017), Wordbank: an open repository for developmental vocabulary data, *J. Child Lang.*
  doi:10.1017/S0305000916000209 (ABS; Crossref dates the record 2016).
- Wilkinson et al. (2016), The FAIR guiding principles…, *Sci. Data*. doi:10.1038/sdata.2016.18 (ABS).

**Metamorphic testing (code verification without an oracle)**

Most of the simulator has no analytic solution. Metamorphic relations are "necessary properties of the target
function … in relation to multiple inputs and their expected outputs" (Chen et al.). For a learning simulator:

- doubling practice never lowers expected retention;
- relabelling children leaves cohort statistics unchanged;
- setting the motivation effect to zero makes motivation targets independent of ability;
- shifting all ages by a constant shifts age-indexed outputs accordingly.

These are the code tests for the parts the manufactured cases (§1) cannot reach.

**Target benchmarks for children's learning**

- *Hill et al.* Effect sizes must be read against empirical benchmarks: normative annual growth, policy-relevant
  gaps, and the effects of similar interventions. Normative growth curves are themselves usable targets of the
  *function* type.
- *Bailey et al.* Fade-out "is widespread and often coexists with persistence" and "is a substantive
  phenomenon, not merely a measurement artifact". Persistence depends on the skills targeted, the context and
  complementarities. This is a time-indexed pattern the simulator must reproduce, not average away.

**Datasets**

- *Wordbank* archives MacArthur-Bates CDI vocabulary data across languages and labs, with growth trajectories
  for individual children and words. It is an open source of distribution and function targets for early
  vocabulary.
- *FAIR* gives the checklist for whether a candidate dataset is findable, accessible, interoperable and
  reusable.

Other candidate sources were not reviewed here: PSLC DataShop, the ECLS-K and NICHD SECCYD cohorts, PISA,
TIMSS and PIRLS, and ManyBabies. Each needs its licence entered in the programme's `data/data-sources.json`
before use.

---

## 11. Synthesis: a stage model for updating the simulator

The stages run in order. A stage's exit criteria are the next stage's entry criteria. A miss found at any
stage is classified (§11.2) before anything is changed.

### 11.1 Stages

**S0. Question and context of use** (V&V 40; Kydland & Prescott 1996; Lundberg et al.)

- *Entry:* a decision or scientific question the simulator will inform.
- *Work:* write the question of interest, the context of use and the decision outputs, and rate model risk.
- *Exit:* a signed context-of-use statement that sets the required credibility level per output.

**S1. Target ledger** (GUM measurand; POM patterns; Hill et al.)

- *Entry:* S0.
- *Work:* for each candidate target, record:
  - the source and its location;
  - the estimand fields (population, unit, instrument and scale, timing, contrast, estimator);
  - the type:
    - a **constant**: a scalar such as an effect size, a correlation or a proportion;
    - a **distribution**: such as a score distribution or the spread of individual gains;
    - a **function**: such as a forgetting curve, an age gradient or a fade-out curve over time;
  - the pattern level (individual, class or cohort, population);
  - the source SE;
  - the reference reliability (the ceiling);
  - the role (`tuned`, `held-out`, `diagnostic`);
  - the licence and the data-sources entry.
- *Exit:* every target traceable to a page or table. Roles assigned *before* any fitting. At least one
  held-out target per module and per pattern level. The pre-registered pass criterion (implausibility cutoff
  or metric threshold) written down.

**S2. Harness verification** (metrology; MMS)

- *Entry:* S1.
- *Work:* for each target, a harness function that computes exactly that estimand from simulated children.
  Test it on synthetic data with a planted value. Where the source reports a regression, the harness runs the
  same regression.
- *Exit:* each harness recovers its planted value within Monte Carlo error. Every remaining definitional
  mismatch is listed with a declared Type-B uncertainty.

**S3. Code verification** (MMS; order of accuracy; metamorphic testing; docking)

- *Entry:* a formalised mechanism (S6 output) or an existing module.
- *Work:* manufactured closed-form cases; N^−1/2 convergence of statistics; metamorphic relations; an
  ensemble consistency test against the last accepted build; docking against a second implementation for core
  submodels.
- *Exit:* all pass. The consistency test runs in CI.

**S4. Screening and identifiability** (Morris; Sobol′; profile likelihood; sloppiness; Andrews et al.)

- *Entry:* S2 and S3.
- *Work:* screen the parameters; classify each as imported, fitted or free; compute the parameter × target
  sensitivity matrix; run parameter recovery on synthetic corpora shaped like each source.
- *Exit:* every fitted parameter recovers at the source's N. Unrecoverable parameters are fixed or
  reparameterised. Targets that inform no parameter are flagged.

**S5. Calibration by history matching** (Kennedy & O'Hagan; Craig, Goldstein; Vernon; Andrianakis; Williamson)

- *Entry:* S4.
- *Work:* history matching in waves over the `tuned` targets, with implausibility that includes observation,
  ensemble, discrepancy and emulator variance; emulators where runs are costly.
- *Exit:* one of two outcomes.
  - The non-implausible space is non-empty: record the accepted set, not a point.
  - It is empty: go to the miss classification (§11.2), never to further tuning.

**S6. Rival mechanisms** (Platt; POM; Wilson & Collins; Palminteri; Guest & Martin)

- *Entry:* a miss classified as form or theory, or a new phenomenon in scope.
- *Work:* at least two rivals plus a null, each formalised on one page. Prior predictive; parameter and model
  recovery; a falsification signature for each.
- *Exit:* a near-diagonal confusion matrix at the real sample sizes, and a mechanism that reproduces a pattern
  its rivals cannot. Otherwise the targets cannot tell the rivals apart, and the outcome is "undecidable with
  these targets", which feeds back to S1 (find a discriminating target or dataset).

**S7. Validation** (V&V metrics; evaludation output corroboration; Schmidt et al.)

- *Entry:* S5 accepted.
- *Work:* compare the `held-out` targets using the declared metric, with the full uncertainty budget. Run at
  least two well-separated accepted parameter sets on the decision outputs (Golaz).
- *Exit:* held-out targets pass at the S0 credibility level, and the decision outputs agree across the accepted
  set. If the decision outputs disagree, report the model as equifinal on that decision.

**S8. Downstream change tracking** (pyCECT; tuning register)

- *Entry:* any change after an accepted state.
- *Work:* re-run the full target ledger, not just the targets the change was aimed at, and diff every target
  against its previous value in units of its uncertainty. Update the parameter × target sensitivity matrix.
- *Exit:* no unintended target moved by more than its combined uncertainty, or each movement is explained and
  accepted.

**S9. Calibrated equilibrium and release** (TRACE; ODD; PCMM)

- *Entry:* S7 and S8 pass on the same build.
- *Exit:* the ODD and TRACE documents are updated; the PCMM table is updated per module; the tuning register
  and the accepted parameter set are frozen with the commit.

"Equilibrium" means a full cycle (S5 → S7 → S8) completes with no stage reopening.

**S10. Pruning** (sloppiness and manifold boundaries; Morris; Andrews et al.; POM)

- *Entry:* S9, run periodically.
- *Work:*
  - Remove or merge a model element when all three hold: (a) its parameters are sloppy or free; (b) removing
    it leaves every target's implausibility below the cutoff; (c) no pattern unique to it remains.
  - Retire a target when it constrains no parameter (a zero column in the sensitivity matrix), it is
    redundant with another target of the same estimand, or its source cannot be traced. Record why it was
    retired, rather than deleting it.
- *Exit:* S8 passes after pruning.

### 11.2 Classifying a miss

When a target misses, test the possible causes in this order. Cheap and mechanical causes come first, and
each step has its own test.

1. **Target problem.** The source's number, scale or population was transcribed wrongly, or the source is
   internally inconsistent. *Test:* re-derive the number from the source table and check internal consistency.
2. **Measurement (harness) problem.** The harness computes a different estimand. *Test:* the S2 planted-value
   test, plus a field-by-field estimand comparison.
3. **Arithmetic problem.** Units, rounding, SD versus SE, a pooled versus a within-group SD for d, or
   double rounding. *Test:* recompute the target from unrounded inputs.
4. **Code problem.** *Test:* the S3 suite; a consistency test against the last accepted build; docking.
5. **Parameter problem.** *Test:* the target is reachable inside the prior ranges (prior predictive), and the
   history match finds non-implausible inputs once the target is included.
6. **Form problem.** The mechanism is right in kind but its functional form is wrong (exponential versus
   power forgetting; a linear versus a saturating motivation effect). *Test:* the non-implausible space is
   empty, or the target needs a large inflated discrepancy (Andrianakis et al.), and a rival form within the
   same theory passes S6.
7. **Theory problem.** No form within the theory passes. *Test:* rivals from different theories run through
   S6. Report the result to the theory side, as Hansen & Heckman's "gaps in knowledge".

Do not move to a later step until the earlier steps have been tested and ruled out. Tuning a parameter
(step 5) to absorb a transcription error (step 1) is the compensating-error failure that Golaz et al. and
Kennedy & O'Hagan both warn against.
