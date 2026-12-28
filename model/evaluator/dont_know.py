"""Which kind of "don't know" is it, when two designs differ in something LearnerSim has no rule for?

Four kinds, because a reader can act on each one differently:

  no_difference_shown   the research can't tell them apart: enough experiments compared the two, and the likely range of the average holds zero. Never "they work equally well"
  too_little_research   somebody looked, and too few experiments were found to say
  difference_shown      the research shows a difference, and LearnerSim has no rule for it, so it is in none of the simulated numbers
  not_looked_up         nobody here has searched. The default for everything without an entry

WHERE THE ENTRIES ARE. levers.yaml, `research`: for a choice, a list of entries, each for one pair of its values. check() refuses an entry whose kind its own numbers don't bear out (compile.load_levers
calls it, so nothing runs on a bad entry):

  no_difference_shown   an interval with zero in it, at least LEAST experiments from at least LEAST research groups, and what is left open
  difference_shown      an interval without zero in it, and the same least numbers. Also the interval with the paper left out that matters most, and rests_on_one_paper: true exactly when that one holds zero.
                        The report then says so in the finding, and advises to lean that way instead of going by it
  too_little_research   counts below LEAST, and no size or interval: a size that nobody should lean on isn't printed. What single papers found can stand in `so_far`
                        Somebody looked and found no experiment on the two that could be read and counted: papers, experiments and groups are all 0. Then there are no learners, no times and no sources to give, `so_far` says what
                        came nearest, and `also` holds the papers it speaks of
  not_looked_up         nothing but the pair
                        A review of at least MANY papers that prints no result for each paper may say `without_one_paper: not_given` instead. Not knowing costs it the firm advice: the report says so, and only leans
A COUNT THE REVIEW DOESN'T PRINT is written `not_given`, never guessed and never left out. Only for a published review of at least MANY experiments whose papers can't be counted: then papers, groups and learners are all
not_given, the number of experiments (or of results, where it prints only those) stands as the review prints it, and the report says what the review doesn't say. LEAST can't be checked for groups there; MANY experiments stand in for it.
Where such a review took in one kind of learner only, and says so, `all_learners` names that kind. They still aren't counted, but the report then says whom the research is about, and an entry on others can stand beside it.

LEAST (four experiments, three groups that share no author) asks for an amount of research, not for good research: what is weak goes in `left_open`.

WHEN A PUBLISHED REVIEW MAY LEAD, AND HOW FIRMLY. One rule for every entry with a `review`. `trust` says what the review states, and the points follow from it (points):
  assigned: all, chance_part or a mixture. All studies behind the size assigned learners, classes or schools by chance, or the size is the one for those that did: 4 points. A mixture with more than half by chance (mostly): 3.
            A mixture with half or less (few), or with no shares given (mixed), no study by chance (none), and a review that says nothing (not_said): 2. No comparison group (before_after): 1. A review that gives a size for the part by chance leads with that one.
  minus:    one point for each of MINUS: nobody looked for missing studies, or the size doesn't survive allowing for them; it isn't said who the learners were; some tests may have been taken with the help at hand; part of it compares something else; it can't be told how it
            counted several results of the same learners. What a lesson looks like (pictures, a voice, the layout) counts as help at hand like a hint does: the rule doesn't tell them apart, so all are read the cautious way.
            A no_difference_shown entry never loses the point for missing studies: missing null results can't have made it.
3 or 4 points allow "go by the research", 2 allow "lean towards" or no difference shown, fewer allow neither: such an entry is too_little_research, however many studies the review has, prints no size, and says why. The other rules here still
hold, and the lower of the two counts. The report says how learners were assigned wherever that isn't all by chance, and why a point came off. Trials all assigned by chance and put together here lead over a review that starts lower, however large.
The half, and pooling the two kinds only at a cost, are from the What Works Clearinghouse's handbook 5.0 (table 23, appendix F), GRADE and the Cochrane Handbook (24.6.2.1). Counting silence like no chance, and firm advice from 3 points, are our own.
The rule was written before any entry was held to it.

BOOKS OPEN IN THE TESTS. Many sources don't say, and a test with the book open can miss what was learned. That is a doubt about the measure, so it belongs in the range. How large it is nobody has measured: OPEN_BOOKS
says what it could be, by our judgement, once for the whole report. `open_books` on an entry says why that line isn't about it: `closed`, the tests were standardized; `counted`, the doubt is already in its range or its points.

TWO OUTCOMES. `outcome` names what was tested ("carrying out procedures"), so that one pair can have an entry for each where they come out differently. Either every entry for a pair and its learners names one, or none does.
It can also name the subject ("grammar in a foreign language", "subjects other than language"), so that a result on one subject is never read as one on another.
The report prints them side by side under one heading, and says first that it depends, when their kinds or directions differ.

WHAT A READER MUST NOT MISS goes in `finding`, one or two sentences that stand in the finding itself; `note` and `left_open` stand under the figures. `results` is for a review that prints how many results it has, for whom, and not how many papers:
then the learners are counted in results, and the finding opens with them. Where such a review doesn't print who they were, `learners: not_given`: whether the research covers the design's learners is then not known, and never taken as covered.

ONE KIND, TWO MESSAGES. With no_difference_shown the numbers choose the sentence. A likely range within SMALL (.20 standard deviations, about 8 places in a line of 100) on both sides: if there is a difference, it is
small. A wider one: a difference that matters is still possible, on one side or on both. Only an end within CLEAR (.10) of zero lets the report call a difference that matters unlikely on that side. SMALL is .20
because that is what the report's own gloss calls small.

A SHOWN DIFFERENCE CAN BE SMALL. When its whole likely range lies within SMALL, the advice is to choose on other grounds, not to go by the research. This rule came after the entry on growth-mindset messages (+.02 to +.09)
had been read. It can only weaken advice, and it moved no other entry.

THESE NUMBERS WERE NOT CHOSEN BLIND. LEAST and SMALL were fixed before the entries were written, but by somebody who had already read the sizes. LEAST was taken from a rule written down before the search for
them. Neither was changed afterwards. CLEAR was set after the entries had been read, by the coordinator of this work: with SMALL in its
place, the entry on learners choosing (-.19 to +.50) called a loss "unlikely" by a hair. It moves that entry from one sentence to another, and none from one kind to another.

HOW TWO DESIGNS ARE COMPARED. By the values of their fields in the specification (read), never by a name, a title or any other free text. A field this module doesn't know is reported as not looked up. A
choice is listed when the values differ and LearnerSim runs at least one of them as something else (RUNS_AS). What the simulated difference does cover is read off the compiled sessions (covered).

A KIND WITHOUT A RULE. Being told right or wrong, corrective, epistemic and feed-forward feedback are all feedback, and LearnerSim has no rule for them (the last three in word lists either). It runs each as the nearest kind it
has. The report names that kind on every such side (_gap), so that a number about the stand-in is never read as one about the feedback.

WHAT IT DOESN'T SEE. Whether an experiment's version of a choice is the designer's version; the subject taught; and a choice that LearnerSim has a rule for, however weak the rule.

Nothing here runs the simulator or changes a number.
"""
from __future__ import annotations

import json
import math
import re

KINDS = {"no_difference_shown": "The research can't tell them apart", "too_little_research": "Too little research to say",
         "difference_shown": "The research shows a difference, but LearnerSim has no rule for it", "not_looked_up": "Not looked up"}
