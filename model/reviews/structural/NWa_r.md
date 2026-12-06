# NWa_r: design-match check before calling it structural

History matching never put it in band: band .15–.35, base .612, observed .423–.759 over 360 runs (out/HISTORY.md:39). Compatibility analysis set it aside against LB_ratio (:52).

## 1. Target
- Band: patterns.py:62 (`NWa_r` [sealed]–[sealed]).
- Registered: [PREREGISTRATION.md](../../PREREGISTRATION.md):271 (v6d), "r(capacity, number of distinct acceptable solutions found on open wicked tasks)". Re-registered unchanged with v7g (:464).
- Sources: K2-creativity-novelty-wicked.md:105-112, :333.
  - Kim 2005: 447 r from 21 studies, N = 45,880. r = .174 between an intelligence test score and creativity/divergent-thinking (DT) measures, uncorrected.
  - Gerwig et al. 2021: 849 r from 112 studies. r = .25 corrected for attenuation, up to .31–.37 with test-like, be-creative instructions and originality scores. The facet (g, gf, gc) did not matter, and r rises with age.
- What the sources measure: an observed IQ test score against a DT score, mostly fluency or originality on timed open prompts. Samples are mixed in age, and some of Kim's are gifted (range-restricted).

## 2. Harness
- `open_tasks.run` (open_tasks.py:141-155) runs once, after the year (patterns.py:1400), on every learner. It computes r between `w.b` and the mean, over 4 wicked NK landscapes (G = 3, K = 3), of distinct acceptable solutions visited. A solution is acceptable if it is in the landscape's top 20% (open_tasks.py:29).
- b is latent capacity, "working memory and speed", N(0, 1) (world.py:640, :634). It enters the search three ways:
  - step budget 40·exp(GEN_B·b), GEN_B = 0.3 (open_tasks.py:30, :87; registered in v7g, [PREREGISTRATION.md](../../PREREGISTRATION.md):458-460);
  - judgement noise on unknown choices NOISE0·exp(−NOISE_B·b) (:74);
  - knowledge `frac`, which b drives through learning (r(b, mean frac) = .69).

## 3. Design differences
Decomposed on a small world (N = 500, seed 0, end of year; stdout only, nothing written). It reproduces the base r = .61.

| Difference | Direction and size |
|---|---|
| Predictor is latent b; the source uses an observed IQ score | Up against Kim, by a factor of about 1/0.95. None against Gerwig (corrected). ≤ .03. |
| b is working memory and speed, not g | If anything the target should be lower. Gerwig found facets equal; WM–g < 1. Does not explain the gap. |
| Outcome is the mean of 4 tasks | Up. A single task gives .39, still above the band. Gerwig's .25 is disattenuated, which is the same direction as averaging. Accounts for part of the gap, not all. |
| Outcome counts acceptable (quality-filtered) solutions, not raw fluency | Unclear and small. Originality scores give higher real r (.31–.37). |
| Population: full-range age-10 cohort; sources mixed, some gifted | Full range may add a little (+.02–.05). Younger age lowers real r. Net small. |

The design matches closely enough. **The gap is not in the target or the harness.** It sits in one registered constant:

| GEN_B | 0 | .05 | .10 | .15 | .20 | .30 (registered) |
|---|---|---|---|---|---|---|
| r, 4 tasks (3 rng seeds) | −.12 | .12 | .24 | .37 | .46 | .61 |

- Without GEN_B, the search alone relates slightly negatively to capacity. With NOISE_B = 0, r rises to .74, so lower judgement noise means less wandering among acceptable solutions.
- The exploration trait does not move hits (r = −.01).
- **GEN_B is not in the history box** (the 20 constants, out/HISTORY.md:3). It cannot be reached by OVERRIDE either, which replaces only `world.py` globals (world.py:1891-1894), while GEN_B lives in open_tasks.py. The box could never move the statistic's main driver.
- The statistic has drifted: .44–.45 at v7g (README.md:330) to .61 now, with GEN_B unchanged. That drift is through the knowledge and noise paths.

## 4. Process the target implies, and what world/open_tasks lacks
- The literature says capacity is a weak, thresholded predictor of ideational output. K2-b, K2-creativity-novelty-wicked.md:118-121, :334, citing Jauk et al.: fluency has a threshold near IQ 85, above which personality predicts.
- The model makes output a smooth exponential in b. It has no stable, b-independent source of between-learner variance in idea generation (ideational fluency or openness, task motivation). The exploration trait adds none.
- **A sketch:** generation rate = BASE·exp(GEN_B·min(b, b*) + σ_f·u), with u a stable fluency trait independent of b. Alternatively, simply a smaller GEN_B.
- README.md:1151 already flags "generation rate is not a learner property".

## 5. Bearing on the clashes
- Across the runs, NWa_r correlates −[sealed] with M1_asymmetry and [sealed] with M4_reciprocity. Those links run through shared knowledge constants, not design.
- The LB_ratio clash (out/HISTORY.md:52) was assessed without GEN_B free. It should be re-assessed with GEN_B in the box.

## Verdict: UNCLEAR, leaning not structural
- **No target/harness mismatch** large enough to matter.
- **No missing mechanism shown.** The registered mechanism's constant, GEN_B, was outside the history box and outside OVERRIDE's reach. At GEN_B ≈ 0.07–0.14, r lands in band on this small world.
- **What settles it:**
  - make open_tasks constants overridable;
  - run patterns.py with GEN_B in about 0.05–0.2, registered as a parameter change, with bounds;
  - check that NWa_r enters the band without costing LB_ratio or the other passing statistics.
- **If that costs them,** the threshold or independent-fluency structure in §4 is the structural candidate.
