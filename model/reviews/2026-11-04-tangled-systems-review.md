# Learning from fields that model tangled systems: a short literature check (2026-11-04)

**Question.** The simulator's mechanism graph is one strongly connected component of 25 mechanisms.
What do fields that routinely build cyclic, coupled models do to test them, and what is the concrete
adaptation here?

**Method.** Every DOI below was resolved at `api.crossref.org/works/<doi>` on 2026-11-04 and its
registered title and first author matched the citation. Read levels: **FULL** = full text read
(searched for the passage relied on); **ABS** = abstract read (OpenAlex or PubMed); **SECONDARY** =
title and registry record only, the content stated from general knowledge of the work and marked
as such. Nothing is attributed to a source beyond what its read level supports. Where a practice has
no source checked here, it says so.

---

## 1. Climate and Earth-system modelling

| Source | DOI | Read |
|---|---|---|
| Gates (1992). AMIP: The Atmospheric Model Intercomparison Project. *BAMS* | [10.1175/1520-0477(1992)073<1962:ATAMIP>2.0.CO;2](https://doi.org/10.1175/1520-0477(1992)073<1962:ATAMIP>2.0.CO;2) | ABS |
| Griffies et al. (2016). OMIP contribution to CMIP6. *GMD* | [10.5194/gmd-9-3231-2016](https://doi.org/10.5194/gmd-9-3231-2016) | ABS |
| van den Hurk et al. (2016). LS3MIP (v1.0) contribution to CMIP6. *GMD* | [10.5194/gmd-9-2809-2016](https://doi.org/10.5194/gmd-9-2809-2016) | ABS |
| Craig, Vertenstein & Jacob (2012; Crossref issued 2011). A new flexible coupler for earth system modeling developed for CCSM4 and CESM1. *IJHPCA* | [10.1177/1094342011428141](https://doi.org/10.1177/1094342011428141) | ABS |
| Craig, Valcke & Coquart (2017). OASIS3-MCT_3.0. *GMD* | [10.5194/gmd-10-3297-2017](https://doi.org/10.5194/gmd-10-3297-2017) | ABS |
| Sen Gupta et al. (2013). Climate drift in the CMIP5 models. *J. Climate* (Crossref lists the first author's family name as "Gupta") | [10.1175/JCLI-D-12-00521.1](https://doi.org/10.1175/JCLI-D-12-00521.1) | ABS |

AMIP runs atmospheric models over 1979–1988 with **observed** monthly sea-surface temperature and sea
ice as boundary conditions, to find the atmosphere's systematic errors "under realistic conditions"
before the ocean feedback can hide or create them. OMIP does the same for ocean/sea-ice models under
**prescribed atmospheric forcing**, and LS3MIP aims to "diagnose systematic biases in the land modules".
The CESM CPL7 coupler has a top-level driver calling each component's initialize/run/finalize
"through specified interfaces"; OASIS3-MCT couples separate models through declared coupling fields.
Drift (spurious long-term change independent of forcing) is diagnosed against a concurrent
unforced control run, and where it dominates "drift must be corrected for using information from
concurrent control experiments" (Sen Gupta et al.).

**Adaptation.** Give each mechanism a standalone mode in which every input from another mechanism is
read from a file of *observed* values (a corpus aggregate or a published trajectory) rather than
computed. Score each mechanism alone against its target before scoring the coupled run. Keep a
standing "control" coupled run with all interventions off, and report any coupled metric as treated
minus control, so drift in the loop is not read as an effect.

## 2. Systems biology

| Source | DOI | Read |
|---|---|---|
| Segel & Slemrod (1989). The quasi-steady-state assumption: a case study in perturbation. *SIAM Review* | [10.1137/1031091](https://doi.org/10.1137/1031091) | ABS |
| Gutenkunst et al. (2007). Universally sloppy parameter sensitivities in systems biology models. *PLoS Comput Biol* | [10.1371/journal.pcbi.0030189](https://doi.org/10.1371/journal.pcbi.0030189) | FULL |
| Transtrum et al. (2015). Perspective: Sloppiness and emergent theories in physics, biology, and beyond. *J Chem Phys* | [10.1063/1.4923066](https://doi.org/10.1063/1.4923066) | ABS |
| Machta et al. (2013). Parameter space compression underlies emergent theories and predictive models. *Science* | [10.1126/science.1238723](https://doi.org/10.1126/science.1238723) | ABS |
| Del Vecchio, Ninfa & Sontag (2008). Modular cell biology: retroactivity and insulation. *Mol Syst Biol* | [10.1038/msb4100204](https://doi.org/10.1038/msb4100204) | ABS |
| Milo et al. (2002). Network motifs: simple building blocks of complex networks. *Science* | [10.1126/science.298.5594.824](https://doi.org/10.1126/science.298.5594.824) | ABS |
| Alon (2007). Network motifs: theory and experimental approaches. *Nat Rev Genet* | [10.1038/nrg2102](https://doi.org/10.1038/nrg2102) | ABS |

Segel & Slemrod treat the QSSA as a perturbation approximation for ODE systems with a fast initial
transient, and make estimates of "the two relevant time scales" that set when it holds. Gutenkunst
et al. found every model in their collection from the literature had a "sloppy" sensitivity spectrum, eigenvalues spread
over many decades, so collective fits leave individual parameters poorly constrained while
predictions can still be well constrained; predictions depend on a few "stiff" parameter combinations
(FULL: their words). Transtrum et al. analyse this through the Fisher information matrix and a
"manifold boundary approximation" that extracts a simpler model. Del Vecchio et al. define
**retroactivity**: connecting a downstream component changes the upstream component's behaviour,
like non-zero output impedance, so a component's properties are not guaranteed to survive
interconnection; they propose an insulating device that relies on fast timescales. Motifs are
interconnection patterns over-represented relative to randomised networks (Milo et al.), reviewed
for transcription networks by Alon.

**Adaptation.** (a) Tag each mechanism with its characteristic timescale (within a session, across
days, across a school year). Where one is much faster than its neighbours, replace it in tests by its
steady-state value and check the slow dynamics are unchanged; if they change, the separation does not
hold and the edge stays coupled. (b) Compute the sensitivity (or Fisher-information) eigenspectrum of
the calibration targets with respect to the constants; report and test the stiff combinations, not
individual constants. (c) Measure retroactivity directly: run a mechanism's standalone forced test
with and without its downstream consumers attached; a difference means its output is being loaded
and the interface is not modular. (d) Count recurring loop shapes (two-node mutual reinforcement,
feed-forward with feedback) in the 25-node graph and test each shape once in isolation.

## 3. Econometrics of simultaneous systems

| Source | DOI | Read |
|---|---|---|
| Haavelmo (1943). The statistical implications of a system of simultaneous equations. *Econometrica* | [10.2307/1905714](https://doi.org/10.2307/1905714) | SECONDARY |
| Sims (1980). Macroeconomics and reality. *Econometrica* | [10.2307/1912017](https://doi.org/10.2307/1912017) | ABS |
| Hausman (1978). Specification tests in econometrics. *Econometrica* | [10.2307/1913827](https://doi.org/10.2307/1913827) | ABS |
| Lucas (1976). Econometric policy evaluation: a critique. *Carnegie-Rochester Conf. Ser. Public Policy* | [10.1016/S0167-2231(76)80003-6](https://doi.org/10.1016/S0167-2231(76)80003-6) | SECONDARY |

Haavelmo's paper (Cowles Commission tradition; SECONDARY) is the classic statement that in a system
of simultaneous equations a single equation fitted by least squares does not recover the structural
relation; identification needs restrictions, typically excluding some variables from some equations.
Sims argues (ABS) that the restrictions in large macro models are rarely credible, so they are
unlikely to be over-identified as assumed; the VAR alternative he proposed identifies shocks by a
recursive (timing) ordering (SECONDARY for the ordering detail). Hausman (ABS) gives specification
tests, including an instrumental-variable test and one for the simultaneous-equation model, built on
the contrast between an efficient estimator and a consistent but inefficient one. Lucas (SECONDARY)
warns that parameters estimated under one policy regime are not invariant when the policy changes,
so a model fitted to historical behaviour can mispredict a new intervention.

**Adaptation.** For every edge the team wants to estimate, require an identifying restriction written
before the fit: either timing (A at t affects B at t+1, not at t), or an exclusion (a variable that
moves A and has no path to B except through A, the "exclusion target"). An edge with neither is
reported as unidentified, not estimated. Use a Hausman-style contrast where two estimators of one
edge exist. Treat Lucas as a standing caveat: a constant calibrated to learners under current
instruction is not shown to hold under a new tutoring policy unless a target covers a policy change.

## 4. Developmental psychology and psychometrics

| Source | DOI | Read |
|---|---|---|
| Masten & Cicchetti (2010). Developmental cascades. *Dev Psychopathol* 22(3), 491–495 | [10.1017/S0954579410000222](https://doi.org/10.1017/S0954579410000222) | SECONDARY (editorial; no abstract registered) |
| Hamaker, Kuiper & Grasman (2015). A critique of the cross-lagged panel model. *Psychol Methods* | [10.1037/a0038889](https://doi.org/10.1037/a0038889) | ABS |
| van der Maas et al. (2006). A dynamical model of general intelligence: the positive manifold by mutualism. *Psychol Rev* | [10.1037/0033-295X.113.4.842](https://doi.org/10.1037/0033-295X.113.4.842) | ABS |
| Borsboom & Cramer (2013). Network analysis: an integrative approach to the structure of psychopathology. *Annu Rev Clin Psychol* | [10.1146/annurev-clinpsy-050212-185608](https://doi.org/10.1146/annurev-clinpsy-050212-185608) | ABS |
| Thelen & Smith (1994). *A Dynamic Systems Approach to the Development of Cognition and Action.* MIT Press | [10.7551/mitpress/2524.001.0001](https://doi.org/10.7551/mitpress/2524.001.0001) | SECONDARY |
| Smith & Thelen (2003). Development as a dynamic system. *Trends Cogn Sci* | [10.1016/S1364-6613(03)00156-6](https://doi.org/10.1016/S1364-6613(03)00156-6) | ABS |

Cascades (SECONDARY) are cumulative effects of one domain's functioning on another's across
development, spreading across levels and over time. Hamaker et al. show the ordinary cross-lagged
panel model mistakes stable between-person differences for within-person lagged effects, which can
yield wrong presence, predominance and **sign** of cross-lagged effects; random intercepts separate
the two. Van der Maas et al. show the positive manifold of intelligence can arise purely from
beneficial reciprocal interactions during development, with no g factor. Borsboom & Cramer describe
disorders as causal interplay between symptoms, including feedback loops, and network models used to
simulate symptom dynamics. Smith & Thelen frame development as the emergent product of many local,
real-time interactions.

**Adaptation.** Any cross-lagged target the simulator is calibrated against must come from a
within-person estimate (RI-CLPM or equivalent), and the simulator's own output must be analysed the
same way before comparison: a between-person correlation in simulated data is not a check of a
within-person edge. Mutualism is a warning for the instrument: a common factor in simulated outcomes
can be produced by the loops alone, so "outcomes correlate" cannot validate a shared-ability
mechanism. Simulated cascades should be checked for sign per lag, not just magnitude.

## 5. Engineering co-simulation

| Source | DOI | Read |
|---|---|---|
| Blochwitz et al. (2011). The Functional Mockup Interface for tool independent exchange of simulation models. *Proc. 8th Modelica Conf.* | [10.3384/ecp11063105](https://doi.org/10.3384/ecp11063105) | ABS |
| Gomes et al. (2018). Co-simulation: a survey. *ACM Comput Surv* | [10.1145/3179993](https://doi.org/10.1145/3179993) | FULL (arXiv:1702.00686 preprint, "Co-simulation: State of the art") |

FMI is a tool-independent standard for exchanging dynamic models and for co-simulation, initiated by
Daimler in the ITEA2 MODELISAR project. Gomes et al. describe composing a coupled simulation from
separately simulated units through an orchestrator ("master algorithm"), compare Jacobi
(all units step on the previous exchange) and Gauss-Seidel (units step in sequence on fresh values)
communication, and treat algebraic loops, which need iteration or rollback. **Staged integration
testing** (unit, pairwise, then whole system) is standard engineering practice, but no source for it
was checked here.

**Adaptation.** Declare each mechanism's inputs and outputs as named ports with units and ranges, and
let only the orchestrator move values between them. Making the update order explicit (Jacobi vs
Gauss-Seidel) and testing that results do not depend on it exposes hidden same-step loops; any loop
that does depend on order is an algebraic loop and needs a lag or an iterated solve. Integrate in
stages: each mechanism forced, then pairs along each edge, then the motifs from section 2, then the
whole component.

## 6. Dynamic Bayesian networks

| Source | DOI | Read |
|---|---|---|
| Dean & Kanazawa (1989). A model for reasoning about persistence and causation. *Comput Intell* | [10.1111/j.1467-8640.1989.tb00324.x](https://doi.org/10.1111/j.1467-8640.1989.tb00324.x) | ABS |

Dean & Kanazawa give a probabilistic model of cause and persistence over time with a network encoding.
The point the team needs, that a cyclic dependency becomes acyclic once each variable is indexed by
time slice and every arc runs from slice *t* to *t*+1 or within a slice without a cycle, is the
standard construction of a DBN; it is not stated in this abstract, and no source for it was read here
(Murphy's 2002 thesis is the usual reference; it has no DOI and was not checked).

**Adaptation.** Rewrite the 25-node graph as a two-slice template: every edge is either within-step
or lagged. The within-step subgraph must be acyclic; every cycle must contain at least one lagged
edge. Any within-step cycle found is the same object as section 5's algebraic loop and must be broken
by a lag or justified. This turns one strongly connected component into a DAG per step that can be
tested edge by edge.

---

## Synthesis: an ordered method for untangling the simulator for testing

1. **Classify edges** (playbook: classify edges). Label every edge within-step or lagged (§6), with
   its timescale (§2) and sign. Check the within-step subgraph is acyclic; list every cycle and the
   lagged edge that breaks it.
2. **Refactor shared buses into interfaces** (playbook: refactor shared buses). Replace shared
   mutable state with declared ports read and written only by an orchestrator (§1 couplers, §5 FMI).
   Run the coupled model under two update orders; any difference marks a hidden same-step loop.
3. **Force components with observed data** (playbook: force components). Run each mechanism alone
   with its inputs read from observed aggregates (§1 AMIP/OMIP/LS3MIP). Then measure retroactivity:
   attach its consumers and check its output does not change (§2). Keep an all-off control run to
   separate drift from effect (§1).
4. **Separate timescales** (playbook: separate timescales). Replace fast mechanisms by their steady
   state in tests and confirm the slow dynamics are unchanged before relying on the reduction (§2).
5. **Identify stiff parameter combinations** (playbook: identify stiff combinations). Compute the
   sensitivity eigenspectrum of the targets with respect to the constants; register and test the
   stiff directions, and report sloppy constants as unconstrained rather than calibrated (§2).
6. **Require exclusion targets** (playbook: require exclusion targets). Before estimating an edge,
   write down its timing or exclusion restriction; an edge with neither is unidentified (§3).
   Compare against within-person targets only, analysing simulated data the same way (§4), check
   sign per lag, and carry the Lucas caveat on any prediction under a new policy (§3).
