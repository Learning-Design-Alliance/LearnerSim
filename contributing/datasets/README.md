# Open datasets

One small file per dataset that anyone can get, by download, by signing up, or by asking its owner. The file is a
pointer. **The data never come into this repository**, not even a sample of rows.

    cp contributing/datasets/_template.yaml contributing/datasets/city-math-2023.yaml
    # fill it in
    python3 tools/check_my_change.py

[`pisa-2022.yaml`](pisa-2022.yaml) is a finished example. No git? Use the
[Add a dataset or a summary](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=add-dataset.yml)
form.

**License.** Copy the license's name from the dataset's own page and link to where it is stated. If you cannot find
one, write `not stated`. Nobody may use the data until the owner has given one, but the file is still worth having: we
can ask.

**Data you cannot share** go another way: a summary you make on your own machine. See [`../summaries/`](../summaries/README.md).

After a maintainer has read a dataset's terms and used it, its full record (files, checksums, field meanings) goes into
`data/data-sources.json`. You do not need to write that.
