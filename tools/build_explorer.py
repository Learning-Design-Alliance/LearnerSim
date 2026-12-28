#!/usr/bin/env python3
"""Build the model explorer: one static page (site/explorer.html) showing LearnerSim's mechanisms, targets and sources.

The page carries all of its data inline and fetches nothing, so it works opened as a local file and served by GitHub
Pages alike. Everything on it is read from this repository's own registries; nothing is inferred or filled in, and a
field a registry does not hold is shown as "not recorded".

Inputs (read only):
    model/mechanisms.yaml       the mechanism records (claim, equation, sources and read levels, rivals, conditions,
                                rung, rung evidence and blockers, next step, isolation block and boundary inputs)
    model/mechanism_map.yaml    which mechanism owns each world.py function (for the graph's arrows)
    model/code_anchors.yaml     each mechanism's code spans, resolved against model/world.py (code_anchors.resolve)
    model/world.py              read for the anchors and, with `ast`, for the world attributes each function writes
    model/constants.yaml        value, role and source read level of each constant
    model/targets*.yaml         the target registry, through targets_files.load()
    model/PLAYBOOK.md           the rung ladder's names and meanings (its "| C0 | Stated | ..." table)
    model/flight.yaml           the subsystems (name, what each does, members)
    model/subsystems.py         the phase split (with tangle_classification.py, graph_analysis.py and the files they
                                read: world.py, mechanisms.yaml, constants.yaml, targets, discrimination-v2/result-fixed.json)
    model/diag/out/final-calibration/stage-c.md     the tuned rows' values on the final base (B1), stage C
    model/out/discrimination-v2/heldout-v4.json     the held-out read on the final base (Amendment 4)
    contributing/open-issues.json                   the open issue list (tools/issue_list.py)
    decisions/D*.md             the decision log
    site/wiki-links.json        the learning-wiki lookup (below)

The graph. Mechanisms are grouped by their isolation block (mechanisms.yaml `isolation.block`). An arrow A -> B means
B's record lists a boundary input that A produces: `ret:f` or `locals of f()` where mechanism_map.yaml assigns f to A,
or `w.<attr>` where a function assigned to A writes that attribute (found with `ast`). Boundary inputs are what a
mechanism reads from outside its own block, so arrows inside a block are not drawn; buses (`bus: ...`) are shared by
many mechanisms and are listed on each record, not drawn.

How learning is modelled. The big-picture view: one learner meets one task in one context, is observed through an
instrument, and changes. The picture's parts and steps are written here (DIAGRAM_PARTS, DIAGRAM_STEPS) and name the
mechanism records behind each; the build fails if a record is in no part or no step, or if a part or step names a
record that does not exist, so a new record cannot be left off the picture. A part's colour is the weakest support
tier among its records that run by default (mechanisms.yaml `certainty.support.tier`; a record whose current form
begins "off" is listed but not counted), so the colours follow the registry.

Subsystems and phases. Subsystems are model/flight.yaml's `subsystems` (name, what it does, members), with the
records it assigns to none in a last group. Connections and phases come from subsystems.py's phase split, computed
here at build time (subsystems.build(), then phase_split() reading that result from a temporary file) rather than
read from out/ledger/subsystems-phase.json: that file and the subsystems.json it needs are generated, 2 MB and never
committed, so reading them would make the page depend on whatever run last wrote them. A connection A -> B is a
causal route the phase split found from code: a value A writes that B reads, in the same step or lagged. A phase is
the step phase of school_day a mechanism's statements run in (P0-P6), or an entry outside the school day.

V1 results. A held-out target's result is the held-out read on the final base (heldout-v4.json). A tuned target's
result is its B1 value in stage C of the final calibration, compared here with the band stage C prints beside it.
Every other target reads "not read".

learning-wiki. `--wiki PATH` (or the LEARNING_WIKI environment variable) reads a learning-wiki checkout and writes
site/wiki-links.json: the wiki commit, and only the resulting URLs: for each DOI this repository cites, the wiki claim
pages and observation records that cite it; for each `wiki:` reference, its target; and for each mechanism whose id
or alias is exactly a principle, element or theory id, that page. Without a checkout the committed lookup is used, so
the build and --check need no wiki (CI has none). The checkout must be clean, so that its commit names its content.

    python3 tools/build_explorer.py                 write site/explorer.html
    python3 tools/build_explorer.py --wiki ../learning-wiki   refresh site/wiki-links.json, then write the page
    python3 tools/build_explorer.py --check         exit 1 if the committed page (and, with --wiki, the lookup)
                                                    differs from a fresh build

Deterministic: registry order, sorted keys, no dates; inputs identified by SHA-256. Standard library, PyYAML, and
what subsystems.py needs (model/requirements.txt). A build takes about 20 seconds, most of it the phase split.
Reads no data and nothing unpublished.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
import code_anchors  # noqa: E402
import constants_registry  # noqa: E402
import plain_names  # noqa: E402
import targets_files  # noqa: E402
sys.path.insert(0, str(ROOT / "checks"))
import sealed_keys  # noqa: E402
sys.path.insert(0, str(ROOT / "tools" / "site"))
import lda  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
import issue_list  # noqa: E402

SITE = ROOT / "site"
OUT = SITE / "explorer.html"  # site/index.html is the hand-written landing page
WIKI_LINKS = SITE / "wiki-links.json"
TEMPLATE = Path(__file__).resolve().parent / "explorer_template.html"
STAGE_C = MODEL / "diag" / "out" / "final-calibration" / "stage-c.md"
HELDOUT = MODEL / "out" / "discrimination-v2" / "heldout-v4.json"
ISSUES = ROOT / "contributing" / "open-issues.json"
DECISIONS = ROOT / "decisions"
PLAYBOOK = MODEL / "PLAYBOOK.md"
REPO = "https://github.com/Learning-Design-Alliance/LearnerSim"
BLOB = REPO + "/blob/main/"
WIKI_REPO_BLOB = "https://github.com/Learning-Design-Alliance/learning-wiki/blob/main/"
MAX_PAGE = 1_000_000  # tools/namecheck.py's size limit
FLIGHT = MODEL / "flight.yaml"
PHASE_INPUTS = [MODEL / "subsystems.py", MODEL / "tangle_classification.py", MODEL / "graph_analysis.py",
                MODEL / "out" / "discrimination-v2" / "result-fixed.json"]

# The big-picture diagram. Each part of the picture names the mechanism records it stands for; every record is in at
# least one part (build_diagram() checks it). Parts: the learner's three layers (knowledge, self-beliefs and values,
# state that day), traits and home, the body, the context, the task, the instrument, the estimate, the claims.
DIAGRAM_PARTS = {
    "plane-know": ["coupling", "known-state", "misconceptions", "memory-forgetting", "spacing", "item-memory",
                   "lesson-attachment", "transfer-span", "discrimination", "chunking"],
    "plane-belief": ["self-concept-comparison", "value-achievement", "belonging-identity", "goals-behaviour",
                     "attribution-persistence"],
    "plane-today": ["effort-state"],
    "traits": ["parental-help"],
    "body": ["age-development"],
    "context": ["peer-help-networks", "discussion-persuasion", "attendance", "carry-over", "summer-break"],
    "task": ["task-class-rich-tasks", "cognitive-load", "response-and-within-task-learning", "help-seeking-gaming"],
    "instrument": ["observation-measurement", "familiarity-recognition", "option-elimination"],
    "estimate": ["state-estimation"],
    "claims": [],
}
# The steps, in order: what the step shows, the picture's parts and flows it lights, the equation it rests on (as
# HTML) and the records behind it. Every record is in at least one step.
DIAGRAM_STEPS = [
    {"title": "The learner arrives",
     "parts": ["learner", "plane-know", "plane-belief", "plane-today", "inter", "traits", "body"], "flows": [],
     "body": "Three layers sit over the same knowledge components: what the learner knows, what they believe about themselves "
             "and value in each domain, and their state that day. Beneath them are traits, home, and the body's "
             "capacities, which develop with age but are not learned. A knowledge component can belong to several domains at "
             "once.",
     "eq": "S<sub>i</sub>(t) = (b<sub>i</sub>, s<sub>i</sub>, &pi;<sub>i</sub>, h<sub>i</sub>, &theta;<sub>i</sub>(t), "
           "&Pscr;<sub>i</sub>(t), &beta;<sub>i</sub>(t), v<sub>i</sub>(t), &tau;<sub>it</sub>)",
     "records": ["age-development", "coupling", "known-state", "misconceptions", "item-memory"]},
    {"title": "The context sets incentives",
     "parts": ["context", "plane-belief", "plane-today", "learner", "f-incent"], "flows": ["f-incent"],
     "body": "Motivation is learner state, set against what the context rewards: relevance, stakes, recognition. With "
             "fatigue and any threat the setting carries, it shapes the learner's state that day. The context also "
             "holds what was taught before, who is in the class, friends and help at home, and the school calendar: "
             "days missed and the summer break.",
     "eq": "&tau;<sub>it</sub> = g(v<sub>i,d(j)</sub>, &iota;<sub>c</sub>, f<sub>it</sub>, &chi;<sub>ic</sub>)",
     "records": ["effort-state", "value-achievement", "goals-behaviour", "belonging-identity", "peer-help-networks",
                 "parental-help", "attendance", "carry-over"]},
    {"title": "A task makes demands",
     "parts": ["task", "context", "f-cond", "plane-know", "learner"], "flows": ["f-cond"],
     "body": "A task binds a set of knowledge components (a hyperedge) under conditions and criteria. A learner who has chunked "
             "some of them meets fewer elements, so the same task is easier for them in a way difficulty alone does not "
             "capture; elements beyond working-memory capacity cost accuracy and learning.",
     "eq": "&Dscr;<sub>j</sub><sup>(i)</sup> = &Dscr;<sub>j</sub> / &Pscr;<sub>i</sub>(t), &nbsp; "
           "n<sub>ij</sub> = |&Dscr;<sub>j</sub><sup>(i)</sup>|",
     "records": ["task-class-rich-tasks", "cognitive-load", "chunking", "transfer-span", "discrimination"]},
    {"title": "Performance meets the instrument",
     "parts": ["task", "instrument", "plane-know", "plane-today", "learner", "f-meet", "f-today", "f-perf"],
     "flows": ["f-meet", "f-today", "f-perf"],
     "body": "Knowledge, state that day, task and context combine in one response. The instrument then adds the only "
             "noise: which items were sampled, the rater, a guess that lands, an option recognised or eliminated.",
     "eq": "&eta; = &Sigma;<sub>e</sub> &lambda;<sub>je</sub> C<sub>e</sub>(&theta;<sub>i</sub>) &minus; "
           "&delta;<sub>j</sub> &minus; &gamma;(n<sub>ij</sub> &minus; b<sub>i</sub>)<sub>+</sub> + "
           "&zeta;&tau;<sub>it</sub>, &nbsp; Y = h(&eta; + &epsilon;)",
     "records": ["response-and-within-task-learning", "help-seeking-gaming", "observation-measurement",
                 "familiarity-recognition", "option-elimination"]},
    {"title": "The estimate updates",
     "parts": ["instrument", "estimate", "f-obs"], "flows": ["f-obs"],
     "body": "The estimator forecasts, observes and updates its belief about the learner's state, as weather "
             "forecasting does. One answer moves the estimate along every direction the task overlaps.",
     "eq": "p(S<sub>t</sub> | Y<sub>1:t</sub>) &prop; p(Y<sub>t</sub> | S<sub>t</sub>) &int; p(S<sub>t</sub> | "
           "S<sub>t&minus;1</sub>, u<sub>t</sub>) p(S<sub>t&minus;1</sub> | Y<sub>1:t&minus;1</sub>) dS<sub>t&minus;1</sub>",
     "records": ["state-estimation"]},
    {"title": "Practice changes the learner",
     "parts": ["task", "learner", "plane-know", "plane-belief", "f-practice", "estimate", "f-choose"],
     "flows": ["f-practice", "f-choose"], "chunk": True,
     "body": "Practice and lessons raise knowledge components; coupling spreads gains to related ones, slowly; unused gains "
             "fade, more slowly after spaced practice; knowledge components used together fuse into a chunk; beliefs follow "
             "success. The estimate chooses the next task, so measuring changes what the learner meets.",
     "eq": "&theta;&#775;<sub>ik</sub> = a<sub>i</sub>&theta;<sub>ik</sub>(1 &minus; &theta;<sub>ik</sub>/K<sub>ik</sub>) "
           "+ (a<sub>i</sub>&theta;<sub>ik</sub>/K<sub>ik</sub>) &Sigma;<sub>l</sub> M<sub>kl</sub>&theta;<sub>il</sub> "
           "+ u<sub>ik</sub> &minus; &phi;<sub>k</sub>&theta;<sub>ik</sub>",
     "records": ["lesson-attachment", "memory-forgetting", "spacing", "summer-break", "chunking",
                 "self-concept-comparison", "attribution-persistence", "discussion-persuasion"]},
    {"title": "Claims are made",
     "parts": ["estimate", "claims", "f-claim"], "flows": ["f-claim"],
     "body": "A claim is a statement of knowledge: the probability that the learner would succeed, with probability at "
             "least c, on a fresh task from the competency's task domain, done independently and scored correctly, at "
             "the stated horizon. Next-answer correctness is a check of the claim, not its definition; claims are also "
             "checked on unseen items, after a delay and on transfer tasks. No process model covers claims yet, and "
             "whether such claims predict later courses or work is not known.",
     "eq": "Pr(&theta;&#772;<sub>iD</sub> &ge; c | Y, conditions)",
     "records": []},
]
# What every symbol in each step's equation stands for, in plain words, established from the code (model/world.py
# and estimator.py, the constants as world.py sets them at their defaults). A symbol with no counterpart in version 1's
# code says so: "Schematic" (the code does it another way, said how) or "Not modelled in version 1". Keyed by step
# title; build_diagram() fails if a step has no entry. Each entry: "index" (the index letters, one line) and "defs"
# ([symbol as HTML, definition]).
STEP_TERMS = {
    "The learner arrives": {
        "index": "i: one learner (a simulated cohort of 1,500 in classes of 25); t: time, in school days (two school "
                 "years of 180 days with a summer break between).",
        "defs": [
            ["S<sub>i</sub>(t)", "Everything the model holds about learner i on day t: the list that follows."],
            ["b<sub>i</sub>", "Capacity: working memory and speed. One number per learner, drawn once from a standard "
             "normal distribution (mean 0, SD 1) and never learned. Working-memory capacity is 3 + 0.8 b<sub>i</sub> "
             "task elements, rising by 0.25 every 180 school days with age; b<sub>i</sub> also raises the learner's "
             "ceilings and learning rate."],
            ["s<sub>i</sub>", "Senses (sight, hearing). Not modelled in version 1: no part of the code holds them."],
            ["&pi;<sub>i</sub>", "Traits. In the code, conscientiousness only: one number per learner (standard "
             "normal, fixed). It raises the day's effort (by 0.4 &pi;<sub>i</sub>), optional practice and persistence "
             "after errors. Open-mindedness, shown in the picture, is not modelled in version 1."],
            ["h<sub>i</sub>", "Home: family resources. One number per learner (standard normal, fixed). It sorts "
             "learners into classes, raises their ceilings and starting levels, and makes help from a parent with "
             "homework more likely."],
            ["&theta;<sub>i</sub>(t)", "Knowledge: the learner's level on each of 48 knowledge components (six "
             "domains of eight; maths, science, verbal and history are taught). A positive number with no units "
             "that grows towards a ceiling set by the learner's own limit and the levels of related knowledge components; in "
             "an answer it counts as 1.6 log(&theta;/0.6) logits."],
            ["&Pscr;<sub>i</sub>(t)", "The learner's grain: which groups of knowledge components the learner has fused into "
             "a chunk, so that a task meets them as one element. In the code, for each group of knowledge components a task "
             "binds together, whether the learner has discovered the chunked way of doing it and the probability "
             "(0 to 1) of using it on an attempt."],
            ["&beta;<sub>i</sub>(t)", "Self-concept: how able the learner believes they are in each of the six "
             "domains. A number with no units, centred near 0 (SD about 0.6 at the start), updated each week from "
             "the learner's standing in class."],
            ["v<sub>i</sub>(t)", "Value: how much the learner values each domain, on a scale with no units. It "
             "starts equal to self-concept and is recomputed each week from parts that include self-concept, "
             "achievement and the teacher's support; it sets the motivational part of effort."],
            ["&tau;<sub>it</sub>", "State that day: the learner's effort on day t, in logits (log odds of a correct "
             "answer). Step 2 says what makes it up."],
        ]},
    "The context sets incentives": {
        "index": "i: a learner; t: a school day; j: a task; d(j): the domain task j belongs to; c: the learner's class "
                 "(the context).",
        "defs": [
            ["&tau;<sub>it</sub>", "The learner's effort on day t, in logits, entering every answer that day."],
            ["g", "How the parts combine. In the code a sum: 0.35 &times; value (per SD across the cohort) + 0.4 "
             "&times; conscientiousness + the class's incentive + a state carried from day to day + an engagement "
             "episode lasting weeks + goals (0.3 &times; a weighted sum of four achievement goals) + 0.4 &times; "
             "identity with the domain &times; yesterday's difficulty &minus; helplessness after failures put down "
             "to ability + fresh noise each day (SD 0.45)."],
            ["v<sub>i,d(j)</sub>", "Learner i's value for the task's domain (step 1)."],
            ["&iota;<sub>c</sub>", "The class's incentive: one number per class (drawn once, SD 0.3), added to every "
             "member's effort. It stands for relevance, stakes and recognition together; the code does not separate "
             "them."],
            ["f<sub>it</sub>", "Fatigue. In practice, effort falls by 0.05 logits with each earlier practice "
             "attempt in the same subject that day; in a test, it falls with the item's position in the sitting "
             "(test stamina). The day-to-day state in g is separate: a carried state (SD 0.45, about a fifth of it "
             "carried to the next school day) and an engagement episode (SD 0.3, half-life 8 weeks)."],
            ["&chi;<sub>ic</sub>", "Schematic: threat the setting carries. No threat term enters effort in version "
             "1. The nearest is stereotype exposure: in maths and science, 30% of learners are exposed, and for them "
             "low standing in class costs more belonging; low belonging lowers effort only by making skipped work "
             "more likely."],
        ]},
    "A task makes demands": {
        "index": "i: a learner; j: a task (one item); t: a school day.",
        "defs": [
            ["&Dscr;<sub>j</sub>", "The knowledge components task j needs: one, for a short item; two or three, for "
             "a composite item on a group of knowledge components a task binds together (five such groups in each taught "
             "domain)."],
            ["&Pscr;<sub>i</sub>(t)", "Learner i's grain on day t (step 1): which knowledge components they have fused into "
             "chunks."],
            ["&Dscr;<sub>j</sub><sup>(i)</sup>", "The same knowledge components as this learner meets them: a group the "
             "learner has fused into a chunk counts as one element (in the code, on an attempt where the learner "
             "takes the chunked way, with the probability given in step 1)."],
            ["n<sub>ij</sub>", "Schematic: the number of elements task j poses to learner i. The code does not count "
             "one per knowledge component: a knowledge component not yet automated (below 0.75 of its limit) poses 1 + 3 (1 &minus; "
             "&theta;/L) elements, an automated one counts 0.3, a chunk counts as one automated element, and the "
             "item adds 0, 1 or 2 elements of its own that are not needed for the task (probabilities 0.6, 0.3, "
             "0.1). Help that works steps out removes two."],
        ]},
    "Performance meets the instrument": {
        "index": "i: a learner; j: an item; e: one element of the item as this learner meets it (step 3); t: a school "
                 "day.",
        "defs": [
            ["&eta;", "The answer's strength, in logits (log odds of producing the right answer) before the "
             "instrument acts. In the code it also carries item memory (a short boost after a recent attempt and a "
             "lasting trace), a fixed learner-by-item term, and any help received."],
            ["&Sigma;<sub>e</sub> &lambda;<sub>je</sub>", "Schematic: a weight for each element of the item. The "
             "code has no per-item weights: every item combines its elements' levels by one fixed rule, half the "
             "lowest plus half the mean (on the chunked way, the mean times the learner's proficiency with it), and "
             "converts the result to logits once."],
            ["C<sub>e</sub>(&theta;<sub>i</sub>)", "Learner i's level on element e, on the logit scale: 1.6 "
             "log(&theta;/0.6)."],
            ["&delta;<sub>j</sub>", "Item j's difficulty, in logits, drawn once: a knowledge component's offset (SD 0.3) plus "
             "the item's own (SD 0.6; for a composite item, SD 0.5)."],
            ["&gamma;", "The cost of overload: 0.5 logits per element beyond capacity."],
            ["(n<sub>ij</sub> &minus; b<sub>i</sub>)<sub>+</sub>", "Overload: elements beyond working-memory "
             "capacity, zero when the task fits. Schematic in one respect: the code subtracts capacity, 3 + 0.8 "
             "b<sub>i</sub> plus growth with age (step 1), not b<sub>i</sub> itself."],
            ["&zeta;", "How much effort counts: 0.4 logits per unit of &tau;."],
            ["&tau;<sub>it</sub>", "The learner's effort that day (step 2)."],
            ["Y", "What is observed: whether the answer is right, with its response time."],
            ["h", "The instrument: the chance of a right answer given &eta;. In the code, a learner in the known "
             "state for the knowledge component (near or above 0.75 of its limit) answers right but for a 5% slip; "
             "otherwise the logistic chance of &eta;; either is multiplied by the chance of noticing that the "
             "knowledge component applies when the item is set away from the taught context. On multiple choice a failed "
             "recall can still be recognised, or a guess lands (1 in 4)."],
            ["&epsilon;", "Noise: the logistic draw of each answer. A second part, fixed for each learner and item "
             "(SD 0.35), is drawn once and sits inside &eta;."],
        ]},
    "The estimate updates": {
        "index": "t: the learner's t-th answer; 1:t: every answer up to and including it. The estimator is E3 "
                 "(model/estimator.py): it reads only the answer log (item, knowledge-component tag, format, time, "
                 "correctness, help code), never the simulator's own state.",
        "defs": [
            ["S<sub>t</sub>", "The learner's state as the estimator represents it: for each knowledge component a success "
             "level on the logit scale, made of a general level shared by all knowledge components, a part specific to the "
             "knowledge component, and a term that grows with the number of earlier attempts on it. It is not the "
             "simulator's &theta;."],
            ["Y<sub>t</sub>", "The t-th answer: right or wrong."],
            ["p(S<sub>t</sub> | Y<sub>1:t</sub>)", "The estimator's belief about the state after t answers: a "
             "normal distribution, updated answer by answer."],
            ["p(Y<sub>t</sub> | S<sub>t</sub>)", "The chance of the observed answer given the state: each item has "
             "a difficulty, a discrimination, a guessing floor and a ceiling below 1 (the floor and ceiling set per "
             "format)."],
            ["p(S<sub>t</sub> | S<sub>t&minus;1</sub>, u<sub>t</sub>)", "Schematic: how the state moves between "
             "answers. E3 has no model of that change: between answers it discounts each knowledge component's earlier "
             "evidence for the time since the last answer on it (ACT-R's forgetting law by default) and counts the "
             "attempts."],
            ["u<sub>t</sub>", "Schematic: what happened to the learner between answers (the task or lesson given). "
             "E3 reads it only as the count of earlier attempts on the knowledge component."],
        ]},
    "Practice changes the learner": {
        "index": "i: a learner; k and l: knowledge components; the dot over &theta; is change per school day.",
        "defs": [
            ["&theta;<sub>ik</sub>", "Learner i's level on knowledge component k (step 1)."],
            ["a<sub>i</sub>", "Schematic: a growth rate for each learner. In the code growth without practice has "
             "one rate for everyone (0.002 per school day); the learner's own rate, exp(0.3 b<sub>i</sub> + "
             "engagement), scales what lessons and practice add instead."],
            ["K<sub>ik</sub>", "Learner i's own limit on knowledge component k: exp(0.25 b<sub>i</sub> + 0.15 h<sub>i</sub> + "
             "a part specific to the knowledge component with SD 0.2), fixed. Schematic in form: the code slows growth as &theta; "
             "nears L = K + &Sigma;<sub>l</sub> M<sub>kl</sub>&theta;<sub>il</sub> (the limit raised by related "
             "knowledge components), writing growth as r&theta;(1 &minus; &theta;/L); both forms come to rest at the same "
             "level."],
            ["M<sub>kl</sub>", "How strongly knowledge component l supports growth in knowledge component k: the same for every "
             "learner, zero for a knowledge component with itself, larger for knowledge components that share a domain, with a weak "
             "link (0.08 before scaling) between every pair; the whole matrix is scaled so its largest eigenvalue "
             "is 0.8."],
            ["u<sub>ik</sub>", "What practice and lessons add to knowledge component k. An attempt adds 0.04 &times; the "
             "learner's rate &times; an effort term &times; exp(&minus;0.6 &times; overload) &times; (1 &minus; "
             "&theta;/L), more after an effortful success and half as much after a failure; a lesson adds 0.35 "
             "&times; the rate &times; (1 &minus; &theta;/L), scaled by how well related knowledge prepares it."],
            ["&phi;<sub>k</sub>&theta;<sub>ik</sub>", "Schematic: forgetting. The code has no constant rate. While a "
             "knowledge component is unused, its gain above a floor (the starting level, or half the highest level reached, "
             "whichever is higher) shrinks with calendar days since it was last practised, losing half in a "
             "half-life that starts at 195 days for each learner and knowledge component and grows with spaced practice (up "
             "to 2,000 days); a short-lived trace of each study fades as well."],
        ]},
    "Claims are made": {
        "index": "i: a learner; D: a domain.",
        "defs": [
            ["Pr(&middot;)", "The probability a claim states. Not modelled in version 1: no part of the model makes "
             "claims about a domain."],
            ["&theta;&#772;<sub>iD</sub>", "Learner i's level in domain D as a whole. Not modelled in version 1: the "
             "code holds no domain level; a domain is a set of knowledge components, and a test samples items across them."],
            ["c", "The level a claim asserts. Not modelled in version 1 for a domain. The estimator (step 5) gives "
             "the related probability for one knowledge component: that its success level exceeds a threshold, given the "
             "answers."],
            ["Y", "Every answer observed."],
            ["conditions", "Not modelled in version 1: whether performance is with or without support, typical or "
             "best."],
        ]},
}

TIER_ORDER = ["direct", "inferred", "insufficient"]  # strongest to weakest support
# What a reader sees for each support tier. The keys are mechanisms.yaml's (certainty.support.tier), which checks, the
# registry and the research release's report read; only the label changed (the maintainer, 28-29 Nov: "insufficient" read as
# a verdict on the mechanism rather than on the evidence for its constants).
TIER_LABELS = {"direct": "direct: a test on data", "inferred": "inferred: literature and judgement",
               "insufficient": "not yet established", "none": "no process model covers it"}
# A reader's label for each phase code the phase split prints (model/tangle_classification.py: STEP_PHASES and phase()).
# "P..." codes are stretches of school_day() in model/world.py, split at the statements tangle_classification names;
# "H <function>" is code that runs under that entry rather than inside school_day(). Each label was read from the code
# it names. The page and the research release's report read these from the page's data; the build fails on a phase
# with no label.
PHASE_LABELS = {
    "P0 day start": "Start of the school day, before forgetting: lessons missed through absence are caught up (a "
                    "switch off by default)",
    "P0 forgetting": "Start of the school day: forgetting since the last practice is applied",
    "P1 lesson": "The day's lesson",
    "P2 domain set-up": "Setting up each subject for the day: how many tasks are set, skipped or added, and the day's "
                        "effort",
    "P3 attempt: response": "While a learner answers a task, up to the outcome",
    "P4 attempt: learning": "What the learner takes from an answer, after the outcome",
    "P5 day close": "End of the school day: the day's accuracy, the state carried to the next day, growth without "
                    "practice, chunks formed",
    "P6 weekly": "End of the week (every fifth school day): beliefs, teaching, the week's whole task, engagement",
    "P7 day end": "After the week's updates: the move to the next school day",
    "H discuss_pairs": "Outside the school day: two learners discuss an item and settle on one answer",
    "H revise": "Outside the school day: a learner meets someone else's bare answer to an item and keeps or takes it",
    "H restudy": "Outside the school day: a knowledge component restudied without retrieval",
    "H refutation_lesson": "Outside the school day: a lesson that states a misconception and refutes it",
    "H new_cycle": "Outside the school day: the next two grades begin, with a new curriculum",
    "H to_middle_school": "Outside the school day: the move to a middle school (new classes, friends and teachers)",
    "H fact_recall_p": "Outside the school day: the chance of recalling a learned fact, in a fact-recall test",
    "H _g9_wrap": "After any lesson, case lesson or restudy: the knowledge component's short-lived memory trace records the "
                  "study",
    "H end_of_day": "Outside the school day: before a delayed check, the day of the last practice is ended (helplessness, "
                    "the forgetting floor, chunks formed) without moving to the next day",
    "H _r56_wrap": "After any lesson, case lesson or restudy: a failed attempt on the knowledge component earlier that day makes "
                   "the study's gain larger",
}
DOI_RX = re.compile(r"10\.\d{4,9}/[^\s;,()\[\]\"'<>`]+")
NR = "not recorded"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dois_in(text) -> list[str]:
    if not text:
        return []
    out = []
    for d in DOI_RX.findall(str(text)):
        d = d.rstrip(".").lower()
        if d not in out:
            out.append(d)
    return out


def clean(v):
    """A registry value as JSON-safe data (dates and other scalars become strings; inf stays a string)."""
    if isinstance(v, dict):
        return {str(k): clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean(x) for x in v]
    if isinstance(v, float):
        if v != v or v in (float("inf"), float("-inf")):
            return str(v)
        return v
    if v is None or isinstance(v, (bool, int, str)):
        return v
    return str(v)


# ---------------------------------------------------------------- world.py: attribute writers per function

def attribute_writers(src: str) -> dict[str, set[str]]:
    """{function name: world attributes it writes} (w.x = / w.x[...] = / w.x += / self.x = / np.add.at(w.x, ...))."""
    def attr_of(t):
        while isinstance(t, ast.Subscript):
            t = t.value
        if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id in ("w", "self"):
            return t.attr
        return None

    out: dict[str, set[str]] = {}

    def visit(fn_name, node):
        acc = out.setdefault(fn_name, set())
        for n in ast.walk(node):
            targets = []
            if isinstance(n, ast.Assign):
                targets = n.targets
            elif isinstance(n, (ast.AugAssign, ast.AnnAssign)):
                targets = [n.target]
            elif isinstance(n, ast.Call) and n.args and isinstance(n.func, ast.Attribute) and n.func.attr == "at":
                targets = [n.args[0]]
            for t in targets:
                for e in (t.elts if isinstance(t, ast.Tuple) else [t]):
                    a = attr_of(e)
                    if a:
                        acc.add(a)

    for top in ast.parse(src).body:
        if isinstance(top, ast.FunctionDef):
            visit(top.name, top)
        elif isinstance(top, ast.ClassDef):
            for sub in top.body:
                if isinstance(sub, ast.FunctionDef):
                    visit(f"{top.name}.{sub.name}", sub)
    return out


# ---------------------------------------------------------------- learning-wiki lookup

def git_head(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True,
                          check=True).stdout.strip()


def git_dirty(path: Path) -> bool:
    r = subprocess.run(["git", "-C", str(path), "status", "--porcelain", "--untracked-files=no"],
                       capture_output=True, text=True, check=True)
    return bool(r.stdout.strip())


def cited_dois(mechs, targets, consts) -> list[str]:
    s = set()
    for m in mechs:
        for src in (m.get("certainty") or {}).get("sources") or []:
            s.update(dois_in(src.get("source")))
    for t in targets:
        src = t.get("source") or {}
        if isinstance(src, dict):
            s.update(dois_in(src.get("doi")))
            s.update(dois_in(src.get("citation")))
    for c in consts:
        src = c.get("source") or {}
        s.update(dois_in(src.get("doi")))
        s.update(dois_in(src.get("citation")))
    return sorted(s)


def wiki_refs(mechs, targets, consts) -> list[dict]:
    refs = []
    for kind, rows, key in (("mechanism", mechs, "id"), ("target", targets, "key"), ("constant", consts, "name")):
        for r in rows:
            w = r.get("wiki")
            if isinstance(w, dict) and (w.get("claim") or w.get("observation")):
                refs.append({"kind": kind, "id": r[key], "claim": w.get("claim"), "observation": w.get("observation")})
    return refs


def build_wiki_links(wiki: Path, mechs, targets, consts) -> dict:
    if git_dirty(wiki):
        sys.exit(f"{wiki} has uncommitted changes: its commit would not name what was read")
    commit = git_head(wiki)
    site_url = "https://wiki.learningdesignalliance.org/"
    mk = wiki / "mkdocs.yml"
    if mk.exists():
        m = re.search(r"^site_url:\s*(\S+)", mk.read_text(), re.M)
        if m:
            site_url = m.group(1).rstrip("/") + "/"
    index = json.loads((wiki / "wiki-index.json").read_text())
    page_url = {}
    for p in index["pages"]:
        page_url[(p["type"], p["id"])] = site_url + p["path"][:-3] + "/"
    resolve = index.get("resolve") or {}

    want = set(cited_dois(mechs, targets, consts))
    claims: dict[str, set] = {}
    for f in sorted((wiki / "claims").glob("*.md")):
        text = f.read_text(errors="replace")
        for d in dois_in(text):
            if d in want:
                claims.setdefault(d, set()).add(site_url + "claims/" + f.stem + "/")
    obs: dict[str, set] = {}
    obs_keys = set()
    for f in sorted((wiki / "observations").glob("*.yaml")):
        try:
            rec = yaml.safe_load(f.read_text())
        except yaml.YAMLError:
            continue
        if not isinstance(rec, dict) or not isinstance(rec.get("study"), dict):
            continue
        obs_keys.add(f.stem)
        for d in dois_in(json.dumps(rec["study"], default=str)):
            if d in want:
                obs.setdefault(d, set()).add(WIKI_REPO_BLOB + "observations/" + f.name)
    doi = {}
    for d in sorted(want):
        if d in claims or d in obs:
            doi[d] = {"claims": sorted(claims.get(d, ())), "observations": sorted(obs.get(d, ()))}

    refs = {}
    for r in wiki_refs(mechs, targets, consts):
        out = {}
        if r["claim"]:
            cid = (resolve.get("claim") or {}).get(r["claim"])
            out["claim"] = page_url.get(("claim", cid)) if cid else None
        if r["observation"]:
            key = str(r["observation"]).split("/")[0]
            out["observation"] = WIKI_REPO_BLOB + f"observations/{key}.yaml" if key in obs_keys else None
        refs[f"{r['kind']}:{r['id']}"] = out

    concepts = {}
    for m in mechs:
        for kind in ("principle", "element", "theory"):
            pid = (resolve.get(kind) or {}).get(m["id"])
            if pid and (kind, pid) in page_url:
                concepts[m["id"]] = {"kind": kind, "id": pid, "url": page_url[(kind, pid)]}
                break
    return {"about": "Generated by tools/build_explorer.py --wiki from a learning-wiki checkout; only resulting URLs.",
            "wiki_commit": commit, "site_url": site_url, "doi": doi, "refs": refs, "concepts": concepts}


def dump_json(obj) -> str:
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------- V1 results

def tuned_results() -> dict:
    """{key: {...}} from stage C's per-row lines: '<row> B1 <x0> -> THETA <x> [<lo>, <hi>]: ...'."""
    out = {}
    rx = re.compile(r"^\s+(\S+) B1 (\S+) -> THETA \S+ \[(\S+), (\S+)\]")
    for line in STAGE_C.read_text().splitlines():
        m = rx.match(line)
        if not m:
            continue
        key, v, lo, hi = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))
        out[key] = {"value": v, "band": [lo, hi], "verdict": "IN" if lo <= v <= hi else "OUT",
                    "basis": "tuned: the final base of the calibration (named B1 in its stage C) in stage C, seeds 0-3; in or out "
                             "computed here against the band printed there",
                    "file": "model/diag/out/final-calibration/stage-c.md"}
    return out


