# N2_bottom: what a blind grader may read

Built by blind_excerpts.py. Grade from this file and the primary papers it names. Do not open the literature notes, [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml, out/, traces/, reviews/ or any ledger. A line marked removed may have quoted a model value; read the primary paper instead.

## The record (source side only)

- pattern: N2
- band: [-0.05, inf]
- source.citation: Bursztyn, L., & Jensen, R. (2015). How does peer pressure affect educational investments? The Quarterly Journal of Economics, 130(3), 1329-1367. https://doi.org/10.1093/qje/qjv021
- source.locator: abstract ('poor performing students improved slightly'); the leaderboard section and its tables were not read (the QJE text and the author copy were unreachable; NBER WP w20714, read this pass, holds only the SAT experiment and a one-paragraph summary of the leaderboard study, p. 7)
- source.read_level: ABSTRACT
- estimand.population_age: [removed by the filter]
- estimand.unit: number of questions answered correctly per student per day (days with no attempt recoded 0 when at least two classmates attempted a question that day); bottom-quartile change +0.1717 correct answers/day on a pre-change mean of 1.27 (+13.5% relative, derived 0.1717/1.27)
- estimand.instrument: course-platform log (catalogue code Obs); exact measure unspecified
- estimand.reliability: unspecified: not reported in source
- estimand.timing_lag: one month before versus one month after the change on 20 September 2011 (post period trimmed to one month to match about a month of pre-change use); robust to one- or two-week windows (Online Appendix Tables A.I, A.II, not read); the effect is not lagged: the top-quartile drop occurs on the first day
- estimand.contrast: after versus before the leaderboard was introduced (natural experiment), for students performing poorly before the change
- estimand.controls: student fixed effects; robust standard errors clustered by classroom; robustness to time trends and differential pre/post trends (Online Appendix Table A.III, not read); placebo change dates (218 alternate dates); classrooms with fewer than five students or not using the system before the change excluded
- estimand.estimator: [removed by the filter]
- estimand.observed_or_latent: observed
- age_status: OFF
- age_note: [removed by the filter]
- uncertainty.source_se: unspecified: the abstract gives no SE or interval
- uncertainty.reference_reliability: unspecified: not reported in what was read

## Clauses to grade

Grade each clause below by its id (evidence grade firm | soft | hazy | contested, with its codes). If the source supports a clause not listed, add it with a new id from dir, size, no-effect, interaction, ordering and say it is new.

- `dir`: low performers improve slightly when a leaderboard is introduced

## The pattern's source (citation only)

- Bursztyn & Jensen 2015

## Literature-note passages (filtered)

(none clean, or none cited: grade from the primary papers)

## Primary papers to read (fetch these; the excerpt is not a substitute)

- Bursztyn & Jensen 2015
- doi:10.1093/qje/qjv021
