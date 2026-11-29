"""
Wide-box refit of the no-coupling rival (GC0-AE1, KC_HALF free), and, if it reaches GO, the frozen fade-out test against
it. PRE-REGISTRATION ONLY (written 10 Nov 2026; approved for registration by David the same day). This file holds the
docstring only until a cross-family review (PROCESS 47) and an independent freeze have passed it. Nothing has been run
under it.

Frozen inputs, never edited. rival_coupling_cc.py (sha256 6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab)
and rival_coupling_fadeout.py (sha256 ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc), frozen at
(reviews/2026-11-10-fadeout-freeze.md). This script imports them. It replaces nothing on disk and patches
only module attributes in its own processes. Both hashes are checked, and the checks recorded, before round 1, before
the floor and before the rig. A mismatch stops the study.

Why. The fade-out study ended RIVAL-NOT-FITTABLE (out/rival-coupling-fadeout/RESULT.json). That verdict is a
bounded-search result: each of tier 2's three directly run best points had an influential constant within 5% of a box
edge, and the frozen rule allowed one bound extension only, already spent in tier 1. This registration asks the one
question that verdict leaves open: does a rival exist in a box widened at exactly those edges?

Disclosure (8). This box is chosen after seeing the positions of the tier-2 best points, which is what the bound rule
anticipates: an edge-hugging optimum calls for a wider box. The positions and the full-size row misses of the
direct-run points were seen (RESULT.json: worst misses 2.6, 4.4 and 5.3 tolerances on F4-F6; P13 passing). No floor,
rig, Delta_T1 or other persistence statistic exists for any rival, because none was computed. The refit's targets are
the coupling model's own calibration rows, not data.


1. Which bounds widen, and the rule (stated before the numbers)
---------------------------------------------------------------
Which. A constant is widened, on that side only, if it lies within 5% of the box width of an edge at any of tier 2's
three directly run points (out/rival-coupling-cc/t2confirm.json: r01, r06, r23). That is the frozen bound rule's test
(rival_coupling_cc report_boundcheck). The check was computed from the tier-2 box (box-t2.json, identical to
rival_coupling_cc.BOX_T2):
  r01: GEN_B lower (.0464; bound .0278), RATE_B lower (.1211; bound .10), KC_HALF upper (563.9; bound 585)
  r06: GEN_B upper (.7261; bound .75), K_EPS lower (.0674; bound .0667)
  r23: GEN_B lower (.0569), K_EPS upper (.5971; bound .60)
  Also at their 0 floor: K_LEVEL (r06 .061, r23 .008) and RATE_G_SD (r06 .005). These are natural floors, never
  widened (below).
No other constant is near an edge. GEN_H and the upper sides of RATE_B, K_LEVEL and RATE_G_SD stay as in tier 2.
The influence test is not reapplied: the coordinator's brief names every edge-touching constant, and widening a
non-influential constant costs only design density.

Rule for each new bound, in order:
  (a) Sourced limit. A sourced range for the quantity the constant represents, at the programme's read standard (a
      constants.yaml source whose quantity_measured matches the quantity_used), sets the bound.
  (b) Definitional or physical limit. The bound may not cross a limit set by the constant's meaning.
  (c) Otherwise, the programme's box convention: the current bound times 3 (upper) or divided by 3 (lower), the same
      step the tier-1 extension and study pd used.
  The bound is the (c) value, truncated at any (b) limit, or replaced by an (a) limit where one exists. Fit quality
  never sets a bound.
Applying it:
  - GEN_B (loading of capacity b on log k_tilde).
    (a) None: constants.yaml lists the literal 0.25 b + 0.15 h as judgement, with no source.
    (b) GEN_B >= 0, because the rival's learner factor must raise growth (mechanisms.yaml: "a learner factor raises
        growth on every component").
    Result: lower .0278 / 3 = .00926 (above 0, so not truncated); upper .75 x 3 = 2.25.
  - K_EPS (component-specific SD of log k_tilde).
    (a) None.
    (b) K_EPS > 0: at 0 a learner's components would share one ceiling exactly, which is a different model, not a
        parameter value.
    Result: lower .0667 / 3 = .0222; upper .60 x 3 = 1.80.
  - RATE_B (loading of b in the learning rate).
    (a) None: judgement, no source.
    (b) RATE_B >= 0 (capacity speeds learning; world.py docstring, Stern 2017 as cited there).
    Result: lower .10 / 3 = .0333.
  - KC_HALF (base forgetting half-life, calendar days).
    (a) The registry's source (Tatel & Ackerman 2025, doi 10.1037/bul0000481, about 6.5 months) is flagged
        wrong-quantity, abstract-only and off-population for this constant, so it sets no bound.
    (b) No physical upper limit applies. As a stated limit of identifiability, a base half-life far beyond the
        simulated span acts as no forgetting there. The ×3 value is kept below 3 x the two-year span (about 2,190
        calendar days).
    Result: upper 585 x 3 = 1,755.
  - Natural floors, kept: K_LEVEL >= 0 (coupling only raises a ceiling, so a rival compensating for it needs no lower
    one; rival_coupling_cc NATURAL_FLOOR) and RATE_G_SD >= 0 (an SD).
Wide box (BOX_W): GEN_B [.00926, 2.25], GEN_H [.05, .45], K_EPS [.0222, 1.80], K_LEVEL [0, ln 5], RATE_B [.0333, .90],
RATE_G_SD [0, .60], KC_HALF [65, 1,755], in rival_coupling_cc.BOX_T2's key order.


2. Fit rows, centres, tolerances and GO: unchanged from tier 2
-------------------------------------------------------------
Rows: F1 P13_summer_loss, F2 P2_achievement, F3 general-factor share, F4 pooled mean, F5 pooled SD, F6 pooled
two-year gain. Guard rows: P5_item_repeat, P5_rich_pt, P7_item_ratio. Only the WHITELIST is ever loaded, so no
held-out row is read.
Centres and tolerances come from the coupling base at full size on spent seeds 0-4, the same runs tier 1 and tier 2
were confirmed against (out/rival-coupling-cc/runs/confirm, base-*). They are computed by rival_coupling_cc's
targets_from_base: F1 to its band (.05, .35) with the GO margin; F2-F6 within max(SD_b, SE_554).
GO: every fit row's full-size 5-seed mean passes (rival_coupling_cc report_confirm's rule). The chosen rival is the GO
point with the smallest worst-row miss. Its config carries GC 0, AE 1 and KC_HALF.


3. Screening, and when a small-world screen is trusted
------------------------------------------------------
Round 2 of tier 2 scored r23 at 0.0 at N 500, yet at full size it missed F4 and F5. So in this registration a small
world only PROPOSES points, and every decision is taken at full size:
  Round 1 (N 500, exploration). Maximin Latin hypercube over BOX_W: 100 points plus 20 held-out points, seed 0.
    Generator seeds 20261113 (design) and 20261114 (held-out). One fitrun and one patterns run each (as
    rival_coupling_cc fit1). Ridge-quadratic emulators per row, gated at held-out R^2 >= .7.
  Trust rule for the N 500 screen. The implausibility of each row adds a pre-stated small-world discrepancy variance
    delta_k^2 to its denominator. delta_k^2 is the mean over the 9 existing paired points of (full-size 5-seed mean
    minus N 500 3-seed mean)^2 for that row. The pairs are tier 1 round 2 (r29, r25, r06) against confirm, the
    extension round (e10, e23, e16) against confirm2, and tier 2 round 2 (r23, r06, r01) against t2confirm, all
    existing refit outputs. Cut 3.
    A row whose emulator fails the gate is not used to exclude points. If fewer than 30 candidates are not
    implausible, the 30 are drawn from the 500 least implausible (rival_coupling_cc's rule).
  Round 2 (FULL SIZE, the screen that decides). 30 maximin points from that region, generator seed 20261115, each at
    N 1,500 on spent seeds 0, 1 and 2. They are ranked by full-size seed means (rival_coupling_cc row_score's
    worst-row miss), never by the emulator.
  Confirmation (FULL SIZE, decisive). The 3 best round-2 points get seeds 3 and 4 added, making seeds 0-4 at full
    size. GO is judged on the 5-seed means (section 2). This is the direct-run check: no emulator value decides.


4. Budget and hard stop
-----------------------
Local CPU, at most 3 workers at nice 19, OMP_NUM_THREADS=1. Unit costs measured in this session on this machine:
N 500 fit point about 3 core-min; full-size fit point (patterns plus fitrun) about 6 core-min; E2 world about 0.5;
E1 world about 0.9.
  round 1: 120 x 3                                          about 360 core-min
  round 2: 30 points x 3 seeds x 6                          about 540
  confirmation: 3 points x 2 seeds x 6                      about 36
  E2/E1 floor (frozen specs_floorE: 4 plants x 2 x 10)       about 55
  rig (frozen specs_rig: 2 models x 2 designs x 21)          about 60
  total about 1,050 core-min, about 5.8 h on 3 cores.
HARD STOP: 7 h of refit wall time (round 1, round 2, confirmation), counted from the first job. If it fires before
confirmation completes, the study stops and reports, with no verdict, and a further extension needs a new recorded
decision by David. The floor and rig run only after a GO and are capped at 3 h further. Jobs are resume-safe, chained
across the 2-hour tool limit by a tracked background task, with a watchdog for each stop.


5. Seeds
--------
  - Refit: spent calibration seeds 0-4 only, the seeds the centres come from (as tiers 1 and 2).
  - Floor: 22-31. Rig: 41-61. These are the frozen fade-out code's own seed lists (FLOOR_SEEDS, SEP_SEEDS). Neither
    has been read by any floor, rig or counted statistic of this programme's fade-out or cc studies (no runs/floorE,
    runs/rig, cc runs/sep or runs/floor exist; checked in fade-out Amendment 7). They are reserved for this
    registration.
  - Discovery seeds 10-19 are not used. No other seed is touched.


6. Verdicts (exactly one)
-------------------------
  (i) GO at confirmation. The fade-out test then runs in its frozen order, from an earlier commit, against the new rival:
      the E2 floor, then the decisive rig. The final verdict is the frozen report_rig's, from its frozen list:
        SEPARABLE (B persistence Delta_T1, Fuchs 2023 design, 44 vs 21 at follow-up)
        NOT-SEPARABLE-AT-REALISTIC-N
        NOT-SEPARABLE-AT-REALISTIC-N (immediate effects unmatched: persistence not isolated)
        INSTRUMENT FAILED (plant | floor)
        UNDETERMINED (eligibility shortfall | weak denominator | no stable immediate gain | simulation precision |
          sensitive to attrition)
      Each carries the suffix "(wide-box rival)" and, if section 7 applies, "(rival edge-fitted: <constants>)".
  (ii) No GO at confirmation: RIVAL-NOT-FITTABLE (wide box). This is FINAL for this registration: no further
      extension, no tier, and no reuse of these seeds for another refit of this rival under this registration.
  Stop: the hard stop fires (section 4). This is a stop, not a verdict.


7. What a GO point at the edge of the wide box means
---------------------------------------------------
Suppose the chosen GO point has an influential constant within 5% of a BOX_W edge (the frozen bound-rule test). The
rival is still used: it met every fit row, and the rule is about the search, not the fit. Then:
  - the verdict carries "(rival edge-fitted: <constants>)";
  - the result records that the no-coupling rival reproduces the coupling model's calibration rows only at a value
    beyond twice-extended judgement bounds (none of these constants has a sourced range), which is evidence about the
    rival's plausibility, not a separation;
  - no further widening follows under this registration.
A later study could use such a rival only after sourcing that constant's value.


8. The only new code path (designed here; written after review)
---------------------------------------------------------------
The frozen code cannot take a rival from a new confirm file without an edit: fadeout.rival_status() reads
out/rival-coupling-cc/t2confirm.json, and rival_coupling_cc.box() returns BOX_T2 for tier 2. So this script is a thin
wrapper, and it is the only new path:
  (a) Refit.
      - Before importing rival_coupling_cc, it sets RCC_TIER=3 (an env var already registered as not_data), so the
        cc module's phase prefix is "t3".
      - It replaces the module attribute rival_coupling_cc.box with a function returning BOX_W.
      - It builds its own job lists with rival_coupling_cc.fit_specs (N 500 for round 1; N 1,500 for round 2 and
        confirmation) and runs them through rival_coupling_cc's own job command (python3 rival_coupling_cc.py job
        <spec>). Each spec carries its full config, so the frozen job path is unchanged.
      - Its reports reuse rival_coupling_cc's point_stats, targets_from_base, row_score, features, emulate and
        maximin_lhd. The centres are taken explicitly from the tier-1 full-size base (phase "confirm").
      - It writes out/rival-coupling-cc/t3fit1.json, t3fit2.json and t3confirm.json, the last in report_confirm's
        format, with rival_cfg = {GC 0, AE 1, the point's constants}.
  (b) Fade-out.
      - In its own processes it sets rival_coupling_fadeout.rival_status to read t3confirm.json, with the frozen
        function's checks (GC 0, AE 1, KC_HALF present; raise if missing).
      - It redirects rival_coupling_fadeout.OUT and RUNS to out/rival-coupling-widebox/, so no frozen output is
        overwritten, and copies checks.json (B test 20 items, m_w) from out/rival-coupling-fadeout/ unchanged.
      - It launches jobs as "python3 rival_coupling_widebox.py fjob <spec>". That re-applies the same patches, then
        calls rival_coupling_fadeout.job(spec) unchanged.
      - It calls the frozen specs_floorE, report_floorE, specs_rig and report_rig, and appends section 6's suffixes to
        the verdict string report_rig returns.
  No frozen function body is altered. A selftest asserts the two frozen hashes, that the patched rival_status reads
  t3confirm.json, that box() returns BOX_W, and that fjob reaches rival_coupling_fadeout.trial_design.
No new environment variable is introduced (RCC_TIER is reused with the value 3), so data/data-sources.json needs no
entry.

Priors (written now): GO .30 (then, given GO: SEPARABLE .15, NOT-SEPARABLE .55, UNDETERMINED .20, INSTRUMENT FAILED
.10); RIVAL-NOT-FITTABLE (wide box) .55; hard stop .15.
Outputs: aggregates only, in out/rival-coupling-cc/t3*.json and out/rival-coupling-widebox/{floorE,rig,RESULT}.json,
plus a README section, a entry and the scorecard. No corpus is read, nothing unpublished is
read, and no construct is coded by a model.
"""

