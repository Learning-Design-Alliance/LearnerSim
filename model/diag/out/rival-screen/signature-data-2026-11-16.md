# Data that could read the open rivals' own signatures (16 Nov 2026)

The data-expert agent answered this read-only, from `targets.yaml`, `data/data-sources.json`, the maintainer's dataset index and the
code that computes each statistic. Nothing was downloaded. Every use here is development only. A product rule
has to rest on the published papers. Using Eedi or any other sealed source, or asking for a fresh export, is David's
decision. Crossref checked each DOI.

These are next actions under PLAYBOOK §12.0, for the rivals that are OPEN: NEEDS A TARGET. Fix-queue rows are added
once the sink-audit and joint-fit agents, which are writing rows now, have finished.

## The main finding: seven signatures already have published bands

Seven signature statistics have a band in `targets.yaml` but are not among the 33 rows the screen scored
(`lab/clone_lab.py` `Readout.targets`). Six were named in the request; M4_reciprocity was named as a band already.

| Statistic | Rival | Base -> rival | Band | Reading |
|---|---|---|---|---|
| G4_wa | goals/no-harvest-link | [sealed] -> [sealed] | in targets.yaml | base inside, rival outside: separates them now (band is a construct proxy, Fritz et al. 2023 measured dishonesty, not hint harvesting) |
| TG_ratio | transfer/no-span | 2.50 -> 0.94 | in targets.yaml | base inside, rival outside: separates them now (band is grade 8, off-age; Schwartz et al. 2011, 10.1037/a0025140) |
| P8_pre_gain | lesson/curriculum-ceiling | [sealed] -> [sealed] | [[sealed], [sealed]] | both inside: the band is too wide to separate them |
| M1_asymmetry | discussion/confidence-only | 2.18 -> 1.55 | >= 5 | base itself outside: a base failure; cannot separate until the base is fixed |
| IAFM_theta | coupling/no-intrinsic-growth | [sealed] -> [sealed] | [[sealed], [sealed]] | base itself outside |
| C4S_gap | options/misconception-only | .094 -> -.141 | >= .15 | base itself outside |
| M4_reciprocity | peers/nominations-not-help | .974 -> .673 | [.30, .60] | base outside; the rival moves toward the band but does not reach it |

When the base is outside a band, that is a failure of the base model and goes into the fix queue as one. The rival
cannot be judged on that statistic until it is fixed.

## The three cheapest new targets

1. **Score rivals against the banded signatures above**, beside the 33 rows. This needs no new data.
2. **An interleaving known answer with spacing held equal, plus the similarity moderator.** Sources: Kang & Pashler
   2012 (10.1002/acp.1801), interleaved against blocked-but-spaced, where spacing alone did not help; and Brunmair &
   Richter 2019 (10.1037/bul0000209), where the benefit grows with how similar the categories are. Together they
   separate discrimination/spacing-only from discrimination/none. Both papers must be read before the sizes are used
   (CLAUDE.md). Note: the base B5 is .141, outside its band (0.4, 2.0).
3. **R4 on the TIMSS longitudinal data already on disk** (`timss2023-longitudinal-g45`). The liking scale's alpha
   rises only .01-.07 from G4 to G5 (`a separate study`), far below the plant's
   +.23. This probably already reads against R4 at the planted size.

## Next in line

- **The class prior** (estimation/class-prior). Replicate on `edmcup2023` `class_id`. The Eedi result is +0.0013
  nats and not replicated (`a separate study`).
- **r(pre, gain)** (lesson/curriculum-ceiling). Read it on ECLS-K:2011 (`ecls-k2011-k5puf`), corrected for
  regression to the mean. Whether the manual prints the reliabilities needed is unverified.
- **IAFM_theta.** A sharper form: first-attempt accuracy on components met late in the year against those met early,
  holding difficulty. This is the data-expert's own suggestion and is untested.

## No data yet

- **discussion/confidence-only:** no school-age discussion data. `delidata` is adult data, with an unverified
  confidence field. Trouche, Sander & Mercier 2014 (10.1037/a0037099) tests arguments against confidence directly,
  in adults.
- **peers/nominations-not-help:** no data on actual help events at these ages. SOCIOMET-F records nominations only.
  It would take a new collection.
