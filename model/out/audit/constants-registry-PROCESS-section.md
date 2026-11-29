## 20. Constants registry (3 Nov 2026)

Every module-level constant in world.py has an entry in `constants.yaml`: its value, its role (sourced, fitted,
judgement or structural), its source (citation, DOI copied from a repo file, the table or page, and how far it was
read), what the source's number measures (age, instrument, population), what the model uses it as, whether those two
agree, and for a fitted constant its target rows, grid, selection rule and the record where it was fitted.
`python3 constants_registry.py --check` fails on a constant missing from the registry, a registered value that differs
from world.py, or an empty required field; `--flags` lists the flagged entries and `--worklist` the constants to
re-derive first. The model is `data/data-sources.json` with `data/data_sources.py --check`. The equation audit
(3 Nov) is why: KC_HALF is a source's effective half-life applied as a base value, 48 of 105 target bands come from
outside ages 8–11, V8E2_PSI was fitted to a DC4 band later re-stated, and b_I was chosen as the smallest passing value,
which put TE1 at its floor.

Rules:
1. **A commit that adds or changes a constant updates `constants.yaml` in the same commit**, and `--check` passes
   before it is committed. A changed fitted value updates its `fit.record`; a new switch gets an entry like any other
   constant.
2. **A fit rule aims at the band centre, or says why not.** "Smallest passing value", "first in band" and "every row
   in band" place a row at its band edge, and the next batch then fails on seed noise (v8g c1 on TE1, .045 against
   .05). A rule written into a stub names the centre it aims at (or a distance from each centre, as does). If it
   uses another rule, the stub gives the reason, and the registry flags the entry `edge-fit`.
3. **`quantity_measured` must match `quantity_used`, or the mismatch is flagged.** That means the same quantity, at
   the model's ages, on the model's instrument. A source's effective half-life used as a base value, an annual
   correlation used as a weekly AR coefficient, or a university dropout odds ratio used for a daily quit is recorded
   as `match: no` or `partial` with its flag (`wrong-quantity`, `converted-assuming-ar1`, `off-age`). A band from
   outside ages 8–11 makes its fitted constant `off-age-band`. A re-stated band makes every constant fitted to the
   old one `fitted-to-restated-band` until it is re-fitted.
4. **Load-bearing constants get an independent re-derivation by an agent that did not set them.** That covers every
   fitted or sourced constant on an adopted or candidate stack, in `--worklist` order. The agent re-derives the
   number from the source or the fit record alone, is blind to the model's current value where it can be, and writes
   what it found. `verified_by` stays `unverified` until that record exists. A re-derivation that disagrees is a
   finding for the queue, not a silent edit.
5. A DOI enters the registry only when it is copied from a repo file that records it. A source not found is `NONE`,
   never a guess. A default entry ("not yet audited") stays labelled as one until someone has looked.
