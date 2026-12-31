#!/usr/bin/env python3
"""When a run ends: "may I say that this group has learned this?" An answer with its conditions, and never a bare yes.

    python3 tools/claim_report.py --decision "move on" --looks next-day elsewhere --share 70 --right 4 --ask-class
    python3 tools/claim_report.py --decision "stop for now" --looks next-day --share 80 --right 3 --class-not-needed
    python3 tools/claim_report.py --decision certify --looks next-day elsewhere after-weeks --share 60 --right 4 --ask-class --looked 80

It runs one small school of made-up learners, takes the looks you name on a copy of it, and reports. A look is five new questions on one skill:
  next-day      the day after the run
  elsewhere     the same day, in a setting as far from the lessons as the furthest practice question
  after-weeks   some weeks later, with no practice between (--weeks, 3 if you say nothing)

You set the bars, and there is no default for them: the decision, how many of the five must be right (--right), and how many in 100 of the group
must manage that on ALL the looks you name (--share). This tool has no opinion on what is enough.

What the answer says, always:
  whom it is about      the whole group, those nobody looked at included
  at least, at most     "at least" counts learners known to meet every look. "At most" counts all who are not known to have missed one
  the answer            HOLDS: even "at least" is over your bar. DOESN'T HOLD: even "at most" is under it. HOLD BACK: it lies between
  the class             what those concerned say: yes, no, or nobody asked. A no ends it, whatever the numbers. Nobody asked is no yes. A yes
                        does not make up for learners who miss. The simulator cannot say what a class would say, so here it is always
                        "nobody asked", unless you put in an answer (--class-says) and who gave it (--who)
  one more look         for each look, whether looking at those not looked at yet could change the answer

What it cannot say: that people would learn this way; that a learner who met a look "has" the skill, since five questions leave room for luck;
or anything about another group. It reads what a run gives out. It changes no run: the looks are taken on a copy (checks/test_claim_report.py).
To use it on a run of your own: looks_at(W, w, ...) and report(...) below.
"""
from __future__ import annotations

import argparse
import os
import sys
import textwrap
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOOKS = ("next-day", "elsewhere", "after-weeks")
MET, MISSED, NOT_LOOKED = 1, 0, None          # what a look can give for one learner. Not looked at is an answer of its own
YES, NO, NOBODY = "yes", "no", "nobody asked"
HOLDS, FAILS, WAIT = "HOLDS", "DOESN'T HOLD", "HOLD BACK"
QUESTIONS, FAR = 5, .5                        # .5: the furthest a practice question lies from the lessons in this model


@dataclass(frozen=True)
class Ask:
    """What the person who asks has to say. Nothing here has a default."""
    decision: str       # their words: "stop for now", "move on", "certify"
    looks: tuple        # the looks that count for it
    share: Fraction     # in 100 of the whole group: so many must meet all of these looks
    ask_class: bool     # does it need a yes from those concerned?

    def __post_init__(self):
        if not str(self.decision).strip() or not self.looks or len(set(self.looks)) != len(self.looks):
            raise ValueError("say which decision it is for, and name at least one look, each once. A claim with no look would hold of anybody")
        if not 0 < self.share <= 100:
            raise ValueError("the share is a number in 100, above 0 and up to 100")
        if not isinstance(self.ask_class, bool):
            raise ValueError("say whether the class has to be asked")


def ends(seen, looks):
    """(at least, at most): how many of the group meet all these looks. seen: {look: one entry for each learner of the group}. A look that
    was never taken may be left out: then nobody was looked at."""
    n = size_of(seen)
    rows = [[seen[k][i] if k in seen else NOT_LOOKED for k in looks] for i in range(n)]
    return sum(all(x == MET for x in r) for r in rows), sum(not any(x == MISSED for x in r) for r in rows)


def size_of(seen):
    sizes = {len(v) for v in seen.values()}
    if len(sizes) != 1 or 0 in sizes:
        raise ValueError("every look needs one entry for each learner of the same group. Those not looked at stay in, as NOT_LOOKED")
    for k, v in seen.items():
        if any(x is not NOT_LOOKED and x not in (MET, MISSED) for x in v):
            raise ValueError(f"'{k}': an entry is MET, MISSED or NOT_LOOKED")
    return sizes.pop()


def numbers_say(at_least, at_most, n, share):
    return HOLDS if at_least * 100 >= share * n else FAILS if at_most * 100 < share * n else WAIT


