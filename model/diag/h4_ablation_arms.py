"""
Heavy batch 1, group H4 "ablation arms" (out/audit/advice-impact-ranking-2026-11-16.md, list (b)): fix-queue rows 3, 4,
5 and 6 as world.py, consolidate.py and mechanism_map.yaml patches, built and checked on a CLONE for the main session to
apply after flight 2 (order H3, H1, H2, H4). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS. This
docstring is the pre-registration; it was committed alone, before any run. Pinned files (world.py, patterns.py, the
simulator-statistic files, flight2_*) are not edited: the patches are exported to diag/. The edits below were drafted
and parse-checked on a scratch copy (py_compile and mechanism_map.py's static read-site parse, to fill the map's
read_in lists); no simulator ran before this commit.

WHY. The release reports ablation shifts (an unpublished release file: "V1 reports ablation shifts";
its per-mechanism fingerprint is "moved at abs(z) >= 3 by its arms and by no other", from discrimination_v2.py's
out/discrimination-v2/result.json, which reads consolidate.ABLATIONS plus discrimination_v2.SWITCHES). Those
fingerprints rest on arms that do not do what they say (out/audit/ablation-specs-2026-11-11.md s2-s3;
out/audit/ablation-scope-verify.json):
  Row 3  no_forgetting (KC_HALF 1e6) does not stop forgetting: spacing caps half-lives at HALF_MAX 2000 and shrinks them
         by SP_FAIL on failure (median taught half-life about 1,230 d, minimum 11, at N 200 and 50 days).
  Row 4  no_misconceptions (MIS_PREV 0) leaves about half the errors: fires() fires at priority 0 with chance
         sigmoid(-MIS_K frac cue), and peer passing and discussion create fragments from 0 (455 errors against 893).
  Row 5  no_task_class (G_TASK 0) is the base (G_TASK is already 0): the arm tests nothing.
  Row 6  over-broad arms: no_goals (GOAL_SCALE 0 also cuts help-seeking, gaming onset, quitting's Q_MAP and the
         board), no_belonging (zeroes IDC, effort-state's channel), no_teacher_refute (REFUTE also drives discussion
         learning), no_coupling (C_COUPLING .05 also rescales lesson encoding through w.M), no_attribution (Q_RUN is
         error-run quitting, not attribution).

THE EDITS (each default-equal: bit-identical with every new constant at its default).
  world.py, H4 proper (EDITS_WORLD; patch diag/h4_ablation_arms.patch, applies to HEAD and on the H3 -> H1 -> H2 stack):
    FORGET = 1        decay_to returns at once (decay_cal advanced) when 0: no recall, familiarity, G9 (H1) or R30
                      labile decay on any component; half-lives are still computed by spacing and lessons, and unread.
                      FORGET 0 with SUMMER_USE or TWO_STORE raises NotImplementedError (summer use carries learning;
                      the two-store memory forgets through day_end, not decay_to). Owner memory-forgetting. Draw-free.
    MIS_FIRES = 1     0: fires() answers no trap item (no fragment reads out), and mis_set lets a fragment weaken but never
                      form or grow (peer passing, discussion and hybrid growth create nothing). Owner misconceptions.
                      Draw-free (readout_u is drawn at build; fires draws nothing).
    PSI_SD = 1.0      the spread of task-class knowledge psi at build: psi = PSI_SD x N(0, 1) (the draw is made either
                      way: draw-aligned). Owner task-class-rich-tasks. Replaces G_TASK as row 5's arm (psi is fixed at
                      entry since S1, so G_TASK sets nothing).
    REFUTE_TEACH = -1.0  the weekly teacher refutation's rate; < 0 = REFUTE (bit-identical). REFUTE itself keeps
                      discussion learning's rate (ablation-specs s3: "split REFUTE into a teaching and a discussion
                      constant (both .2)"; written as H1's "< 0 = shared" convention so an override of REFUTE still
                      moves both). Owner misconceptions (path teacher refutation).
    CLIMATE_ID = 1    0: the class-climate pull on goals no longer depends on identity (the pull takes its value at
                      identity 0, GOAL_CLIMATE x .5, for everyone); 1: HEAD's 2 sigmoid(2 ident) - .5. Owner
                      belonging-identity (path belonging->goals).
  world.py, GOAL_SCALE_GB (EDITS_GB_HEAD; patch diag/h4_goals_gb_head.patch, ONLY for a tree without H1): the narrow
    no-goals world switch is H1's (fix-queue row 50, diag/h1_row50_splits.patch: GOAL_SCALE_GB = -1.0, < 0 =
    GOAL_SCALE, read through _part() at effort, careless, harvest, skip and optional practice). This file reproduces
    those hunks on HEAD so the clone can test the arm; on the stack H1 provides them and this patch is skipped.
  consolidate.py ABLATIONS, mechanism_map.yaml and code_anchors.yaml (EDITS_REG; patch diag/h4_registry.patch; the
  anchors of goals-behaviour's span in attempt() become prefixes that match before and after GOAL_SCALE_GB, which
  rewrites the careless and harvest statements the span was anchored on, on HEAD and on the stack alike):
    no_forgetting      FORGET=0                                     (was KC_HALF=1e6)
    no_misconceptions  MIS_PREV=0.0,MIS_FIRES=0                     (was MIS_PREV=0.0)
    no_task_class      PSI_SD=0.0                                   (was G_TASK=0.0, the base)
    no_goals           GOAL_SCALE_GB=0.0                            (was GOAL_SCALE=0.0)
    no_help_seeking    HELP_PROP=0.0                                (new: help-seeking-gaming's own arm)
    no_gaming          GAME_BASE=-50.0                              (new: help-seeking-gaming's own arm)
    no_attribution     AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, Q_AB = 0   (was the same plus Q_RUN)
    no_error_run_quit  Q_RUN=0.0                                    (new: Q_RUN's own persistence arm)
    no_belonging       BEL_SKIP=0.0,PROT_K=0.0,TS_AE=0.0,CLIMATE_ID=0   belonging's consequences
                       (was IDC, BEL_SKIP, PROT_K, BS_TEACH, BS_PEER, BS_REC = 0)
    belonging_frozen   RHO_APP=0.0,RHO_ID=0.0                       (new: appraisal and identity held at entry)
    no_identity_effort IDC=0.0                                      (new: effort-state's identity channel)
    no_teacher_refute  REFUTE_TEACH=0.0,SC_REF=0.0                  (was REFUTE=0.0,SC_REF=0.0)
    no_coupling        removed (consolidate cannot install a switch; the release table already uses
                       discrimination_v2.SWITCHES' clean no_growth_coupling, and no_anchor_encoding is credited to
                       lesson-attachment as a partial arm since 12 Nov)
  and the map: owners, paths and read_in of the six new constants (GOAL_SCALE_GB's effort read declared a channel, as
  GOAL_SCALE's), `_part` classified as a helper, and the ablation entries rewritten (incomplete/extra_touches notes
  removed where the arm now does what it says; what remains incomplete is kept: no_goals' explain gate and agentic
  engagement are goal links GOAL_SCALE never scaled, a decision for the main session).
  The old arms are kept only here, as specs OLD_ARMS, for the side-by-side readings.

CLONE. lab/clone_lab.py at HEAD (Lab.freeze, DEFAULT_FILES plus the map's inputs: mechanism_map.py and .yaml,
mechanisms.yaml, code_anchors.py and .yaml, subsystems.py, constants_registry.py, constants.yaml, adolescence.py, discrimination_v2.py,
rival_coupling_cc.py, rival_attribution_rc.py, targets.yaml); scratch shared/paths scratch_root()/h4-ablation-arms; EDITS_WORLD, EDITS_GB_HEAD
and EDITS_REG applied on edit/, every new constant at its default. One worker, nice 10 (driver launched with
`nice -n 10`, clone_lab's own nice 10 per job), one BLAS thread. Spent seeds only (0-11). Every per-seed record kept
(clone_lab KEEP) in diag/out/h4-ablation-arms/records/.

SPECS. NEW_ARMS: the 12 arms above (no_coupling has no spec: removed). OLD_ARMS: HEAD's consolidate entries for the six
arms that change, named old_<arm> (old_no_forgetting KC_HALF=1e6, old_no_misconceptions MIS_PREV=0, old_no_goals
GOAL_SCALE=0, old_no_attribution the seven, old_no_belonging the six, old_no_teacher_refute REFUTE=0,SC_REF=0), plus
old_no_task_class (G_TASK=0.0) for the IS THE BASE check. UNCHANGED_ARMS: the other 11 consolidate arms (space_v7f,
space_off, no_discrimination, no_span, no_familiarity, no_known, no_elimination, no_peers, no_parents, no_state,
no_rapid) and the two discrimination_v2 switches (no_growth_coupling GC 0, no_anchor_encoding AE 0, through
rival_coupling_cc.install exactly as discrimination_v2.job). Every spec enters by OVERRIDE before world is imported.

READOUTS.
  SNAP  custom (snap_readout): mechanism_map.py's --verify instrument, N 200, build then 50 school days, default
        config: every world array hashed after build and after the days, the main stream's state; digest of all.
  SIG   custom (sig_readout): N 400, build, 60 school days, default config. Signatures (stats; all read on branches of
        the day-60 world, each pair of branches with the same rng state, so a difference is the link alone):
          forget_drop       mean change of theta/limit over practised components across a 60-day gap with no practice
                            (decay_to on a branch); forget_test: maths test_score (form 9301) at +61 days minus +1 day.
          mis_rate          share of the 60 days' attempts logged miserr.
          psi_pt            patterns.p5_p6_rich's person x task variance share (P5_rich_pt, a diagnostic key).
          goal_effort_link  mean |effort(maths) - effort with goal_trait and goal_state zeroed|.
          quit_goal_link    mean |quit_chance(maths) - the same with goals zeroed| (Q_MAP's path, which the narrow
                            no_goals keeps).
          hint_rate, gaming_rate, protest_rate   shares of attempts with a hint (help code > 0, not gaming), with behav 1
                            (gaming) and behav 4 (protest).
          helpless_abs      mean |helpless| over taught domains at day 60.
          quit_ab_link      mean quit_chance with last_attr = 1 minus last_attr = 0 (maths).
          quit_run_link     mean quit_chance with err_run 3 minus err_run 0 (maths).
          app_move, ident_move   mean |app_state(day 60) - app_state(day 0)| and the same for ident.
          ident_effort_link mean |effort(maths) - effort with ident zeroed|.
          teach_sc_rise, teach_prim_drop   one weekly_teaching call on a branch: summed cue rise and fragment drop per
                            learner.
          disc_refute       _discussion_learning on a branch: every learner moves from wrong to right on one trap item of
                            maths component 1 with its fragment set to .5; the mean fragment drop (REFUTE's discussion
                            path, which the narrow no_teacher_refute keeps).
        Digest: all signature values.
  FP    custom (fp_readout): THE RELEASE'S FINGERPRINT JOB, discrimination_v2.job's procedure on the clone: OVERRIDE
        discrimination_v2.BASE_OV ("patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1") plus the
        arm's, full size (N 1500), patterns.main, every statistic; switch arms through rival_coupling_cc.install and
        discrimination_v2._switch_check first. Digest: the stats.
  TGT   the 33 C2 targets (Readout.targets, N 1500); KA the known-answer battery (Readout.ka, N 400). Null check only.
  PRE   lab/callers.py's caller search for every NEW arm with the arm's constants alone (callers.spec_constants of its
        spec; Lab.side_effects_preflight would add every function the whole edit tree changes): the statistics,
        targets, evaluator readouts and known-answer designs whose code reads a constant the arm sets (static; a list,
        not a gate). Lab.side_effects_preflight() of the whole edit tree is saved once beside it.

FLOOR 1, NULL (nothing below is read unless it passes; else "FLOOR FAIL: NOT READ"): every new constant at default,
edit/ equals head/ by digest on SNAP (seeds 0, 1), SIG (seed 0), FP (seed 0), TGT (seed 0) and KA (seed 0). Also
old_no_task_class on SNAP seed 0 equals base: "IS THE BASE" (row 5's defect, reproduced or not).

FLOOR 2, SCOPE, per NEW arm ("SCOPE PASS" or "SCOPE FAIL: <why>"; a failing arm's other readings are reported and not
read as the arm's):
  S1 mechanism_map.py --check on edit/ adds no failure line absent on head/, and no failure line names the arm (head/'s
     five ablation failures, no_coupling, no_forgetting, no_goals, no_belonging and no_teacher_refute, are expected to
     go; the map's pre-existing staleness against HEAD's world.py, e.g. GAP_*, SPARSE_*, stays and is reported).
  S2 mechanism_map.py --verify on edit/ (N 200, 50 days): constants_changed equals the arm's own set exactly;
     functions_replaced empty; differ_after_build within {prim, prim_peak} for no_misconceptions (MIS_PREV), {psi} for
     no_task_class, empty otherwise; main stream aligned after build.
  S3 every constant the arm sets is owned (mechanism_map.yaml) by a mechanism the arm names, or declared shared with
     it (the map's own rule; S1 checks it, this restates it per arm in the report).
  PRE is listed beside, per arm.

FLOOR 3, EXPRESSIBILITY, per NEW arm: SIG on seeds 0-5, paired against edit/ base on the same seed, called at 3 paired
SE (clone_lab.paired_sign(k=3)). The arm's own signature and the predicted move (written before any run):
  no_forgetting       forget_drop and forget_test: base < 0 (sign -); arm exactly 0 on every seed (the readout flat).
  no_misconceptions   mis_rate: base > 0; arm exactly 0 on every seed.
  no_task_class       psi_pt: arm minus base < 0 at 3 SE (psi is person x class and every p5 task is its own class).
  no_goals            goal_effort_link: arm exactly 0; base > 0.
  no_help_seeking     hint_rate: arm minus base < 0 at 3 SE (hints from parents remain).
  no_gaming           gaming_rate: arm exactly 0 on every seed; base > 0.
  no_attribution      quit_ab_link: arm exactly 0; base > 0. And helpless_abs: arm exactly 0; base > 0.
  no_error_run_quit   quit_run_link: arm exactly 0; base > 0.
  no_belonging        protest_rate: arm minus base < 0 at 3 SE (PROT_BASE leaves a belonging-free rate).
  belonging_frozen    app_move and ident_move: arm exactly 0; base > 0.
  no_identity_effort  ident_effort_link: arm exactly 0; base > 0.
  no_teacher_refute   teach_sc_rise: arm exactly 0; base > 0. teach_prim_drop: arm minus base < 0 at 3 SE.
  Verdict per arm: "EXPRESSIBLE (<signature>: base m, arm m, change, SE)" if every registered prediction holds; else
  "NOT YET EXPRESSIBLE (<which failed>)" (OPEN; next action: fix the switch, a fix-queue row).
  NARROWNESS (behavioural scope; reported per arm, a failure is "OVER-REACH: <link>" and an open row): the narrowed arms
  leave the links other mechanisms own unzeroed (> 0 on every seed): no_goals keeps quit_goal_link; no_attribution keeps
  quit_run_link; no_belonging and belonging_frozen keep ident_effort_link; no_teacher_refute keeps disc_refute (and it
  equals base on every seed to 1e-12, since discussion reads REFUTE alone). The old arms' readings on the same links are
  printed beside, as the defect each row named: old_no_goals zeroes quit_goal_link, old_no_attribution zeroes
  quit_run_link, old_no_belonging zeroes ident_effort_link, old_no_teacher_refute zeroes disc_refute; old_no_forgetting
  leaves forget_drop nonzero ("DEFECT REPRODUCED: <share of base> of forgetting remains"); old_no_misconceptions leaves
  mis_rate nonzero (share of base). Each old reading is reported as reproduced or not; it decides nothing.

FINGERPRINT TABLE (the release's, re-run on the clone; development evidence, spent seeds). FP on edit/: base seeds 0-9;
every NEW, OLD (six) and UNCHANGED arm on seeds 0-4. Run order: the null jobs, base, the NEW arms, the OLD arms, then
UNCHANGED (one worker; resumable; this order so a stop leaves the side-by-side half complete). Statistic exactly as
discrimination_v2.report: per key k, z(a, k) = mean over seeds 0-4 of (arm - base) / SD_b(k), SD_b the base's SD over
seeds 0-9 (ddof 1); moved: |z| >= 3; a key is computable when finite on every run used; the per-key detection floor is
discrimination_v2.floor (imported, unchanged), and a held-out key failing it reads "below detection floor". Two arm sets:
OLD SET = HEAD's arms (OLD six + old_no_task_class's z, identically 0 by IS THE BASE + UNCHANGED + switches) and NEW
SET = the patched arms (NEW twelve + UNCHANGED + switches). Per arm in each set: the held-out keys it moves (signed z),
and its FINGERPRINT, the held-out keys it moves that no other arm of its set moves. Printed: z, counts, key names and
floor rates only; never a model value of a held-out key (SCOPE.md's held-out discipline). Verdict per NEW arm:
"FINGERPRINT: <keys>" (settled for the release table: the arm is scope- and expressibility-checked), or "NO HELD-OUT
FINGERPRINT" (OPEN: NEEDS A TARGET; the arm's SIG signature goes to the data-expert as a candidate target, fix-queue
row). If any UNCHANGED arm has not finished, every fingerprint is "PROVISIONAL (arms not run: ...)" with next action
`nice -n 10 python3 diag/h4_ablation_arms.py fingerprint` (resumable). The certainty board's mechanism rows cite the old
z (certainty/board.yaml); regenerating them after the patch lands is a fix-queue row, not done here.

PATCH. diag/h4_ablation_arms.patch (EDITS_WORLD), diag/h4_goals_gb_head.patch (EDITS_GB_HEAD), diag/h4_registry.patch
(EDITS_REG); each checked to apply to HEAD alone (git apply, no fuzz). Stack: HEAD + h3_plumbing.patch, H1's patches as
named in diag/README.md's H1 APPLY note when one exists (else the ranking's: g9_f1_timescale, known_answers_fix,
g9_f1_design_fix, and the h1_row*.patch files present in diag/), H2's three, then h4_ablation_arms.patch and
h4_registry.patch (h4_goals_gb_head.patch skipped: H1 provides it). Every patched .py compiles, world imports from the
stacked tree with FORGET, MIS_FIRES, PSI_SD, REFUTE_TEACH, CLIMATE_ID and GOAL_SCALE_GB present, and consolidate's
ABLATIONS parses. "PATCH READY FOR MAIN SESSION" if floors 1 and 2 pass and the patches apply (alone and stacked); else
"PATCH NOT READY: <reason>". The patch files and their hashes are recorded in out/h4-ablation-arms/patch.json.

VERDICTS (PLAYBOOK 12.0): each string above either settles with its evidence (SCOPE PASS with EXPRESSIBLE and a
FINGERPRINT; PATCH READY) or names its next action and its fix-queue row (SCOPE FAIL, NOT YET EXPRESSIBLE,
OVER-REACH, NO HELD-OUT FINGERPRINT, PROVISIONAL, PATCH NOT READY). No verdict string is an endpoint without one.

AMENDMENT 1 (17 Nov 2026, written after the registered SIG result was read, before any run it governs; the registered
verdicts stand in sig.json and are reported first). Floors 1 and 2 passed. Three registered SIG checks failed, each traced
to the signature, not the arm, by reading the code:
  - no_misconceptions: mis_rate fell to .22 of base, not 0. world.attempt logs miserr for two things: the fragment's
    readout (fires) and, under USE_ELIM, a wrong MC answer on a trap item that lands on the lure (option elimination,
    another mechanism's). The arm removes the first; the second is not misconceptions'.
  - no_belonging: protest_rate is about .0004 per attempt at base, and PROT_BASE's floor (logit -8) is about .0003, so
    the arm's move (-4.7e-5, SE 1.8e-5) is below 3 SE on six seeds: the signature cannot see the arm.
  - no_teacher_refute narrowness: disc_refute is .5 x REFUTE x frac per learner; frac (theta / limit) at day 60 differs
    once teacher refutation is off, so "equal to base to 1e-12" could not hold. The rate itself is the narrowness test.
AMENDED READOUT A1 (custom amend1_readout, N 400, 60 days, seeds 0-5, paired against its own base spec):
  A1a mis_rate with USE_ELIM 0 in both base and arm (specs base_noelim, no_misconceptions_noelim,
      old_no_misconceptions_noelim): no_misconceptions_noelim exactly 0 on every seed, base_noelim > 0.
  A1b ts_ae_link: mean |tsup after weekly_belonging(b) - tsup after weekly_belonging(b with ae 0)|, two branches with the
      same rng (TS_AE's link, one of belonging's consequences): no_belonging exactly 0, base > 0. Also reported:
      climate_id_link, mean |goal_state after weekly_beliefs(b) - after weekly_beliefs(b with ident 0)| (CLIMATE_ID's
      link): no_belonging exactly 0, base > 0. (weekly_beliefs takes z; it is called as school_day calls it.)
  A1c disc_rate: on the disc_refute branch, mean over learners of the fragment drop / (.5 frac): REFUTE's discussion
      rate. no_teacher_refute equals base (.2) within 1e-9 on every seed; old_no_teacher_refute 0.
  Verdicts, beside the registered ones: "A1: EXPRESSIBLE (...)" / "A1: NOT YET EXPRESSIBLE (...)" and "A1: NARROW" /
  "A1: OVER-REACH". If A1 cannot be computed as written (e.g. weekly_beliefs' call), the verdict is "A1: SIGNATURE
  UNRESOLVED" with a fix-queue row.

HARNESS FIXES AFTER AMENDMENT 2 (no rule changed; nothing read): lab2 keeps its records in out/h4-ablation-arms/
records-lab2 (the shared kept layout has no clone name, so its base records collided with lab1's and the first amend2
run stopped at the keep step, before any comparison); the stack check takes H1's order from its APPLY note (H1_APPLY).

AMENDMENT 2 (17 Nov 2026, after the fingerprint queue ran, before any run it governs). All five no_misconceptions FP
jobs failed in patterns.hc1_hypercorrection: with no fragment there is no trap error on its instrument, so
np.quantile(confs) of an empty array raises (IndexError), the same kind of harness defect as fix-queue row 1. Checked
once on a throwaway copy of the clone with the guard below: patterns.main then completes (only completion was looked
at). The change:
  PAT_HC1 (patterns.py, patch diag/h4_patterns_hc1.patch): hc1_hypercorrection returns HC1_high and HC1_low as NaN (not
  computable) when no trap error was made, instead of raising. Unreachable whenever an error exists, so bit-identical
  on every world that has one.
  LAB2: a second clone (scratch .../lab2, records kept in the same KEEP), HEAD plus EDITS_WORLD, EDITS_GB_HEAD, EDITS_REG
  and PAT_HC1, the same specs. Null A2: FP base seeds 0 and 1 on lab2's edit tree have the same digest as lab1's edit base
  records (the guard inert where errors exist); else "A2 NULL FAIL: no_misconceptions NOT READ". Then FP no_misconceptions
  seeds 0-4 on lab2, read against lab1's base seeds 0-9 (identical by A2's null).
  Computability: a key finite at base but not under one arm (HC1 under no_misconceptions) is reported as "not
  computable under <arm>" for that pair, and kept for every other arm, instead of being dropped for all (the registered
  rule would remove a held-out key from the new set because the arm removes what the key counts).

    nice -n 10 python3 diag/h4_ablation_arms.py setup | null | scope | sig | amend1 | fingerprint | amend2 | patch | report

AMENDMENT 3, THE PORT RE-RUN OF THE FINGERPRINT TABLE AND ITS NULL FLOOR (19 Nov 2026, branch post-flight2-fixes;
written and committed before any run it governs). Everything above is the record of H4 on its clone, and its outputs
in diag/out/h4-ablation-arms/ (null, scope, sig, amend1, amend2, fingerprint, patch, report and every kept record) are
left as they are. On the branch H4's world edits were not ported: main's switches replace them (NO_DECAY, ABL_MIS,
ABL_TASK_CLASS, ABL_BELONGING, ABL_PEERS, ABL_GOALS, REFUTE_TEACH/REFUTE_DISC, GOAL_SCALE_GB), and H4's five extra arms
are clean_switches.SWITCHES entries with H4's own settings (no_help_seeking HELP_PROP 0, no_gaming GAME_BASE -50,
no_error_run_quit Q_RUN 0, belonging_frozen RHO_APP 0 + RHO_ID 0, no_identity_effort IDC 0). So `setup` refuses and the
table has not been read for the five arms on the code that will ship. This amendment re-reads it there.
  CLONE (port-setup). clone_lab.Lab.freeze_applied: head/ = main at the merge base, edit/ = the branch at
    HEAD, no edits; files DEFAULT_FILES + EXTRA_FILES. Scratch h4-ablation-arms/port; records kept in a new versioned
    directory, diag/out/h4-ablation-arms-port/records/; outputs in diag/out/h4-ablation-arms-port/.
  ARMS. The release's arm set as it stands on the branch, discrimination_v2.arms() (consolidate.ABLATIONS without base
    and no_coupling, each replaced by its clean_switches arm where one exists; the two coupling switches
    ABL_GROWTH_COUP and ABL_ANCHOR; every other clean_switches arm): 28 arms, each a constant OVERRIDE on top of
    BASE_OV. fp_readout asserts on the port that every constant of the arm's OVERRIDE took
    (discrimination_v2._override_check, as discrimination_v2.job does).
  NULL FLOOR (port-null; nothing below is read unless it passes, else "FLOOR FAIL: NOT READ"): at every switch off,
    edit/ equals head/ by digest on FP (seeds 0 and 1) and SNAP (seeds 0 and 1). TGT and KA at every flag off are the
    N0 floor (out/fixstage/floor-recut-n0*.json), not repeated. The five arms' no-op at default and their scope are
    test_clean_switches.py (5/5 at an earlier commit) and clean_switches.py --check, run beside and recorded.
  FINGERPRINT TABLE (port-fingerprint; resumable): FP on edit/, base seeds 0-9, every arm seeds 0-4; run order base,
    the five arms, then the rest in discrimination_v2.arms() order. Statistic, threshold (|z| >= 3), computability
    (Amendment 2's rule), detection floor (discrimination_v2.floor) and fingerprint definition (held-out keys the arm
    moves that no other arm of the set moves) exactly as fp_report's NEW set, over the one port set. Verdict per arm
    "FINGERPRINT: <keys>" or "NO HELD-OUT FINGERPRINT (OPEN: NEEDS A TARGET)", "; PROVISIONAL (arms not run: ...)"
    while any arm is missing. Beside each arm (deciding nothing): its moved keys and fingerprint in the v1 table's NEW
    set (diag/out/h4-ablation-arms/fingerprint.json), and whether each fingerprint key held. Printed: z, counts, key
    names and floor rates only, never a model value of a held-out key. Workers: H4_WORKERS (default 1).

    nice -n 10 python3 diag/h4_ablation_arms.py port-setup | port-null | port-fingerprint | port-fingerprint-report

AMENDMENT 3a (19 Nov 2026, written AFTER the registered port null read "FLOOR FAIL: NOT READ", before any fingerprint
job; the registered verdict stays in null.json as `verdict_registered`). FP seeds 0 and 1 were identical; SNAP seeds 0
and 1 were not. Read from the kept SNAP records (hashes only): on both seeds every world array present on both trees
is identical after build and after 50 days, the log is identical and the main stream is aligned; the one difference is
a field only edit/ has, `r231_choice`, row 231's learned-choice array (world.py: created as zeros at build, read only
under R231, which is 0 at the base). That is the same exclusion the port's own world-hash tests needed
(out/fixstage/report.json: "61/61 with the zero array w.r231_choice excluded"). SNAP hashes every World field, so a new
field fails it whatever its value. Amended SNAP rule: identical, or every shared field identical, the log identical, the
stream aligned, and the only field edit/ adds is `r231_choice` with the hash of np.zeros((200, K)) (all zero) at build
and after the days. The verdict string is "FLOOR PASS (AMENDED 3a: r231_choice, all zero, the only added field)" when
only the amended rule passes; FP is unchanged and must still be identical.

AMENDMENT 3b, PLACEMENT (19 Nov 2026, after Amendment 3a's null passed and 4 FP base runs had finished locally; nothing
of the table read). The local cores are shared with other sessions: an FP run measured 285 s alone (v1's kept records,
this container) and 755-1148 s now, so the 146 left would take about 20 hours. They are simulator-only (no corpus), so
they move to DigitalOcean CPU droplets through rent.py (study whole-model-fixes, sub-budget $10; placement table
diag/out/h4-ablation-arms-port/placement.md). The job list out/consolidate/whole-model-fixes-h4fp-jobs.txt runs all
150 FP jobs there (base 0-9 and every arm 0-4, so the table comes from one route): each line is discrimination_v2.job's
procedure as a command, `OVERRIDE=<BASE_OV>,<arm's constants> TAG=h4p-<arm> python3 patterns.py --seed N` (N 1500,
the default), at main after the merge (world.py and patterns.py byte-equal to the clone's edit/). Each
machine first reproduces the reference run (rent.py's self-check, relative 1e-9) and records its CPU. The outputs
(the per-seed patterns JSONs) are copied to diag/out/h4-ablation-arms-port/rented/ and read by port-rented-report:
the same statistic, floor, computability and fingerprint rule as port_fp_report, over the same 28 arms. Beside it,
deciding nothing: the rented base seeds against the local lab's finished base seeds (per statistic, the largest
relative difference; "CROSS-HOST AGREES" at 1e-9 or "CROSS-HOST DIFFERS (<n> stats)"). The local runs are stopped.
"""
from __future__ import annotations

