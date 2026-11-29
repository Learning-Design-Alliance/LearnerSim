# KPa_diff: target and harness check (PROCESS.md 5.4)

History matching: 0 of 360 runs in band; observed −.009 to +.102, base +.039 (`out/HISTORY.md:44`, `:48`).
One-at-a-time sensitivity found only TEACHER_KNOWS×0.5 (+.063) and AUTOMATED×0.5 (+.069)
(`out/SENSITIVITY.md:51`). CUE_EVERY was in that map but did not register.

## 1. Target
- Band .20–.45 (`patterns.py:63`). Registered at `[PREREGISTRATION.md](../../PREREGISTRATION.md):241`: at year end, accuracy on
  school-framed minus everyday-framed trap items of misconception components. Source: K1-a,
  "Steinberg & Sabella 1997 via Bao & Redish: 90% vs 54%".
- Note: `a literature note:145-150`, pattern at `:254`.
  It flags the figures as secondary (`:270`).
- What the source measured (Bao & Redish preprint, physics/0207069, checked for this note):
  - **One** pair of Newton's-first-law items given to Maryland engineering-physics students after
    instruction: a sphere on a platform lowered at constant velocity, against an elevator lifted by a
    cable. The pair is quoted as an illustration of context dependence.
  - Results: 90% right on the physics-like item, 54% on the everyday item, 36% chose the intuitive
    answer. N is not given.
  - The article's title ("multiple-choice diagnostics and complementary exam problems") suggests
    one item was a multiple-choice diagnostic and the other an exam problem. Format and stakes may
    therefore differ. Unverified: the full text is closed.

- **Read 9 Nov 2026 (Sabella 1999 dissertation, ch. 4):** the 54% item is FCI 18 (multiple choice, elevator
  raised); the 90% item is a graded open-ended exam problem (ball on platform lowered); N = 28, spring 1996. Both are
  physics contexts, so the pair measures format, not everyday framing. Ungraded 1999 follow-up: open-ended 84/76%,
  multiple choice 40/60% (down/up). 10 of 13 FCI errors were the intuitive answer.

## 2. Harness
`kp_end` (`patterns.py:904-931`) runs on a branch at year end, over every misconception component
(`world.py:702`; 10–11 used). It compares the school-framed trap items with the everyday-framed
ones (`trap_items`, `patterns.py:872-875`), for all learners. The answer comes from `answer_kind`
(`world.py:1436-1444`):
- "right" is drawn from the logistic response and does not depend on framing;
- the fragment overrides it when sigmoid(MIS_K (priority − share of limit × schema cue)) exceeds
  the learner's stable threshold (`fires`, `world.py:1020-1026`).
Framing therefore acts only through the cue and the priority in that framing:
- The cue starts at 1 in school framing and at CUE_EVERY = .7 in everyday framing (`world.py:719-720`).
- Weekly refutation raises both cues toward SC_MAX = 1.6 (`world.py:1400-1411`).
- Practice is school-framed (`world.py:267`). Correction after an error raises the school cue,
  with a 30% spill to the everyday cue (`world.py:907-918`).
- 30% of learners have no fragment at all (MIS_PREV, `world.py:707`).

## 3. Design differences (seed 0/1 diagnostics, N = 500, base constants, run in memory)
1. **Level of the population.** The source's learners score 90% on the school-framed item. The
   model's learners score .32 / .26, at share of limit ≈ .30. Because "right" multiplies (1 − fire),
   the gap is capped by the level. Among learners who got the first 1, 2 or 3 school items right,
   held-out school items score .65, .75 and .80–.85, and the gap grows to .12, .14 and .14–.18.
   Matching the level explains most of the distance from .03 to the band, but not all of it.
   The low level is itself a model failure, the same one KPb_strong shows (.33 against .55–.75).
   It is not something the harness can correct.
2. **One illustrative item pair vs a mean over all trap items.** A pair quoted to show context
   dependence is plausibly one of the strongest. Using it as the band for the mean of all items
   overstates the target. The size is unknown: no second isomorphic-pair study is in the repo.
3. **Format/stakes** (if exam vs ungraded diagnostic): would inflate the source's gap. Size unknown.
4. **Prevalence:** learners without the fragment add 0 to the gap. Dilution is at most ×.7.
5. **Timing** (after instruction vs year end, 4–10 months after teaching): similar in both.
   **Denominator** (same learners on both framings): matches.

## 4. If the design matches: missing process
At matched level, the framing effect on the fragment's logit is MIS_K × frac × (sc_school −
sc_everyday). That is 4 × .30 × (1.41 − 1.13) ≈ .34 logits at year end. With the year-end cue gap of
.28, no frac ≤ 1 gives school ≈ 90% and everyday ≈ 54% together (that needs a gap of about 2.8
logits). Two things close the gap: teaching that refutes in both framings, and the spill. The
missing process: knowledge stays tied to the context where it was learned. Gains in the schema cue
from school-framed practice and teaching should transfer to everyday framing only through something
like a transfer span. The span machinery exists for short items (`span`, `world.py:1266-1267`) but
is not used for framing. Refutation in "both framings" should be the exception, as in teachers who
use everyday examples.

## 5. Verdict: UNCLEAR
Two things together cause most of the gap. The band takes one illustrative item pair at a 90%
school level, and the model's trap accuracy is too low, which is a KP-b failure. Even at matched
level, a .04–.08 shortfall remains, which looks like a missing mechanism. To settle it:
1. read Steinberg & Sabella 1997 in full (format, stakes, N), and find whether 36 points is typical
   for isomorphic pairs (a K1 literature strand);
2. register a level-matched secondary statistic (held-out school vs everyday among learners with
   school items right, as in §3.1).
If both point to ≥ .20 at matched level, the verdict is PLAUSIBLY STRUCTURAL (§4). A band change
from (1) would fall under the correction rule.
