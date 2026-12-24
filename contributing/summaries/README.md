# Summaries of data you cannot share

You hold records of learners and may not, or would rather not, hand them over. You can still help: run one script on
your own computer and send back only totals.

**Never send rows.** Not a sample, not with the names removed, not by email, not in an issue. This repository is
public and keeps everything for good.

## Four steps

You need [Python](https://www.python.org/downloads/) 3.9 or later and a copy of this repository (on GitHub: Code, then
Download ZIP). Nothing else is installed, and the script sends nothing anywhere.

    python3 steward/summarize.py example                       # 1. see what comes out, on made-up data

    python3 steward/summarize.py make --input scores.csv --learner student_id \
        --outcome score --by grade program --out my-summary.json      # 2. your file, your column names

3. Open `my-summary.json` in a text editor. It is short. Fill in the six lines under `about`.

       python3 steward/summarize.py check my-summary.json      # 4. reads it back in plain words

Then send it in either way: paste it into the
[Add a dataset or a summary](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=add-dataset.yml)
form, or put it in this folder as `<short-name>.json` and open a pull request.

Your CSV needs one column that tells learners apart, one or more columns with a number (a score, or 1 and 0 for right
and wrong), and any columns to group by. One row per learner or many: each learner is averaged first and counts once.

## What makes a summary safe

| rule | why |
|---|---|
| No group under 20 learners | In a small group a number can be traced to a person |
| No group where everyone has the same value | "Average 0" says that every one of them failed |
| No small group that subtraction would give back | A total less the other groups is the missing group |
| No lowest or highest value | The highest score belongs to one person |
| No names, ids, dates or typed text | Any of them can point to a person |
| You read it before it leaves | The script cannot tell that a group is called "Mr Lee's class" |
| You send one summary, once | Two slightly different ones can be subtracted |

The script does the first five. The last two are yours. So is permission: a safe summary may still need a yes from
your school, your ethics board or your data contract. Write who gave it in the `permission` line.

[`example.json`](example.json) is a finished file, made from the script's made-up data.

## If averages are not enough

Some questions need a set analysis, not averages. [`steward/requests/`](../../steward/requests/README.md) holds those: each says
what it asks, and four come with a script that you run in the same way. To score the model itself on your data,
see [`steward/`](../../steward/README.md).