import ast
import contextlib
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, paired_sign, WMREL, DEFAULT_FILES  # noqa: E402
import clone_lab as CL  # noqa: E402  (applied_on_head, main_base: the pre-applied route)
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "h4-ablation-arms"
OUT = HERE / "out" / "h4-ablation-arms"
KEEP = OUT / "records"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
K = 3.0
SIG_SEEDS = [0, 1, 2, 3, 4, 5]
FP_BASE_SEEDS = list(range(10))
FP_ARM_SEEDS = list(range(5))
BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"  # discrimination_v2.BASE_OV
EXTRA_FILES = [f"{WMREL}/{f}" for f in (
    "mechanism_map.py", "mechanism_map.yaml", "mechanisms.yaml", "code_anchors.py", "code_anchors.yaml", "subsystems.py",
    "discrimination_v2.py", "rival_coupling_cc.py", "rival_attribution_rc.py", "constants_registry.py",
    "constants.yaml", "adolescence.py", *sorted(t.name for t in WM.glob("targets*.yaml")))]  # every registry part

# ------------------------------------------------------------------------------------------------ world.py (H4 proper)
EDITS_WORLD = [
    ("world.py",
     "\n\n# Overrides for ablation and sensitivity runs (consolidate.py): OVERRIDE=\"NAME=value,NAME=value\" replaces\n",
     "\n\n# Ablation arms (fix-queue rows 3-6, heavy batch H4, diag/h4_ablation_arms.py; out/audit/ablation-specs-2026-11-11.md\n"
     "# s2-s3). Each is bit-identical at its default; consolidate.ABLATIONS sets them.\n"
     "# FORGET 0: no forgetting at all (decay_to returns at once: recall, familiarity and every memory rival's decay);\n"
     "# half-lives are still computed by spacing and lessons, and unread. KC_HALF 1e6 was not this: spacing caps a\n"
     "# half-life at HALF_MAX and shrinks it on failure (row 3).\n"
     "FORGET = 1\n"
     "# MIS_FIRES 0: no fragment answers a trap item (fires), and none forms or grows (mis_set lets a priority fall only).\n"
     "# MIS_PREV 0 alone left fires() firing at priority 0 (row 4).\n"
     "MIS_FIRES = 1\n"
     "# PSI_SD: the spread of task-class knowledge psi at build (row 5: psi is fixed at entry since S1, so G_TASK sets\n"
     "# nothing; PSI_SD 0 is the task-class arm). The draw is made either way.\n"
     "PSI_SD = 1.0\n"
     "# REFUTE_TEACH: the weekly teacher refutation's rate; < 0 = REFUTE, which keeps discussion learning's rate (row 6).\n"
     "REFUTE_TEACH = -1.0\n"
     "# CLIMATE_ID 0: the class-climate pull on goals takes its identity-0 value for every learner (row 6: belonging's\n"
     "# consequences arm); 1: the pull rises with identity, 2 sigmoid(2 ident) - .5.\n"
     "CLIMATE_ID = 1\n"
     "\n\n# Overrides for ablation and sensitivity runs (consolidate.py): OVERRIDE=\"NAME=value,NAME=value\" replaces\n"),
    ("world.py",
     "    \"\"\"Forgetting of each component's learned gain while unused, from the last call up to calendar day cal.\"\"\"\n"
     "    if cal <= w.decay_cal:\n"
     "        return\n",
     "    \"\"\"Forgetting of each component's learned gain while unused, from the last call up to calendar day cal.\"\"\"\n"
     "    if cal <= w.decay_cal:\n"
     "        return\n"
     "    if not FORGET:  # the no_forgetting arm (row 3): nothing decays\n"
     "        if SUMMER_USE or TWO_STORE:\n"
     "            raise NotImplementedError(\"FORGET 0 is built for the one-store decay without SUMMER_USE\")\n"
     "        w.decay_cal = max(w.decay_cal, cal)  # = cal here; not the span anchor's statement (code_anchors.yaml)\n"
     "        return\n"),
    ("world.py",
     "    threshold per learner, fragment and framing (v6c2).\"\"\"\n"
     "    ctx = w.item_ctx[item]\n",
     "    threshold per learner, fragment and framing (v6c2).\"\"\"\n"
     "    if not MIS_FIRES:  # the no_misconceptions arm (row 4): no fragment reads out\n"
     "        return np.zeros(np.broadcast(np.asarray(i), np.asarray(k), np.asarray(item)).shape, bool)\n"
     "    ctx = w.item_ctx[item]\n"),
    ("world.py",
     "    i, j, ctx, new = i[ok], j[ok], ctx[ok], new[ok]\n"
     "    delta = new - w.prim[i, j, ctx]\n",
     "    i, j, ctx, new = i[ok], j[ok], ctx[ok], new[ok]\n"
     "    if not MIS_FIRES:  # the no_misconceptions arm (row 4): a fragment can weaken, never form or grow\n"
     "        new = np.minimum(new, w.prim[i, j, ctx])\n"
     "    delta = new - w.prim[i, j, ctx]\n"),
    ("world.py",
     "    psi = rng.normal(size=(n, N_TASK_CLASSES))  # in units of the realised spread of task level; see rich_score\n",
     "    psi = PSI_SD * rng.normal(size=(n, N_TASK_CLASSES))  # in units of the realised spread of task level; see rich_score\n"),
    ("world.py",
     "            mis_set(w, who, k, c, np.maximum(MIS_FLOOR * pk, mis_get(w, who, k, c) * (1 - REFUTE * frac)), spill=0.0)\n",
     "            rate_t = REFUTE if REFUTE_TEACH < 0 else REFUTE_TEACH  # row 6: teaching's own rate\n"
     "            mis_set(w, who, k, c, np.maximum(MIS_FLOOR * pk, mis_get(w, who, k, c) * (1 - rate_t * frac)), spill=0.0)\n"),
    ("world.py",
     "    pull = GOAL_CLIMATE * (2 / (1 + np.exp(-2 * w.ident)) - 0.5)  # low identity: away from the climate\n",
     "    idf = (2 / (1 + np.exp(-2 * w.ident)) - 0.5) if CLIMATE_ID else 0.5  # CLIMATE_ID 0: identity-free (row 6)\n"
     "    pull = GOAL_CLIMATE * idf  # low identity: away from the climate\n"),
]

