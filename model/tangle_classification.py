"""
Tangle classification (4 Nov 2026; PLAYBOOK 5b, "Validation hierarchy"; follows graph_analysis.py section 2). The private
static graph (subsystems.py; 346 edges, one strongly connected component of 25 mechanisms) says which mechanism's
statements read what another's wrote. It does not say whether that read is a term in the reader's equation or plumbing,
nor whether it happens inside one step of the model or across a step boundary. This script answers both, edge by edge,
from the variables each edge carries and the code at those variables. Nothing is run; no corpus is read; nothing under
is read. Inputs: world.py (parsed with subsystems.Analyzer, imported only for its switch values),
mechanisms.yaml, constants.yaml, out/ledger/subsystems.json (the bus variables and the reference edge list, which the
rebuild must reproduce exactly), and the harness modules (patterns.py, open_tasks.py, explore_selfconcept.py) for the
exclusion targets.

**Routes.** subsystems.resolve() merges every def-use path between two tagged statements into one set of variables. Here
each path is kept apart as a *route*: the tagged producer statement, the untagged ("glue") statements it passes through,
each hop's variable, and the tagged reader. The union of the routes' variables reproduces subsystems.json's edges and
private variables exactly (checked at run time; the script stops otherwise). A route is *private* when it carries a
non-bus variable; only private routes are classified, since only they put an edge in the private graph.

**The step (world.py at its defaults; read by hand).** One school day, `school_day()`, in this order: decay_to (forgetting
to today, line 1798; TWO_STORE off, so no day_start/day_end) -> lessons (one lesson every DAYS_PER_COMP days) -> per taught
domain: skip and optional counts (goals, belonging, value, board), one effort draw `tau` per learner, then the slot loop:
choose -> attempt (one attempt per learner still practising) -> quit draw; then yesterday_acc, helplessness decay, the
state AR(1), intrinsic growth of theta, peak, chunk flags; every fifth day weekly_beliefs (self-concept, value_update,
goal states, adolescence, belonging), weekly_teaching, weekly_task and the engagement AR(1); day += 1. Within attempt():
item, elements (levels, unautomated elements), notice/familiarity/known/memory, effort, p_of (the response
probability), help seeking (peer help moves the helper's theta), hint, rapid guessing, component confusion
(discrimination increments wait for GUESS_NO_RETRIEVAL), trap readout and option elimination, gaming / careless /
harvesting / protest and attribution, response time, then learning (theta, spacing, last_prac, familiarity, span,
error correction, chunk discovery) and item stability; week counters. Harness calls between days: tests and probes
(test_score, answer_short, answer_kind, rich_score, practice_game), treatments (case_lesson, restudy, revise,
discuss_pairs, refutation_lesson), and the grade transitions (new_cycle, to_middle_school, start_adolescence).

**Axis 1, causal vs implementation.** A route is IMPLEMENTATION when (in this order):
  - *readout*: the reader's invocation is a test or probe (an entry in READOUT, or a helper invoked from one, found from
    the route's call-site hop); its value is returned to the harness and never written back into the world;
  - *stale local*: a local hop whose definition cannot reach the use (the name is reused later in the function, or
    redefined unconditionally between; subsystems.py's def-use is flow-insensitive, so it links every definition of `i`
    in attempt() to every use);
  - *index or selection*: the variable carries which learners, components, items or classes (IMPL_INDEX), not a value;
    subsystems.py already treats subscript slices this way, and this extends the rule to indices passed as arguments;
  - *shared equation*: producer and reader statements both carry both tags (two mechanisms co-own one formula, and the
    "edge" is one equation's lines read in order, including a statement that reads its own previous value);
  - *off at the defaults*: the route passes through a v8e2 / v8e4 / v8f function, all of which sit in the dead arm of a
    conditional expression (`x = v8e2_motive(...) if V8E2 else ...`) or return 0 when their switch is off (v8e4_es);
    subsystems.py evaluates `if` switches but not conditional expressions;
  - *constant helper*: the value is the return of a function of constants only (auto_at: min(AUTOMATED x role, .95));
  - *index or selection*: the variable carries which learners, components, items or classes (IMPL_INDEX), not a value,
    or the reader statement computes only such an index; subsystems.py already treats subscript slices this way, and
    this extends the rule to indices passed as arguments (w.cls, class membership, is read as an index here);
  - *pass-through*: the reader computes nothing (`return x`, `x = y`, `x = w.y.copy()`); its consumer is reached by the
    route's continuation;
  - *bookkeeping, logging, RNG plumbing or copying* (IMPL_BOOK): integration clocks, logs, counters only harnesses read,
    random generators passed as arguments, branch()'s deep-copy memo, apply_overrides.
Every other private route is CAUSAL. An edge is causal when at least one of its private routes is. Tagging is taken as
subsystems.py gives it (a statement belongs to every mechanism whose constants or equation lines it carries); where a
statement carries several tags, every tag is a producer. That over-tagging is the one classification not re-judged here.

**Axis 2, lagged vs same-step.** Each world-attribute hop (writer statement -> reader statement) is placed in the step:
each statement's position is its call chain from its entry (school_day for the step) as ((function, line), ...), a
helper taking every call site its route allows (local, parameter and return hops pin writer and reader to one
invocation, so each segment of the route between attribute hops is restricted to the entries all its statements share).
A hop is SAME-STEP when the writer runs before the reader in the same school day (in the same attempt when both sit
under one attempt call); LAGGED when the reader can only see the value from an earlier attempt (both under the slot
loop's attempt call, writer later in the function), day, week (writer in the weekly block), loop pass, or harness call
(writer or reader outside the step: a treatment, a grade transition). A hop that is both, at different call sites, is
BOTH. Local, parameter and return hops are same-call, except a local carried around a loop (lagged by one iteration). A
route is lagged if any hop is, both if any hop is both, else same-step; readout routes are timed as "sitting" and are not
used. An edge is causal same-step when a causal route is same-step or both, causal lagged when one is lagged or both.

**Recomputed.** Strongly connected components on (a) causal edges, (b) causal same-step edges (simultaneous loops: a cycle
that closes inside one step, which data at the step's grain cannot order, an identification problem), (c) causal lagged
edges (loops identified by timing). For (b), the fewest same-step causal edges whose conversion to lagged (the reader
takes last step's value) breaks every simultaneous loop: an exact minimum feedback arc set (graph_analysis.mfas_exact, the
linear-ordering integer programme), unweighted and weighted by the number of same-step causal routes, each cut edge with
the variables it carries and the modelling cost of the lag (MODEL_COST, read by hand; generic text where none is written).

**Two checks on what "simultaneous" means here.** (i) The same-step causal graph at statement level (producer statement
-> reader statement) must be acyclic, because sequential code only feeds forward within a call; a cycle there would be a
classification error (a stale local read as live). (ii) Each mechanism is split by the phase of the step its statements
run in (STEP_PHASES: forgetting, lesson, domain set-up, attempt up to its outcome y, attempt learning after it, day
close, weekly, and each harness entry), edges kept only forward in phase order, and the SCCs recomputed: what survives
is simultaneity inside one phase. The same-step graph is also recomputed with every state attribute read from the
start-of-step snapshot (synchronous update), leaving only routes inside one call.

**Exclusion targets.** For each mechanism, the world attributes only it writes at run time (or only it and one other;
subsystems.json `attributes`), plus the attempt-log columns and returns it alone produces (EXCLUSION, read by hand for
the mechanisms that write no attribute); whether any harness function reads the attribute (an `.attr` or log-column read
in patterns.py, open_tasks.py, explore_selfconcept.py); and the measurement facet that would give it a target of its
own (EXCLUSION). An output only one mechanism writes is an exclusion restriction: a target on it moves with that
mechanism and no other.

    python3 tangle_classification.py --export     out/ledger/tangle-classification.json, traces/tangle_classification.md
    python3 tangle_classification.py              print the summary only

Deterministic. Standard library, numpy, scipy, PyYAML.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import graph_analysis as GA  # noqa: E402
import subsystems as SS  # noqa: E402

OUT = HERE / "out" / "ledger" / "tangle-classification.json"
TRACE = HERE / "traces" / "tangle_classification.md"
HARNESS_FILES = ["patterns.py", "open_tasks.py", "explore_selfconcept.py"]
ROUTE_CAP = 4000

STEP_ROOT = "school_day"
# test and probe entries: their values go back to the harness and are never written into the world
READOUT = {"test_score", "answer_short", "answer_kind", "rich_score", "rich_contract", "practice_game", "logs",
           "probe_u", "intuitive_fires"}
# copying, configuration and initial state: never a modelling dependence
PLUMBING_FNS = {"branch", "apply_overrides", "build", "init_stores", "xfer_matrix"}
# The step's phase boundaries, found by statement text in the current world.py (code_anchors.statement_at), not by
# line numbers (5 Nov 2026, item phase-tagging-drift: line numbers drift on every edit to world.py).
import code_anchors as _CA  # noqa: E402

_SRC = SS.WORLD.read_text()
_wk = _CA.statement_at(_SRC, "school_day", "if w.day % 5 == 4:")
WEEKLY_LINES = _wk  # school_day: if w.day % 5 == 4: weekly_beliefs / weekly_teaching / weekly_task / engage
ATTEMPT_OUTCOME_LINE = _CA.statement_at(_SRC, "attempt", "y = (u_y < p_y) & ~miserr")[0]  # attempt(): the outcome
ATTEMPT_CALL_LINE = _CA.statement_at(_SRC, "school_day", "y = attempt(w, idx, d, k_short, e_comp")[0]  # slot loop
_forget = _CA.statement_at(_SRC, "school_day", "decay_to(w, calendar(w.day))")[0]
_lesson = _CA.statement_at(_SRC, "school_day", "lessons(w)")[0]
_setup = _CA.statement_at(_SRC, "school_day", "acc_today = np.zeros((n, N_DOMAINS))")[0]
_los = [0, _forget, _lesson, _setup, ATTEMPT_CALL_LINE, ATTEMPT_CALL_LINE + 1, _wk[0], _wk[1] + 1]
_names = ["P0 day start", "P0 forgetting", "P1 lesson", "P2 domain set-up", "P3 attempt: response", "P5 day close",
          "P6 weekly", "P7 day end"]
STEP_PHASES = [(lo, (_los[i + 1] - 1) if i + 1 < len(_los) else 99999, name)
               for i, (lo, name) in enumerate(zip(_los, _names))]

# Variables that carry which learners / components / items / classes / slots, not a value (read in world.py)
IMPL_INDEX = {
    "attempt:i", "attempt:k", "attempt:ir", "attempt:kr", "attempt:ii", "attempt:kk", "attempt:sub", "attempt:m",
    "attempt:comps", "attempt:e", "attempt:ai", "attempt:ak", "attempt:eb", "attempt:ek", "attempt:k_c", "attempt:kl",
    "attempt:pos", "attempt:k_for_rt", "attempt:fix", "attempt:far",
    "fires:i", "fires:k", "fires:j", "correct_error:i", "correct_error:k", "correct_error:c", "intuitive_fires:k",
    "answer_kind:k", "answer_short:k", "revise:k", "reason:k", "discuss_pairs:k", "_discussion_learning:k",
    "_discussion_learning:c", "_discussion_learning:up", "_discussion_learning:down",
    "test_score:k", "test_score:k1", "test_score:pool", "test_score:q_hi", "test_score:pos", "test_score:kl",
    "weekly_teaching:who", "weekly_teaching:k", "weekly_teaching:c", "make_friends:members", "make_friends:others",
    "make_friends:c", "make_friends:i_", "to_middle_school:n", "to_middle_school:n_cls", "to_middle_school:order",
    "elements:s", "elements:n", "elements:m", "elements:e", "elements:comps", "readiness:comps", "readiness:e",
    "choose:q", "choose:q_cur", "choose:k_short", "choose:e_comp", "choose:avail", "ret:choose", "choose:n",
    "space:i", "space:k", "space:ii", "space:kk", "space:new", "update_stability:idx", "update_stability:item",
    "mis_get:i", "mis_get:k", "mis_get:j", "mis_set:i", "mis_set:k", "mis_set:j", "mis_set:ctx", "mis_set:ok",
    "mis_which:i", "mis_which:k", "judged:idx", "judged:d", "goals:idx", "goals:d", "prior_z:idx", "prior_z:d",
    "effort:idx", "effort:d", "quit_chance:idx", "quit_chance:d", "value_units:idx", "value_units:d",
    "school_day:idx", "school_day:slot", "school_day:d", "school_day:failed", "school_day:own",
    "weekly_beliefs:m", "weekly_beliefs:c", "weekly_beliefs:ok", "weekly_beliefs:far", "weekly_beliefs:near",
    "weekly_belonging:T", "weekly_adolescence:T", "weekly_adolescence:has", "weekly_adolescence:some",
    "weekly_adolescence:fr", "board_chance:m", "board_chance:c", "summer_use:i", "summer_use:k", "summer_use:d",
    "summer_use:practised", "summer_use:k0", "lessons:ks", "lessons:q", "lessons:every", "lessons:h", "lessons:c",
    "lessons:k", "anchor_strength:ks", "anchor_strength:Mk", "rate:idx", "attribute:idx", "attribute:d", "attribute:ab",
    "attribute:ef", "attribute:ex", "attribute:fail", "case_lesson:idx", "case_lesson:k", "restudy:idx", "restudy:k",
    "readout:i", "readout:k", "readout:item", "item_eta:item", "short_item:k", "composite_item:e",
    "practice_game:m", "practice_game:partner", "practice_game:c",
    "ret:composite_item", "ret:short_item", "attempt:item", "answer_short:item", "answer_kind:item",
    "w.cls",  # class membership: which class (grouping), read as an index, as subsystems.py reads w.afford[w.cls]
}
# Switched off at world.py's defaults inside an expression (a conditional expression's dead arm, or a function that
# returns 0 when its switch is off: v8e4_es), which subsystems.py's switch evaluation cannot see
OFF_AT_DEFAULTS = re.compile(r"^(ret:)?(v8e2_|v8e4_es|v8f_|v8e_c)")
# Functions of constants only: their return carries no state
CONSTANT_FNS = {"ret:auto_at", "ret:obs_item_sd", "ret:obs_loga_sd", "ret:resp_sd", "ret:sc_group", "ret:xfer_matrix"}
# Integration clocks, logs and counters only harnesses read, RNG plumbing, copy memos (read in world.py)
IMPL_BOOK = {
    "w.decay_cal": "integration clock: the day forgetting was last applied up to; it splits one decay into pieces and "
                   "carries no modelling content (the same decay results however the interval is split)",
    "w.help_edges": "log of (helper, asker) pairs for the harness's network statistics; world.py reads it only in "
                    "branch()'s deep-copy memo",
    "w.weekly_ae": "log of last week's engagement and support for the harness",
    "w.attr_counts": "attribution counts, a log for the harness",
    "w.opt_wk": "weekly optional-practice log for the harness", "w.prac_day": "daily practice log for the harness",
    "w.quit_day": "daily quitting log for the harness", "w.opt_n": "optional-practice count, a harness log",
    "w.quit_days": "a harness log", "w.prac_days": "a harness log", "w.assigned": "a harness log",
    "w.skipped": "a harness log", "w.par_sup": "a harness log", "w.par_int": "a harness log",
    "w.rapid_n": "a harness log", "w.rapid_d": "a harness log", "w.chunk_day": "a harness log",
    "w.disc_n": "a harness log", "w.help_recv_year": "a harness log", "w.help_given_year": "a harness log",
    "w.opt_correct": "a harness log", "w.v8e2_le": "a calibration log", "w.v8e2_le_n": "a calibration log",
    "w.chunked": "chunk-formed flag: written in school_day and read only by rich_score / rich_contract (a readout) and "
                 "by its own update",
    "w.theta_last": "two-store bookkeeping (TWO_STORE off)", "w.sitting": "probe-sitting token",
    "make_friends:rng": "RNG plumbing: the generator passed in", "practice_game:rng": "RNG plumbing",
    "summer_use:rng": "RNG plumbing", "to_middle_school:r": "RNG plumbing: the transition's own generator", "w.su_done": "a once-only flag", "w.su_u": "a harness log", "w.su_n": "a harness log",
}

# Modelling cost of making a same-step edge read last step's value, by the variable that carries it (read by hand).
MODEL_COST = {
    "w.fam": "familiarity would enter today's recognition and forgetting from yesterday's practice only: a lesson's or "
             "an attempt's familiarity gain stops helping a multiple-choice answer later the same day (MC recognition "
             "lags a day; the within-day recognition boost on repeated items is lost)",
    "w.peak": "the forgetting floor (FLOOR_FRAC x peak) would use yesterday's peak: harmless (peak moves slowly and only "
              "upward; a gain made today cannot be forgotten today anyway)",
    "w.fam_peak": "familiarity's floor from yesterday's peak: harmless for the same reason as peak",
    "w.theta0": "theta0 is written only at a grade change (new_cycle): no cost",
    "w.last_prac": "time since last practice from yesterday's record: a component practised today would read one day "
                   "older in today's later attempts; anchor activation and spacing gaps shift by a day",
    "w.half": "today's lesson-set half-life would apply from tomorrow: forgetting is applied at the start of the next "
              "day anyway, so no cost at the defaults",
    "w.value": "value as of last week: already weekly; no cost",
    "w.beta": "self-concept as of last week: already weekly; no cost",
    "w.goal_state": "goal states as of last week: already weekly; no cost",
    "w.help_given": "peer-help counts from last week in belonging's peer term: no cost at a weekly grain",
    "w.help_recv": "as help_given",
    "w.state": "the daily state from yesterday: one day older in effort, small cost (half-life EFF_HALF days)",
    "w.engage": "engagement from last week: already weekly; no cost",
    "w.span": "transfer span from yesterday's attempts: a far item answered correctly widens notice from tomorrow only",
    "w.discrim": "discrimination increments would act from the next day: confusions within a day stop teaching the "
                 "same day's later attempts",
    "w.pK": "chunk route probability from yesterday: discovery acts from the next day",
    "w.prof": "chunk proficiency from yesterday",
    "w.stab": "item stability from yesterday: an item met twice in one day would read yesterday's stability",
    "w.rev_day": "as stab",
    "w.last_fail": "impasse flag from yesterday's composite attempt",
    "w.gaming": "gaming bursts counted per day instead of per attempt: the burst length unit changes",
    "w.helpless": "helplessness from yesterday's attributions: a failure attributed to ability lowers effort from the "
                  "next day, not the next attempt",
    "w.yesterday_acc": "already yesterday's: no cost",
    "w.psi": "task-class knowledge from last week: already weekly",
    "w.ident": "identity from last week: already weekly", "w.app_state": "already weekly", "w.tsup": "already weekly",
    "w.ae": "already weekly", "w.week_n": "week counters: already weekly", "w.week_correct": "already weekly",
}
COST_LOCAL = ("within one {unit} ({var}): a lag here needs a new state variable holding the previous {unit}'s value, "
              "a change to the model's equation that the model does not claim")

# Exclusion targets for mechanisms with no attribute of their own, and the facet that would supply a target (by hand).
EXCLUSION = {
    "age-development": ("onset (puberty onset; with theta_start, aut_offer)", "age-graded panel: the same measures at "
                        "two or more ages with pubertal status (onset), e.g. HSLS:09 base year and follow-up"),
    "attribution-persistence": ("helpless, last_attr, err_run (attribution after failure; quit_chance)",
                                "attribution items after a failure (ability / effort / external) and the persistence "
                                "that follows, per attempt: skill-builder quitting after an error run"),
    "belonging-identity": ("app_state, ident (appraisal and identity)", "belonging and identity survey scales over "
                           "weeks, with teacher support (tsup) as rated by the learner"),
    "chunking": ("pK, prof, disc, together (chunked route)", "response time on composite items against its components "
                 "practised together (the chunked route's RT_CHUNK floor), per learner over practice"),
    "cognitive-load": ("overload, n_un (attempt locals; rt via n_un)", "response time and accuracy by element "
                       "interactivity at fixed level: items differing only in unautomated elements"),
    "coupling": ("limit L = k_tilde + M theta (local / method)", "growth ceilings: gain against prerequisite level "
                 "with the component's own level held fixed"),
    "discrimination": ("discrim (component confusion)", "confusion errors: answering a neighbouring component's "
                       "procedure on an uncued item (item-level error coding)"),
    "discussion-persuasion": ("revise / discuss_pairs returns (answers after discussion)", "answers before and after "
                              "pair discussion with confidence (DeliData-shaped)"),
    "effort-state": ("state, engage (effort's AR terms)", "item response times within a sitting (rapid guessing) and "
                     "day-to-day effort variation in log data"),
    "familiarity-recognition": ("fam, fam_peak (shared with lessons)", "MC against CR accuracy on the same component "
                                "(recognition advantage), and lure choice"),
    "goals-behaviour": ("goal_state (shared with value-achievement and attribution)", "achievement-goal scales "
                        "(mastery / performance approach / avoidance) with skipping and optional practice"),
    "help-seeking-gaming": ("gaming (gaming bursts)", "hint requests and gaming-detector labels per attempt "
                            "(ASSISTments hint_count, bottom-out hints)"),
    "item-memory": ("stab, rev_day (item stability; written by response-and-within-task-learning's statements)",
                    "same-item repeats at known lags: recall against lag (Duolingo HLR, EdNet repeats)"),
    "known-state": ("known() return (the known-state mixture)", "slip rates at mastery: error rates on items far above "
                    "the learner's level"),
    "lesson-attachment": ("half set at a lesson (shared with spacing, memory-forgetting)", "lesson gain against "
                          "prior-knowledge anchors (pre-test on prerequisites, post-test on the lesson's component)"),
    "memory-forgetting": ("decay of theta between uses (shared state)", "accuracy after gaps of known length without "
                          "practice (summer loss; same-tag accuracy after gaps)"),
    "misconceptions": ("sc, prim (schema cue, fragment priority)", "option chosen on misconception distractors "
                       "(Eedi), persistence of a misconception after refutation"),
    "observation-measurement": ("test_score / answer_kind returns (measurement only)", "item responses with item "
                                "parameters (TIMSS / Eedi): the measurement model is its own target"),
    "option-elimination": ("miserr on the trap MC mask (attempt local)", "MC option choice on trap items with "
                           "elimination patterns (which wrong option)"),
    "parental-help": ("par_sup, par_int (logs) and the homework support code", "homework-help reports by parents with "
                      "practice accuracy at home vs school"),
    "peer-help-networks": ("friends, help edges", "who-helps-whom network data within classes (peer nomination)"),
    "response-and-within-task-learning": ("stab, rev_day; within-task gain", "first-attempt correctness and response "
                                          "time across repeated practice (learning curves)"),
    "self-concept-comparison": ("beta (shared with attribution)", "self-concept scales against class and cohort "
                                "standing (big-fish-little-pond: PISA MATHEFF by class context)"),
    "spacing": ("half (shared)", "retention after spaced vs massed schedules at fixed total practice"),
    "state-estimation": ("none in world.py (estimator.py)", "held-out next responses (forecast-observe-update)"),
    "summer-break": ("calendar's summer gap (schedule)", "pre/post summer test scores (summer loss) by use over summer"),
    "task-class-rich-tasks": ("psi (task-class knowledge)", "rich-task scores by task class against component "
                              "knowledge"),
    "transfer-span": ("span (shared with effort-state's tag)", "near vs far transfer items at fixed component "
                      "knowledge"),
    "value-achievement": ("value (shared)", "subjective task value scales over time with achievement (PISA / HSLS)"),
}


def load_yaml(p):
    import yaml
    return yaml.safe_load(p.open())


# ----------------------------------------------------------------------------------------------- static rebuild


def rebuild():
    import world  # noqa: E402  (switch values only)
    mechs = load_yaml(SS.MECH)["mechanisms"]
    C = {e["name"] for e in load_yaml(SS.CONSTANTS)["entries"]}
    const_names = C | {n for n in vars(world) if n.isupper()}
    an = SS.Analyzer(SS.WORLD.read_text(), world, const_names)
    stmts = an.run()
    SS.tag(stmts, an, mechs, None)
    return an, stmts, mechs


def fmtv(x):
    if x[0] == "world":
        return "w." + x[1]
    return f"{x[1]}:{x[2]}" if x[0] == "local" else f"ret:{x[1]}"


def routes(an, stmts):
    """Every def-use route between tagged statements, subsystems.resolve()'s semantics, kept apart."""
    params = an.params
    writers = defaultdict(list)
    for s in stmts:
        for v in s.writes:
            writers[v].append(s.id)
    memo = {}

    def up(var, seen):
        if seen and var in params:
            return []
        if var in seen:
            return []
        if var in memo and not (seen & memo[var][1]):
            return memo[var][0]
        seen2 = seen | {var}
        res, touched = [], set()
        for t in writers.get(var, ()):
            st = stmts[t]
            if not st.active:
                continue
            if st.tags:
                res.append(((fmtv(var), t),))
            elif not st.init:
                for rr in sorted(st.reads, key=repr):
                    if rr[0] == "stmt":
                        continue
                    if rr in seen2:
                        touched.add(rr)
                        continue
                    for rt in up(rr, seen2):
                        res.append(rt + ((fmtv(var), t),))
                        if len(res) > ROUTE_CAP:
                            break
        memo[var] = (res, touched | {var})
        return res

    out = []
    for s in stmts:
        if not s.tags or not s.active or s.init:
            continue
        for r in sorted(s.reads, key=repr):
            if r[0] == "world" and r[1] in SS.EXCLUDED_ATTRS:
                continue
            if r[0] == "stmt":
                st = stmts[r[1]]
                if st.tags:
                    rts = [((f"stmt@{st.line}", st.id),)]
                else:
                    rts = [rt + ((f"stmt@{st.line}", st.id),) for rr in sorted(st.reads, key=repr) if rr[0] != "stmt"
                           for rt in up(rr, frozenset())]
            else:
                rts = up(r, frozenset())
            for rt in rts:
                P = stmts[rt[0][1]]
                if P.init:
                    continue
                vs = [h[0] for h in rt if not h[0].startswith("stmt@")
                      and not (h[0].startswith("w.") and h[0][2:] in SS.EXCLUDED_ATTRS)]
                if not vs:
                    continue
                for a in sorted(P.tags):
                    for b in sorted(s.tags):
                        if a != b:
                            out.append({"a": a, "b": b, "reader": s.id, "hops": [h[1] for h in rt],
                                        "hopvars": [h[0] for h in rt], "vars": vs})
    return out


