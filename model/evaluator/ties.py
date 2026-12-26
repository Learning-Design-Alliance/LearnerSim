"""When two designs give every learner the same result, the evaluator says so instead of printing a difference of 0.

A difference of exactly 0 for every learner is not a small effect. It means that nothing in the model responds to what differs between the designs, or that the check cannot see it. Printed as
"+0.000" it reads as a finding that the designs work equally well. So the report prints no size and no winner there, and one of three sentences:

  nothing   every learner ends the same: all recorded outputs, and the learners' whole state (end_state), in every world and seed. An exact tie can also be what a source says (being told only right
            or wrong against nothing, on word lists), and the sentence is true of that case too
  edge      a check on which every learner scores 1, or every learner 0, under both designs. The tie is about the check. This is rare: some learners guess, and a guess is sometimes right
  output    the same on this output, while the learners differ somewhere (or their state was not recorded: a run from before this module)

WHY THE STATE. A check counts right answers out of 40. Two designs that differ by a hair can give everyone the same count, and then something did respond. So "nothing" needs the state as well as the scores.

WHAT IT MISSES. Two designs that nothing meaningful tells apart, but that differ by a trace: through the clock (the second at which a question was seen), or because skills of one subject lift each other
(two topics in either order). They still get a size, close to 0, and nothing here marks it. So does a check far too hard or too easy: the few guesses and slips
differ between the designs. A size close to 0 is therefore not shown to be a finding by the absence of a sentence.

No rule, setting or simulated number is changed: end_state reads a finished arm and draws nothing.
"""
from __future__ import annotations

import hashlib

import numpy as np

CHECKS = ("immediate", "delayed_7", "delayed_30")
CANT_TELL = "can't tell"
SAYS = {
    "nothing": "Identical for every learner: nothing in LearnerSim responds to what differs between these designs in this setting. This is not evidence that they work equally well.",
    "top": "Every learner gets everything right on this check under both designs. That is about the check, not the designs: use a harder one.",
    "bottom": "Every learner gets everything wrong on this check under both designs. That is about the check, not the designs: use an easier one.",
    "output": "The same for every learner on this output, so it cannot tell these designs apart. Other outputs may, or a check at another time or of another difficulty. This is not evidence that they work equally well.",
}


def end_state(w) -> str:
    """A fingerprint of every array the learners' world holds (knowledge, memory, beliefs, when each question was last seen). Reads only."""
    h = hashlib.sha256()
    for k, v in sorted(vars(w).items()):
        if isinstance(v, np.ndarray) and v.dtype != object:
            h.update(f"{k}{v.dtype}{v.shape}".encode())
            h.update(np.ascontiguousarray(v).tobytes())
    return h.hexdigest()


def find(records, arm, ref, output):
    """None, or the kind of tie between two arms on one output. records: every run of the design (all worlds and seeds)."""
    records = list(records)

    def same(o):
        pairs = [(np.asarray(r["arms"][arm][o], float), np.asarray(r["arms"][ref][o], float)) for r in records]
        return all(np.array_equal(x, y, equal_nan=True) for x, y in pairs), pairs
    tied, pairs = same(output)
    if not records or not tied or all(np.isnan(x).all() for x, _ in pairs):      # an output nobody has is not a tie
        return None
    states = [r.get("state") for r in records]
    if all(s and s[arm] == s[ref] for s in states) and all(same(o)[0] for o in records[0]["arms"][arm]):
        return "nothing"
    if output in CHECKS:
        for kind, end in (("top", 1.0), ("bottom", 0.0)):
            if all((x == end).all() for x, _ in pairs):
                return kind
    return "output"