LEAST = {"experiments": 4, "groups": 3}
LONGEST = 300       # characters in `finding`: one or two sentences
MANY = 20           # papers in a review before it may leave out what is left without one of them
COVERS = 3          # papers with a kind of learner before the research counts as being about them
SMALL = .2          # standard deviations: an average difference up to this is called small, and a spread between studies of at least this is worth a sentence
CLEAR = .1          # an end of the likely range this close to zero makes a difference that matters unlikely on that side
LEARNERS = {"school_pupils": "school pupils", "adults": "adults", "under_6": "children under 6"}
TIMES = {"same": "the same time on both sides", "in_part": "the same time on both sides in some papers only", "different": "more time on one side", "not_stated": "time on the two sides not stated"}
UNSOUND = "The research we could read doesn't settle it"          # the heading where a review has papers enough, and too few points
ABOUT = {"skills": ("component",), "facts": ("facts",), "both": ("component", "facts")}
START = {"all": 4, "chance_part": 4, "mostly": 3, "few": 2, "mixed": 2, "none": 2, "not_said": 2, "before_after": 1}          # points by how a review's learners were assigned
FIRM, LEAD = 3, 2                                                                                       # points for "go by the research", and for leading at all
ASSIGNED = {"mostly": "Not all of the review's studies assigned learners by chance.", "few": "Fewer than half of the review's studies are known to have assigned learners by chance.", "mixed": "Not all of the review's studies assigned learners by chance, and it doesn't say how many of these did.",
            "none": "None of these studies assigned learners by chance.", "not_said": "The review doesn't say whether learners were assigned by chance.", "before_after": "The review's studies had no comparison group."}
MINUS = {"missing_not_checked": "Whether studies that found nothing are missing wasn't checked, as far as we know.", "missing_matters": "Once missing small studies are allowed for, nothing may be left of it.",
       "learners_not_said": "The review doesn't say who the learners were.", "help_at_hand": "Learners may still have had this in front of them during the test, and the review doesn't say.",
       "range_not_checked": "Several results may come from the same learners, and the review doesn't say how it allowed for that.",
       "other_comparisons": "Part of the review compares something else."}
TEXTS = ("left_open", "note", "so_far", "pooled_by", "measured", "outcome", "finding")
# What an entry's own words may not say: that the two are equal, or that nothing is there. The report says it can't tell.
# Plain text and not compiled patterns: start_worlds.py describes every loaded module exactly before it shares a classroom, and it can't describe a compiled one.
NEVER = r"(?i)equally|equivalent|just as (?:good|well)|as good as|as well as|the same (?:effect|result|gain)|(?:makes?|is|are|was|were|has|have|there's) no (?:difference|effect)|doesn't matter|does not matter|—|–"

SOURCE = r"10\.\d{4,9}/\S+|ERIC ED\d+|https://\S+"


class Refused(ValueError):
    """An entry in levers.yaml `research` that its own numbers or words don't bear out."""


# ------------------------------------------------------------------------------------------------ the entries

def check(research: dict | None) -> dict:
    """The entries, unchanged, or Refused with the reason."""
    for choice, entries in (research or {}).items():
        if choice not in CHOICES:
            raise Refused(f"research.{choice}: no such choice (dont_know.CHOICES)")
        taken, named = set(), {}
        for e in entries:
            where = f"research.{choice} {e.get('values')}"
            problem = _problem(choice, e)
            if problem:
                raise Refused(f"{where}: {problem}")
            for who in [e["all_learners"]] if "all_learners" in e else LEARNERS if e.get("learners") == "not_given" else e.get("learners") or {"everybody": 0}:
                for about in ABOUT[e.get("about", "both")]:
                    same = (frozenset(e["values"]), who, about)
                    if (*same, e.get("outcome")) in taken:
                        raise Refused(f"{where}: two entries for the same pair and the same learners" + (", and the same outcome" if e.get("outcome") else ""))
                    if named.setdefault(same, "outcome" in e) != ("outcome" in e):
                        raise Refused(f"{where}: either every entry for a pair and its learners names its outcome, or none does")
                    taken.add((*same, e.get("outcome")))
    return research or {}


def _count(x, least=1):
    return isinstance(x, int) and not isinstance(x, bool) and x >= least


def _number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


LEAST_AND_PAPERS = ("papers", "experiments", "groups")


def points(e: dict) -> int:
    """How far a review can be trusted on this, 0 to 4."""
    return max(0, START[e["trust"]["assigned"]] - len(e["trust"].get("minus", [])))


def unsound(e) -> bool:
    """Open because of what the review is, not because of how little there is."""
    return bool(e) and e["kind"] == "too_little_research" and "trust" in e and points(e) < LEAD and (e["papers"] == "not_given" or all(e[k] >= n for k, n in LEAST.items()))


def why(e: dict) -> list:
    """What the reader has to know about it, in sentences."""
    return [s for s in [ASSIGNED.get(e["trust"]["assigned"]), *(MINUS[x] for x in e["trust"].get("minus", []))] if s] if "trust" in e else []


def _trust_problem(e):
    x = e.get("trust")
    if not e.get("review"):
        return "trust is for an entry that a review leads" if x is not None else None
    if not (isinstance(x, dict) and set(x) <= {"assigned", "minus"} and x.get("assigned") in START):
        return f"an entry that a review leads needs trust: assigned, one of {list(START)}, and minus, a list"
    minus = x.get("minus", [])
    if not (isinstance(minus, list) and set(minus) <= set(MINUS) and len(set(minus)) == len(minus)):
        return f"trust.minus lists some of {list(MINUS)}, once each"
    if e["kind"] == "no_difference_shown" and {"missing_not_checked", "missing_matters"} & set(minus):
        return "missing studies can't have made a no_difference_shown"
    if e["kind"] != "too_little_research" and points(e) < LEAD:
        return f"{points(e)} points are too few for a review to lead ({LEAD}): too_little_research, without a size"
    return None


def _none_found(e):
    """An entry for a pair that somebody searched for and found no experiment on that could be counted."""
    if e.get("about") not in ABOUT:
        return f"about must be one of {list(ABOUT)}"
    if not _count(e.get("searched"), 1990):
        return "searched must be the year of the search"
    more = set(e) - {"values", "kind", "about", *LEAST_AND_PAPERS, "searched", "pooled_by", "so_far", "also"}
    if more:
        return f"no experiment was found, so there is nothing to say in {sorted(more)}"
    also = e.get("also", [])
    if not (isinstance(also, list) and all(isinstance(x, str) and re.fullmatch(SOURCE, x) for x in also) and len(set(also)) == len(also)):
        return "also lists the sources so_far speaks of: a DOI, an ERIC number or a link, once"
    for k in ("pooled_by", "so_far"):
        if not (isinstance(e.get(k), str) and e[k].strip()):
            return f"{k} is required where no experiment was found: who looked, and what came nearest"
        if m := re.search(NEVER, e[k]):
            return f"{k} says {m.group(0)!r}: no entry may say that two choices are equal, or use a long dash"
    return None