# ------------------------------------------------------------------------------------------------ GOAL_SCALE_GB on HEAD (= H1 row 50)
_GB = "_part(GOAL_SCALE_GB, GOAL_SCALE)"
EDITS_GB_HEAD = [
    ("world.py",
     "GOAL_SCALE = 0.3  # v5b2: one scale on every motivation-to-behaviour link, calibrated on G1 (see README)\n",
     "GOAL_SCALE = 0.3  # v5b2: one scale on every motivation-to-behaviour link, calibrated on G1 (see README)\n"
     "# GOAL_SCALE_GB (fix-queue rows 50 and 6): the goal-behaviour links alone (effort, skip, optional practice, careless,\n"
     "# harvest); < 0 = GOAL_SCALE (bit-identical). GOAL_SCALE_GB 0 is the narrow no-goals arm (ablation-specs s2); help,\n"
     "# gaming onset, quitting's Q_MAP and the board keep GOAL_SCALE.\n"
     "GOAL_SCALE_GB = -1.0\n"
     "\n"
     "\n"
     "def _part(v, shared):\n"
     "    \"\"\"A split constant (rows 27, 50, 134): v, or the shared constant where v < 0.\"\"\"\n"
     "    return shared if v < 0 else v\n"),
    ("world.py",
     "           + GOAL_SCALE * (0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])\n",
     f"           + {_GB} * (0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])\n"),
    ("world.py",
     "(w.rng.random(n) < CARELESS * np.exp(GOAL_SCALE * CARELESS_PAP * g[:, PAP]))",
     f"(w.rng.random(n) < CARELESS * np.exp({_GB} * CARELESS_PAP * g[:, PAP]))"),
    ("world.py",
     "(HARV_BASE + w.harv_disp[idx] + GOAL_SCALE * (HARV_WA * g[:, WA]",
     f"(HARV_BASE + w.harv_disp[idx] + {_GB} * (HARV_WA * g[:, WA]"),
    ("world.py",
     "        skip_logit = (SKIP_BASE + GOAL_SCALE * (SKIP_WA * g[:, WA]",
     f"        skip_logit = (SKIP_BASE + {_GB} * (SKIP_WA * g[:, WA]"),
    ("world.py",
     "        opt_logit = GOAL_SCALE * (0.4 * g[:, MAP] - 0.4 * g[:, WA])\n",
     f"        opt_logit = {_GB} * (0.4 * g[:, MAP] - 0.4 * g[:, WA])\n"),
]

# ------------------------------------------------------------------------------------------------ registry
NEW_ARMS = {
    "no_forgetting": ("component forgetting (no decay of any kind)", "FORGET=0"),
    "no_misconceptions": ("intuitive fragments (none held, none fires, none forms)", "MIS_PREV=0.0,MIS_FIRES=0"),
    "no_task_class": ("task-class knowledge (psi's spread)", "PSI_SD=0.0"),
    "no_goals": ("goal effects on behaviour (effort, skip, optional practice, careless, harvest)", "GOAL_SCALE_GB=0.0"),
    "no_help_seeking": ("self-initiated help asks", "HELP_PROP=0.0"),
    "no_gaming": ("gaming onset", "GAME_BASE=-50.0"),
    "no_attribution": ("attribution consequences", "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_AB=0.0"),
    "no_error_run_quit": ("quitting after an error run", "Q_RUN=0.0"),
    "no_belonging": ("belonging's consequences (skipping, protest, teacher support, the climate pull's identity term)",
                     "BEL_SKIP=0.0,PROT_K=0.0,TS_AE=0.0,CLIMATE_ID=0"),
    "belonging_frozen": ("belonging and identity held at entry", "RHO_APP=0.0,RHO_ID=0.0"),
    "no_identity_effort": ("identity x difficulty in effort", "IDC=0.0"),
    "no_teacher_refute": ("teachers' work on misconceptions (discussion's refutation kept)", "REFUTE_TEACH=0.0,SC_REF=0.0"),
}
OLD_ARMS = {  # HEAD's consolidate.ABLATIONS entries for the arms that change (old_no_task_class: the IS THE BASE check)
    "old_no_forgetting": "KC_HALF=1000000.0",
    "old_no_misconceptions": "MIS_PREV=0.0",
    "old_no_goals": "GOAL_SCALE=0.0",
    "old_no_attribution": "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_RUN=0.0,Q_AB=0.0",
    "old_no_belonging": "IDC=0.0,BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0",
    "old_no_teacher_refute": "REFUTE=0.0,SC_REF=0.0",
}
OLD_TASK_CLASS = ("old_no_task_class", "G_TASK=0.0")
UNCHANGED = ["space_v7f", "space_off", "no_discrimination", "no_span", "no_familiarity", "no_known", "no_elimination",
             "no_peers", "no_parents", "no_state", "no_rapid"]
SWITCH_ARMS = {"no_growth_coupling": {"GC": 0}, "no_anchor_encoding": {"AE": 0}}  # discrimination_v2.SWITCHES
NEW_REPLACES = {"no_forgetting": "old_no_forgetting", "no_misconceptions": "old_no_misconceptions",
                "no_task_class": "old_no_task_class", "no_goals": "old_no_goals", "no_attribution": "old_no_attribution",
                "no_belonging": "old_no_belonging", "no_teacher_refute": "old_no_teacher_refute"}

_OLD_ABL = '''    "no_coupling": ("mutualism coupling between components", "C_COUPLING=0.05"),
    "no_forgetting": ("component forgetting", "KC_HALF=1000000.0"),
    "no_misconceptions": ("intuitive fragments", "MIS_PREV=0.0"),
'''
_NEW_ABL_A = '''    # no_coupling (C_COUPLING .05) removed (fix-queue row 6, diag/h4_ablation_arms.py): it also rescaled lesson encoding
    # through w.M. The clean coupling arm is discrimination_v2.SWITCHES' no_growth_coupling (rival_coupling_cc.install).
    "no_forgetting": ("component forgetting (no decay of any kind)", "FORGET=0"),
    "no_misconceptions": ("intuitive fragments (none held, none fires, none forms)", "MIS_PREV=0.0,MIS_FIRES=0"),
'''
_OLD_ABL_B = '''    "no_goals": ("goal effects on behaviour", "GOAL_SCALE=0.0"),
    "no_attribution": ("attribution consequences and quitting", "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_RUN=0.0,Q_AB=0.0"),
    "no_belonging": ("belonging and identity effects", "IDC=0.0,BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0"),
'''
_NEW_ABL_B = '''    # Rows 6 (diag/h4_ablation_arms.py): each arm sets only its owner's constants (mechanism_map.yaml).
    "no_goals": ("goal effects on behaviour (effort, skip, optional practice, careless, harvest)", "GOAL_SCALE_GB=0.0"),
    "no_help_seeking": ("self-initiated help asks", "HELP_PROP=0.0"),
    "no_gaming": ("gaming onset", "GAME_BASE=-50.0"),
    "no_attribution": ("attribution consequences", "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_AB=0.0"),
    "no_error_run_quit": ("quitting after an error run", "Q_RUN=0.0"),
    "no_belonging": ("belonging's consequences (skipping, protest, teacher support, the climate pull's identity term)",
                     "BEL_SKIP=0.0,PROT_K=0.0,TS_AE=0.0,CLIMATE_ID=0"),
    "belonging_frozen": ("belonging and identity held at entry", "RHO_APP=0.0,RHO_ID=0.0"),
    "no_identity_effort": ("identity x difficulty in effort", "IDC=0.0"),
'''
_OLD_ABL_C = '''    "no_teacher_refute": ("teachers' work on misconceptions", "REFUTE=0.0,SC_REF=0.0"),
'''
_NEW_ABL_C = '''    "no_teacher_refute": ("teachers' work on misconceptions (discussion's refutation kept)", "REFUTE_TEACH=0.0,SC_REF=0.0"),
'''
_OLD_ABL_D = '''    "no_task_class": ("task-class knowledge growth", "G_TASK=0.0"),
'''
_NEW_ABL_D = '''    "no_task_class": ("task-class knowledge (psi's spread; G_TASK is 0 at the base, so G_TASK 0 set nothing)", "PSI_SD=0.0"),
'''

