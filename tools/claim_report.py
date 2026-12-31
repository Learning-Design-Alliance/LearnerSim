#!/usr/bin/env python3
"""When a run ends: "may I say that this group has learned this?" An answer with its conditions, and never a bare yes.

    python3 tools/claim_report.py --decision "move on" --looks next-day=80 elsewhere=80 --together 64 --right 4 --ask-class
    python3 tools/claim_report.py --decision "stop for now" --looks next-day=80 --together 80 --right 3 --class-not-needed
    python3 tools/claim_report.py --decision certify --looks next-day=80 elsewhere=70 after-weeks=80 --together 50 --right 4 --ask-class --looked 80

It runs one small school of made-up learners, takes the looks you name on a copy of it, and reports. A look is five new questions on one skill:
  next-day      the day after the run
  elsewhere     the same day, in a setting as far from the lessons as the furthest practice question
  after-weeks   some weeks later, with no practice between (--weeks, 3 if you say nothing)

You set the bars, and there is no default for them: the decision; how many of the five must be right (--right); for EACH look how many in 100 of the
group must meet it (next-day=80); and how many in 100 must meet ALL of them (--together). Every bar counts by itself, so a strong look can't make
up for a weak one. This tool has no opinion on what is enough.

What the answer says, always:
  whom it is about      the whole group, those nobody looked at included
  at least, at most     "at least" counts learners known to meet every look. "At most" counts all who are not known to have missed one
  the answer            HOLDS: on each look and on all together even "at least" reaches your bar. DOESN'T HOLD: on one of them even "at most"
                        stays under it, and the report says which. HOLD BACK: anything between
  the class             what those concerned say: yes, no, or nobody asked. An answer covers the class it was asked of; all others stay open. So
                        one class's yes is no yes of the school. One class's no ends what you wanted to say of the school, whatever the numbers,
                        and the report says which class. Nobody asked is no yes. A yes does not make up for learners who miss. The simulator
                        cannot say what a class would say, so here it is "nobody asked", unless you put answers in, each with the class and who
                        gave it: --class-says "1=yes: four pupils" "3=no: their teacher". To speak of one class only: --about-class 1
                        A class is known by its name, letter for letter, and by its school where there are several. A NO that fits no class
                        here, or more than one, holds the claim back until somebody finds out whose it is, and the nearest name is printed.
                        A YES that fits none counts for nothing
  one more look        for each look, whether looking at those not looked at yet could change the answer

What it cannot say: that people would learn this way; that a learner who met a look "has" the skill, since five questions leave room for luck;
or anything about another group. It reads what a run gives out. It changes no run: the looks are taken on a copy (checks/test_claim_report.py).
To use it on a run of your own: looks_at(W, w, ...) and report(...) below.
"""
from __future__ import annotations

import argparse
import difflib
import os
import sys
import textwrap
from dataclasses import dataclass, replace
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOOKS = ("next-day", "elsewhere", "after-weeks")
MET, MISSED, NOT_LOOKED = 1, 0, None          # what a look can give for one learner. Not looked at is an answer of its own
YES, NO, NOBODY = "yes", "no", "nobody asked"
HOLDS, FAILS, WAIT = "HOLDS", "DOESN'T HOLD", "HOLD BACK"
QUESTIONS, FAR = 5, .5                        # .5: the furthest a practice question lies from the lessons in this model
FEW = 30                                      # below so many learners the report says that they are few. It moves no answer
ELSEWHERE = "another class of the same school"


def in_100(x, what):
    if not 0 < x <= 100:
        raise ValueError(f"{what}: a bar is a number in 100, above 0 and up to 100")


@dataclass(frozen=True)
class Ask:
    """What the person who asks has to say. Nothing here has a default."""
    decision: str       # their words: "stop for now", "move on", "certify"
    bars: tuple         # ((look, in 100 of the whole group: so many must meet this look), ...)
    together: Fraction  # in 100 of the whole group: so many must meet all of these looks
    ask_class: bool     # does it need a yes from those concerned?

    def __post_init__(self):
        if not str(self.decision).strip() or not self.bars or len(set(self.looks)) != len(self.bars):
            raise ValueError("say which decision it is for, and name at least one look, each once. A claim with no look would hold of anybody")
        for k, bar in self.bars:
            in_100(bar, k)
        in_100(self.together, "together")
        if not isinstance(self.ask_class, bool):
            raise ValueError("say whether the class has to be asked")

    @property
    def looks(self):
        return tuple(k for k, _ in self.bars)