# ----------------------------------------------------------------------------------------------- code structure


class Structure:
    """Call sites, entries, positions in the step, and each statement's enclosing blocks (for reaching definitions)."""

    def __init__(self, an, stmts):
        self.an, self.stmts = an, stmts
        self.callsites = defaultdict(set)  # callee qualname -> {(caller qualname, line)}
        for s in stmts:
            if not s.active:
                continue
            for nm in s.calls:
                for q in an.by_name.get(nm, ()):
                    if q != s.fn:
                        self.callsites[q].add((s.fn, s.line))
        for q, (n, parent) in an.funcs.items():  # nested functions run inside their parent
            if parent in an.funcs and not self.callsites[q]:
                self.callsites[q].add((parent, n.lineno))
        self.roots = sorted(q for q in an.funcs if not self.callsites[q] and q in an.live)
        self._pos = {}
        self.chain = {}  # (fn, line) -> tuple of enclosing block keys
        self.loops = defaultdict(list)  # fn -> [(start, end)]
        for q, (n, _) in an.funcs.items():
            self._blocks(q, n.body, ())
        self.simple = {}
        for n in ast.walk(an.tree):
            if isinstance(n, (ast.Return, ast.Assign, ast.AugAssign, ast.Expr)):
                self.simple.setdefault(n.lineno, n)

    def _blocks(self, q, body, chain):
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            self.chain.setdefault((q, n.lineno), chain)
            if isinstance(n, (ast.If, ast.While)):
                self.chain.setdefault((q, n.test.lineno), chain)
                if isinstance(n, ast.While):
                    self.loops[q].append((n.lineno, n.end_lineno))
                self._blocks(q, n.body, chain + ((id(n), "body"),))
                self._blocks(q, n.orelse, chain + ((id(n), "else"),))
            elif isinstance(n, (ast.For, ast.AsyncFor)):
                self.loops[q].append((n.lineno, n.end_lineno))
                self._blocks(q, n.body, chain + ((id(n), "body"),))
                self._blocks(q, n.orelse, chain + ((id(n), "else"),))
            elif isinstance(n, (ast.With, ast.AsyncWith)):
                self._blocks(q, n.body, chain + ((id(n), "with"),))
            elif isinstance(n, ast.Try):
                for part, b in (("body", n.body), ("else", n.orelse), ("final", n.finalbody)):
                    self._blocks(q, b, chain + ((id(n), part),))
                for h in n.handlers:
                    self._blocks(q, h.body, chain + ((id(h), "handler"),))

    def positions(self, fn, depth=0):
        """{entry: [call chain ((fn, line), ...) from the entry down to fn's caller]}."""
        if fn in self._pos:
            return self._pos[fn]
        if depth > 12:
            return {}
        out = defaultdict(list)
        if fn in self.roots:
            out[fn].append(())
        for caller, line in sorted(self.callsites.get(fn, ())):
            for e, chains in self.positions(caller, depth + 1).items():
                for c in chains[:40]:
                    out[e].append(c + ((caller, line),))
        self._pos[fn] = dict(out)
        return self._pos[fn]

    def entries(self, fn):
        return set(self.positions(fn))

    def stmt_pos(self, sid, allowed=None):
        s = self.stmts[sid]
        res = []
        for e, chains in self.positions(s.fn).items():
            if allowed is not None and e not in allowed:
                continue
            for c in chains:
                res.append((e, c + ((s.fn, s.line),)))
        return res

    def passthrough(self, s):
        """The reader computes nothing: `return x`, `return x, y`, `x = y`, `x = w.y` or `x = y.copy()`."""
        n = self.simple.get(s.line)
        if n is None or s.pseudo:
            return False
        bare = lambda v: isinstance(v, (ast.Name, ast.Attribute)) or (
            isinstance(v, ast.Tuple) and all(isinstance(e, (ast.Name, ast.Attribute)) for e in v.elts)) or (
            isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr == "copy" and not v.args)
        if isinstance(n, ast.Return):
            return n.value is not None and bare(n.value)
        if isinstance(n, ast.Assign):
            return bare(n.value)
        return False

    def in_loop(self, fn, a, b):
        return any(lo <= a <= hi and lo <= b <= hi for lo, hi in self.loops.get(fn, ()))

    def local_hop(self, var_key, wid, rid):
        """'ok', 'loop' (carried around a loop) or 'stale' (the definition cannot reach the use)."""
        sw, sr = self.stmts[wid], self.stmts[rid]
        if sw.fn != sr.fn:  # a closure (p_of reads attempt's locals) or a parameter binding: not checked
            return "ok"
        fn = sw.fn
        lw, lr = sw.line, sr.line
        if lw >= lr and sw.id != sr.id:
            return "loop" if self.in_loop(fn, lw, lr) else "stale"
        cr = self.chain.get((fn, lr), ())
        for s in self.stmts:
            if s.fn != fn or s.id == sw.id or not s.active or var_key not in s.writes:
                continue
            if lw < s.line < lr:
                cd = self.chain.get((fn, s.line), ())
                if cr[:len(cd)] == cd:
                    return "stale"
        return "ok"