# mechanism_map.yaml: functions, ablations, constants
_MAP_FN_OLD = "  mis_set: misconceptions\n"
_MAP_FN_NEW = "  mis_set: misconceptions\n  _part: helper\n"
_MAP_ABL_OLD_1 = """  no_coupling:
    names:
    - coupling
    extra_touches:
      lesson-attachment: anchor_strength() weights anchors by w.M, so C_COUPLING .05 also rescales lesson encoding's anchor
        weights (M reused, not coupling's output)
  no_forgetting:
    names:
    - memory-forgetting
    extra_touches:
      spacing: 'KC_HALF 1e6 meets spacing''s HALF_MAX cap (2000): the first new-day retrieval sets a component''s half-life
        to min(2000, ...) and every failed one multiplies it by SP_FAIL .85, so spacing turns the arm''s ''no forgetting''
        back into forgetting (instrumented: N 200, 50 days, median half-life of taught components 0-1 about 1,230 days,
        minimum 11)'
      lesson-attachment: lessons set h = KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), so encoding's retention channel is scaled
        to an irrelevant 1e6 until spacing clamps it (lessons())
    incomplete:
    - 'forgetting continues on every component once spacing has clamped its half-life (see extra_touches: spacing)'
  no_misconceptions:
    names:
    - misconceptions
    incomplete:
    - MIS_PREV 0 leaves every fragment at priority 0, but fires() still fires on a trap with chance sigmoid(MIS_K (0 - frac
      x cue)) (about .5 at low frac), so misconception errors continue
    - peer passing (MIS_PASS) and discussion create fragments from 0 (cur + MIS_PASS (1 - cur))
    - 'instrumented (N 200, 50 days): misconception errors 455 against the base''s 893; mean fragment priority .0009 (created
      from 0)'
"""
_MAP_ABL_NEW_1 = """  no_forgetting:
    names:
    - memory-forgetting
    note: 'FORGET 0 (fix-queue row 3, diag/h4_ablation_arms.py): decay_to returns at once, so nothing decays; spacing and
      lessons still set half-lives, which nothing reads, so their retention effects go with forgetting (a dependency, not
      over-reach). Replaces KC_HALF 1e6, which spacing''s HALF_MAX cap and SP_FAIL turned back into forgetting'
  no_misconceptions:
    names:
    - misconceptions
    note: 'MIS_PREV 0 and MIS_FIRES 0 (fix-queue row 4, diag/h4_ablation_arms.py): no fragment is held, fires() answers no
      trap item, and mis_set lets a priority fall only, so peer passing, discussion and hybrid growth form none. MIS_PREV
      0 alone left fires() firing at priority 0 (455 misconception errors against 893)'
"""
_MAP_ABL_OLD_2 = """  no_goals:
    names:
    - goals-behaviour
    incomplete:
    - 'goal state still decides who explains (attempt: goals(best)[:, MAP] > 0) and agentic engagement (weekly_belonging:
      .5 g_map), neither scaled by GOAL_SCALE'
    - help-seeking-gaming has no ablation of its own; mechanisms.yaml credits no_goals to it
  no_attribution:
    names:
    - attribution-persistence
    incomplete:
    - 'Q_RUN (quitting after an error run) is not attribution: it fires whatever the attribution'
  no_belonging:
    names:
    - belonging-identity
    incomplete:
    - 'identity keeps moving (RHO_ID, ID_REC) and still feeds goals (weekly_beliefs: GOAL_CLIMATE pull reads w.ident) and
      practice_game''s conformity; PROT_BASE leaves a belonging-free protest rate'
    - 'BS_STEREO is not zeroed: stereotype x low standing still moves appraisal, so belonging still varies'
"""
_MAP_ABL_NEW_2 = """  no_goals:
    names:
    - goals-behaviour
    note: 'GOAL_SCALE_GB 0 (fix-queue rows 6 and 50; the world switch is H1''s diag/h1_row50_splits.patch): effort, skip,
      optional practice, careless and harvest; help propensity, gaming onset, Q_MAP and the board keep GOAL_SCALE'
    incomplete:
    - 'goal state still decides who explains (attempt: goals(best)[:, MAP] > 0) and agentic engagement (weekly_belonging:
      .5 g_map), neither ever scaled by GOAL_SCALE: whether they are goal links to switch is the main session''s decision'
  no_help_seeking:
    names:
    - help-seeking-gaming
    note: 'HELP_PROP 0 (fix-queue row 6): no self-initiated ask; peer asks flow through the ask, a dependency of
      peer-help-networks on help-seeking, not over-reach (ablation-specs s2)'
  no_gaming:
    names:
    - help-seeking-gaming
    note: GAME_BASE -50 (fix-queue row 6); the onset draw is still made
  no_attribution:
    names:
    - attribution-persistence
    note: 'the six consequence constants without Q_RUN (fix-queue row 6); no_error_run_quit is Q_RUN''s own arm'
  no_error_run_quit:
    names:
    - attribution-persistence
    note: 'Q_RUN 0 (fix-queue row 6): quitting after an error run, whatever the attribution (the map''s path ''quitting
      (error run, no attribution)'')'
  no_belonging:
    names:
    - belonging-identity
    note: 'belonging''s consequences (fix-queue row 6): BEL_SKIP, PROT_K, TS_AE and CLIMATE_ID 0; IDC is
      no_identity_effort''s, appraisal and identity dynamics are belonging_frozen''s'
    incomplete:
    - 'practice_game''s conformity still reads identity (a harness branch); PROT_BASE leaves a belonging-free protest
      rate'
  belonging_frozen:
    names:
    - belonging-identity
    note: 'RHO_APP 0 and RHO_ID 0 (fix-queue row 6): appraisal and identity stay at entry; weekly_belonging''s agency draw
      is still made'
  no_identity_effort:
    names:
    - effort-state
    note: IDC 0 (fix-queue row 6), effort-state's identity channel, taken out of no_belonging
"""
_MAP_ABL_OLD_3 = """  no_teacher_refute:
    names:
    - misconceptions
"""
_MAP_ABL_NEW_3 = """  no_teacher_refute:
    names:
    - misconceptions
    note: 'REFUTE_TEACH 0 and SC_REF 0 (fix-queue row 6): weekly teacher refutation only; discussion learning keeps REFUTE'
"""
_MAP_ABL_OLD_4 = """  no_task_class:
    names:
    - task-class-rich-tasks
    incomplete:
    - 'G_TASK is already 0 at the base (S1 adopted): the arm is the base. Task-class knowledge psi (drawn N(0, 1) at build)
      still scales rich-task load (rich_score); no constant sets its spread'
"""
_MAP_ABL_NEW_4 = """  no_task_class:
    names:
    - task-class-rich-tasks
    note: 'PSI_SD 0 (fix-queue row 5): psi (drawn at build either way) is 0 for every learner, so rich-task load is not
      scaled by task-class knowledge. G_TASK 0 was the base (S1 fixed psi at entry)'
"""
_MAP_C_ANCHOR_FORGET = "  KC_HALF:\n    owner: memory-forgetting\n"
_MAP_C_FORGET = ("  FORGET:\n    owner: memory-forgetting\n    reason: the no_forgetting arm's switch (fix-queue row 3); 1 at the base\n"
                 "    read_in:\n    - decay_to\n")
_MAP_C_ANCHOR_MIS = "  MIS_PREV:\n    owner: misconceptions\n"
_MAP_C_MIS = ("  MIS_FIRES:\n    owner: misconceptions\n    path: fragment readout\n"
              "    reason: the no_misconceptions arm's gate (fix-queue row 4); 1 at the base\n"
              "    read_in:\n    - fires\n    - mis_set\n")
_MAP_C_ANCHOR_TASK = "  G_TASK:\n    owner: task-class-rich-tasks\n"
_MAP_C_TASK = ("  PSI_SD:\n    owner: task-class-rich-tasks\n    reason: spread of task-class knowledge psi at build (fix-queue row 5); 1 at the base\n"
               "    read_in:\n    - build\n")
_MAP_C_ANCHOR_REF = "  REFUTE:\n    owner: shared\n"
_MAP_C_REF = ("  REFUTE_TEACH:\n    owner: misconceptions\n    path: teacher refutation\n"
              "    reason: weekly teacher refutation's own rate (fix-queue row 6); < 0 = REFUTE\n"
              "    read_in:\n    - weekly_teaching\n")
_MAP_C_ANCHOR_CLIM = "  RHO_ID:\n    owner: belonging-identity\n"
_MAP_C_CLIM = ("  CLIMATE_ID:\n    owner: belonging-identity\n    path: belonging->goals\n"
               "    reason: the identity dependence of the class-climate pull on goals (weekly_beliefs; fix-queue row 6); 1 at the base\n"
               "    read_in:\n    - weekly_beliefs\n")
_MAP_C_ANCHOR_GOAL = "  GOAL_SCALE:\n    owner: shared\n"
_MAP_C_GOAL = ("  GOAL_SCALE_GB:\n    owner: goals-behaviour\n"
               "    reason: the goal-behaviour links alone (fix-queue rows 6 and 50, H1's switch); < 0 = GOAL_SCALE\n"
               "    read_in:\n    - attempt\n    - effort\n    - school_day\n"
               "    channels:\n      effort: 'goal terms inside effort(): goals-behaviour''s claim (goals move effort), read in effort-state''s\n"
               "        equation'\n")

# code_anchors.yaml: goals-behaviour's span in attempt() is anchored on the careless and harvest statements' first lines,
# which GOAL_SCALE_GB rewrites (H1's row 50 breaks it the same way); the anchors become prefixes both versions match.
_ANC_OLD = """    from: careless = ~on & automated & (w.rng.random(n) < CARELESS * np.exp(GOAL_SCALE * CARELESS_PAP * g[:, PAP]))
    to: harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE + w.harv_disp[idx] + GOAL_SCALE * (HARV_WA
      * g[:, WA]
"""
_ANC_NEW = """    from: careless = ~on & automated & (w.rng.random(n) < CARELESS * np.exp(
    to: harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE + w.harv_disp[idx] +
"""

EDITS_REG = [
    ("code_anchors.yaml", _ANC_OLD, _ANC_NEW),
    ("consolidate.py", _OLD_ABL, _NEW_ABL_A),
    ("consolidate.py", _OLD_ABL_B, _NEW_ABL_B),
    ("consolidate.py", _OLD_ABL_C, _NEW_ABL_C),
    ("consolidate.py", _OLD_ABL_D, _NEW_ABL_D),
    ("mechanism_map.yaml", _MAP_FN_OLD, _MAP_FN_NEW),
    ("mechanism_map.yaml", _MAP_ABL_OLD_1, _MAP_ABL_NEW_1),
    ("mechanism_map.yaml", _MAP_ABL_OLD_2, _MAP_ABL_NEW_2),
    ("mechanism_map.yaml", _MAP_ABL_OLD_3, _MAP_ABL_NEW_3),
    ("mechanism_map.yaml", _MAP_ABL_OLD_4, _MAP_ABL_NEW_4),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_FORGET, _MAP_C_FORGET + _MAP_C_ANCHOR_FORGET),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_MIS, _MAP_C_MIS + _MAP_C_ANCHOR_MIS),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_TASK, _MAP_C_TASK + _MAP_C_ANCHOR_TASK),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_REF, _MAP_C_REF + _MAP_C_ANCHOR_REF),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_CLIM, _MAP_C_CLIM + _MAP_C_ANCHOR_CLIM),
    ("mechanism_map.yaml", _MAP_C_ANCHOR_GOAL, _MAP_C_GOAL + _MAP_C_ANCHOR_GOAL),
    ("mechanism_map.yaml",  # FORGET's guard reads TWO_STORE in decay_to (dead at defaults)
     "    reason: two-store memory variant (v7i); off since v7j\n    read_in:\n    - _mem_check (dead)\n    - school_day\n",
     "    reason: two-store memory variant (v7i); off since v7j\n    read_in:\n    - _mem_check (dead)\n    - decay_to (dead)\n"
     "    - school_day\n"),
]
ALL_EDITS = EDITS_WORLD + EDITS_GB_HEAD + EDITS_REG

# ------------------------------------------------------------------------------------------------ specs
ALLOWED_BUILD_DIFF = {"no_misconceptions": {"prim", "prim_peak"}, "no_task_class": {"psi"}}


def ov_list(s: str) -> list:
    return [x for x in s.split(",") if x]


def all_specs() -> dict:
    sp = {name: {"override": ov_list(ov)} for name, (_, ov) in NEW_ARMS.items()}
    sp.update({name: {"override": ov_list(ov)} for name, ov in OLD_ARMS.items()})
    sp[OLD_TASK_CLASS[0]] = {"override": ov_list(OLD_TASK_CLASS[1])}
    return sp


def unchanged_specs(edit_root: Path) -> dict:
    """The UNCHANGED consolidate arms (read from the clone's patched consolidate.py) and the two switches."""
    abl = _literal(edit_root / "consolidate.py", "ABLATIONS")
    sp = {a: {"override": ov_list(abl[a][1])} for a in UNCHANGED}
    sp.update({a: {"harness": {"cc": cfg}} for a, cfg in SWITCH_ARMS.items()})
    return sp


def _literal(path: Path, name: str):
    for node in ast.parse(Path(path).read_text()).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise KeyError(name)


# ------------------------------------------------------------------------------------------------ readouts (job side)
def mis_only(L):
    """(row 251): attempts logged as misconception errors, the fragment's readout (miserr & ~miserr_elim); option
    elimination's lure landings are left out. A tree from before row 226 has no miserr_elim, and is refused."""
    import numpy as np
    return np.asarray(L["miserr"]).astype(bool) & ~np.asarray(L["miserr_elim"]).astype(bool)


RD_SNAP = Readout.custom("h4_ablation_arms:snap_readout", {"n": 200, "days": 50}, name="snap-n200")
RD_SIG = Readout.custom("h4_ablation_arms:sig_readout", {"n": 400, "days": 60, "gap": 60}, name="sig-n400")
RD_FP = Readout.custom("h4_ablation_arms:fp_readout", {"n": 1500}, name="fp-n1500")


