"""How far apart one learner's skills lie: the simulator's own number, made visible, and other sizes to try.

THE IDEA (plain words, for a reader who does not code)
  Two children who are equally good at mathematics are not good at the same things. One is at home with fractions and lost with angles.
  The simulator has this: when it makes a learner, it draws a number for each skill, once and for good. This part adds nothing beside it.
  It only lets you make those differences larger or smaller. Every learner's mean in the subject stays where it was, in log-odds.

  On tests they do get better all the same. On the simulator's mathematics test after 60 school days 49 in 100 answers are right. At .6 it is
  0.26 more in 100 (standard error .07), at 1.4 it is 1.22 more (.07). On the first day, with 11 in 100 right and only the first skill asked,
  it is 0.54 more (.03) and 3.6 more (.11). All from 48 made-up schools of 300. Where most answers are wrong, a step up in log-odds wins more
  right answers than a step down loses.

  The size is the spread of a learner's skills around their own mean on the first day, in log-odds of a right answer. .32 is what the
  simulator has, and there nothing changes. At .6, somebody who gets half of the questions right on a middling skill gets 65 in 100 right
  on one that lies one such step above it, and 35 on one that lies a step below. At 0 all skills of a subject are alike for them.

WHERE THE NUMBER COMES FROM, AND HOW LARGE IT MAY BE
  No source is named for the simulator's own size where it is drawn. Published work says different things:

  OECD (2014). PISA 2012 technical report. OECD Publishing. https://doi.org/10.1787/6341a959-en
    Table 12.9, page 231: four areas of mathematics correlate .84 to .92 at age 15, errors of measurement taken out.
  Shavelson, R. J., Baxter, G. P., & Gao, X. (1993). Sampling variability of performance assessments. Journal of Educational
  Measurement, 30(3), 215-232. https://doi.org/10.1111/j.1745-3984.1993.tb00424.x
    Read in the open report of the same name (January 1993; https://eric.ed.gov/?id=ED359229). Pages 9 and 10: 105 sixth-graders, and three
    written tasks, two in measurement and one in place value, marked from 1 to 6 by two raters. Page 14: 49 in 100 of all variation was a
    learner doing better on some of them than on others. Page 16: one task alone told learners apart with .21, where 1 is perfect.
    All of that is in points on that scale, not in log-odds.
  Simpson, M. A., Norberg, K. A., & Fancsali, S. E. (2024). Replicating an "Astonishing Regularity in Student Learning Rate".
  Proceedings of the 17th International Conference on Educational Data Mining, 420-425. https://doi.org/10.5281/zenodo.12729850
    Table 6, page 423: in six units of a mathematics program the variance between learners' starts was .32 to .81, in log-odds squared.
    Its model has no level of a learner's own on a skill at all.

  Our reckoning, from these: between broad areas .3 to .4 of the spread between learners, and between single tasks at least 1.5 times it.
  With a spread between learners of .57 to .90 that makes about .2 to 1.4 log-odds. The 1.4 takes a ratio found in points as if it held in
  log-odds too, which nobody has shown. The low end is too low for single skills, since an
  area is a mean over many. The high end is too high, since a good or a bad day is in it. The simulator's .32 lies near the low end.

WHAT IS IN DOUBT
  The size, as above: ON is a value to try and not an estimate. Whether such differences are fixed, as in the simulator, or move with
  practice or with the day. Whether each skill goes its own way or whole areas do. And whether they are worth having at all: the model of
  practice records named above does without, and one that tried it with maps gained little (https://doi.org/10.1016/j.compedu.2016.03.017).

WHAT ALWAYS HOLDS (checks/test_own_level.py tries each)
  At .32 every record is the same to the last digit. At any size every learner's mean over the skills of a subject stays what it was on the
  first day, in log-odds, and so does everything that is not a level on a skill. The mean of what they get RIGHT does not stay: see above.

    python3 tools/try_part.py contributing/parts/own_level_on_each_skill.py
"""

ABOUT = {
    "name": "How far a learner's skills lie apart",
    "part": "own-level",                             # the sheet: contributing/parts/sheets/own-level.yaml
    "added_by": "maintainers",
    "sources": ["10.1787/6341a959-en", "10.1111/j.1745-3984.1993.tb00424.x", "10.5281/zenodo.12729850"],
    "measure": "several new questions on each of several skills, and again some weeks later without practice: do learners stand high and low on the same skills?",
    "holds_for": "broad areas of mathematics at age 15, and three written tasks in measurement and place value in sixth grade",
    "never_checked": "single skills at one time, and whether the differences last",
    "doubt": "the size, anywhere from about .2 to 1.4 by these sources, the upper end carried over from points to log-odds; and whether most of it is the day and not the learner. A larger size also raises test results, by 0.26 in 100 at .6 and 1.22 at 1.4 after 60 school days, which no source says",
}
OFF = 0.32          # what the simulator has: .2 on its own scale
ON = 0.6            # a value to try, inside the published range and taken from nowhere in particular
SIZES = (0.0, 1.4)


def part(present, subject_level, size):
    """`present` is how far the skill lies above the learner's mean by the simulator's own draw. The same draw, stretched or drawn in."""
    return present * (size / OFF)
