# Papers

One small file per paper: what it is, what it reports, and where in it each number is printed. The files say what a
paper shows. They change nothing in the model until a maintainer uses them.

    cp contributing/papers/_template.yaml contributing/papers/rivera-2021.yaml     # first author, year
    # fill it in
    python3 tools/check_my_change.py

[`van-yperen-2014.yaml`](van-yperen-2014.yaml) is a finished example. No git? Use the
[Add a paper](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=add-source.yml) form. It asks
for the same things.

## What you may add

- The reference, the DOI, and a link to a legal free copy if there is one (the publisher, a university repository, the
  author's own page).
- What the paper found, **in your own words**.
- A number as printed, with its table, figure or page. A fact such as "r = .14, 98 studies" is not anyone's property.
- A short quotation where the exact words matter: at most 40 words each, 100 words in all.

## What you may not add

- The PDF, or any file copied from the publisher.
- A table or figure copied whole, or a picture of one. Give the few numbers that matter, one per finding.
- Long quotations, or the abstract pasted in.
- Test questions, survey items or teaching materials from the paper. These are often owned and sold.
- A link to a pirate copy.

This repository is public and its text is under CC BY 4.0, so only add words that are yours to give.

## What the check does

It reads the file, counts quoted words, refuses copied files, and looks the DOI up at Crossref (then DataCite) to see
that the title, first author and year are the paper you named. If neither can be reached it says so and does not fail.
Write `doi: null` and a `no_doi_reason` for a paper that has none.