def _override(spec):
    assert set(spec) <= {"override", "harness"}, spec
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))


def snap_readout(root, spec, seed, params):
    """SNAP (docstring): mechanism_map.py --verify's instrument."""
    import hashlib
    import numpy as np
    _override(spec)
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    W.N_LEARNERS = int(params["n"])

    def snap(w):
        out = {}
        for k, v in sorted(vars(w).items()):
            if k in ("log", "rng") or k.startswith("_"):
                continue
            if isinstance(v, np.random.Generator):
                out[k] = hashlib.sha1(repr(v.bit_generator.state).encode()).hexdigest()[:16]
                continue
            try:
                a = np.asarray(v)
                out[k] = hashlib.sha1(a.tobytes() if a.dtype != object else repr(v).encode()).hexdigest()[:16]
            except Exception:
                out[k] = hashlib.sha1(repr(v).encode()).hexdigest()[:16]
        return out
    w = W.build(seed)
    s_build, rng_build = snap(w), repr(w.rng.bit_generator.state["state"])
    for _ in range(int(params["days"])):
        W.school_day(w)
    s_days, rng_days = snap(w), repr(w.rng.bit_generator.state["state"])
    L = W.logs(w)
    logd = {k: hashlib.sha1(np.asarray(v).tobytes()).hexdigest()[:16] for k, v in sorted(L.items())}
    D = {"build": s_build, "days": s_days, "rng_build": rng_build, "rng_days": rng_days, "log": logd}
    CL._assert_tree(root)
    return {"stats": D, "digest": CL.digest(D)}


def sig_readout(root, spec, seed, params):
    """SIG (docstring): each mechanism's signature on branches of a day-60 world."""
    import numpy as np
    _override(spec)
    import clone_lab as CL
    import world as W
    import patterns as P
    CL._assert_tree(root)
    W.N_LEARNERS = n = int(params["n"])
    w = W.build(seed)
    app0, id0 = w.app_state.copy(), w.ident.copy()
    for _ in range(int(params["days"])):
        W.school_day(w)
    S = {}
    L = W.logs(w)
    att = len(L["correct"])
    S["attempts"] = att
    S["mis_rate"] = float(mis_only(L).mean())
    behav, helpc = np.asarray(L["behav"]), np.asarray(L["help"])
    S["gaming_rate"] = float((behav == 1).mean())
    S["protest_rate"] = float((behav == 4).mean())
    S["hint_rate"] = float(((helpc > 0) & (behav != 1)).mean())
    taught = list(W.TAUGHT)
    S["helpless_abs"] = float(np.abs(w.helpless[:, taught]).mean())
    S["app_move"] = float(np.abs(w.app_state - app0).mean())
    S["ident_move"] = float(np.abs(w.ident - id0).mean())
    gap = int(params["gap"])
    cal = W.calendar(w.day)
    used = w.last_prac >= 0
    b = W.branch(w)
    f0 = b.theta / b.limit()
    W.decay_to(b, cal + gap)
    S["forget_drop"] = float((b.theta / b.limit() - f0)[used].mean())
    b1, b2 = W.branch(w), W.branch(w)
    W.decay_to(b1, cal + 1)
    W.decay_to(b2, cal + 1 + gap)
    S["forget_test"] = float(W.test_score(b2, W.MATHS, form=9301).mean() - W.test_score(b1, W.MATHS, form=9301).mean())
    S["psi_pt"] = float(P.p5_p6_rich(W.branch(w))["P5_rich_pt"])
    idx, d = np.arange(n), W.MATHS

    def zero_goals(x):
        x.goal_trait[:] = 0.0
        x.goal_state[:] = 0.0

    def at(fn, mod=None):
        x = W.branch(w)
        if mod is not None:
            mod(x)
        return fn(x, idx, d)
    e0 = at(W.effort)
    S["goal_effort_link"] = float(np.abs(e0 - at(W.effort, zero_goals)).mean())
    S["ident_effort_link"] = float(np.abs(e0 - at(W.effort, lambda x: x.ident.__setitem__(slice(None), 0.0))).mean())
    q0 = at(W.quit_chance)
    S["quit_goal_link"] = float(np.abs(q0 - at(W.quit_chance, zero_goals)).mean())

    def set_run(v):
        return lambda x: x.err_run.__setitem__((slice(None), d), v)

    def set_attr(v):
        return lambda x: x.last_attr.__setitem__(slice(None), v)
    S["quit_run_link"] = float((at(W.quit_chance, set_run(3)) - at(W.quit_chance, set_run(0))).mean())
    S["quit_ab_link"] = float((at(W.quit_chance, set_attr(1)) - at(W.quit_chance, set_attr(0))).mean())
    b = W.branch(w)
    prim0, sc0 = b.prim.copy(), b.sc.copy()
    W.weekly_teaching(b, b.limit())
    S["teach_sc_rise"] = float((b.sc - sc0).sum() / n)
    S["teach_prim_drop"] = float((prim0 - b.prim).sum() / n)
    b = W.branch(w)
    k = W.comp(W.MATHS, 1)
    items = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
    traps = items[b.item_trap[items]]
    assert len(traps) and b.prim_of[k] >= 0, "no trap item on maths component 1"
    item = int(traps[0])
    j, c = int(b.prim_of[k]), int(b.item_ctx[item])
    b.prim[:, j, c] = 0.5
    W._discussion_learning(b, idx, k, item, np.zeros(n, bool), np.ones(n, bool))
    S["disc_refute"] = float((0.5 - b.prim[:, j, c]).mean())
    CL._assert_tree(root)
    return {"stats": S, "digest": CL.digest(S)}


def fp_readout(root, spec, seed, params):
    """FP (docstring): discrimination_v2.job's procedure on the clone."""
    _override(spec)
    arm_ov = os.environ["OVERRIDE"]
    os.environ["OVERRIDE"] = ",".join(filter(None, [BASE_OV, os.environ["OVERRIDE"]]))
    os.environ["TAG"] = f"h4fp{os.getpid()}"
    import clone_lab as CL
    cc = spec.get("harness", {}).get("cc")
    if cc is not None:
        import rival_coupling_cc as RC
        import discrimination_v2 as DV
        assert DV.BASE_OV == BASE_OV and DV.SWITCHES.get(next(a for a, v in SWITCH_ARMS.items() if v == cc)) == cc
        W, _ = RC.install(dict(cc))
        DV._switch_check(W, dict(cc), seed)
    import world as W
    assert W.N_LEARNERS == int(params["n"]), W.N_LEARNERS
    if getattr(W, "ABL_GOALS", None) is not None and arm_ov:  # Amendment 3 (the port): each arm constant took
        import discrimination_v2 as DV
        assert Path(DV.__file__).resolve().is_relative_to(Path(root).resolve()), DV.__file__
        DV._override_check(W, arm_ov)
    import patterns as P
    CL._assert_tree(root)
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = Path(root) / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    CL._assert_tree(root)
    return {"stats": d["stats"], "digest": CL.digest(d["stats"])}


RD_A1 = Readout.custom("h4_ablation_arms:amend1_readout", {"n": 400, "days": 60}, name="amend1-n400")
A1_SPECS = {"base_noelim": {"override": ["USE_ELIM=0"]},
            "no_misconceptions_noelim": {"override": ["MIS_PREV=0.0", "MIS_FIRES=0", "USE_ELIM=0"]},
            "old_no_misconceptions_noelim": {"override": ["MIS_PREV=0.0", "USE_ELIM=0"]}}
A1_RUN = ["base", "no_belonging", "old_no_belonging", "no_teacher_refute", "old_no_teacher_refute"] + list(A1_SPECS)


def amend1_readout(root, spec, seed, params):
    """A1 (Amendment 1): mis_rate, ts_ae_link, climate_id_link, disc_rate."""
    import numpy as np
    _override(spec)
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    W.N_LEARNERS = n = int(params["n"])
    w = W.build(seed)
    for _ in range(int(params["days"])):
        W.school_day(w)
    S = {"mis_rate": float(mis_only(W.logs(w)).mean())}
    a, b = W.branch(w), W.branch(w)
    b.ae = np.zeros_like(b.ae)
    W.weekly_belonging(a, np.zeros((n, W.N_DOMAINS)))
    W.weekly_belonging(b, np.zeros((n, W.N_DOMAINS)))
    S["ts_ae_link"] = float(np.abs(a.tsup - b.tsup).mean())
    a, b = W.branch(w), W.branch(w)
    b.ident = np.zeros_like(b.ident)
    W.weekly_beliefs(a)
    W.weekly_beliefs(b)
    S["climate_id_link"] = float(np.abs(a.goal_state - b.goal_state).mean())
    b = W.branch(w)
    k = W.comp(W.MATHS, 1)
    items = np.arange(k * W.ITEMS_PER_COMP, (k + 1) * W.ITEMS_PER_COMP)
    item = int(items[b.item_trap[items]][0])
    j, c = int(b.prim_of[k]), int(b.item_ctx[item])
    b.prim[:, j, c] = 0.5
    frac = b.theta[:, k] / b.limit()[:, k]
    W._discussion_learning(b, np.arange(n), k, item, np.zeros(n, bool), np.ones(n, bool))
    S["disc_rate"] = float(np.mean((0.5 - b.prim[:, j, c]) / (0.5 * frac)))
    CL._assert_tree(root)
    return {"stats": S, "digest": CL.digest(S)}


