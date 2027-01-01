"""Discouragement after failures in one subject also lowers effort in the others.

Neither source below ties the loss to effort. Both found that people do worse at another task after failing. That they do worse because they try
less is the simulator's way of bringing it about, and not a finding.

THE IDEA (plain words, for a reader who does not code)
  A learner who fails a lot, and thinks "I can't do this", tries less hard for a while. The model keeps that to the subject it
  happened in: a bad mathematics lesson does nothing to the reading that follows. This part lets it reach the other subjects.
  "Discouragement" is the simulator's word. The first source says "learned helplessness", the second "failure".

  The size is the share of each other subject's discouragement that is added to this subject's own. 0: none, the model's own part. 1: all of it,
  and then it no longer matters which subject the failures were in, as long as no subject holds extra effort (see below). THE SHARES ADD UP. At
  .5, one other subject as discouraged as this one weighs half as much as its own; three weigh 1.5 times as much, and five 2.5 times. Below 0:
  discouragement elsewhere makes a learner try harder here. In the second source people did better when the next task counted for the goal that
  had been hurt. They were asked how involved they were in it: involvement had risen, and carried part of the gain.

  The model also keeps the opposite: a failure put down to too little effort makes a learner try harder in that subject for a while. That
  does NOT cross here, since we know of no source that says it does. EXTRA_EFFORT_TOO = True lets it cross by the same share, for those who
  want to see what would follow.

WHERE IT COMES FROM
  Hiroto, D. S., & Seligman, M. E. P. (1975). Generality of learned helplessness in man. Journal of Personality and Social Psychology,
  31(2), 311-327. https://doi.org/10.1037/h0076270
    96 students, assigned to groups (how is not said). After noise they could not stop or problems they could not solve, they did worse at a
    task of another kind, on some measures. Asked afterwards, the groups did not differ in "amount of trying" (page 324). They saw both tasks
    as parts of one experiment, and whether anything was carried out of the laboratory is not known (page 326).
  Brunstein, J. C., & Gollwitzer, P. M. (1996). Effects of failure on subsequent performance: The importance of self-defining goals.
  Journal of Personality and Social Psychology, 70(2), 395-407. https://doi.org/10.1037/0022-3514.70.2.395
    Students, by lot. After failing at a goal of their own they did worse at a task that had nothing to do with it, and brooding over the
    failure accounted for that. Failure at other goals lowered how involved they said they were.

WHAT IS IN DOUBT
  The size, and even the sign. ON is a value to try and not an estimate. And the way it works: in the first source students did worse, but
  by their own word they had tried as hard as the others; in the second it was brooding. This model lets discouragement act through effort
  only, so the loss may be real and this part may put it in the wrong place. Their cause was that nothing one did made a difference. The step from that to
  wrong answers put down to lacking ability is ours. One share for everybody is ours too: it may hang on how a person explains the failure.
  What was never checked stands on the sheet and in ABOUT.

WHAT ALWAYS HOLDS (checks/test_discouragement_reach.py tries each)
  Extra effort elsewhere changes nothing, however much there is. A night's fading before or after the part comes to the same. Between 0 and
  1 a subject with more discouragement of its own never suffers less than one with less. And as long as no subject holds extra effort:
  discouragement adds up in any order, carrying a share when a failure happens is the same as carrying it when effort is asked for, and at
  size 1 every subject suffers alike. Once a subject holds extra effort, none of these three has to hold.

    python3 tools/try_part.py contributing/parts/discouragement_reaches_other_subjects.py
"""

ABOUT = {
    "name": "Discouragement reaches the other subjects",
    "part": "carried-discouragement",                # the sheet: contributing/parts/sheets/carried-discouragement.yaml
    "added_by": "maintainers",
    "sources": ["10.1037/h0076270", "10.1037/0022-3514.70.2.395"],
    "measure": "failure or none in one school subject, by lot, then the same work in another subject at once and on the next day",
    "holds_for": "doing worse at another task, not trying less, was shown, and only within one laboratory visit, after much failure or a false word of it, with students",
    "never_checked": "by the sources named: ordinary mistakes in one school subject and then work in another; the next day; children in their lessons",
    "doubt": "the size is not known, the sign may turn with what the next task stands for, neither source ties the loss to effort (in one, students said they had tried as hard; in the other, brooding accounted for it), and the step from what nobody can control to wrong answers is ours",
}
OFF = 0.0
ON = 0.5            # half of each other subject's discouragement is added, and the halves add up: a value to try, taken from nowhere
SIZES = (-1.0, 1.0)
EXTRA_EFFORT_TOO = False   # True: extra effort crosses as well. A possibility without a source


def part(present, from_here, from_elsewhere, extra_effort_elsewhere, size):
    """`present` has already had `from_here` taken off."""
    carried = from_elsewhere - extra_effort_elsewhere if EXTRA_EFFORT_TOO else from_elsewhere
    return present - size * carried
