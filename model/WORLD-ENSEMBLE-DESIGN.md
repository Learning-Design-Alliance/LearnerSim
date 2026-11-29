# World ensembles: rival models as configurations (draft, not adopted)

*2026-11-14. Drafted at the maintainer's request after the pilot emulator (`emulator/README.md`). A proposal for the
main session after flight 2; nothing here is registered. Run 4 (15-16 Nov) built the machinery and ran it on spent
targets (sections "Run 4" and "How to run an ensemble after flight 2"). It changes no pinned file. A rule here becomes
binding only when it is copied into [PREREGISTRATION.md](PREREGISTRATION.md) or PROCESS.md.*

## The question

Instead of validating one model and checking its rivals beside it, can the simulator be run as an ensemble of worlds,
each a configuration of rival component forms and parameter values? Design advice would then be judged by how much of
the not-yet-ruled-out ensemble agrees on it.

## What exists already

- **, the robust evaluation matrix** (OVERVIEW §5.5): when nothing separates a component from its rivals, every
  output is computed under each carried rival, and a verdict stands only where they agree. It applies one rival at a
  time, around one reference model.
- **Rivals are written down per component** in `mechanisms.yaml`: 29 components carry a `rivals:` list. Several
  are removal tests that are already constants (`R_INTRINSIC 0`, `DRIFT_SD 0`, `RATE_COMMON 1`, no item memory beyond
  the component), and some are alternative forms (the v7f spacing gap, the power law without a floor).
- **Flight 2's rival sweep** (`flight2_rivals.py`) is a different thing. Its rivals are explanations of one result
  in public data, read on Best-LR's residuals. They are not simulator worlds.
- **The rival audit** ([`RIVAL-AUDIT.md`](RIVAL-AUDIT.md), `rival_audit.yaml`, 16 Nov) writes all 123 rivals as configurations: which
  can be built as a switch now, which need new state or edges, and which targets could see them.
- **The pilot emulator** built the machinery (a Latin hypercube design, frozen copy, Gaussian-process emulator, Sobol
  indices, history matching) and found the bugs listed below.

## Proposal

**A world is a pair (s, θ).** s is a switch vector, one entry per component that carries rivals, each naming the form
in use. θ is the vector of the varied constants. The current model is one value of s.

**The ensemble is the set of worlds not ruled out.** History matching (Vernon, Goldstein & Bower 2010) rules out a
world when an emulated output sits more than the cutoff in implausibility from a target's band. The band's variance
is the target's own, plus seed noise, plus emulator variance, plus a structural discrepancy term. What remains is the
ensemble. No world in it is "the model".

### Steps

1. **Choose the switches.** Start with the rivals that are cheap to build as a switch and that some target can
   tell apart. The first candidates are the removal tests that are already constants, plus any rival whose form a
   conflict map points at (none so far; see below). Four to six switches at first.
   Each switch is a change to `world.py`, so the main session makes them after flight 2.
2. **Design.** Treat each switch as a categorical input to one design, not one design per configuration. About
   10 runs per input dimension (Loeppky, Sacks & Welch 2009), so 20 constants and 5 switches need about 250 design
   runs plus 30 for validation, about 4–5 hours on this machine at the pilot's rate. Give the emulator a kernel that
   handles categorical inputs, or fit one emulator per configuration when there are 8 or fewer.
3. **Targets in the right configuration.** Every spent target records the switch values it was tuned under
   (pilot bug 6). History matching reads each target only in a configuration that computes it.
4. **Discrepancy, set in advance.** The structural discrepancy variance per target is written before the run, for
   example as a share of the band's half-width, and never tuned to keep a configuration in.
5. **Rule out.** Report, per configuration, the share of θ-space not ruled out. A configuration with none left is
   ruled out on these targets. Report the targets that rule out each configuration, and the targets out of reach in
   every configuration.
