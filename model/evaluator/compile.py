"""
Design compiler v0 for the pattern/pack evaluator (roadmap 2026-11-11, sections 3, 4
and 9 use 3). A design spec (SPEC.md) in; a run plan for evaluate.py, a mapping table and the compile-time hole log out.
No simulator code is imported here: the plan is data, so the compiler can be tested without running anything.

What it does, field by field (levers.yaml is the source of truth for every mapping):
- Population. Each intake field (roadmap section 3: required, calibration, narrative, estimate) is looked up in
  levers.yaml `population`. A known value maps, maps approximately (the approximation is recorded) or is a hole. An
  unknown value takes the age band's default, is marked "assumed", and logs a DEFAULTED POPULATION FIELD hole. Ages or
  a subject outside the simulator's range (ages 8-11, school maths) log OUT-OF-RANGE and cap every output at level 0;
  the design is still run, its outputs are labelled extrapolation, and it reports its distance from the range per axis
  as an uncertainty field, `range_uncertainty` (fix-queue row 107; `range_distance`).
- Content and arms. Each phase's activity, schedule, order, assistance, mastery rule, hints, feedback, time budget,
  social features and timing are looked up in levers.yaml `levers`. A lever with status `hole` logs UNMAPPED LEVER; an
  approximated lever logs APPROXIMATED LEVER when levers.yaml gives it a hole entry. A principle named in a phase with
  no lever the evaluator can set logs UNMAPPED LEVER. An arm given only as a catalogue pattern
  (`catalogue: <name>`) expands each principle to levers.yaml `catalogue_defaults`; every default is an approximation.
- Worlds. Base, plus every world in levers.yaml `worlds` whose `for` names a lever the design uses (a lever set to a
  non-default value, or differing between arms). Broken, incomplete and over-broad ablations are kept with their status
  and log a BROKEN/OVER-BROAD ABLATION hole; a broken one is run but never counted in a range.
- Evidence levels. Read from levels.yaml (rows synth-* and mech-*; only `id` and `level` are read).
  An output's level is the lowest of: its synthetic-user row, its own mechanisms, and, for performance outputs, the
  mechanisms of the levers that differ between the arms being compared (the comparison level) or that the arm uses (the
  absolute level). Out of range caps both at 0. A requested output at level 0 or 1 logs WEAK MECHANISM; an output the
  model cannot produce logs MISSING OUTPUT.
- Code findings (levers.yaml `code_findings`) are logged as CODE DEFECT for every design whose levers touch them; a
  finding the evaluator works around (`workaround:`) is labelled "worked around in evaluator, fix belongs in world.py
  (main session)" in its remedy and in `worked_around`.
- `run: {product_safe: true}` runs every world with item memory off (clean_switches no_item_memory), because MEM_FAST
  and MEM_FAST_DAYS are dataset-derived from an unpublished study (constant-provenance audit, 12 Nov); runs and outputs
  go under `<design>-product-safe` and carry PRODUCT_SAFE_LABEL. The default (false) is the research configuration.

Use:
    python3 compile.py designs/a-spaced-retrieval.yaml          # print the plan's mapping table and holes
    python3 compile.py designs/a-spaced-retrieval.yaml --json   # the full plan
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import yaml

import dont_know as DK
import ignored as IG
import ran_instead as RI

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
LEVELS = HERE / "levels.yaml"

HOLE_TYPES = ("UNMAPPED LEVER", "APPROXIMATED LEVER", "DEFAULTED POPULATION FIELD", "WEAK MECHANISM",
              "BROKEN/OVER-BROAD ABLATION", "OUT-OF-RANGE", "MISSING OUTPUT", "CODE DEFECT")
REMEDY_CLASSES = ("study", "external data", "code fix", "out of scope")
UNKNOWN = (None, "", "unknown", "?")
ACTIVITIES = ("lesson", "retrieval", "problem_solving", "restudy", "worked_example", "mastery_check")
DEFAULT_LEVER_VALUES = {"order": "blocked", "hints": "on", "feedback": "immediate_correct", "format": "cr"}
FACT_CONTENT = ("word_lists", "verbal_facts")
# Where a design can start: (from this mean age, the start). ran_instead.py takes the ages that LearnerSim has from here and from world.py's age().
STARTS = ((None, {"year": 1, "day": 46, "targets_from": 2}), (9.5, {"year": 2, "day": 181, "targets_from": 5}))
FACT_START = {"year": 1, "day": 0}  # evaluate.run_facts: word lists start on the first simulated day, whatever the age
# Fix-queue row 57 (diag/vbc_57.patch, applied 16 Nov): log the order lever the fact engine never reads, so a contrast
# whose arms differ only in order reads NOT EXPRESSIBLE instead of a silent exactly-0. On by default; False is the
# code before the fix (checked: every plan identical to it with the flag off, and B9's arm records identical on/off).
R57_FACT_ORDER_HOLE = True
# Fix-queue row 196 (diag/row196_presentation.patch; default off = HEAD): a phase's `presentation` (integrated |
# split | split-1) is compiled onto its practice ops and maps principle `split-attention`; off, the field is ignored.
PRESENTATION_LEVER = False
PRODUCT_SAFE_LABEL = ("PRODUCT-SAFE RUN: item memory off in every world (clean_switches no_item_memory: MEM_FAST and "
                      "MEM_DUR 0), because MEM_FAST and MEM_FAST_DAYS are dataset-derived from an unpublished study "
                      "(out/audit/constant-provenance-2026-11-12.md, rank 1); outputs omit the item-memory mechanism")
WORKED_AROUND = "worked around in evaluator, fix belongs in world.py (main session)"  # = workarounds.WORKED_AROUND
FEEDBACK_TYPES = ("immediate_correct", "refutation", "explanation", "corrective", "epistemic", "feed_forward", "kr", "none")
# principle id (principles.yaml) -> evaluator lever keys that carry it; [] = no lever in the evaluator
PRINCIPLE_LEVERS = {
    "spacing": ["schedule"], "retrieval-practice": ["activity.retrieval"], "interleaving": ["order"],
    "worked-examples": ["activity.worked_example"], "fading": ["activity.fading"],
    "scaffolding": ["activity.worked_example", "hints"], "mastery-learning": ["mastery"],
    "feedback-type": ["feedback.none", "feedback.kr", "feedback.immediate_correct", "feedback.refutation",
                      "feedback.explanation", "feedback.corrective", "feedback.epistemic", "feedback.feed_forward"],
    "feedback-timing": ["feedback.immediate_correct", "feedback.delayed"], "competition-leaderboards": ["social.leaderboard"],
    "self-explanation": ["self_explanation"], "element-interactivity": ["content.element_interactivity"],
    "split-attention": [], "redundancy": [], "generation": [], "desirable-difficulties": [], "productive-failure": [],
    "elaboration": [], "dual-coding": [], "concrete-to-abstract": [], "goal-setting": [],
    "growth-mindset-messaging": [], "belonging": [], "choice-autonomy": [],
}
# features (principles.yaml pattern_features plus `timed`) -> lever keys
FEATURE_LEVERS = {"timed": "timed", "public_ranking": "social.leaderboard", "points_for_completion": "social.points_for_completion"}


# ------------------------------------------------------------------------------------------------ loading

def load_levers(path: Path = HERE / "levers.yaml") -> dict:
    with open(path) as fh:
        levers = yaml.safe_load(fh)
    DK.check(levers.get("research"))  # an entry whose numbers don't bear out its kind stops everything
    return levers


def load_levels(path: Path = LEVELS) -> dict:
    """id -> evidence level for the synthetic-user and mechanism rows (levels.yaml)."""
    with open(path) as fh:
        rows = yaml.safe_load(fh)["levels"]
    return {i: int(lvl) for i, lvl in rows.items() if i.startswith(("synth-", "mech-"))}


def load_spec(path) -> dict:
    with open(path) as fh:
        return yaml.safe_load(fh)


# ------------------------------------------------------------------------------------------------ holes

def hole(hid, htype, what, where, design, field, remedy_class, remedy, importance, **extra) -> dict:
    assert htype in HOLE_TYPES, htype
    assert remedy_class in REMEDY_CLASSES, remedy_class
    assert importance in (1, 2, 3), importance
    h = {"id": hid, "type": htype, "what": what, "where": where, "designs": [design], "field": field,
         "remedy_class": remedy_class, "remedy": remedy, "importance": importance}
    h.update(extra)
    h["scope"] = h.get("scope") or scope_of(h)
    return h


def remedy_text(spec: dict) -> str:
    """The remedy, led by the evaluator-side workaround label when levers.yaml records one."""
    if spec.get("workaround"):
        return f"{WORKED_AROUND.upper()} ({spec['workaround']}). {spec['remedy']}"
    return spec["remedy"]


def worked_around(spec: dict) -> dict:
    return {"worked_around": f"{WORKED_AROUND}: {spec['workaround']}"} if spec.get("workaround") else {}


class HoleLog:
    def __init__(self, design: str):
        self.design, self.items = design, {}

    def add(self, hid, htype, what, where, field, remedy_class, remedy, importance, **extra):
        if hid in self.items:  # one entry per gap per design; later fields are appended to `field`
            self.items[hid]["importance"] = max(self.items[hid]["importance"], importance)
            f = self.items[hid]["field"]
            if field not in f.split("; "):
                self.items[hid]["field"] = f + "; " + field
            return
        self.items[hid] = hole(hid, htype, what, where, self.design, field, remedy_class, remedy, importance, **extra)

    def add_spec(self, spec: dict, what: str, where: str, field: str):
        """Add from a levers.yaml hole entry {id, type, remedy_class, importance, remedy, workaround?}."""
        self.add(spec["id"], spec["type"], what, where, field, spec["remedy_class"], remedy_text(spec), spec["importance"],
                 **worked_around(spec))

    def list(self) -> list:
        for h in self.items.values():
            h.setdefault("scope", scope_of(h))
        return list(self.items.values())


# ------------------------------------------------------------------------------------------------ adapter boundary
# The ONLY place a design spec's population, content and arms are read. They are deliberately thin (the alignment
# checker's intake vocabulary plus a few dose fields) so specs for learner analysis, pack
# metadata and pattern artifacts, drafted outside this repository, can replace them: write an adapter that returns the same three dicts and nothing else in
# the compiler changes. Age band is a cohort property (one range for the whole population), never per learner.

def adapt(spec: dict) -> tuple[dict, dict, list]:
    """spec -> (population answers, content, arms) in the evaluator's own vocabulary (SPEC.md).

    Packs and patterns (a pattern is packs in a certain order). `packs: {id: {phases: [...]}}` defines each
    pack once, with session days relative to the pack's own start. An arm is either a single pack use or a pattern,
    `pattern: [{pack: id, start_day: d, advance_when: ...}, ...]`: an ordered list of pack uses with the timing between
    them. The adapter flattens a pattern into phases tagged with their pack, so pack-level levers (inside a pack) and
    pattern-level levers (order, gaps, progression rules) are told apart in the hole log. Arms given as plain phases
    (no packs) are read as one anonymous pack."""
    packs = spec.get("packs") or {}
    arms = []
    for arm in list(spec.get("arms") or []):
        arm = copy.deepcopy(arm)
        uses = arm.get("pattern") or ([{"pack": arm["pack"], "start_day": arm.get("start_day", 0)}] if arm.get("pack") else None)
        if uses:
            phases = []
            for use in uses:
                if use["pack"] not in packs:
                    raise ValueError(f"arm {arm['name']}: pack {use['pack']!r} is not defined under packs")
                off = int(use.get("start_day", 0))
                for ph in packs[use["pack"]]["phases"]:
                    ph = copy.deepcopy(ph)
                    ph["sessions"] = [off + int(d) for d in ph.get("sessions", [0])]
                    ph["name"] = f"{use['pack']}: {ph['name']}"
                    ph["pack"] = use["pack"]
                    phases.append(ph)
            arm["phases"] = phases
            arm["pattern_uses"] = uses
        arms.append(arm)
    return dict(spec.get("population") or {}), dict(spec.get("content") or {}), arms


def scope_of(h: dict) -> str:
    """Where a gap lives: pack (a lever inside one pack), pattern (order, gaps and progression between packs),
    population, output, world (the plausible-world ensemble) or code."""
    if h["type"] == "CODE DEFECT":
        return "code"
    if h["id"] in PATTERN_HOLES or h["id"].startswith("pattern-"):
        return "pattern"
    f = h["field"]
    for pre, sc in (("population", "population"), ("outputs", "output"), ("worlds", "world"), ("content", "pack")):
        if f.startswith(pre):
            return sc
    if h["type"] in ("OUT-OF-RANGE", "DEFAULTED POPULATION FIELD"):
        return "population"
    if h["type"] == "WEAK MECHANISM":
        return "output"
    if h["type"] == "BROKEN/OVER-BROAD ABLATION":
        return "world"
    return "pack"


PATTERN_HOLES = {"catalogue-defaults", "no-ablation:schedule"}


# ------------------------------------------------------------------------------------------------ helpers

def is_unknown(v) -> bool:
    return v in UNKNOWN


def age_band(ages) -> str | None:
    if is_unknown(ages):
        return None
    lo, hi = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    mid = (lo + hi) / 2
    if hi < 6:
        return "child_under_6"
    if mid < 12:
        return "child_6_11"
    if mid < 18:
        return "adolescent"
    if mid < 65:
        return "adult"
    return "older_adult"


# Fix-queue row 107 (17 Nov 2026): the interim rule for a design outside the calibrated range. Holes 26-27 used to end
# at "out of scope"; now each such design reports how far outside it lies, per axis, as an uncertainty field
# (plan["range_uncertainty"], carried into the aggregate and the report), beside the level-0 cap and the
# OUT-OF-RANGE hole. The distance grades the extrapolation; it is not converted into a widened interval, because no
# source sizes how far an age or a domain moves an output (the builds that would: fix-queue row 48 for age, an age
# within the grade and the sources' own ages; hole facts-paradigm-proxy, hole 34, for the domain). Domain tiers are a
# judgement, stated: 0 school maths (calibrated); 1 another school subject the world has a taught domain for
# (calibrated mainly on maths targets); 2 content run in the fact paradigm (item memory only, not validated for the
# content); 3 none of these (no domain the world has).
DOMAIN_TIER1 = ("science", "reading", "english", "literacy", "language arts", "verbal", "history", "social studies")
DOMAIN_TIERS = {0: "school maths (calibrated)",
                1: "another school subject with a taught domain in the world (calibrated mainly on maths targets)",
                2: "the fact paradigm (item memory only; not validated for this content)",
                3: "no domain the world has"}
RANGE_RULE = ("interim rule (fix-queue row 107): a design outside the calibrated range is run, capped at level 0, and "
              "reports its distance from the range per axis; the distance grades the extrapolation and is not converted "
              "into an interval (no source sizes it); builds that remove it: row 48 (age), hole facts-paradigm-proxy "
              "(domain)")


def range_distance(ages, subject, engine: str, PF: dict) -> dict:
    """Fix-queue row 107: how far a design lies outside the calibrated range, per axis (ages in years; domain as a
    tier). in_range is True only when both distances are 0."""
    lo, hi = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    a0, a1 = PF["age_years"]["in_range"]
    below, above = max(a0 - lo, 0), max(hi - a1, 0)
    span = hi - lo
    if span > 0:
        outside = max(min(hi, a0) - lo, 0) + max(hi - max(lo, a1), 0)
        share = min(outside / span, 1.0)
    else:
        share = 1.0 if (below or above) else 0.0
    mid = (lo + hi) / 2
    age = {"asked": [lo, hi], "calibrated": [a0, a1], "years_below": below, "years_above": above,
           "distance_years": max(below, above), "midpoint_distance_years": max(a0 - mid, mid - a1, 0),
           "share_of_ages_outside": round(share, 4)}
    age["text"] = ("inside the calibrated ages" if not (below or above) else
                   f"{age['distance_years']:g} years {'below' if below >= above else 'above'} the calibrated ages "
                   f"{a0}-{a1} at the far end, midpoint {age['midpoint_distance_years']:g} years out, "
                   f"{share:.0%} of the asked ages outside")
    s = str(subject or "").lower()
    if any(k in s for k in PF["subject"]["in_range"]):
        tier = 0
    elif engine == "facts":
        tier = 2
    elif any(k in s for k in DOMAIN_TIER1):
        tier = 1
    else:
        tier = 3
    dom = {"asked": subject, "tier": tier, "of": 3, "tier_label": DOMAIN_TIERS[tier]}
    dom["text"] = f"domain tier {tier} of 3: {DOMAIN_TIERS[tier]}"
    return {"rule": RANGE_RULE, "in_range": age["distance_years"] == 0 and tier == 0, "age": age, "domain": dom}


def as_list(x, n):
    """A per-session value: a scalar repeats; a list is used as given (its last value repeats if short)."""
    if isinstance(x, list):
        return [x[min(i, len(x) - 1)] for i in range(n)]
    return [x] * n


def expand_catalogue(arm: dict, levers: dict, principles_table: dict | None) -> tuple[dict, list]:
    """An arm given as {catalogue: name} -> phases built from catalogue_defaults. Returns (arm, defaulted keys)."""
    name = arm["catalogue"]
    if principles_table is None:
        principles_table = load_principles()
    ids = principles_table["catalogue_patterns"].get(name)
    if ids is None:
        raise ValueError(f"catalogue pattern {name!r} is not mapped in principles.yaml catalogue_patterns")
    defaults = levers["catalogue_defaults"]
    teach = {"name": "Study (catalogue default)", "activity": "lesson", "sessions": [0], "principles": []}
    practice = {"name": f"{name} (catalogue defaults)", "principles": list(ids), "activity": "retrieval",
                "sessions": [0], "attempts_per_skill": 3, "features": []}
    used = []
    for pid in ids:
        for k, v in (defaults.get(pid) or {}).items():
            if k == "features":
                practice["features"] = sorted(set(practice["features"]) | set(v))
            else:
                practice[k] = copy.deepcopy(v)
            used.append(f"{pid}->{k}={v}")
    used.append("attempts_per_skill=3 (no principle sets it)")
    out = dict(arm)
    out["phases"] = [teach, practice]
    return out, used


def load_principles() -> dict:
    with open(MODEL / "principles" / "principles.yaml") as fh:
        return yaml.safe_load(fh)


# ------------------------------------------------------------------------------------------------ compile

def compile_design(spec: dict, levers: dict | None = None, levels: dict | None = None,
                   principles_table: dict | None = None) -> dict:
    levers = levers or load_levers()
    levels = levels if levels is not None else load_levels()
    name = spec["name"]
    holes = HoleLog(name)
    mapping = []
    pop_in, content, arms_in = adapt(spec)
    LV, PF = levers["levers"], levers["population"]

    # ---- population
    band = age_band(pop_in.get("age_years"))
    out_of_range = []
    pop = {}
    assumed = []
    for field, fs in PF.items():
        v = pop_in.get(field)
        if isinstance(v, bool):
            v = "yes" if v else "no"
        if is_unknown(v) and "default" in fs:
            dv = (fs["default"] or {}).get(band or "child_6_11", "unknown")
            pop[field] = dv
            assumed.append({"field": field, "value": dv, "source": fs.get("default_source", "")})
            if "defaulted_hole" in fs and dv != "unknown":
                holes.add_spec(fs["defaulted_hole"], f"population.{field} unknown; defaulted to '{dv}' "
                               f"({fs.get('default_source', '')}), marked assumed", "evaluator/levers.yaml population",
                               f"population.{field}")
            elif "defaulted_hole" in fs:
                holes.add_spec(fs["defaulted_hole"], f"population.{field} unknown and has no default for this age band",
                               "evaluator/levers.yaml population", f"population.{field}")
            else:
                holes.add(f"default-{field.replace('_', '-')}", "DEFAULTED POPULATION FIELD",
                          f"population.{field} unknown; filled with '{dv}' ({fs.get('default_source', '')}); "
                          f"the simulator does not represent it, so the answer cannot move the prediction",
                          "evaluator/levers.yaml population", f"population.{field}", "external data",
                          "a sourced age-band distribution, and a channel in the model if the field is a measured moderator", 1)
            mapping.append({"field": f"population.{field}", "value": dv, "status": fs["status"], "assumed": True,
                            "how": fs.get("how", ""), "approximation": fs.get("approximation", "")})
            continue
        pop[field] = v
        if is_unknown(v):
            if fs["kind"] == "required":
                raise ValueError(f"required population field {field!r} is unknown (roadmap section 3: block, or ask for a range)")
            mapping.append({"field": f"population.{field}", "value": "unknown", "status": "not used",
                            "how": "narrative or estimate field unknown: no check run on it (roadmap section 3)"})
            continue
        mapping.append({"field": f"population.{field}", "value": v, "status": fs["status"], "how": fs.get("how", ""),
                        "approximation": fs.get("approximation", "")})
        hi = fs.get("hole_if")
        if hi and (("values" in hi and str(v) in [str(x) for x in hi["values"]])
                   or ("not_values" in hi and str(v) not in [str(x) for x in hi["not_values"]])):
            holes.add_spec(hi, f"population.{field} = {v}: {fs.get('approximation') or fs.get('how', '')}",
                           "evaluator/levers.yaml population", f"population.{field}")
    ages = pop_in.get("age_years")
    lo, hi_age = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    rng_lo, rng_hi = PF["age_years"]["in_range"]
    engine = "facts" if content.get("content_type") in FACT_CONTENT else "component"
    range_unc = range_distance(ages, pop_in.get("subject"), engine, PF)
    if lo < rng_lo or hi_age > rng_hi:
        out_of_range.append("age")
        holes.add_spec(PF["age_years"]["out_of_range_hole"],
                       f"ages {lo}-{hi_age} lie outside the simulator's calibrated range {rng_lo}-{rng_hi} "
                       f"({range_unc['age']['text']}; reported as range_uncertainty.age)",
                       "world.py age(); mechanisms.yaml age-development (level 1)", "population.age_years")
    subject = str(pop_in.get("subject", "")).lower()
    if not any(s in subject for s in PF["subject"]["in_range"]):
        out_of_range.append("domain")
        holes.add_spec(PF["subject"]["out_of_range_hole"], f"subject '{pop_in.get('subject')}' is not school maths "
                       f"({range_unc['domain']['text']}; reported as range_uncertainty.domain)",
                       "world.py domains (maths, science, verbal, history taught; chess, typing isolated)",
                       "population.subject")
    if engine == "facts":
        mapping.append({"field": "content.content_type", "value": content.get("content_type"), "status": "approximates",
                        "how": "word lists and verbal facts run in the fact paradigm (patterns._facts: recall from item "
                               "memory only, FSRS stability; a TYPING component's 20 items as facts)",
                        "approximation": "facts are not school maths components: no schedule-level spacing rule, no "
                                         "response time, no quitting, no affect"})
        holes.add("facts-paradigm-proxy", "APPROXIMATED LEVER",
                  "word-list content runs in the fact paradigm (item memory only): the schedule acts through FSRS "
                  "stability (item-memory), not the component spacing rule; nothing in it times, quits or feels",
                  "patterns.py _facts, _retrieve; world.py update_stability", "content.content_type", "code fix",
                  "a vocabulary/fact domain with response times, effort and quitting, calibrated on an open "
                  "spaced-repetition log (e.g. Duolingo half-life regression data) at the target ages", 2)
        orders = sorted({ph.get("order", "blocked") for a in (arms_in or []) for ph in (a.get("phases") or [])}
                        - {"blocked"}) if R57_FACT_ORDER_HOLE else []
        if orders:  # row 57: evaluate.run_facts never reads a phase's order
            holes.add("order-not-read-by-fact-engine", "UNMAPPED LEVER",
                      f"order {orders} set on a fact-engine design: run_facts runs every item in each round at one "
                      "calendar day and never reads a phase's order, so arms that differ only in order are the same run",
                      "evaluator/evaluate.py run_facts; patterns.py _facts", "arms.phases.order", "code fix",
                      "a contrast that differs only in order is not expressible here; an order lever needs a category "
                      "structure and time within a day in the fact paradigm, from a sourced mechanism (build queued: "
                      "fix-queue row 100)", 3)
        acts = sorted({ph.get("activity", "retrieval") for a in (arms_in or []) for ph in (a.get("phases") or [])}
                      - {"lesson", "retrieval", "problem_solving", "mastery_check", "restudy"})
        if acts:  # run_facts executes retrieval and restudy only; any other activity runs as retrieval
            holes.add("activity-not-read-by-fact-engine", "UNMAPPED LEVER",
                      f"activity {acts} set on a fact-engine design: run_facts runs it as graded retrieval with the "
                      "answer shown, so it is the retrieval arm", "evaluator/evaluate.py run_facts", "arms.phases.activity",
                      "code fix", "a sourced fact-paradigm rule for the activity (a worked example of a word pair has none)", 2)
    mean_age = (lo + hi_age) / 2
    start = dict([s for from_age, s in STARTS if from_age is None or mean_age >= from_age][-1])
    n_sk = int(content.get("skills", 2))
    if start["targets_from"] + n_sk > 8:
        raise ValueError(f"{n_sk} skills do not fit ahead of the curriculum in year {start['year']}")
    if n_sk > 3:
        holes.add("skills-cap", "APPROXIMATED LEVER", f"{n_sk} skills asked; the world's domain has 8 components",
                  "world.py PER_DOMAIN", "content.skills", "code fix", "a design-owned domain", 1)
    start["targets"] = list(range(start["targets_from"], start["targets_from"] + n_sk))
    start["window_school_days"] = 89 - 46 if start["year"] == 1 else 224 - 181
    mapping.append({"field": "population.age_years", "value": ages, "status": "maps" if not out_of_range else "out of range",
                    "how": f"design starts in year {start['year']} at school day {start['day']} (simulated age "
                           f"{8.5 + start['day'] / 180 + (0 if start['year'] == 1 else 0):.2f}); target maths components "
                           f"{start['targets']}, ahead of the taught position"})

    # population settings applied to the warm world
    psett = {"subset": "all", "above_factor": None, "below_factor": None}
    pa = pop.get("prior_attainment")
    if pa in ("novice", "advanced"):
        psett["subset"] = "bottom_third" if pa == "novice" else "top_third"
    cvg = pop.get("content_vs_grade")
    if cvg == "above":
        psett["above_factor"] = 0.6
        if is_unknown(pop_in.get("prior_attainment")):
            assumed.append({"field": "prior_attainment (on this content)", "value": "novice",
                            "source": "content above grade with prior attainment unanswered (the alignment checker's one "
                                      "derivation); in the simulator it is the above-grade knowledge scaling, and outputs "
                                      "stay on the whole class"})
    elif cvg == "below":
        psett["below_factor"] = 1.5
    if pop.get("prior_spread") == "narrow":
        psett["subset"] = "middle_half" if psett["subset"] == "all" else psett["subset"]
    unread = {f: v for f, v in psett.items() if (f == "subset" and v != "all") or (f != "subset" and v)}
    if engine == "facts" and unread:
        # Fix-queue row 252 (20 Nov): evaluate.run_facts reads every learner on fresh items and scales no maths
        # knowledge, so a population setting on a fact-engine design was silently dropped. It is now logged as a gap and
        # cleared from the plan, and run_facts refuses a plan that still carries one (refuse_population_settings).
        holes.add("population-settings-not-read-by-fact-engine", "UNMAPPED LEVER",
                  f"population settings {unread} (from prior_attainment, content_vs_grade or prior_spread) on a "
                  "fact-engine design: run_facts reads the whole class on items new to every learner and scales no "
                  "maths knowledge, so outputs are on everyone, not the subset asked for",
                  "evaluator/evaluate.py run_facts", "population.prior_attainment; population.content_vs_grade; "
                  "population.prior_spread", "code fix",
                  "a fact or vocabulary domain with learner-level prior knowledge of the items (hole facts-paradigm-proxy; "
                  "fix-queue row 107)", 2)
        psett = {"subset": "all", "above_factor": None, "below_factor": None}
    for k in ("content_vs_grade",):
        if cvg in ("above", "below") and engine != "facts":
            lv = LV["content.difficulty_vs_population"]
            holes.add_spec(lv["hole"], f"content {cvg} grade: {lv['approximation']}", lv["where"], "population.content_vs_grade")
            mapping.append({"field": "content.difficulty_vs_population", "value": cvg, "status": lv["status"],
                            "how": lv["how"], "approximation": lv["approximation"]})

    # ---- content
    fmt = content.get("format", "cr")
    if isinstance(fmt, list):
        fmt = fmt[0]
    for key, ckey in (("content.format", "format"), ("content.mc_options", "mc_options"),
                      ("content.items_per_skill", "items_per_skill"), ("content.element_interactivity", "element_interactivity"),
                      ("content.confusable", "content_confusable")):
        if ckey not in content:
            continue
        lv = LV[key]
        mapping.append({"field": key, "value": content[ckey], "status": lv["status"], "how": lv["how"],
                        "approximation": lv.get("approximation", "")})
        if ckey == "items_per_skill" and int(content[ckey]) != 20 and "hole" in lv:
            holes.add_spec(lv["hole"], f"items_per_skill {content[ckey]}: {lv['approximation']}", lv["where"], f"content.{ckey}")

    # ---- arms
    if not arms_in:
        raise ValueError("a design needs at least one arm")
    refs = [a["name"] for a in arms_in if a.get("reference")]
    reference = refs[0] if refs else arms_in[0]["name"]
    arms, arm_levers = [], {}
    for arm in arms_in:
        defaulted = []
        if "catalogue" in arm and not arm.get("phases"):
            arm, defaulted = expand_catalogue(arm, levers, principles_table)
            holes.add("catalogue-defaults", "APPROXIMATED LEVER",
                      f"arm '{arm['name']}' is the catalogue pattern '{arm['catalogue']}', which names principles, not a "
                      f"schedule or dose; defaults used: {'; '.join(defaulted)}",
                      "evaluator/levers.yaml catalogue_defaults", f"arms.{arm['name']}.catalogue", "study",
                      "give each catalogue pattern a default dose and schedule from its sources (or from existing "
                      "packs), so a pattern compiles without guessed parameters", 2)
        sessions, used = compile_arm(arm, engine, fmt, LV, holes, mapping, n_sk)
        arms.append({"name": arm["name"], "reference": arm["name"] == reference, "sessions": sessions,
                     "leaderboard": any(op.get("leaderboard") for s in sessions for op in s["ops"]),
                     "catalogue": arm.get("catalogue"), "defaulted": defaulted,
                     "checker_pattern": checker_pattern(arm)})
        arm_levers[arm["name"]] = used

    # pattern-level levers: order of packs, gaps between them, progression rules
    for a_in in arms_in:
        uses = a_in.get("pattern_uses") or []
        named = any("skills" in ph for ph in a_in.get("phases") or [])
        if len(uses) > 1 and not named:  # packs that name their skills carry phase_skills's own note instead
            mapping.append({"field": f"arms.{a_in['name']}.pattern", "value": " -> ".join(
                f"{u['pack']}@{u.get('start_day', 0)}" for u in uses), "status": "approximates",
                "how": "packs run in the given order on the same target skills; the gaps between pack starts are "
                       "the schedule lever (spacing between packs)",
                "approximation": "every pack works on the same target skills: a progression in which later packs teach "
                                 "new skills that build on earlier ones is not represented"})
            holes.add("pattern-skill-progression", "APPROXIMATED LEVER",
                      "a pattern's packs all act on the same target skills; a progression across skills (pack 2 teaches "
                      "what builds on pack 1) has no representation, because coupling within a domain is uniform "
                      "(no prerequisite order) and the evaluator gives a design one fixed set of targets",
                      "world.py M (uniform within domain); evaluator compile.py start.targets",
                      f"arms.{a_in['name']}.pattern", "code fix",
                      "per-pack target skills and a prerequisite-ordered coupling, calibrated on randomised order data "
                      "(knowledge-structure edges row: almost every edge is unknown from data)", 2, scope="pattern")
        for u in uses:
            if u.get("advance_when"):
                holes.add("pattern-progression-rule", "UNMAPPED LEVER",
                          f"pack use '{u['pack']}' advances when {u['advance_when']}: the evaluator runs pack uses at "
                          "fixed days, so a gate between packs (advance on mastery or completion) is ignored",
                          "evaluator evaluate.py run_arm (fixed session days)", f"arms.{a_in['name']}.pattern",
                          "code fix", "per-learner pack start days driven by the previous pack's outcome", 2,
                          scope="pattern")

    # population fields that matter only when the design uses a feature they moderate (roadmap section 3)
    feats = {f for a in arms for ph in a["checker_pattern"].get("phases", []) for f in ph.get("features", [])}
    feats |= {"public_ranking"} if any(a["leaderboard"] for a in arms) else set()
    for field, fs in PF.items():
        hf = fs.get("hole_if_features")
        if hf and feats & set(hf["features"]):
            holes.add_spec(hf, f"the design uses {', '.join(sorted(feats & set(hf['features'])))}, which population."
                           f"{field} moderates; {fs.get('how', '')}", "world.py (no state)", f"population.{field}")

    # levers used by any arm, and levers that differ from the reference
    all_used = {}
    for u in arm_levers.values():
        for k, v in u.items():
            all_used.setdefault(k, set()).add(v)
    differs = {a: sorted(k for k in set(arm_levers[a]) | set(arm_levers[reference])
                         if arm_levers[a].get(k) != arm_levers[reference].get(k)) for a in arm_levers if a != reference}
    active = {k for k, vs in all_used.items() if len(vs) > 1 or any(v != DEFAULT_LEVER_VALUES.get(k.split(".")[0]) for v in vs)}

    # code findings touched
    touched = set(all_used) | ({"content.difficulty_vs_population"} if cvg in ("above", "below") else set()) \
        | ({"checks"} if engine == "component" else set())
    for fid, cf in levers["code_findings"].items():
        if set(cf["touched_by"]) & touched:
            holes.add(fid, "CODE DEFECT", cf["what"], cf["where"], ", ".join(sorted(set(cf["touched_by"]) & touched)),
                      cf["remedy_class"], remedy_text(cf), cf["importance"], **worked_around(cf))

    # ---- checks
    checks = dict(spec.get("checks") or {})
    last = max(s["day"] for a in arms for s in a["sessions"])
    end_day = int(checks.get("end_day", last))
    if end_day < last:
        raise ValueError(f"checks.end_day {end_day} is before the last session (day {last})")
    delayed = [int(x) for x in checks.get("delayed_days", [7, 30])]
    if engine == "component":
        span_sd = int((end_day + 1) * 5 / 7) + 2
        if span_sd > start["window_school_days"]:
            raise ValueError(f"the design spans about {span_sd} school days; the window ahead of the curriculum is "
                             f"{start['window_school_days']}")
    horizon = pop.get("goal_horizon")
    decision_check = {"immediate": "immediate", "weeks": "delayed_7", "months": "delayed_30"}.get(horizon, "delayed_7")

    # ---- worlds
    worlds, not_for_part = ["base"], []  # not_for_part: versions read for the whole class only, left out because this design is about part of it
    W_ = levers["worlds"]
    also = (spec.get("run") or {}).get("also") or []  # versions run only when a design asks for them
    unknown = [w for w in also if not (W_.get(w) or {}).get("asked_for")] if isinstance(also, list) else [also]
    if also and engine == "facts":
        raise ValueError(f"run.also {also}: these versions change the rules for skills, and a word list has none of them")
    if unknown:
        raise ValueError(f"run.also {unknown}: not one of the versions a design can ask for ({', '.join(w for w, ws in W_.items() if ws.get('asked_for'))})")
    if engine == "facts":
        worlds += [w for w, ws in W_.items() if "facts" in ws.get("for", [])] + ["no_item_memory"]
    else:
        bears_on = active | content_levers(content)
        for w, ws in W_.items():
            if w == "base" or "facts" in ws.get("for", []):
                continue
            if ws.get("asked_for"):
                worlds += [w] if w in also else []
                continue
            if ws.get("whole_class") and psett["subset"] != "all" and set(ws["for"]) & bears_on:
                not_for_part.append(w)
                continue
            if set(ws.get("for", [])) & bears_on or ("content.difficulty_vs_population" in ws.get("for", []) and psett["above_factor"]):
                worlds.append(w)
    product_safe = bool((spec.get("run") or {}).get("product_safe", False))
    if product_safe:  # item memory is off in every world, so its own ablation world is the base
        worlds = [w for w in worlds if w != "no_item_memory"]
    for w in worlds:
        ws = W_[w]
        if ws.get("hole"):
            holes.add_spec(ws["hole"], f"world '{w}' ({ws['status']}): {ws['note']}", "consolidate.ABLATIONS / "
                           "out/audit/ablation-specs-2026-11-11.md", f"worlds.{w}")
        elif ws["status"] == "over-broad":
            holes.add(f"{w}-over-broad", "BROKEN/OVER-BROAD ABLATION", f"world '{w}' is over-broad: {ws['note']}",
                      "consolidate.ABLATIONS", f"worlds.{w}", "code fix", "split into one arm per path (ablation-specs)", 1)
    # levers with no relevant ablation at all
    for k in sorted(active):
        lv = LV.get(k)
        if lv and lv["status"] != "hole" and not lv.get("worlds"):
            holes.add(f"no-ablation:{k}", "BROKEN/OVER-BROAD ABLATION",
                      f"lever {k} rests on {', '.join(lv.get('mechanisms', [])) or 'no mechanism'}, and no ablation or "
                      f"sensitivity world bears on it, so its share of the prediction cannot be shown",
                      lv.get("where", ""), k, "code fix", "an ablation of its mechanism (ablation-specs section 1)", 1)

    # ---- outputs and levels
    oor = bool(out_of_range)
    requested = list(spec.get("outputs") or ["immediate", "delayed_7", "delayed_30", "time_on_task_min", "completion"])
    producible = set(levers["outputs"])
    if engine == "facts":
        producible = {"immediate", "delayed_7", "delayed_30", "practice_accuracy"}
    out_levels = {}
    for o in requested:
        if o in levers["missing_outputs"] or o not in producible:
            mo = levers["missing_outputs"].get(o, {"id": f"no-{o}-output", "remedy_class": "code fix", "importance": 2,
                                                   "remedy": "the fact paradigm has no response time, effort or quitting"})
            holes.add(mo["id"], "MISSING OUTPUT", f"output '{o}' was asked for and the simulator cannot produce it"
                      + (" in the fact paradigm" if o in levers["outputs"] else ""),
                      "world.py (no state for it)" if o not in levers["outputs"] else "patterns.py _facts",
                      f"outputs.{o}", mo["remedy_class"], mo["remedy"], mo["importance"])
            continue
        od = levers["outputs"][o]
        base_ids = ([f"synth-{od['synth'][6:]}"] if od.get("synth") else []) + [f"mech-{m}" for m in od["mechanisms"]]
        if engine == "facts":
            base_ids = ["synth-performance", "mech-item-memory"] + (["mech-memory-forgetting"] if o.startswith("delayed") else [])
        per_arm, comps = {}, {}
        for a in arms:
            ids = list(base_ids)
            if od.get("lever_dependent") and engine == "component":
                for k in arm_levers[a["name"]]:
                    ids += [f"mech-{m}" for m in (LV.get(k, {}).get("mechanisms") or [])]
            per_arm[a["name"]] = level_of(ids, levels, oor)
            if a["name"] != reference:
                cids = [i for i in base_ids if i != "mech-observation-measurement"]
                if od.get("lever_dependent") and engine == "component":
                    for k in differs[a["name"]]:
                        cids += [f"mech-{m}" for m in (LV.get(k, {}).get("mechanisms") or [])]
                comps[a["name"]] = level_of(cids, levels, oor)
        out_levels[o] = {"label": od["label"], "absolute": per_arm, "comparison": comps}
        weak = sorted({r for v in list(per_arm.values()) + list(comps.values()) for r, lvl in v["rests_on"].items() if lvl <= 1})
        if not oor:
            for row in weak:  # one gap per weak row, listing every output it caps
                holes.add(f"weak:{row}", "WEAK MECHANISM",
                          f"{row} (level {levels[row]}) caps the evidence level of outputs that rest on it",
                          "evaluator/levels.yaml", f"outputs.{o}", "study", weak_remedy([row]),
                          3 if o in ("immediate", decision_check, "completion") else 2)

    # ---- principles with no lever
    for a in arms:
        for ph in a["checker_pattern"].get("phases", []):
            for pid in ph.get("principles", []):
                if pid in PRINCIPLE_LEVERS and not PRINCIPLE_LEVERS[pid] and not (
                        PRESENTATION_LEVER and pid == "split-attention"):
                    holes.add(f"principle-no-lever:{pid}", "UNMAPPED LEVER",
                              f"principle '{pid}' is in the design but the evaluator has no lever for it",
                              "evaluator/compile.py PRINCIPLE_LEVERS; principles/principles.yaml", f"arms.{a['name']}.{ph['name']}",
                              "study", f"see principles.yaml '{pid}' (representation and not_represented_note)", 2)

    intake = checker_intake(pop_in, pop, content, arms)
    own = example_time(spec, engine)
    for op in (o for arm in arms for s in arm["sessions"] for o in s["ops"]) if own else ():
        if op.get("assist") and op["activity"] != "restudy" and not op.get("mastery"):
            op["example_time"] = own
    began, starts = (FACT_START, [FACT_START]) if engine == "facts" else (start, [s for _, s in STARTS])
    instead = RI.find(ages, pop_in.get("subject"), pop_in.get("setting"), engine, began, starts, maths=any(s in subject for s in PF["subject"]["in_range"]))
    left_out = IG.find(spec, PF, engine)  # fields nothing reads, a second try and a time limit that nothing keeps among them
    return {
        "design": name, "title": spec.get("title", name), "engine": engine, "start": start,
        "population": pop, "population_settings": psett, "assumed": assumed, "out_of_range": out_of_range,
        "range_uncertainty": range_unc,
        "arms": arms, "reference": reference, "levers_used": {a: dict(u) for a, u in arm_levers.items()},
        "levers_differing": differs, "levers_active": sorted(active),
        "checks": {"end_day": end_day, "delayed_days": delayed, "format": fmt,
                   "mc_options": int(content.get("mc_options", 4)), "decision_check": decision_check},
        "worlds": worlds, "not_for_part_of_class": not_for_part, "run": {"n_learners": int((spec.get("run") or {}).get("n_learners", 400)),
                                  "seeds": [int(s) for s in (spec.get("run") or {}).get("seeds", [0, 1, 2])],
                                  **({"example_time": own} if own else {})},
        "product_safe": product_safe, "run_id": name + (f"-example-time-{own:g}" if own else "") + ("-product-safe" if product_safe else ""),
        "product_safe_label": PRODUCT_SAFE_LABEL if product_safe else None,
        "outputs": out_levels, "requested_outputs": requested, "mapping": mapping, "intake": intake,
        "holes": holes.list(),
        **({"ignored": left_out} if left_out else {}),
        **({"ran_instead": instead} if instead else {}),
    }


def example_time(spec, engine):
    """run.example_time: how long a worked example takes, as a share of the time of solving the problem. None without it, and in word lists, where nothing takes time."""
    v = (spec.get("run") or {}).get("example_time")
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0.05 <= v <= 20:
        raise ValueError(f"run.example_time: {v!r} is not a share of a problem's time (0.05 to 20)")
    return float(v) if engine == "component" else None


def level_of(ids, levels, out_of_range) -> dict:
    rests = {}
    for i in dict.fromkeys(ids):
        if i not in levels:
            raise KeyError(f"{i} is not a row of evaluator/levels.yaml")
        rests[i] = levels[i]
    lvl = 0 if out_of_range else min(rests.values())
    return {"level": lvl, "rests_on": rests}


def weak_remedy(rows) -> str:
    key = {"mech-memory-forgetting": "a target separating memory-forgetting from spacing (flight 2 retention, half B)",
           "synth-completion": "refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1",
           "mech-response-and-within-task-learning": "an ablation and rivals (xes3g5m study)",
           "mech-observation-measurement": "an ablation; TIMSS G4 item-response study",
           "mech-cognitive-load": "an ablation and a human-coded reference",
           "mech-effort-state": "a firmer effort target and rivals",
           "mech-self-concept-comparison": "an ablation and a held-out row (TIMSS G4 I/E)",
           "synth-motivation": "value-achievement ablation and held-out row",
           "synth-belonging": "ECLS-K:2011 belonging items at grades 3-5 as a held-out row"}
    parts = [key[r] for r in rows if r in key]
    return "; ".join(parts) or "raise the named rows"


def content_levers(content) -> set:
    """What the design says about its content that decides which plausible worlds bear on it: skills that are easily confused, and demanding content (many parts to hold in mind at once). Neither changes a run."""
    return ({"content.confusable"} if content.get("content_confusable") in ("yes", True) else set()) \
        | ({"content.element_interactivity"} if str(content.get("element_interactivity")).lower() == "high" else set())


def phase_skills(ph, n_skills: int, engine: str, field: str) -> list | None:
    """The skills a phase names, numbered from 1 in the order of content.skills; None when it names none (it is then on every skill)."""
    if "skills" not in ph:
        return None
    s = ph["skills"]
    if engine != "component":
        raise ValueError(f"{field}: skills names skills, and a word list has none")
    if not isinstance(s, list) or not s or any(isinstance(k, bool) or not isinstance(k, int) for k in s):
        raise ValueError(f"{field}: skills {s!r} is not a list of skill numbers, such as [1] or [2, 3]")
    if len(set(s)) < len(s) or min(s) < 1 or max(s) > n_skills:
        raise ValueError(f"{field}: skills {s} must be different numbers from 1 to {n_skills} (content.skills)")
    return sorted(s)


def compile_arm(arm, engine, fmt, LV, holes: HoleLog, mapping, n_skills=2) -> tuple[list, dict]:
    """Phases -> sessions [{day, ops}]; returns (sessions, levers used {key: value})."""
    by_day: dict[int, list] = {}
    used = {}
    an = arm["name"]

    def use(key, value, field):
        used[key] = value
        lv = LV[key]
        if lv["status"] == "hole":
            holes.add_spec(lv["hole"], f"{key} = {value}: no lever in the simulator", lv.get("where", ""), field)
        elif lv.get("hole"):
            holes.add_spec(lv["hole"], f"{key}: {lv['approximation']}", lv.get("where", ""), field)
        mapping.append({"field": field, "value": value, "status": lv["status"], "how": lv.get("how", ""),
                        "approximation": lv.get("approximation", "")})

    for ph in arm["phases"]:
        field = f"arms.{an}.{ph['name']}"
        act = ph.get("activity", "retrieval")
        if act not in ACTIVITIES:
            raise ValueError(f"{field}: activity {act!r} not in {ACTIVITIES}")
        days = [int(d) for d in ph.get("sessions", [0])]
        named = phase_skills(ph, n_skills, engine, field)
        only = {} if named is None else {"skills": named}  # written into the plan only when named: any other plan is what it was
        if named is not None:
            use("phase_skills", f"skills {named} of {n_skills}", field + ".skills")
        if len(days) > 1:
            use("schedule", f"days {days}", field + ".sessions")
        feats = list(ph.get("features") or [])
        social = dict(ph.get("social") or {})
        if "public_ranking" in feats:
            social["leaderboard"] = True
        for f in feats:
            if f in FEATURE_LEVERS and FEATURE_LEVERS[f] != "social.leaderboard":
                use(FEATURE_LEVERS[f], True, field + f".features.{f}")
        if ph.get("self_explanation") or "self-explanation" in (ph.get("principles") or []):
            use("self_explanation", True, field)
        # said by the design and read by dont_know.py; no run changes
        easy, gap, chooser = ph.get("difficulty_order", "mixed"), ph.get("gap_minutes", 0), ph.get("sequencing_control")
        if easy not in ("mixed", "easy_first", "hard_first"):
            raise ValueError(f"{field}: difficulty_order {easy!r} not in (mixed, easy_first, hard_first)")
        if isinstance(gap, bool) or not isinstance(gap, (int, float)) or not 0 <= gap < 1440:
            raise ValueError(f"{field}: gap_minutes {gap!r} is not a number of minutes within a day")
        if chooser not in (None, "system", "teacher", "learner"):
            raise ValueError(f"{field}: sequencing_control {chooser!r} not in (system, teacher, learner)")
        if easy != "mixed":
            use("difficulty_order", easy, field + ".difficulty_order")
        if gap:
            use("gap_minutes", gap, field + ".gap_minutes")
        if chooser == "learner":
            use("learner_choice", chooser, field + ".sequencing_control")
        if social.get("leaderboard"):
            use("social.leaderboard", True, field + ".social.leaderboard")
        if social.get("peer_discussion"):
            use("social.peer_discussion", True, field + ".social.peer_discussion")
        if act == "lesson":
            if engine == "component":
                use("activity.lesson", "tell", field)
            for d in days:
                by_day.setdefault(d, []).append({"op": "lesson", **only})
            continue
        n = len(days)
        kind = {"problem_solving": "retrieval", "mastery_check": "retrieval"}.get(act, act)
        assist = as_list(ph.get("assist_share", 1.0 if act == "worked_example" else 0.0), n)
        if engine == "component":
            use(f"activity.{kind}", kind, field + ".activity")
            if any(a > 0 for a in assist):
                use("activity.worked_example", f"assist share {assist}", field + ".assist_share")
                if len(set(assist)) > 1:
                    use("activity.fading", f"assist share {assist}", field + ".assist_share")
        order = ph.get("order", "blocked")
        if engine == "component" and order != "blocked":
            use("order", order, field + ".order")
        hints = ph.get("hints", "on")
        if isinstance(hints, bool):
            hints = "on" if hints else "off"
        if engine == "component" and hints != "on":
            use("hints", hints, field + ".hints")
        fb = dict(ph.get("feedback") or {})
        ftype, ftime = fb.get("type", "immediate_correct"), fb.get("timing", "immediate")
        if ftime == "delayed":
            use("feedback.delayed", ftime, field + ".feedback.timing")
        if ftype not in FEEDBACK_TYPES:
            raise ValueError(f"{field}.feedback.type {ftype!r} not in ({', '.join(FEEDBACK_TYPES)})")
        if ftype == "none" or ftime == "none":
            use("feedback.none", "none", field + ".feedback")
        elif ftype != "immediate_correct":
            use(f"feedback.{ftype}", ftype, field + ".feedback.type")
        n_here = n_skills if named is None else len(named)
        slots = int(ph.get("attempts_per_skill", 6)) * n_here
        if engine == "component" and kind != "restudy" and (slots > 8 or ph.get("mastery")):
            use("session_length", f"up to {int(ph['mastery']['max_attempts']) * n_here if ph.get('mastery') else slots} "
                                  "attempts in one session", field + ".attempts_per_skill")
        mastery = ph.get("mastery")
        if mastery and engine == "component":
            use("mastery", f"{mastery}", field + ".mastery")
        pres = ph.get("presentation") if PRESENTATION_LEVER and engine == "component" else None
        if pres is not None:
            if pres not in ("integrated", "split", "split-1"):
                raise ValueError(f"{field}: presentation {pres!r} not in (integrated, split, split-1)")
            use("presentation", pres, field + ".presentation")
        budget = ph.get("time_budget_min")
        if budget and engine == "component":
            use("time_budget", f"{budget} min", field + ".time_budget_min")
        for i, d in enumerate(days):
            by_day.setdefault(d, []).append({
                "op": "practice", "activity": kind, "attempts_per_skill": int(ph.get("attempts_per_skill", 6)),
                "assist": float(assist[i]), "order": order, "hints": hints, "feedback": ftype if ftime != "none" else "none",
                "mastery": mastery, "budget_s": (float(budget) * 60 if budget else None), "fmt": fmt,
                "leaderboard": bool(social.get("leaderboard")), "phase": ph["name"],
                **({"presentation": pres} if pres is not None else {}), **only})
    sessions = [{"day": d, "ops": by_day[d]} for d in sorted(by_day)]
    if "phase_skills" in used and "session_length" not in used:  # phases that share out the skills can add up to a long day
        def most(op):
            each = op["mastery"]["max_attempts"] if op["mastery"] else op["attempts_per_skill"]
            return int(each) * len(op.get("skills") or range(n_skills))
        longest = max((sum(most(op) for op in s["ops"] if op["op"] == "practice" and op["activity"] != "restudy") for s in sessions), default=0)
        if longest > 8:
            use("session_length", f"up to {longest} attempts in one session, over its phases", f"arms.{an}.sessions")
    if any(op.get("leaderboard") for s in sessions for op in s["ops"]):
        for s in sessions:
            for op in s["ops"]:
                op["leaderboard"] = True  # the board is on for the arm's whole window
    return sessions, used


def checker_pattern(arm) -> dict:
    """The arm as the alignment checker's pattern (a catalogue arm arrives here already expanded, with its features)."""
    return {"name": arm["name"], "phases": [{"name": p["name"], "principles": list(p.get("principles") or []),
                                             "features": [f for f in (p.get("features") or []) if f != "timed"]
                                             + (["timed"] if "timed" in (p.get("features") or []) else [])}
                                            for p in arm["phases"]]}