def _problem(choice, e):
    values, kind = e.get("values"), e.get("kind")
    if not (isinstance(values, list) and len(values) == 2 and values[0] != values[1] and all(v in CHOICES[choice]["say"] for v in values)):
        return f"values must be two of {sorted(CHOICES[choice]['say'])}; the first is the side a plus sign favours"
    if kind not in KINDS:
        return f"kind {kind!r} is not one of {list(KINDS)}"
    if kind == "not_looked_up":
        return "not_looked_up carries nothing but the pair" if set(e) - {"values", "kind"} else None
    unknown = set(e) - {"values", "kind", "about", "learners", "papers", "experiments", "groups", "same_time", "searched", "sources", "review", "size", "interval", "spread", "also", "without_one_paper", "rests_on_one_paper", "results", "trust", "all_learners", "open_books", *TEXTS}
    if unknown:
        return f"unknown fields {sorted(unknown)}"
    if kind == "too_little_research" and all(_count(e.get(k), 0) and e[k] == 0 for k in LEAST_AND_PAPERS):
        return _none_found(e)
    if problem := _trust_problem(e):
        return problem
    unprinted = e.get("papers") == "not_given"
    only_results = unprinted and bool(e.get("review")) and e.get("experiments") == "not_given" and _count(e.get("results"), MANY)
    if unprinted and not (e.get("groups") == e.get("learners") == "not_given" and e.get("review") and (only_results or _count(e.get("experiments"), MANY) and "results" not in e) and (kind != "too_little_research" or points(e) < LEAD)):
        return f"papers: not_given is only for a published review of at least {MANY} experiments or results, and then groups and learners are not_given too"
    for k in () if only_results else ("experiments",) if unprinted else LEAST_AND_PAPERS:
        if not _count(e.get(k)):
            return f"{k} must be a count of 1 or more" + ("" if k == "experiments" else ", or all three of papers, groups and learners not_given where a review doesn't print them")
    if not unprinted and (e["experiments"] < e["papers"] or e["groups"] > e["papers"]):
        return "there can't be fewer experiments than papers, or more groups than papers"
    if "all_learners" in e and not (e["all_learners"] in LEARNERS and unprinted):
        return f"all_learners is one of {list(LEARNERS)}, and only for a published review that doesn't print its papers; elsewhere learners counts them"
    if "open_books" in e and not (e["open_books"] in ("closed", "counted") and kind != "too_little_research"):
        return "open_books is closed or counted, and only for an entry with a size"
    if e.get("about") not in ABOUT:
        return f"about must be one of {list(ABOUT)}"
    if e.get("same_time") not in TIMES:
        return f"same_time must be one of {list(TIMES)}"
    if not _count(e.get("searched"), 1990):
        return "searched must be the year of the search"
    if len(e.get("finding") or "") > LONGEST:
        return f"finding is one or two sentences, {LONGEST} characters at most"
    if "results" in e and not only_results and not (_count(e["results"], e["papers"]) and e.get("review")):
        return "results is for a review, and there can't be fewer of them than papers"
    who, counted = e.get("learners"), e.get("results", e["papers"])
    if who == "not_given" and not unprinted:
        if "results" not in e:
            return "learners: not_given is only for a published review with results"
    elif not unprinted and not (isinstance(who, dict) and who and set(who) <= set(LEARNERS) and all(_count(n) and n <= counted for n in who.values()) and sum(who.values()) >= counted):
        return f"learners must count the {'results' if 'results' in e else 'papers'} with each of {list(LEARNERS)}, and every one must be in it"
    elif not unprinted and "results" in e and sum(who.values()) != counted:
        return "learners add up to more than the results"
    if bool(e.get("sources")) == bool(e.get("review")):
        return "give either sources (one for each paper) or review (one published review)"
    src = e.get("sources") or [e["review"]]
    if not all(isinstance(s, str) and re.fullmatch(SOURCE, s) for s in src) or len(set(src)) != len(src):
        return "each source is a DOI, an ERIC number or a link, once"
    if e.get("sources") and len(src) != e["papers"]:
        return f"{e['papers']} papers and {len(src)} sources"
    also = e.get("also", [])
    if not (isinstance(also, list) and all(isinstance(x, str) and re.fullmatch(SOURCE, x) and x not in src for x in also)):
        return "also lists further sources (for note or so_far) that aren't counted as papers"
    for k in TEXTS:
        if k in e and not (isinstance(e[k], str) and e[k].strip()):
            return f"{k} must be text"
        if k in e and (m := re.search(NEVER, e[k])):
            return f"{k} says {m.group(0)!r}: no entry may say that two choices are equal, or use a long dash"
    if not e.get("pooled_by") or not e.get("measured"):
        return "pooled_by and measured are required"
    enough = unprinted or all(e[k] >= n for k, n in LEAST.items())
    if kind == "too_little_research":
        if enough and not (e.get("review") and points(e) < LEAD):
            return f"{e['experiments']} experiments from {e['groups']} groups are not too few (the least is {LEAST})"
        return "too_little_research prints no size: say in so_far what single papers found" if {"size", "interval", "spread", "without_one_paper", "rests_on_one_paper"} & set(e) else None
    if not enough:
        return f"{kind} needs at least {LEAST['experiments']} experiments from {LEAST['groups']} groups"
    size, iv = e.get("size"), e.get("interval")
    if not (_number(size) and isinstance(iv, list) and len(iv) == 2 and all(map(_number, iv)) and iv[0] < iv[1] and iv[0] <= size <= iv[1]):
        return "size and interval [low, high] are required, with the size inside the interval"
    if "so_far" in e:
        return "so_far is for too_little_research only"
    if "spread" in e and not (_number(e["spread"]) and e["spread"] >= 0):
        return "spread must be 0 or more"
    holds_zero = iv[0] <= 0 <= iv[1]
    if kind == "no_difference_shown" and not holds_zero:
        return "no_difference_shown, but the interval leaves out zero"
    if kind == "difference_shown" and holds_zero:
        return "difference_shown, but the interval holds zero"
    if kind == "difference_shown":
        out = e.get("without_one_paper")
        if out == "not_given":
            if not (e.get("review") and (unprinted or e["papers"] >= MANY) and "rests_on_one_paper" not in e):
                return f"without_one_paper: not_given is only for a published review of at least {MANY} papers, and then rests_on_one_paper stays away"
            return None if e.get("left_open") else "left_open is required: what the numbers leave open"
        if not (isinstance(out, list) and len(out) == 2 and all(map(_number, out)) and out[0] < out[1]):
            return "difference_shown needs without_one_paper: the interval with the paper left out that matters most"
        if e.get("rests_on_one_paper") is not (out[0] <= 0 <= out[1]):
            return "rests_on_one_paper must be true when the interval without one paper holds zero, and false when it doesn't"
    elif {"without_one_paper", "rests_on_one_paper"} & set(e):
        return "without_one_paper and rests_on_one_paper are for difference_shown only"
    return None if e.get("left_open") else "left_open is required: what the numbers leave open"


# ------------------------------------------------------------------------------------------------ the choices, in everyday words

def _choice(title, say, side=None, runs_as=None, gap=None, applies=None, depends=None):
    """depends: what the answer depends on, for a choice whose entries differ by something else than what learners should be able to do. applies: for a choice whose research is about one version of it only, and the design's own version can't be read: a sentence that opens the finding. The advice then leans at most. gap: value -> what LearnerSim has no rule for there, where it runs the value as something that means something else. say: what a design does. side: a short name for each side, for a choice that has entries. runs_as: by engine, value -> what LearnerSim runs in its place."""
    return {"title": title, "say": say, "side": side or say, "runs_as": runs_as or {}, "gap": gap or {}, "applies": applies, "depends": depends}


def _onoff(title, on, off, engines=("component", "facts"), side=None, applies=None, depends=None):
    return _choice(title, {"yes": on, "no": off}, side, {eng: {"yes": "no"} for eng in engines}, applies=applies, depends=depends)


