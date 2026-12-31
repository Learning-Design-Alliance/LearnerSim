"""Each learner is stronger on some skills of a subject and weaker on others, by more than the model says.

THE IDEA (plain words, for a reader who does not code)
  Two children who are equally good at mathematics are not good at the same things. One is at home with fractions and lost with angles.
  The model has some of this already. This part adds more of it on the first day, by chance, and leaves every learner's mean in the
  subject where it was.

  The size is how much is added: the spread of a learner's skills around their own mean, in log-odds of a right answer. 0: nothing, the
  model's own part. At .5, somebody who gets half of the questions right on a middling skill gets 62 in 100 right on one that lies one
  such step above it, and 38 on one that lies a step below. It comes on top of what the model has.

WHERE IT COMES FROM, AND HOW LARGE IT MAY BE
  OECD (2014). PISA 2012 technical report. OECD Publishing. https://doi.org/10.1787/6341a959-en
    Table 12.9, page 231: four areas of mathematics correlate .84 to .92 at age 15, errors of measurement taken out.
  Shavelson, R. J., Baxter, G. P., & Gao, X. (1993). Sampling variability of performance assessments. Journal of Educational
  Measurement, 30(3), 215-232. https://doi.org/10.1111/j.1745-3984.1993.tb00424.x
    Read in the open report of the same name (CSE Technical Report 361). Page 14: in mathematics 49 in 100 of all variation was a learner
    doing better on some tasks than on others. Page 16: one task alone told learners apart with .21, where 1 is perfect.
  Simpson, M. A., Norberg, K. A., & Fancsali, S. E. (2024). Replicating an "Astonishing Regularity in Student Learning Rate".
  Proceedings of the 17th International Conference on Educational Data Mining, 420-425. https://doi.org/10.5281/zenodo.12729850
    Table 6, page 423: in six units of a mathematics program the variance between learners' starts was .32 to .81, in log-odds squared.
    Its model has no level of a learner's own on a skill at all.

  Our reckoning, from these: between broad areas .3 to .4 of the spread between learners, and between single tasks at least 1.5 times it.
  With a spread between learners of .57 to .90 that makes about .2 to 1.4 log-odds. The low end is too low for single skills, since an
  area is a mean over many. The high end is too high, since a good or a bad day is in it. The two sources do not settle it.

WHAT IS IN DOUBT
  The size, as above: ON is a value to try and not an estimate. Whether such differences last: here they are made on the first day,
  and less and less of what was added is left as skills are taught and help each other grow. In three made-up schools a learner's
  skills lay .32 apart on the first day without this part and .62 with it at .5; after 180 school days .56 and .69. Whether each
  skill goes its own way or whole areas do. And whether it is worth having at all: the models of practice records read for this do without, and
  one that tried it with maps gained little (https://doi.org/10.1016/j.compedu.2016.03.017).

WHAT ALWAYS HOLDS (checks/test_own_level.py tries each)
  At 0 every record is the same to the last digit. At any size every learner's mean over the skills of a subject stays what it was on the
  first day, in log-odds, and so does everything that is not a level on a skill. The mean of what they would get RIGHT may move a little all
  the same, since a step up and a step down do not weigh the same in shares.

    python3 tools/try_part.py contributing/parts/own_level_on_each_skill.py
"""

ABOUT = {
    "name": "A learner's own level on each skill",
    "part": "own-level",                             # the sheet: contributing/parts/sheets/own-level.yaml
    "added_by": "maintainers",
    "sources": ["10.1787/6341a959-en", "10.1111/j.1745-3984.1993.tb00424.x", "10.5281/zenodo.12729850"],
    "measure": "several new questions on each of several skills, and again some weeks later without practice: do learners stand high and low on the same skills?",
    "holds_for": "broad areas of mathematics at age 15, and tasks in measurement and place value in sixth grade",
    "never_checked": "single skills at one time, and whether the differences last",
    "doubt": "the size, anywhere from about .2 to 1.4 by these sources, and whether most of it is the day and not the learner",
}
OFF = 0.0
ON = 0.5            # a value to try, inside the published range and taken from nowhere in particular
SIZES = (0.0, 1.5)


def part(present, subject_level, chance, size):
    """`present` is how far the skill lies above the learner's mean by the model's own part; `chance` is drawn once for each skill."""
    return present + size * chance