6. **Judge design advice across the ensemble.** Compute each evaluator comparison (retrieval against restudy, and the
   rest) over a sample of the surviving worlds.
   - **Robust:** the sign agrees in every surviving configuration.
   - **Depends on the world:** the configurations disagree. Name which switch the disagreement follows. That switch is
     the target for fix-queue row 28, the design search that separates mechanisms: a study whose outcome would rule
     one side out.
7. **Held-out targets stay held out.** Use them to check the surviving ensemble once, after the matching, as now.

## Rules

- **No weighting and no averaging across worlds.** The rivals share code, data and authors, so they are not
  independent draws. Counting worlds that agree is not a probability. Climate multi-model ensembles hit the same
  problem (Knutti et al. 2010; Abramowitz et al. 2019).
- **A rival that rescues a spent target is not confirmed by it.** The target was used to tune the reference model, so
  the rescue is a reason to test that rival on held-out or new data, not evidence.
- **Equifinal rivals stay in.** Two configurations that no data can separate (step 4 of the path) both remain. The
  ensemble carries them, which is what lets the work go on without separating them.
- **A shared blind spot is not visible.** If every rival leaves out the same mechanism, the ensemble agrees and can
  still be wrong. The discrepancy term is the only guard, and the structure catalogue (OVERVIEW, the method table) is
  where candidates for a missing mechanism come from.

### What the emulator runs add

The pilot's conflict map found no conflicts, and its five unreachable targets were read in the wrong configuration
(pilot bug 6). Run 2 (`emulator/README.md`, "Run 2"; `emulator/out/v2/`) read every target in the configuration it was
fitted under (the v8g c2 stack). All five are then in reach at the default (implausibility .12–1.87 against a cutoff
of 3), 17.5% of the box survives, and 0 of 528 target pairs conflict. So neither run points yet at a rival form to
switch in.

