# G3_pap: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: G3
- band: [-0.1, 0.1]
- source.citation: Baker, R. S., Walonoski, J., Heffernan, N., Roll, I., Corbett, A., & Koedinger, K. (2008). Why students engage in 'gaming the system' behavior in interactive learning environments. Journal of Interactive Learning Research, 19(2), 185-224. No DOI.
- source.locator: pp. 207-208, 'H1: Performance goals': Cognitive Tutor Study One r = -0.03 (F(1,100) = 0.09) and r = -0.06 (F(1,100) = 0.41); ASSISTments: one of five items r = 0.10 (F(1,323) = 2.97, p = .09), the other four not significant (values not printed)
- source.read_level: FULL
- estimand.population_age: Cognitive Tutor studies ages about 12-14; ASSISTments grade not stated (target-ages-verified.md)
- estimand.unit: Pearson r
- estimand.instrument: gaming frequency from machine-learned detectors (one per system); single questionnaire items (multiple-choice choice items; Likert items in ASSISTments), not a goal scale
- estimand.reliability: unspecified: not reported in source. No reliability is given for the questionnaire items. H1 uses two single multiple-choice items (Cognitive Tutor Study One, adapted from Mueller & Dweck 1998) and five single Likert items (ASSISTments), correlated item by item. No reliability number is given for the gaming detectors either. The Cognitive Tutor detector (Latent Response Model) is described only as 'significantly better than chance' at telling gamers from non-gamers, citing Baker 2005 and Baker et al. 2004/2006. The ASSISTments model is a knowledge-engineered hint-abuse and guess-and-check rule set (Walonoski & Heffernan 2006b), with no validity figure.
- estimand.timing_lag: Cognitive Tutor Study One: the questionnaire was 'given along with the students' unit pretest', before a two-class-period scatterplot lesson in which gaming was measured, so goals come first and gaming follows within the same lesson (Spring 2004, second semester). ASSISTments: gaming rates come from the whole 2004-2005 school year of biweekly use, and the survey was an end-of-year survey, so goals were measured after the gaming period.
- estimand.contrast: correlation across students, item by item
- estimand.controls: none
- estimand.estimator: item-level r with F test
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: ages 12-14
- uncertainty.source_se: unspecified: only r and F printed (df 100 and 323)
- uncertainty.reference_reliability: unspecified: single items, not reported

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `no-effect`: performance-approach goals unrelated to gaming (|r| <= .1)

## The pattern's source (citation only)

- Baker et al. 2008 (≈0; −.21 to −.26)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Baker et al. 2008
