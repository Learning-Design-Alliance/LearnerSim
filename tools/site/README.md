# The website's page builder

`build.py` writes the hand-written pages of the website in `site/`: `index.html`, `how-it-works.html`, `theory.html`,
`progress.html`, `methods.html`, `proofs.html`, `glossary.html`, `take-part.html` and the brief `all-components.html` (linked from `methods.html`, not in the navigation) (`status.html` is a redirect to `progress.html`). The model explorer, `site/explorer.html`, is built
separately by `tools/build_explorer.py`. The shared style is `site/assets/site.css` and
`site/assets/lda.css`, edited directly. The header, footer and theme button are `lda_bar.py` here and `lda-bar.css` and
`lda-bar.js` in `site/assets/`: the same three files as in learning-research-reports and learning-wiki, changed together.

    python3 tools/site/build.py           # fetch the open issues (gh api), then write the pages
    python3 tools/site/build.py --offline # write the pages from the committed issues.json
    python3 tools/site/build.py --check   # exit 1 if a committed page differs from a fresh build (never fetches)

Needs PyYAML (`model/requirements.txt`): the Progress page reads the model's registries. Run it from anywhere; paths
are taken from the script's location.

## What builds what

| file | holds |
|---|---|
| `build.py` | the page list, the navigation, the footer and the glossary page; turns `[[term-id|text]]` into a link to the glossary and stops on an unknown term |
| `src/*.html` | the body of each page written as prose: `index` (its `{{name}}` figures filled from `progress_gen.home_figures()`), `how-it-works`, `methods`, `proofs`, `take-part`, `all-components`, and the opening and closing of `theory` (`theory_intro.html`, `theory_outro.html`) |
| `theory_gen.py` | one entry per process model for `theory.html`: its claim, sources, rivals and what is open, grouped by layer |
| `theory_plain.py` | the plain-language summary that opens each theory entry |
| `progress_gen.py` | `progress.html`: each process model's level at 1.0.0 (version 1's Table 2, asserted) and now (read from `model/mechanisms.yaml`), the target ladder (`model/target_registry.py --ladder`), settings by role (`model/constants.yaml`), the test flights (`model/flight.yaml`), and the figures in `progress_data.json` and `issues.json` |
| `progress_data.json` | the programme's counts for the Progress page (the search, rivals, sources, datasets, open questions), exported by the programme without private paths, record ids or sealed values and name-checked before it is copied here; replace the whole file, never edit a number |
| `issues.json` | open issues and their labels, as last fetched by `build.py` |
| `glossary_data.py` | the glossary's terms: a plain definition and an optional technical note |

## No design advice

The site gives no design advice of its own (maintainer, 23 Dec 2026). `methods.html#advice` links to the learning-design
wiki's pages. A new comparison of teaching designs is reported as a prediction; if it bears on guidance, link the wiki page.

## For a new version

1. Update the numbers from the new release, and only from it: every number on the pages except the Progress page's
   is copied from the version's research release. In `progress_gen.py`, update `PM` (each process model's rung,
   rivals recorded and next step, from the release's table of process models) and the counts asserted under it; the
   Progress page's "now" column then starts from the new release. In `theory_gen.py` and `src/*.html`, update the
   results, the open questions and the scope (ages, subjects and settings the version has been tested on).
2. Add a process model: an entry in `theory_gen.py`'s `LAYERS`, a summary in `theory_plain.py` and a row in
   `progress_gen.py`'s `PM` (or, between releases, `NEW`), all under the registry's id.
3. Update the release citation and its DOI on `src/index.html` (`#v1-doi`), and the release link in `build.py`.
4. Run `python3 tools/site/build.py`, then the name check and `python3 tools/site/build.py --check`, and look at each
   page at desktop and phone widths before committing.

## Between releases

The Progress page is the one page that moves between releases. Its "now" figures come from the model's registries at
build time, from `progress_data.json` (replace it with the programme's latest export) and from `issues.json` (fetched
by every build). When a process model's level changes, write its next step in `progress_gen.py`'s `NEXT_NOW`; the
build stops until you do.