INTAKE_PASS = ("setting", "subject", "language_of_instruction", "prior_attainment", "content_vs_grade",
               "delayed_checks_planned", "sequencing_control", "feedback_available", "ell_share", "cohort_size",
               "motivation_orientation", "task_interest", "stakes", "goal_horizon", "stereotype_threat_context",
               "anxiety", "self_efficacy", "reading_level", "prior_spread")


def checker_intake(pop_in, pop, content, arms) -> dict:
    """The alignment checker's intake (principles.yaml intake_fields). The designer's own answers, not the
    evaluator's defaults: the checker asks about unknowns instead of guessing them."""
    out = {"age_band": age_band(pop_in.get("age_years"))}
    for f in INTAKE_PASS:
        v = pop_in.get(f, "unknown")
        out[f] = "unknown" if is_unknown(v) else (("yes" if v else "no") if isinstance(v, bool) else v)
    for f in ("content_type", "content_confusable", "element_interactivity"):
        v = content.get(f, "unknown")
        out[f] = ("yes" if v else "no") if isinstance(v, bool) else v
    span = max(s["day"] for a in arms for s in a["sessions"])
    out["time_available"] = "single_session" if span == 0 else ("weeks" if span <= 60 else "months")
    return out


# ------------------------------------------------------------------------------------------------ main