def heldout_results() -> dict:
    d = json.loads(HELDOUT.read_text())
    out = {}
    for part in ("rows", "new"):
        for key, r in (d.get(part) or {}).items():
            if r.get("read"):
                out[key] = {"value": r.get("mean"), "se": r.get("se"), "band": clean(r.get("band")),
                            "verdict": str(r.get("verdict", "")).split(" ")[0] or NR,
                            "detail": r.get("verdict"),
                            "basis": "held-out: read once on the final base (discrimination_v2.py Amendment 4)",
                            "file": "model/out/discrimination-v2/heldout-v4.json"}
            else:
                out[key] = {"verdict": "not read", "detail": r.get("reason") or r.get("why") or "not read in the file",
                            "basis": "held-out read on the final base (discrimination_v2.py Amendment 4)",
                            "file": "model/out/discrimination-v2/heldout-v4.json"}
    return out


# ---------------------------------------------------------------- the big picture, subsystems and phases

def is_off(m) -> bool:
    """A switch off by default: its record's current form says so."""
    return str(m.get("current_form") or "").strip().lower().startswith("off")


def build_diagram(mech_raw) -> dict:
    by = {m["id"]: m for m in mech_raw}
    tier = {m["id"]: ((m.get("certainty") or {}).get("support") or {}).get("tier") or "insufficient" for m in mech_raw}
    named_p = {i for ids in DIAGRAM_PARTS.values() for i in ids}
    named_s = {i for st in DIAGRAM_STEPS for i in st["records"]}
    bad = sorted((named_p | named_s) - set(by))
    miss_p = [i for i in by if i not in named_p]
    miss_s = [i for i in by if i not in named_s]
    if bad or miss_p or miss_s:
        sys.exit(f"DIAGRAM_PARTS / DIAGRAM_STEPS: unknown records {bad}; in no part {miss_p}; in no step {miss_s}")
    parts = {}
    for part, ids in DIAGRAM_PARTS.items():
        live = [i for i in ids if not is_off(by[i])]
        weakest = max((TIER_ORDER.index(tier[i]) if tier[i] in TIER_ORDER else 2 for i in live), default=None)
        parts[part] = {"records": ids, "tier": TIER_ORDER[weakest] if weakest is not None else "none"}
    missing = [s["title"] for s in DIAGRAM_STEPS if s["title"] not in STEP_TERMS]
    if missing or set(STEP_TERMS) - {s["title"] for s in DIAGRAM_STEPS}:
        sys.exit(f"STEP_TERMS: no definitions for steps {missing}, or definitions for no step")
    steps = [dict(s, **STEP_TERMS[s["title"]]) for s in DIAGRAM_STEPS]
    return {"parts": parts, "steps": steps, "tier_labels": TIER_LABELS,
            "rule": "Each part is shaded and patterned by the weakest support among the process models it stands for "
                    "that run by default (a switch off by default is listed, not counted). Support comes from each "
                    "process model's entry in model/mechanisms.yaml: direct, a test on data; "
                    "inferred, from the literature and judgement; or not yet established. A part no process model "
                    "models is grey with a dashed edge."}


