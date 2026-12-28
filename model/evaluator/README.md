# Pattern / pack evaluator (proof of concept, v0 11 Nov 2026; harness v1 12 Nov)

The programme's roadmap of 11 Nov 2026, sections 3 (intake), 4 (synthetic user model) and 9 use 3
(simulate patterns as designs).

**Everything this folder outputs is descriptive simulation on spent development seeds, not a validated prediction.**
The mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not
independent evidence. No held-out target value and no pass/miss record was read; nothing private was read.

## What was asked

Give the evaluator a learning design (a single pack, or a pattern of packs in order) and a target learner population.
It says what the whole-learner simulator predicts for those learners, with ranges across plausible worlds and the
evidence level of the mechanisms each output rests on, shows the alignment checker's flags beside it, and above all
keeps a **hole log** of everything the model could not represent or had to assume, so the holes can be shored up with
studies, external data or code fixes (David).

## What came back

Five example designs, N 400 learners, spent seeds 0-2, 4-21 worlds each (189 jobs, about 18 CPU minutes), harness v1 (12 Nov; below). **Run again on 27 and 28 December 2026.** The reports had not been simulated again since November,
and the simulator's defaults have changed since then, so several answers are new. Proportions are proportion correct on 40 items on the design's two target skills. "Level" is the evidence level of the weakest row the
number rests on (`levels.yaml`). "Unsure": the default world names a direction, and at least one counted world doesn't put that side ahead, by half a percentage point or more on a test score (`unsure.py`).

| design | what the simulator says | level |
|---|---|:-:|
| (a) spaced retrieval vs massed practice, ages 8-11 | spaced beats massed at 30 days by +0.056 (range +0.020 to +0.078, all 12 counted worlds agree). Massed restudy is behind both, but **unsure** against massed practice (−0.042, range −0.050 to +0.042): under the older rule for forgetting it is ahead. Switching the older of two spacing rules off (`space_off`) leaves the spaced advantage in place (+0.059), and so does switching quitting off (+0.057): neither carries it. The main memory rule, which also makes learning last longer after a gap, is on in every version here but `older_memory`; `no_lengthening` turns both off, when a design asks for it. In November massed restudy was ahead of both, and the spaced advantage was practice lost to quitting. | 1 |
| (b) worked examples then fading vs problem solving, mixed class, ages 9-10 (a pattern of 3 packs) | better overall by +0.020 at the end, **unsure** (range −0.009 to +0.024, 73% of worlds): with mental load playing no part there is no difference (−0.001), nor is one shown if learners forget twice as fast. Every third of the class gains about the same (+0.017 to +0.023). In November it was slightly worse. Self-explanation is in the design and not represented. | 1 |
| (c) third graders, above-grade content, leaderboard, timed checks | the leaderboard changes nothing the designer asked about (immediate −0.003, worlds split; self-concept −0.001); it lowers ordinary optional practice by about 1.4 attempts per learner over the window (95% of worlds: not where a leaderboard is taken to leave optional practice alone). Timing, points and anxiety are not represented; the "above grade" content is an approximation. | 1 |
| (d) catalogue "Game-Based Mastery Learning" for adult Italian vocabulary | OUT OF RANGE (age and domain): run as an extrapolation in the fact paradigm. The pattern's spaced mastery rounds beat one drill session at the end (+0.55) and at 30 days (+0.48, +0.29 to +0.48). Shows what the machinery does, not what adults would do. | 0 |
| (e) single pack: teaching page plus six checks per skill, one sitting | 0.506 at the end, 0.461 at 30 days; completion 0.77 (23% of sittings end in quitting). Elaborated feedback has no rule of its own; items per skill (6) is not settable. | 1 |

**What harness v1 changed in November (v0, 11 Nov, in brackets; these numbers are from before the December run above).** Absolute levels fell by .05-.09 in every component design (a:
massed 0.232 at 30 days [0.322]; e: 0.508 [0.560]), because the design lesson now runs the curriculum's attachment path
(an unencoded lesson gives G_UNANCHORED, 1/8, of the gain) and the check reads the targets' own item difficulties; the
two changes were made together and are not separated here. Comparisons: (a) the spaced advantage grew (+0.016 [+0.010]
at 30 days) and is now wholly carried by quitting (−0.001 with quitting off [+0.005]); restudy's lead doubled (+0.063
[+0.032]). (b) the overall difference became a direction (−0.007, "lower" [−0.004, unclear]), and the bottom third's
gain vanished (+0.001 [+0.006]). (c) the immediate difference changed sign inside noise (−0.002 [+0.003]); the
practice-volume effect held (−1.0 [−1.3]). With item memory off (no_item_memory, the `product_safe` configuration), (a)
reads +0.014 and +0.060: no conclusion depends on the dataset-derived item-memory constants.

