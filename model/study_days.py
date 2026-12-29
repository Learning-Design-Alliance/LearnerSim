"""Study days for adults in a self-paced course: on which days each person studies, and when they stop for good.

OFF BY DEFAULT, AND NOTHING IN THE SIMULATOR CALLS IT YET. It makes days and nothing else: not what a try teaches, what is
known or how fast it fades. Its numbers are in study_days.yaml beside it, each with a range; most are borrowed from
fixed-date courses, the rest are guesses. constants_registry.py does not know that file yet, on purpose: these numbers
reach no result of the simulator until the module is connected.

The rules:
  own chance     each person studies on any day of the week with a chance of their own, the same all course. No classmates,
                 no teacher, no school days.
  stopping       a part of its own: every day the same small chance for everybody, drawn before that day's study. After it
                 there is no study day, ever. A person who stops stays on the list, as stopped. No long gap counts as stopping.
  falling odds   the odds of a study day change with the days since the last one (1; 2 to 7, which is the measure; 8 to
                 14; 15 to 28; 29 or more). Before the first study day they are the person's own. They never reach 0.
  busy spells    the rival: spells with little or no study start and end by chance, whatever the person did before.

Falling odds and busy spells are two readings of the same gaps, so they are never on together. Three versions are always
run: FIXED (own chance and stopping), FALLING (with falling odds) and BUSY (with busy spells). An answer that differs
between them is given as a range (`answer`).

    import study_days as SD
    s = SD.load(switched_on=1)
    SD.three_versions(n=1000, days=240, seed=0, s=s)["BUSY"].study      # people x days, True on a study day
    SD.answer(lambda r: r.away(14).mean(), n=1000, days=240, seed=0, s=s)

Random numbers: four streams of its own (own chance, study, stopping, spells), a row of people for each day. So the versions
differ only by their rule, and a longer course begins with the same days as a shorter one.

Tests: checks/test_study_days.py.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
import yaml

FILE = Path(__file__).with_suffix(".yaml")
VERSIONS = ("FIXED", "FALLING", "BUSY")
BAND_FROM = (1, 2, 8, 15, 29)  # the first day of each band of days since the last study day
STREAM = 20261229              # [seed, STREAM, 0 to 3]: three numbers, so no stream of the simulator's ([seed, number]) is used twice


@dataclass(frozen=True)
class Settings:
    """The numbers of study_days.yaml, by the names they have there."""
    switched_on: int
    odds_after_1_day: float
    odds_after_8_to_14_days: float
    odds_after_15_to_28_days: float
    odds_after_29_days: float
    stop_share: float
    course_days: float
    own_chance: float
    own_chance_sd: float
    busy_start: float
    busy_end: float
    busy_odds: float

    def __post_init__(self):
        if self.switched_on not in (0, 1):
            raise ValueError(f"switched_on must be 0 or 1, got {self.switched_on}")
        if not min(self.odds()) > 0:
            raise ValueError("odds must be above 0: leaving is a part of its own and is not hidden in the odds")
        if not (0 <= self.stop_share < 1 and self.course_days >= 1 and 0 < self.own_chance < 1 and self.own_chance_sd >= 0):
            raise ValueError("stop_share must be in [0, 1), course_days at least 1, own_chance in (0, 1), own_chance_sd at least 0")
        if not (0 <= self.busy_start <= 1 and 0 < self.busy_end <= 1 and self.busy_odds >= 0):
            raise ValueError("busy_start must be in [0, 1], busy_end in (0, 1], busy_odds at least 0")

    def odds(self) -> tuple:
        """The odds in each band of BAND_FROM."""
        return (self.odds_after_1_day, 1.0, self.odds_after_8_to_14_days, self.odds_after_15_to_28_days, self.odds_after_29_days)

    def stop_chance(self) -> float:
        """The chance a day of stopping for good that gives stop_share over course_days."""
        return 1 - (1 - self.stop_share) ** (1 / self.course_days)


def numbers() -> dict:
    """study_days.yaml's numbers: {name: {value, range, basis}}. A value outside its range, or without a basis, is refused."""
    out = yaml.safe_load(FILE.read_text(encoding="utf-8"))["numbers"]
    for name, x in out.items():
        lo, hi = x["range"]
        if not (lo <= x["value"] <= hi and x["basis"]):
            raise ValueError(f"{FILE.name}: {name} needs a basis and a value inside its range")
    return out


def load(**changes) -> Settings:
    """The settings as the file has them, with any changes by name."""
    on = yaml.safe_load(FILE.read_text(encoding="utf-8"))["switched_on"]
    return replace(Settings(switched_on=on, **{k: x["value"] for k, x in numbers().items()}), **changes)


def band(away):
    """The band (0 to 4) of a number of days since the last study day; 1 is the day after it."""
    return np.searchsorted(BAND_FROM, away, side="right") - 1


def with_odds(p, odds):
    """The chance whose odds are `odds` times those of p; p itself, to the last digit, where odds is 1."""
    return np.where(np.equal(odds, 1), p, p * odds / (1 - p + p * odds))


