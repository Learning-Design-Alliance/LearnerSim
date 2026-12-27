"""When the default version names a better design and another plausible version doesn't agree, the report says so in words.

The report names a direction from the default version alone (a difference beyond two seed standard errors). The other versions only moved the range and "worlds agreeing", so "higher, 93%" read as an answer.
Now a named direction that some counted version doesn't share is marked "unsure", and a line says what it depends on, in the plain words of that version (`plain` in levers.yaml `worlds`).

  other way   the version names the other design: a difference with the other sign, beyond two of its own seed standard errors
  no answer   its difference has the other sign or is 0, within two standard errors: with it, neither design is shown to be ahead

A version whose difference has the same sign is not listed, however small it is there. This is the rule behind "worlds agreeing", so an answer is unsure exactly when that share is below 100%.
No simulated number changes, and no version is added.
"""
from __future__ import annotations

import math

import numpy as np

MOST = 4      # with more versions than this against it, the sentence gives their number and not their names


def names(diffs) -> int:
    """+1 or -1 when the mean of the seeds' differences is beyond two standard errors, else 0. The report's own rule for the default version."""
    x = np.asarray(diffs, float)
    if len(x) < 2 or np.isnan(x).any():
        return 0
    m, se = x.mean(), x.std(ddof=1) / math.sqrt(len(x))
    return int(np.sign(m)) if abs(m) > 2 * se else 0


def depends_on(per_world: dict) -> list:
    """per_world: {version: [difference per seed]}, counted versions only, with "base". [] when no direction is named, or when every version shares it."""
    way = names(per_world["base"])
    if not way:
        return []
    out = []
    for w, x in per_world.items():
        m = float(np.mean(x))
        if w != "base" and not math.isnan(m) and np.sign(m) != way:
            out.append({"world": w, "says": "other way" if names(x) == -way else "no answer"})
    return out


def sentence(dep: list, plain: dict) -> str:
    """What an unsure answer depends on, for a designer. plain: the plain words of every counted version but the default."""
    if len(dep) > MOST:
        return f"{len(dep)} of the {len(plain)} other versions don't share it, so don't rely on it."
    parts = []
    for says, words in (("other way", "The other design comes out ahead if"), ("no answer", "Neither is shown to be ahead if")):
        ws = [plain[d["world"]] for d in dep if d["says"] == says]
        if ws:
            parts.append(f"{words} {'; or if '.join(ws)}.")
    return " ".join(parts)
