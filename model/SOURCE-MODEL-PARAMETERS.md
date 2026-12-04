# Source-model parameters

The simulator uses some parameters fitted inside other published models, the FSRS spaced-repetition scheduler's, and
it names the knowledge-tracing models it compares against (BKT, PFA, iAFM, DKVMN, AKT, HawkesKT). (Pavlik & Anderson's
ACT-R parameters left world.py with G9's F2 form; `model/diag/g9_memory.py` holds them.) A fitted parameter of another model is not an empirical finding, so these are documented here,
not in learning-wiki (maintainers' decision, 25 Nov 2026). Each entry in `model/constants.yaml` or
`model/kt_mechanisms.yaml` that rests on one of them will point here, once the reference field lands, with `wiki: {simulator_doc: model/SOURCE-MODEL-PARAMETERS.md#<name>}`,
and keeps its own citation beside it. `tools/check_wiki_refs.py` checks that the reference resolves to this file and
that the name appears in it. When a value or its source changes, change it here and in the entry together.

## Constants (model/constants.yaml)

| name | value | source | where in the source | read |
|---|---|---|---|---|
| `FSRS_C` | 0.5 | FSRS algorithm specification (open-spaced-repetition wiki); no DOI | FSRS-4.5 fixed decay exponent 0.5 (a literature note 5.9; K11 2.5) | FULL |
| `FSRS_F` | 19 / 81 | FSRS algorithm specification (open-spaced-repetition wiki); no DOI | f = 0.9^(-1/c) - 1; FSRS-4.5 f = 19/81 (a literature note 5.9) | FULL |
| `S_EXP` | 0.17 | FSRS algorithm specification; no DOI | default w9 = 0.167 (a literature note 5.9) | FULL |
| `R_EFF` | 0.8 | FSRS algorithm specification; no DOI | default w10 = 0.796 (a literature note 5.9) | FULL |
| `MS_S` | 0.17 | FSRS algorithm specification (open-spaced-repetition, 'The Algorithm' wiki); no DOI | FSRS-4/4.5 stability increase S^(-w9), default w9 = 0.167 (a literature note 5.9) | FULL |
| `R401_SD_W17` | 0.5425 | FSRS-6 default parameters (open-spaced-repetition, py-fsrs 6.3.3 and the awesome-fsrs wiki); no DOI | py-fsrs 6.3.3 fsrs/scheduler.py DEFAULT_PARAMETERS l. 32-54 (w17 .5425, w18 .0912, w19 .0658) and _short_term_stability l. 697-714 (S' = S e^(w17 (G - 3 + w18)) S^-w19, clamped at 1 for Hard, Good, Easy); awesome-fsrs wiki "The Algorithm", section FSRS-6 (formula and defaults); srs-benchmark models/fsrs_v6.py stability_short_term and step; read 24 Nov 2026 | FULL |
| `R401_SD_W18` | 0.0912 | FSRS-6 default parameters (open-spaced-repetition, py-fsrs 6.3.3 and the awesome-fsrs wiki); no DOI | py-fsrs 6.3.3 fsrs/scheduler.py DEFAULT_PARAMETERS l. 32-54 (w17 .5425, w18 .0912, w19 .0658) and _short_term_stability l. 697-714 (S' = S e^(w17 (G - 3 + w18)) S^-w19, clamped at 1 for Hard, Good, Easy); awesome-fsrs wiki "The Algorithm", section FSRS-6 (formula and defaults); srs-benchmark models/fsrs_v6.py stability_short_term and step; read 24 Nov 2026 | FULL |
| `R401_SD_W19` | 0.0658 | FSRS-6 default parameters (open-spaced-repetition, py-fsrs 6.3.3 and the awesome-fsrs wiki); no DOI | py-fsrs 6.3.3 fsrs/scheduler.py DEFAULT_PARAMETERS l. 32-54 (w17 .5425, w18 .0912, w19 .0658) and _short_term_stability l. 697-714 (S' = S e^(w17 (G - 3 + w18)) S^-w19, clamped at 1 for Hard, Good, Easy); awesome-fsrs wiki "The Algorithm", section FSRS-6 (formula and defaults); srs-benchmark models/fsrs_v6.py stability_short_term and step; read 24 Nov 2026 | FULL |

## Knowledge-tracing models (model/kt_mechanisms.yaml)

| model | source |
|---|---|
| `BKT` | Corbett & Anderson 1995 (journal read 16 Nov: pp. 260-264, Eqs. 1-2) |
| `PFA` | Pavlik, Cen & Koedinger 2009 (read in full) |
| `AFM_iAFM` | Koedinger et al. 2023 Fig. 1 (read); Cen et al. 2006 section 4.1 Eq. 2 (read 16 Nov) |
| `DKVMN` | Zhang et al. 2017 (section 3 and Table 1 read) |
| `AKT` | Ghosh, Heffernan & Lan 2020 (sections 3.1-3.4, Tables 2-5 read) |
| `HawkesKT` | Wang et al. 2021 (paper read 16 Nov, Eqs. 4-10; authors' code read) |

Not listed here: `OBS_LOGA_SD_CR` (withheld until the study it comes from is published) and `STAMINA` (fitted to
data, not taken from another model).
