# Row 401: time within a day (design note)

Step (a) of fix-queue row 401 (a working note not in this repository; decision, David, 20-21 Nov 2026). This note is a
design, not a decision. It changes no code and ran nothing over a minute of CPU. Line numbers are in an earlier commit
(world.py last changed in an earlier commit, patterns.py in an earlier commit). Written 21 Nov 2026 by an agent for the main session,
which owns world.py.

**In short.**
- Every memory rule reads `calendar(w.day)`, a whole calendar day. 47 sites read or write time (§1).
- Recommended unit: a second clock, in seconds since midnight per learner. Only named readers read it: item memory
  and the logged time. Everything else stays keyed on the calendar day until a later row moves it (§2, option B).
- **The clock alone changes almost nothing.** The day-scale constants carried into minutes give at most .01 logit at
  15 minutes (§2.3). A within-session spacing effect needs a second switch, a short item trace with sourced
  constants (§2.4). Row 401 assumed the clock alone would make these effects expressible.
- Off-identity is checked with the lab's null check, as rows 250 and 263 did, plus a whole-World hash (§3).
- Seven settings need a primary source; most of those sources are not yet read in full (§4). Step (d) is about 50-70
  CPU-hours (§5). The pass rule for the first run is a DRAFT for the main session to adopt (§6).

## 1. Inventory: what reads or writes time

Kinds: **M** memory, **S** motivation, state or schedule, **R** an RNG key or stream, **L** logging or statistics.
"On" says what the site reads under the recommended option B. "Day" means it stays on the calendar day.

### 1.1 world.py

| # | Site (line) | Kind | Unit read now | Under option B |
|---|---|---|---|---|
| 1 | `calendar(day)` 979-980 | M (all) | school day -> calendar day (int: weekends, summer) | unchanged; the clock is added to it only in the accessor |
| 2 | `retrievability(S, t)` 1042-1043 | M | t in days | unchanged (it takes any float t) |
| 3 | `attempt`: `lag = cal - last_seen`, `R = retrievability(stab, cal - rev_day)`, `mem` 2211-2214 | M | whole days; 0 inside a day | **clock**: lag and t in fractional days from the float stamps |
| 4 | `attempt` writes `last_seen = cal` 2538 | M | int day (int32 array, -999 at start) | int write kept; float stamp `wd_seen` written beside it when on |
| 5 | `update_stability` writes `rev_day = cal` 2178 | M | int day (int32) | int kept; float stamp `wd_rev` beside it when on |
| 6 | `restudy(item_memory=True)` 3418-3421 | M | int day | **clock** (same stamps as 4-5) |
| 7 | `last_prac` writes: `lessons` 2012, `_lesson_targeted` 2039, `attempt` 2474 and 2521, `case_lesson` 3396, `restudy` 3415, `summer_use` 1857 | M | int day (int32, -1 at start) | day |
| 8 | `space()` 1681-1700: `gap = cal - last_prac`, a new day's first retrieval (`gap >= 1`) | M | days | day (v7f's rule: "repetitions within a day add nothing", Cepeda et al. 2008) |
| 9 | `decay_to` 1860-1895: `t_prev`, `t_now`, `decay_cal`; R30_LAB_DAYS fade | M | days; called once a day at 2589-2592 | day (KC_HALF is months: within-day decay is under 0.5%) |
| 10 | `anchor_strength` 2046-2049: `exp(-(cal - last_prac) / ACT_DAYS)` | M | days (ACT_DAYS 10) | day |
| 11 | TWO_STORE: `lab_retained` 1642, `route_gains` 1646-1654, `day_start` 1657-1665, `day_end` 1668-1679 (`lab_t < cal`) | M | int day (int32 `lab_t`) | day (off in the base) |
| 12 | MEM_INTF clock: `_ic_extend` 1912-1928, `_ic_at` 1930-1935 (already interpolates a fractional day), `_mem_decay` 1937-1950, `_mem_gain` 1971-1973 | M | days | day (off in the base) |
| 13 | `summer_use` 1824-1857: day of each summer use, stream [seed, 9940] | M, R | int days | day |
| 14 | GAP_DROP 2219-2225: a day return, dose `log1p(max(cal - lp, 1)) - log1p(1/24)` | M | days, with a 1-hour floor written into the dose | day (off in the base) |
| 15 | GAP_DROP_OBS 2349-2355 | M | as 14 | day (off) |
| 16 | G9 F1: `_g9_f1_ret` 3712-3713, `_g9_f1_event` 3716-3724 (`g9_tev = cal`); events at 2481, 2513, 3646 | M | days (G9_T1 3.49 d) | day (G9 off in the base) |
| 17 | G9_F1_SESS 3738-3743: count per learner, component and day (`g9_dday != cal`) | M | day identity | day (off) |
| 18 | Row 56: `_r56_mark` 3671-3674, `_r56_apply` 3682 (`r56_day == calendar(w.day)`); marked at 2487-2489 | M | day identity | day (off; "the same day" stays the rule) |
| 19 | `_g9_tick` 3596-3602, `g9_clk`/`g9_cday` 3591: seconds within the day, +G9_EV_S (15 s) an event | M | seconds, reset each day | **read by nothing**: F2, the form that read it, is not in world.py. Dead state that looks like a clock |
| 20 | Constants in days: MEM_FAST_DAYS 383, ACT_DAYS 620, SP_T/HALF_MAX 735, LAB_S0 808, RESP_TAU 400 | M | days | unchanged |
| 21 | `drift_resp` 1035-1039, once a school day (2588) | S | school days | day |
| 22 | Day state AR(1) 2690-2691 (main stream) | S | school days | day |
| 23 | Weekly cycle `w.day % 5 == 4` 2698-2703 (beliefs, teaching, task, engagement) | S | school days | day |
| 24 | Effort falls with the slot: `tau - 0.05 * slot`, or STAMINA per row under SIT_SCHED, 2660-2664 | S | attempt position in the sitting | position (a per-minute form needs a source: §4, setting 8) |
| 25 | `quit_chance(slot=)` 3238-3255, called 2668-2669 (QUIT_CURVE) | S | attempt position | position (QC_GAMMA was measured by position) |
| 26 | STAMINA on tests 3332-3334 | S | item position | position |
| 27 | `yesterday_acc` 2683 | S | previous school day | day |
| 28 | Age and capacity from `w.day` 1180-1181, 3047-3048 | S | school days | day |
| 29 | Curriculum: lesson schedule 1991-1993; `choose` q_cur 2570; `weekly_teaching` 2715; `test_score` q_hi 3295; summer step 1574; SUMMER_AT bookkeeping 2284-2297, 2627-2645 | S | school days | day |
| 30 | SIT_SCHED sittings 2596-2601, 2634-2645, `sit_now` 2652-2655 (streams [seed, 7920], [seed, 7921]) | S, R | sittings a day | day (refused together with the clock in the first build, §2.2) |
| 31 | SIT_MASS `sit_mass` 1466-1472 (stream [seed, 7922]) | S, R | slot position | position |
| 32 | OCC_SD 3346-3347: `default_rng([seed, 9971, calendar day, d])` | R | int calendar day | **day key, unchanged** |
| 33 | OCC_PT_SD 3485-3487: `default_rng([seed, 9977, calendar day, context])` (row 263) | R | int calendar day | **day key, unchanged** |
| 34 | `probe_u` 2733-2740: `[seed, 4343, w.day, w.sitting, k]`; `new_sitting` 2727-2730; `w.sitting` 1358 | R | school day and sitting token | **unchanged** |
| 35 | `sitting_seconds` 1475-1514, stream [seed, 7923] | R, L | seconds after midnight, drawn after the fact from the log | refused with the clock (§2.2) |
| 36 | `attempt` rt 2418-2429 (main stream: lognormal, uniforms) | L | seconds per attempt | read by the clock; no new draw |
| 37 | Log columns `day` 2549, `rt` 2551, `sit` 2557 | L | school day | unchanged; a `sec` column is added when on |
| 38 | `logs()` 3494-3498: `sec` from `sitting_seconds` under SIT_TIME | L | seconds after midnight | `sec` comes from the clock when on |
| 39 | Bookkeeping by day: `chunk_day` 2697, `quit_day`/`prac_day` 2676, `opt_wk` 2630 and 2645 | L | school days | day |