BOTH = ("component", "facts")
CHOICES = {
    "feedback_type": _choice("what learners are told after a try",
                             {"explanation": "says why the answer is right", "immediate_correct": "shows the right answer only", "refutation": "takes the wrong idea apart",
                              "corrective": "says what went wrong and how to fix it", "epistemic": "asks for the reasons behind the learner's own answer", "feed_forward": "says what to do next",
                              "kr": "says only right or wrong", "none": "says nothing"},
                             {"explanation": "an explained answer", "immediate_correct": "the bare answer", "refutation": "taking the wrong idea apart",
                              "corrective": "saying what went wrong", "epistemic": "asking for reasons", "feed_forward": "saying what to do next", "kr": "right or wrong only", "none": "saying nothing"},
                             # being told right or wrong is feedback: "none" is only what runs in its place for skills. Word lists have a rule with a source for it (levers.yaml, feedback.kr), so it isn't listed there
                             # corrective, epistemic and feed_forward: the nearest kind there is (levers.yaml, feedback.<kind>). For skills right or wrong itself runs as nothing said, and so do the two that run as it
                             {"component": {"explanation": "immediate_correct", "corrective": "immediate_correct", "epistemic": "none", "feed_forward": "none", "kr": "none"},
                              "facts": {"explanation": "immediate_correct", "refutation": "immediate_correct", "corrective": "immediate_correct", "epistemic": "kr", "feed_forward": "kr"}},
                             {"kr": "what learners gain from being told right or wrong", "corrective": "what learners gain from being told what went wrong and how to fix it",
                              "epistemic": "what learners gain from being asked for their reasons", "feed_forward": "what learners gain from being told what to do next"}),
    "feedback_timing": _choice("feedback at once or later", {"immediate": "gives feedback at once", "delayed": "gives feedback later"},
                               {"immediate": "feedback at once", "delayed": "later feedback"}, {eng: {"delayed": "immediate"} for eng in BOTH}),
    "self_explanation": _onoff("asking learners to explain", "asks learners to explain", "doesn't ask", side={"yes": "asking learners to explain", "no": "not asking"}),
    "learner_choice": _onoff("who chooses the practice", "lets learners choose what or how to practise", "sets the practice for them",
                             side={"yes": "letting learners choose", "no": "choosing for them"}),
    "difficulty_order": _choice("the order of easy and hard tasks", {"mixed": "mixes easy and hard tasks", "easy_first": "puts easy tasks first", "hard_first": "puts hard tasks first"},
                                {"mixed": "a mix", "easy_first": "easy tasks first", "hard_first": "hard tasks first"},
                                {eng: {"easy_first": "mixed", "hard_first": "mixed"} for eng in BOTH}),
    "gap_minutes": _choice("short breaks between tries on the same day", {"minutes": "leaves a gap of some minutes between tries", "none": "leaves no gap between tries"},
                           {"minutes": "a short break", "none": "no break"}, {eng: {"minutes": "none"} for eng in BOTH}),
    "timed": _onoff("a time limit on each try", "sets a time limit", "sets none", side={"yes": "a time limit", "no": "no time limit"}, applies="This is about a time limit while practising, not in a test."),
    "points": _onoff("points for finishing", "gives points", "gives none", side={"yes": "points, badges and other game elements", "no": "none of them"},
                     # the research mixes points, badges, ranking lists and stories, given for finishing or for doing well; a design here gives points for finishing only
                     applies="This is about points, badges, ranking lists and other game elements together. No review was found on points for finishing alone."),
    "peer_discussion": _onoff("talking it over with other learners", "has learners talk it over", "doesn't", side={"yes": "talking it over with others", "no": "working alone"}),
    "pack_gate": _onoff("waiting until learners are ready for the next part", "waits", "goes on at a fixed day", side={"yes": "waiting until learners are ready", "no": "going on at a fixed day"},
                        # what a design waits for is free text (advance_when), and free text is never read here: "mastery of pack 1" and "the class has finished" look the same
                        applies="This is about waiting until learners reach a set level on a test. If your design waits for something else, it doesn't apply."),
    # principles a design names (compile.py gives them no lever)
    "principle:productive-failure": _onoff("trying a problem before being taught", "has learners try a problem before they are taught", "doesn't ask for that", side={"yes": "a problem first", "no": "teaching first"}),
    "principle:growth-mindset-messaging": _onoff("a growth-mindset message", "tells learners that ability can grow", "doesn't", side={"yes": "a growth-mindset message", "no": "none"}),
    # a principle by name: what the design does first, or what its goal is for, isn't said
    "principle:concrete-to-abstract": _onoff("starting concrete and moving to the abstract", "starts with concrete things or examples", "doesn't ask for that", side={"yes": "starting concrete", "no": "starting abstract"},
                                             applies="This is about meeting an idea first in things, pictures or an everyday case and then in symbols or a rule, against meeting it in symbols or the rule first."),
    "principle:goal-setting": _onoff("setting a goal", "sets a goal, or has learners set one", "doesn't ask for that", side={"yes": "having a goal", "no": "having none"},
                                     applies="This is about a goal for marks or for work to be done, set by the learner or for them."),
    "principle:belonging": _onoff("a message that learners belong here", "tells learners that they belong here", "doesn't", side={"yes": "a belonging message", "no": "none"},
                                  applies="This is about a short exercise which tells learners at a new school or college that most people worry at first about fitting in, and that this passes."),
    "principle:dual-coding": _onoff("pictures or diagrams with the words", "shows pictures or diagrams with the words", "doesn't ask for that", side={"yes": "words with pictures", "no": "words alone"}),
    "principle:split-attention": _onoff("keeping the parts of a task together", "keeps together what learners must read together", "doesn't ask for that", side={"yes": "parts laid out together", "no": "parts laid out apart"}),
    # a feature by name. A design names it or doesn't, so an arm without it is an arm where practice doesn't count
    "feature:graded": _onoff("practice that counts toward the grade", "counts it", "doesn't count it", side={"yes": "practice that counts", "no": "practice that doesn't count"},
                             applies="This is about practice that counts for a small part of a course grade, against the same practice that doesn't count."),
    # an AI helper: one that gives the answer when asked and one that only prompts are two features, because the research on them differs
    "feature:ai_answers": _onoff("an AI helper that gives answers", "has one", "has none", side={"yes": "practice with the helper", "no": "practice without it"},
                                 applies="This is about a chatbot or other AI that gives full answers when asked, at hand during practice and not in the test."),
    "feature:ai_prompts": _onoff("an AI helper that only prompts", "has one", "has none", side={"yes": "practice with the helper", "no": "practice without it"},
                                 applies="This is about a chatbot or other AI set up to ask questions or give hints and to hold the answer back, at hand during practice and not in the test."),
    # how hard practice is aimed to be: no field sets it, so a design names it
    "feature:very_easy_practice": _onoff("very easy practice", "keeps practice very easy", "doesn't", side={"yes": "very easy practice", "no": "harder practice"},
                                         applies="This is about practice set so that learners get nearly every answer right, against practice where they get more of them wrong."),
    # help that thins out. Worked steps that get fewer from session to session have a field and a rule (assist_share); these three are what that rule doesn't cover. What the other side gets decides, so each has an entry for each
    "feature:fading_prompts": _onoff("prompts that thin out", "takes its prompts away bit by bit", "doesn't", side={"yes": "prompts that thin out", "no": "the other side"},
                                     applies="This is about written prompts, question frames or steps for working that get fewer as learners go on. It isn't about worked examples.", depends="It depends on what the others get"),
    "feature:fading_steps": _onoff("worked steps taken out one by one", "takes out one step after another from problem to problem", "doesn't", side={"yes": "steps taken out one by one", "no": "the other side"},
                                   applies="This is about worked steps taken out one by one within a set of problems. LearnerSim itself only gives fewer worked steps from one session to the next.", depends="It depends on what the others get"),
    "feature:shrinking_cues": _onoff("word cues that get shorter", "shows less of the word at each try", "doesn't", side={"yes": "cues that get shorter", "no": "the whole word each time"},
                                     applies="This is about learning words with a cue that loses letters from try to try, against seeing the whole word each time."),
    # learners who make up the material
    "feature:own_examples": _onoff("learners making up their own examples", "has learners make up examples", "doesn't", side={"yes": "their own examples", "no": "the other side"},
                                   applies="This is about learners who make up examples of an idea or a definition they are studying.", depends="It depends on what the others get"),
    "feature:own_questions": _onoff("learners writing their own questions", "has learners write questions", "doesn't", side={"yes": "writing questions", "no": "the other side"},
                                    applies="This is about learners who write questions about a text or a lecture, and mostly answer them too.", depends="It depends on what the others do"),
    # tests and class time. LearnerSim simulates practice from memory on chosen days; it has no rule for a quiz as an event, a test on earlier units, a second try or where a lesson happens
    "feature:quizzes": _onoff("quizzes during the course", "gives quizzes", "gives none", side={"yes": "having quizzes", "no": "having none"},
                              applies="This is about quizzes as a part of the course, against none. LearnerSim can simulate the practice a quiz gives if you add it as practice, but not what a quiz does beyond that."),
    "feature:more_quizzes": _onoff("quizzes more or less often", "gives quizzes more often", "gives them less often", side={"yes": "more quizzes", "no": "fewer quizzes"},
                                   applies="This is about giving quizzes more or less often, where both sides have some."),
    "feature:cumulative_tests": _onoff("tests that go back to earlier units", "has its tests go back to earlier units", "doesn't", side={"yes": "tests that go back", "no": "tests on the latest unit"},
                                       applies="This is about quizzes or tests during a course that also cover earlier units, against ones on the latest unit only."),
    "feature:retakes": _onoff("a second try at a test", "lets learners take a test again", "gives one try", side={"yes": "a second try", "no": "one try"},
                              applies="This is about letting learners take a test again, with nothing else added. It isn't about having to pass before going on."),
    "feature:class_activities": _onoff("activities in class instead of a lecture", "has learners answer, discuss or solve problems in class", "doesn't", side={"yes": "activities in class", "no": "lectures"},
                                       applies="This is about class time in which students answer, discuss or solve problems, against class time spent mostly listening."),
    "feature:lessons_at_home": _onoff("lessons at home and practice in class", "gives lessons at home and practice in class", "gives lessons in class", side={"yes": "lessons at home", "no": "lessons in class"},
                                      applies="This is about meeting new material at home, mostly by video, and practising in class, against being taught it in class."),
    # words with pictures: spoken or printed, and both at once
    "feature:narration": _onoff("spoken words instead of printed ones", "speaks the words", "doesn't", side={"yes": "a voice", "no": "print"},
                                applies="This is about pictures or animations explained by a voice, against the same words in print.", depends="It depends on who sets the pace, the lesson or the learner"),
    "feature:narration_with_full_text": _onoff("printing the words a voice is speaking", "prints them too", "doesn't", side={"yes": "speech with the same words in print", "no": "speech alone"},
                                               applies="This is about pictures or animations explained by a voice, with every word also printed on the screen or not."),
    "principle:redundancy": _onoff("leaving out print that repeats the voice", "leaves it out", "doesn't ask for that", side={"yes": "speech alone", "no": "speech with the same words in print"},
                                   applies="This is about pictures or animations explained by a voice, with every word also printed on the screen or not."),
    "principle:elaboration": _onoff("asking learners why something is so", "asks learners why a fact is so", "doesn't ask for that", side={"yes": "asking why", "no": "reading"},
                                    applies="This is about asking why a stated fact is so, while learners learn facts or read a text. It isn't about explaining the steps of a problem."),
    "presentation": _choice("how the parts of a task are laid out", {"integrated": "puts them together", "split": "sets them apart", "split-1": "sets some of them apart", "unset": "doesn't say"},
                            {"integrated": "parts laid out together", "split": "parts laid out apart", "split-1": "some parts apart", "unset": "a layout that isn't said"},
                            runs_as={eng: {v: "unset" for v in ("integrated", "split", "split-1")} for eng in BOTH}),
    # word lists only: the engine for skills has a rule for these
    "leaderboard": _onoff("a public leaderboard", "has one", "has none", ("facts",), side={"yes": "a leaderboard", "no": "none"}),
    "order": _choice("mixing skills or doing one at a time", {"blocked": "does one at a time", "interleaved": "mixes them"}, side={"blocked": "one kind at a time", "interleaved": "mixing the kinds"}, runs_as={"facts": {"interleaved": "blocked"}}),
    "hints": _choice("hints", {"on": "allows hints", "off": "allows none"}, runs_as={"facts": {"off": "on"}}),
    "worked_steps": _onoff("steps worked out for the learner", "shows worked steps", "shows none", ("facts",)),
    "time_budget": _onoff("a limit on practice time", "limits it", "doesn't", ("facts",)),
}
KNOWN = {"name", "pack", "principles", "features", "activity", "sessions", "attempts_per_skill", "assist_share", "order", "hints", "feedback", "mastery", "time_budget_min", "social", "self_explanation",
         "presentation", "difficulty_order", "gap_minutes", "sequencing_control", "skills"}


