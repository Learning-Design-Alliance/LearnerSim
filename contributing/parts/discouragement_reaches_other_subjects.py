"""Discouragement after failures in one subject also lowers effort in the others.

THE IDEA (plain words, for a reader who does not code)
  A learner who fails a lot, and thinks "I can't do this", tries less hard for a while. The model keeps that to the subject it
  happened in: a bad mathematics lesson does nothing to the reading that follows. This part lets it reach the other subjects.

  The size says how far it reaches. 0: not at all, the model's own part. 1: all the way, so that it no longer matters which subject the
  failures were in. In between: a share. Below 0: failures elsewhere make a learner try harder here, which the second source found when
  the next task counted for the goal that had been hurt.

WHERE IT COMES FROM
  Hiroto, D. S., & Seligman, M. E. P. (1975). Generality of learned helplessness in man. Journal of Personality and Social Psychology,
  31(2), 311-327. https://doi.org/10.1037/h0076270
  Brunstein, J. C., & Gollwitzer, P. M. (1996). Effects of failure on subsequent performance: The importance of self-defining goals.
  Journal of Personality and Social Psychology, 70(2), 395-407. https://doi.org/10.1037/0022-3514.70.2.395

WHAT IS IN DOUBT
  The size, and even the sign. ON is a value to try and not an estimate. And the way it works: in the first source students did worse, but
  by their own word they had tried as hard as the others. This model lets discouragement act through effort only, so if they were right,
  the loss is real and this part puts it in the wrong place. What was never checked stands on the sheet and in ABOUT.

WHAT ALWAYS HOLDS (checks/test_discouragement_reach.py tries each)
  The part is linear in what is left from elsewhere. So a night's fading before or after it comes to the same, failures add up in any
  order, and carrying a share when a failure happens is the same as carrying it when effort is asked for.
  Between 0 and 1 a subject with more discouragement of its own never suffers less than one with less.

    python3 tools/try_part.py contributing/parts/discouragement_reaches_other_subjects.py
"""

ABOUT = {
    "name": "Discouragement reaches the other subjects",
    "part": "carried-discouragement",                # the sheet: contributing/parts/sheets/carried-discouragement.yaml
    "added_by": "maintainers",
    "sources": ["10.1037/h0076270", "10.1037/0022-3514.70.2.395"],
    "measure": "failure or none in one school subject, by lot, then the same work in another subject at once and on the next day",
    "holds_for": "shown only within one laboratory visit, after much failure at tasks that could not be solved, with students",
    "never_checked": "ordinary mistakes in one school subject and then work in another; the next day; children in their lessons",
    "doubt": "the size is not known, the sign may turn with what the next task stands for, and it may not work through effort at all",
}
OFF = 0.0
ON = 0.5            # half of it reaches the other subjects: a value to try, taken from nowhere
SIZES = (-1.0, 1.0)


def part(present, from_here, from_elsewhere, size):
    """`present` has already had `from_here` taken off."""
    return present - size * from_elsewhere