def amend1():
    _floor_ok()
    L = lab()
    for k, v in A1_SPECS.items():
        L.add_spec(k, v)
    _run(L, [L.job(RD_A1, "edit", sp, s, pythonpath=PYPATH) for sp in A1_RUN for s in SIG_SEEDS])
    R = {sp: [_rec(L, RD_A1, "edit", sp, s)["stats"] for s in SIG_SEEDS] for sp in A1_RUN}

    def v(sp, key):
        return [r[key] for r in R[sp]]

    def m(sp, key):
        return paired_sign(v(sp, key), k=K)["mean"]
    a = {}
    ok = all(x == 0 for x in v("no_misconceptions_noelim", "mis_rate")) and all(x > 0 for x in v("base_noelim", "mis_rate"))
    a["no_misconceptions"] = ((("A1: EXPRESSIBLE" if ok else "A1: NOT YET EXPRESSIBLE")
                               + f" (mis_rate with USE_ELIM 0: base {m('base_noelim', 'mis_rate'):.4g}, arm "
                               f"{m('no_misconceptions_noelim', 'mis_rate'):.4g}, old arm {m('old_no_misconceptions_noelim', 'mis_rate'):.4g})"))
    ok_t = all(x == 0 for x in v("no_belonging", "ts_ae_link")) and all(x > 0 for x in v("base", "ts_ae_link"))
    ok_c = all(x == 0 for x in v("no_belonging", "climate_id_link")) and all(x > 0 for x in v("base", "climate_id_link"))
    a["no_belonging"] = (("A1: EXPRESSIBLE" if ok_t else "A1: NOT YET EXPRESSIBLE")
                         + f" (ts_ae_link: base {m('base', 'ts_ae_link'):.4g}, arm {m('no_belonging', 'ts_ae_link'):.4g}; "
                         f"climate_id_link: base {m('base', 'climate_id_link'):.4g}, arm {m('no_belonging', 'climate_id_link'):.4g}"
                         f" ({'zero on every seed' if ok_c else 'not zero on every seed'}); old arm ts_ae_link "
                         f"{m('old_no_belonging', 'ts_ae_link'):.4g}, climate_id_link {m('old_no_belonging', 'climate_id_link'):.4g})")
    eq = all(abs(x - y) <= 1e-9 for x, y in zip(v("no_teacher_refute", "disc_rate"), v("base", "disc_rate")))
    a["no_teacher_refute_narrowness"] = (("A1: NARROW" if eq and all(x > 0 for x in v("no_teacher_refute", "disc_rate"))
                                          else "A1: OVER-REACH")
                                         + f" (disc_rate: base {m('base', 'disc_rate'):.6g}, arm {m('no_teacher_refute', 'disc_rate'):.6g}, "
                                         f"old arm {m('old_no_teacher_refute', 'disc_rate'):.6g})")
    out = {"seeds": SIG_SEEDS, "verdicts": a, "stats": R}
    (OUT / "amend1.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(a, indent=1))


PAT_HC1 = [("patterns.py",
            "    fixed, confs = np.concatenate(fixed), np.concatenate(confs)\n    lo, hi = np.quantile(confs, [1 / 3, 2 / 3])\n",
            "    fixed, confs = np.concatenate(fixed), np.concatenate(confs)\n"
            "    if not len(confs):  # no trap error (e.g. the no_misconceptions arm): not computable, not a raise (H4)\n"
            "        return {\"HC1_high\": float(\"nan\"), \"HC1_low\": float(\"nan\")}\n"
            "    lo, hi = np.quantile(confs, [1 / 3, 2 / 3])\n")]
A2_ARMS = ["no_misconceptions"]


def lab2(keep=None):
    # its own kept directory: the kept layout carries no clone name, so lab1's base records would collide (harness fix)
    return Lab(SCR / "lab2", keep=(OUT / "records-lab2") if keep is None else keep)


def amend2():
    _floor_ok()
    L1, L2 = lab(), lab2()
    if not (L2.dir / "lab.json").exists():
        L2.freeze(extra_files=EXTRA_FILES)
        L2.apply_edits(EDITS_WORLD, label="H4 world (defaults)")
        L2.apply_edits(EDITS_GB_HEAD, label="GOAL_SCALE_GB on HEAD")
        L2.apply_edits(EDITS_REG, label="H4 registry")
        L2.apply_edits(PAT_HC1, label="Amendment 2: HC1 empty guard")
        for k, v in all_specs().items():
            L2.add_spec(k, v)
    _run(L2, [L2.job(RD_FP, "edit", "base", s, pythonpath=PYPATH) for s in (0, 1)])
    same = {s: _rec(L2, RD_FP, "edit", "base", s)["digest"] == _rec(L1, RD_FP, "edit", "base", s)["digest"] for s in (0, 1)}
    out = {"null_a2": same, "verdict": "A2 NULL PASS" if all(same.values()) else "A2 NULL FAIL: no_misconceptions NOT READ"}
    if all(same.values()):
        r = L2.run([L2.job(RD_FP, "edit", a, s, pythonpath=PYPATH) for a in A2_ARMS for s in FP_ARM_SEEDS], workers=WORKERS)
        out["failed"] = r.get("failed")
    (OUT / "amend2.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, indent=1, default=str))
    if all(same.values()):
        fp_report(L1, fp_plan(L1)[1])


# ------------------------------------------------------------------------------------------------ driver
def lab(name="lab", keep=None):
    return Lab(SCR / name, keep=KEEP if keep is None else keep)


def setup():
    # 18 Nov 2026: not ported; main's NO_DECAY, ABL_* and clean_switches arms replace its world edits, and its
    # five extra arms are clean_switches.SWITCHES entries (no_help_seeking, no_gaming, no_error_run_quit,
    # belonging_frozen, no_identity_effort), checked by test_clean_switches.py.
    if CL.applied_on_head("ABL_GOALS"):
        raise SystemExit("h4_ablation_arms: superseded by main's switches; its extra arms are in clean_switches.SWITCHES")
    L = lab()
    sha = L.freeze(extra_files=EXTRA_FILES)
    L.apply_edits(EDITS_WORLD, label="H4 world: FORGET, MIS_FIRES, PSI_SD, REFUTE_TEACH, CLIMATE_ID (defaults)")
    L.apply_edits(EDITS_GB_HEAD, label="GOAL_SCALE_GB on HEAD (= H1 row 50's hunks)")
    L.apply_edits(EDITS_REG, label="H4 registry: consolidate.ABLATIONS and mechanism_map.yaml")
    for k, v in all_specs().items():
        L.add_spec(k, v)
    for k, v in unchanged_specs(L.dir / "edit" / WMREL).items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs):
    r = L.run(jobs, workers=WORKERS)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def null():
    """FLOOR 1."""
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    rd_t, rd_k = Readout.targets(1500), Readout.ka()
    plan = [(RD_SNAP, 0), (RD_SNAP, 1), (RD_SIG, 0), (rd_t, 0), (rd_k, 0), (RD_FP, 0)]
    jobs = [L.job(rd, t, "base", s, pythonpath=PYPATH) for rd, s in plan for t in ("head", "edit")]
    jobs.append(L.job(RD_SNAP, "edit", OLD_TASK_CLASS[0], 0, pythonpath=PYPATH))
    _run(L, jobs)
    res = {}
    for rd, s in plan:
        h, e = _rec(L, rd, "head", "base", s), _rec(L, rd, "edit", "base", s)
        res[f"{rd.name}|s{s}"] = h["digest"] == e["digest"]
    is_base = _rec(L, RD_SNAP, "edit", OLD_TASK_CLASS[0], 0)["digest"] == _rec(L, RD_SNAP, "edit", "base", 0)["digest"]
    out = {"identical": res, "old_no_task_class_is_the_base": is_base,
           "verdict": "FLOOR PASS" if all(res.values()) else "FLOOR FAIL: NOT READ",
           "row5": "IS THE BASE (old no_task_class: G_TASK 0 reproduces the base bit for bit)" if is_base
           else "old no_task_class differs from the base"}
    (OUT / "null.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def _floor_ok():
    v = json.loads((OUT / "null.json").read_text())["verdict"]
    assert v == "FLOOR PASS", f"floor 1: {v}; nothing is read"


def _map_run(root: Path, flag: str):
    r = subprocess.run(["nice", "-n", "10", sys.executable, "mechanism_map.py", flag], cwd=root, capture_output=True,
                       text=True, env={**os.environ, "OVERRIDE": "", "PYTHONDONTWRITEBYTECODE": "1"})
    return r


def _fail_lines(text: str) -> list:
    """The failure lines of mechanism_map.py --check (the block after the REPORT block)."""
    lines, in_report = [], False
    for ln in text.splitlines():
        if ln.startswith("REPORT"):
            in_report = True
            continue
        if ln.startswith("FAIL") or ln.startswith("CHECK FAIL") or (ln and not ln.startswith("  ")):
            in_report = False
            continue
        if ln.startswith("  - ") and not in_report:
            lines.append(ln[4:])
    return lines


def scope():
    """FLOOR 2 (S1-S3) and the preflight list."""
    _floor_ok()
    L = lab()
    head, edit = L.dir / "head" / WMREL, L.dir / "edit" / WMREL
    ch, ce = _map_run(head, "--check"), _map_run(edit, "--check")
    fh, fe = _fail_lines(ch.stdout + ch.stderr), _fail_lines(ce.stdout + ce.stderr)
    new_fail = [x for x in fe if x not in fh]
    gone = [x for x in fh if x not in fe]
    ve = _map_run(edit, "--verify")
    assert ve.returncode == 0, ve.stderr[-2000:]
    ver = json.loads((edit / "out" / "audit" / "ablation-scope-verify.json").read_text())["arms"]
    import yaml
    M = yaml.safe_load((edit / "mechanism_map.yaml").read_text())
    C, A = M["constants"], M["ablations"]
    res = {}
    for arm, (_, ov) in NEW_ARMS.items():
        sets = {x.split("=")[0] for x in ov_list(ov)}
        v = ver.get(arm, {})
        why = []
        named = [x for x in fe if x.startswith(f"ablation {arm} ")]
        if named:
            why.append(f"S1: {named}")
        if set(v.get("constants_changed", [])) != sets:
            why.append(f"S2: constants_changed {v.get('constants_changed')} != {sorted(sets)}")
        if v.get("functions_replaced"):
            why.append(f"S2: functions_replaced {v['functions_replaced']}")
        extra = set(v.get("differ_after_build", [])) - ALLOWED_BUILD_DIFF.get(arm, set())
        if extra:
            why.append(f"S2: differ_after_build {sorted(extra)}")
        if not v.get("main_stream_aligned_after_build", False):
            why.append("S2: main stream not aligned after build")
        names = set(A.get(arm, {}).get("names") or [])
        for c in sets:
            e = C.get(c, {})
            own = {e.get("owner")} if e.get("owner") != "shared" else set(e.get("shared") or [])
            if not (own & names):
                why.append(f"S3: {c} owned by {sorted(own)}, arm names {sorted(names)}")
        pre = _arm_preflight(L, arm)
        res[arm] = {"verdict": "SCOPE PASS" if not why else "SCOPE FAIL: " + "; ".join(why),
                    "verify": {k: v.get(k) for k in ("constants_changed", "functions_replaced", "differ_after_build",
                                                     "main_stream_aligned_after_build", "counts")},
                    "names": sorted(names), "preflight": pre}
    old_over = [x for x in fh if x.startswith("ablation ")]
    out = {"check_rc": {"head": ch.returncode, "edit": ce.returncode}, "fail_lines_head": len(fh), "fail_lines_edit": len(fe),
           "new_fail_lines": new_fail, "gone_fail_lines": gone, "head_ablation_failures": old_over,
           "edit_ablation_failures": [x for x in fe if x.startswith("ablation ")], "arms": res,
           "base_counts": next(iter(ver.values()))["base_counts"] if ver else None}
    if new_fail:
        for arm in res:
            res[arm]["verdict"] = "SCOPE FAIL: new map check failures " + "; ".join(new_fail[:5])
    (OUT / "scope.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({"new_fail_lines": new_fail, "gone": gone, "arms": {a: r["verdict"] for a, r in res.items()}}, indent=1))


_PRE_CACHE = {}


def _arm_preflight(L, arm):
    """PRE (docstring): the caller search with the arm's constants alone, as a printable report plus its counts."""
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CLm
    sys.path.remove(str(WM / "lab"))
    CS_ = CLm._callers()
    edit = L.dir / "edit" / WMREL
    if "mods" not in _PRE_CACHE:
        _PRE_CACHE["mods"] = [f[len(WMREL) + 1:] for f in L.meta["files"] if f.startswith(WMREL + "/") and f.endswith(".py")]
        try:
            _PRE_CACHE["dz"] = CS_.compile_designs(edit, CLm.known_answers_module().SPECS)
        except Exception as e:
            _PRE_CACHE["dz"] = {"evaluator:(designs)": {"error": f"{type(e).__name__}: {e}"}}
        full = L.side_effects_preflight(None, text=True)
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "preflight-edit-tree.txt").write_text(full + "\n")
    consts = CS_.spec_constants(L.meta["specs"][arm], edit)
    rep = CS_.caller_search(edit, {"functions": [], "constants": consts}, modules=_PRE_CACHE["mods"],
                            designs=_PRE_CACHE["dz"])
    st = rep.get("statistics", {})
    return {"constants": consts, "statistics_direct": sorted(x["statistic"] for x in st.get("direct", [])),
            "trajectory_reached": bool(st.get("trajectory", {}).get("reached")),
            "targets_reached": (rep.get("targets") or {}).get("n_reached"),
            "report": CS_.format_report(rep)}


SIG_SPECS = ["base"] + list(NEW_ARMS) + list(OLD_ARMS)


def sig():
    """FLOOR 3 (expressibility) and narrowness."""
    _floor_ok()
    L = lab()
    _run(L, [L.job(RD_SIG, "edit", s, seed, pythonpath=PYPATH) for s in SIG_SPECS for seed in SIG_SEEDS])
    R = {s: [_rec(L, RD_SIG, "edit", s, seed)["stats"] for seed in SIG_SEEDS] for s in SIG_SPECS}
    base = R["base"]

    def vals(spec, key):
        return [r[key] for r in R[spec]]

    def ch(spec, key):
        return paired_sign([a[key] - b[key] for a, b in zip(R[spec], base)], k=K)

    def zero(spec, key):
        return all(v == 0 for v in vals(spec, key))

    def pos(spec, key):
        return all(v > 0 for v in vals(spec, key))

    def neg(spec, key):
        return all(v < 0 for v in vals(spec, key))
    P_ = {  # arm -> list of (description, ok)
        "no_forgetting": [("forget_drop base < 0", neg("base", "forget_drop")), ("forget_drop arm exactly 0", zero("no_forgetting", "forget_drop")),
                          ("forget_test base < 0", neg("base", "forget_test")), ("forget_test arm exactly 0", zero("no_forgetting", "forget_test"))],
        "no_misconceptions": [("mis_rate base > 0", pos("base", "mis_rate")), ("mis_rate arm exactly 0", zero("no_misconceptions", "mis_rate"))],
        "no_task_class": [("psi_pt arm - base < 0 at 3 SE", ch("no_task_class", "psi_pt")["sign"] == "-")],
        "no_goals": [("goal_effort_link base > 0", pos("base", "goal_effort_link")), ("goal_effort_link arm exactly 0", zero("no_goals", "goal_effort_link"))],
        "no_help_seeking": [("hint_rate arm - base < 0 at 3 SE", ch("no_help_seeking", "hint_rate")["sign"] == "-")],
        "no_gaming": [("gaming_rate base > 0", pos("base", "gaming_rate")), ("gaming_rate arm exactly 0", zero("no_gaming", "gaming_rate"))],
        "no_attribution": [("quit_ab_link base > 0", pos("base", "quit_ab_link")), ("quit_ab_link arm exactly 0", zero("no_attribution", "quit_ab_link")),
                           ("helpless_abs base > 0", pos("base", "helpless_abs")), ("helpless_abs arm exactly 0", zero("no_attribution", "helpless_abs"))],
        "no_error_run_quit": [("quit_run_link base > 0", pos("base", "quit_run_link")), ("quit_run_link arm exactly 0", zero("no_error_run_quit", "quit_run_link"))],
        "no_belonging": [("protest_rate arm - base < 0 at 3 SE", ch("no_belonging", "protest_rate")["sign"] == "-")],
        "belonging_frozen": [("app_move base > 0", pos("base", "app_move")), ("app_move arm exactly 0", zero("belonging_frozen", "app_move")),
                             ("ident_move base > 0", pos("base", "ident_move")), ("ident_move arm exactly 0", zero("belonging_frozen", "ident_move"))],
        "no_identity_effort": [("ident_effort_link base > 0", pos("base", "ident_effort_link")),
                               ("ident_effort_link arm exactly 0", zero("no_identity_effort", "ident_effort_link"))],
        "no_teacher_refute": [("teach_sc_rise base > 0", pos("base", "teach_sc_rise")), ("teach_sc_rise arm exactly 0", zero("no_teacher_refute", "teach_sc_rise")),
                              ("teach_prim_drop arm - base < 0 at 3 SE", ch("no_teacher_refute", "teach_prim_drop")["sign"] == "-")],
    }
    SIGKEY = {"no_forgetting": ["forget_drop", "forget_test"], "no_misconceptions": ["mis_rate"], "no_task_class": ["psi_pt"],
              "no_goals": ["goal_effort_link"], "no_help_seeking": ["hint_rate"], "no_gaming": ["gaming_rate"],
              "no_attribution": ["quit_ab_link", "helpless_abs"], "no_error_run_quit": ["quit_run_link"],
              "no_belonging": ["protest_rate"], "belonging_frozen": ["app_move", "ident_move"],
              "no_identity_effort": ["ident_effort_link"], "no_teacher_refute": ["teach_sc_rise", "teach_prim_drop"]}

    def summ(spec, key):
        b, a = paired_sign(vals("base", key), k=K), paired_sign(vals(spec, key), k=K)
        c = ch(spec, key)
        return {"base": b["mean"], "arm": a["mean"], "change": c["mean"], "se": c["se"], "sign": c["sign"]}
    expr = {}
    for arm, checks in P_.items():
        failed = [d for d, ok in checks if not ok]
        sig_ = {k: summ(arm, k) for k in SIGKEY[arm]}
        txt = "; ".join(f"{k}: base {s['base']:.4g}, arm {s['arm']:.4g}, change {s['change']:+.4g}, SE {s['se']:.2g}"
                        for k, s in sig_.items())
        expr[arm] = {"verdict": (f"EXPRESSIBLE ({txt})" if not failed else f"NOT YET EXPRESSIBLE ({'; '.join(failed)}; {txt})"),
                     "checks": dict((d, bool(ok)) for d, ok in checks), "signature": sig_}
    narrow_checks = {"no_goals": ["quit_goal_link"], "no_attribution": ["quit_run_link"],
                     "no_belonging": ["ident_effort_link"], "belonging_frozen": ["ident_effort_link"],
                     "no_teacher_refute": ["disc_refute"]}
    narrow = {}
    for arm, keys in narrow_checks.items():
        bad = [k for k in keys if not pos(arm, k)]
        rec = {k: summ(arm, k) for k in keys}
        if arm == "no_teacher_refute":
            eq = all(abs(a["disc_refute"] - b["disc_refute"]) <= 1e-12 for a, b in zip(R[arm], base))
            rec["disc_refute_equals_base"] = eq
            if not eq:
                bad.append("disc_refute differs from base")
        narrow[arm] = {"verdict": "NARROW" if not bad else "OVER-REACH: " + ", ".join(bad), "links": rec}
    old = {}
    old_keys = {"old_no_goals": ["quit_goal_link", "goal_effort_link"], "old_no_attribution": ["quit_run_link", "quit_ab_link"],
                "old_no_belonging": ["ident_effort_link", "protest_rate"], "old_no_teacher_refute": ["disc_refute", "teach_sc_rise"],
                "old_no_forgetting": ["forget_drop", "forget_test"], "old_no_misconceptions": ["mis_rate"]}
    for arm, keys in old_keys.items():
        rec = {k: summ(arm, k) for k in keys}
        for k in keys:
            bm = rec[k]["base"]
            rec[k]["share_of_base"] = rec[k]["arm"] / bm if bm else None
            rec[k]["zero_every_seed"] = zero(arm, k)
        old[arm] = rec
    defects = {
        "old_no_forgetting": ("DEFECT REPRODUCED: {:.2f} of forgetting remains (forget_drop)".format(old["old_no_forgetting"]["forget_drop"]["share_of_base"])
                              if not old["old_no_forgetting"]["forget_drop"]["zero_every_seed"] else "NOT REPRODUCED: forgetting stops"),
        "old_no_misconceptions": ("DEFECT REPRODUCED: {:.2f} of misconception errors remain".format(old["old_no_misconceptions"]["mis_rate"]["share_of_base"])
                                  if not old["old_no_misconceptions"]["mis_rate"]["zero_every_seed"] else "NOT REPRODUCED"),
        "old_no_goals": "DEFECT REPRODUCED: zeroes quit_goal_link (Q_MAP)" if old["old_no_goals"]["quit_goal_link"]["zero_every_seed"] else "NOT REPRODUCED",
        "old_no_attribution": "DEFECT REPRODUCED: zeroes quit_run_link (Q_RUN)" if old["old_no_attribution"]["quit_run_link"]["zero_every_seed"] else "NOT REPRODUCED",
        "old_no_belonging": "DEFECT REPRODUCED: zeroes ident_effort_link (IDC)" if old["old_no_belonging"]["ident_effort_link"]["zero_every_seed"] else "NOT REPRODUCED",
        "old_no_teacher_refute": "DEFECT REPRODUCED: zeroes disc_refute (discussion)" if old["old_no_teacher_refute"]["disc_refute"]["zero_every_seed"] else "NOT REPRODUCED",
    }
    keys = sorted(base[0])
    matrix = {s: {k: ch(s, k)["sign"] for k in keys if k != "attempts"} for s in SIG_SPECS if s != "base"}
    out = {"seeds": SIG_SEEDS, "k": K, "expressibility": expr, "narrowness": narrow, "old": old, "old_defects": defects,
           "sign_matrix_3se": matrix}
    (OUT / "sig.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"expressibility": {a: r["verdict"] for a, r in expr.items()},
                      "narrowness": {a: r["verdict"] for a, r in narrow.items()}, "old_defects": defects}, indent=1))