def named(place):
    school, name = place
    return f"{name}" if school is None else f"{name} of {school}"


def in_order(place):
    return len(str(place[1])), str(place[1]), str(place[0])


@dataclass(frozen=True)
class Record:
    """What the looks gave, tied to the group it is about. Shares and ends are only ever worked out from here, so those of one group can't be set
    beside the records of another. size is said by whoever made the record; every look needs one entry for each of them, NOT_LOOKED included."""
    group: str          # whom it is about, in words
    size: int           # how many they are, looked at or not
    seen: tuple         # ((look, (MET, MISSED or NOT_LOOKED for each learner, always in the same order)), ...)
    classes: tuple = () # the class of each learner, in that order; None where it isn't known. (): nobody's is known
    schools: tuple = () # the school of each, where there are several: two schools may both have a class 3. (): all are of one
    others: tuple = ()  # (school, class) of classes known to be there and left out of this record; only() fills it in

    def __post_init__(self):
        for what in ("classes", "schools"):
            given = tuple(getattr(self, what)) or (None,) * self.size
            object.__setattr__(self, what, given)
            if len(given) != self.size:
                raise ValueError(f"there are {len(given)} {what} given for {self.size} learners. Give one for each, None where it isn't known")
        if any(s is not None for s in self.schools) and any(s is None and c is not None for s, c in zip(self.schools, self.classes)):
            raise ValueError("some classes have a school and some have none. Give the school of each, or of none")
        object.__setattr__(self, "seen", tuple((k, tuple(v)) for k, v in self.seen))
        if not self.group.strip() or self.size < 1 or len(dict(self.seen)) != len(self.seen):
            raise ValueError("say who the group is and how many they are, and give each look once")
        for k, v in self.seen:
            if len(v) != self.size:
                raise ValueError(f"'{k}' has {len(v)} entries and the group has {self.size} learners. Those not looked at stay in, as NOT_LOOKED")
            if any(x is not NOT_LOOKED and x not in (MET, MISSED) for x in v):
                raise ValueError(f"'{k}': an entry is MET, MISSED or NOT_LOOKED")

    def of(self, look):
        """One entry for each learner. A look that was never taken: nobody was looked at."""
        return dict(self.seen).get(look, (NOT_LOOKED,) * self.size)

    def ends(self, looks):
        """(at least, at most): how many of the whole group meet all these looks."""
        rows = list(zip(*(self.of(k) for k in looks)))
        return sum(all(x == MET for x in r) for r in rows), sum(not any(x == MISSED for x in r) for r in rows)

    def filled(self, look, far):
        """The same group, if all not looked at yet on this look had done `far` there."""
        full = tuple(far if x is NOT_LOOKED else x for x in self.of(look))
        return replace(self, seen=tuple(x for x in self.seen if x[0] != look) + ((look, full),))

    def places(self):
        """(school, class) for each learner, None where the class isn't known."""
        return tuple(None if c is None else (s, c) for s, c in zip(self.schools, self.classes))

    def only(self, name, school=None):
        """The record of one class. Its group says so, and it still knows which other classes there are."""
        all_here = {k for k in self.places() if k is not None}
        fit = [k for k in all_here if k[1] == name and school in (None, k[0])]
        if len(fit) != 1:
            raise ValueError(f"nobody here is known to be in class {name}" if not fit else f"there is a class {name} in {len(fit)} schools. Say which")
        mine = [i for i, k in enumerate(self.places()) if k == fit[0]]
        return Record(f"{self.group}, class {named(fit[0])} only", len(mine), tuple((k, tuple(v[i] for i in mine)) for k, v in self.seen), (fit[0][1],) * len(mine),
                      (fit[0][0],) * len(mine), tuple(sorted(all_here - {fit[0]}, key=in_order)) + self.others)


@dataclass(frozen=True)
class Said:
    """An answer of those concerned. It covers the class it was asked of, and nobody else."""
    of: object          # the class
    says: str           # YES or NO
    by: str             # who gave it, in words
    school: object = None  # the class's school, where there are several

    def __post_init__(self):
        if self.of is None or self.says not in (YES, NO) or not str(self.by).strip():
            raise ValueError("an answer needs the class it was asked of, a yes or a no, and who gave it. Without a name behind it, it is nobody's")