**Hole log.** 53 distinct holes (`HOLES.md`, ranked; `out/holes.json`, machine-readable; per design in
`out/<design>.md`). The top of the ranking (designs affected x decision importance), grouped:

1. Five board rows cap every performance and completion output at level 1: effort-state, memory-forgetting,
   observation-measurement, response-and-within-task-learning, and the completion output itself (study).
2. Long sessions extrapolate school_day's fatigue (−.05 effort per attempt) and quit rule far beyond the 2-6 attempts
   they were set on (study: within-session fatigue by position).
3. `no_forgetting` does not stop forgetting (code fix; ablation-specs section 3). Not visible in these designs: a
   half-life capped at 2000 days loses almost nothing in a 30-day check, so here it behaves as intended; it is kept
   out of every range anyway.
4. Two lesson paths, and a check that ignores the world's item table (code fixes in world.py; both now worked around in
   the evaluator, and labelled so in the log).
5. Anxiety: a measured moderator (PISA, level 3) with no state in the simulator, and no anxiety output (code fix).
6. The leaderboard acts only on optional practice volume (study).
7. A design comparison not carried by the lever named: (a)'s spaced advantage survives switching the older spacing rule off
   (study). That doesn't show that something other than spacing carries it: see `space_off` and `no_lengthening` in `levers.yaml`.

**Code findings** (`levers.yaml` `code_findings`): `help_ok=False` turns off hints *and* rapid guessing, gaming and
attribution, so five patterns.py harnesses simulate learners who never disengage; `case_lesson` and `lessons()` set
half-lives differently; `test_score` ignores the world's item table, so a check's difficulty cannot be set; `restudy()`
does not touch item stability. None is fixed in world.py, which flight 2 pins. Each is **worked around in the evaluator;
the fix belongs in world.py (main session)** (harness v1, below), and the hole log says so in its remedy.

## Harness v1 (12 Nov 2026): clean switches and workarounds

world.py, the `rival_*` files and flight 2's pinned files are untouched; everything is an override or an install-style
patch from this repository's own files, each with a test.

- **Clean switches** (`../clean_switches.py`, constant overrides only): `no_item_memory` (MEM_FAST, MEM_DUR 0),
  `no_lesson_attachment` (ENC_FLOOR 1, BETA_LAMBDA 0), `no_chunks` (DISC_H0 0). `../test_clean_switches.py`: each at
  its "on" value is bit-identical to the base (every world array, the log and the main stream, after build and 90
  school days); installed, each changes exactly its constants, every one owned by its mechanism in
  `../mechanism_map.yaml`; each acts. They are in the map's ablation list (`mechanism_map.py --check`: 5 failures, all
  pre-existing, down from 6) and in this evaluator's worlds. `no_anchor_encoding` is relabelled a partial
  lesson-attachment arm; coupling uses the clean growth-coupling switch (`no_growth_coupling`, rival_coupling_cc GC 0).
  No design runs `no_chunks`: the evaluator practises single components, and chunking acts on composite items.
- **Discrimination for the three new arms** (`../discrimination_clean.py`; discrimination v2's machinery by import,
  its base runs on spent seeds 0-9, the arms on 0-4; aggregate `../out/discrimination-v2/clean-switches.json`): one
  held-out staged value changes, P1_gain_1101b no to yes (no_lesson_attachment z [sealed], just above the |z| 3 line);
  P4_expert, IAFM_theta and IAFM_theta_below_mastery stay yes with a new mover (no_lesson_attachment −[sealed], [sealed],
  +9.0). no_item_memory and no_chunks move no held-out key. Staged as `clean_switches` notes inside each entry's
  `discriminating_staged` block; no live `targets.yaml` field was edited. v2's own z values reproduce to 5e-5.