Run 2 was weak evidence: only 6 of 33 targets moved beyond seed noise across the pilot's 20 constants, because the
tuned rows are governed by their own fitted constants, none of which it varied. Run 3 (`emulator/README.md`, "Run 3";
`emulator/out/v3/`) added 18 fitted constants (38 inputs, each bounded by its fit record's grid) at N 1500. Then 32 of
33 targets move beyond seed noise, median validation R² is .96, and the fitted constants carry .93–1.00 of the variance
on most tuned rows. The answer holds: 0 of 528 pairs conflict (lowest joint/product ratio .69), no group of 3–4
conflicts, and the 32 targets in reach at the default hold together on 0.033% of the box, about 6 times the product of
their own shares. The small region (0.022% of the box) is the calibration being pinned, not targets contradicting each
other. The one tension is G1R_pav (implausibility 3.63 at the default), moved only by G_PRACTICE and E_INNER: the known
limitation in fix-queue row 23. So the emulator runs still point at no rival form to switch in, and an ensemble run
must vary the fitted constants as run 3 did.

## Prerequisites from the pilot

From `emulator/README.md`, process bugs. The Status column says where each stands after run 4 (`emulator/README.md`,
"Run 4"):

| Pilot bug | Change needed | Status after run 4 |
|---|---|---|
| 6: targets tuned with the V8E2/V8E/V8F switches on, run with them off | `targets.yaml` records each target's configuration, and the run reads it (step 3) | Fixed in emulator/: `fit-config.json` (constant configuration) and `target-switch-config.json` (switch values tuned under). The run establishes which configurations compute each target (`out/v4/computed-in.json`) and reads it only there. The registry field is still for the main session (work queue rows 32, 36) |
| 4: every design point on seed 0, so the emulator's noise term collapses | Two or more seeds per design point, or a stochastic-kriging emulator that models seed noise | Fixed: a quarter of the points on two seeds, and a GP on point means with the exact within-point likelihood. Median nugget SD / seed SD .96 |
| 7: the "emulated" rule counts outputs that never move | Count an output as emulated only if its spread across the box exceeds seed noise | Fixed since run 2 |
| 8: interaction pairs computed only when 1 − ΣS > .10 | Compute T − S for every input; compute pairs for any input with T − S above a stated floor | Fixed: T − S for every input, and pairs among the inputs with T − S > .02 |
| 9: patterns.py computes 414 statistics to give 23 | A narrow entry point that computes only the kept targets | Fixed since run 2 by a wrapper (`emulator_v2.narrow`); patterns.py is not edited. Bit-checked at c000 and c111 in run 4 |
| 3: `shared/paths.scratch_root()` points at another a working copy | Fix the path helper (shared tooling, its own commit) | Open (EMU_SCRATCH set by hand) |
| Run 2, 14: `targets.yaml` bands disagree with the last registration's (DC1_near, DC4_near_minus_far, V8E_r_value_pre) | Reconcile the registry with the restated registration bands | Open (row 33); runs 3-4 score the last-registration band |
| Run 2, 15: the varied inputs were screened on other statistics, not the tuned rows | Done in run 3: 18 fitted constants added, N 1500 | Fixed. Run 4 kept the 26 that move a target, by a stated rule |
| Run 3, 16: the noise term collapses on 8 targets with one seed per point | Two seeds on a subset of points, or a noise floor from the default-model replicates | Fixed (as bug 4): none collapsed |
| Run 3, 17: the box ignored world.py's joint constraint on the V8F shares | Each constant's joint constraints recorded with its bounds (`emulator/fit-config.json`), and the design maps onto the allowed region | Fixed: `joint_constraints` chains, with the map built from them |
| Run 3, 18: the "emulated" bar is absolute, so a target spanning 16 noise SDs fails at R² .99 | Scale the bar with the target's spread, or add design points | Fixed: RMSE ≤ max(seed SD, .2 × net spread) |
| Run 4, 20: the search for a survivor exploits emulator variance at the box corners | A search point is a candidate, confirmed by a second wave of runs | Fixed (run 4, Amendment 2; caught by the floor) |
| Run 4, 22: the step-6 classifier calls a null "depends on the world" 13% of the time at 8 configurations | A stricter per-configuration threshold (about 3 SE) or more seeds per world, pre-registered | Open |
| Run 4, 23: the emulator is over-confident on 7 keys (coverage .75-.83) | A second wave, or more points where those keys pin | Open |
| Run 4, 25: the kernel handles only two-level switches | A categorical kernel for k levels | Open |

## Run 4: the first world-ensemble pilot (15-16 Nov)

Steps 1-7 ran end to end on spent targets, with the three clean switches as the rival configurations
(`emulator/README.md`, "Run 4"; `emulator/out/v4/`). A process check, not evidence.

- **The floor passed** after Amendment 2. A planted switch with an interaction was recovered, the planted-wrong
  configurations were ruled out by the right target, and the planted-right ones were kept.
- **All 8 configurations survive,** each on about 0.1% of the box. No target rules any configuration out, and none
  is out of reach in every configuration. The spent targets barely see these switches (group total index at most .04),
  so the three rivals are equifinal on them and all stay in.
- **Step 6.** E1 (spacing), E3 (restudy over retrieval), E8 (leaderboard, curriculum attempts) and E10 (game-based
  mastery) are ROBUST in sign. E2, E6, E7 and E9 are UNSETTLED near zero. None DEPENDS ON THE WORLD.
  - E10's size follows no_item_memory, about 5 times larger without it.
  - The known-answer failure E3 survives every configuration, so none of the three mechanisms causes it (row 30).

## How to run an ensemble after flight 2

Run 4 (`emulator/emulator_v4.py`) built every step above and ran it on spent targets. For a real rival ensemble:

- copy it to a new `emulator_v5.py`;
- take its freeze, hash check, job runner, flags-off check, floor and side-effect report from `lab/clone_lab.py`, not
  from run 4's hand-built copies (fix-queue row 39): "Building the next ensemble script" in `clone_lab.py`'s docstring
  says what goes where, and `emulator/discriminate_v1.py` is the worked example;
- rewrite its docstring as that run's pre-registration (switches, inputs, budget, floor, verdict strings) and commit
  it;
- run the commands below.

Nothing else needs building.

### 1. Add a rival switch

A switch is an entry in a module with `clean_switches.py`'s interface, installed from outside `world.py`:

- `SWITCHES` is a pure dict literal: `name: {"mechanism": <mechanisms.yaml id>, "set": {CONSTANT: value}, "what": ...}`.
  - The emulator parses it and never imports the repository's copy.
  - The configuration label's bit order follows its key order.
- `install(name, W, on=False)` sets each constant on the freshly imported world module and asserts it took. With
  `on=True` it installs world.py's own values (the no-op).
- **A rival form that is not a constant** (a different equation) first needs a switch constant in `world.py`, for
  example `FORM_X`, with 0 reading the current form and 1 the rival. That is a world.py change, so it waits for
  flight 2's pins to lift. After that it installs like any constant switch.

It must pass the tests `test_clean_switches.py` runs, with the new name added there:
1. **No-op bit identity:** installed `on`, build plus 90 school days is bit-identical to the plain base (every array,
   the random stream, the log).
2. **Build-time scope:** installed `off`, the module differs from a fresh import in exactly the switch's constants.
   Each of them is owned by the switch's mechanism in `mechanism_map.yaml` (`clean_switches.py --check`).
3. **Draw-aligned at build:** every build array and the random stream match the base.
4. **It acts:** a check that the mechanism really is off. Say what it observes.
5. **Mapped:** `mechanism_map.yaml` lists the ablation, naming its mechanism, with no over-reach.

The ensemble script also checks every job. Each switch constant must have taken, no varied constant may be a switch
constant, and the switch list must not have changed since the freeze.

**Scale.** k two-level switches give 2^k configurations. The joint GP shares strength across them, so the design
does not grow with 2^k, but each slice of the sliced design needs points. Keep at least about 8 per configuration,
or name a fraction of the configurations in the pre-registration. A rival with three or more forms needs bug 25 first.

### 2. Register a target's configuration

- **`emulator/fit-config.json` `rows`:** the constant configuration the target was fitted in (override string,
  statistic source, readout) and both bands (registry and last registration).
  - A varied constant under a joint constraint that world.py enforces goes in `joint_constraints`, as an ordered chain
    of (constant, power). The design map is built from it.
- **`emulator/target-switch-config.json` `rows`:** `tuned_under` (each switch's value when the target was tuned) and
  `fit_config`.
  - A new switch is added to `switches`, with `false` under every existing row, since those rows were tuned without
    it.
- **Which configurations compute a target is established by the run, never assumed.** A target counts as computed if
  it is finite on every centre seed and on at least 95% of design runs (`out/v<n>/computed-in.json`). It is read only
  there.
- **These files are drafts of registry fields** (work queue section 0, rows 32 and 36). Once `targets.yaml` carries the
  fields, the script should read the registry instead.

### 3. Commands

With `EMU_SCRATCH` set to the session's own scratch folder (bug 3), from `emulator/`:

    python3 emulator_v5.py freeze        # git show of the pinned files into the scratch copy; SHA-256 recorded
    python3 emulator_v5.py check         # full patterns.py vs narrow entry point, bit-identical at c0..0 and c1..1
    python3 emulator_v5.py trace         # closure: each job kind loads only the copy
    python3 emulator_v5.py corners       # constraint map, and W.build at corners, bounds, random points
    python3 emulator_v5.py plan          # sliced maximin design, sized from the check's timings
    python3 emulator_v5.py floor         # planted switch with an interaction; FLOOR FAIL = NOT READ
    EMU4_HOURS=1.9 python3 emulator_v5.py run    # resumable; relaunch until "0 jobs left"
    python3 emulator_v5.py match         # fit, history match per configuration, pick step-6 worlds
    python3 emulator_v5.py run-confirm   # only if match printed PENDING CONFIRMATION; then match again
    python3 emulator_v5.py run-eval      # evaluator comparisons in the step-6 worlds
    python3 emulator_v5.py report        # Sobol, step-6 verdicts, pipeline verdict -> out/v<n>/emulator.json

Commit `out/v<n>/`, then delete `$EMU_SCRATCH/emulator-runs-v<n>`.

### 4. Run time (measured in run 4, 3 workers at nice 10)

- **A target run** (narrow patterns.py plus the self-concept job, N 1500) takes about 90 s, the same in every
  configuration (88-91 s).
- **An evaluator world-seed** (5 designs and no_quitting, N 400) takes about 55 s.
- **One configuration** in run 4's design cost 57 target runs: about 1.4 worker-hours, or 30 minutes of wall time.
- **The whole 8-configuration run** took about 4 h 50 min of wall time:

| Stage | Wall time |
|---|---|
| Target jobs | 3 h 55 min |
| Step-6 evaluator jobs | 20 min |
| Check, floor, matching and report | about 35 min |

- **Scaling:** the design is about 10 points per input, so it is fixed by the number of inputs, not the number of
  configurations. 16 configurations at about 8 points each, with 27 inputs, cost about the same as run 4.

### 5. Still open

- **Registry and tooling:** bug 3 (shared/paths.py); bug 14 and row 33 (bands); the registry fields for each target's
  configuration (rows 32 and 36).
- **Run 4's bugs:** 22 (the classifier's false "depends" rate: fix its threshold in the next pre-registration); 23 (the
  emulator is over-confident on 7 keys); 25 (rivals with three or more forms).
- **The spent targets cannot separate these three rivals.** Before a real ensemble can rule a rival out, it needs
  targets that see the switches: row 28 (a design search for separating studies) and row 35 (an item-teaching-value
  target).
- **Held-out targets:** the check of the surviving ensemble against them (step 7) was not run. It is the main
  session's, once, after flight 2.

## What it cannot do

- It cannot invent a rival that nobody wrote down. A target out of reach in every configuration says a mechanism is
  missing; it does not say which.
- The 129 judgement constants the pilot did not vary stay fixed in every world. One of them may be the real
  cause of a conflict.
- On spent targets it is a process check, as the pilot was. It becomes evidence only on targets that were not used to
  build any configuration.

## Relation to other work

- **The fix queue:** the main session takes this up after flight 2 with the switches in step 1. Row 28 (the design
  search) uses its output.
- **State estimation (E3):** separate. E3's filter runs on any world's answer log, so the ensemble can also report E3's
  recovery per configuration, which is the climate idea of testing a data-assimilation system against several
  "truths".

## References

Abramowitz, G., et al. (2019). ESD Reviews: Model dependence in multi-model climate ensembles: Weighting, sub-selection and out-of-sample testing. *Earth System Dynamics,
10*, 91–105. https://doi.org/10.5194/esd-10-91-2019

Kennedy, M. C., & O'Hagan, A. (2001). Bayesian calibration of computer models. *Journal of the Royal Statistical
Society B, 63*(3), 425–464. https://doi.org/10.1111/1467-9868.00294

Knutti, R., Furrer, R., Tebaldi, C., Cermak, J., & Meehl, G. A. (2010). Challenges in combining projections from
multiple climate models. *Journal of Climate, 23*(10), 2739–2758. https://doi.org/10.1175/2009JCLI3361.1

Loeppky, J. L., Sacks, J., & Welch, W. J. (2009). Choosing the sample size of a computer experiment: A practical
guide. *Technometrics, 51*(4), 366–376. https://doi.org/10.1198/TECH.2009.08040

Vernon, I., Goldstein, M., & Bower, R. G. (2010). Galaxy formation: A Bayesian uncertainty analysis. *Bayesian
Analysis, 5*(4), 619–669. https://doi.org/10.1214/10-BA524
