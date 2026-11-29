# K55a_near_ratio_dm: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: K55-a
- band: [0.3, 0.78]
- source.citation: Fuchs, L. S., Seethaler, P. M., Sterba, S. K., Fuchs, D., Cutting, L. E., Mancilla-Martinez, J., Martin, B. N., & Espinas, D. (2024). Transfer between reading comprehension and word-problem solving among children with learning difficulty in both domains. Journal of Educational Psychology, 116(7), 1093-1111. https://doi.org/10.1037/edu0000911
- source.locator: Fuchs et al. 2024, abstract effect sizes vs control (RC.INT on RC 1.16, 0.83; WP.INT on WPS 1.36, 1.05; RC.INT on WPS 0.41, 0.68; WP.INT on RC 0.91, 0.54), as the K55 note quotes them (K55 1.2); ratios derived in the note
- source.read_level: SECONDARY
- estimand.population_age: second graders with difficulty in both reading comprehension and word-problem solving; n = 221 randomised individually (74 RC.INT, 74 WP.INT, 73 control; 70, 67, 70 completed)
- estimand.unit: ratio of two effect sizes vs control on the same measure: the transfer arm's over the directly taught arm's (derived; each g as the abstract prints it)
- estimand.instrument: two reading-comprehension and two word-problem measures; their names and reliabilities not in the record read
- estimand.reliability: unspecified: not quoted by the note; the paper was not read by the drafter
- estimand.timing_lag: end of 45 one-to-one lessons (three 30-minute lessons a week for 15 weeks)
- estimand.contrast: transfer arm (taught the other domain's text-structure intervention, plus a small amount of metacognitive transfer instruction, no text-processing strategy of the outcome domain) vs control, over the directly taught arm vs control; both arms 45 lessons, so the denominator is dose-matched
- estimand.controls: individual randomisation to three arms
- estimand.estimator: derived: g(transfer) / g(direct) per measure: WPS 0.41 / 1.36 = .30 and 0.68 / 1.05 = .65; RC 0.91 / 1.16 = .78 and 0.54 / 0.83 = .65; no interval, no covariance between numerator and denominator
- estimand.observed_or_latent: observed test scores
- age_status: unspecified
- age_note: grade 2 (about 7-8), selected for difficulty in both domains; not yet in the age catalogue
- uncertainty.source_se: unspecified: no interval for any ratio; the CIs of the g values are not in the record read
- uncertainty.reference_reliability: unspecified: not in the record read

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: teaching one domain's text-structure intervention raises the other, untaught domain above control (reading comprehension and word-problem solving, in both directions)
- `size`: the untaught domain gains about .30 to .78 of what teaching it directly for the same 45 lessons gives

## Literature-note passages (filtered)

### a literature note (section 1.2)

**1.2 Fuchs, L. S., Seethaler, P. M., Sterba, S. K., Fuchs, D., Cutting, L. E., Mancilla-Martinez, J., Martin, B. N., & Espinas, D. (2024). Transfer between reading comprehension and word-problem solving among children with learning difficulty in both domains. *Journal of Educational Psychology*, 116(7), 1093–1111. https://doi.org/10.1037/edu0000911**
Read: FULL (PMC12499653). The abstract is in F1 §3.5. Only what F1 lacks is added here.

- **Design.** Second graders with difficulty in both reading comprehension (RC) and word problems (WPS). n = 221 were randomised individually to:
  - RC text-structure intervention (RC.INT, n = 74);
  - WPS text-structure intervention (WP.INT, n = 74);
  - control (n = 73).
  
  70 / 67 / 70 completed. Each intervention was 45 lessons, "Three 30-minute lessons … per week for 15 weeks", delivered 1:1.
- **What the transfer arm was not taught.** "WP.INT did not, however, teach a RC-specific text-processing strategy, and RC.INT did not teach a WPS-specific text-processing strategy." Each arm did include "a small amount of transfer instruction to teach the meaning of transfer". This was a metacognitive form that "did not teach the transfer-domain's text-processing strategy".
- **Effect sizes vs control (abstract):**

| Arm | Outcome | Role | g |
| --- | --- | --- | --- |
| RC.INT | RC | taught | 1.16 and 0.83 |
| WP.INT | WPS | taught | 1.36 and 1.05 |
| RC.INT | WPS | transfer | 0.41 and 0.68 |
| WP.INT | RC | transfer | 0.91 and 0.54 |

  The mediator was text-structure knowledge.
- **Ratio (derived).** On the same measure, the transfer arm's effect against the directly taught arm's effect:
  - WPS: 0.41 / 1.36 ≈ 0.30 and 0.68 / 1.05 ≈ 0.65.
  - RC: 0.91 / 1.16 ≈ 0.78 and 0.54 / 0.83 ≈ 0.65.
  
  This assumes the two g values are listed in the same measure order in each arm.
- **Neither domain was at zero.** All children were in the standard school programme in both domains. At screening, the study groups' word-problem means were 1.90–2.01 and their RC means 11.61–12.83, against classmates' 11.09 and 30.64.




## Primary papers to read (fetch these; the excerpt is not a substitute)

- Fuchs et al. 2024
- doi:10.1037/edu0000911