AMENDMENT_1 = """
AMENDMENT 1 (10 Nov 2026; before the freeze; nothing run). This takes the fixes of
reviews/2026-11-10-adversary-rival-coupling-widebox.md (openai/gpt-6-sol), as the coordinator listed them (1)-(7), and
the coordinator's addition to (4), the bias correction. Wherever this amendment conflicts with the docstring above, it
wins.

(1) Verdict wording. "No GO" reads GO NOT FOUND UNDER THIS SEARCH (wide box). It replaces RIVAL-NOT-FITTABLE (wide box).
    It does NOT establish that no rival exists: 30 full-size points and 3 confirmations cannot show nonexistence in a
    seven-dimensional box.
    The earlier fade-out verdict (RIVAL-NOT-FITTABLE, out/rival-coupling-fadeout/RESULT.json, written by frozen code
    whose string cannot change) is read the same way: GO was not found under that search (tiers 1 and 2, one bound
    extension). It does not show that no rival exists.
    Verdict set (replacing section 6 (ii)):
      GO NOT FOUND UNDER THIS SEARCH (wide box)
      GO NOT FOUND (screen coverage failed)        when (2) fails for any plant
    Either is final for this registration. Section 6 (i) is unchanged.

(2) Screen-coverage check. It needs no new search, only 15 extra full-size runs. It tests the N 500 screen and the
    30-point selection only, NOT round 2's full-size ranking.
    Plants, chosen from round 1's design (maximin LHD over BOX_W, generator 20261113, 100 points, in unit coordinates
    of BOX_W) before any round-1 result is read, by these deterministic rules:
      P_int  the design point nearest the box centre (smallest max_j |u_j - .5|);
      P_old  the design point nearest an OLD-box (BOX_T2) bound on a widened side (smallest |x_s - old bound_s| /
             width_W,s over the widened sides: GEN_B both, K_EPS both, RATE_B lower, KC_HALF upper);
      P_new  the design point nearest a NEW-box (BOX_W) bound on a widened side, by the same distance.
    Ties go to the lower index. A point already taken is skipped, and the next best is taken.
    Each plant runs at full size on spent seeds 0-4 (fitrun + patterns). Its 5-seed means become planted targets on
    F1-F6, with tier 2's tolerances. F1 uses the plant's own P13 as its centre, with the GO margin's SD; the rest use
    max(SD_b, SE_554).
    Then the EXACT round-1 screen is applied with the plant's targets in place of the coupling base's centres: the same
    emulators (reusing round 1's N 500 runs), the same bias correction (4), the same cut of 3, and the same 30-point
    maximin selection with generator 20261115.
    A plant is COVERED if both hold:
      (a) the plant's own location is not implausible against its own targets (the screen keeps it);
      (b) one of the 30 selected points lies within d* of it in unit coordinates, where d* is the median
          nearest-neighbour distance of the 100-point round-1 design (the scale round 1 itself resolves).
    (b) is a parameter-space proxy for "a point within GO of the plant", because no further full-size run is spent.
    All three plants are reported. If any is not covered, a later no-GO reads GO NOT FOUND (screen coverage failed).
    A GO verdict is unaffected: the plants test the screen's coverage, not the GO itself.

(3) Independent confirmation seeds. The centres stay on spent seeds 0-4. Round 2 ranks on seeds 0-2.
    GO is judged at confirmation on a DISJOINT set, seeds 92, 93, 94, 95, 96 (5 seeds, full size, the 3 best round-2
    points), which neither the centres nor the selection used.
    Checks done at writing:
      - work queue section 2 lists 92+ as the next free seeds;
      - no file under out/ names them (out-names, *-sNN.json run files, or "seed": NN fields: 0 hits for each);
      - QUEUE, NOW, PREREGISTRATION, STATUS and TRIAGE-LOG reserve none of them.
    They are now SPENT by this registration for the wide-box refit's confirmation only. work queue's seed line should say
    so (coordinator).
    The floor (22-31) and the rig (41-61) are unchanged. Seeds 10-19 are not used.

(4) The small-world discrepancy, with the bias correction (coordinator's addition). It replaces section 3's
    delta_k^2.
    The 9 existing pairs (tier 1 round 2 r29/r25/r06 against confirm; extension round e10/e23/e16 against confirm2;
    tier 2 round 2 r23/r06/r01 against t2confirm; each a full-size 5-seed mean minus an N 500 3-seed mean, fit rows
    only) show a SYSTEMATIC size effect, not noise. In full-size tolerance units:
      Row               mean shift   residual SD   pairs higher at full size
      P13_summer_loss   +2.41        1.11          9 of 9
      P2_achievement    +0.39        0.97          6 of 9
      F3_gshare         +0.68        0.87          7 of 9
      F4_mean           +1.83        0.32          9 of 9
      F5_sd             +1.58        0.50          9 of 9
      F6_gain           +1.35        0.45          9 of 9
    P13's unit is its SD_b of .0052; the other tolerances are .0143, .0080, .0088, .0037 and .0079.
    In raw units the mean shifts are +.0127, +.0056, +.0054, +.0161, +.0058 and +.0107.
    Correction: each row's N 500 emulator prediction is shifted by that row's raw mean shift, so it predicts full size.
    It is then compared with the full-size centres and tolerances, and only the residual variance (the variance of the
    pair differences about their mean: raw SDs .0058, .0138, .0069, .0028, .0018, .0036) is added to the implausibility
    denominator. A consistent bias moves the prediction and no longer widens what the screen accepts.
    Not shown to transfer. The correction was estimated in earlier boxes (BOX, the extended box, BOX_T2), and it is
    not shown to hold in BOX_W.
    Check: each plant's full-size 5-seed mean minus its round-1 N 500 value (one seed) is compared, row by row, with
    the mean shift. A difference more than 3 residual SDs from it is reported as "bias correction not shown to transfer
    (<row>, <plant>)". The single N 500 seed adds noise, so the residual SD used here is sqrt(resid_sd^2 + N 500
    seed-SD^2), the latter from round 1's base runs.
    If the check fails, a no-GO verdict carries "(bias correction not shown to transfer)".
    Hypothesis, not claim, for why world size raises level, spread and gain:
      - The class size is fixed at 25, so N 1,500 holds 60 classes against N 500's 20. The classes are sorted on home
        h.
      - More classes give finer home-sorted strata, and class-level inputs (incentive, climate, teacher knowledge,
        peer help) enter learning nonlinearly with level, so population means need not be size-invariant.
      - A second candidate is any harness step that samples a fixed number of learners, or uses class-referenced
        standing whose spread depends on the class count.
      - Neither is tested here.

(5) Scope limits.
    - The sign restrictions exclude specific alternatives:
      - GEN_B >= 0 and RATE_B >= 0 exclude learners with greater measured capacity who grow more slowly, for example
        because they receive less instruction;
      - K_LEVEL >= 0 excludes coupling that depresses a component's ceiling, for example interference between
        strategies;
      - K_EPS > 0 excludes perfectly shared ceilings by definition rather than testing them.
    - Seven constants against six correlated rows (F1 only a band; P2, F4 and F6 correlated) do not identify the
      mechanism or the constants. A GO need not be unique.
    - A GO means agreement with the coupling MODEL's own summaries on these rows, not empirical support for either
      account.

(6) Edge-GO wording. A GO point within 5% of a BOX_W edge on an influential constant is reported as "edge-fitted:
    <constants>". The claim in section 7 that the rival works "only at a value beyond twice-extended bounds" is
    DROPPED, unless no interior GO exists among the points actually run at full size. In that case it reads "no
    interior GO among the points run", which is still not a claim about the whole box.

(7) Separability. A GO matches the calibration rows BY CONSTRUCTION: GO requires F1-F6 inside tolerance. So the models
    cannot differ there, and any separation can come only from the frozen rig, through its matched-immediate-effect
    gate, both attrition scenarios and the decisive Delta_T1 rule at 44 vs 21. No new rig code. The frozen rig already
    reports both models' predicted distributions, type I error and power at that size.

Budget (replacing section 4's table):
  round 1: 120 x 3                                         360 core-min
  plants: 3 x 5 seeds x 6                                   90
  round 2: 30 x 3 seeds x 6                                540
  confirmation: 3 x 5 seeds (92-96) x 6                     90
  refit total                                            1,080 core-min, about 6.0 h on 3 cores
  floor and rig (frozen specs)                             about 115
HARD STOP: the refit stop rises from 7 h to 8 h of wall time, for the 30 extra full-size runs (the plants and the
5-seed confirmation), keeping about 2 h of margin. The floor and rig cap stays 3 h. At the stop the study stops and
reports, and a further extension needs David.

Priors (replacing): GO .30; GO NOT FOUND UNDER THIS SEARCH .45; GO NOT FOUND (screen coverage failed) .10; hard stop
.15. Given GO: as before.
"""