def phase_split_now() -> dict:
    """subsystems.py --export then --phase-split, in memory: the export goes to a temporary file the phase split reads
    (both read model/subsystems.OUT), so no generated file in the repository is read or written."""
    import subsystems as SS  # model/ is on sys.path
    with contextlib.redirect_stdout(io.StringIO()):
        S = SS.build()
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / "subsystems.json"
            tmp.write_text(json.dumps(S, indent=1, ensure_ascii=False) + "\n")
            old, SS.OUT = SS.OUT, tmp
            try:
                return SS.phase_split()
            finally:
                SS.OUT = old


def phase_key(ph: str):
    m = re.match(r"^P(\d+)", ph)
    return (0, int(m.group(1)), ph) if m else (1, 0, ph)


def build_subsystems(mech_raw) -> dict:
    ids = [m["id"] for m in mech_raw]
    by = {m["id"]: m for m in mech_raw}
    fl = yaml.safe_load(FLIGHT.read_text())
    groups = [{"id": s["id"], "name": s["name"], "does": " ".join(str(s.get("does") or "").split()),
               "members": [i for i in s["mechanisms"] if i in by]} for s in fl.get("subsystems") or []]
    placed = {i for g in groups for i in g["members"]}
    rest = [i for i in ids if i not in placed]
    if rest:
        n_off = sum(1 for i in rest if is_off(by[i]))
        groups.append({"id": "unassigned", "name": "Not yet in a subsystem", "members": rest,
                       "does": f"Records model/flight.yaml does not yet assign to a subsystem. {n_off} of the "
                               f"{len(rest)} are switches off by default in V1: the code is in place and screened, but "
                               "the default world does not apply it."})
    P = phase_split_now()
    mech_of = {u["unit"]: u["mechanism"] for u in P["units"]}
    pairs: dict[tuple, dict] = {}
    for e in P["edges"]:
        a, b = mech_of.get(e["from"]), mech_of.get(e["to"])
        if not a or not b or a == b or a not in by or b not in by:
            continue
        r = pairs.setdefault((a, b), {"timing": set(), "vars": set()})
        r["timing"].add(e["timing"])
        r["vars"] |= set(e["vars"])
    links = [{"from": a, "to": b, "timing": sorted(r["timing"]), "vars": sorted(r["vars"])}
             for (a, b), r in sorted(pairs.items())]
    block_of = {}
    loops = []
    for b in P["blocks"]:
        if int(b["size"]) > 1:
            loops.append({"id": b["id"], "phases": b["phases"], "mechanisms": b["mechanisms"],
                          "within_edges": len(b["within_edges"]), "fewest_cut": b["fewest_cut"]})
            for u in b["units"]:
                block_of[u] = b["id"]
    phases = sorted({u["phase"] for u in P["units"]}, key=phase_key)
    units = {}
    for u in P["units"]:
        units.setdefault(u["mechanism"], {})[u["phase"]] = block_of.get(u["unit"])
    sm = P["summary"]
    unlabelled = [p for p in phases if p not in PHASE_LABELS]
    if unlabelled:
        sys.exit(f"PHASE_LABELS: no reader's label for phase(s) {unlabelled}; read the code that runs there and add one")
    return {"groups": groups, "links": links, "phases": phases, "units": units, "loops": loops,
            "phase_labels": {p: PHASE_LABELS[p] for p in phases},
            "summary": {"units": sm["units"], "same_step_edges": sm["same_step_edges"], "lagged_edges": sm["lagged_edges"],
                        "blocks": sm["blocks"], "mechanism_links": len(links),
                        "no_units": [i for i in ids if i not in units]}}


