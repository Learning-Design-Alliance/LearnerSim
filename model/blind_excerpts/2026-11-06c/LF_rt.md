# LF_rt: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: LF
- band: [-inf, -0.1]
- source.citation: Koedinger, K. R., Corbett, A. T., & Perfetti, C. (2012). The Knowledge-Learning-Instruction framework: Bridging the science-practice chasm to enhance robust student learning. Cognitive Science, 36(5), 757-798. https://doi.org/10.1111/j.1551-6709.2012.01245.x (pattern K3-i; direction). The estimand is settled from the empirical sources K3-i names (I3 §8.2-8.3): Logan, G. D. (1988). Toward an instance theory of automatization. Psychological Review, 95(4), 492-527. https://doi.org/10.1037/0033-295X.95.4.492; Rickard, T. C. (1997). Bending the power law: A CMPL theory of strategy shifts and the automatization of cognitive skills. Journal of Experimental Psychology: General, 126(3), 288-311. https://doi.org/10.1037/0096-3445.126.3.288
- source.locator: KLI quote (K3 §5.1, page not recorded): "Even after a KC is learned enough to produce accurate responses, memory and fluency-building processes continue, leading to fast and effortless performance". Logan 1988 abstract: the power-function speed-up with practice; Rickard 1997 abstract: transition to retrieval by about the 60th exposure per problem, the power law holding within each strategy (I3 §8.2-8.3)
- source.read_level: ABSTRACT
- estimand.population_age: unspecified: none of the three abstracts states a sample or an age
- estimand.unit: direction of change in response latency with further practice on a practised item (Logan; Rickard, within the retrieval strategy); no magnitude is printed for the stretch after accuracy is high
- estimand.instrument: speeded item practice; pseudoarithmetic tasks (Rickard 1997 abstract, re-read 5 Nov via OpenAlex; corrected from "alphabet arithmetic", which is Compton & Logan 1991's task); KLI names no instrument
- estimand.reliability: unspecified: no reliability of the latency measure is printed in what was read
- estimand.timing_lag: within practice, across repeated exposures to the same items (Rickard about 60 exposures per problem to the retrieval transition); no delay
- estimand.contrast: later exposures against earlier ones on the same items, within learner
- estimand.controls: none (a practice curve)
- estimand.estimator: power-function fit of latency to the number of exposures (Logan; Rickard per strategy); KLI states a direction
- estimand.observed_or_latent: observed (response latency)
- age_status: PART
- age_note: not recorded in this search
- uncertainty.source_se: unspecified: no quantity
- uncertainty.reference_reliability: unspecified

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: latency keeps falling with practice after accuracy is high
- `size`: ratio <= -0.1 over the stretch read

## The pattern's source (citation only)

- K3-i

## Literature-note passages (filtered)

### a literature note (section 8.2)

**8.2 Logan, G. D. (1988). Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527. https://doi.org/10.1037/0033-295X.95.4.492**
**and Compton, B. J., & Logan, G. D. (1991). The transition from algorithm to retrieval in memory-based theories of automaticity. *Memory & Cognition*, 19(2), 151–158. https://doi.org/10.3758/BF03197111**
Read: ABS for both (OpenAlex; PubMed).

- Logan: automaticity is "retrieval of stored instances, which will occur only after practice in a consistent environment". The theory "accounts quantitatively for the power-function speed-up and predicts a power-function reduction in the standard deviation that is constrained to have the same exponent". The *race* idea: on each trial, the slow algorithm (working the answer out step by step) races every stored instance (a memory of a past answer), and the fastest one wins.





### a literature note (section 8.3)

**8.3 Rickard, T. C. (1997). Bending the power law: A CMPL theory of strategy shifts and the automatization of cognitive skills. *Journal of Experimental Psychology: General*, 126(3), 288–311. https://doi.org/10.1037/0096-3445.126.3.288**
Read: ABS (OpenAlex).

- "A complete transition to the memory strategy occurred by about the 60th exposure to each problem."
- "The power law of practice did not hold in the overall data for either the mean or the standard deviation of response latency, but it did hold within each strategy (algorithm or retrieval). Learning was highly specific to the practiced problems."
- CMPL (component power laws) assumes "because of intrinsic attentional limitations, only 1 strategy can be executed at a time."




### a literature note (section 5.1)

**5.1 Koedinger, K. R., Corbett, A. T., & Perfetti, C. (2012). The Knowledge-Learning-Instruction framework: Bridging the science-practice chasm to enhance robust student learning. *Cognitive Science*, 36(5), 757–798. https://doi.org/10.1111/j.1551-6709.2012.01245.x**
Read: FULL (authors' final version, Carnegie Mellon KiltHub). B §1 and C-task §5.4 cite the abstract only.

- Knowledge components are classified by whether their application conditions and responses are constant or variable, whether verbal, and whether they have a rationale. Table 3: constant–constant non-verbal = "association", verbal = "fact"; variable–constant = "category" or "concept"; variable–variable non-verbal = "production, schema, skill", verbal = "rule, plan"; variable–variable verbal with a rationale = "principle, rule, model".
- "knowing is not just about knowing what or knowing how, but knowing when. Indeed, learning the conditions of application of knowledge, the "when", may be more difficult than learning possible responses, the "what"".
- Three learning processes. "Memory and Fluency-building processes… producing more automatic and composed ("chunked") knowledge." "Induction and Refinement processes… improve the accuracy of knowledge… They include perception, generalization, discrimination, classification, categorization, schema induction, and causal induction." "Understanding and Sense-making processes: Explicit, verbally-mediated learning".
- "Even after a KC is learned enough to produce accurate responses, memory and fluency-building processes continue, leading to fast and effortless performance." Fluency's "possible role in accelerating future learning" is flagged as untested.
- The *asymmetry hypothesis*: "for the simplest facts (constant-constant paired associates without rationales) memory and fluency processes are more important than the other learning processes", while for principles all three matter; "simpler memory enhancing instructional methods, such as spacing, testing, or optimized scheduling, are also effective for more complex KCs", but complex methods do not help simple KCs.
- On the desirable-difficulties vs cognitive-load conflict: desirable-difficulty research "has tended to focus on fact knowledge… memory processes… and long-term retention tests", cognitive-load research on "rule or schema knowledge… induction or compilation processes… and transfer tests".




## Primary papers to read (fetch these; the excerpt is not a substitute)

- Logan 1988
- Rickard 1997
- doi:10.1037/0033-295X.95.4.492
- doi:10.1037/0033-295X.95.4.492**
- doi:10.1037/0096-3445.126.3.288
- doi:10.1037/0096-3445.126.3.288**
- doi:10.1111/j.1551-6709.2012.01245.x
- doi:10.1111/j.1551-6709.2012.01245.x**
- doi:10.3758/BF03197111**