def as_text(plan: dict) -> str:
    L = [*([RI.text(plan["ran_instead"])] if plan.get("ran_instead") else []),
         f"Design: {plan['title']} ({plan['design']}); engine {plan['engine']}; reference arm {plan['reference']}",
         f"Start: year {plan['start']['year']}, school day {plan['start']['day']}, target maths components "
         f"{plan['start']['targets']}" if plan["engine"] == "component" else "Start: fact paradigm",
         f"Worlds ({len(plan['worlds'])}): {', '.join(plan['worlds'])}",
         f"Out of range: {', '.join(plan['out_of_range']) or 'no'}"
         + ("" if plan["range_uncertainty"]["in_range"] else
            f" (age: {plan['range_uncertainty']['age']['text']}; {plan['range_uncertainty']['domain']['text']})"),
         "", *([IG.TITLE.upper(), *IG.lines(plan["ignored"]), ""] if plan.get("ignored") else []), "MAPPING"]
    for m in plan["mapping"]:
        a = " [assumed]" if m.get("assumed") else ""
        L.append(f"- {m['field']} = {m['value']}{a}: {m['status']}. {m.get('how', '')}"
                 + (f" APPROX: {m['approximation']}" if m.get("approximation") else ""))
    L += ["", f"HOLES ({len(plan['holes'])})"]
    for h in plan["holes"]:
        L.append(f"- [{h['type']}] {h['id']}: {h['what']} -> {h['remedy_class']}: {h['remedy']}")
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("spec")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    plan = compile_design(load_spec(a.spec))
    print(json.dumps(plan, indent=1, default=str) if a.json else as_text(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