AMENDMENT_2 = """
AMENDMENT 2 (10 Nov 2026; before the freeze; nothing run). Two coordinator fixes.

(1) Rig seeds. a working note not in this repository's seed line says 41-61 carry outputs on disk, and score.IL1_SPENT_SEEDS lists 32-61 as spent.
    So the frozen fade-out text's word "fresh" for 41-61 (its line 219) was wrong. No fade-out rig ever ran, so nothing
    was compromised. A wide-box rig must not use 41-61, however.
    The rig uses UNSPENT seeds 97-117 (21 per model; 92-96 remain this registration's confirmation seeds).
    The same search as for 92-96, done at writing:
      - no file under out/ names them (out-names, *-sNN.json run files, "seed": NN fields: 0 hits over all 21);
      - QUEUE, NOW, PREREGISTRATION, STATUS, TRIAGE-LOG and work queue*.md reserve none of them (the one textual match is
        "100 + 20" design points, not seeds);
      - score.IL1_SPENT_SEEDS covers 0-61 only.
    They are passed to the frozen rig by an in-process override of rival_coupling_fadeout.SEP_SEEDS, which the
    selftest asserts. The frozen file is not edited.
    The floor stays on spent seeds 22-31, as declared. This is acceptable because a floor plants its own effects: it
    asks whether the instrument recovers a planted change, not whether the models differ, so seeds read earlier
    cannot bias it.
    The frozen job paths assert "seed in rival_coupling_cc.SPENT" (0-31, 41-61). The wrapper therefore adds 92-96 and
    97-117 to that set in-process, in its own job processes only (cjob, fjob).
    The branch work queue (a working note not in this repository section 4) records 92-96 (coordinator). a working note not in this repository is left to
    the main session.

(2) Code. The wrapper of section 8 and Amendment 1 is written below:
      - the RCC_TIER=3 refit with the BOX_W override;
      - the bias-corrected N 500 screen;
      - the plants and their coverage and transfer checks;
      - full-size round 2;
      - confirmation on 92-96;
      - rival_status reading t3confirm.json;
      - the output redirect;
      - cjob and fjob;
      - the floor and rig calls with the seed override;
      - the hash checks before round 1, the floor and the rig;
      - the 8-h refit stop and the 3-h floor-and-rig cap.
    `python3 rival_coupling_widebox.py selftest` asserts the frozen hashes, the routing and the seed overrides, and
    runs synthetic tests of every wide-box verdict, the plant rule, the coverage rule and rival_status.
    Note for the checker: the refit hard stop is 8 h, raised from the docstring's 7 h by Amendment 1 for the 30 extra
    full-size runs.
"""


