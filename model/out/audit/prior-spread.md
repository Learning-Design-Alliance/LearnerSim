# Prior-knowledge spread: design note for David's memory decision B (4 Nov 2026; before any model change)

**Why.** Every learner starts year 1 near zero on its material (day-0 expected score mean .07, SD .04 against a spring
SD of .15–.20), so the spring spread is all this year's learning. The blind review
(reviews/2026-11-04-summer-targets-instrument-blind-review.md) ruled SU5 not readable, P13 report-only and SU1 restated
on such an instrument; the sources' prior-level variance is ≈ 3.5× the year's gain variance (NWEA, derived). David
chose to give the instrument prior spread before re-judging memory (B), keeping SP_FAIL meanwhile (C).

**What the repository holds (repo-memory, 4 Nov):** theta at build is 0.12·k̃·exp(0.2h) (no source for 0.12 or
exp(0.2h)); theta0 doubles as the forgetting floor's lower bound; v7b's adolescence cycles (`new_cycle`, CARRY .4,
unsourced) are the only multi-year logic; ST3a found stability from the start of year 2 (.87) inside K48's band where
day 0 (.53) was not, and parked a third year; no vertical scale; no NWEA or ECLS-K microdata registered (hsls09 has
grade-9 fall theta).

## Route 1: read the second summer (harness only; no model change)

The start of year 2 carries the spread built in year 1. Read the summer statistics on the summer after year 2, with
expected scores on a cumulative form (all 8 maths components) at the start and end of year 2 and after a second summer
(a branch, as `st3_stability` already does). **Feasibility first** (traces/summer2_instrument.py, spent seeds 0–1):
is var(start of year 2) / var(year-2 gain) near the sources' ≈ 3.5? If it is, route 1 is the instrument; the targets
are re-read on it (P13, SU1 and SU5 as the sources read them) and M1F / M1G are re-staged there.
Limits stated in advance: the prior spread is the model's own year-1 learning, not real heterogeneity accumulated over
earlier grades; year 2's components (q4–7) partly overlap year 1's only through q4; the second summer is closed-form
decay on a branch (no summer use).

## Route 2 (only if route 1's ratio is far from the sources): learners arrive with prior grades

Either a burn-in (simulate earlier grades through `new_cycle`, whose CARRY is unsourced) or a prior level drawn at build
on a set of earlier-grade components that the year's tests include, sized to the sources' prior-to-gain variance ratio
and stability (K48 ST1–ST2). This is a structural change to the world's start state with its own stub, review and harm
rule; it would also move every pattern that reads day 0 (P8, K48 rows, friend ties and class sorting read k̃ and h).
