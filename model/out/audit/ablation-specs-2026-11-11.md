# Ablation specs: the mechanisms with no ablation and the ablations that over-reach (11 Nov 2026)

Written from the ownership map (`mechanism_map.yaml`, checked by `mechanism_map.py --check`, derived facts in
`out/audit/mechanism-map.json`) and a runtime scope check of every existing ablation (`mechanism_map.py --verify`,
`out/audit/ablation-scope-verify.json`: spent seed 0, N 200, build plus 50 school days, one fresh interpreter per arm,
world arrays compared by hash). Nothing here is implemented: world.py, the frozen `rival_*` files and the files flight 2
pins are untouched. No target value was read.

## 0. How ownership was decided, and what the check does

Each constant's read sites come from the code (subsystems.Analyzer over world.py: 806 statement-level reads of 378 constants;
three are never read in world.py: TYPING, TR_COST, INSTR_2C). Each read is attributed to a mechanism by the equation spans of
`code_anchors.yaml` or by the function's owner (`functions` in the map; 12 functions are hubs that integrate
several mechanisms, 4 are shared helpers). The owner of a constant is the mechanism whose causal claim it parametrises; it is
`shared` when one value parametrises links in several mechanisms' claims, and `infra:<area>` for scaffolding (population,
curriculum, calendar, item layout, enumeration codes, the two adopted retrieval-credit corrections, a harness-only
switch). A read inside another mechanism's function must be either shared or declared as a `channel` with a reason (25
channels, e.g. rich_score restating the response, load and effort equations).

`--check` fails when a constant has no owner, a `read_in` list is stale against the code (a new read forces a
re-review), a function is unclassified, an undeclared cross-mechanism read appears, or an ablation changes a constant
(or patches a function, or has a recorded value-level interaction) belonging to a mechanism it does not name. It
reports, without failing: mechanisms with no ablation, ablations that bundle several paths of one mechanism, arms that
change nothing, incomplete arms, and owners that differ from mechanisms.yaml's `constant_names`.

