# D0068 Held-out bands and registry records are read from a private file

Recorded 6 Dec 2026, on the maintainer's instruction of the same day. Proposed and merged by an agent, under the programme's
rule for an agent's own pull request.

**Why.** The programme scores its held-out statistics (`checks/sealed-keys.json`) once, at its held-out stage, so no
choice that shapes the model may read a held-out target. D0047 took their values out of the fast tier but left the band
registry public: 48 of the 96 bands in `model/patterns.py` `BANDS` belong to held-out statistics, and the same bands,
their source values and their registry records stood in `model/targets.py`, `model/targets*.yaml`,
`model/target-ages*.json`, the 26 frozen `model/versions/patterns_v*.py`, scorers, diagnostics, reviews and outputs. A
public band is a target any fitting session can read.

**What changes.**
- `model/sealed_bands.py` reads a private file named by the environment variable `LEARNERSIM_SEALED_BANDS`. Each place
  that held a held-out entry keeps the statistic's name and reads the entry back from the file, in its original order,
  when the variable is set: a dict wrapped as `_SB.restore("<file>:<structure>", {...})`, a registry record cut to a
  stub (its fields that hold no number, and `sealed_fields: [names]`), and a literal in code as
  `_SB.lit("<file>@<line>-<n>")`. With the file every structure is what it was; without it every held-out band is
  absent. The file holds 1,044 Python entries and 110 registry records from 52 files, and 123 literals from 26 files.
  The programme keeps it privately; only its held-out stage sets the variable.
- Without the file a verdict that needs a held-out band is `SEALED`: no verdict, never a pass or a fail.
  `patterns.inside()` returns it, a verdict line counts it apart (`V5A: 0 OF 2 | failed: T1, C4 | sealed: D1, Z1, Z3`;
  with nothing sealed the line is as before), `REPRODUCES n OF m EMERGENT PATTERNS (k SEALED)`, and the run's JSON
  writes `"sealed"`. `staged_check.overlay()` declares a sealed key without banding it; `target_registry.py --check`
  skips a stub record and names the registered scorers it cannot build (`score_flight1`, `score_overlay1`,
  `score_overlay1b`, `score_v8h`). A script that needs a held-out literal stops with `sealed_bands.SealedValue`.
- The fast tier's reference is regenerated without the file. No statistic moved (457 scalars, all exact); only the
  verdict lines and their checks changed, because held-out checks now read `sealed` where they read pass or fail.
  With the file the run's 39 verdict fields equal the previous reference's exactly.
- Every other file that showed a held-out value was masked in place, with the CI check's own rule (a number within 80
  characters of a held-out name on its line, and a number under a held-out key or record in JSON and YAML): `[sealed]`
  in text, comments and strings, `sealed` in YAML (a plain scalar), `null` in JSON: about 44,000 numbers in about 440 files.
  The rule is wide, so some numbers beside a held-out name that are not its band (an age range, a reliability) are
  masked too; git history keeps every original. YAML and JSON files were checked to keep their structure (every change a
  string to a string or a number to `sealed` or `null`); three YAML files that did not parse before were masked as text.
- `tools/seal_bands.py`: `--extract --private PATH` moves the entries (PATH outside the repository; it prints counts
  only), `--check` (CI) fails on any held-out band, target value or registry record that holds a number, with no
  baseline, and `--self-test`. `tools/check_sealed_values.py` now reads a JSON or YAML hit from a value, not from a
  digit in a nested key's name (an arm called `C4_off` is a name), and its baseline shrinks from 8,920 hits in 4,101
  (path, name) rows to 1,323 in 106.

**What stays public, and why.**
- `model/out/discrimination-v2/result-fixed.json` keeps its `z` map (1,265 entries name a held-out statistic): the
  ablation z of each statistic, not its value. `subsystems.py --export` builds the empirical coupling graph from it and
  `mechanisms_registry.py --check` compares the mechanisms' isolation blocks with that graph; without the held-out z
  seven mechanisms change block. Removing them is a change to the mechanism registry, left to the maintainer. (Sealed since by D0069.)
  `model/out/NOCHUNKS-R5.txt` keeps the same for its four held-out rows (the z and its direction; the values masked).
- 58 hits are numbers the check's window reaches that are not held-out values (DOIs, a tolerance `1e-9`, a multiple of
  an SD, a default of 0.0, counts in `site/explorer.html`).
- The names, and the code that computes and scores each held-out statistic.

**Disclosure.** Every held-out band was public in `model/patterns.py` from this repository's first commit (29 Nov
2026) until this change, and stays readable in its history, which is not rewritten. The targets are kept held
out, not replaced (the maintainer, 6 Dec 2026: there are not enough targets left to choose new ones), and every result
scored on them carries this disclosure: the held-out stage's scorer prints it, and the release paper states it. The
fast tier's earlier references (until this change) carried pass and fail verdicts of held-out checks. G1R_map, a
fitting target restated from G1_map, carried G1_map's band until D0067 re-derived it.

**Rivals, not adopted.**
- *Replace the exposed targets with new ones*: the maintainer's call, declined (above).
- *Commitments (salted hashes) of the bands*: a band edge printed to two decimals is found by trying every value, and
  the originals are in the history.
- *The bands encrypted in this repository*: safe with a good key, but a second secret to manage for the same reader
  that can hold a private file.
- *Delete the held-out statistics' scoring code*: the names and the code are public by design (D0047); only numbers are
  withheld, and the stage-5 scorer runs this code.
- *Delete masked outputs and records*: masking keeps their structure for the code and people that read them.

**Checked.** With the file, every Python file restores to an AST identical to `origin/main` apart from the files edited
by hand (`patterns.py`, `targets.py`, `targets_files.py`, `target_registry.py`, `staged_check.py`,
`check_sealed_values.py`); every registry record restores to its parsed original. Without the file the fast tier passes
on the regenerated reference, and so do the mechanism registry, the estimator smoke test and the contributor checks.

Band review: `model/reviews/2026-12-06-band-review-sealed-bands.md`.