def answer(seen, ask, class_says=NOBODY):
    """HOLDS, DOESN'T HOLD or HOLD BACK, for the whole group."""
    if class_says not in (YES, NO, NOBODY):
        raise ValueError(f"the class says '{YES}', '{NO}' or '{NOBODY}'")
    by_numbers = numbers_say(*ends(seen, ask.looks), size_of(seen), ask.share)
    if class_says == NO:              # whoever asked them, a no counts, also where the decision did not call for asking
        return FAILS
    return WAIT if by_numbers == HOLDS and ask.ask_class and class_says != YES else by_numbers


def one_more(seen, ask, look):
    """What the NUMBERS say in the two far cases of one more look at everybody not looked at yet on it: all meet it, all miss it. Looking can
    only raise "at least" and lower "at most", so whatever else comes out lies between the two."""
    now = seen.get(look, [NOT_LOOKED] * size_of(seen))
    return {numbers_say(*ends(seen | {look: [far if x is NOT_LOOKED else x for x in now]}, ask.looks), size_of(seen), ask.share) for far in (MET, MISSED)}


def report(seen, ask, group, class_says=NOBODY, who=None, simulated=True):
    """The report as lines of text. group: whom it is about, in words."""
    if class_says != NOBODY and not (who or "").strip():
        raise ValueError("say who gave the class's answer: a yes or a no without a name behind it is nobody's")
    n, (low, high) = size_of(seen), ends(seen, ask.looks)
    a, bar = answer(seen, ask, class_says), float(ask.share)
    say = lambda c: f"{c} of {n} ({100 * c / n:.0f} in 100)"  # noqa: E731
    out = [f"MAY I SAY IT, for the decision \"{ask.decision}\"?   {a}", "",
           f"About: {group}, all {n} of them, those nobody looked at included.",
           f"You asked for: at least {bar:g} in 100 of them meeting " + (f"all of these looks: {', '.join(ask.looks)}." if len(ask.looks) > 1 else f"this look: {ask.looks[0]}."),
           "", f"  {'look':<14}{'looked at':>12}{'met it':>9}{'missed it':>11}   of all: at least, at most"]
    for k in ask.looks:
        v = seen.get(k, [NOT_LOOKED] * n)
        met, missed = (sum(x == s for x in v) for s in (MET, MISSED))
        out.append(f"  {k:<14}{met + missed:>12}{met:>9}{missed:>11}   {100 * met / n:.0f} to {100 * (n - missed) / n:.0f} in 100")
    out += ["", f"All looks together: at least {say(low)}, at most {say(high)}.",
            f"  {high - low} may meet them all or not: nobody knows, since they were not looked at every time." if high > low else "  Everybody who matters for this was looked at.",
            f"The class says: {class_says}" + (f", by {who}." if class_says != NOBODY else ".")
            + (" The simulator cannot fill this in: nobody in it can be asked what the class lets stand, or whether this is the thing to look at." if simulated and class_says == NOBODY else "")]
    numbers = numbers_say(low, high, n, ask.share)
    why = ("Those concerned said no. No number changes that." if class_says == NO else
           "The numbers are over your bar, whatever those not looked at would do." if a == HOLDS else
           "The numbers are under your bar, even if all who were not looked at would meet every look." if a == FAILS else
           "The numbers are over your bar. You asked for a yes from the class, and nobody asked them." if numbers == HOLDS else
           "Your bar lies between at least and at most.")
    out += ["", f"Why {a}: {why}", "", "What one more look could change:"]
    if class_says == NO:
        out.append("  Nothing that is counted. Talk with those who said no.")
    else:
        for k in ask.looks:
            v = seen.get(k, [NOT_LOOKED] * n)
            left = sum(x is NOT_LOOKED for x in v)
            if not left:
                out.append(f"  {k}: nothing. Everybody was looked at.")
                continue
            new = one_more(seen, ask, k) - {numbers}
            out.append(f"  {k}, for the {left} not looked at: " + ("nothing. Whatever they do, the numbers say the same." if not new else
                       "it could settle the numbers " + " or ".join({HOLDS: "over your bar", FAILS: "under your bar"}[x] for x in (HOLDS, FAILS) if x in new) + "."))
        if class_says == NOBODY and numbers == FAILS:
            out.append("  asking the class: not this answer. A yes does not make up for learners who miss.")
        elif class_says == NOBODY:
            out.append("  asking the class: a no would end it." + (" A yes is needed" + (", and is all that is missing." if numbers == HOLDS else ", and would not be enough by itself.")
                                                                     if ask.ask_class else " You did not ask for a yes."))
    return out + ["", "What this leaves out: a look is a few questions, so some who met it were lucky and some who missed it were not. It is about this group and no other."
                  + (" And these learners are made up: it shows what the simulator does, not what people do." if simulated else "")]


