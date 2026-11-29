# D0014 The design evaluator moves with V1

Recorded 23 Nov 2026. Decided by the maintainer (David), the same day.

**Decision.** The design evaluator (`model/evaluator/`) lives in this repository with the simulator, and is released
with the first version (V1). It runs a written design (a pack, or a pattern of packs, for a stated population) through
the simulator across a small ensemble of plausible worlds, and reports what the simulated learners did, with ranges,
evidence levels and a log of what the simulator cannot represent. Its key comparisons (E1-E10: spacing against massed
practice, worked examples against problem solving, a leaderboard against none, game-based mastery against one drill
session; each is listed in `checks/EQUIVALENCE.md`, section 4) are where V1's design advice comes from.

With it came what it reads: `model/clean_switches.py`, `model/rival_coupling_cc.py` and `model/discrimination_v2.py`
(the worlds it runs), `model/principles/` (the principles table and alignment checker its reports carry), the
certainty board's rows it takes evidence levels from (`model/certainty/board.yaml`; it reads only each row's `id` and
`level`), and the frozen pattern table the alignment checker reads (`model/out/ledger/pattern-status.json`).

**Why.** V1's design advice is the evaluator's output. Keeping the evaluator elsewhere would leave the advice without
the code that produced it, so nobody could re-run or check it.

**What does not change.** The evaluator's output is descriptive simulation on spent development seeds. It is not a
validated prediction, and not a claim about what a design would cause in real learners (the attribution gate that
such a claim needs has no targets yet). Its harness flag in the release base (`evaluate.R58_DESIGN_FIX`, D0002)
applies here as written there. The equivalence of the moved code with the code it was copied from is recorded in
`checks/EQUIVALENCE.md`, section 4.

**Reasons restated here** (the evaluator's comments cite these by date):

- 12 Nov 2026: the ablation switches were built, then landed on `world.py`; six arms were found defective the same
  day and fixed as default-off switches, and nine values that rested on a defective arm were held provisional.
- 19 Nov 2026 (the maintainer): model flag rows adopted, among them row 184 (b), which gives restudy the sitting slot
  of a retrieval pass when quitting is on; and row 222, which models agentic engagement and "who explains" as rival
  explanations with uncertainty rather than as fixed gates.
- 20 Nov 2026 (the maintainer): the misconception statistics re-baselined on the misconception-only count (row 251);
  `ELIM_NO_CORRECT` 1 (row 250) and `OCC_PT_SD` 4.79 (row 263) on by default; the restriction that read
  `no_forgetting` only on a G9-off base lifted (row 220).