def key_of(v):
    if v.startswith("w."):
        return ("world", v[2:])
    if v.startswith("ret:"):
        return ("ret", v[4:])
    fn, nm = v.rsplit(":", 1)
    return ("local", fn, nm)


def is_readout_entry(e):
    return e.split(".")[0].split("@")[0] in READOUT or e in PLUMBING_FNS


def classify_route(r, st, stmts):
    """(axis1, reason, timing, boundary)."""
    hops, hv = r["hops"], r["hopvars"]
    seq = list(zip(hv, hops)) + [(None, r["reader"])]
    # segments: maximal runs joined by local / parameter / return hops share one invocation context
    segs, cur = [], [hops[0]]
    for i, (v, sid) in enumerate(seq[:-1]):
        nxt = seq[i + 1][1]
        if v.startswith("w.") or v.startswith("stmt@"):
            segs.append(cur)
            cur = [nxt]
        else:
            cur.append(nxt)
    segs.append(cur)
    seg_ent = []
    for sg in segs:
        es = None
        for sid in sg:
            e = st.entries(stmts[sid].fn)
            es = e if es is None else (es & e)
        if not es:
            es = set().union(*(st.entries(stmts[sid].fn) for sid in sg))
        seg_ent.append(es)
    seg_of = {}
    k = 0
    for i, (v, sid) in enumerate(seq):
        seg_of[i] = k
        if v is not None and (v.startswith("w.") or v.startswith("stmt@")):
            k += 1
    reader_ent = seg_ent[-1]
    pvars = r["private_vars"]
    P, Rd = stmts[hops[0]], stmts[r["reader"]]
    a, b = r["a"], r["b"]
    rw = {fmtv(x) for x in Rd.writes}
    # axis 1
    if reader_ent and all(is_readout_entry(e) for e in reader_ent):
        reason = "readout"
    elif {a, b} <= P.tags and {a, b} <= Rd.tags:
        reason = "shared equation"
    elif any(OFF_AT_DEFAULTS.match(v) for v in hv) or OFF_AT_DEFAULTS.match(Rd.fn):
        reason = "off at the defaults"
    elif any(v in CONSTANT_FNS for v in hv):
        reason = "constant helper"
    elif rw and all(v in IMPL_INDEX for v in rw):
        reason = "index or selection"
    elif st.passthrough(Rd):
        reason = "pass-through"
    else:
        reason = None
        for i, (v, sid) in enumerate(seq[:-1]):
            if v.startswith("w.") or v.startswith("stmt@"):
                continue
            kk = key_of(v)
            if kk[0] == "local" and st.local_hop(kk, sid, seq[i + 1][1]) == "stale":
                reason = "stale local"
                break
        if reason is None:
            if all(v in IMPL_INDEX for v in pvars):
                reason = "index or selection"
            elif all(v in IMPL_BOOK or v in IMPL_INDEX for v in pvars):
                reason = "bookkeeping"
            elif any(stmts[sid].fn.split(".")[0] in PLUMBING_FNS for sid in hops + [r["reader"]]):
                reason = "bookkeeping"
    axis1 = "implementation" if reason else "causal"
    # axis 2
    if reason == "readout":
        return axis1, reason, "sitting", "readout"
    status, bounds = [], []
    r["same_hops"] = []  # attribute (or guard) hops that are same-step at some call site: where a lag can be put
    for i, (v, sid) in enumerate(seq[:-1]):
        nxt = seq[i + 1][1]
        v0 = v
        if v.startswith("stmt@"):
            v = "w."  # a guard: same statement chain, timed like an attribute hop
        if not v.startswith("w."):
            kk = key_of(v)
            if kk[0] == "local" and st.local_hop(kk, sid, nxt) == "loop":
                status.append("lagged")
                bounds.append("loop pass" if stmts[sid].fn != STEP_ROOT else "attempt")
            continue
        Pw = st.stmt_pos(sid, seg_ent[seg_of[i]])
        Pr = st.stmt_pos(nxt, seg_ent[seg_of[i + 1]])
        kinds = set()
        for ew, cw in Pw:
            for er, cr in Pr:
                if ew != er:
                    kinds.add(("lagged", "harness call"))
                    continue
                if cw < cr:
                    kinds.add(("same", "same attempt" if (cw[:1] == cr[:1] == ((STEP_ROOT, ATTEMPT_CALL_LINE),))
                               else ("same day" if ew == STEP_ROOT else "same call")))
                else:
                    if ew != STEP_ROOT:
                        kinds.add(("lagged", "earlier call"))
                    elif cw[:1] == cr[:1] == ((STEP_ROOT, ATTEMPT_CALL_LINE),):
                        kinds.add(("lagged", "attempt"))
                    elif cw and cw[0][0] == STEP_ROOT and WEEKLY_LINES[0] <= cw[0][1] <= WEEKLY_LINES[1]:
                        kinds.add(("lagged", "week"))
                    else:
                        kinds.add(("lagged", "day"))
        if not kinds:
            continue
        ss = {k_[0] for k_ in kinds}
        if "same" in ss:
            r["same_hops"].append(v0 if v0.startswith("w.") else f"guard {v0} ({stmts[nxt].fn})")
        status.append("both" if len(ss) == 2 else ss.pop())
        bounds.append("/".join(sorted({k_[1] for k_ in kinds})))
    if "lagged" in status:
        timing = "lagged"
    elif "both" in status:
        timing = "both"
    else:
        timing = "same-step"
    if bounds:
        bd = "; ".join(sorted(set(bounds)))
    else:
        pos = st.stmt_pos(r["reader"], reader_ent)
        under = [c for _, c in pos if c[:1] == ((STEP_ROOT, ATTEMPT_CALL_LINE),)]
        bd = "same attempt" if pos and len(under) == len(pos) else ("same day" if any(e == STEP_ROOT for e, _ in pos)
                                                                     and len(under) == 0 else "same call")
    return axis1, reason, timing, bd