def read(arm: dict, population: dict, principle_levers: dict) -> dict:
    """choice -> the values an arm's phases take, in order, a run of the same value once. arm: as compile.adapt (and expand_catalogue) returns it."""
    rows: dict = {}

    def put(choice, value):
        got = rows.setdefault(choice, [])
        if not got or got[-1] != value:
            got.append(value)
    flags = {"self_explanation": lambda p: bool(p.get("self_explanation")) or "self-explanation" in (p.get("principles") or []), "timed": lambda p: "timed" in (p.get("features") or []),
             "points": lambda p: "points_for_completion" in (p.get("features") or []), "peer_discussion": lambda p: bool((p.get("social") or {}).get("peer_discussion")),
             "leaderboard": lambda p: bool((p.get("social") or {}).get("leaderboard")) or "public_ranking" in (p.get("features") or []), "time_budget": lambda p: bool(p.get("time_budget_min")),
             "learner_choice": lambda p: p.get("sequencing_control", population.get("sequencing_control")) == "learner"}
    for ph in arm["phases"]:
        act = ph.get("activity", "retrieval")
        for choice, on in flags.items():
            if on(ph) or act != "lesson":          # a lesson counts only where it has the thing
                put(choice, "yes" if on(ph) else "no")
        for f in sorted(set(ph.get("features") or []) - {"timed", "points_for_completion", "public_ranking"}):
            put(f"feature:{f}", "yes")
        for p in ph.get("principles") or []:
            if not principle_levers.get(p, ["?"]):
                put(f"principle:{p}", "yes")
        for k in sorted(set(ph) - KNOWN):
            put(f"field:{k}", str(ph[k]))
        for k in sorted(set(ph.get("social") or {}) - {"leaderboard", "peer_discussion"}):
            put(f"field:social.{k}", str(ph["social"][k]))
        if act == "lesson":
            continue
        put("presentation", ph.get("presentation", "unset"))
        put("gap_minutes", f"{ph['gap_minutes']:g} minutes" if ph.get("gap_minutes") else "none")
        put("difficulty_order", ph.get("difficulty_order", "mixed"))
        put("order", ph.get("order", "blocked"))
        put("hints", {True: "on", False: "off"}.get(ph.get("hints", "on"), ph.get("hints", "on")))
        share = ph.get("assist_share", 1.0 if act == "worked_example" else 0.0)
        put("worked_steps", "yes" if any(x > 0 for x in (share if isinstance(share, list) else [share])) else "no")
        if act != "restudy":
            fb = ph.get("feedback") or {}
            kind = "none" if fb.get("timing") == "none" else fb.get("type", "immediate_correct")
            put("feedback_type", kind)
            if kind != "none":
                put("feedback_timing", fb.get("timing", "immediate"))
    put("pack_gate", "yes" if any(u.get("advance_when") for u in arm.get("pattern_uses") or []) else "no")
    return {k: tuple(v) for k, v in rows.items()}