def place_of(record, x):
    """The class an answer covers: its (school, class) here, ELSEWHERE for a class known to be left out, or None if it fits none or several."""
    fits = lambda k: k[1] == x.of and x.school in (None, k[0])  # noqa: E731
    here, there = {k for k in record.places() if k is not None and fits(k)}, {k for k in record.others if fits(k)}
    return None if len(here) + len(there) != 1 else here.pop() if here else ELSEWHERE


def nearest(record, x):
    """In words: the name here that is most like the one that was given."""
    here = sorted({k for k in record.places() if k is not None} | set(record.others), key=in_order)
    if not here:
        return "Nobody knows who is in which class here"
    if sum(k[1] == x.of for k in here) > 1:
        return f"There is a class {x.of} in more than one school: {', '.join(named(k) for k in here if k[1] == x.of)}"
    like = lambda k: difflib.SequenceMatcher(None, str(k[1]).strip().lower(), str(x.of).strip().lower()).ratio()  # noqa: E731
    best = max(here, key=like)
    return f"The nearest name here is {best[1]!r}" + (f", of {best[0]}" if best[0] is not None else "") if like(best) >= .5 else f"No name here is like it. Here are: {', '.join(named(k) for k in here)}"


def class_side(record, told):
    """(HOLDS, DOESN'T HOLD or HOLD BACK; classes that said yes; that said no; that nobody asked; learners of no known class; every no that can't be
    placed). What one class lets stand isn't averaged with what another does: every class has to say yes, and one no is enough. A no beside a yes
    from the same class is a no. What is said AGAINST and can't be placed holds back; what is said FOR and can't be placed counts for nothing."""
    where = [(place_of(record, x), x) for x in told]
    said = {c: [x.says for k, x in where if k == c] for c in sorted({k for k in record.places() if k is not None}, key=in_order)}
    no = [c for c, x in said.items() if NO in x]
    yes = [c for c, x in said.items() if x and c not in no]
    silent, nowhere, lost = [c for c, x in said.items() if not x], record.classes.count(None), [x for k, x in where if k is None and x.says == NO]
    return FAILS if no else WAIT if silent or nowhere or lost else HOLDS, yes, no, silent, nowhere, lost


def each_bar(record, ask):
    """[(what, HOLDS, DOESN'T HOLD or HOLD BACK)] for every look at its own bar, and for all together at theirs."""
    out = []
    for what, looks, bar in [(k, (k,), bar) for k, bar in ask.bars] + [("all together", ask.looks, ask.together)]:
        low, high = record.ends(looks)
        out.append((what, HOLDS if low * 100 >= bar * record.size else FAILS if high * 100 < bar * record.size else WAIT))
    return out


def numbers_say(record, ask):
    """One bar missed for sure is enough for DOESN'T HOLD; HOLDS needs every one of them."""
    said = {x for _, x in each_bar(record, ask)}
    return FAILS if FAILS in said else HOLDS if said == {HOLDS} else WAIT


def answer(record, ask, told=()):
    """HOLDS, DOESN'T HOLD or HOLD BACK, for the whole group. told: Said, one for each answer that somebody got."""
    by_numbers, (by_class, *_, lost) = numbers_say(record, ask), class_side(record, told)
    if by_class == FAILS:             # a no counts, also where the decision did not call for asking
        return FAILS
    return WAIT if by_numbers == HOLDS and (lost or ask.ask_class and by_class != HOLDS) else by_numbers


def one_more(record, ask, look):
    """What the NUMBERS say in the two far cases of one more look at everybody not looked at yet on it: all meet it, all miss it. Looking can
    only raise "at least" and lower "at most", so whatever else comes out lies between the two."""
    return {numbers_say(record.filled(look, far), ask) for far in (MET, MISSED)}