- **Workarounds** (`workarounds.py`, `test_workarounds.py`, 9 tests): (a) hints off is `attempt(hints=False)`, an
  install-style wrapper that sets HELP_PROP 0 for the call and keeps help_ok True, so rapid guessing, gaming and
  attribution still run (tested against help_ok=False, which stops all three); (b) checks use
  `test_score_items`, test_score's fixed form with each item's difficulty from the world's item table (the copied
  scoring is bit-identical to `W.test_score`; a harder item table now lowers the score, which it did not); (c)
  `restudy` adds one practice item's study stability to `W.restudy` (an approximation: which item, one per restudy);
  (d) one lesson path, the curriculum's: `lesson` is lessons()'s body targeted at the design's learners and components
  (bit-identical to `W.lessons` on the curriculum's lesson day). Every run record and aggregate carries `harness`.
- **`run: {product_safe: true}`**: MEM_FAST and MEM_FAST_DAYS are dataset-derived from a separate programme study (exposure;
  `../out/audit/constant-provenance-2026-11-12.md`, rank 1), so this option runs every world with `no_item_memory`,
  writes to `runs/v1/<design>-product-safe/` and `out/<design>-product-safe.*`, and labels every output. The default
  stays the research configuration. No example design sets it; its `no_item_memory` world is the preview.

## How it works

- `SPEC.md`: the design spec (population, content, packs and patterns, checks). Population, content and arms are read
  only through `compile.adapt()`, the adapter boundary for specs for learner analysis,
  pack metadata and pattern artifacts, drafted outside this repository.
- `levers.yaml`: every spec field and what it maps to (maps / approximates / hole), the plausible worlds with their
  status (clean, over-broad, incomplete, broken, parameter, sensitivity), the outputs and the rows they rest on, the
  catalogue defaults, and the code findings.
- `compile.py`: spec to run plan, mapping table and compile-time holes. `evaluate.py`: runs plans (one process per
  design x world x seed; constants set before build, never edited; arms on branches of one warm world), aggregates,
  runs `../principles/check_alignment.py` on each arm, and adds the holes the runs themselves reveal (a comparison
  that survives switching its mechanism off; a lever null that changes nothing; a comparison carried by quitting).
  `report.py`: renders `out/` and `HOLES.md`. `ties.py`: where two arms give every learner the same result, the report
  prints a sentence in place of a difference of 0 (what it misses is in its docstring). `unsure.py`: where the default
  world names a better design and a counted world doesn't put it ahead, by half a percentage point or more on a test score, the report calls the answer unsure and says what it depends on. `design_contrast.py` (D0056) runs four paired-arm design contrasts at a
  search unit's own constants and seed, beside their ablation worlds, and writes their keys. Every hole carries a scope: pack, pattern, population, output, world or
  code, so pattern-level gaps (order, gaps and progression between packs) are kept apart from pack-level ones.

```
python3 compile.py designs/a-spaced-retrieval.yaml     # mapping and compile-time holes, no simulation
python3 evaluate.py run --workers 2                    # all designs; raw runs in runs/ (gitignored)
python3 evaluate.py aggregate                          # out/<design>.json|.md, out/holes.json, HOLES.md
python3 test_evaluator.py                              # 42 tests: compiler, packs and patterns, hole log, switches
python3 test_workarounds.py                            # 9 tests: the four world.py workarounds against world.py
```

## Limits

- The worlds are a small ensemble chosen by hand: the parameter settings (KC_HALF and SP_G2 halved and doubled, G_STAB
  halved and doubled) are judgements, not ranges a source left open. Three seeds; ranges are not confidence intervals.
- The harness choices are approximations of their own and are logged as holes: a copied lesson body (one lesson
  kind), session fatigue extrapolated, sessions moved off weekends, prior attainment read as general maths level,
  above-grade content as scaled knowledge, restudy with no time and one item per restudy. The copies in workarounds.py
  are tested bit-identical to world.py today; a change to lessons() or test_score must be copied (the tests fail if
  not).
- Evidence levels come from the board as committed; the board's mechanism rows were set from ablation shifts and ranks
  only. Model-coded principle flags (one AI coder) are prompts, not predictions.
- The evaluator assumes no built-in adaptive scheduler: a schedule or mastery rule in a design is one the author builds into
  the pages.