AMENDMENT_3 = """
AMENDMENT 3 (10 Nov 2026; before the freeze; nothing run). This fixes the code against the registered text
(reviews/2026-11-10-widebox-freeze.md, NOT FROZEN at an earlier commit), so no re-review is needed.
(1) The screen denominator is the registered sqrt(emulator err + target sd^2 + residual^2): the frozen screen's
    sqrt(err + sd^2) plus Amendment 1 (4)'s residual variance. The code had dropped sd^2, which made the screen and
    the coverage test stricter than registered.
(2) The floor-and-rig cap (3 h) is cumulative across resumes. It is counted from a start time written once to
    markers/floor_start and read on every resume, as the 8-h refit stop is (markers/start).
(3) Phase completeness. Before every report or decision (round 1 with the plants, round 2, confirmation, the floor, the
    rig), every spec of the phase must have its run .json. Otherwise the phase is INCOMPLETE: it is recorded in
    INCOMPLETE-<phase>.json, it blocks the decision, and the study refuses with a non-zero exit and no verdict, as the
    frozen floor_cell does. A failed job can no longer silently drop a point or a seed: GO is judged on all 5
    confirmation seeds or not at all.
Advisory, stated. At GEN_B >= about 1.13 (the box centre and above), the checker found the E2 world on seed 22 failing
eligibility (143 and 147 eligible against the 158 needed). At a large GEN_B, capacity b dominates the maths screen,
so the frozen b-exclusion removes more of the bottom 20%. A GO rival in that region therefore yields the frozen
verdict UNDETERMINED (eligibility shortfall), with the wide-box suffix. This is a reachable, registered outcome, not
a defect. The box is not changed.
Also written into RESULT (Amendment 1 (6), advisory): "no interior GO among the points run", when the chosen GO is
edge-fitted and no other GO among the points run is interior.
"""

# ======================================================================================================================
# Implementation (Amendments 1-2). Imports the frozen modules and patches module attributes in its own processes only.
#   python3 rival_coupling_widebox.py selftest      hashes, routing, seed overrides, synthetic verdict tests
#   python3 rival_coupling_widebox.py run           the whole registered order (resume-safe; markers; stops)
#   python3 rival_coupling_widebox.py cjob|fjob '<json>'   one job through the frozen job functions (used by run)
# ======================================================================================================================
import hashlib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