def _reduce(choice, value):
    return "minutes" if choice == "gap_minutes" and value != "none" else value


def differences(a: dict, b: dict, engine: str) -> list:
    """What two arms (read) differ in and LearnerSim can't feel: [{choice, a, b, pair, part}]. pair: the two values compared, a's first, or None when no single pair describes the difference."""
    out = []
    for choice in [c for c in CHOICES if c in a or c in b] + sorted((set(a) | set(b)) - set(CHOICES)):
        free = choice not in CHOICES
        absent = ("no",) if free or choice.startswith(("principle:", "feature:")) else ()
        x, y = a.get(choice, absent), b.get(choice, absent)
        if x == y or not x or not y:          # nothing differs, or one side has no such phase, which is another difference
            continue
        ux, uy = set(x), set(y)
        runs_as = {} if free else CHOICES[choice]["runs_as"].get(engine, {})
        if not free and not any(_reduce(choice, v) in runs_as for v in (ux ^ uy or ux)):
            continue
        pair, part = None, False
        if len(ux) == len(uy) == 1:
            pair = (x[0], y[0])
        elif len(ux | uy) == 2 and 1 in (len(ux), len(uy)):
            part = True
            pair = (next(iter(ux - uy)), y[0]) if len(uy) == 1 else (x[0], next(iter(uy - ux)))
        out.append({"choice": choice, "a": list(x), "b": list(y), "pair": list(pair) if pair else None, "part": part})
    return out


# ------------------------------------------------------------------------------------------------ what the simulated difference covers

def covered(plan: dict, a: str, b: str) -> list:
    """What the two arms differ in and LearnerSim runs differently, in everyday words. Empty: the two arms are the same run."""
    facts = plan["engine"] == "facts"
    as_run = {**CHOICES["feedback_type"]["runs_as"]["facts" if facts else "component"], "kr": "none"}

    def told(kind):          # what it ends up as: in a word list a kind can run as right or wrong only, which itself runs as nothing said
        return told(as_run[kind]) if kind in as_run else kind

    def form(name):
        ses = next(x for x in plan["arms"] if x["name"] == name)["sessions"]
        ops = [[o for o in s["ops"]] for s in ses]

        def each(fn, tries=False):
            return [[fn(o) for o in s if o["op"] == "practice" and not (tries and o["activity"] == "restudy")] for s in ops]
        d = {"the days on which learners practise": [s["day"] for s in ses],
             "what learners do in each session": [["lesson" if o["op"] == "lesson" else "restudy" if o["activity"] == "restudy" else "retrieval" if facts else o["activity"] for o in s] for s in ops],
             "how much they practise in a session": each(lambda o: (o["attempts_per_skill"] if not o["mastery"] else None, o["mastery"])),
             "what learners are told after a try": each(lambda o: told(o["feedback"]), True),
             "reading why an answer is right (by assumption)": each(lambda o: bool(o.get("explained_as_study")), True)}
        if any("skills" in o for x in plan["arms"] if x["name"] in (a, b) for s in x["sessions"] for o in s["ops"]):
            d["which skills they work on, and when"] = [[o.get("skills") for o in s] for s in ops]
        if not facts:
            d |= {"steps worked out for the learner": each(lambda o: o["assist"]), "mixing skills or doing one at a time": each(lambda o: o["order"]), "hints": each(lambda o: o["hints"]),
                  "a limit on practice time": each(lambda o: o["budget_s"]), "a public leaderboard": [next(x for x in plan["arms"] if x["name"] == name)["leaderboard"]]}
        return d
    def order(v):          # the values in order, a run of the same one once: two arms with sessions of another number or shape still agree in what they do in them
        flat = [json.dumps(o, sort_keys=True) for s in v for o in (s if isinstance(s, list) else [s])]
        return [o for i, o in enumerate(flat) if not i or o != flat[i - 1]]
    x, y = form(a), form(b)
    apart = [k for k in x if x[k] != y[k]]
    amount = ("the days on which learners practise", "how much they practise in a session")
    return [k for k in apart if k in amount or order(x[k]) != order(y[k])] or apart          # never empty while the runs differ


# ------------------------------------------------------------------------------------------------ the words

def places(d: float) -> int:
    """A size in standard deviations as places in a line of 100: how far the learner in the middle moves, if scores are spread in the usual bell shape."""
    return round(100 * abs(math.erf(d / math.sqrt(2)) / 2))


def _places(d):
    n = places(d)
    return f"{n} place{'' if n == 1 else 's'}"


def _plural(n, one, many=None):
    return f"{n} {one if n == 1 else many or one + 's'}"


def population_groups(ages) -> list:
    lo, hi = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    return [g for g, on in (("under_6", lo < 6), ("school_pupils", lo < 18 and hi >= 6), ("adults", hi > 18 or lo >= 18)) if on]


def _had(e, group) -> int:
    """How many papers or results had this kind of learner. 0 where the review doesn't say; 1 where it only says that all were of this kind."""
    if "all_learners" in e:
        return int(e["all_learners"] == group)
    return 0 if e.get("learners") == "not_given" else (e.get("learners") or {}).get(group, 0)


def find(research: dict, diff: dict, engine: str, groups: list) -> list:
    """The entries for a difference: none (not looked up), one, or one for each outcome. Of several for the pair and the outcome, the one with the most of the design's learners in it."""
    if not diff["pair"]:
        return []
    pair = {_reduce(diff["choice"], v) for v in diff["pair"]}
    hits = [e for e in research.get(diff["choice"], []) if set(e["values"]) == pair and engine in ABOUT[e.get("about", "both")]]
    best = {o: max((e for e in hits if e.get("outcome") == o), key=lambda e: sum(_had(e, g) > 0 for g in groups)) for o in dict.fromkeys(e.get("outcome") for e in hits)}
    return [e for o, e in best.items() if o or len(best) == 1] or list(best.values())[:1]


def _whom(e, groups):
    """(does the research cover the design's learners, a sentence where it doesn't)"""
    if not e["papers"]:
        return None, None
    if "all_learners" in e:
        others = [LEARNERS[g] for g in groups if g != e["all_learners"]]
        return (False, f"**This research is on others:** {LEARNERS[e['all_learners']]}. Yours include {' and '.join(others)}, and whether it holds for them is not known.") if others else (True, None)
    if e["papers"] == "not_given" and e["experiments"] != "not_given":
        return None, "The review doesn't say how many papers these studies are from, how many learners they had, or how old those were."
    if e["learners"] == "not_given":
        return None, "The review doesn't say which learners these results are from."
    has, need = e["learners"], 1 if e["kind"] == "too_little_research" else COVERS
    if all(has.get(g, 0) >= need for g in groups):
        return True, None
    none = [LEARNERS[g] for g in groups if not has.get(g)]
    if none:
        return False, f"**This research is on others:** {' and '.join(LEARNERS[g] for g in has)}. Yours include {' and '.join(none)}, and whether it holds for them is not known."
    few = ", and ".join(f"only {has[g]} of the {e.get('results', e['papers'])} {'results' if 'results' in e else 'papers'} had {LEARNERS[g]}" for g in groups if has[g] < need)
    return False, f"**This research is mostly on others:** {few}. Whether it holds for your learners is not known."