### 1.2 Outside world.py

| # | Site (line) | Kind | Unit read now | Under option B |
|---|---|---|---|---|
| 40 | patterns.py `_facts` and its `recall_p` 1626-1637, `_retrieve` 1643-1654, `sp1f_spacing` 1657-1673, `ldf_practice` 1676-1690 | M | int calendar day; **a copy of the item-memory equation** | must call the world's accessor |
| 41 | patterns.py `p9_testing` 1918-1950: its `recall_p` 1930-1933, stamps 1935-1944 | M | as 40 (a second copy) | must call the accessor |
| 42 | patterns.py `decay_to` calls 257, 1014, 1033 (fractional: `months * 30.44`), 1180-1183, 2265 | M | days | unchanged |
| 43 | patterns.py `new_sitting` calls (706, 725, 756, 860, 1288, 1332, 1367, 1418, 1440, 1457, 1697, 1828, 1835) | R, L | sitting token | unchanged |
| 44 | [evaluator/evaluate.py](evaluator/evaluate.py) `run_arm` 147-185: sessions on calendar-day offsets; delayed checks by `decay_to` | L | days | a within-session wait op is needed for lag designs (§2.5) |
| 45 | [evaluator/evaluate.py](evaluator/evaluate.py) `run_facts` 319-366 (uses `P._facts`); [evaluator/workarounds.py](evaluator/workarounds.py) 88-91 (a third copy of `mem`), 121 (a copy of OCC_SD's key), 172-175 (`last_seen`), 202 (`last_prac`) | M, R | int day | the item-memory copies call the accessor; the OCC key copy stays as it is |
| 46 | estimator.py `observe` 122-145: `t = cal * DAY + 0.95 DAY x position`, or `+ sec` under SIT_TIME | L | seconds | reads the clock's `sec` when on (no estimator edit needed) |
| 47 | estimator.py gap in days 510 | L | days from `t` | unchanged |

**Counts by kind** (a site of two kinds counted under its first): memory 24 (rows 1-20, 40-42, 45); state and
schedule 11 (21-31); RNG keys 5 (32-35, 43; rows 13, 30 and 31 also draw from their own streams); logging and
statistics 7 (36-39, 44, 46, 47). **47 sites; 39 in world.py.** Of these, option B changes the reading of 6 (rows 3, 4,
5, 6, 38, 46) and requires 3 more to call one accessor (40, 41, 45). Every RNG key stays as it is.

### 1.3 What the inventory shows

- **Only `attempt` reads item memory inside world.py.** Probe answers (`answer_short`, `answer_kind`), tests
  (`test_score`) and rich tasks read no item memory. So the clock's reach in world.py is narrow.
- **Three copies of the item-memory equation live in statistic and evaluator code** (rows 40, 41, 45). They read the
  day directly. If the switch touches only world.py, the fact statistics (SP1f, LDf, P9) and the evaluator's fact engine
  silently keep day time. CLAUDE.md: "A rule that lives in one copy is a rule the next caller does not have."
- **Seven rules test "the same day" by equality on the calendar day**: `space()` (`gap >= 1`), GAP_DROP and
  GAP_DROP_OBS (`lp < cal`), TWO_STORE (`lab_t < cal`), row 56 (`r56_day ==`), G9_F1_SESS (`g9_dday !=`), `day_tried`.
  A fractional calendar would redefine every one of them.
- **Arrays are integers**: `last_seen`, `rev_day`, `last_prac`, `lab_t` are int32. Changing their dtype changes the
  World hash even when the switch is off.
- **SIT_TIME's seconds are not a clock.** They are drawn after the run from the log alone (stream [seed, 7923]) and no
  memory rule reads them. With a causal clock on, two times would disagree.

## 2. The unit

### 2.1 Three options

| | A. Fractional calendar everywhere | B. A second clock, read by named readers (recommended) | C. Attempt-index lags |
|---|---|---|---|
| Representation | `calendar()` returns day + offset; every reader takes it | per learner `wd_t`, seconds since midnight; memory time = `cal + wd_t / 86400`, read through one accessor | per learner attempt counter; per item index of last presentation; lags in intervening attempts |
| Must change | about 40 sites; int32 arrays to float; the seven same-day tests redefined; `int()` on every RNG key | rows 3-6, 38 in world.py; the 3 copies (40, 41, 45); 2-3 new float arrays created only when on; a wait op in the evaluator | a counter and an index array; the 3 copies; filler as dummy attempts |
| Off-identity risk | high: dtypes, casts, equality tests, every RNG key | low: new arrays only when on; off path is the literal old expression; no draws | low |
| Cost (agent) | 2-3 days, plus a source per redefined rule | about 1 day to build and null-check | about half a day |
| Unblocks | everything in principle, but redefines spacing, decay, row 56, G9 at once, each needing its own source | same-day repeats at their lag (T-REP); within-session lag designs for facts; B10's design (with row 229's other builds); logged time E3 can read; elapsed-time quitting (row 195) if a later row lets quitting read it; FSRS same-day reviews (row 19) | Glenberg-style lags in trials (SP9); within-session spacing for facts |
| Does not unblock | (nothing) | within-day component spacing, row 56 within minutes, G9 per-session storage: each stays day-keyed until its own row | filler in minutes (B10's restored gaps), logged clock time, the link to day-scale constants (MEM_FAST_DAYS is in days, not trials), row 195 by minutes |

**Recommendation: B.** It puts a clock where a within-day effect is actually expressed (item memory and the log), keeps
every RNG key and every same-day rule as it is, and lets each further rule move to the clock in its own row with its
own source. A is the same change spread over every rule at once, with no source for most of the new meanings. C cannot
represent minutes of filler, which B10 needs.

### 2.2 Option B in detail

- **Flag** `WD_CLOCK = 0` (default). On: `init_wd(w)` (called from `build`, like `init_sittings`) creates
  `w.wd_t` (n, float64), `w.wd_seen` and `w.wd_rev` (n x items, float64, -999.0). No field exists when off.
- **The clock moves with no draw.** At the start of `school_day`, `wd_t = WD_DAY_START`. `lessons()` adds
  WD_LESSON_S to every learner. An attempt is stamped at its start (`wd_seen = cal + wd_t / 86400`), then `wd_t += rt +
  WD_GAP_S` for its learners (rt is already drawn at 2424-2429, so the main stream is unchanged). Between domains,
  `wd_t += WD_DOMAIN_GAP_S`. `restudy` adds WD_RESTUDY_S (restudy has had no time cost: row 30). A statistic or
  evaluator design waits with `wd_wait(w, idx, seconds)`. If a later setting needs jitter, it draws from its own stream
  [seed, 7930, ...].
- **Accessor** `item_lag(w, idx, item)` and `item_age(w, idx, item)` return `(lag, t)` for `mem` and `R`. Off, they
  evaluate the literal current expressions (`cal - w.last_seen[idx, item]`, `cal - w.rev_day[idx, item]`), so the
  arithmetic and dtypes are byte-identical. On, they read the float stamps. The int arrays are still written either way.
- **Logs.** On, `attempt` appends `sec` (the attempt's start `wd_t`) to the log; `logs()` returns it and
  `estimator.observe` already reads `sec` (row 46).
- **Refused combinations in the first build** (raise, as `_mem_check` does): WD_CLOCK with SIT_TIME (two clocks)
  and with SIT_SCHED (its sittings would need placing on the clock: a later row).
- **A day boundary.** `wd_t` is clipped below 86,399 s. An item seen yesterday at 15:00 and today at 09:00 now reads a
  lag of .75 d, not 1. So turning the clock on moves day-level statistics slightly as well (§6, P2 reports it).

### 2.3 Why the clock alone is near-null

With today's constants, item memory's fast term is MEM_FAST e^(-lag / MEM_FAST_DAYS) with MEM_FAST 1.2 logits and
MEM_FAST_DAYS 1.2 days. Today every same-day repeat reads lag 0. Under the clock, the loss against that is
1.2 (1 - e^(-lag/1.2)) (derived):

| Lag within the day | 10 s | 2 min | 15 min | 1 h | 3 h | 8 h |
|---|---|---|---|---|---|---|
| Fast term lost (logits) | .0001 | .0014 | .0104 | .041 | .119 | .291 |
| R(S = 1 d), FSRS form (today: 1) | 1.0000 | .9998 | .9988 | .9952 | .9857 | .9631 |

A massed repeat (seconds) against one spaced by 15 minutes of filler differs by about .01 logit. A within-session
spacing effect does not appear at a size any readout can see. Row 401's list of things it unblocks therefore needs a
second mechanism, below.

### 2.4 The mechanism that carries a within-session effect (a second flag)

`WD_SHORT = 0` (default; requires WD_CLOCK). A short item trace, added to `mem`:
WD_S_AMP x e^(-lag_s / WD_S_TAU), lag_s in seconds, beside today's day-scale term. Candidate forms and their sources
are in §4 (setting 4): Pelánek's staircase (a steep fall within about 10 minutes, then a plateau to about a day) and
Pavlik & Anderson's activation in seconds.

**No new learning rule is needed for the durable effect.** The trace raises p on a massed repeat. Item stability's
growth already falls with p (`G_STAB x S^-S_EXP x (e^(R_EFF (1 - p)) - 1)`, `update_stability` 2166-2178), and so does
the component gain's retrieval bonus (`effort_bonus = (1 + RE_C (1 - p)) / (1 + RE_C / 2)`, 2433). So a massed repeat
gains less than a spaced one, and the size of the within-session spacing effect follows from existing constants. This
is the retrieval-effort route (Pyc & Rawson 2009, cited in world.py's docstring; K11 §2.4 on reminding).

**It acts at the item, not the component.** A spacing benefit therefore arises only when the same item repeats. With
new exemplars at every trial (Kang & Pashler's paintings), there is no within-session spacing benefit, which is B10's
null (temporal spaced about equal to massed, d about .05-.10, diag/SOURCE-CHECKS.md). A component-level short trace
(the repo's ASSISTments skill-rung reading: "+0.37 ... gone in half an hour", H1-repo-forgetting.md line 48) would
predict a benefit on new exemplars and contradict that null. It is a rival form to keep apart, not part of this build.

### 2.5 What the build also needs outside world.py

- `patterns.py`: rows 40-41 call `W.item_lag` and `W.item_age`, and write stamps through a `W.stamp_seen` helper.
  Off, the values are identical.
- evaluator: a `wait` op (seconds) inside a session, and an attempt-duration setting, in `evaluate.py`, `compile.py`,
  `levers.yaml` and `SPEC.md`. `workarounds.py` 88-91 calls the accessor. Without the wait op no evaluator design can
  express a within-session lag, so B10 and any lag design stay inexpressible.
- `diag/known_answers.py`: B10's spec (row 229) uses the wait op.
- B10 itself also needs row 229's other two builds: discrimination learned by juxtaposition in labelled study, and
  category content with new exemplars at test (row 100). Row 401 makes B10 expressible in time only.

### 2.6 Sleep (a third flag; David, 21 Nov 2026)

`WD_SLEEP = 0` (default; requires WD_CLOCK). Every gap that crosses a night holds an assumed night of sleep, so a
15:00 to 09:00 gap is not read as 18 hours of waking decay. While time is counted in whole days the sleep benefit is
already inside the fitted day-level forgetting curve, since every gap of a day or more holds at least one night; it can
be told apart from waking time only once gaps shorter than a day exist. So sleep is part of this change, not a later
one, and is switched on with the clock and the short trace or not at all. Its form (a consolidation term applied to
traces formed since the last night, or slower decay during the sleep window) and its sizes come from primary sources
on school-age children, read before use: Wilhelm, Diekelmann and Born 2008 (doi:10.1101/lm.803708) and Berres and
Erdfelder 2021 (doi:10.1037/bul0000350) are the first candidates; bed and wake times by age need a source too.

The pieces this change needs are tracked in `mechanisms.yaml` (memory-forgetting, `planned_changes`,
within-day-time). `mechanisms_registry.py --requires` lists the open ones, and `--check` fails if any of the three
switches is on in world.py while a piece is open.

## 3. Off-identity plan

1. **Code paths.** Every new statement sits under `if WD_CLOCK:` or `if WD_SHORT:`. The accessors' off branch is the
   current expression, copied literally. No new World field, log key or draw exists when off. Both flags are module
   constants, so OVERRIDE can set them (`apply_overrides`).
2. **RNG.** No stream is drawn or reordered: the clock reads rt (already drawn) and constants. The keys of OCC_SD
   [seed, 9971, ...], OCC_PT_SD [seed, 9977, ...], `probe_u` [seed, 4343, ...], `summer_use` [seed, 9940] and SIT_*
   [seed, 7920-7923] keep the integer day and sitting. A later jitter draws only from [seed, 7930, ...].
3. **Checks, in this order** (the lab machinery of diag/row250_elim_correct.py and diag/row263_occ_task_fit.py):
   - `Lab.side_effects_preflight` (lab/callers.py) on the edit tree: list every statistic, target, evaluator readout
     and known-answer design that calls a changed function. Expected: everything through `attempt`, the fact engine,
     `p9_testing`, `run_facts`.
   - **P1 null, both flags off, edit/ against head/, seed 0**: MAIN (`patterns.main` in full, config C2, N 1500:
     row 250's `readout_main` and its digest), TGT (the 33 C2 targets, `Readout.targets(1500)`) and KA (the
     known-answer battery, `Readout.ka()`, N 400). All three digests identical, or stop.
   - World hash: `traces/ablation_defect_tests.wh` after 60 school days, off against head. Identical.
   - `traces/realism_fix1_tests.py` and `test_clean_switches.py` pass unchanged on the edit tree.
   - `estimator.observe` on a 60-day log: every column identical off.
4. **What P1 cannot see**: a statistic outside MAIN, TGT and KA that the preflight lists (row 30's LE_d was one).
   Those named by the preflight are run off against head on seed 0 as well.

## 4. Settings that need sources (step (c))

No number below may come from learning-wiki or any wiki page (CLAUDE.md). "Read" is the level recorded in
a literature note.

| # | Setting | Use | Primary source to read | On record now |
|---|---|---|---|---|
| 1 | WD_GAP_S, seconds between attempts beyond rt | clock | none published on record; dataset-derived from spent corpora (below) | SIT_GAP_MED 5 s was set on bridge06 at step grain (realism/fix1.py), not problem grain |
| 2 | rt itself (RT_BASE 4.0, RT_PER_ELEM 3.0, RT_CHUNK 3.0, RT_SD .3) | clock | none on record: constants.yaml lists RT_BASE as judgement with no source | judgement; check against spent corpora below |
| 3 | WD_DAY_START, WD_LESSON_S, WD_DOMAIN_GAP_S, WD_RESTUDY_S | placing the day | lesson-to-lesson lag: K50 §2.2's England study (median 1 h 26 min between lessons the same day; read FULL) | judgement otherwise; widen as unpublished |
| 4 | WD_S_AMP, WD_S_TAU: the short item trace | WD_SHORT | Pelánek 2015, EDM short paper (FULL read, H2 §5.11: staircase, f(t) = 1.6 - 0.1 log t; re-read for the unit of t and the staircase values, which the note does not record); Pavlik & Anderson 2005, *Cognitive Science* 29(4), doi:10.1207/s15516709cog0000_14 (ABS only: read in full for decay in seconds and h); Glenberg 1976, *JVLVB* 15(1), doi:10.1016/S0022-5371(76)90002-5 (not read: request from David) | MEM_FAST and MEM_FAST_DAYS come from a separate programme study (D0004), and XES3G5M is now **reserved**: it cannot set a new constant |
| 5 | The size P3's sourced clause checks: within-session spacing of repeated items, delayed test | WD_SHORT's check | Cepeda et al. 2006, doi:10.1037/0033-2909.132.3.354 (FULL read; extract the short-ISI, short-RI bins, not yet recorded); Karpicke & Bauernschmidt 2011, doi:10.1037/a0023436 (ABS: request; lags in trials within one session, x3); Pyc & Rawson 2009, doi:10.1016/j.jml.2009.01.004 (fragments only: request; short vs long lag within a session) | none recorded at session grain |
| 6 | B10 sizes and the restored gaps | B10 (row 229) | Kang & Pashler 2012, doi:10.1002/acp.1801 (read: about .7 and its null about .10; the printed F and MSE disagree, diag/SOURCE-CHECKS.md); re-read pp. 98-99 for the filler length in the temporal-spaced condition, in seconds | sizes read; filler length not recorded |
| 7 | B10's sign-only partner | B10 | Brunmair & Richter 2019 p. 1045 (read: immediate succession g .73 against temporally spaced .22) | read |
| 8 | Effort decline per minute (only if STAMINA moves from position to time) | state | Sievertsen, Gino & Piovesan 2016 (K50 §1.5, read as a summary through PMC: read in full) | per position only |
| 9 | FSRS same-day stability rule (w17-w19), for row 19's comparison | row 19 | the FSRS algorithm specification (H2 §5.9 read FULL; the w17-w19 default values not recorded: record them); Ye, Su & Cao 2022, doi:10.1145/3534678.3539081 (ABS) | form recorded, values not |

**Corpora with within-session time** (data/ATLAS.md, data/data-sources.json, holdout.yaml; none loaded for this note):
- Usable to set or check (spent): `assist17` (ASSISTments Longitudinal; timestamps; set SIT_BREAK and SIT_P2);
  `bridge06` (step-level; set SIT_GAP and SIT_START); `edmcup2023` (`action_logs`, UNIX seconds at ms grain;
  ATLAS row "action_logs.csv"); `ednet-kt1` (adult; 267,348 same-item repeats within 24 h, median gap 14 min, row 28;
  under the "no model training" rule, so diagnostics only); `duolingo-hlr` (adult; last lag only).
- Not usable at this grain: `algebra0607` and `junyi2020` (98.9% of rows on a 15-minute grid).
- Reserved, never to set a constant: `xes3g5m` and `slepemapy` (generalisation level 2), `assist2012`
  (flight 3).
- Untouched and worth a metadata check: DataShop `ds5513` (Statistics Cloze, a randomised practice schedule; its
  conditions are UNVERIFIED, ATLAS "DataShop college sets"). It is the only randomised schedule with timestamps on
  record; if its conditions are within-session lags, it is the best check for setting 5.

## 5. What re-runs with the switch on (step (d)), and the cost

Timings on record: `patterns.main` at N 1500 285 s alone (755-1148 s with shared cores;
out/discrimination-v2/placement-v3.md); a TGT job 77-95 s (diag/out/h4-ablation-arms records; diag/joint_fit.py); a KA
job at N 400 14-25 s (lab and diag records); the joint fit about 3-4.4 h on one worker (diag/joint_fit.py); row 31's
ensemble 9 h on 3 workers for 8 configurations (diag/row92_93_joint.py); discrimination_v2's 150 runs about 4-6 h on 3
workers.

| Step | What runs | Why it must | CPU-hours |
|---|---|---|---|
| (b) P1 | MAIN, TGT, KA, seed 0, head and edit; World hash; tests | off-identity | 0.2 |
| (b) P2 | clock alone: trace of item lags; MAIN, TGT, KA on seeds 0-3, both trees | expresses; side effects of the clock alone | 1 |
| (c) | the lag readout (§6) on seeds 0-3 with the plant and without; sourced-size clause; spent-corpus checks of settings 1-2 | detection floor, then size | 2-3 |
| (d) known answers | the battery on seeds 0-5 (B1, B2, B4 and B5 have same-session repeats and will move), plus B10 once row 229 lands | the battery was read at day level | 0.2 |
| (d) joint fit | diag/joint_fit.py with WD_SHORT on; row 31's ensemble only if WD_SHORT enters it as a switch | rows 92-93: spacing-only redefined to carry a within-session effect | 4-5 (27 with the ensemble) |
| (d) G9_R102 | its storage rates re-checked (diag/row102_g9_fit.py pattern search) | calibrated to B1, B2 and P13 at day level, and B1 and B2 move | 4-8 |
| (d) OCC_SD | P8's parallel-form statistics (OCC_rt_same, OCC_rt_week) | its key stays on the day and tests read no item memory, so expected unchanged: a check, not a refit | 0.5 |
| (d) fingerprints | discrimination_v2 (150 runs) | every held-out target's `discriminating` value was read without the clock | 12-18 |
| (d) flights | re-read flight 2's proxies (IL1_d1, P9_testing, LF_rt, KPg_gap) and cones on spent seeds with the switch on | flights 1-2 were flown at day level | 4-8 |
| **Total** | | | **about 30-45, or 50-70 with the ensemble** |

**Flights 1-2.** Flight 1's passing re-flight and flight 2 flew on Algebra I 2006-07 halves A and B, whose rows sit
on a 15-minute grid (holdout.yaml), so neither could see time within the day. Their verdicts stand for the model as flown. With the switch on, the day-level predictions move
a little (§2.2's day boundary; WD_SHORT's effect on durable gains). If every flight-2 proxy stays in its cone, the
verdict carries with a disclosure. If one leaves, flight 2 is re-flown on another corpus before the switch is adopted. A
within-session prediction can be tested only on a corpus with second-grain time that is not spent; assist2012 is
reserved for flight 3, so flight 3 is the natural first test, if the switch is decided before its registration.

**Agent time to steps (b)-(d):** (b) 6-10 h; (c) 8-12 h of reading, plus David's turnaround on the requested papers;
(d) 10-16 h. About 25-40 agent-hours in total, and about 30-70 CPU-hours (1-2 days on 3 local workers, or a few hours
rented, per).

## 6. Proposed pass rule for the switch's first run (DRAFT; superseded by section 6a, 21 Nov)

Not adopted. Written so it can be committed as it stands, alone, before any run (PROCESS.md: pass rules committed
alone; spent seeds only).

    Row 401, first run. DEVELOPMENT EVIDENCE ON SPENT SEEDS; not a registration; nothing is adopted.
    Seeds 0-3 (spent). Config C2 (emulator_v2.R5 + H), as rows 250 and 263. The edit tree carries WD_CLOCK and
    WD_SHORT, both default 0.

    READOUTS
      MAIN  patterns.main in full, C2, N 1500 (row 250's readout_main).
      TGT   the 33 C2 targets (clone_lab Readout.targets(1500)).
      KA    the known-answer battery B1-B9 (clone_lab Readout.ka(), N 400).
      LAG   a custom readout (diag/row401_lag.py, written with this rule): fresh facts on a branch of a warm world at
            day 180, N 1500, 20 facts per learner, one study, then three retrievals with the answer shown in one
            session, arms MASSED (consecutive) and SPACED (WD_LAG_TEST = 900 s of wd_wait between retrievals),
            learners split in half by a fixed stream; final recall at +7 calendar days through the world's accessor.
            Statistic g = (SPACED - MASSED) / pooled SD per seed; SE over seeds.

    P1 NULL. WD_CLOCK 0, WD_SHORT 0, edit/ against head/, seed 0: MAIN, TGT and KA digests identical, the World hash
       after 60 school days identical, and the preflight's other named statistics identical. Else stop: nothing read.
    P2 THE CLOCK EXPRESSES, AND ALONE IS NEAR-NULL. WD_CLOCK 1, WD_SHORT 0:
       (a) a scripted trace on seed 0: two attempts on one item 900 s apart read lag 900/86400 d, and mem differs from
           its lag-0 value by 1.2 (1 - e^(-(900/86400)/1.2)) to 1e-9 (derived, .0104);
       (b) LAG, seeds 0-3: |g| < .05. Else FAIL: THE CLOCK MOVES MORE THAN ITS CONSTANTS ALLOW (look for a bug);
       (c) REPORTED, not a criterion: every MAIN statistic, TGT target and KA contrast whose paired |change| exceeds
           3 SE, with sign (expected: few and small; the day-boundary shift of §2.2).
    P3 DETECTION FLOOR. WD_CLOCK 1, WD_SHORT 1 with a PLANT fixed here (not a source): WD_S_AMP 1.0 logit,
       WD_S_TAU 600 s. Before the run, record the plant's resolution: the SE of g on LAG at the null (P2(b)'s seeds).
       If the plant's expected lift in p on a massed repeat (computed from the plant alone, before the run) is under
       3 SE: PLANT TOO SMALL: NOT READ.
       PASS if LAG's mean g over seeds 0-3 is > 0 and its z >= 3, AND the null arm (WD_S_AMP 0) reads |z| < 2.
       Wrong sign: FAIL, DIRECTION. Else FLOOR FAIL: NOT READ.
    P4 SOURCED SIZE (added by amendment after step (c), before its run): the plant replaced by the sourced WD_S_AMP and
       WD_S_TAU; LAG's g compared with the sourced within-session effect (§4 setting 5) with its spread and widening,
       by known_answers' z rule; and B10's null clause (temporal spaced vs massed, new exemplars) once row 229 lands.

    A valid candidate if P1, P2 and P3 pass. Adoption is David's decision. Every rounded number is rounded once, from
    the unrounded means.

## 6a. Adopted pass rule (21 Nov 2026; supersedes the draft in section 6, with sleep added)

Adopted by the main session under before any code or run. It is §6's draft with three changes: WD_SLEEP is
part of the edit tree (David, 21 Nov: sleep is part of this change, and the clock is never switched on alone); two
clauses check the sleep term (P2s, the re-split identity, and P5, its sourced size); and the clock-alone arm in P2 is a
test arm only, never a candidate for adoption. The sleep form and sizes are those of
`reviews/2026-11-21-row401-sleep-sources.md` ("Recommended form and sizes"), including its scope note from Werchan &
Gómez 2014 (section 3g): the step acts on the item traces of what was practised, never on component gain or transfer.

    Row 401, first run. DEVELOPMENT EVIDENCE ON SPENT SEEDS; not a registration; nothing is adopted.
    Seeds 0-3 (spent). Config C2 (emulator_v2.R5 + H), as rows 250 and 263. The edit tree carries WD_CLOCK, WD_SHORT
    and WD_SLEEP, all default 0. WD_SHORT and WD_SLEEP raise unless WD_CLOCK is 1.

    READOUTS: MAIN, TGT, KA and LAG as in section 6, and
      NIGHT  a custom readout (diag/row401_night.py, written with the build): fresh facts on a branch of a warm world
             at day 180, N 1500, 20 facts per learner, one study and one retrieval with the answer shown, learners
             split in half by a fixed stream. Arm WAKE: practice at 09:00, test at 21:00 the same day. Arm SLEEP:
             practice 2 h before the learner's bedtime, test 12 h later. Statistic: retention (proportion
             correct) SLEEP minus WAKE in percentage points, and g; per seed, SE over seeds. Only arms with training
             accuracy 50-80% are read (the sourced size is for moderate encoding).

    P1 NULL. All three flags 0, edit/ against head/, seed 0: MAIN, TGT and KA digests identical, the World hash after
       60 school days identical, and the preflight's other named statistics identical. Else stop: nothing read.
    P2 THE CLOCK EXPRESSES, AND ALONE IS NEAR-NULL (a test arm; never adopted alone). WD_CLOCK 1, the others 0:
       (a), (b) and (c) as in section 6.
    P2s THE RE-SPLIT DOES NOT DOUBLE-COUNT. WD_CLOCK 1, WD_SLEEP 1, WD_SHORT 0, the sleep sizes at their central values
       and the waking rate re-derived by the build's rule (written in the design note before the run):
       (a) a scripted trace on seed 0: an item practised at 15:00 and tested at 15:00 one and two days later (one
           and two nights) reads the same retrievability as the flags-off model at lags 1 and 2 to 1e-6. Else FAIL:
           THE SPLIT ADDS TO THE FITTED CURVE;
       (b) the sign check: a 12-hour gap awake (practice 09:00, test 21:00) reads lower retrievability than the
           flags-off model at lag 0.5, because the waking rate rose in the re-split; and a 12-hour gap holding a night
           reads higher retrievability than the 12-hour gap awake. Either sign reversed: FAIL, DIRECTION;
       (c) REPORTED, not a criterion: every MAIN statistic, TGT target and KA contrast whose paired |change| exceeds
           3 SE, with sign;
       (d) the transfer and component-gain statistics (TF_ratio and the MAIN statistics the preflight names under
           growth and transfer) do not change beyond 3 SE: the step reaches item traces only (Werchan scope). A change
           beyond 3 SE is FAIL: SCOPE.
    P3 DETECTION FLOOR (the short trace), as in section 6, with WD_SLEEP 0 and then again with WD_SLEEP 1 at its
       central sizes (the floor must hold with sleep on).
    P4 SOURCED SIZE (the short trace), as in section 6: by amendment after step (c), before its run.
    P5 SOURCED SIZE (sleep). All three flags 1, the short trace at its sourced or (until then) planted values, sleep at
       its central values: NIGHT's mean over seeds 0-3, SLEEP minus WAKE, lies in +2 to +13 percentage points
       (central +7), and its g in .15 to .55 (central .30). Below the band: FAIL, TOO SMALL; above: FAIL, TOO LARGE;
       wrong sign: FAIL, DIRECTION. The settings marked unverified (Backhaus pp. 78-80, Gais 2006, Glenberg 1976) are
       run at both ends of their widened bands, and the verdict is reported at each.

    A valid candidate if P1, P2, P2s, P3 and P5 pass (P4 once amended in). Adoption is David's decision, and the three
    flags are adopted together or not at all. Every rounded number is rounded once, from the unrounded means.

### 6a.1 The sleep re-split rule (21 Nov 2026; written before any WD_SLEEP run)

The rule `diag/row401_short_sleep.py` builds (`_wd_sleep_age`), by which the waking decay rate and the night step are
set so that a gap holding one night reproduces today's fitted day curve. Nothing is added on top of that curve.

- **Waking units.** Each learner has a bedtime `bd` and a wake time `wk` (seconds after midnight), fixed for the year.
  A calendar day's waking span from `wk` to `bd` counts one unit. The night counts nothing (review form (a) and (b)). For
  a time T = c + s/86400: ω(T) = c + clip((s − wk) / (bd − wk), 0, 1).
- **The age** read by item memory, in fitted days, from a stamp (the last review for retrievability's t, the last
  sighting for the fast term's lag) to now: u = ω(now) − ω(stamp) waking units; `before` = the waking units from the
  stamp to the first bedtime after it; `ref` = the share of the waking span from 15:00 to bedtime (WD_SL_REF_S, the
  practice time of P2s(a)).
  - Before that first bedtime: age = κ u.
  - From it on: age = u + keep (κ − 1) max(before − ref, 0).
- **Why it reproduces the curve.** A gap from any time on day c to the same time on day c + n holds n nights and reads
  u = n exactly, because every calendar day's waking span counts once and the span is the same every night of the year.
  With keep = 0 (central) the age is then exactly n days, for any practice time and at both terms. So the fitted day
  curve is reproduced for every whole-day gap. Only gaps shorter than a day, or not whole days, read differently, which
  is what row 401 is for.
- **The waking rate and the step.** The off model counts 1 day per 24 h. On, a waking hour counts κ / (bd − wk) days
  before the first night and 1 / (bd − wk) after it. For a 14.7 h waking span and κ = 2 that is 0.136 and 0.068 days an
  hour, against 0.042. So the waking rate rises, and more so before the first night. At the first bedtime the age drops
  from κ·before to before (keep 0). Retrievability and the fast term rise overnight (review form (c): a one-off step),
  and the trace then decays at 1/κ of its pre-sleep rate (form (c): the stabilisation). κ is the stabilisation factor
  read off Payne et al. (2012): waking forgetting after a night is about half that straight after learning, so κ = 2,
  band 1.0-2.5 (the review's ×0.4 to ×1.0 of the rate). That source is adult only, so the band stays wide:
  **unverified, band widened** (Backhaus et al. 2008 pp. 78-80 and Gais et al. 2006 are unread).
- **The review contradicts itself here, and keep is how the build records it.** The review asks both that "any 24 h
  gap with one night still reproduces the fitted day curve" and that "what was lost while awake before sleep is not
  recovered" (§6.4: Payne at 24 h, +0.7 against −6.5 points; James's object locations). Once κ > 1 these cannot both
  hold. Take a step that does not grow with the waking time before sleep, and a 24 h gap that starts a share b of the
  waking span before bedtime. Its age is κb − δ + (1 − b). That equals 1 for every b only if κ = 1, that is, with no
  stabilisation. The only step that keeps the identity for every b (keep 0) removes (κ − 1)·before. That recovers the
  extra pre-sleep decay in proportion, so sleep-first and wake-first learning read the same at 24 h, against Payne. keep
  = 1 keeps the excess: age at 24 h = 1 + (κ − 1) max(before − ref, 0). Then wake-first learning reads older at 24 h,
  as in Payne, and the identity holds only for practice at or after 15:00. Both satisfy P2s(a), which practises at
  15:00. keep = 0 is central, because it is what the review's re-split sentence and the adopted rule state. keep = 1 is
  the other end of an **unverified** setting (Gais 2006 unread). NIGHT cannot tell them apart: its SLEEP arm practises 2 h
  before bed (before < ref), and its WAKE arm crosses no night unless the learner's bedtime is before 21:00.
- **Scope.** Both day-scale terms of item memory are re-split: the fast trace's lag (MEM_FAST, MEM_FAST_DAYS) and
  retrievability's t. Both were fitted with a night inside every gap of a day or more, and both read the calendar day.
  The fast term is therefore held to P2s(a)'s tolerance as well. The short trace (WD_SHORT, in seconds) is not
  re-split. Component memory (`decay_to`, KC_HALF), `space()`, the anchors and every other day-keyed rule stay on the
  calendar day (option B). So the step reaches item traces only, as Werchan & Gómez's scope requires. Its one route to
  component gain is the existing retrieval-effort route through p (§2.4), and P2s(d) checks that route.
- **The sleep window** (review, "Sleep window"). Wake time is 06:50 with a per-learner SD of 30 min. Bedtime follows
  Snell's table (21:00 at 8, 21:20, 21:25, 21:30, 21:35, 21:50, 22:10 at 14), linear between ages, read at the year's
  starting age (age(w) at day 0: 8.5, so 21:10) and recomputed at `new_cycle`, with a per-learner SD of 45 min. Both
  are drawn once per learner from the stream [seed, 7930] only. They are clipped to 18:00-23:59 and 04:00-09:00
  (judgement; reached only beyond 2.5 SD). The habitual-against-nightly split of the SD is not established by any
  source read, so the whole SD is taken as habitual. That is what keeps a learner's nights one length.
- **Nothing is tuned to P5.** Its band (+2 to +13 points, g .15 to .55) is checked, not fitted. The step's size follows
  from κ, the window and the fitted curve.

### 6a.2 First run of the short trace and sleep (21 Nov 2026; development evidence on spent seeds 0-3)

`diag/row401_short_sleep.py` (pass rule committed in an earlier commit, Amendment 1 in an earlier commit); aggregates in
`out/row401-short-sleep/`. Not a candidate: P2(b), P2s(d), P3 and P5 fail.

| Check | Result |
|---|---|
| P1 null, all three flags off, seed 0 | **PASS**: MAIN, TGT, KA, designs a-e, both World hashes, OBS and the tests identical |
| P2(a) re-run (reported) | lag error −1.5e-16 d, fast-term error −2.2e-16 |
| P2(b) LAG, clock alone | **FAIL**: mean g .094 (SE .028; seeds .042, .134, .050, .152), against \|g\| < .05 |
| P2(c), clock against head | 15 of 414 MAIN keys beyond 3 SE (about 24 expected by chance at 3 df), no TGT target; KA B2's sign verdict moves from −  to none |
| P2s(a) re-split identity | **PASS** after Amendment 1: retrievability .9000 and .8250 at 1 and 2 days, fast term too, error 0.0 |
| P2s(b) sign | **PASS**: R .850 after 12 h awake, .946 off at 0.5 d, .980 after 12 h with a night |
| P2s(c), sleep against clock | 20 MAIN keys beyond 3 SE, TGT P2-SC (−.009, SE .002), no KA contrast |
| P2s(d) scope | **FAIL: SCOPE**: P7_level_gain_1 and _21 (+.0017 on .045 and .040, about 4 and 5 SE); 2 of 27 keys, with 1.6 expected by chance; no transfer key |
| P3 floor | **FLOOR FAIL: NOT READ**, sleep off and on: plant g 3.29 (z 58) and 3.41 (z 156), but the null arm reads z 3.3 and 10.6 |
| P5 NIGHT | **FAIL, TOO LARGE** at every setting: +36.1 points (g 10.0) central; +30.7 at κ 1, +37.1 at κ 2.5, +38.6 at keep 1 |

What the failures show.
1. **LAG's and NIGHT's g are not on a human scale.** The fact engine has almost no between-learner variance: the
   pooled SD of final recall is .009-.011 in LAG and .02-.04 in NIGHT. So the clock's true within-session effect, the
   0.0104-logit fast-term loss at 15 min of §2.3 (a 0.001 rise in final recall), reads g ≈ .1 in LAG. P2(b) is a real
   effect of the constants, not a bug; the .05 threshold assumed a realistic SD. For the same reason P3's null arm is
   not null (with sleep on, a waking minute counts κ·24 / (bd − wk) minutes, so the clock's loss is about 3× larger
   and z reaches 10.6). The plant is detected overwhelmingly and in the right direction.
2. **P5 is too large because the fitted day curve is steep for a once-studied fact, not because of the step.**
   Retention 12 h after one study and one retrieval reads .11 awake and .47 across a night. The sources show about
   .6-.7 awake (Potkin 6.1 of 10; Payne's wake arm +0.8 points from training). Without the step (κ 1) the difference is
   already +31 points. Most of it comes from the re-split's "no decay at night, a whole day's decay in about 14.6
   waking hours" acting on the 1.2-logit fast term (e-folding 1.2 days).
3. **NIGHT's arms do not hold the experiments' conditions.** 40% of WAKE learners have a bedtime before 21:00, so
   their 21:00 test falls after sleep onset and takes the step. 35% of SLEEP learners are tested before they wake.
   That is also why keep moves NIGHT (+38.6 against +36.1 points). The script's docstring said it could not, which was
   wrong for these learners.
4. **P2s(d)'s key set is wider than its intent.** P7_level_gain_* are log-loss gains of a level estimate, which reads
   item accuracy, not component gain; they matched "gain". The verdict stands as registered.

## 7. Risks row 401 does not state

1. The clock alone is near-null (§2.3). The effects row 401 lists need WD_SHORT. Its constants have no primary source
   read yet, and the source of today's fast-trace constants, XES3G5M, is reserved.
2. Three copies of the item-memory equation outside world.py (§1.3). If they are not routed through the accessor, the
   fact statistics and the evaluator's fact engine keep day time while `attempt` does not.
3. Two clocks. SIT_TIME's seconds are drawn after the fact and no rule reads them. With the clock on, they must be
   refused or replaced by the clock, or the estimator sees a time memory never used.
4. The day boundary moves day-level lags (§2.2). "Day-level results are unaffected" cannot be assumed; P2(c) reports.
5. B10 needs more than the clock (§2.5), and a component-level short trace would break B10's own null (§2.4).
6. Seven same-day rules stay day-keyed (§1.3). Row 56's "the same day", G9's per-day storage and component spacing do
   not become minutes. That is a stated limit of option B, not an oversight.
7. The evaluator's design format has no time within a session; the wait op is new evaluator code (§2.5).
8. `g9_clk` is a seconds-within-day clock that nothing reads (row 19 of §1.1). Remove it or reuse it, but do not
   mistake it for one that works.
9. Lessons and restudy get a duration (WD_LESSON_S, WD_RESTUDY_S). That is a judgement that changes where a restudy
   arm sits in time (row 30's "restudy has no time cost" hole).
6. Found in the clock build (21 Nov). `evaluate.run_facts` also writes `last_seen` (§2.5 listed only
   `patterns.py` and `workarounds.py`); it now goes through `stamp_seen`. With the clock on, the day boundary already
   moves lags after three school days (a lag read 3.149 d where the off model reads 1.0), so P2(c)'s side effects are
   expected to be wider than §2.2's "slightly". `wd_rev` starts at 0.0, mirroring `rev_day`, not -999.0 (R is 0 at
   stability 0 either way). `realism_fix1_tests` T3(i) allows SIT_* reads only in `build`, so the refusal of SIT_TIME
   and SIT_SCHED sits there.
