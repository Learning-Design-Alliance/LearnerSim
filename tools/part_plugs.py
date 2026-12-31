"""The plugs of the simulator's parts: how tools/try_part.py puts somebody's part in the place of one of the model's own.

One Plug per sheet in contributing/parts/sheets/. A plug knows the function it replaces, that function's arguments, the
records of a learner it reads, and how to hand them to a part under the plain names the sheet uses. It changes no file: it
swaps the function while the program runs, and puts the old one back.

A part never sees the simulator. It gets arrays it cannot write to, one value for each learner (or question) asked about, and
gives back one value for each. The first is always `present`: what the model's own part gives for the same case.

To add a plug: add it here, write its sheet, and run `python3 tools/try_part.py --sheets`, which compares the two with the code.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np


@dataclass(frozen=True)
class Plug:
    function: str                       # the function in model/world.py ("World.capacity" for one that belongs to the world)
    arguments: tuple                    # its arguments, by name and in order; --sheets compares them with the code
    takes: tuple                        # what a part is handed after `present`, by the sheet's names
    reads: tuple                        # the records of a learner that are read for it
    replacement: Callable               # (W, old function, ask) -> new function
    present: Callable | None = None     # (W, inputs) -> what the model gives, where the inputs alone decide it
    settings: tuple = ()                # ((setting, value), ...) that the simulator needs before it asks this function


def _question_memory(W, old, ask):
    def new(S, t):
        was = np.asarray(old(S, t))
        s, days = np.broadcast_arrays(np.asarray(S, float), np.maximum(np.asarray(t, float), 0))
        met = s > 0                     # a question never met has no memory to ask about
        if not met.any():
            return was
        out = np.array(was)
        out[met] = ask(was[met], strength=s[met], days=days[met])
        return out
    return new


def _slow_forgetting(W, old, ask):
    """decay_to divides the share kept today by the share kept at its last visit. The two are caught here and the part is asked
    for the quotient, the share kept over the step, so that the model's own rule comes through to the last digit."""
    class Kept:
        def __init__(self, days, half):
            self.days, self.half = days, half

        def __truediv__(self, before):
            step = {"days_before": before.days, "days_now": self.days, "half_life": self.half}
            return ask(_kept(W, step), **step)
    return Kept


def _kept(W, x):
    return (1 + x["days_before"] / x["half_life"]) / (1 + x["days_now"] / x["half_life"])


def _pace(W, old, ask):
    def new(w, idx=None):
        who = np.arange(len(w.b)) if idx is None else idx
        return ask(old(w, idx), ability=w.b[who], engagement=w.engage[who])
    return new


def _answering(W, old, ask):
    return lambda eta: ask(old(eta), log_odds=eta)


def _room(W, old, ask):
    return lambda self: ask(old(self), ability=self.b, day=np.full(len(self.b), float(self.day + 360 * self.cycle)))


def _effort(W, old, ask):
    return lambda w, idx, d: ask(old(w, idx, d), right_yesterday=w.yesterday_acc[idx, d], interest=w.value[idx, d],
                                 conscientiousness=w.pi[idx])


def _carried(W, old, ask):
    def new(w, idx, d):
        own = old(w, idx, d)
        others = np.delete(w.helpless[idx], d, axis=1)  # above 0: discouragement; below 0: extra effort. Handed on apart, so neither hides the other
        return ask(own, from_here=w.helpless[idx, d], from_elsewhere=np.maximum(others, 0).sum(1), extra_effort_elsewhere=np.maximum(-others, 0).sum(1))
    return new


def _giving_up(W, old, ask):
    return lambda w, idx, d, slot=None: ask(old(w, idx, d, slot=slot), wrong_in_a_row=w.err_run[idx, d], conscientiousness=w.pi[idx])


PLUGS = {
    "question-memory": Plug("retrievability", ("S", "t"), ("strength", "days"), (), _question_memory,
                            present=lambda W, x: W.retrievability(x["strength"], x["days"])),
    "slow-forgetting": Plug("dur_kept", ("t", "half"), ("days_before", "days_now", "half_life"), ("half",), _slow_forgetting,
                            present=_kept, settings=(("DUR_FORM", 9),)),
    "learning-pace": Plug("rate", ("w", "idx"), ("ability", "engagement"), ("b", "engage"), _pace),
    "answering": Plug("logistic_resp", ("eta",), ("log_odds",), (), _answering,
                      present=lambda W, x: W.logistic_resp(x["log_odds"])),
    "room-in-mind": Plug("World.capacity", ("self",), ("ability", "day"), ("b",), _room),
    "effort-today": Plug("effort", ("w", "idx", "d"), ("right_yesterday", "interest", "conscientiousness"),
                         ("yesterday_acc", "value", "pi"), _effort),
    "carried-discouragement": Plug("effort", ("w", "idx", "d"), ("from_here", "from_elsewhere", "extra_effort_elsewhere"), ("helpless",), _carried),
    "giving-up": Plug("quit_chance", ("w", "idx", "d", "slot"), ("wrong_in_a_row", "conscientiousness"), ("err_run", "pi"), _giving_up),
}


def home(W, function):
    """(the object that holds the function, its name there)"""
    return (W.World, function.split(".")[1]) if "." in function else (W, function)


class plugged_in:
    """with plugged_in(W, {plug name: ask}): the model runs with those parts in the place of its own."""

    def __init__(self, W, asks):
        self.W, self.asks, self.undo = W, asks, []

    def __enter__(self):
        for name, ask in self.asks.items():
            p = PLUGS[name]
            for k, v in p.settings:
                self.undo.append((self.W, k, getattr(self.W, k)))
                setattr(self.W, k, v)
            holder, f = home(self.W, p.function)
            old = getattr(holder, f)
            self.undo.append((holder, f, old))
            setattr(holder, f, p.replacement(self.W, old, ask))
        return self

    def __exit__(self, *_):
        for holder, k, v in reversed(self.undo):
            setattr(holder, k, v)
        self.undo = []