def _still(e, side):
    """How big a difference could still be. The likely range chooses the sentence."""
    lo, hi = e["interval"]
    if max(-lo, hi) <= SMALL:
        return f"If there is a difference, it is small: on average, {side} is likely between {_places(lo)} behind and {_places(hi)} ahead in a line of 100."
    could = f"On average, {side} could still be anywhere from {_places(lo)} behind to {_places(hi)} ahead in a line of 100"
    if -lo <= CLEAR:
        return f"{could}: it may help by an amount that matters, and is unlikely to hurt by one."
    if hi <= CLEAR:
        return f"{could}: it may hurt by an amount that matters, and is unlikely to help by one."
    return f"{could}, so it may matter either way."


def says(e: dict | None, choice: str) -> str:
    """The finding, in a few sentences. The figures stand apart."""
    if e is None or e["kind"] == "not_looked_up":
        return "Nobody here has looked."
    chance = " that assigned learners by chance" if (e.get("trust") or {}).get("assigned") == "chance_part" else ""
    side, n = CHOICES[choice]["side"], f"{e['results']} results from the studies in a review{chance}" if e["experiments"] == "not_given" else f"{e['results']} results from a review of {e['papers']} papers" if "results" in e else _plural(e["experiments"], "study", "studies") + chance if e["papers"] == "not_given" else _plural(e["experiments"], "experiment") + chance
    if e["kind"] == "too_little_research" and not e["papers"]:
        return f"We looked and found no experiment on these two that we could read and count. Nearest, and not enough to go by: {e['so_far']}"
    told = "".join(f" {s}" for s in why(e))
    if unsound(e):
        return f"There is research on these two, but what we could read doesn't settle which is better.{told}" + (f" {e['so_far']}" if e.get("so_far") else "")
    if e["kind"] == "too_little_research":
        groups = _plural(e["groups"], "research group")
        few = f"We found only {n}, by {groups}: too few" if e["experiments"] < LEAST["experiments"] else f"We found {n}, but by only {groups}: too little"
        return f"{few} to say which is better." + told + (f" So far, and not enough to go by: {e['so_far']}" if e.get("so_far") else "")
    if e["kind"] == "no_difference_shown":
        out = f"{n}, no difference shown. That doesn't mean they work equally well. {_still(e, side[e['values'][0]])}"
    else:
        up = e["size"] > 0
        one = (" The review doesn't say how much rests on any one paper." if e["without_one_paper"] == "not_given" else
               ("" if not e["rests_on_one_paper"] else " Most of this comes from one paper; without it, the others can't settle it." if 2 * (e["experiments"] - e["papers"] + 1) > e["experiments"] else
                " Without one of the papers, the others can't settle it."))
        near, far = sorted(places(x) for x in e["interval"])
        out = (f"{n}: {side[e['values'][0 if up else 1]]} did better than {side[e['values'][1 if up else 0]]}, by about {_places(e['size'])} in a line of 100 on average (likely {near} to {far}). "
               f"It is in none of the numbers below.{one}")
    if e.get("spread", 0) >= SMALL:
        out += " Studies differ a lot, so a single course could come out quite differently."
    return out + told + (f" {e['finding']}" if e.get("finding") else "")


def advice(e: dict | None, choice: str) -> str:
    """What the reader can do about it."""
    if e is None or e["kind"] == "not_looked_up":
        return "Don't read anything into it."
    if e["kind"] == "too_little_research":
        return "Treat it as open. If it matters to you, try both and compare."
    small = "size" in e and max(map(abs, e["interval"])) <= SMALL
    if e["kind"] == "difference_shown" and small:
        return "The difference is small. Choose on time, cost or what suits your learners."
    if e["kind"] == "difference_shown":
        side = CHOICES[choice]["side"][e["values"][0 if e["size"] > 0 else 1]]
        return f"{f'Lean towards {side}' if e.get('rests_on_one_paper', True) or CHOICES[choice]['applies'] or 'trust' in e and points(e) < FIRM else 'Go by the research'}{'' if e.get('learners') == 'not_given' and 'all_learners' not in e else ', for learners like those studied'}."
    if small:
        return "Choose on time, cost or what suits your learners."
    return "If it matters to you, try both and compare. Otherwise choose on time, cost or what suits your learners."


NUMBER = {2: "two", 3: "three", 4: "four", 5: "five"}


def figures(e: dict, choice: str) -> str:
    if not e["papers"]:
        return f"none; searched in {e['searched']} by {e['pooled_by']}." + (f" Named above: {', '.join(e['also'])}." if e.get("also") else "")
    size = "" if "size" not in e else f"{e['size']:+.2f} SD for {CHOICES[choice]['side'][e['values'][0]]}, likely range {e['interval'][0]:+.2f} to {e['interval'][1]:+.2f}" + (f", spread between studies {e['spread']:.2f}" if "spread" in e else "") + "; "
    whom = f"all with {LEARNERS[e['all_learners']]}" if "all_learners" in e else "learners not given" if e["learners"] == "not_given" else ", ".join(f"{n} with {LEARNERS[g]}" for g, n in e["learners"].items())
    unsaid = f"papers and research groups not given; {whom}" if "all_learners" in e else "papers, research groups and learners not given"
    count = f"{e['results']} results (studies, {unsaid}); several results can come from the same study" if e["experiments"] == "not_given" else f"{_plural(e['experiments'], 'study', 'studies')} ({unsaid})" if e["papers"] == "not_given" else f"{e['results']} results ({whom}) from {e['papers']} papers; several results can come from the same study" if "results" in e else f"{_plural(e['papers'], 'paper')} ({whom}), {_plural(e['experiments'], 'experiment')}"
    out = f"{size}{count}; {TIMES[e['same_time']]}; tested on {e['measured']}; searched in {e['searched']}; put together by {e['pooled_by']}."
    out += f" Without the paper that matters most: {e['without_one_paper'][0]:+.2f} to {e['without_one_paper'][1]:+.2f} SD." if isinstance(e.get("without_one_paper"), list) else ""
    out += f" {e['note']}" if e.get("note") else ""
    out += f" Still open: {e['left_open']}" if e.get("left_open") else ""
    return out + f" Sources: {', '.join((e.get('sources') or [e['review']]) + e.get('also', []))}."


OPTION = {False: "LearnerSim has an option, off by default, that counts an explanation as a short worked example (`EVALUATOR_EXPLAINED_AS_STUDY=1`). What it gives is an assumption, not a finding.",
          True: "The option that counts an explanation as a short worked example is on. The number LearnerSim gives for it below is an assumption, not a finding."}


def _does(arm, values, compared, say):
    """`arm` does this; or, where the arm is mixed, does it in part of the practice."""
    if len(set(values)) == 1:
        return f"`{arm}` {say(values[0])}"
    return f"`{arm}` {say(compared)} in part of the practice" if compared else f"`{arm}` " + ", then ".join(map(say, values))


DEPENDS = "It depends on what you want learners to be able to do"


