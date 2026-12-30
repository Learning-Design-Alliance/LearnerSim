"""A part that is WRONG ON PURPOSE, so that you can see what the tool says. It is not on the shelf.

THE IDEA
  Each wrong answer in a row makes giving up more likely by the same step.

    python3 tools/try_part.py contributing/parts/broken/steeper_giving_up.py

WHAT IS WRONG
  Steps add up without end. After enough wrong answers the "chance" of giving up is above 1, and no chance can be. The idea may be
  right; the formula is not. One that works takes a share of what is left instead of adding a step:

    return present + (1 - present) * (1 - (1 - size) ** wrong_in_a_row)

  Put that line in the place of the last one and run the command again.
"""

ABOUT = {
    "name": "Every wrong answer in a row makes giving up more likely",
    "part": "giving-up",
    "added_by": "maintainers",
    "sources": "NONE",
    "measure": "where practice sittings end, beside the run of wrong answers before the end",
}
OFF = 0.0
ON = 0.05
SIZES = (0.0, 0.2)


def part(present, wrong_in_a_row, conscientiousness, size):
    return present + size * wrong_in_a_row