def phase(st, sid):
    """Where in the step a statement runs: the phase of school_day (and, inside attempt, before or after the attempt's
    outcome y at line ATTEMPT_OUTCOME_LINE), or the harness entry it runs under."""
    out = set()
    for e, c in st.stmt_pos(sid):
        if e != STEP_ROOT:
            out.add(f"H {e}")
            continue
        ln = c[0][1] if c else 0
        if ln == ATTEMPT_CALL_LINE and len(c) > 1:
            out.add("P3 attempt: response" if c[1][1] <= ATTEMPT_OUTCOME_LINE else "P4 attempt: learning")
        else:
            out.add(next(name for lo, hi, name in STEP_PHASES if lo <= ln <= hi))
    return out


# ----------------------------------------------------------------------------------------------- harness reads


def harness_reads():
    """World attributes a harness module references: `<name>.<attr>` on a world object (any name but a module)."""
    mods = {"np", "W", "O", "RSP", "math", "os", "sys", "json", "plt", "pd", "re", "ap", "args", "a", "yaml", "Path",
            "itertools", "collections", "random", "scipy", "stats", "time", "copy", "S", "P", "E"}
    attrs = set()
    for f in HARNESS_FILES:
        for n in ast.walk(ast.parse((HERE / f).read_text())):
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id not in mods:
                attrs.add(n.attr)
    return attrs, set()