def fp_plan(L):
    """Run order (docstring): base, NEW, OLD, UNCHANGED (switches last)."""
    unch = unchanged_specs(L.dir / "edit" / WMREL)
    plan = [("base", s) for s in FP_BASE_SEEDS]
    plan += [(a, s) for a in NEW_ARMS for s in FP_ARM_SEEDS]
    plan += [(a, s) for a in OLD_ARMS for s in FP_ARM_SEEDS]
    plan += [(a, s) for a in unch for s in FP_ARM_SEEDS]
    return plan, list(unch)


def fingerprint(run=True):
    _floor_ok()
    L = lab()
    plan, unch = fp_plan(L)
    if run:
        r = L.run([L.job(RD_FP, "edit", a, s, pythonpath=PYPATH) for a, s in plan], workers=WORKERS)
        for f in r.get("failed", []):
            print("FAILED:", f, flush=True)
    fp_report(L, unch)


def fp_report(L, unch):
    import numpy as np
    import yaml
    sys.path.insert(0, str(WM))
    import discrimination_v2 as DV
    sys.path.remove(str(WM))
    assert DV.BASE_OV == BASE_OV and DV.BASE_SEEDS == FP_BASE_SEEDS and DV.ABL_SEEDS == FP_ARM_SEEDS and DV.Z == K

    a2 = OUT / "amend2.json"
    a2_ok = a2.exists() and json.loads(a2.read_text())["verdict"] == "A2 NULL PASS"

    def load(a, seeds):
        LL = lab2() if (a in A2_ARMS and a2_ok) else L
        recs = LL.load(RD_FP, "edit", a, seeds, strict=True)
        return {r["seed"]: r["stats"] for r in recs} if len(recs) == len(seeds) else None
    base = load("base", FP_BASE_SEEDS)
    assert base is not None, "base runs missing"
    done = {a: load(a, FP_ARM_SEEDS) for a in list(NEW_ARMS) + list(OLD_ARMS) + unch}
    missing = sorted(a for a, v in done.items() if v is None)
    reg = __import__("targets_files").load(WM)
    held = [e["key"] for e in reg["entries"] if e.get("role") == "held-out"]
    sets = {"old": [a for a in list(OLD_ARMS) + unch if done.get(a)],
            "new": [a for a in list(NEW_ARMS) + unch if done.get(a)]}

    def scal(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    allk = sorted(set().union(*[set(base[s]) for s in FP_BASE_SEEDS]))
    res = {"missing_arms": missing, "sets": sets, "held_out_n": len(held)}
    for nm, arms in sets.items():
        # Amendment 2: a key finite at base and under every arm but one stays; the pair is "not computable"
        comp0 = [k for k in allk if all(scal(base[s].get(k)) for s in FP_BASE_SEEDS)]
        okp = {(a, k): all(scal(done[a][s].get(k)) for s in FP_ARM_SEEDS) for a in arms for k in comp0}
        comp = [k for k in comp0 if sum(not okp[(a, k)] for a in arms) <= 1]
        nc = sorted(f"{a}|{k}" for a in arms for k in comp if not okp[(a, k)])
        sd = {k: float(np.std([base[s][k] for s in FP_BASE_SEEDS], ddof=1)) for k in comp}
        comp = [k for k in comp if sd[k] > 0]
        z = {(a, k): float(np.mean([done[a][s][k] - base[s][k] for s in FP_ARM_SEEDS]) / sd[k])
             for a in arms for k in comp if okp[(a, k)]}
        fl = DV.floor(base, comp, np.array([sd[k] for k in comp]))
        ok = {k: fl[k]["+0"] <= 0.05 and fl[k]["+4"] >= 0.80 and fl[k]["-4"] >= 0.80 for k in comp}
        hk = [k for k in held if k in comp and ok[k]]
        moved = {a: {k: round(z[(a, k)], 2) for k in hk if (a, k) in z and abs(z[(a, k)]) >= K} for a in arms}
        fpr = {a: sorted(k for k in moved[a] if not any(k in moved[b] for b in arms if b != a)) for a in arms}
        res[nm] = {"computable_keys": len(comp), "held_out_keys_read": len(hk),
                   "held_out_below_floor": sorted(k for k in held if k in comp and not ok[k]),
                   "held_out_not_computable": sorted(k for k in held if k not in comp),
                   "moved_held_out": moved, "fingerprint": fpr,
                   "not_computable_pairs": nc,
                   "moved_counts_all_keys": {a: sum(abs(z[(a, k)]) >= K for k in comp if (a, k) in z) for a in arms},
                   "z_held_out": {f"{a}|{k}": round(z[(a, k)], 3) for a in arms for k in hk if (a, k) in z}}
    side = {}
    for a, o in NEW_REPLACES.items():
        side[a] = {"old_arm": o,
                   "old_moved": res["old"]["moved_held_out"].get(o, {} if o != OLD_TASK_CLASS[0] else "IS THE BASE (z 0)"),
                   "old_fingerprint": res["old"]["fingerprint"].get(o, [] if o != OLD_TASK_CLASS[0] else "none (IS THE BASE)"),
                   "new_moved": res["new"]["moved_held_out"].get(a), "new_fingerprint": res["new"]["fingerprint"].get(a)}
    for a in ("no_help_seeking", "no_gaming", "no_error_run_quit", "belonging_frozen", "no_identity_effort"):
        side[a] = {"old_arm": None, "new_moved": res["new"]["moved_held_out"].get(a), "new_fingerprint": res["new"]["fingerprint"].get(a)}
    prov = f"PROVISIONAL (arms not run: {', '.join(missing)})" if missing else None
    verd = {}
    for a in NEW_ARMS:
        f = res["new"]["fingerprint"].get(a)
        if f is None:
            verd[a] = "NOT RUN"
        elif f:
            verd[a] = f"FINGERPRINT: {', '.join(f)}"
        else:
            verd[a] = "NO HELD-OUT FINGERPRINT (OPEN: NEEDS A TARGET)"
        if prov and f is not None:
            verd[a] += f"; {prov}"
    res["side_by_side"] = side
    res["verdicts"] = verd
    (OUT / "fingerprint.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({"missing": missing, "verdicts": verd}, indent=1))


# ------------------------------------------------------------------------------------------------ patches
H2 = ["h2_quit_curve.patch", "h2_quit_curve_evaluator_after_h1.patch", "h2_help_ok.patch"]
H1_DEFAULT = ["g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch"]
PATCHED = [f"{WMREL}/{f}" for f in ("world.py", "patterns.py", "consolidate.py", "mechanism_map.yaml", "code_anchors.yaml",
                                     "evaluator/evaluate.py", "evaluator/workarounds.py")]


H1_APPLY = ["g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch", "vbc_55.patch",
            "h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch", "h1_row50_splits.patch",
            "h1_row102_g9_mapping.patch"]  # diag/README.md, H1 APPLY note: the table's 1-8, then row 102 before H2


def h1_list():
    """H1's patches in order: the H1 APPLY note's (H1_APPLY; harness fix after the first stack check: a token scan of the
    section also picked up vbc_56.patch, which the note mentions only as h1_row56_pot.patch's source)."""
    if all((HERE / x).exists() for x in H1_APPLY):
        return H1_APPLY, "diag/README.md H1 APPLY note (patches 1-8, then h1_row102_g9_mapping.patch)"
    txt = (HERE / "README.md").read_text()
    i = txt.find("## H1 ")
    if i >= 0:
        sec = txt[i:txt.find("\n## ", i + 4)]
        names = []
        for tok in sec.replace("`", " ").replace(",", " ").split():
            if tok.endswith(".patch") and (HERE / tok).exists() and tok not in names and not tok.startswith(("h2_", "h3_", "h4_")):
                names.append(tok)
        if names:
            return names, "diag/README.md H1 section"
    rows = sorted(p.name for p in HERE.glob("h1_row*.patch"))
    return H1_DEFAULT + rows, "ranking (no H1 section in diag/README.md yet) + h1_row*.patch present"


def _head_tree(td):
    for f in sorted(set(DEFAULT_FILES) | set(PATCHED) | set(EXTRA_FILES)):
        p = Path(td) / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))


def _apply(td, pf):
    r = subprocess.run(["git", "apply", str(pf)], cwd=td, capture_output=True, text=True)
    return r.returncode == 0, r.stderr.strip()


