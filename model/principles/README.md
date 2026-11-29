# Principles table and alignment checker (v0)

The programme's roadmap of 11 Nov 2026, section 9, uses 1 and 2, with the intake of section 3.

**Asked.** For the 20-25 principles most used in learning design, give the claim, the source and its evidence
grade, the simulator mechanism it would act through and that mechanism's status and evidence level, boundary
conditions as fields a product intake can answer (with direction and evidence level), benefit timing and short-term
costs, tensions with other principles, and whether the mechanism was tuned to the same literature. Then build a
checker: a pattern plus an intake in, flags out.

**Files.**
- `principles.yaml`: the table (24 principles, 96 boundary conditions, 13 tensions, 2 intake-only checks, 9 catalogue
  patterns mapped). Its header states the coder, the sources, the level scale and the circularity rule.
- `PRINCIPLES.md`: rendered from the table and the live model files (`python3 check_alignment.py --render`).
- `check_alignment.py`: the checker. Its docstring is the design record.
- `test_check_alignment.py`: 23 tests (`python3 test_check_alignment.py`).
- `examples/`: three worked patterns with intakes; `out/`: their outputs (`out/examples.json`, `out/*.txt`).

**What came back.**
- 17 of 24 principles act through a mechanism the simulator has, all at level 1. In 7 of the 17 the mechanism exists
  but the design lever does not. None reaches level 2, because no principle's own model check is carried in
  STATUS.md: SP1 and P9 have "target in doubt"; P4, IL1, D1, Z1, Z3, P12, RF1, B1 and W1 fail; AT5 is fragile.
  Seven are not represented: self-explanation, feedback timing, redundancy, dual coding, concreteness fading, goal
  setting and choice. Of the 13 principles with a model check, 8 are circular and 2 partly so: the target band or
  mechanism form comes from the principle's own literature. Only mastery and the two load principles are not.
- Of the 96 boundary conditions, 75 are level 1 (literature). 6 are level 3, because they use our own PISA 2022
  anxiety and self-efficacy x item-demand moderators (one source, item demand only). 1 is level 2: in the programme's
  ASSISTments analysis (ATTR-1), a motivational message raised non-completion. 14 are level 0, where the wiki gives an
  untested proposal or this table extends a finding by analogy.
- A learning-pattern catalogue for course design was found (31 named patterns). Nine of its patterns are mapped to principle ids, so a
  pattern can be checked by name (`{catalogue: "<name>"}`).

**Worked examples** (`out/*.txt`).
- Third graders on eighth-grade content, with a timed race and a class leaderboard. The checker raises a
  difficulty-mismatch warning, reads prior attainment as novice (assumed), flags public ranking for under-12s as
  violated, and flags retrieval by novices and young children as at risk. It asks about motivation (a violated flag
  if intrinsic), anxiety (level 3 if high) and five other fields.
- Self-motivated adults with timed spaced flashcards, a leaderboard and mixed decks. Seven flags: completion points
  on an intrinsic population (violated); interleaving word lists that cannot be confused (violated, twice); spacing,
  retrieval and interleaving left to the learner's own order (at risk). It asks about one field, anxiety, because
  the retrieval is timed.
- A mixed-attainment class: worked examples, then fading, then mixed practice, then a mastery check. The checker
  flags guidance level against the mixed class and wide spread, and mixed practice and retrieval with no delayed
  check. It names two tensions: mastery against interleaving, and examples against retrieval for the same session
  time. Self-explanation is not represented in the model.

**Limits.** One AI coder and no second coder: the table may flag a design for a person to look at. It may not be
used as a predictor, target or gate until a blind second coder, at least one of them human, has coded a sample. No
population defaults by age band yet (roadmap section 3, rule 1). Unknowns are asked about, never guessed. No corpus
is read.
