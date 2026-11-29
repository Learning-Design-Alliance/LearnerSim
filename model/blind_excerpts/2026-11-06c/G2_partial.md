# G2_partial: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: G2
- band: [-0.55, -0.09]
- source.citation: Baker, Corbett, Koedinger & Wagner 2004, CHI, doi 10.1145/985692.985741; Pardos et al. 2014, JLA 1(1), 107-128, doi 10.18608/jla.2014.11.6
- source.locator: Baker 2004 Tables 1-2 (gaming with post r -.38, with pre -.27; pre with post .32; partial -.34, F(1,59)); Pardos 2014 Table 9
- source.read_level: FULL
- estimand.population_age: ages about 12-14 (Baker: 70 students, 5 classrooms); Pardos: mostly Grade 8
- estimand.unit: partial correlation
- estimand.instrument: gaming: time-sampled field observation, about 8 per student (Baker); log detector A' .80, kappa .37 (Pardos); outcome: unit post-test (Baker), end-of-year MCAS (Pardos)
- estimand.reliability: gaming observation: about 8 sightings a student (low; not reported as a coefficient); test reliability not reported
- estimand.timing_lag: post-test at the end of a two-period unit (Baker); end of the school year (Pardos)
- estimand.contrast: between learners
- estimand.controls: pre-test and general achievement (Baker's printed partial); the pre-test only in the derived partial (-.32 [-.52, -.09])
- estimand.estimator: partial correlation; Fisher 95% interval
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: N 70 middle-school students, one Cognitive Tutor lesson
- uncertainty.source_se: Fisher 95% [-.52, -.09] on the derived partial (n 70)
- uncertainty.reference_reliability: gaming observation low (about 8 sightings a student)

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: gaming correlates negatively with post-test, controlling prior
- `size`: partial r in [-0.55, -0.09]

## The pattern's source (citation only)

- Baker et al. 2004 (≈3%; 11%; −.34)

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Baker, Corbett, Koedinger & Wagner 2004
- Pardos et al. 2014
- Baker 2004
- Pardos 2014
- Baker et al. 2004
- doi:10.1145/985692.985741
- doi:10.18608/jla.2014.11.6