# ---------------------------------------------------------------- the data block

def issue_url(iid: str, numbers: dict) -> str:
    """The open issue for a piece of work where it has one (contributing/backlog.yaml), else its table."""
    if iid in numbers:
        return f"{REPO}/issues/{numbers[iid]}"
    return f"{BLOB}contributing/open-issues.md#{iid.split('/')[0]}"


def short_citation(text: str) -> str:
    s = " ".join(str(text or "").split())
    m = re.match(r"^(.{0,140}?\(\d{4}[a-z]?\))", s)
    return m.group(1) if m else (s[:140] + ("..." if len(s) > 140 else ""))


def build_data(wl: dict) -> dict:
    mech_raw = yaml.safe_load((MODEL / "mechanisms.yaml").read_text())["mechanisms"]
    mmap = yaml.safe_load((MODEL / "mechanism_map.yaml").read_text())
    anchors = yaml.safe_load((MODEL / "code_anchors.yaml").read_text())["mechanisms"]
    world_src = (MODEL / "world.py").read_text()
    world_lines = world_src.splitlines()
    spans = code_anchors.resolve(world_src, anchors)
    consts_raw = constants_registry.load()["entries"]  # constants.yaml and the new switches
    new_files = [f for f, entries in constants_registry.by_file()[1:] if entries]
    consts = {c["name"]: c for c in consts_raw}
    targets_raw = targets_files.load(MODEL)["entries"]
    issues_raw = json.loads(ISSUES.read_text())["issues"]
    ids = [m["id"] for m in mech_raw]
    idset = set(ids)
    block_of = {m["id"]: (m.get("isolation") or {}).get("block") or NR for m in mech_raw}

    # graph arrows
    fn_owner = {f: o for f, o in (mmap.get("functions") or {}).items() if o in idset}
    writes = attribute_writers(world_src)
    attr_writers: dict[str, set] = {}
    for f, attrs in writes.items():
        o = fn_owner.get(f) or fn_owner.get(f.split(".")[-1])
        if o:
            for a in attrs:
                attr_writers.setdefault(a, set()).add(o)
    edges: dict[tuple, list] = {}
    buses: dict[str, list] = {}
    unresolved: dict[str, list] = {}
    for m in mech_raw:
        b = m["id"]
        for inp in (m.get("isolation") or {}).get("boundary_inputs") or []:
            inp = str(inp)
            srcs: set = set()
            if inp.startswith("bus:"):
                buses.setdefault(b, []).append(inp[4:].strip())
                continue
            mm = re.match(r"^(?:ret:|locals of )([\w.]+?)(?:\(\))?$", inp)
            if mm:
                o = fn_owner.get(mm.group(1))
                if o:
                    srcs.add(o)
            elif inp.startswith("w."):
                srcs |= attr_writers.get(inp[2:], set())
            srcs = {s for s in srcs if s != b and block_of.get(s) != block_of[b]}
            if not srcs:
                unresolved.setdefault(b, []).append(inp)
            for a in sorted(srcs):
                edges.setdefault((a, b), []).append(inp)

    # targets each mechanism reads on
    reads_on: dict[str, list] = {}
    for m in mech_raw:
        c = m.get("certainty") or {}
        ks = list((c.get("inputs") or {}).get("reads") or [])
        ks += [k for k in (c.get("performance") or {}).get("held_out_targets") or [] if k not in ks]
        reads_on[m["id"]] = ks
    readers_of: dict[str, list] = {}
    for mid, ks in reads_on.items():
        for k in ks:
            readers_of.setdefault(k, []).append(mid)

    # issues
    numbers = issue_list.issue_numbers()
    issues_by_entry: dict[tuple, list] = {}
    for it in issues_raw:
        e = it.get("entry") or {}
        rec = {"id": it["id"], "kind": it.get("kind"), "title": it.get("title"), "url": issue_url(it["id"], numbers)}
        issues_by_entry.setdefault((e.get("file"), str(e.get("id"))), []).append(rec)
        if it.get("mechanism") and it.get("kind") == "rival-unscored" and e.get("file") != "model/mechanisms.yaml":
            issues_by_entry.setdefault(("model/mechanisms.yaml", it["mechanism"]), []).append(rec)

    def mech_issues(mid):
        return issues_by_entry.get(("model/mechanisms.yaml", mid), [])

    def target_issues(key):
        out = []
        for (f, i), v in issues_by_entry.items():
            if i == key and f and "targets" in f:
                out += v
        return out

    # decisions
    decisions = []
    for f in sorted(DECISIONS.glob("D[0-9]*.md")):
        text = f.read_text()
        title = text.splitlines()[0].lstrip("# ").strip()
        decisions.append({"id": f.name[:5], "title": title, "url": BLOB + "decisions/" + f.name, "text": text})

    def decisions_for(mid, names):
        out = []
        pats = [re.compile(r"(?<![\w-])" + re.escape(mid) + r"(?![\w-])")]
        pats += [re.compile(r"\b" + re.escape(n) + r"\b") for n in names if len(n) > 2]
        for d in decisions:
            if any(p.search(d["text"]) for p in pats):
                out.append(d["id"])
        return out

    wdoi = wl.get("doi") or {}
    wrefs = wl.get("refs") or {}

    def wiki_for(kind, ident, w, doi_list):
        """The wiki links an entry shows: its own reference first, else pages citing its DOIs."""
        out = {"ref": clean(w) if w else None, "links": []}
        if isinstance(w, dict):
            if w.get("simulator_doc"):
                path = str(w["simulator_doc"]).split("#")[0]
                out["links"].append({"label": "documented in this repository", "url": BLOB + path})
            r = wrefs.get(f"{kind}:{ident}") or {}
            for k in ("claim", "observation"):
                if w.get(k):
                    out["links"].append({"label": f"wiki {k} {w[k]}", "url": r.get(k)})
        if not out["links"]:
            for d in doi_list:
                hit = wdoi.get(d)
                if hit:
                    for u in hit["claims"][:3]:
                        out["links"].append({"label": "wiki claim page citing doi:" + d, "url": u})
                    if len(hit["claims"]) > 3:
                        out["links"].append({"label": f"and {len(hit['claims']) - 3} more claim pages", "url": None})
                    for u in hit["observations"]:
                        out["links"].append({"label": "wiki observation record citing doi:" + d, "url": u})
        return out

    def const_rec(n):
        c = consts.get(n)
        if c is None:
            return {"name": n, "missing": True}
        src = c.get("source") or {}
        line = c.get("line")
        ok_line = isinstance(line, int) and 0 < line <= len(world_lines) and n in world_lines[line - 1]
        ds = dois_in(src.get("doi")) + [d for d in dois_in(src.get("citation")) if d not in dois_in(src.get("doi"))]
        return {"name": n, "value": clean(c.get("value")), "role": c.get("role"),
                "read_level": src.get("read_level") or NR, "citation": src.get("citation"),
                "locator": src.get("locator"), "dois": ds,
                "code": (BLOB + f"model/world.py#L{line}") if ok_line else None, "line": line if ok_line else None,
                "issues": next((x for f in ("constants.yaml", *new_files) if (x := issues_by_entry.get((f"model/{f}", n)))), []),
                "wiki": wiki_for("constant", n, c.get("wiki"), ds)}

    mechs = []
    for m in mech_raw:
        c = m.get("certainty") or {}
        mid = m["id"]
        names = list((c.get("support") or {}).get("constant_names") or [])
        code = []
        for s, (a, bb) in zip(anchors.get(mid) or [], spans.get(mid) or []):
            code.append({"fn": s["fn"], "lines": [a, bb], "url": BLOB + f"model/world.py#L{a}-L{bb}"})
        srcs = []
        for s in c.get("sources") or []:
            ds = dois_in(s.get("source"))
            srcs.append({"term": s.get("term"), "source": s.get("source"), "read_level": s.get("read_level") or NR,
                         "dois": ds, "wiki": wiki_for("mechanism-source", mid, None, ds)})
        rivals = []
        for r in m.get("rivals") or []:
            preds = [f"against {p.get('vs', NR)} ({p.get('kind', NR)}): {p.get('statement', NR)}"
                     for p in r.get("predictions") or []]
            if r.get("discriminating_prediction"):
                preds.append(r["discriminating_prediction"])
            rivals.append({"name": r.get("id") or r.get("name") or NR, "mechanism": r.get("mechanism"),
                           "predictions": clean(preds), "evidence": clean(r.get("repo_evidence")),
                           "switch": clean(r.get("switch"))})
        mechs.append({
            "id": mid, "title": m.get("title"), "status": m.get("status"), "off": is_off(m), "claim": clean(m.get("claim")),
            "current_form": clean(m.get("current_form")), "equation": clean(c.get("equation")),
            "block": block_of[mid], "rung": c.get("rung") or NR, "validation_levels": clean(m.get("validation_levels")),
            "rung_evidence": clean(c.get("rung_evidence")), "rung_blockers": clean(c.get("rung_blockers")),
            "next_step": clean(c.get("next_step")), "conditions": clean(c.get("conditions")),
            "null_model": clean(c.get("null_model")), "falsification_signature": clean(c.get("falsification_signature")),
            "support_tier": (c.get("support") or {}).get("tier"), "support_basis": (c.get("support") or {}).get("basis"),
            "support_counts": clean((c.get("support") or {}).get("constants")),
            "performance": clean(c.get("performance")), "influence": clean(c.get("influence")),
            "open_items": clean(m.get("open_items")), "known_gaps": clean(m.get("known_gaps")),
            "tests_run": clean(m.get("tests_run")), "harness": (m.get("isolation") or {}).get("harness"),
            "harness_note": (m.get("isolation") or {}).get("harness_note"),
            "buses": sorted(set(buses.get(mid, []))), "unresolved_inputs": unresolved.get(mid, []),
            "code": code, "constants": [const_rec(n) for n in names], "sources": srcs, "rivals": rivals,
            "reads_on": reads_on[mid], "issues": mech_issues(mid), "decisions": decisions_for(mid, names),
            "wiki": wiki_for("mechanism", mid, m.get("wiki"), []),
            "concept": (wl.get("concepts") or {}).get(mid),
            "url": BLOB + "model/mechanisms.yaml",
        })

    tuned, held = tuned_results(), heldout_results()
    targets = []
    for t in targets_raw:
        key = t["key"]
        src = t.get("source") if isinstance(t.get("source"), dict) else {"citation": t.get("source")}
        ds = dois_in(src.get("doi")) + [d for d in dois_in(src.get("citation")) if d not in dois_in(src.get("doi"))]
        role = t.get("role")
        if sealed_keys.is_sealed(key):      # a held-out statistic's value, interval and band never enter the page (D0047)
            v1 = {"verdict": "withheld", "basis": sealed_keys.WITHHELD}
        elif role == "held-out" and key in held:
            v1 = held[key]
        elif role == "tuned" and key in tuned:
            v1 = tuned[key]
        else:
            v1 = {"verdict": "not read", "basis": "no committed 1.0.0 result names this target"}
        harness = t.get("harness") if isinstance(t.get("harness"), dict) else {}
        # a plain name for the target: its first clause as the registry words it (what the target says), else its entry in
        # plain_names.yaml, never written here. A held-out one has none: the registry withholds what it says (sealed_fields).
        # One whose study is not published shows its plain entry, which says what is measured and not how it came out.
        clauses = [c for c in (t.get("clauses") or []) if isinstance(c, dict) and c.get("text")]
        sealed = sealed_keys.is_sealed(key)
        if key in plain_names.withheld_rows():
            clauses = []
        plain = None if sealed or clauses else (plain_names.lookup(key) or {}).get("text")
        targets.append({
            "key": key, "name": None if sealed else clauses[0]["text"] if clauses else plain, "plain": bool(plain), "pattern": t.get("pattern"), "role": role, "role_basis": t.get("role_basis"),
            "band": clean(t.get("band")), "type": t.get("type"), "provisional": t.get("provisional"),
            "age_status": t.get("age_status"), "statistic": harness.get("statistic"),
            "citation": src.get("citation"), "short": short_citation(src.get("citation")),
            "read_level": src.get("read_level") or NR, "locator": src.get("locator"), "dois": ds,
            "mechanisms": sorted(set(readers_of.get(key, [])) | {x for x in (t.get("mechanism") if isinstance(
                t.get("mechanism"), list) else [t.get("mechanism")]) if isinstance(x, str) and x in idset}),
            "v1": clean(v1), "issues": target_issues(key), "wiki": wiki_for("target", key, t.get("wiki"), ds),
        })

    # sources list: one row per distinct source (DOI, else citation text)
    sources: dict[str, dict] = {}

    def add_source(text, dois, read_level, used, wiki):
        k = ("doi:" + dois[0]) if dois else " ".join(str(text or "").lower().split())
        if not k:
            return
        s = sources.setdefault(k, {"citation": " ".join(str(text or "").split()), "dois": list(dois),
                                    "read_levels": [], "used_by": [], "wiki": wiki})
        if read_level not in s["read_levels"]:
            s["read_levels"].append(read_level)
        if used not in s["used_by"]:
            s["used_by"].append(used)
        if not s["wiki"]["links"] and wiki["links"]:
            s["wiki"] = wiki

    for m in mechs:
        for s in m["sources"]:
            if s["source"] and str(s["source"]).strip().lower() not in ("none", "") and \
                    not str(s["source"]).lower().startswith("none"):
                add_source(s["source"], s["dois"], s["read_level"], {"kind": "mechanism", "id": m["id"]}, s["wiki"])
    for t in targets:
        if t["citation"]:
            add_source(t["citation"], t["dois"], t["read_level"], {"kind": "target", "id": t["key"]}, t["wiki"])
    for c in consts_raw:
        src = c.get("source") or {}
        cit = src.get("citation")
        if cit and str(cit).upper() != "NONE":
            rec = const_rec(c["name"])
            add_source(cit, rec["dois"], rec["read_level"], {"kind": "constant", "id": c["name"]}, rec["wiki"])
    source_list = sorted(sources.values(), key=lambda s: (s["citation"].lower(), s["dois"]))

    groups = []
    for m in mechs:
        if m["block"] not in [g["name"] for g in groups]:
            groups.append({"name": m["block"], "members": []})
        next(g for g in groups if g["name"] == m["block"])["members"].append(m["id"])
    groups.sort(key=lambda g: (-len(g["members"]), g["name"]))

    inputs = [MODEL / "mechanisms.yaml", MODEL / "mechanism_map.yaml", MODEL / "code_anchors.yaml",
              MODEL / "world.py", MODEL / "constants.yaml"] + [MODEL / f for f in new_files] + targets_files.parts(MODEL) + \
             [PLAYBOOK, STAGE_C, HELDOUT, ISSUES, WIKI_LINKS, FLIGHT] + PHASE_INPUTS
    rungs = {}
    for line in PLAYBOOK.read_text().splitlines():
        mr = re.match(r"^\|\s*(C\d)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", line)
        if mr:
            rungs[mr.group(1)] = {"name": mr.group(2), "meaning": mr.group(3)}
    wiki_counts = {
        "mechanism_concepts": sum(1 for m in mechs if m["concept"]),
        "targets_linked": sum(1 for t in targets if t["wiki"]["links"]),
        "constants_linked": sum(1 for c in consts_raw if c.get("source", {}).get("citation") not in (None, "NONE")
                                and const_rec(c["name"])["wiki"]["links"]),
        "sources_linked": sum(1 for s in source_list if s["wiki"]["links"]),
        "sources_with_doi": sum(1 for s in source_list if s["dois"]),
        "sources": len(source_list),
    }
    return {
        "meta": {
            "generated_by": "tools/build_explorer.py",
            "inputs": {str(p.relative_to(ROOT)): sha(p) for p in inputs if p.exists()},
            "wiki_commit": wl.get("wiki_commit") or NR, "wiki_site": wl.get("site_url"),
            "repo": REPO, "blob": BLOB,
            "graph_rule": "An arrow A to B: B reads, from outside its group, a value that A produces (a function "
                          "model/mechanism_map.yaml assigns to A returns it, or writes that world attribute). "
                          "Links inside a group are not drawn. Buses are listed in each process model's entry.",
            "counts": {"mechanisms": len(mechs), "targets": len(targets), "issues": len(issues_raw),
                       "constants": len(consts_raw), "sources": len(source_list), "edges": len(edges),
                       "decisions": len(decisions)},
            "wiki_counts": wiki_counts,
        },
        "groups": groups,
        "diagram": build_diagram(mech_raw),
        "subsystems": build_subsystems(mech_raw),
        "rungs": rungs,
        # free text that names a held-out statistic is withheld whole (D0047): a value can sit beside the name
        "mechanisms": sealed_keys.redact(mechs),
        "edges": [{"from": a, "to": b, "via": v} for (a, b), v in sorted(edges.items())],
        "targets": [{k: (v if k in ("key", "role", "v1") else sealed_keys.redact(v)) for k, v in t.items()}
                    if sealed_keys.is_sealed(t["key"]) else sealed_keys.redact(t) for t in targets],
        "sources": sealed_keys.redact(source_list),
        "decisions": [{k: d[k] for k in ("id", "title", "url")} for d in decisions],
        "issue_kinds": sorted({i.get("kind") for i in issues_raw}),
    }