**Current result: 6 failures** (no_coupling, no_forgetting, no_goals, no_belonging, no_teacher_refute,
no_anchor_encoding; section 3), and 13 mechanisms with no ablation (the 12 of the dossier plus help-seeking-gaming,
whose only arm is goals-behaviour's). Owners differing from mechanisms.yaml: CLASS_SIZE, ITEMS_PER_COMP, DAYS_PER_COMP,
HYPER, INSTR_2C (scaffolding, not a mechanism) and BETA_LAMBDA (lesson-attachment's equation, listed under
memory-forgetting).

Of the 381 constants, 339 have one mechanism owner, 28 are infrastructure and 14 are shared. Shared constants (one value, several claims): AUTOMATED (known-state, cognitive-load, goals-behaviour,
peer-help-networks: one automation threshold, the reason the ROLE_AUTO_* multipliers exist), ROLE_AUTO_BEHAV,
ROLE_GAIN_SOCIAL, G_PRACTICE (the unit practice gain, reused for the explainer's gain and discussion learning),
GOAL_SCALE (goals-behaviour, help-seeking-gaming, attribution-persistence via Q_MAP, peer-help-networks via VIS_PAP),
MIS_PASS, REFUTE (misconceptions and discussion-persuasion), the version switches V8E2, V8E4, V8E5, V8F, V8F_AF,
V8F_SIG_NU (all off at defaults) and RIVAL (empty). IDC is kept under effort-state (its code site is effort()), with
the note that it is identity's channel into effort.

Import-time captures (an OVERRIDE cannot reach them): `mis_set(..., spill=SPILL)` freezes SPILL as a default argument,
so an override of SPILL changes correct_error's direct read but not the spill inside mis_set; K and FAMILY are computed
at module level from N_DOMAINS, PER_DOMAIN and the domain codes. Any switch that touches these needs a code change, not
an override.

Every spec below needs, before it is used: (a) a **no-op bit-identity test**: the switch at its "on" value (and any
refactor of a literal into a constant) reproduces the base exactly, every world array and the main stream, at build and
after a run (the `--verify` harness does this in seconds at N 200); (b) a **build-time scope check**: the arm changes
exactly its named constants (`rival_attribution_rc.check_narrow`'s pattern) and patches no function it does not name,
and `mechanism_map.py --check` passes with the arm added to the map's `ablations`; (c) where it says "draw-aligned", a
check that the main stream's bit-generator state equals the base's after build (it cannot stay aligned over a run once
behaviour differs, since many draws are conditional).

## 1. The 12 mechanisms with no ablation

| mechanism | implemented in world.py? | kind | clean switch (owned constants; code path) | new code needed |
|---|---|---|---|---|
| self-concept-comparison | yes (weekly_beliefs) | add-on | RHO_SELF, KAPPA_SELF, KAPPA_NEAR = 0 | none |
| cognitive-load | yes (elements, p_of, gain) | add-on | GAMMA_R, GAMMA_L = 0 | none |
| response-and-within-task-learning | yes (p_of, gain) | structural | RE_C 0, FAIL_LEARN 1 (retrieval-independent gain); composite mix | a constant for the .5/.5 composite level |
| observation-measurement | yes (1PL with noise; OBS_2PL off) | structural | plain Bernoulli readout | constants for the 1PL literals, one switch |
| state-estimation | no: estimator.py, outside the world | not a world mechanism | none | none |
| value-achievement | base: value relaxes to self-concept; claimed v8f form off | add-on (frozen value) | RHO_VALUE 0 (base); V8F_CA 0 (v8f stack) | none |
| item-memory | yes (mem term, update_stability) | add-on | MEM_FAST, MEM_DUR = 0 | none |
| lesson-attachment | yes (lessons, anchor_strength) | add-on | ENC_FLOOR 1, BETA_LAMBDA 0 | none |
| chunking | **yes** (discovery, takeover, chunked route) | add-on | DISC_H0 0 | none |
| discussion-persuasion | yes, only inside harness branches | add-on (harness only) | SWITCH_K, ARG, MIS_ARG, CO_CONSTRUCT = 0 | a dedicated discussion-learning scale |
| summer-break | yes (calendar) | add-on | SUMMER_DAYS 0 | none |
| age-development | capacity growth only at the base; adolescence harness-only | structural | frozen age | a constant for capacity's age slope |

**self-concept-comparison.** At the base (SC_V7W and V8E2 off) beta moves weekly by RHO_SELF (own standing) and the
far/near comparison terms KAPPA_SELF and KAPPA_NEAR (weekly_beliefs). Zeroing all three freezes beta at its entry draw;
under the v7w/v8e2 path the comparison weights are a_far x RHO_SELF and c_near x RHO_SELF, so RHO_SELF 0 freezes it
there too. Consumers keep reading a fixed beta: attribute()'s confidence, value_update (value relaxes toward beta: a
downstream effect, not over-reach), and the v8e2 terms (off). AB_BETA's attribution hits still move beta; they are
attribution-persistence's, and stay. Add-on, draw-free (the update draws nothing; the v7w residual's own stream is
untouched). Build: nothing in build() reads the three, so every build array must equal the base's; differences may
appear only from the first weekly update (day 4).

**cognitive-load.** Overload = max(0, unautomated + .3 automated - capacity) acts only through GAMMA_R (the response
logit, attempt and rich_score) and GAMMA_L (the practice gain). Zeroing both leaves the element counts computed (they
still set response time: RT_PER_ELEM, which is response-and-within-task-learning's) and makes HINT_REMOVES, support and
assistance inert on accuracy and gain, as the claim implies. Both constants are cognitive-load's (rich_score is a
declared channel). Add-on, draw-free; build arrays identical. This is the `no_load` arm the mechanism's `next_step` asks
for.

**response-and-within-task-learning.** Structural: every answer and every practice gain passes through p_of and the
gain line, so "off" means a minimal replacement, not removal. G_PRACTICE cannot be the switch: it is shared with
peer-help-networks and discussion-persuasion. Two clean arms: (i) *retrieval-independent learning*: RE_C 0 (no
desirable-difficulty bonus) and FAIL_LEARN 1 (a failed attempt learns as a success), both owned here, draw-free; (ii)
*compensatory composites*: the conjunctive level .5 min + .5 mean (elements(), and rich_score) is a literal; refactor it
to a constant (bit-identical at .5) and set it to 0 (mean only), the rival the xes3g5m study would test. RT constants
are untouched by both. Build arrays identical for (i); (ii) changes nothing at build.

**observation-measurement.** Structural: the readout itself. Minimal replacement: a *plain Bernoulli readout*, P(right)
= logistic(ability(theta) - delta) with no learner x item noise and no item-difficulty spread. IDIO_SD 0 removes the
noise (the draw is still made at scale 0: draw-aligned). The difficulty spread is a set of literals on the default 1PL
path: component offset .3 in build() and test_score (OBS_COMP_SD, also .3, is read only under OBS_2PL), item term .6
(.5 for composites) in obs_item_sd, rater error .3 in rich_score. Refactor them into constants read on both paths
(bit-identical), then one switch OBS_PLAIN sets them and IDIO_SD to 0. MC guessing (response.py CHANCE_MC) is the
format, recognition is familiarity-recognition's (FAM_REC): both stay. Build: only delta_item and idio may differ, and
the main stream must stay aligned after build.

**state-estimation.** Not implemented in world.py: its code is estimator.py (pinned by flight 2), which reads answers
and writes nothing back into the world (mechanisms.yaml `equation`: "not in world.py; reads answers only"). There is no
simulator path to switch off, so no ablation applies. Its test is recovery (estimator_recovery.py), which it has (W0
recovered, W1/W2 not). Recommendation: keep it off the world-ablation list and mark it "measurement model, outside the
world" in mechanisms.yaml, so the "no ablation" count stops including it.

**value-achievement.** The claimed form (v8f: value from trait, state, support and an achievement share c_A) is off at
world defaults (V8F 0). At the base, value relaxes weekly toward self-concept (value_update: RHO_VALUE (beta - value)),
which is the only achievement -> value route. Clean base arm: RHO_VALUE 0 (value frozen at its entry draw; EXT_VAL hits,
attribution's, still move it). On the v8f stack: V8F_CA 0 (no achievement share; the other shares keep their weights,
`rest` absorbs it). Both owned here, draw-free. The status note should say the claimed form is not the base's form.

**item-memory.** The item-level memory enters only the response logit, as mem = MEM_FAST exp(-lag / MEM_FAST_DAYS) +
MEM_DUR R (attempt). MEM_FAST 0 and MEM_DUR 0 remove it; stability is still tracked (update_stability) but unread,
which keeps the stream aligned. Both owned here. Build arrays identical.

**lesson-attachment.** lessons(): a lesson is encoded with p = ENC_FLOOR + (1 - ENC_FLOOR) sigmoid(ENC_K (A - ENC_MID)),
unencoded lessons give G_UNANCHORED of the gain, and the half-life is set to KC_HALF exp(BETA_LAMBDA (A - ENC_MID)).
Clean arm: ENC_FLOOR 1 (every lesson encoded; the encoding draw is still made, draw-aligned) and BETA_LAMBDA 0 (every
lesson's half-life KC_HALF). Both are lesson-attachment's (BETA_LAMBDA reassigned in the map; mechanisms.yaml lists it
under memory-forgetting, and should follow). Leaves the hybrid misconception (MIS_GROW, mu > A) to misconceptions and
the prep factor L / mean L to coupling. Note: discrimination v2's `no_anchor_encoding` (AE 0) is a partial
lesson-attachment arm (it removes only between-learner variation in A) and is credited to coupling (section 3).

**chunking: implemented.** The dossier's "exists only as a trace" is true of its *ablation*, not of the mechanism.
world.py runs it on every composite attempt: discovery hazard DISC_H0 sigmoid(DISC_K (ready - 1)) (1 + IMPASSE
last_fail) (attempt), takeover pK += TAKEOVER pK (1 - pK), the chunked route in elements() (level mean x prof, no
unautomated elements, extraneous elements skipped, RT_CHUNK), and formed chunks in rich_score. The trace
out/NOCHUNKS-R5.txt (DISC_H0 0) moved T1_events from about 2,565 to 0. Its status should not drop for want of code.
Clean arm: `no_chunks: DISC_H0=0.0` (out/audit/chunking.md section 5, owned here); both the discovery draw and the
route draw are still made, so it is draw-aligned; nothing differs at build. Add it to consolidate.ABLATIONS and the
discrimination set.

**discussion-persuasion.** Runs only when a harness calls discuss_pairs / revise on a branch (patterns.py), never in
school_day. Clean arm: SWITCH_K, ARG, MIS_ARG, CO_CONSTRUCT 0 (all owned here): who takes whose answer becomes a coin
flip and co-construction stops; the take draws are still made. Discussion's learning (_discussion_learning) reads
shared constants (G_PRACTICE x ROLE_GAIN_SOCIAL, REFUTE, MIS_PASS); switching it off cleanly needs a dedicated scale
(e.g. DISC_LEARN, 1 at the base, bit-identical) multiplying those three updates. Scope check: in a plain run (no
harness) the arm must be bit-identical to the base.

**summer-break.** SUMMER_DAYS 0: the calendar has no break, so no summer decay and no gap in spacing or item-memory
lags. Owned here; draw-free; build identical. SUMMER_AT must not be the switch: its other reads are year-2 bookkeeping
windows (attempt, school_day, build) and the v8f summer step.

**age-development.** At the base the only live age effect is capacity's growth, capacity = 3 + .8 b + .25 (day + 360
cycle) / 180 (World.capacity), whose .25 is a literal. Adolescence (puberty, stage-environment fit, peer weight,
middle-school move, new cycle) runs only when a script calls start_adolescence (not patterns.py). Minimal replacement:
*frozen age*: refactor .25 into a constant (bit-identical), set it to 0 so capacity stays at its entry value; for
adolescence runs, also hold age() at entry. Draw-free; build identical.

## 2. The three over-broad ablations

**no_attribution** (AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, Q_RUN, Q_AB 0). Constant-level it is clean (all seven
are attribution-persistence's), but it bundles five paths into four other mechanisms' state (beta, goal_state,
helpless -> effort, value, quitting) and one constant that is not attribution at all: Q_RUN raises quitting with the
error run whatever the attribution. Spec: the mechanism-level arm is the six consequence constants without Q_RUN
(`no_attribution_consequences`); the path arms of rival_attribution_rc.py decompose it (path_quit Q_AB; path_val
EXT_VAL; path_sc, which still bundles three paths and should split into ->self-concept AB_BETA, ->goals AB_PAV and
->effort HELP_TAU + EFF_TAU); msw0 cuts mindset's input; Q_RUN gets its own persistence arm. attribute() draws the same
count whatever the constants, so every arm is draw-aligned (rival_attribution_rc FL0 shows each narrow arm changes only
its constants; --verify confirms the constants).

**no_belonging** (IDC, BEL_SKIP, PROT_K, BS_TEACH, BS_PEER, BS_REC 0). Over-reaches into effort-state through IDC (the
identity x difficulty term of effort()). It is also incomplete: BS_STEREO is not zeroed (stereotype x low standing
still moves appraisal), identity keeps moving and still feeds goals (weekly_beliefs: the GOAL_CLIMATE pull reads
w.ident through a literal) and practice_game's conformity, and PROT_BASE leaves a belonging-free protest rate. Spec:
two arms. (i) *belonging frozen*: RHO_APP 0, RHO_ID 0 (appraisal and identity stay at entry; weekly_belonging's agency
draw is still made). (ii) *no belonging consequences*: BEL_SKIP 0, PROT_K 0, TS_AE 0, plus a new constant for the
identity dependence of the climate pull (1 at the base, 0 makes the pull identity-free). IDC becomes its own arm,
`no_identity_effort`, credited to effort-state's input channel.

**no_goals** (GOAL_SCALE 0), shared with help-seeking-gaming. GOAL_SCALE scales links in four mechanisms' claims, so
the arm also cuts help propensity and gaming onset (help-seeking-gaming), the goal term of quitting (Q_MAP,
attribution-persistence) and the board's VIS_PAP (peer-help-networks). It is also incomplete: the goal state still
decides who explains (attempt: goals(best)[:, MAP] > 0) and drives agentic engagement (weekly_belonging .5 g_map),
neither scaled. Spec: split GOAL_SCALE into one scale per claim, each .3 (bit-identical): GOAL_SCALE_GB (effort, skip,
optional practice, careless, harvest), GOAL_SCALE_HSG (help propensity, gaming onset), GOAL_SCALE_Q (Q_MAP),
GOAL_SCALE_VIS (board); decide whether the explain gate and agentic engagement are goal links to scale. Then
`no_goals` = GOAL_SCALE_GB 0, and help-seeking-gaming gets its own arms: `no_gaming` GAME_BASE -50 (no onset; the
onset draw is still made) and `no_help_seeking` HELP_PROP 0 (no self-initiated asks; this also stops peer asks, which
flow through the ask, a dependency of peer-help-networks on help-seeking, not over-reach).

## 3. Other findings from the scope check

- **no_forgetting (KC_HALF 1e6) does not stop forgetting.** Spacing caps half-lives at HALF_MAX 2000, so the first
  new-day retrieval sets a component's half-life to 2000, and each failed one multiplies it by SP_FAIL .85;
  instrumented (N 200, 50 days), taught components 0-1 had a median half-life of about 1,230 days and a minimum of 11.
  It also scales lesson-attachment's retention channel (lessons set h = KC_HALF exp(BETA_LAMBDA (A - ENC_MID))). Spec:
  a switch inside decay_to (and _mem_decay) that skips the recall and familiarity decay steps, leaving half-life
  dynamics computed but unread; draw-free.
- **no_coupling (C_COUPLING .05)** also rescales lesson encoding, because anchor_strength() weights anchors by w.M (a
  reuse of coupling's matrix, not its output). Discrimination v2 already replaced it with no_growth_coupling (GC 0),
  which is clean; consolidate.ABLATIONS still carries it.
- **no_anchor_encoding (AE 0)** patches anchor_strength(), lesson-attachment's function: it is a partial
  lesson-attachment arm credited to coupling. Both switch arms go through rival_coupling_cc.install, which re-asserts
  N_LEARNERS, C_COUPLING, RATE_B and KC_HALF at their defaults (overwriting any OVERRIDE of them), rewrites two build()
  statements by exec and adds w.rate_g; instrumented with both switches on, the world is bit-identical to the base
  (only the added rate_g differs), so at the defaults these side effects are inert.
- **no_teacher_refute (REFUTE, SC_REF 0)** also changes discussion learning (_discussion_learning reads REFUTE). In a
  plain run only prim and sc differ (instrumented), since discussion runs only in harness branches. Spec: split REFUTE
  into a teaching and a discussion constant (both .2).
- **no_task_class (G_TASK 0) is the base**: G_TASK is already 0 (S1 adopted), and the instrumented arm is bit-identical
  to the base. Task-class knowledge psi (drawn N(0, 1) at build) still scales rich-task load; switching it needs a
  constant for psi's spread (1 at the base) set to 0.
- **no_misconceptions (MIS_PREV 0) is incomplete**: with every fragment at priority 0, fires() still fires on a trap
  with chance sigmoid(MIS_K (0 - frac x cue)), about .5 at low knowledge, and peer passing and discussion create
  fragments from 0. Instrumented: 455 misconception errors against the base's 893. Spec: a gate in fires() (no
  fragment answers) and on MIS_PASS creation; readout_u is drawn at build, so the gate is draw-free.
- **no_peers (PEER_SHARE 0)** leaves friendship ties feeding appraisal (RELATIONAL friend count) and practice_game's
  spread; **no_state** and **path_sc** bundle two and three paths of their mechanisms (reported, not failed).

## 4. Files

- `mechanism_map.yaml`: the map (functions, 381 constants with owner/shared/reason/path/channels/read_in, ablation
  names, interactions and incompleteness notes).
- `mechanism_map.py`: `--check`, `--refresh`, `--export`, `--verify`.
- `out/audit/mechanism-map.json`: every read site (function, line, live at defaults, anchors), import-time captures,
  the state each mechanism writes (runtime and initial; hub statements are attributed by their constants' owner, so
  year-2 bookkeeping windows keyed on SUMMER_AT fall to summer-break), and each ablation's scope.
- `out/audit/ablation-scope-verify.json`: the instrumented arms (constants changed, functions replaced, arrays that
  differ after build and after 50 days, main-stream alignment, error and behaviour counts).