# ----------------------------------------------------------------------------------------------- analysis


def analyse():
    an, stmts, mechs = rebuild()
    st = Structure(an, stmts)
    S = json.load(SS.OUT.open())
    bus = {v for b in S["buses"] for v in b["vars"]}
    R = routes(an, stmts)
    # check against subsystems.json
    E = defaultdict(set)
    for r in R:
        E[(r["a"], r["b"])] |= set(r["vars"])
    priv = {k: v - bus for k, v in E.items() if v - bus}
    ref = {(e["from"], e["to"]): e for e in S["edges_static"] if e["private"]}
    if set(priv) != set(ref) or len(E) != len(S["edges_static"]) or \
            any(sorted(priv[k])[:15] != ref[k]["private_vars"] for k in ref):
        sys.exit("route rebuild does not reproduce out/ledger/subsystems.json: regenerate it (subsystems.py --export)")
    for r in R:
        r["private_vars"] = sorted(set(r["vars"]) - bus)
    PR = [r for r in R if r["private_vars"]]
    rows = []
    for r in PR:
        a1, why, tm, bd = classify_route(r, st, stmts)
        s_r = stmts[r["reader"]]
        s_p = stmts[r["hops"][0]]
        rows.append({"from": r["a"], "to": r["b"], "axis1": a1, "reason": why, "timing": tm, "boundary": bd,
                     "producer": f"{s_p.fn}:{s_p.line}", "reader": f"{s_r.fn}:{s_r.line}",
                     "path": [f"{v}@{stmts[h].fn}:{stmts[h].line}" for v, h in zip(r["hopvars"], r["hops"])],
                     "private_vars": r["private_vars"], "same_hops": sorted(set(r.get("same_hops", []))),
                     "phase_from": sorted(phase(st, r["hops"][0])), "phase_to": sorted(phase(st, r["reader"]))})
    # dedupe identical rows
    seen, uniq = set(), []
    for x in rows:
        k_ = json.dumps(x, sort_keys=True)
        if k_ not in seen:
            seen.add(k_)
            uniq.append(x)
    rows = uniq
    by_edge = defaultdict(list)
    for x in rows:
        by_edge[(x["from"], x["to"])].append(x)
    edges = []
    for (a, b) in sorted(ref):
        rs = by_edge[(a, b)]
        causal = [x for x in rs if x["axis1"] == "causal"]
        same = [x for x in causal if x["timing"] in ("same-step", "both")]
        lag = [x for x in causal if x["timing"] in ("lagged", "both")]
        reasons = Counter(x["reason"] for x in rs if x["reason"])
        cv = sorted({v for x in causal for v in x["private_vars"]})
        edges.append({
            "from": a, "to": b, "weight": sum(1.0 if v.startswith("w.") else 0.5 for v in ref[(a, b)]["private_vars"]),
            "axis1": "causal" if causal else "implementation",
            "implementation_reason": None if causal else reasons.most_common(1)[0][0],
            "timing": (None if not causal else ("both" if same and lag else ("same-step" if same else "lagged"))),
            "routes": len(rs), "causal_routes": len(causal), "same_step_routes": len(same), "lagged_routes": len(lag),
            "reasons": dict(sorted(reasons.items())),
            "causal_vars": cv,
            "same_step_vars": sorted({v for x in same for v in x["private_vars"]}),
            "lagged_vars": sorted({v for x in lag for v in x["private_vars"]}),
            "boundaries": sorted({x["boundary"] for x in causal}),
            "example": (same or lag or rs)[0],
        })
    ids = sorted(m["id"] for m in mechs)
    E_c = {(e["from"], e["to"]) for e in edges if e["axis1"] == "causal"}
    E_s = {(e["from"], e["to"]) for e in edges if e["timing"] in ("same-step", "both")}
    E_l = {(e["from"], e["to"]) for e in edges if e["timing"] in ("lagged", "both")}
    E_p = set(ref)
    adj = lambda Es: {v: sorted({b for (a, b) in Es if a == v}) for v in ids}
    scc = lambda Es: [c for c in GA.tarjan(ids, adj(Es)) if len(c) > 1]
    comps = {"private": scc(E_p), "causal": scc(E_c), "causal_same_step": scc(E_s), "causal_lagged": scc(E_l)}
    # the same-step causal graph with each mechanism split by the phase of the step its statements run in
    PE = set()
    for x in rows:
        if x["axis1"] == "causal" and x["timing"] in ("same-step", "both"):
            for pf in x["phase_from"]:
                for pt in x["phase_to"]:
                    if pf.startswith("H") != pt.startswith("H") or (pf.startswith("H") and pf != pt):
                        continue
                    if pf.startswith("H") and is_readout_entry(pf[2:]):
                        continue  # a helper's readout call site: not a route into state
                    if not pf.startswith("H") and pf > pt:
                        continue  # a later phase cannot feed an earlier one within the step
                    PE.add((f"{x['from']} @ {pf}", f"{x['to']} @ {pt}"))
    pn = sorted({v for e_ in PE for v in e_})
    padj = {v: sorted({b_ for (a_, b_) in PE if a_ == v}) for v in pn}
    comps_phase = [c for c in GA.tarjan(pn, padj) if len(c) > 1]
    # statement level: in sequential code a same-step dependence runs forward, so this graph must be acyclic
    SE = {(x["producer"], x["reader"]) for x in rows if x["axis1"] == "causal" and x["timing"] == "same-step"
          and x["producer"] != x["reader"]}
    sn = sorted({v for e_ in SE for v in e_})
    stmt_cycles = [c for c in GA.tarjan(sn, {v: sorted({b_ for (a_, b_) in SE if a_ == v}) for v in sn}) if len(c) > 1]
    # every state attribute read from the start-of-step snapshot: only routes inside one call stay same-step
    LOC = {(x["from"], x["to"]) for x in rows if x["axis1"] == "causal" and x["timing"] in ("same-step", "both")
           and not x["same_hops"]}
    comps_local = scc(LOC)
    # minimum feedback arc set on the same-step causal graph
    fas = {}
    nroutes = {(e["from"], e["to"]): e["same_step_routes"] for e in edges}
    for label, wf in (("fewest_edges", lambda e: 1.0), ("weighted_by_same_step_routes", lambda e: float(nroutes[e]))):
        cut_all, tot = [], 0.0
        for c in comps["causal_same_step"]:
            Wc = {e: wf(e) for e in E_s if e[0] in c and e[1] in c}
            cut, w_, order, status = GA.mfas_exact(c, Wc)
            cut_all += cut
            tot += w_
        fas[label] = {"cut": sorted(cut_all), "n": len(cut_all), "weight": round(tot, 2)}
    # check that the cut breaks every simultaneous loop
    for label in fas:
        rest = E_s - set(fas[label]["cut"])
        fas[label]["sccs_after"] = scc(rest)
    emap = {(e["from"], e["to"]): e for e in edges}
    cut_rows = []
    for (a, b) in fas["fewest_edges"]["cut"]:
        e = emap[(a, b)]
        state = [v for v in e["same_step_vars"] if v.startswith("w.")]
        local = [v for v in e["same_step_vars"] if not v.startswith("w.")]
        snap = [x for x in by_edge[(a, b)] if x["axis1"] == "causal" and x["timing"] in ("same-step", "both")]
        only_state = all(x["same_hops"] for x in snap)
        costs = [f"{v}: {MODEL_COST.get(v, 'state read from the previous step instead of this one')}" for v in state]
        if local and not only_state:
            unit = "attempt" if any(b_.startswith("same attempt") for b_ in e["boundaries"]) else "call"
            costs.append(COST_LOCAL.format(unit=unit, var=", ".join(local[:4])))
        cut_rows.append({"from": a, "to": b, "same_step_vars": e["same_step_vars"], "boundaries": e["boundaries"],
                         "lag_by_state_snapshot_only": only_state, "example": e["example"], "cost": costs})
    # exclusion targets
    A = {a["attr"]: a for a in S["attributes"]}
    h_attrs, h_log = harness_reads()
    excl = []
    for i in ids:
        own = sorted(a for a, x in A.items() if x["written_by"] == [i])
        two = sorted(a for a, x in A.items() if len(x["written_by"]) == 2 and i in x["written_by"])
        excl.append({"mechanism": i,
                     "only_writer": [{"attr": a, "read_by_harness": a in h_attrs,
                                      "read_by_mechanisms": A[a]["read_by"]} for a in own],
                     "with_one_other": [{"attr": a, "other": [x for x in A[a]["written_by"] if x != i][0],
                                         "read_by_harness": a in h_attrs} for a in two],
                     "by_hand": EXCLUSION.get(i, ("", ""))[0], "facet": EXCLUSION.get(i, ("", ""))[1]})
    cnt = lambda pred: sum(1 for e in edges if pred(e))
    summary = {
        "private_edges": len(edges), "with_buses": len(S["edges_static"]),
        "causal": cnt(lambda e: e["axis1"] == "causal"),
        "implementation": cnt(lambda e: e["axis1"] == "implementation"),
        "implementation_reasons": dict(Counter(e["implementation_reason"] for e in edges
                                               if e["axis1"] == "implementation")),
        "causal_same_step_only": cnt(lambda e: e["timing"] == "same-step"),
        "causal_lagged_only": cnt(lambda e: e["timing"] == "lagged"),
        "causal_both": cnt(lambda e: e["timing"] == "both"),
        "routes_private": len(rows),
        "routes_by_class": dict(Counter(f"{x['axis1']}|{x['reason'] or x['timing']}" for x in rows)),
        "scc_sizes": {k: [len(c) for c in v] for k, v in comps.items()},
    }
    # the same counts on the full graph (buses included): every route, bus routes classified the same way
    allrows = []
    for r in R:
        r2 = dict(r)
        r2["private_vars"] = r["vars"]
        a1, why, tm, bd = classify_route(r2, st, stmts)
        allrows.append(((r["a"], r["b"]), a1, tm))
    fe = defaultdict(list)
    for k_, a1, tm in allrows:
        fe[k_].append((a1, tm))
    F_c = {k_ for k_, v in fe.items() if any(a == "causal" for a, _ in v)}
    F_s = {k_ for k_, v in fe.items() if any(a == "causal" and t in ("same-step", "both") for a, t in v)}
    F_l = {k_ for k_, v in fe.items() if any(a == "causal" and t in ("lagged", "both") for a, t in v)}
    summary["with_buses_counts"] = {"edges": len(fe), "causal": len(F_c), "causal_same_step": len(F_s),
                                    "causal_lagged": len(F_l),
                                    "scc_sizes": {"causal": [len(c) for c in scc(F_c)],
                                                  "causal_same_step": [len(c) for c in scc(F_s)],
                                                  "causal_lagged": [len(c) for c in scc(F_l)]}}
    fas_full = {}
    for c in scc(F_s):
        cut, w_, order, status = GA.mfas_exact(c, {e: 1.0 for e in F_s if e[0] in c and e[1] in c})
        fas_full.setdefault("cut", []).extend(cut)
    summary["with_buses_counts"]["same_step_fas_fewest"] = len(fas_full.get("cut", []))
    summary["statement_level_same_step_cycles"] = [len(c) for c in stmt_cycles]
    summary["after_state_snapshot"] = {"edges": len(LOC), "scc_sizes": [len(c) for c in comps_local]}
    summary["phase_split"] = {"nodes": len(pn), "edges": len(PE), "scc_sizes": [len(c) for c in comps_phase]}
    phase_fas = []
    for c in comps_phase:
        cut, w_, order, status = GA.mfas_exact(c, {e_: 1.0 for e_ in PE if e_[0] in c and e_[1] in c})
        phase_fas += cut
    return {"generated_by": "tangle_classification.py --export", "date": "2026-11-04",
            "phase_split": {"components": comps_phase, "fewest_cut": sorted(phase_fas)},
            "after_state_snapshot": {"components": comps_local}, "statement_level_cycles": stmt_cycles,
            "inputs": ["world.py", "mechanisms.yaml", "constants.yaml", "out/ledger/subsystems.json"] + HARNESS_FILES,
            "summary": summary, "components": comps, "feedback_arc_set_same_step": fas, "cut_edges": cut_rows,
            "edges": edges, "exclusion_targets": excl, "routes": rows,
            "full_graph_same_step_fas": sorted(fas_full.get("cut", []))}