os.environ["RCC_TIER"] = "3"  # before rival_coupling_cc is imported: phase prefix "t3"
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rival_coupling_cc as RC  # noqa: E402
import rival_coupling_fadeout as F  # noqa: E402

FROZEN = {"rival_coupling_fadeout.py": "ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc",
          "rival_coupling_cc.py": "6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab"}
WOUT = HERE / "out" / "rival-coupling-widebox"
BOX_W = {"GEN_B": (0.0833 / 3 / 3, 2.25), "GEN_H": (0.05, 0.45), "K_EPS": (0.0667 / 3, 1.80),
         "K_LEVEL": (0.0, float(np.log(5))), "RATE_B": (0.1 / 3, 0.9), "RATE_G_SD": (0.0, 0.6), "KC_HALF": (65.0, 1755.0)}
WIDENED = (("GEN_B", 0), ("GEN_B", 1), ("K_EPS", 0), ("K_EPS", 1), ("RATE_B", 0), ("KC_HALF", 1))  # (constant, side)
CONF_SEEDS = (92, 93, 94, 95, 96)
RIG_SEEDS = tuple(range(97, 118))
FLOOR_SEEDS = tuple(range(22, 32))
SEED_R1, SEED_HO, SEED_SEL = 20261113, 20261114, 20261115
REFIT_STOP_H, RIGFLOOR_CAP_H = 8.0, 3.0
# Amendment 1 (4): raw mean shift (full size minus N 500) and residual SD over the 9 existing pairs, per fit row
BIAS = {"P13_summer_loss": (0.0127, 0.0058), "P2_achievement": (0.0056, 0.0138), "F3_gshare": (0.0054, 0.0069),
        "F4_mean": (0.0161, 0.0028), "F5_sd": (0.0058, 0.0018), "F6_gain": (0.0107, 0.0036)}
FROWS = RC.FROWS


def wide_rival_status(path=None):
    """The frozen rival_status's contract, reading t3confirm.json (Amendment 2 / section 8)."""
    f = Path(path) if path else RC.OUT / "t3confirm.json"
    if not f.exists():
        raise FileNotFoundError(f"wide-box rival missing: {f} (refit incomplete; no rig run, no verdict)")
    c = json.loads(f.read_text())
    if c.get("chosen") is None:
        return "NOT-FITTABLE", None
    cfg = c["rival_cfg"]
    assert cfg.get("GC") == 0 and cfg.get("AE") == 1 and "KC_HALF" in cfg, f"wide-box rival malformed: {cfg}"
    return "FITTED", cfg


def patch():
    """In-process overrides of the frozen modules' attributes (no file is edited)."""
    RC.box = lambda: dict(BOX_W)
    RC.SPENT = frozenset(RC.SPENT) | set(CONF_SEEDS) | set(RIG_SEEDS)
    F.OUT, F.RUNS = WOUT, WOUT / "runs"
    F.SEP_SEEDS = list(RIG_SEEDS)
    F.FLOOR_SEEDS = list(FLOOR_SEEDS)
    F.rival_status = wide_rival_status


patch()


import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
def hashcheck(label):
    now = {k: hashlib.sha256((HERE / k).read_bytes()).hexdigest() for k in FROZEN}
    rec = {"check": label, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "frozen_commit": layout.history('an earlier commit'),
           "files": {k: {"frozen": FROZEN[k], "now": now[k], "match": now[k] == FROZEN[k]} for k in FROZEN}}
    rec["pass"] = all(v["match"] for v in rec["files"].values())
    WOUT.mkdir(parents=True, exist_ok=True)
    (WOUT / f"hashcheck-{label}.json").write_text(json.dumps(rec, indent=1) + "\n")
    if not rec["pass"]:
        raise SystemExit(f"HASH MISMATCH at {label}: frozen file changed, study stops")
    return rec