def build_page(wl: dict) -> str:
    data = build_data(wl)
    blob = json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("</", "<\\/").replace("<!--", "<\\!--")
    html = TEMPLATE.read_text()
    for mark, part in (("<!--LDA_BAR-->", lda.bar()), ("<!--LDA_MENU-->", lda.menu("explorer.html")),
                       ("<!--LDA_FOOT-->", lda.foot())):
        assert html.count(mark) == 1, mark
        html = html.replace(mark, part)
    return html.replace("/*__DATA__*/null", blob)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--wiki", type=Path, default=os.environ.get("LEARNING_WIKI") or None)
    a = ap.parse_args(argv)
    mechs = yaml.safe_load((MODEL / "mechanisms.yaml").read_text())["mechanisms"]
    targets = targets_files.load(MODEL)["entries"]
    consts = constants_registry.load()["entries"]
    stale = []
    if a.wiki:
        wl_text = dump_json(build_wiki_links(Path(a.wiki), mechs, targets, consts))
        if a.check:
            if not WIKI_LINKS.exists() or WIKI_LINKS.read_text() != wl_text:
                stale.append(f"{WIKI_LINKS.relative_to(ROOT)} differs from the wiki checkout at {git_head(Path(a.wiki))}")
        else:
            SITE.mkdir(exist_ok=True)
            WIKI_LINKS.write_text(wl_text)
            print(f"wrote {WIKI_LINKS.relative_to(ROOT)} (wiki {git_head(Path(a.wiki))})")
    wl = json.loads(WIKI_LINKS.read_text()) if WIKI_LINKS.exists() else {}
    page = build_page(wl)
    if len(page.encode()) > MAX_PAGE:
        sys.exit(f"the page is {len(page.encode())} bytes, over the {MAX_PAGE}-byte limit")
    if a.check:
        if not OUT.exists() or OUT.read_text() != page:
            stale.append(f"{OUT.relative_to(ROOT)} differs from a fresh build")
        if stale:
            print("; ".join(stale) + ": run python3 tools/build_explorer.py" + (" --wiki <checkout>" if a.wiki else ""),
                  file=sys.stderr)
            return 1
        print(f"{OUT.relative_to(ROOT)} matches a fresh build")
        return 0
    SITE.mkdir(exist_ok=True)
    OUT.write_text(page)
    print(f"wrote {OUT.relative_to(ROOT)} ({len(page.encode())} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