def class_lines(record, told, simulated):
    """Who said what, of whom, and who wasn't asked."""
    _, yes, no, silent, nowhere, lost = class_side(record, told)
    by = lambda c, word: f"class {named(c)}, by " + " and ".join(x.by for x in told if place_of(record, x) == c and x.says == word)  # noqa: E731
    out = [f"The class says {word}: {'; '.join(by(c, word) for c in names)}." for word, names in ((YES, yes), (NO, no)) if names]
    if silent:
        out.append(f"The class says: {NOBODY}" + (f", in {len(silent)} of {len(silent) + len(yes) + len(no)} classes ({', '.join(map(named, silent))}). An answer covers only those it was asked of." if yes or no else "."))
    if nowhere:
        out.append(f"Of {nowhere} learners nobody knows the class, so no answer covers them." if yes or no or silent else
                   f"The class says: {NOBODY}. Nobody knows who is in which class, so nobody knows whom an answer would cover.")
    for x in told:
        k = place_of(record, x)
        what = f"class {x.of!r}" if k is None else f"class {x.of}"   # as it was written, spaces and all, where that may be the trouble
        what += (f" of {x.school}" if x.school is not None else "") + f" says {x.says}, by {x.by}."
        if k == ELSEWHERE:
            out.append(f"Told and not counted: {what} That is {ELSEWHERE}, and this is not about it.")
        elif k is None:
            out.append((f"NOT PLACED: {what} A no holds this back until you know whose it is. " if x.says == NO else f"Told and not counted: {what} A yes that fits no class counts for nothing. ") + nearest(record, x) + ".")
    if told and not simulated and all(s is None for s in record.schools) and any(c is not None for c in record.classes):
        out.append("The record names no school, so every class here is taken to be of one and the same.")
    if simulated and not told:
        out[-1] += " The simulator cannot fill this in: nobody in it can be asked what the class lets stand, or whether this is the thing to look at."
    return out


def share(k, n, bar):
    """k of n in 100, with as many decimals as it takes to fall on the same side of the bar as the true number does."""
    true, places = Fraction(100 * k, n), 0
    while (Fraction(f"{float(true):.{places}f}") >= bar) != (true >= bar) and places < 12:
        places += 1
    return f"{float(true):.{places}f}"


def report(record, ask, told=(), simulated=True):
    """The report as lines of text."""
    n, (low, high) = record.size, record.ends(ask.looks)
    a, single, (by_class, yes, no, silent, _, lost) = answer(record, ask, told), each_bar(record, ask), class_side(record, told)
    say = lambda c: f"{c} of {n} ({share(c, n, ask.together)} in 100)"  # noqa: E731
    out = [f"MAY I SAY IT, for the decision \"{ask.decision}\"?   {a}", "",
           f"About: {record.group}, all {n} of them, those nobody looked at included."]
    if n < FEW:
        out.append(f"They are few: one learner more or less makes {100 / n:.0f} in 100 here. What holds of them may be luck, and says little of others.")
    out += [
           "", f"  {'':<14}{'looked at':>11}{'met it':>8}{'missed it':>11}{'of all: at least, at most':>28}{'your bar':>10}"]
    for (k, bar), (_, said) in zip(ask.bars, single):
        v = record.of(k)
        met, missed = (sum(x == s for x in v) for s in (MET, MISSED))
        out.append(f"  {k:<14}{met + missed:>11}{met:>8}{missed:>11}{f'{share(met, n, bar)} to {share(n - missed, n, bar)} in 100':>28}{float(bar):>10.8g}   {said}")
    out.append(f"  {'all together':<14}{'':>30}{f'{share(low, n, ask.together)} to {share(high, n, ask.together)} in 100':>28}{float(ask.together):>10.8g}   {single[-1][1]}")
    out += ["", f"All looks together: at least {say(low)}, at most {say(high)}.",
            f"  {high - low} may meet them all or not: nobody knows, since they were not looked at every time." if high > low else "  Everybody who matters for this was looked at."] + class_lines(record, told, simulated)
    numbers = numbers_say(record, ask)
    which = lambda word: " and ".join(k for k, x in single if x == word)  # noqa: E731
    why = (f"Those concerned said no, in class {', '.join(map(named, no))}. No number changes that for this group. Of the other classes it may still be said, each by itself." if no and (silent or yes) else
           "Those concerned said no. No number changes that." if no else
           "Every number reaches its bar, whatever those not looked at would do." if a == HOLDS else
           f"Under your bar even if all who were not looked at had met every look: {which(FAILS)}. One is enough: a strong look does not make up for it." if a == FAILS else
           "Every number reaches its bar. But somebody said no, and it fits none of the classes here, or more than one. Find out whose it is." if numbers == HOLDS and lost else
           "Every number reaches its bar. You asked for a yes from the class, and " + ("not every class was asked." if told and silent else "nobody asked them." if silent else "for some learners nobody knows whose yes it would be.") if numbers == HOLDS else
           f"Your bar lies between at least and at most: {which(WAIT)}.")
    out += ["", f"Why {a}: {why}", "", "What one more look could change:"]
    if no:
        out.append("  Nothing that is counted. Talk with those who said no.")
    else:
        for k in ask.looks:
            left = sum(x is NOT_LOOKED for x in record.of(k))
            if not left:
                out.append(f"  {k}: nothing. Everybody was looked at.")
                continue
            new = one_more(record, ask, k) - {numbers}
            out.append(f"  {k}, for the {left} not looked at: " + ("nothing. Whatever they do, the numbers say the same." if not new else
                       "it could settle the numbers " + " or ".join({HOLDS: "over all your bars", FAILS: "under one of your bars"}[x] for x in (HOLDS, FAILS) if x in new) + "."))
        if by_class == WAIT and numbers == FAILS:
            out.append("  asking the class: not this answer. A yes does not make up for learners who miss.")
        elif lost:
            out.append("  asking the class: first find out who said no.")
        elif by_class == WAIT and not silent:
            out.append("  asking the class: first find out who is in which.")
        elif by_class == WAIT:
            out.append(f"  asking the class{'es not asked yet' if told else ''}: a no would end it." + (" A yes from each is needed" + (", and is all that is missing." if numbers == HOLDS else ", and would not be enough by itself.")
                                                                     if ask.ask_class else " You did not ask for a yes."))
    return out + ["", "What this leaves out: a look is a few questions, so some who met it were lucky and some who missed it were not. It is about this group and no other."
                  + (" And these learners are made up: it shows what the simulator does, not what people do." if simulated else "")]