def md(X):
    s = X["summary"]
    L = ["# Tangle classification", "",
         "Generated by `tangle_classification.py --export` (method in its docstring; full record "
         "out/ledger/tangle-classification.json). Static code at world.py's defaults; nothing was run.", "",
         f"Private edges {s['private_edges']} ({s['with_buses']} with buses). Causal {s['causal']}, implementation "
         f"{s['implementation']} {s['implementation_reasons']}. Of the causal: same-step only "
         f"{s['causal_same_step_only']}, lagged only {s['causal_lagged_only']}, both {s['causal_both']}.", "",
         f"With buses ({s['with_buses_counts']['edges']} edges, every route): causal "
         f"{s['with_buses_counts']['causal']}, causal same-step {s['with_buses_counts']['causal_same_step']}, causal "
         f"lagged {s['with_buses_counts']['causal_lagged']}; SCC sizes {s['with_buses_counts']['scc_sizes']}; fewest "
         f"same-step edges to lag to break every simultaneous loop {s['with_buses_counts']['same_step_fas_fewest']}.", "",
         f"Private routes classified: {s['routes_private']} {s['routes_by_class']}.", "",
         "## Strongly connected components (private graph)", ""]
    for k, v in X["components"].items():
        L.append(f"- **{k}**: sizes {[len(c) for c in v]}")
        for c in v:
            L.append(f"  - ({len(c)}) {', '.join(c)}")
    L += ["", "## Breaking the simultaneous loops", ""]
    for k, v in X["feedback_arc_set_same_step"].items():
        L.append(f"- {k}: cut {v['n']} edges (weight {v['weight']}); SCCs after: {[len(c) for c in v['sccs_after']]}")
    L += ["", f"Statement-level same-step cycles: {len(X['statement_level_cycles'])}. After reading every state "
          f"attribute from the start-of-step snapshot: SCCs {[len(c) for c in X['after_state_snapshot']['components']]}. "
          "Split by step phase:", ""]
    for c in X["phase_split"]["components"]:
        L.append(f"  - ({len(c)}) {', '.join(c)}")
    L += ["", f"Within-phase cut ({len(X['phase_split']['fewest_cut'])}): " +
          "; ".join(f"{a} -> {b}" for a, b in X["phase_split"]["fewest_cut"]), "",
          "Caveat: tagging is subsystems.py's; a statement carrying several tags makes each a producer.", ""]
    L += ["", "| cut (fewest) | same-step variables | boundary | snapshot lag enough | example route | cost of lagging |", "|---|---|---|---|---|---|"]
    for c in X["cut_edges"]:
        ex = c["example"]
        L.append(f"| {c['from']} -> {c['to']} | {', '.join(c['same_step_vars'])} | {'; '.join(c['boundaries'])} | "
                 f"{'yes' if c['lag_by_state_snapshot_only'] else 'no'} | {ex['producer']} -> {ex['reader']} | {' / '.join(c['cost'])} |")
    L += ["", "## Edges", "", "| edge | class | timing | causal vars | reasons (routes) |", "|---|---|---|---|---|"]
    for e in X["edges"]:
        L.append(f"| {e['from']} -> {e['to']} | {e['axis1']}{'' if e['axis1'] == 'causal' else ' (' + e['implementation_reason'] + ')'} | "
                 f"{e['timing'] or '-'} {'(' + '; '.join(e['boundaries']) + ')' if e['boundaries'] else ''} | "
                 f"{', '.join(e['causal_vars'][:6])} | {e['reasons']} ({e['routes']}) |")
    L += ["", "## Exclusion targets", "",
          "| mechanism | only it writes (harness reads?) | it and one other | by hand | facet that would supply a target |",
          "|---|---|---|---|---|"]
    for x in X["exclusion_targets"]:
        o = ", ".join(f"{y['attr']} ({'yes' if y['read_by_harness'] else 'no'})" for y in x["only_writer"]) or "-"
        t = ", ".join(f"{y['attr']} with {y['other']} ({'yes' if y['read_by_harness'] else 'no'})"
                      for y in x["with_one_other"]) or "-"
        L.append(f"| {x['mechanism']} | {o} | {t} | {x['by_hand']} | {x['facet']} |")
    return "\n".join(L) + "\n"