def _gap(d, choice, engine, covers):
    """What LearnerSim has no rule for on one side, and what its number below is therefore not about. None where the research and the number are about the same two things."""
    if not choice or not d["pair"] or engine not in choice["runs_as"]:
        return None
    runs = choice["runs_as"][engine]
    without = [v for v in d["pair"] if v in choice["gap"] and v in runs]
    if not without:
        return None
    if len(without) == 2:
        a, b = without
        tail = " The simulated difference below is about those two, and shows what neither kind of feedback does." if covers and runs[a] != runs[b] else ""
        how = f"both as {choice['side'][runs[a]]}" if runs[a] == runs[b] else f"the first as {choice['side'][runs[a]]} and the second as {choice['side'][runs[b]]}"
        return f"LearnerSim has no rule yet for {choice['gap'][a]}, nor for {choice['gap'][b]}. It runs {how}.{tail}"
    v = without[0]
    w = next(x for x in d["pair"] if x != v)
    if covers and w != runs[v]:
        return f"LearnerSim has no rule yet for {choice['gap'][v]}. It runs that side as {choice['side'][runs[v]]}, so the simulated difference below doesn't show what this feedback does."
    return f"LearnerSim has no rule yet for {choice['gap'][v]}." + ("" if v == "kr" else f" It runs that side as {choice['side'][runs[v]]}.")


def heading(e) -> str:
    return UNSOUND if unsound(e) else KINDS[e["kind"] if e else "not_looked_up"]


def _found(e, choice, groups):
    """What one entry says, for the report and for other tools."""
    known = e is not None and e["kind"] != "not_looked_up"
    covers, whom = _whom(e, groups) if known else (None, None)
    return {"kind": e["kind"] if e else "not_looked_up", "says": says(e, choice), "what_you_can_do": advice(e, choice), "about_your_learners": covers, "for_whom": whom, "research": e, "figures": figures(e, choice) if known else None}


def for_pair(plan: dict, choices: dict, research: dict, a: str, b: str, ages) -> dict | None:
    """The part of the report on arm a against arm b, for people and for other tools; None when LearnerSim can feel everything they differ in. choices: {arm: read(arm)}."""
    diffs = differences(choices[a], choices[b], plan["engine"])
    if not diffs:
        return None
    groups, items, felt = population_groups(ages), [], covered(plan, a, b)
    for d in diffs:
        c = CHOICES.get(d["choice"])
        found = [_found(e, d["choice"], groups) for e in find(research, d, plan["engine"], groups) or [None]]
        one, by_outcome = found[0], None
        if one["research"] and one["research"].get("outcome"):
            by_outcome = [{"outcome": f["research"]["outcome"], "heading": heading(f["research"]), **f} for f in found]
            apart = len({(f["kind"], f["kind"] == "difference_shown" and f["research"]["size"] > 0) for f in found}) > 1
            one = {"kind": "depends" if apart else one["kind"], "says": f"{(c and c['depends']) or DEPENDS}." if apart else None, "what_you_can_do": None, "about_your_learners": None, "for_whom": None, "research": None, "figures": None}
        if c and c["applies"] and found[0]["research"]:
            one["says"] = " ".join(x for x in (c["applies"], one["says"]) if x)
        say = (lambda v: c["say"].get(_reduce(d["choice"], v), v)) if c else (lambda v: {"yes": "has it", "no": "doesn't"}.get(v, v))
        on = bool(plan.get("explained_as_study"))          # the option exists for ages 8 to 11 in school maths only
        option = d["choice"] == "feedback_type" and "explanation" in d["a"] + d["b"] and plan["engine"] == "component" and plan["range_uncertainty"]["in_range"] and not plan["out_of_range"]
        items.append({"choice": d["choice"], "title": c["title"] if c else d["choice"].split(":", 1)[1].replace("-", " ").replace("_", " "), "values": {a: d["a"], b: d["b"]},
                      "in_words": {a: _does(a, d["a"], d["pair"] and d["pair"][0], say), b: _does(b, d["b"], d["pair"] and d["pair"][1], say)}, "in_part_of_the_practice": d["part"], "kind": one["kind"],
                      "heading": "It depends" if one["kind"] == "depends" else heading(found[0]["research"]) if len({heading(f["research"]) for f in found}) == 1 else KINDS[one["kind"]], "says": one["says"], "what_you_can_do": one["what_you_can_do"], "about_your_learners": one["about_your_learners"], "for_whom": one["for_whom"],
                      "option": OPTION[on] if option else None, "simulated_by_assumption": option and on, "research": one["research"], "figures": one["figures"],
                      **({"by_outcome": by_outcome} if by_outcome else {}), **({"no_rule_for": g} if (g := _gap(d, c, plan["engine"], felt)) else {})})
    return {"arm": a, "vs": b, "simulated_difference_covers": felt, "not_simulated": items}


GLOSS = ("*How to read the figures.* A line of 100: picture 100 learners in order of their score; 9 places ahead means that the learner in the middle moves up past 9 others. This is worked out from SD (standard deviation), the "
         "scale researchers use, and assumes bell-shaped scores. 0.2 SD is often called small, 0.5 middling, 0.8 large. Likely range: where the real average probably lies (a 95% interval).")
OPEN_BOOKS = ("*Were books open in the tests?* Many sources don't say, and then the average is a little less sure than its likely range shows. Allowing for that would move the ends of a range by no more than about 0.02 SD, "
              "and by up to about 0.13 SD on the least kind assumptions. These numbers are our judgement: nobody has measured them.")
TITLE = "What LearnerSim can't tell you here, and what the research says"


def render(blocks: list) -> list:
    """Lines of markdown for the top of the report. Nothing when there is nothing to say."""
    if not blocks:
        return []
    L = [f"## {TITLE}", ""]
    for b in blocks:
        a, ref, covers, n = b["arm"], b["vs"], b["simulated_difference_covers"], len(b["not_simulated"])
        L += [f"### {a} against {ref}", ""]
        if covers:
            L += [f"LearnerSim has no rule for {'one thing' if n == 1 else f'{NUMBER.get(n, n)} things'} in which these designs differ. The simulated differences further down cover only the rest: {'; '.join(covers)}.", ""]
        else:
            L += [f"LearnerSim has no rule for {'the one thing' if n == 1 else 'any of the things'} in which these designs differ. It runs them as the same design, so there is no simulated difference to read.", ""]
        for i in [x for x in b["not_simulated"] if x["kind"] != "not_looked_up"]:
            L += [f"**{i['heading']}: {i['title']}.** {i['in_words'][a]}; {i['in_words'][ref]}.", ""]
            if i.get("by_outcome"):
                L += [" ".join(x for x in (i["says"], i.get("no_rule_for")) if x), ""] if i["says"] or i.get("no_rule_for") else []
            for f in i.get("by_outcome") or [i]:
                of = f"**{f['outcome'][0].upper()}{f['outcome'][1:]}.** " if "outcome" in f else ""
                L += [of + " ".join(x for x in (f["says"], f["for_whom"], f.get("option"), None if of else f.get("no_rule_for")) if x), "", f"*What you can do:* {f['what_you_can_do']}", "", f"*Figures:* {f['figures']}", ""]
        rest = [x for x in b["not_simulated"] if x["kind"] == "not_looked_up"]
        if rest:
            gaps = "".join(f" {x['no_rule_for']}" for x in rest if x.get("no_rule_for"))
            L += [f"**{KINDS['not_looked_up']}:** {'; '.join(x['title'] for x in rest)}. {rest[0]['says']} {rest[0]['what_you_can_do']}{gaps}", ""]
    if any(i["figures"] or i.get("by_outcome") for b in blocks for i in b["not_simulated"]):
        L += [GLOSS, ""]
    if any("size" in e and "open_books" not in e for b in blocks for i in b["not_simulated"] for f in i.get("by_outcome") or [i] if (e := f["research"])):
        L += [OPEN_BOOKS, ""]
    return L
