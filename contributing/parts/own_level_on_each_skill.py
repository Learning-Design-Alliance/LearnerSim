"""How far apart one learner's skills lie: the simulator's own number, made visible, and other sizes to try.

THE IDEA (plain words, for a reader who does not code)
  Two children who are equally good at mathematics are not good at the same things. One is at home with fractions and lost with angles.
  The simulator has this: when it makes a learner, it draws a number for each skill, once and for good. This part adds nothing beside it.
  It only lets you make those differences larger or smaller. Every learner's mean in the subject stays where it was, in log-odds.

  The average test result moves all the same, up or down. Don't read that as learning.

  A small sum: two skills, one a step above a learner's mean and one a step below. At a mean of 11 in 100, steps of .32 give 11.4 in 100 on
  average, steps of 1.4 give 18.2. At a mean of 50 they give 50 and 50. At 89 they give 88.6 and 81.8. The curve from log-odds to right answers
  bends, one way below 50 and the other way above.

  The simulator does the same on the first day, when nobody has learned anything. On its mathematics test (40 new written questions, only the
  first skill asked, a paper of its own for each school; 48 made-up schools of 300, seeds 71001 to 71048) 11 in 100 are right, and size 1.4
  adds 3.8 in 100 (standard error .1). Make the same test easier, so that the same learners get 75 in 100 right, and size 1.4 takes 3.7 away (.1).

  After practice it also depends on the day and the paper. All on the written mathematics questions on the skills taught by then, schools of 300:
    day 20: 1.4 adds between 3.1 and 4.4 in 100, and .6 between 0.6 and 1.1. From 10 schools (seeds 101 to 110, one paper for all) and 24
            schools (seeds 71001 to 71024, with one paper for all and with a paper for each school).
    day 30: 71 in 100 are right and 1.4 still adds 2.3 (8 schools, seeds 71001 to 71008, a paper for each school). With the simulator's
            "known" route, by which a learner who knows a skill well answers without working it out, off during the test, it takes 0.5 away.
    day 60: 1.4 adds between 1.0 and 1.2, and .6 between 0.1 and 0.3. From 48 schools with seeds 1 to 48 and 48 with seeds 71001 to 71048, a
            paper for each school.
  So part of the gain after practice comes from that "known" route. Why a gain remains at day 30 hasn't been traced.

  So: compare sizes on the same test, on the same day. Say which test, which day, how many schools and which seeds. A higher average at a
  larger size doesn't show that learners are better at the subject. To compare learners, use their mean level in log-odds, which stays.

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
    "doubt": "the size, anywhere from about .2 to 1.4 by these sources, the upper end carried over from points to log-odds; and whether most of it is the day and not the learner. A larger size also moves average test results, up on a hard test and down on an easy one, which is the test's scale and not learning",
}
OFF = 0.32          # what the simulator has: .2 on its own scale
ON = 0.6            # a value to try, inside the published range and taken from nowhere in particular
SIZES = (0.0, 1.4)


def part(present, subject_level, size):
    """`present` is how far the skill lies above the learner's mean by the simulator's own draw. The same draw, stretched or drawn in."""
    return present * (size / OFF)