AUDIT = HERE / "out" / "audit" / "graph-analysis.md"
AUDIT_HEAD = "## 7. Tangle classification"


def audit_section(X):
    """Section 7 of out/audit/graph-analysis.md (graph_analysis.md() appends it from the JSON, and --export here
    replaces it in place, so neither script drops the other's part)."""
    s = X["summary"]
    wb = s["with_buses_counts"]
    fas = X["feedback_arc_set_same_step"]
    big = lambda k: max((len(c) for c in X["components"][k]), default=0)
    ph = s["phase_split"]
    snap = sum(c["lag_by_state_snapshot_only"] for c in X["cut_edges"])
    ex = X["exclusion_targets"]
    own_read = [x["mechanism"] for x in ex if any(y["read_by_harness"] for y in x["only_writer"])]
    own_unread = [x["mechanism"] for x in ex if x["only_writer"] and x["mechanism"] not in own_read]
    none_ = [x["mechanism"] for x in ex if not x["only_writer"]]
    L = [AUDIT_HEAD, "",
         "From `tangle_classification.py --export` (rules in its docstring; per-route record "
         "out/ledger/tangle-classification.json; tables traces/tangle_classification.md). Each private edge's def-use "
         "routes are rebuilt separately (their union reproduces subsystems.json exactly) and classified causal or "
         "implementation, then lagged or same-step against school_day's order.", "",
         f"- Private edges {s['private_edges']}: causal {s['causal']}, implementation {s['implementation']} "
         f"({', '.join(f'{k} {v}' for k, v in sorted(s['implementation_reasons'].items(), key=lambda kv: -kv[1]))}). "
         f"Of the {s['routes_private']} private routes, "
         f"{sum(v for k, v in s['routes_by_class'].items() if k.startswith('implementation'))} are implementation "
         f"(readouts {s['routes_by_class'].get('implementation|readout', 0)}, stale locals "
         f"{s['routes_by_class'].get('implementation|stale local', 0)}).",
         f"- Causal edges by timing: same-step only {s['causal_same_step_only']}, lagged only "
         f"{s['causal_lagged_only']}, both {s['causal_both']}. With buses ({wb['edges']} edges): causal "
         f"{wb['causal']}, same-step {wb['causal_same_step']}, lagged {wb['causal_lagged']}.",
         f"- SCCs: causal {big('causal')}; causal same-step {big('causal_same_step')} (simultaneous); causal lagged "
         f"{big('causal_lagged')} (identified by timing). With buses: {wb['scc_sizes']}.",
         f"- Breaking the simultaneous loops by lagging edges: {fas['fewest_edges']['n']} same-step edges at the "
         f"fewest ({fas['weighted_by_same_step_routes']['n']} weighted by routes); only {snap} of them are breakable by "
         f"reading a state attribute from the start-of-step snapshot, the rest are terms inside one attempt's (or one "
         f"weekly update's) equations, where a lag is a new state variable. Reading every state attribute from the "
         f"snapshot (synchronous update) leaves an SCC of {max((len(c) for c in X['after_state_snapshot']['components']), default=0)}.",
         f"- The statement-level same-step graph has {len(X['statement_level_cycles'])} cycles: every simultaneous "
         f"loop is an aggregation loop (a mechanism with statements both before and after another's in one step). "
         f"Splitting each mechanism by step phase leaves SCCs of {sorted(ph['scc_sizes'], reverse=True)} (largest: "
         f"inside the attempt up to its outcome, and the weekly belief update), cut by "
         f"{len(X['phase_split']['fewest_cut'])} within-phase edges.",
         f"- Exclusion targets: {len(own_read)} mechanisms write an attribute no other mechanism writes and a harness "
         f"reads ({', '.join(own_read)}); {len(own_unread)} write one no harness reads ({', '.join(own_unread)}); "
         f"{len(none_)} write none of their own ({', '.join(none_)}); facets per mechanism in the trace.",
         "- Caveat: tagging is subsystems.py's (constants and equation line ranges); a statement with several tags "
         "makes every tag a producer, and that is not re-judged here.", ""]
    return "\n".join(L) + "\n"


def write_audit(X):
    if not AUDIT.exists():
        return
    t = AUDIT.read_text()
    i = t.find(AUDIT_HEAD)
    if i >= 0:
        t = t[:i].rstrip("\n") + "\n"
    AUDIT.write_text(t.rstrip("\n") + "\n\n" + audit_section(X))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", action="store_true")
    a = ap.parse_args()
    X = analyse()
    print(json.dumps(X["summary"], indent=1))
    print("cut (fewest):", X["feedback_arc_set_same_step"]["fewest_edges"]["cut"])
    if a.export:
        OUT.write_text(json.dumps(X, indent=1, sort_keys=False) + "\n")
        TRACE.parent.mkdir(exist_ok=True)
        TRACE.write_text(md(X))
        write_audit(X)


if __name__ == "__main__":
    main()