# ------------------------------------------------------------------------------------------------------------ looks at a finished run
def looks_at(W, w, skill, looks, right, weeks=3, looked=100, questions=QUESTIONS, seed=0):
    """{look: MET, MISSED or NOT_LOOKED for each learner} for one skill, taken on copies of the finished world w. looked: how many in 100 are
    there to be looked at each time, by lot, each look by itself. w is not changed, and none of its random numbers is used."""
    import numpy as np
    if not 1 <= right <= questions:
        raise ValueError(f"--right is how many of the {questions} questions must be right, from 1 to {questions}")
    if not 0 <= looked <= 100 or weeks <= 0:
        raise ValueError("--looked is a number in 100, and --weeks is above 0")
    out, n = {}, len(w.b)
    for k in looks:
        j = LOOKS.index(k)
        x = W.branch(w)
        x.rng = np.random.default_rng([seed, 7301, j])
        W.decay_to(x, W.calendar(x.day) + (7 * weeks if k == "after-weeks" else 0))   # the last day has ended: today is the day after
        y, _ = W.test_score(x, skill // W.PER_DOMAIN, n_items=questions, comps=[skill], form=73_000 + 10 * seed + j, dist=FAR if k == "elsewhere" else 0.0, raw=True)
        there = np.random.default_rng([seed, 7302, j]).permutation(n) < round(looked * n / 100)
        out[k] = [(MET if c >= right else MISSED) if t else NOT_LOOKED for c, t in zip(y.sum(1), there)]
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog="The first lines of this file say what each answer means.")
    ap.add_argument("--decision", required=True, help='what you want to decide, in your words: "stop for now", "move on", "certify"')
    ap.add_argument("--looks", required=True, nargs="+", choices=LOOKS, help="the looks that count for it")
    ap.add_argument("--share", required=True, type=Fraction, help="how many in 100 of the whole group must meet all of them")
    ap.add_argument("--right", required=True, type=int, help=f"how many of the {QUESTIONS} questions of a look must be right to meet it")
    c = ap.add_mutually_exclusive_group(required=True)
    c.add_argument("--ask-class", action="store_true", help="the decision needs a yes from those concerned")
    c.add_argument("--class-not-needed", action="store_true", help="it does not (a no still ends it)")
    ap.add_argument("--class-says", choices=(YES, NO), help="their answer, if somebody asked them")
    ap.add_argument("--who", help="who gave that answer")
    ap.add_argument("--looked", type=float, default=100, help="how many in 100 are there each time (default: all)")
    ap.add_argument("--weeks", type=int, default=3)
    ap.add_argument("--days", type=int, default=20, help="school days of the run (default 20)")
    ap.add_argument("--learners", type=int, default=120, help="a multiple of 30 (default 120: four classes)")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args(argv)
    try:
        ask = Ask(a.decision, tuple(a.looks), a.share, a.ask_class)
        if a.class_says and not (a.who or "").strip():
            raise ValueError("--class-says needs --who: a yes or a no without a name behind it is nobody's")
        if a.days < 1 or a.learners < 30 or a.learners % 30:
            raise ValueError("--days is at least 1, and --learners a multiple of 30")
        os.environ["OVERRIDE"] = ""
        sys.path.insert(0, str(ROOT / "model"))
        os.chdir(ROOT / "model")
        import world as W
        W.N_LEARNERS = a.learners
        w = W.build(a.seed)
        for _ in range(a.days):
            W.school_day(w)
        skill = int(w.last_prac[:, :W.PER_DOMAIN].max(0).argmax())  # mathematics: the skill worked at last
        seen = looks_at(W, w, skill, ask.looks, a.right, a.weeks, a.looked, seed=a.seed)
        lines = report(seen, ask, f"a made-up school after {a.days} school days, on skill {skill + 1} of its mathematics course", a.class_says or NOBODY, a.who)
    except ValueError as e:
        print(f"NEEDS WORK  {e}")
        return 2
    print("\n".join(textwrap.fill(x, 118, subsequent_indent=" " * (len(x) - len(x.lstrip()) + (2 if x.startswith("  ") else 0))) if len(x) > 118 else x for x in lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
