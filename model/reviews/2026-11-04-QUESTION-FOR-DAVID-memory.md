# A decision for David: the memory rule (4 Nov 2026)

Pre-escalation review done (PROCESS §13 rule 9: reviews/2026-11-04-memory-ordering-pre-escalation.md), and a blind
target review of the summer targets (reviews/2026-11-04-summer-targets-instrument-blind-review.md). Records:
out/audit/memory.md §11–15, PREREGISTRATION "Stub M1F" and "Stub M1G". Spent seeds only; nothing registered.

## The situation in plain terms

- **The current rule is known to be wrong.** When a learner fails a question and is then shown the answer, the model
  shortens how long that topic is remembered (SP_FAIL .85). No source supports that; with the answer shown, a failure is
  at least a restudy.
- **Removing it breaks patterns the model passes now.** On spent seed 0, removing it (M1F) loses eight carried patterns
  (AT3, AT5, M2, M3, N2, P1, P8, SP1) and gains three (AT4, KP-c, P2); on seed 1 it loses eight (AT3, AT4, B1,
  KP-b, M3, N2, P9, Z3) and gains four (KP-c, P2, P4, PS1). Lost on both: AT3, M3, N2. A version with the success
  gain re-sized (M1G) loses a similar set (P13, M3, AT3, N2 on both seeds).
- **Why:** the wrong rule has been holding several things in place. Memories now last far longer, so the year's
  learning is kept more, and patterns that were calibrated while the shrink was in place move.
- **The summer statistics cannot settle it on this instrument.** Every simulated learner starts the year near zero on
  its material, so the spring spread is all this year's learning. The blind review ruled SU5 (the counted test I had
  planned) not readable here, P13 report-only, and SU1 restated. Under PROCESS §10, those corrections came out of the
  triage of the memory candidates, so they cannot serve those candidates unless you decide.
- **What does discriminate:** the school-knowledge retention row (H2 layer 3: 67–75% of the year's gain kept after a
  year of non-use). The current rule keeps 63–65%, just below; removing the shrink keeps 72%, inside.

## The decision

**How should the model treat a rule that is known to be wrong but that other patterns now depend on?**

- **(A) Fix memory and re-fit what depends on it in one stub.** Remove the shrink and re-calibrate the year's learning
  rate (and whatever else the losses point to) against sourced rows. Faster to a correct memory rule. Cost: many
  patterns move at once, so harm is hard to attribute, and more calibrated rows.
- **(B) Fix the instrument first, then memory.** Give learners a spread of prior knowledge (or read the summer after
  year 2), so the summer targets become readable as the sources read them; then judge the memory fix on them. Cleaner
  evidence. Cost: the slowest; a structural change to the world's starting state.
- **(C) Keep the wrong rule for now, disclosed as a compensating constant.** Nothing breaks today. Cost: a known-wrong
  rule keeps setting how long things are remembered, and every pattern that reads memory inherits it.

**Also yours under §10:** whether the blind review's target corrections (P13 report-only, SU1 restated, SU5 not
readable) may be applied to the memory candidates.

My recommendation: **(B), with (C) as the state meanwhile.** The summer statistics are the natural test of a memory
rule, and they cannot be read until learners carry prior knowledge; fixing memory first would re-fit the year's
growth against an instrument we already know is off. The other lines (chunking, coupling) do not wait on this.

## David's decision (4 Nov 2026)

"go with B for memory, keep C meanwhile."

- **B:** give learners a spread of prior knowledge (or read the summer after year 2) so the summer targets are readable
  as the sources read them; then judge the memory fix on them.
- **C meanwhile:** SP_FAIL stays, disclosed as a compensating constant (known-wrong form; EQUATION-AUDIT, model page).
- The §10 question (may the blind review's summer-target corrections serve the memory candidates) was not answered and
  is moot for now: the candidates will be re-staged on the new instrument, where the targets are re-read under B.