# ---- jobs (each in its own process, patched) ----
def run_jobs(specs, kind, workers=3, deadline=None):
    runs = RC.RUNS if kind == "cjob" else F.RUNS
    todo = [s for s in specs if not (runs / s["phase"] / f"{s['name']}.json").exists()]
    print(f"{len(specs)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        if deadline and time.time() >= deadline:
            for p, _ in live:
                p.kill()
            raise SystemExit("STOP: hard stop reached")
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = runs / s["phase"] / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            live.append((subprocess.Popen(["nice", "-n", "19", sys.executable, __file__, kind, json.dumps(s)],
                                          stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE), s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


# ---- refit ----
def to_cfg(u):
    return {k: float(lo + ui * (hi - lo)) for ui, (k, (lo, hi)) in zip(u, BOX_W.items())}


def design_r1():
    U = RC.maximin_lhd(100, len(BOX_W), SEED_R1)
    H = np.random.default_rng(SEED_HO).random((20, len(BOX_W)))
    return U, H


def pick_plants(U):
    """Amendment 1 (2): deterministic plant rule on the round-1 design (unit coordinates of BOX_W)."""
    keys = list(BOX_W)
    lo = np.array([v[0] for v in BOX_W.values()])
    wd = np.array([v[1] - v[0] for v in BOX_W.values()])
    old = RC.BOX_T2
    X = lo + U * wd
    taken = []

    def best(score):
        for i in np.lexsort((np.arange(len(U)), score)):
            if int(i) not in taken:
                taken.append(int(i))
                return int(i)
    p_int = best(np.abs(U - 0.5).max(1))
    d_old = np.min([np.abs(X[:, keys.index(k)] - old[k][s]) / wd[keys.index(k)] for k, s in WIDENED], axis=0)
    p_old = best(d_old)
    d_new = np.min([np.abs(X[:, keys.index(k)] - BOX_W[k][s]) / wd[keys.index(k)] for k, s in WIDENED], axis=0)
    p_new = best(d_new)
    return {"P_int": p_int, "P_old": p_old, "P_new": p_new}


def load_points(phase):
    """rival_coupling_cc.point_stats's parsing for a t3 phase, without its base borrowing (the wrapper never needs a
    base from a t3 phase; centres come from the full-size base, phase "confirm")."""
    pts = {}
    for f in sorted((RC.RUNS / phase).glob("*.json")):
        r = json.loads(f.read_text())
        pid, t, s_ = f.stem.rsplit("-", 2)
        d = pts.setdefault(pid, {}).setdefault(int(s_[1:]), {})
        if t == "patt":
            d.update({k: r[k] for k in ("P13_summer_loss", "P2_achievement") if k in r})
        else:
            d.update({k: r[k] for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain")})
            d["cfg"] = {k: r["spec"]["cfg"].get(k, RC.BASE_LF[k]) for k in BOX_W}
    return pts


def full_targets():
    return RC.targets_from_base(RC.point_stats("confirm")["base"])


def means(v, k):
    return float(np.mean([x[k] for x in v.values()]))


def emulators(pts):
    """Round-1 ridge-quadratic emulators per fit row, on unit coordinates, training d*, held-out h*."""
    lo = np.array([v[0] for v in BOX_W.values()])
    wd = np.array([v[1] - v[0] for v in BOX_W.values()])
    U_of = lambda v: (np.array([next(iter(v.values()))["cfg"][k] for k in BOX_W]) - lo) / wd  # noqa: E731
    tr = {k: v for k, v in pts.items() if k.startswith("d")}
    ho = {k: v for k, v in pts.items() if k.startswith("h")}
    U, Uh = np.array([U_of(v) for v in tr.values()]), np.array([U_of(v) for v in ho.values()])
    em = {}
    for k in FROWS:
        beta, r2, err = RC.emulate(U, np.array([means(v, k) for v in tr.values()]), Uh, np.array([means(v, k) for v in ho.values()]))
        em[k] = {"beta": beta, "r2": r2, "err": err, "trusted": r2 >= 0.7}
    return em


def implausibility(em, C, targets, band_rows=("P13_summer_loss",)):
    """Bias-corrected (Amendment 1 (4)): prediction + mean shift, denominator sqrt(emulator err + residual var)."""
    FC = RC.features(C)
    imp = np.zeros((len(C), len(FROWS)))
    for j, k in enumerate(FROWS):
        pred = FC @ em[k]["beta"] + BIAS[k][0]
        t = targets[k]
        if k in band_rows and "band" in t:
            dist = np.maximum(0, np.maximum(t["band"][0] - pred, pred - t["band"][1]))
        else:
            dist = np.maximum(0, np.abs(pred - t["centre"]) - 2 * t["tol"])
        imp[:, j] = dist / np.sqrt(em[k]["err"] + t["sd"] ** 2 + BIAS[k][1] ** 2)  # Amendment 3 (1)
    trusted = [j for j, k in enumerate(FROWS) if em[k]["trusted"]]
    return imp[:, trusted].max(1) if trusted else np.zeros(len(C))


def select30(em, targets, band_rows=("P13_summer_loss",)):
    C = np.random.default_rng(7).random((200_000, len(BOX_W)))
    maxI = implausibility(em, C, targets, band_rows)
    ni = np.flatnonzero(maxI <= 3.0)
    pool = C[ni] if len(ni) >= 30 else C[np.argsort(maxI)[:500]]
    g = np.random.default_rng(SEED_SEL)
    sel = [pool[g.integers(len(pool))]]
    dmin = np.sqrt(((pool - sel[0]) ** 2).sum(1))
    while len(sel) < 30:
        j = int(np.argmax(dmin))
        sel.append(pool[j])
        dmin = np.minimum(dmin, np.sqrt(((pool - pool[j]) ** 2).sum(1)))
    return np.array(sel), float(len(ni) / len(C)), ("not-implausible region" if len(ni) >= 30 else "least implausible 500")


def plant_targets(plant_full, base_tg):
    """F1-F6 centred on the plant's full-size means; F1 tolerance = the base P13 SD (the GO margin's SD)."""
    tg = {}
    for k in FROWS:
        tol = base_tg[k]["sd"] if k == "P13_summer_loss" else base_tg[k]["tol"]
        tg[k] = {"centre": plant_full[k], "tol": tol, "sd": base_tg[k]["sd"]}
    return tg


def coverage(em, u_plant, targets, dstar):
    """Amendment 1 (2): covered if (a) the plant is not implausible against its own targets and (b) a selected point
    lies within d* of it."""
    a = float(implausibility(em, u_plant[None], targets, band_rows=())[0])
    sel, share, src = select30(em, targets, band_rows=())
    dmin = float(np.sqrt(((sel - u_plant) ** 2).sum(1)).min())
    return {"implausibility_at_plant": a, "kept": a <= 3.0, "nearest_selected": dmin, "dstar": dstar,
            "near": dmin <= dstar, "covered": bool(a <= 3.0 and dmin <= dstar), "ni_share": share, "pool": src}


def transfer_check(plant_full, plant_n500, n500_sd):
    out = {}
    for k in FROWS:
        d = plant_full[k] - plant_n500[k]
        tol = np.sqrt(BIAS[k][1] ** 2 + n500_sd[k] ** 2)
        out[k] = {"diff": float(d), "mean_shift": BIAS[k][0], "z": float((d - BIAS[k][0]) / tol), "ok": bool(abs(d - BIAS[k][0]) <= 3 * tol)}
    return out


def go_table(pts, tg):
    tab = {}
    for pid, v in pts.items():
        rows = {}
        for k in FROWS:
            m = means(v, k)
            if k == "P13_summer_loss":
                sd = float(np.std([x[k] for x in v.values()], ddof=1))
                rows[k] = {"mean": m, "sd": sd, "go": bool(RC.P13_BAND[0] + sd <= m <= RC.P13_BAND[1] - sd)}
            else:
                rows[k] = {"mean": m, "miss_in_tol": (m - tg[k]["centre"]) / tg[k]["tol"], "go": bool(abs(m - tg[k]["centre"]) <= tg[k]["tol"])}
        tab[pid] = {"rows": rows, "go": all(r["go"] for r in rows.values()), "cfg": next(iter(v.values()))["cfg"],
                    "worst": max(abs(r.get("miss_in_tol", 0.0)) for r in rows.values())}
    return tab


def edge_fitted(cfg, em):
    """Section 7 / Amendment 1 (6): influential constants (top half by summed |gradient|/tol at the point, round-1
    emulators) within 5% of a BOX_W edge (natural floors K_LEVEL, RATE_G_SD at 0 excluded)."""
    tg = full_targets()
    lo = np.array([v[0] for v in BOX_W.values()])
    wd = np.array([v[1] - v[0] for v in BOX_W.values()])
    u0 = (np.array([cfg[k] for k in BOX_W]) - lo) / wd
    infl = np.zeros(len(BOX_W))
    for k in FROWS:
        sc = tg[k]["sd"] if k == "P13_summer_loss" else tg[k]["tol"]
        for j in range(len(BOX_W)):
            e = np.zeros(len(BOX_W))
            e[j] = 1e-3
            g = (RC.features((u0 + e)[None])[0] - RC.features((u0 - e)[None])[0]) @ em[k]["beta"] / 2e-3
            infl[j] += abs(g) / max(sc, 1e-9)
    names = list(BOX_W)
    top = {names[j] for j in np.argsort(-infl)[: len(names) // 2]}
    near = [k for k, (l_, h_) in BOX_W.items() if ((cfg[k] - l_) < 0.05 * (h_ - l_) and k not in RC.NATURAL_FLOOR)
            or (h_ - cfg[k]) < 0.05 * (h_ - l_)]
    return sorted(k for k in near if k in top)


def final_verdict(go, covered_all, transfer_ok, rig_verdict=None, edge=()):
    """Section 6 as amended (Amendment 1 (1), (4), (6))."""
    if not go:
        v = "GO NOT FOUND UNDER THIS SEARCH (wide box)" if covered_all else "GO NOT FOUND (screen coverage failed)"
        return v + ("" if transfer_ok else " (bias correction not shown to transfer)")
    if rig_verdict is None:
        raise ValueError("GO without a rig verdict")
    return rig_verdict + " (wide-box rival)" + (f" (rival edge-fitted: {', '.join(edge)})" if edge else "")


# ---- the registered order ----
def _mark(name):
    return WOUT / "markers" / name


def deadline_from(marker, hours, now=None):
    """Amendment 3 (2): a stop counted from a start time written ONCE to a marker and read on every resume."""
    marker.parent.mkdir(parents=True, exist_ok=True)
    if not marker.exists():
        marker.write_text(str(time.time() if now is None else now))
    return float(marker.read_text()) + hours * 3600


def require_complete(specs, runs, phase_label, out_dir=None):
    """Amendment 3 (3): every spec of a phase must have its run .json before any report or decision; otherwise the
    phase is INCOMPLETE, recorded, and the study refuses (non-zero exit), as the frozen floor does."""
    missing = [s["name"] for s in specs if not (runs / s["phase"] / f"{s['name']}.json").exists()]
    if missing:
        d = out_dir or WOUT
        d.mkdir(parents=True, exist_ok=True)
        (d / f"INCOMPLETE-{phase_label}.json").write_text(json.dumps({"phase": phase_label, "missing": missing}, indent=1) + "\n")
        raise SystemExit(f"{phase_label} INCOMPLETE ({len(missing)} of {len(specs)} jobs missing): no decision")
    return True


def run_all():
    WOUT.mkdir(parents=True, exist_ok=True)
    (WOUT / "markers").mkdir(exist_ok=True)
    if not _mark("start").exists():
        hashcheck("round1")
    deadline = deadline_from(_mark("start"), REFIT_STOP_H)
    U, H = design_r1()
    pts = [(f"d{j:03d}", to_cfg(u)) for j, u in enumerate(U)] + [(f"h{j:02d}", to_cfg(u)) for j, u in enumerate(H)]
    (RC.OUT / "t3fit1-design.json").write_text(json.dumps(dict(pts), indent=1) + "\n")
    plants = pick_plants(U)
    (WOUT / "plants.json").write_text(json.dumps({p: {"index": i, "cfg": to_cfg(U[i])} for p, i in plants.items()}, indent=1) + "\n")
    specs = RC.fit_specs("t3fit1", pts, (0,), 500) + RC.fit_specs("t3plant", [(p, to_cfg(U[i])) for p, i in plants.items()], range(5), 1500)
    run_jobs(specs, "cjob", deadline=deadline)
    require_complete(specs, RC.RUNS, "round1+plants")
    p1 = load_points("t3fit1")
    em = emulators(p1)
    tg = full_targets()
    sel, share, src = select30(em, tg)
    dstar = float(np.median([np.sort(np.sqrt(((U - u) ** 2).sum(1)))[1] for u in U]))
    pp = load_points("t3plant")
    n500_sd = {k: float(np.std([b[k] for b in RC.point_stats("fit1")["base"].values()], ddof=1)) for k in FROWS}
    cov, trn = {}, {}
    for p, i in plants.items():
        full = {k: means(pp[p], k) for k in FROWS}
        n500 = {k: means(p1[f"d{i:03d}"], k) for k in FROWS}
        cov[p] = coverage(em, U[i], plant_targets(full, tg), dstar)
        trn[p] = transfer_check(full, n500, n500_sd)
    covered_all = all(c["covered"] for c in cov.values())
    transfer_ok = all(r["ok"] for t in trn.values() for r in t.values())
    r1 = {"emulators": {k: {"r2": v["r2"], "trusted": v["trusted"]} for k, v in em.items()}, "ni_share": share, "pool": src,
          "dstar": dstar, "plants": plants, "coverage": cov, "transfer": trn, "covered_all": covered_all, "transfer_ok": transfer_ok,
          "round2": {f"w{j:02d}": to_cfg(u) for j, u in enumerate(sel)}}
    (RC.OUT / "t3fit1.json").write_text(json.dumps(r1, indent=1, default=float) + "\n")
    s2 = RC.fit_specs("t3fit2", list(r1["round2"].items()), (0, 1, 2), 1500)
    run_jobs(s2, "cjob", deadline=deadline)
    require_complete(s2, RC.RUNS, "round2")
    p2 = load_points("t3fit2")
    ranked = sorted(((max(RC.row_score(k, means(v, k), tg) for k in FROWS), pid) for pid, v in p2.items()))
    best3 = [pid for _, pid in ranked[:3]]
    (RC.OUT / "t3fit2.json").write_text(json.dumps({"targets": tg, "ranked": ranked, "best3": best3}, indent=1, default=float) + "\n")
    cf = {pid: next(iter(p2[pid].values()))["cfg"] for pid in best3}
    s3 = RC.fit_specs("t3confirm", list(cf.items()), CONF_SEEDS, 1500)
    run_jobs(s3, "cjob", deadline=deadline)
    require_complete(s3, RC.RUNS, "confirmation")
    p3 = load_points("t3confirm")
    tab = go_table(p3, tg)
    gos = sorted((v["worst"], p) for p, v in tab.items() if v["go"])
    conf = {"targets": tg, "direct_table": tab, "seeds": list(CONF_SEEDS), "chosen": gos[0][1] if gos else None,
            "rival_cfg": {**RC.rival_cell(), **tab[gos[0][1]]["cfg"]} if gos else None}
    (RC.OUT / "t3confirm.json").write_text(json.dumps(conf, indent=1, default=float) + "\n")
    result = {"refit_hours": (time.time() - float(_mark("start").read_text())) / 3600, "covered_all": covered_all,
              "transfer_ok": transfer_ok, "chosen": conf["chosen"]}
    if not gos:
        result["verdict"] = final_verdict(False, covered_all, transfer_ok)
        (WOUT / "RESULT.json").write_text(json.dumps(result, indent=1) + "\n")
        print("VERDICT:", result["verdict"])
        return
    edge = edge_fitted(tab[gos[0][1]]["cfg"], em)
    result["edge_fitted"] = edge
    result["interior_go_among_run"] = any(v["go"] and not edge_fitted(v["cfg"], em) for v in tab.values())
    if edge and not result["interior_go_among_run"]:
        result["edge_note"] = "no interior GO among the points run"  # Amendment 1 (6); not a claim about the whole box
    cap = deadline_from(_mark("floor_start"), RIGFLOOR_CAP_H)  # Amendment 3 (2): cumulative across resumes
    src_checks = HERE / "out" / "rival-coupling-fadeout" / "checks.json"
    (WOUT / "checks.json").write_text(src_checks.read_text())
    hashcheck("floor")
    sf = F.specs_floorE()
    run_jobs(sf, "fjob", deadline=cap)
    require_complete(sf, F.RUNS, "floor")
    F.report_floorE()
    hashcheck("rig")
    sr = F.specs_rig()
    run_jobs(sr, "fjob", deadline=cap)
    require_complete(sr, F.RUNS, "rig")
    try:
        F.report_rig()
    except SystemExit as e:
        result["rig_refused"] = str(e)
        (WOUT / "RESULT.json").write_text(json.dumps(result, indent=1) + "\n")
        raise
    rv = json.loads((WOUT / "rig.json").read_text())["verdict"]
    result["verdict"] = final_verdict(True, covered_all, transfer_ok, rv, edge)
    (WOUT / "RESULT.json").write_text(json.dumps(result, indent=1) + "\n")
    print("VERDICT:", result["verdict"])


# ---- selftest (no world is built) ----
def selftest():
    import tempfile
    for k, h in FROZEN.items():
        assert hashlib.sha256((HERE / k).read_bytes()).hexdigest() == h, f"frozen hash mismatch: {k}"
    assert RC.PFX == "t3" and RC.TIER == 3
    assert RC.box() == BOX_W and list(RC.box()) == list(RC.BOX_T2), "BOX_W override or key order"
    assert F.OUT == WOUT and F.RUNS == WOUT / "runs"
    assert F.SEP_SEEDS == list(range(97, 118)) and len(F.SEP_SEEDS) == 21 and not set(F.SEP_SEEDS) & set(range(0, 92))
    assert F.FLOOR_SEEDS == list(range(22, 32))
    assert set(CONF_SEEDS) | set(RIG_SEEDS) <= RC.SPENT and not set(CONF_SEEDS) & set(RIG_SEEDS)
    assert F.rival_status is wide_rival_status
    # the frozen specs_rig takes the overridden seeds
    orig, orig_out = F.rival_cfg, F.OUT
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / "checks.json").write_text(json.dumps({"test_items": 20, "m_w": 0.0675}))
        F.rival_cfg, F.OUT = (lambda: {"GC": 0, "AE": 1, "KC_HALF": 300.0}), Path(td)
        try:
            assert sorted({s["seed"] for s in F.specs_rig()}) == list(RIG_SEEDS), "rig seeds not overridden"
            assert sorted({s["seed"] for s in F.specs_floorE()}) == list(FLOOR_SEEDS), "floor seeds changed"
            assert all(s["cfg"].get("KC_HALF") == 300.0 for s in F.specs_rig() if s["name"].startswith("rival")), "rival cfg not passed"
        finally:
            F.rival_cfg, F.OUT = orig, orig_out
    assert F.OUT == WOUT
    # routing: fjob -> fadeout.job -> trial_design; cjob -> rival_coupling_cc.job
    seen = []
    od = F.trial_design
    F.trial_design = lambda spec: seen.append(spec["design"]) or {"design": spec["design"]}
    try:
        assert F.trial({"design": "E2"}) == {"design": "E2"} and seen == ["E2"]
    finally:
        F.trial_design = od
    # wide rival_status
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "t3confirm.json"
        try:
            wide_rival_status(p)
            raise AssertionError("missing file did not raise")
        except FileNotFoundError:
            pass
        p.write_text(json.dumps({"chosen": None}))
        assert wide_rival_status(p) == ("NOT-FITTABLE", None)
        p.write_text(json.dumps({"chosen": "w01", "rival_cfg": {"GC": 0, "AE": 1, "KC_HALF": 900.0}}))
        assert wide_rival_status(p)[0] == "FITTED"
    # verdicts
    assert final_verdict(False, True, True) == "GO NOT FOUND UNDER THIS SEARCH (wide box)"
    assert final_verdict(False, False, True) == "GO NOT FOUND (screen coverage failed)"
    assert final_verdict(False, True, False) == "GO NOT FOUND UNDER THIS SEARCH (wide box) (bias correction not shown to transfer)"
    for rv in F.VERDICTS:
        assert final_verdict(True, True, True, rv) == rv + " (wide-box rival)"
    assert final_verdict(True, True, True, F.VERDICTS[1], ["KC_HALF"]).endswith("(rival edge-fitted: KC_HALF)")
    # plant rule on the registered design, and coverage on synthetic data
    U, _ = design_r1()
    pl = pick_plants(U)
    assert len(set(pl.values())) == 3 and pick_plants(U) == pl, "plant rule not deterministic or not distinct"
    em = {k: {"beta": np.zeros(RC.features(np.zeros((1, 7))).shape[1]), "r2": 1.0, "err": 1e-6, "trusted": True} for k in FROWS}
    for k in FROWS:
        em[k]["beta"][0] = 1.0 - BIAS[k][0]  # predicts 1.0 everywhere after the bias shift
    tg_hit = {k: {"centre": 1.0, "tol": 0.1, "sd": 0.1} for k in FROWS}
    tg_miss = {k: {"centre": 5.0, "tol": 0.1, "sd": 0.1} for k in FROWS}
    assert coverage(em, U[pl["P_int"]], tg_hit, dstar=2.0)["covered"] is True
    assert coverage(em, U[pl["P_int"]], tg_miss, dstar=2.0)["covered"] is False
    # Amendment 3 (2): the cap is cumulative across resumes; (3) an incomplete phase refuses
    with tempfile.TemporaryDirectory() as td:
        m = Path(td) / "markers" / "floor_start"
        d1 = deadline_from(m, RIGFLOOR_CAP_H, now=1000.0)
        d2 = deadline_from(m, RIGFLOOR_CAP_H, now=99999.0)  # a later resume must not restart the clock
        assert d1 == d2 == 1000.0 + RIGFLOOR_CAP_H * 3600
        runs = Path(td) / "runs"
        sp = [{"phase": "t3confirm", "name": f"w01-fitrun-s{s_}"} for s_ in CONF_SEEDS]
        (runs / "t3confirm").mkdir(parents=True)
        for s_ in CONF_SEEDS[:4]:
            (runs / "t3confirm" / f"w01-fitrun-s{s_}.json").write_text("{}")
        try:
            require_complete(sp, runs, "confirmation", out_dir=Path(td))
            raise AssertionError("incomplete phase did not refuse")
        except SystemExit as e:
            assert "INCOMPLETE" in str(e) and (Path(td) / "INCOMPLETE-confirmation.json").exists()
        (runs / "t3confirm" / "w01-fitrun-s96.json").write_text("{}")
        assert require_complete(sp, runs, "confirmation", out_dir=Path(td)) is True
    # Amendment 3 (1): the denominator includes the target SD
    em1 = {k: {"beta": np.zeros(RC.features(np.zeros((1, 7))).shape[1]), "r2": 1.0, "err": 0.0, "trusted": True} for k in FROWS}
    for k in FROWS:
        em1[k]["beta"][0] = 1.0 - BIAS[k][0]
    t_sd = {k: {"centre": 1.0 + 0.2 + 2 * 0.0 + 0.0, "tol": 0.0, "sd": 0.1} for k in FROWS}
    imp = implausibility(em1, np.full((1, 7), 0.5), t_sd, band_rows=())[0]
    want = max(0.2 / np.sqrt(0.1 ** 2 + BIAS[k][1] ** 2) for k in FROWS)
    assert abs(imp - want) < 1e-9, (imp, want)
    print("selftest PASS: frozen hashes, BOX_W/t3 routing, seeds (confirm 92-96, rig 97-117, floor 22-31), fjob/cjob routing, "
          "wide rival_status, every wide-box verdict, plant rule, coverage rule, screen denominator, cumulative cap, "
          "incomplete-phase refusal; plants", pl)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "cjob":
        RC.job(json.loads(sys.argv[2]))
    elif cmd == "fjob":
        F.job(json.loads(sys.argv[2]))
    elif cmd == "selftest":
        selftest()
    elif cmd == "run":
        run_all()
    else:
        raise SystemExit(f"unknown command {cmd}")