def patch():
    import hashlib
    OUT.mkdir(parents=True, exist_ok=True)
    res = {}
    groups = {"h4_ablation_arms.patch": EDITS_WORLD, "h4_goals_gb_head.patch": EDITS_GB_HEAD, "h4_registry.patch": EDITS_REG,
              "h4_patterns_hc1.patch": PAT_HC1}
    for name, edits in groups.items():
        Lr = lab(name.replace(".patch", ""), keep=False)
        if not (Lr.dir / "lab.json").exists():
            Lr.freeze(extra_files=EXTRA_FILES)
            Lr.apply_edits(edits, label=name)
        res[name] = Lr.export_patch(HERE / name)
    alone = {}
    for pf in groups:
        with tempfile.TemporaryDirectory() as td:
            _head_tree(td)
            alone[pf] = _apply(td, HERE / pf)
    with tempfile.TemporaryDirectory() as td:  # all three on HEAD, as the clone
        _head_tree(td)
        trio = [_apply(td, HERE / pf) for pf in groups]
    h1, h1_src = h1_list()
    order = ["h3_plumbing.patch"] + h1 + H2 + ["h4_ablation_arms.patch", "h4_registry.patch", "h4_patterns_hc1.patch"]
    stack, comp, imp = {}, {}, None
    with tempfile.TemporaryDirectory() as td:
        _head_tree(td)
        for pf in order:
            stack[pf] = _apply(td, HERE / pf) if (HERE / pf).exists() else (False, "missing")
        for f in PATCHED:
            if f.endswith(".py"):
                comp[f] = subprocess.run([sys.executable, "-m", "py_compile", f], cwd=td, capture_output=True, text=True).returncode == 0
        if all(ok for ok, _ in stack.values()) and all(comp.values()):
            wm = Path(td) / WMREL
            code = ("import ast, world, consolidate\n"
                    "print(world.FORGET, world.MIS_FIRES, world.PSI_SD, world.REFUTE_TEACH, world.CLIMATE_ID, world.GOAL_SCALE_GB)\n"
                    "print(sorted(consolidate.ABLATIONS))")
            r = subprocess.run([sys.executable, "-c", code], cwd=wm, capture_output=True, text=True,
                               env={**os.environ, "PYTHONPATH": f"{wm}:{wm / 'evaluator'}", "OVERRIDE": "",
                                    "PYTHONDONTWRITEBYTECODE": "1"})
            imp = {"ok": r.returncode == 0, "out": r.stdout.strip(), "err": r.stderr.strip()[-800:]}
            mm = subprocess.run([sys.executable, "mechanism_map.py", "--check"], cwd=wm, capture_output=True, text=True,
                                env={**os.environ, "OVERRIDE": "", "PYTHONDONTWRITEBYTECODE": "1"})
            mine = ("FORGET", "MIS_FIRES", "PSI_SD", "REFUTE_TEACH", "CLIMATE_ID", "GOAL_SCALE_GB", "_part")
            fl = _fail_lines(mm.stdout + mm.stderr)
            imp["map_check_on_stack_lines_naming_h4"] = [x for x in fl if any(m in x for m in mine)
                                                         or any(x.startswith(f"ablation {a} ") for a in NEW_ARMS)]
    hashes = {pf: hashlib.sha256((HERE / pf).read_bytes()).hexdigest() for pf in order + list(groups) if (HERE / pf).exists()}
    ok = (all(a for a, _ in alone.values()) and all(a for a, _ in trio) and all(a for a, _ in stack.values())
          and all(comp.values()) and imp and imp["ok"] and not imp["map_check_on_stack_lines_naming_h4"])
    res.update({"applies_to_head_alone": alone, "trio_on_head": trio, "h1_source": h1_src,
                "stack": {"order": order, "apply": stack, "compile": comp, "import": imp}, "hashes": hashes,
                "verdict": "PATCH APPLIES (each alone, the three on HEAD, and the H3 -> H1 -> H2 -> H4 stack)" if ok else "PATCH NOT READY"})
    (OUT / "patch.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({"alone": alone, "trio": trio, "stack": res["stack"], "verdict": res["verdict"]}, indent=1, default=str))


def report():
    L = lab()
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"]}
    for f in ("null", "scope", "sig", "amend1", "fingerprint", "patch"):
        p = OUT / f"{f}.json"
        rep[f] = json.loads(p.read_text()) if p.exists() else None
    floor_ok = rep["null"] and rep["null"]["verdict"] == "FLOOR PASS"
    scope_ok = rep["scope"] and all(r["verdict"] == "SCOPE PASS" for r in rep["scope"]["arms"].values())
    patch_ok = rep["patch"] and rep["patch"]["verdict"].startswith("PATCH APPLIES")
    arms = {}
    for a in NEW_ARMS:
        arms[a] = {"scope": rep["scope"]["arms"][a]["verdict"] if rep["scope"] else None,
                   "expressibility": rep["sig"]["expressibility"][a]["verdict"] if rep["sig"] else None,
                   "narrowness": (rep["sig"]["narrowness"].get(a, {}).get("verdict") if rep["sig"] else None),
                   "fingerprint": rep["fingerprint"]["verdicts"].get(a) if rep["fingerprint"] else None}
    summary = {"floor": rep["null"]["verdict"] if rep["null"] else None, "row5_old": rep["null"]["row5"] if rep["null"] else None,
               "arms": arms, "amendment1": rep["amend1"]["verdicts"] if rep["amend1"] else None,
               "old_defects": rep["sig"]["old_defects"] if rep["sig"] else None,
               "patch": ("PATCH READY FOR MAIN SESSION" if (floor_ok and scope_ok and patch_ok)
                         else f"PATCH NOT READY: floor {bool(floor_ok)}, scope {bool(scope_ok)}, patch {bool(patch_ok)}")}
    (OUT / "report.json").write_text(json.dumps({**summary, "detail_files": ["null.json", "scope.json", "sig.json",
                                                                            "fingerprint.json", "patch.json"]}, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


# ------------------------------------------------------------------------------------------------ Amendment 3: the port
PORT_OUT = HERE / "out" / "h4-ablation-arms-port"
PORT_KEEP = PORT_OUT / "records"
PORT_WORKERS = int(os.environ.get("H4_WORKERS", "1"))
FIVE = ["no_help_seeking", "no_gaming", "no_error_run_quit", "belonging_frozen", "no_identity_effort"]


def port_lab():
    return Lab(SCR / "port", keep=PORT_KEEP)


def _port_arms():
    sys.path.insert(0, str(WM))
    import discrimination_v2 as DV
    sys.path.remove(str(WM))
    assert DV.BASE_OV == BASE_OV
    return {a: v[1] for a, v in DV.arms().items() if a != "base"}


def port_setup():
    assert CL.applied_on_head("ABL_GOALS"), "port-setup is for the branch that carries main's switches"
    L = port_lab()
    sha = L.freeze_applied(extra_files=EXTRA_FILES)
    for a, ov in _port_arms().items():
        L.add_spec(a, {"override": ov_list(ov)})
    PORT_OUT.mkdir(parents=True, exist_ok=True)
    (PORT_OUT / "arms.json").write_text(json.dumps(_port_arms(), indent=1) + "\n")
    print("port clone at", sha, "in", L.dir, "arms", len(_port_arms()))


def port_null():
    L = port_lab()
    PORT_OUT.mkdir(parents=True, exist_ok=True)
    plan = [(RD_FP, 0), (RD_FP, 1), (RD_SNAP, 0), (RD_SNAP, 1)]
    r = L.run([L.job(rd, t, "base", s, pythonpath=PYPATH) for rd, s in plan for t in ("head", "edit")],
              workers=PORT_WORKERS)
    assert not r.get("failed"), r.get("failed")
    res = {f"{rd.name}|s{s}": _rec(L, rd, "head", "base", s)["digest"] == _rec(L, rd, "edit", "base", s)["digest"]
           for rd, s in plan}
    amended = {}
    for rd, s in plan:  # Amendment 3a: SNAP may differ only by the all-zero r231_choice field edit/ adds
        if rd is not RD_SNAP or res[f"{rd.name}|s{s}"]:
            continue
        h, e = _rec(L, rd, "head", "base", s)["stats"], _rec(L, rd, "edit", "base", s)["stats"]
        why = []
        for part in ("build", "days"):
            a, b = h[part], e[part]
            if set(a) - set(b):
                why.append(f"{part}: fields only on head {sorted(set(a) - set(b))}")
            if set(b) - set(a) != {"r231_choice"}:
                why.append(f"{part}: fields only on edit {sorted(set(b) - set(a))}")
            dif = sorted(k for k in set(a) & set(b) if a[k] != b[k])
            if dif:
                why.append(f"{part}: shared fields differ {dif}")
            if b.get("r231_choice") != _zero_hash(L):
                why.append(f"{part}: r231_choice is not all zero")
        if h["log"] != e["log"]:
            why.append("log differs")
        if h["rng_build"] != e["rng_build"] or h["rng_days"] != e["rng_days"]:
            why.append("stream not aligned")
        amended[f"{rd.name}|s{s}"] = {"pass": not why, "why": why}
    fp_ok = all(v for k, v in res.items() if k.startswith(RD_FP.name))
    ok_reg = all(res.values())
    ok_am = fp_ok and all(v or amended.get(k, {}).get("pass") for k, v in res.items())
    out = {"identical": res, "head_base": L.meta.get("base"), "edit_commit": L.meta["commit"],
           "verdict_registered": "FLOOR PASS" if ok_reg else "FLOOR FAIL: NOT READ", "amended_3a": amended,
           "verdict": ("FLOOR PASS" if ok_reg else
                       "FLOOR PASS (AMENDED 3a: r231_choice, all zero, the only added field)" if ok_am else
                       "FLOOR FAIL: NOT READ")}
    (PORT_OUT / "null.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def _zero_hash(L):
    """snap_readout's hash of an all-zero (200, K) float array (the edit tree's K)."""
    import hashlib
    import numpy as np
    import subprocess as sp
    k = int(sp.check_output([sys.executable, "-c", "import world; print(world.K)"], cwd=L.dir / "edit" / WMREL,
                            env={**os.environ, "OVERRIDE": "", "PYTHONDONTWRITEBYTECODE": "1"}, text=True).strip())
    return hashlib.sha1(np.zeros((200, k)).tobytes()).hexdigest()[:16]


def port_fingerprint(run=True):
    v = json.loads((PORT_OUT / "null.json").read_text())["verdict"]
    assert v.startswith("FLOOR PASS"), f"port null floor: {v}; nothing is read"
    L = port_lab()
    arms = list(_port_arms())
    order = FIVE + [a for a in arms if a not in FIVE]
    plan = [("base", s) for s in FP_BASE_SEEDS] + [(a, s) for a in order for s in FP_ARM_SEEDS]
    if run:
        r = L.run([L.job(RD_FP, "edit", a, s, pythonpath=PYPATH) for a, s in plan], workers=PORT_WORKERS)
        for f in r.get("failed", []):
            print("FAILED:", f, flush=True)
    port_fp_report(L, order)


RENTED = PORT_OUT / "rented"


def port_rented_report():
    """Amendment 3b: the table from the rented outputs (patterns-v7k-ee-h4p-<arm>-seed<N>.json in RENTED)."""
    import numpy as np
    L = port_lab()
    order = FIVE + [a for a in _port_arms() if a not in FIVE]

    def rload(a, seeds):
        out = {}
        for s_ in seeds:
            f = RENTED / f"patterns-v7k-ee-h4p-{a}-seed{s_}.json"
            if not f.exists():
                return None
            out[s_] = json.loads(f.read_text())["stats"]
        return out
    cross = {}
    for s_ in FP_BASE_SEEDS:
        loc = L.load(RD_FP, "edit", "base", [s_], strict=False)
        r = rload("base", [s_])
        if not loc or r is None:
            continue
        a, b = loc[0]["stats"], r[s_]
        rel = [abs(a[k] - b[k]) / max(abs(a[k]), 1e-12) for k in a
               if isinstance(a.get(k), (int, float)) and isinstance(b.get(k), (int, float))
               and not isinstance(a[k], bool) and a[k] == a[k] and b[k] == b[k]]
        nd = sum(1 for k in a if a[k] != b.get(k) and not (a[k] != a[k] and b.get(k) != b.get(k)))
        cross[s_] = {"max_rel_diff": max(rel or [0.0]), "stats_not_bit_equal": nd, "n": len(a)}
    worst = max([v["max_rel_diff"] for v in cross.values()] or [0.0])
    cross_v = ("NOT CHECKED" if not cross else "CROSS-HOST AGREES" if worst <= 1e-9 else
               f"CROSS-HOST DIFFERS ({sum(v['stats_not_bit_equal'] for v in cross.values())} stats)")
    port_fp_report(L, order, loader=rload, out_name="fingerprint-rented.json",
                   extra={"route": "rented (Amendment 3b)", "cross_host": cross, "cross_host_verdict": cross_v})


def port_fp_report(L, arms_all, loader=None, out_name="fingerprint.json", extra=None):
    import numpy as np
    import yaml
    sys.path.insert(0, str(WM))
    import discrimination_v2 as DV
    sys.path.remove(str(WM))
    assert DV.BASE_OV == BASE_OV and DV.BASE_SEEDS == FP_BASE_SEEDS and DV.ABL_SEEDS == FP_ARM_SEEDS and DV.Z == K

    def load(a, seeds):
        if loader is not None:
            return loader(a, seeds)
        recs = L.load(RD_FP, "edit", a, seeds, strict=True)
        return {r["seed"]: r["stats"] for r in recs} if len(recs) == len(seeds) else None
    base = load("base", FP_BASE_SEEDS)
    assert base is not None, "base runs missing"
    done = {a: load(a, FP_ARM_SEEDS) for a in arms_all}
    missing = sorted(a for a, v in done.items() if v is None)
    arms = [a for a in arms_all if done.get(a)]
    reg = __import__("targets_files").load(WM)
    held = [e["key"] for e in reg["entries"] if e.get("role") == "held-out"]

    def scal(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    allk = sorted(set().union(*[set(base[s]) for s in FP_BASE_SEEDS]))
    comp0 = [k for k in allk if all(scal(base[s].get(k)) for s in FP_BASE_SEEDS)]
    okp = {(a, k): all(scal(done[a][s].get(k)) for s in FP_ARM_SEEDS) for a in arms for k in comp0}
    comp = [k for k in comp0 if sum(not okp[(a, k)] for a in arms) <= 1]
    nc = sorted(f"{a}|{k}" for a in arms for k in comp if not okp[(a, k)])
    sd = {k: float(np.std([base[s][k] for s in FP_BASE_SEEDS], ddof=1)) for k in comp}
    comp = [k for k in comp if sd[k] > 0]
    z = {(a, k): float(np.mean([done[a][s][k] - base[s][k] for s in FP_ARM_SEEDS]) / sd[k])
         for a in arms for k in comp if okp[(a, k)]}
    fl = DV.floor(base, comp, np.array([sd[k] for k in comp]))
    ok = {k: fl[k]["+0"] <= 0.05 and fl[k]["+4"] >= 0.80 and fl[k]["-4"] >= 0.80 for k in comp}
    hk = [k for k in held if k in comp and ok[k]]
    moved = {a: {k: round(z[(a, k)], 2) for k in hk if (a, k) in z and abs(z[(a, k)]) >= K} for a in arms}
    fpr = {a: sorted(k for k in moved[a] if not any(k in moved[b] for b in arms if b != a)) for a in arms}
    v1 = json.loads((OUT / "fingerprint.json").read_text())["new"]
    side = {}
    for a in arms:
        f1 = v1["fingerprint"].get(a)
        side[a] = {"v1_moved": v1["moved_held_out"].get(a), "v1_fingerprint": f1,
                   "v1_fingerprint_keys_held": None if f1 is None else {k: k in fpr[a] for k in f1}}
    prov = f"PROVISIONAL (arms not run: {', '.join(missing)})" if missing else None
    verd = {}
    for a in arms_all:
        if a not in fpr:
            verd[a] = "NOT RUN"
            continue
        verd[a] = f"FINGERPRINT: {', '.join(fpr[a])}" if fpr[a] else "NO HELD-OUT FINGERPRINT (OPEN: NEEDS A TARGET)"
        if prov:
            verd[a] += f"; {prov}"
    res = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "amendment": 3,
           "edit_commit": L.meta["commit"], "head_base": L.meta.get("base"), "missing_arms": missing, "arms": arms,
           "held_out_n": len(held), "computable_keys": len(comp), "held_out_keys_read": len(hk),
           "held_out_below_floor": sorted(k for k in held if k in comp and not ok[k]),
           "held_out_not_computable": sorted(k for k in held if k not in comp), "not_computable_pairs": nc,
           "moved_held_out": moved, "fingerprint": fpr,
           "moved_counts_all_keys": {a: sum(abs(z[(a, k)]) >= K for k in comp if (a, k) in z) for a in arms},
           "z_held_out": {f"{a}|{k}": round(z[(a, k)], 3) for a in arms for k in hk if (a, k) in z},
           "beside_v1": side, "verdicts": verd, "five": {a: verd.get(a) for a in FIVE}, **(extra or {})}
    PORT_OUT.mkdir(parents=True, exist_ok=True)
    (PORT_OUT / out_name).write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({"missing": missing, "verdicts": verd}, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "fingerprint-report":
        fingerprint(run=False)
    elif cmd.startswith("port-"):
        {"port-setup": port_setup, "port-null": port_null, "port-fingerprint": port_fingerprint,
         "port-fingerprint-report": lambda: port_fingerprint(run=False),
         "port-rented-report": port_rented_report}[cmd]()
    else:
        {"setup": setup, "null": null, "scope": scope, "sig": sig, "amend1": amend1, "fingerprint": fingerprint,
         "amend2": amend2, "patch": patch,
         "report": report}[cmd]()
