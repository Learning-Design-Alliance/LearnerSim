"""
Clean single-mechanism switches (12 Nov 2026), constant overrides only, for the three mechanisms the ablation specs
(out/audit/ablation-specs-2026-11-11.md section 1) found with a clean arm and no code needed. world.py is not edited:
each switch sets module constants of the freshly imported world module before build (OVERRIDE semantics, the install
pattern of rival_attribution_rc.install), and asserts each one took.

  no_item_memory        item-memory: MEM_FAST 0, MEM_DUR 0. The item term of the response logit,
                        mem = MEM_FAST exp(-lag / MEM_FAST_DAYS) + MEM_DUR R, is 0 for every attempt (MEM_FAST 0 also
                        switches the short boost off, so MEM_FAST_DAYS is unread in effect). Item stability is still
                        tracked by update_stability but unread in the skill response, so draws stay aligned. The fact
                        paradigm (patterns._facts) reads FSRS retrievability directly, so its memory is not removed;
                        only its short boost is.
  no_lesson_attachment  lesson-attachment: ENC_FLOOR 1 (every lesson encoded; the encoding draw is still made) and
                        BETA_LAMBDA 0 (every taught component's half-life KC_HALF). Leaves the hybrid misconception
                        (misconceptions') and the prep factor (coupling's).
  no_chunks             chunking: DISC_H0 0 (no discovery of the chunked route; the discovery and route draws are still
                        made, so it is draw-aligned).

The isolated arms of the landed ablation switches (12 Nov 2026, built and then landed on world.py; constant
overrides only, so they live here beside the three above). Each replaces a consolidate.ABLATIONS arm of the same name
that over-reached (mechanism_map.yaml keeps the old one as `<name>@consolidate`, superseded, so 2 Nov results stay
explained; traces/ablation_switch_tests.py T4 shows the old arms still reproduce):
  no_goals              goals-behaviour: GOAL_SCALE_GB 0 (effort, skipping, optional practice, careless, harvest). Help
                        propensity and gaming onset (GOAL_SCALE_HSG), attribution's quitting term (GOAL_SCALE_Q) and the
                        peer board (GOAL_SCALE_VIS) keep GOAL_SCALE. Not removed (no constant scales them): the explain
                        gate (goals MAP > 0 in attempt) and agentic engagement (weekly_belonging).
  no_forgetting         memory-forgetting: NO_DECAY 1 (decay_to leaves recall and familiarity unchanged; half-life
                        dynamics still computed). Not KC_HALF 1e6, which spacing turns back into forgetting.
  no_teacher_refute     misconceptions: REFUTE_TEACH 0 and SC_REF 0 (weekly teacher refutation); discussion keeps its
                        refutation (REFUTE_DISC, discussion-persuasion's).
  no_belonging          belonging-identity: the old arm without IDC (IDC is effort-state's identity x difficulty term):
                        BEL_SKIP, PROT_K, BS_TEACH, BS_PEER, BS_REC 0.

The six arms found defective (12 Nov 2026, ablation-defects worker; world.py switches ABL_MIS, ABL_TASK_CLASS,
ABL_BELONGING, ABL_PEERS, ABL_GOALS, default off and byte-identical when off, traces/ablation_defect_tests.py; boundaries in
mechanism_map.yaml). Each replaces the consolidate arm of the same name (kept there as `<name>@consolidate`) and, for
no_goals and no_belonging, the 12 Nov arm above (recorded in the map as `replaces_landed_arm`):
  no_misconceptions     ABL_MIS 1: no fragment at build, none created, none answers a trap (MIS_PREV 0 left priority-0
                        fragments firing).
  no_task_class         ABL_TASK_CLASS 1: rich-task load unscaled by task-class knowledge psi (G_TASK 0 was the base).
  no_attribution        AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, Q_AB 0: attribution's consequences, Q_RUN kept
                        (quitting after an error run is not attribution). Constant-only: no code was needed.
  no_belonging          appraisal sources BS_TEACH, BS_PEER, BS_REC, BS_STEREO 0, BEL_SKIP, PROT_K 0, ABL_BELONGING 1
                        (identity at its cohort mean, never updated; engagement's belonging term at its mean).
  no_peers              PEER_SHARE 0, ABL_PEERS 1 (friendship's appraisal input 0).
  no_goals              GOAL_SCALE_GB 0, ABL_GOALS 1 (explain gate on a deranged learner's goal; engagement's goal
                        term at its cohort mean). Since row 222 (19 Nov 2026) GOAL_SCALE_GB 0 alone: the explain
                        gate and engagement's goal terms carry scales times GOAL_SCALE_GB (EXPLAIN_GOAL_SCALE,
                        AE_GOAL_SCALE), so the arm needs no patch; ABL_GOALS stays in world.py as the old arm's override.

H4's extra arms (diag/h4_ablation_arms.py, not ported as its patch because main's switches already replace its other
arms; rebuilt here 18 Nov 2026 on branch post-flight2-fixes, constant overrides only, H4's own settings):
  no_help_seeking       help-seeking-gaming: HELP_PROP 0 (help-seeking's own arm; gaming kept).
  no_gaming             help-seeking-gaming: GAME_BASE -50 (gaming's own arm; help-seeking kept).
  no_error_run_quit     attribution-persistence, path quitting (error run, no attribution): Q_RUN 0.
  belonging_frozen      belonging-identity: RHO_APP 0, RHO_ID 0 (appraisal and identity held at entry).
  no_identity_effort    effort-state, path identity->effort: IDC 0.
H4's fingerprint table and null floor were not re-run for them; their no-op identity and scope are checked as for the
others (test_clean_switches.py).

Discrimination's own arm (24 Dec 2026; world.py switch ABL_CONFUSE, default off and byte-identical when off):
  no_confusion          ABL_CONFUSE 1: no uncued question is mistaken for a neighbouring component's, in attempt or in a test. The
                        confusion draw is still made and discrimination still grows, unread. consolidate's no_discrimination
                        (SIM_MAX 0) also sets the dissimilarity sequential attention reads (IL_D2) to 1; this one does not. A run
                        with it equals the code without confusion, the draw kept (checks/test_off_states.py).

Two more off states (25 Dec 2026):
  no_discussion         ABL_DISCUSS 1 (world.py switch, default off and byte-identical when off): discuss_pairs and revise make their
                        draws and return the first answers; nothing is learned. The registry's null for discussion-persuasion. A run
                        with it equals the code without discussion, the draws kept (checks/test_discussion_rule.py).
  no_capacity_growth    CAP_GROWTH 0: capacity is 3 + .8 b at every age. A run with it equals the code without the growth term
                        (checks/test_age_rule.py). The rest of age-development acts only once adolescence is started.
Goals and belonging, with nothing of them left (25 Dec 2026; world.py switches ABL_GOALS_CUT and ABL_BELONGING_CUT, default off and
byte-identical when off). no_goals and no_belonging above are unchanged, so results made with them stay explained; these are new arms:
  no_goal_reads         GOAL_SCALE_GB 0, ABL_GOALS_CUT 1: no_goals, and no goal decides who explains or enters engagement. Every friend
                        who has the component automatic and passes on no wrong idea explains (no_goals: at EXPLAIN_RATE, on a draw
                        of its own), and engagement is half the belonging logit plus noise (no_goals: plus the cohort's mean goal).
                        Why every able friend explains: the goal is one condition among three, and without it the other two
                        stand; explaining and what the explainer gains from it belong to peer help, so they are not removed. The
                        cost: more explaining than at the base, where about half of able friends have a mastery goal above 0. The
                        other reading with no draw, that nobody explains, would take peer help's explaining away as well.
                        Goals are still built and still move each week, and help-seeking, quitting and the board still read them.
  no_belonging_reads    BS_TEACH, BS_PEER, BS_REC, BS_STEREO, BEL_SKIP, PROT_K 0, ABL_BELONGING_CUT 1: no_belonging, with identity 0
                        for everyone (no_belonging: the cohort's mean) and no belonging term in engagement (no_belonging: the
                        cohort's mean). Why 0: it is the value at which effort's identity term (IDC) is exactly 0, so this arm
                        also takes away effort-state's identity path. The class-climate pull loses its identity factor,
                        2 sigmoid(2 identity) - 1/2, and is GOAL_CLIMATE for everyone. In a built cohort of 40 that factor has
                        mean 1.02 (range -.29 to 1.48), so the mean pull hardly moves; read at identity 0 it would be one half.
                        Belonging itself is still computed from the lasting appraisal and still read by the harnesses.
A run with either equals, byte for byte, one of the code from which the terms were cut (checks/test_off_states.py).

The coupling arms are in discrimination_v2.SWITCHES, now the landed constants: no_growth_coupling ABL_GROWTH_COUP 1,
no_anchor_encoding ABL_ANCHOR 1 (mechanism_map.yaml: a partial lesson-attachment arm, its anchor-dependence path).

Checks, for each switch (test_clean_switches.py):
  - no-op bit-identity: the switch installed at its "on" value (every constant at world.py's default) gives a world
    bit-identical to the plain base, every array and the main stream, after build and after school days;
  - build-time scope: installed, the module's constants differ from a fresh import in exactly the switch's constants,
    and every one of them is owned by the switch's mechanism in mechanism_map.yaml (no shared or foreign constant).

SWITCHES is a pure literal: mechanism_map.py reads it by parsing this file (ablation_specs), never by running it.

    python3 clean_switches.py --check     # scope check of every switch against mechanism_map.yaml (no simulation)
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

SWITCHES = {
    "no_item_memory": {"mechanism": "item-memory", "set": {"MEM_FAST": 0.0, "MEM_DUR": 0.0},
                       "what": "item memory off: MEM_FAST and MEM_DUR 0 (no item term in the response logit)"},
    "no_lesson_attachment": {"mechanism": "lesson-attachment", "set": {"ENC_FLOOR": 1.0, "BETA_LAMBDA": 0.0},
                             "what": "lesson attachment off: every lesson encoded, every half-life KC_HALF"},
    "no_chunks": {"mechanism": "chunking", "set": {"DISC_H0": 0.0},
                  "what": "chunking off: no discovery of the chunked route"},
    "no_goals": {"mechanism": "goals-behaviour", "set": {"GOAL_SCALE_GB": 0.0},
                 "what": "goal effects on behaviour (GOAL_SCALE_GB 0: effort, skipping, optional practice, careless, harvest, "
                         "and since row 222 the explain gate (friends explain at EXPLAIN_RATE) and engagement's goal terms "
                         "(at their cohort mean); no ABL_GOALS patch)"},
    "no_forgetting": {"mechanism": "memory-forgetting", "set": {"NO_DECAY": 1},
                      "what": "component forgetting (NO_DECAY 1: decay_to leaves recall and familiarity unchanged)"},
    "no_teacher_refute": {"mechanism": "misconceptions", "set": {"REFUTE_TEACH": 0.0, "SC_REF": 0.0},
                          "what": "teachers' work on misconceptions (REFUTE_TEACH 0, SC_REF 0; discussion's refutation kept)"},
    "no_belonging": {"mechanism": "belonging-identity",
                     "set": {"BEL_SKIP": 0.0, "PROT_K": 0.0, "BS_TEACH": 0.0, "BS_PEER": 0.0, "BS_REC": 0.0,
                             "BS_STEREO": 0.0, "ABL_BELONGING": 1},
                     "what": "belonging and identity (appraisal sources incl. BS_STEREO 0, skip and protest 0; ABL_BELONGING 1: "
                             "identity at its cohort mean, engagement's belonging term at its mean)"},
    "no_misconceptions": {"mechanism": "misconceptions", "set": {"ABL_MIS": 1},
                          "what": "misconceptions (ABL_MIS 1: no fragment, none created, none answers a trap)"},
    "no_task_class": {"mechanism": "task-class-rich-tasks", "set": {"ABL_TASK_CLASS": 1},
                      "what": "task-class knowledge (ABL_TASK_CLASS 1: rich-task load unscaled by psi)"},
    "no_attribution": {"mechanism": "attribution-persistence",
                       "set": {"AB_BETA": 0.0, "AB_PAV": 0.0, "HELP_TAU": 0.0, "EFF_TAU": 0.0, "EXT_VAL": 0.0, "Q_AB": 0.0},
                       "what": "attribution consequences (Q_RUN, quitting after an error run, kept: it is not attribution)"},
    "no_peers": {"mechanism": "peer-help-networks", "set": {"PEER_SHARE": 0.0, "ABL_PEERS": 1},
                 "what": "peer help and friendship's appraisal input (PEER_SHARE 0, ABL_PEERS 1)"},
    # H4's extra arms (diag/h4_ablation_arms.py), rebuilt on main's switches (18 Nov 2026, branch post-flight2-fixes):
    "no_help_seeking": {"mechanism": "help-seeking-gaming", "set": {"HELP_PROP": 0.0},
                        "what": "help-seeking off (HELP_PROP 0: no hint, friend or teacher request); gaming kept"},
    "no_gaming": {"mechanism": "help-seeking-gaming", "set": {"GAME_BASE": -50.0},
                  "what": "gaming off (GAME_BASE -50: no gaming burst starts); help-seeking kept"},
    "no_error_run_quit": {"mechanism": "attribution-persistence", "set": {"Q_RUN": 0.0},
                          "what": "quitting after an error run off (Q_RUN 0), attribution's own consequences kept"},
    "belonging_frozen": {"mechanism": "belonging-identity", "set": {"RHO_APP": 0.0, "RHO_ID": 0.0},
                         "what": "appraisal and identity held at their entry values (RHO_APP, RHO_ID 0); belonging's "
                                 "consequences kept"},
    "no_identity_effort": {"mechanism": "effort-state", "set": {"IDC": 0.0},
                           "what": "effort-state's identity x difficulty channel off (IDC 0)"},
    # LearnerSim #472 (fingerprints, formal/supports/README.md §25): the leaderboard is read only in school_day's
    # optional-practice factor; with both terms 0 the board-on and board-off arms are identical (N2_overall, N2_bottom)
    # discrimination's own off state (24 Dec 2026): no_discrimination (consolidate.ABLATIONS, SIM_MAX 0) also sets the dissimilarity
    # that sequential attention reads (IL_D2, d2_dissim) to 1; this leaves similarity as drawn (checks/test_off_states.py)
    "no_confusion": {"mechanism": "discrimination", "set": {"ABL_CONFUSE": 1},
                     "what": "confusion between neighbouring components off (ABL_CONFUSE 1: nobody mistakes an uncued question for a "
                             "neighbour's, in practice or in a test; the draw is still made, discrimination still kept, similarity "
                             "and so sequential attention's term untouched)"},
    # 25 Dec 2026: discussion's null (no constant setting gives it) and capacity's growth, until then a literal
    "no_discussion": {"mechanism": "discussion-persuasion", "set": {"ABL_DISCUSS": 1},
                      "what": "discussion off (ABL_DISCUSS 1: pairs and a learner who meets a bare answer keep their first answers and "
                              "learn nothing; the draws are still made)"},
    "no_capacity_growth": {"mechanism": "age-development", "set": {"CAP_GROWTH": 0.0},
                           "what": "capacity's growth with age off (CAP_GROWTH 0: capacity is 3 + .8 b at every age)"},
    # goals and belonging with nothing left (25 Dec 2026): the older arms keep a cohort mean and, for goals, a draw of their own
    "no_goal_reads": {"mechanism": "goals-behaviour", "set": {"GOAL_SCALE_GB": 0.0, "ABL_GOALS_CUT": 1},
                      "what": "goals' effects on behaviour, on who explains and on engagement off (GOAL_SCALE_GB 0, ABL_GOALS_CUT 1: "
                              "every able friend explains, with no added draw; engagement has no goal term)"},
    "no_belonging_reads": {"mechanism": "belonging-identity",
                           "set": {"BEL_SKIP": 0.0, "PROT_K": 0.0, "BS_TEACH": 0.0, "BS_PEER": 0.0, "BS_REC": 0.0, "BS_STEREO": 0.0,
                                   "ABL_BELONGING_CUT": 1},
                           "what": "belonging and identity off (appraisal sources, skip and protest 0; ABL_BELONGING_CUT 1: identity 0 "
                                   "for everyone, so effort's identity term is 0; the class-climate pull is GOAL_CLIMATE for everyone; "
                                   "engagement has no belonging term)"},
    "no_board": {"mechanism": "peer-help-networks", "set": {"VIS_COST": 0.0, "VIS_PAP": 0.0},
                 "what": "the leaderboard's effect off (VIS_COST, VIS_PAP 0: optional practice ignores the board)"},
}


def install(name: str, W=None, on: bool = False):
    """Set the switch's constants on the world module (imported here if not given) and assert each took. on=True
    installs the switch at its 'on' value: every constant at its world.py default (the no-op test)."""
    if W is None:
        import world as W
    sw = SWITCHES[name]
    for k, v in sw["set"].items():
        assert hasattr(W, k), f"{name}: {k} is not a world constant"
        old = getattr(W, k)
        val = old if on else type(old)(v)
        setattr(W, k, val)
        assert getattr(W, k) == val, f"{name}: {k} did not take"
    return W


def owners(map_path: Path = HERE / "mechanism_map.yaml") -> dict:
    import yaml
    M = yaml.safe_load(map_path.read_text())
    return {k: (e.get("owner"), e.get("shared")) for k, e in M["constants"].items()}


def scope_problems(name: str, own: dict | None = None) -> list:
    """Static half of the scope check: each constant is owned (not shared) by the switch's mechanism."""
    own = own or owners()
    sw = SWITCHES[name]
    probs = []
    for k in sw["set"]:
        o, sh = own.get(k, (None, None))
        if o != sw["mechanism"]:
            probs.append(f"{name}: {k} is owned by {o}{' ' + str(sh) if sh else ''}, not {sw['mechanism']}")
    return probs


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv != ["--check"]:
        print(__doc__.strip().splitlines()[-1])
        return 2
    own = owners()
    probs = [p for n in SWITCHES for p in scope_problems(n, own)]
    for p in probs:
        print("FAIL " + p)
    if not probs:
        print(f"OK: {len(SWITCHES)} switches, every constant owned by its switch's mechanism")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
