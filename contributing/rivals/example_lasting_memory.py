"""A rival rule, as one small file. Copy this file, rename it, and change it into yours.

THE IDEA (plain words, for a reader who does not code)
  The model says a learner's memory of a particular question keeps fading, for as long as it goes unseen. The rival says
  a share of it never fades. The two agree in the first weeks. They part after years: under the model's rule memory
  goes on falling; under the rival's it levels off.

WHERE IT COMES FROM
  Bahrick, H. P. (1984). Semantic memory content in permastore: Fifty years of memory for Spanish learned in school.
  Journal of Experimental Psychology: General, 113(1), 1-29. https://doi.org/10.1037/0096-3445.113.1.1

WHAT WOULD TELL THEM APART
  The same questions asked again at several delays, some of them longer than a year.

This file changes nothing in the model. It states the rule beside the model's own and checks both. Run it:

    python3 contributing/rivals/example_lasting_memory.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "model"))
import numpy as np  # noqa: E402
import world  # noqa: E402  the simulator
from hypothesis import given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

ABOUT = {
    "name": "A share of memory for a question never fades",
    "mechanism": "item-memory",                  # an id from the list in README.md
    "replaces": "retrievability",                # the function in model/world.py whose rule this one rivals
    "added_by": "maintainers",                   # your GitHub name, or "anonymous"
}
OFF = 0.0  # the setting at which the rival IS the model's rule


def current(strength, days):
    """The model's rule, copied from model/world.py. test_current_is_the_model fails if the copy is not exact."""
    return (1 + world.FSRS_F * days / strength) ** -world.FSRS_C


def rival(strength, days, lasting=OFF):
    """The rival's rule. `lasting` is the share that never fades, from 0 (off) up to 1."""
    return lasting + (1 - lasting) * current(strength, days)


# The checks. Hypothesis tries hundreds of inputs, the awkward ones first, and prints the smallest one that fails.
STRENGTH, DAYS, SHARE = st.floats(0.01, 5000), st.floats(0, 40000), st.floats(0, 1)
many = settings(max_examples=300, deadline=None, derandomize=True, database=None)


@many
@given(STRENGTH, DAYS)
def test_current_is_the_model(strength, days):
    assert np.isclose(current(strength, days), world.retrievability(np.float64(strength), days), rtol=1e-12)


@many
@given(STRENGTH, DAYS)
def test_off_is_exactly_the_current_rule(strength, days):
    assert rival(strength, days, OFF) == current(strength, days)


@many
@given(STRENGTH, DAYS, SHARE)
def test_it_is_always_a_chance(strength, days, share):
    assert 0 <= rival(strength, days, share) <= 1 + 1e-12


@many
@given(STRENGTH, DAYS, DAYS, SHARE)
def test_waiting_longer_never_helps(strength, a, b, share):
    soon, late = sorted((a, b))
    assert rival(strength, late, share) <= rival(strength, soon, share) + 1e-12


@many
@given(STRENGTH, DAYS, SHARE)
def test_the_lasting_share_is_never_lost(strength, days, share):
    assert rival(strength, days, share) >= share - 1e-12


def test_on_it_differs():
    """If this could not fail, the file would hold no rival."""
    assert rival(30, 3000, .3) - current(30, 3000) > .05


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("holds:", name[5:].replace("_", " "))
    print("\nwhere they part, for a memory that is at 90% after 30 days:")
    print("  days since seen    the model    the rival (a tenth never fades)")
    for days in (0, 30, 365, 3650, 18250):
        print(f"  {days:15d}    {current(30, days):9.2f}    {rival(30, days, .1):9.2f}")