# ------------------------------------------------------------------------------------------------------------ looks at a finished run
def looks_at(W, w, group, skill, looks, right, weeks=3, looked=100, questions=QUESTIONS, seed=0):
    """The Record of the whole school (group: who they are, in words) for one skill, taken on copies of the finished world w. looked: how many in 100 are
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
    return Record(group, n, tuple(out.items()), tuple(str(int(c) + 1) for c in w.cls))


def look_and_bar(text):
    look, _, bar = text.partition("=")
    if look not in LOOKS or not bar:
        raise argparse.ArgumentTypeError(f"write a look and its bar, such as next-day=80. The looks are {', '.join(LOOKS)}")
    return look, Fraction(bar)


def what_was_said(text):
    of, _, rest = text.partition("=")
    says, _, by = rest.partition(":")
    try:
        return Said(of.strip() or None, says.strip(), by.strip())
    except ValueError as e:
        raise argparse.ArgumentTypeError(f'{e}. Write it as "3=yes: four pupils of the class"') from None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog="The first lines of this file say what each answer means.")
    ap.add_argument("--decision", required=True, help='what you want to decide, in your words: "stop for now", "move on", "certify"')
    ap.add_argument("--looks", required=True, nargs="+", type=look_and_bar, metavar="LOOK=BAR", help="the looks that count for it, each with how many in 100 of the whole group must meet it")
    ap.add_argument("--together", required=True, type=Fraction, help="how many in 100 of the whole group must meet all of them")
    ap.add_argument("--right", required=True, type=int, help=f"how many of the {QUESTIONS} questions of a look must be right to meet it")
    c = ap.add_mutually_exclusive_group(required=True)
    c.add_argument("--ask-class", action="store_true", help="the decision needs a yes from those concerned")
    c.add_argument("--class-not-needed", action="store_true", help="it does not (a no still ends it)")
    ap.add_argument("--class-says", nargs="+", type=what_was_said, default=[], metavar='"CLASS=yes: WHO"', help="answers, if somebody asked: the class, yes or no, and who gave it")
    ap.add_argument("--about-class", metavar="CLASS", help="speak of this class only")
    ap.add_argument("--looked", type=float, default=100, help="how many in 100 are there each time (default: all)")
    ap.add_argument("--weeks", type=int, default=3)
    ap.add_argument("--days", type=int, default=20, help="school days of the run (default 20)")
    ap.add_argument("--learners", type=int, default=120, help="a multiple of 30 (default 120)")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args(argv)
    try:
        ask = Ask(a.decision, tuple(a.looks), a.together, a.ask_class)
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
        group = f"a made-up school after {a.days} school days, on skill {skill + 1} of its mathematics course"
        record = looks_at(W, w, group, skill, ask.looks, a.right, a.weeks, a.looked, seed=a.seed)
        lines = report(record.only(a.about_class) if a.about_class else record, ask, tuple(a.class_says))
    except ValueError as e:
        print(f"NEEDS WORK  {e}")
        return 2
    print("\n".join(textwrap.fill(x, 118, subsequent_indent=" " * (len(x) - len(x.lstrip()) + (2 if x.startswith("  ") else 0))) if len(x) > 118 else x for x in lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
