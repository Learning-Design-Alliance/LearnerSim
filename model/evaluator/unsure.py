"""When the default version names a better design and another plausible version doesn't agree, the report says so in words.

The report names a direction from the default version alone (a difference beyond two seed standard errors). The other versions only moved the range and "worlds agreeing", so "higher, 93%" read as an answer.
Now a named direction that some counted version doesn't share is marked "unsure", and a line says what it depends on, in the plain words of that version (`plain` in levers.yaml `worlds`).

  other way   the version names the other design: a difference with the other sign, beyond two of its own seed standard errors
  no answer   its difference has the other sign or is 0, within two standard errors: with it, neither design is shown to be ahead
  too small   on a test score, its difference has the same sign and is under half a percentage point (LEAST)

LEAST is a fifth of one question on a test of 40: nobody would choose a design for it, and without a least size an answer could be clear because a difference near nothing happened to fall on the right side in every version.
It holds for the default version too. It is for the test scores only (TESTS), where half a point means the same everywhere; on the other outputs a version agrees when its difference has the same sign, however small.
This is the rule behind "worlds agreeing", so an answer is unsure exactly when that share is below 100%.
No simulated number changes, and no version is added.
"""
from __future__ import annotations

import math

import numpy as np

LEAST = .005  # of the questions right
TESTS = ("immediate", "delayed_7", "delayed_30")
MOST = 4      # with more versions than this against it, the sentence gives their number and not their names


def names(diffs) -> int:
    """+1 or -1 when the mean of the seeds' differences is beyond two standard errors, else 0. The report's own rule for the default version."""
    x = np.asarray(diffs, float)
    if len(x) < 2 or np.isnan(x).any():
        return 0
    m, se = x.mean(), x.std(ddof=1) / math.sqrt(len(x))
    return int(np.sign(m)) if abs(m) > 2 * se else 0


def least(output: str) -> float:
    """The smallest difference that counts on this output; 0 when the direction alone does."""
    return LEAST if output in TESTS else 0.


def shares(m: float, way: float, size: float = 0.) -> bool:
    """Whether a version with the mean difference m agrees that the side `way` (1 or -1) is ahead."""
    return bool(m * way > 0 and m * way >= size - 1e-12)


def depends_on(per_world: dict, size: float = 0.) -> list:
    """per_world: {version: [difference per seed]}, counted versions only, with "base". size: the smallest difference that counts. [] when no direction is named, or when every version shares it."""
    way = names(per_world["base"])
    if not way:
        return []
    out = []
    for w, x in per_world.items():
        m = float(np.mean(x))
        if not math.isnan(m) and not shares(m, way, size):
            out.append({"world": w, "says": "too small" if m * way > 0 else "other way" if names(x) == -way else "no answer"})
    return out


def sentence(dep: list, plain: dict) -> str:
    """What an unsure answer depends on, for a designer. plain: the plain words of every counted version but the default."""
    if any(d["world"] == "base" for d in dep):
        return "Even by default the difference is under half a percentage point, too small to choose a design for."
    if len(dep) > MOST:
        return f"{len(dep)} of the {len(plain)} other versions don't share it, so don't rely on it."
    parts = []
    for says, words in (("other way", "The other design comes out ahead if"), ("no answer", "Neither is shown to be ahead if"), ("too small", "The difference is under half a percentage point if")):
        ws = [plain[d["world"]] for d in dep if d["says"] == says]
        if ws:
            parts.append(f"{words} {'; or if '.join(ws)}.")
    return " ".join(parts)
