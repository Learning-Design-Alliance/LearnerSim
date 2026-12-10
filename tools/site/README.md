# The website's page builder

`build.py` writes the hand-written pages of the website in `site/`: `index.html`, `how-it-works.html`, `theory.html`,
`status.html`, `methods.html`, `glossary.html` and `take-part.html`. The model explorer, `site/explorer.html`, is built
separately by `tools/build_explorer.py`. The shared style and theme toggle are `site/assets/site.css` and
`site/assets/site.js`, edited directly.

    python3 tools/site/build.py           # write the pages
    python3 tools/site/build.py --check   # exit 1 if a committed page differs from a fresh build

Standard library only. Run it from anywhere; paths are taken from the script's location.

## What builds what

| file | holds |
|---|---|
| `build.py` | the page list, the navigation, the footer and the glossary page; turns `[[term-id|text]]` into a link to the glossary and stops on an unknown term |
| `src/*.html` | the body of each page written as prose: `index`, `how-it-works`, `methods`, `take-part`, and the opening and closing of `theory` (`theory_intro.html`, `theory_outro.html`) |
| `theory_gen.py` | one entry per process model for `theory.html`: its claim, sources, rivals and what is open, grouped by layer |
| `theory_plain.py` | the plain-language summary that opens each theory entry |
| `status_gen.py` | `status.html`: each process model's certainty level, rivals recorded and next step, and the level counts (it asserts the counts) |
| `glossary_data.py` | the glossary's terms: a plain definition and an optional technical note |

## For a new version

1. Update the numbers from the new release, and only from it: every number on the pages is copied from the version's
   research release. In `status_gen.py`, update `PM` (each process model's rung, rivals recorded and next step, from the
   release's table of process models) and the asserted counts. In `theory_gen.py` and `src/*.html`, update the results,
   the open questions and the scope (ages, subjects and settings the version has been tested on).
2. Add a process model: an entry in `theory_gen.py`'s `LAYERS`, a summary in `theory_plain.py` and a row in
   `status_gen.py`'s `PM`, all under the registry's id.
3. Update the release citation and its DOI on `src/index.html` (`#v1-doi`), and the release link in `build.py`.
4. Run `python3 tools/site/build.py`, then the name check and `python3 tools/site/build.py --check`, and look at each
   page at desktop and phone widths before committing.