@dataclass(frozen=True)
class Result:
    """What one version made. study and busy: people x days. stopped_on: the first day without them, or `days` if never."""
    version: str
    study: np.ndarray
    busy: np.ndarray
    stopped_on: np.ndarray
    chance: np.ndarray

    @property
    def stopped(self) -> np.ndarray:
        """Who had stopped for good by the end."""
        return self.stopped_on < self.study.shape[1]

    def days_of(self, i: int) -> np.ndarray:
        """Person i's study days, counted from 0."""
        return np.flatnonzero(self.study[i])

    def away(self, length: int) -> np.ndarray:
        """Who had `length` days in a row without study after a first study day. Those who had stopped count too."""
        since, longest = np.full(len(self.study), -1), np.zeros(len(self.study), int)
        for today in self.study.T:
            since = np.where(today, 0, np.where(since >= 0, since + 1, -1))
            longest = np.maximum(longest, since)
        return longest >= length

    def summary(self) -> dict:
        """Counts that go with every answer."""
        n, days = self.study.shape
        return dict(version=self.version, people=n, days=days, stopped=int(self.stopped.sum()),
                    never_studied=int((~self.study.any(1)).sum()))


def own_chances(n: int, seed: int, s: Settings) -> np.ndarray:
    """Each person's own chance of studying on a day."""
    z = np.random.default_rng([seed, STREAM, 0]).standard_normal(n)
    return 1 / (1 + (1 - s.own_chance) / s.own_chance * np.exp(-s.own_chance_sd * z))


def stop_days(n: int, days: int, seed: int, s: Settings) -> np.ndarray:
    """The day each person stops for good, or `days`."""
    hit = np.random.default_rng([seed, STREAM, 2]).random((days, n)) < s.stop_chance()
    return np.where(hit.any(0), hit.argmax(0), days)


def busy_spells(n: int, days: int, seed: int, s: Settings) -> np.ndarray:
    """People x days: in a busy spell. Day 0 is drawn at the long-run share. A spell lasts at least a day."""
    u = np.random.default_rng([seed, STREAM, 3]).random((days, n))
    out = np.empty((days, n), bool)
    for t in range(days):
        out[t] = u[t] < s.busy_start / (s.busy_start + s.busy_end) if t == 0 else \
            np.where(out[t - 1], u[t] >= s.busy_end, u[t] < s.busy_start)
    return out.T


def make(version: str, n: int, days: int, seed: int, s: Settings, chance=None) -> Result:
    """One version's days. Use three_versions or answer for anything that is reported. chance: set the own chances by hand."""
    if version not in VERSIONS:
        raise ValueError(f"version must be one of {VERSIONS}, got {version!r}")
    p = own_chances(n, seed, s) if chance is None else np.broadcast_to(np.asarray(chance, float), (n,)).copy()
    if not ((p > 0) & (p < 1)).all():
        raise ValueError("every own chance must be above 0 and below 1")
    stop = stop_days(n, days, seed, s)
    busy = busy_spells(n, days, seed, s) if version == "BUSY" else np.zeros((n, days), bool)
    u = np.random.default_rng([seed, STREAM, 1]).random((days, n))
    odds = np.array(s.odds())
    study = np.zeros((n, days), bool)
    last = np.full(n, -1)
    for t in range(days):
        q = p
        if version == "FALLING":
            q = np.where(last >= 0, with_odds(p, odds[band(np.maximum(t - last, 1))]), p)
        elif version == "BUSY":
            q = np.where(busy[:, t], with_odds(p, s.busy_odds), p)
        study[:, t] = (u[t] < q) & (t < stop)
        last = np.where(study[:, t], t, last)
    return Result(version, study, busy, stop, p)


def three_versions(n: int, days: int, seed: int, s: Settings | None = None, chance=None) -> dict | None:
    """The three versions' days, by name, or None while the switch is off."""
    s = load() if s is None else s
    if not s.switched_on:
        return None
    return {v: make(v, n, days, seed, s, chance) for v in VERSIONS}


def over_ranges(s: Settings):
    """(name, settings) for the settings as they are, then for each number at each end of its range, one at a time."""
    yield "as set", s
    for name, x in numbers().items():
        for end in sorted(set(x["range"])):
            if end != getattr(s, name):
                yield f"{name} {end}", replace(s, **{name: end})


def answer(read, n: int, days: int, seed: int, s: Settings | None = None) -> dict | None:
    """read(Result) -> a number, as the lowest and highest over the three versions and over each number's range, with the
    lowest and highest share that had stopped. None while the switch is off. Numbers move one at a time, so two at their
    ends together can go further, and chance adds its own error."""
    s = load() if s is None else s
    if not s.switched_on:
        return None
    rows = [(v, name, float(read(r)), float(r.stopped.mean()))
            for name, t in over_ranges(s) for v, r in three_versions(n, days, seed, t).items()]
    got, gone = [r[2] for r in rows], [r[3] for r in rows]
    return dict(low=min(got), high=max(got), stopped_low=min(gone), stopped_high=max(gone), people=n, days=days, rows=rows)
