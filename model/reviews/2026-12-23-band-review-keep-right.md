# Band review: M3_keep_right (D0088)

Written 23 Dec 2026 for the pull request that records D0088. It gives the band a new report-only
reading is to be read against. **No band in the registry changed**: no band, type, role or clause in
`model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json`, and no fast target, seed SD, plant or stored reference.

## The band to read the row against

**1.50, from 0.67 to 2.33 (log odds), a 95% prediction interval. Age match OFF. Reported only.**

It was set by an AI reviewer that worked from the web, was given no proposed band and saw no simulated value. No person has
checked it.

**Source.** Tullis, J. G., & Goldstone, R. L. (2020). Why does peer instruction benefit student learning? *Cognitive
Research: Principles and Implications, 5*, 15. https://doi.org/10.1186/s41235-020-00218-5. 208 US undergraduate and master's
students, six psychology classes, 86 multiple-choice questions. Table 5 (p. 7), cases where partners first disagreed, outcome
"kept own answer": being right 1.50, SE 0.22. The text gives odds of 4.48, 95% CI 2.92 to 6.89, which agrees.

**Derivation.**
- Sampling: 0.22 squared = 0.0484.
- Between studies: the paper prints no spread between classes, so the programme's default for standardised differences (0.04) is
  converted to log odds, 0.04 x pi squared / 3 = 0.1316. This is a default, not evidence about this effect.
- Half width 1.96 x sqrt(0.0484 + 0.1316) = 0.83.

| between-study variance | low | high |
|---|---|---|
| 0 | 1.07 | 1.93 |
| **0.13** | **0.67** | **2.33** |
| 0.26 | 0.41 | 2.59 |

Zero is outside at all three.

**Why reported only.** The students were adults, there is one source, and the between-study spread is a default. Children may argue
less well, which would lower the value; the size of that is unknown. Trouche, Sander and Mercier (2014,
https://doi.org/10.1037/a0037099) found a positive effect in fifth graders on two of three problems, in groups told to agree;
it supports the sign and gives no usable size.

**Weaknesses of the source.** Both partners of a pair give a row, and the model has no term for the pair, so the printed error is
probably too small; at worst the band would be 0.56 to 2.44. The paper's descriptive counts imply a smaller crude value (0.99),
probably because they count a move between two wrong answers as keeping.

**Like for like.** The simulated value must come from the source's own model, with random intercepts for question, student and
class. `model/pair_keep.py` fits that model.
