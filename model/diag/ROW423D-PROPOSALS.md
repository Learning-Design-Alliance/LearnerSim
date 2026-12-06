# Row 423D: proposals for David (nothing built, nothing adopted)

These proposals follow from `diag/ROW423D-START-RHO-DIAGNOSIS.md`. Its floor failed (FL9), so the evidence behind each
proposal is post hoc and exploratory. Each one says which files it would touch.

## P1. Read P8_pre_post on the reliability-matched form before START_RHO is judged against it

- **What.** Adopt the form targets.py already stages (`STAGED_AUDIT_AT4P8`): patterns.HARNESS_P8REL = 1, and score
  P8_pre_post_dis = P8_pre_post / sqrt(rel_pre rel_post) against MAP's latent band, [.85/[sealed], .89/[sealed]] =
  [.867, .937]. Then re-read row 423's guard on it.
- **Files.** patterns.py (the harness default) and the target registry. Both are pinned, so this needs a D-numbered
  decision and the registry's blind confirmation of the converted band, as targets.py requires. **No world.py change.**
- **Why.** MAP's .85-.89 is observed at marginal reliability .95-.98 (Technical Report 2024-25, Table 7.10 and Table
  7.7). The harness's 40-item sitting has a parallel-forms reliability of .86-.89. The observed band is therefore out of
  reach for any plausible true stability.

  On the staged form:

  | cell | P8_pre_post_dis [I3] | against [[sealed], [sealed]] |
  |---|---|---|
  | REL | .901 [.892, .911] | inside |
  | START_RHO .25 | .887 [.875, .899] | inside |
  | START_RHO 0 | .881 [.862, .899] | inside |
  | R5 off | .942 | above |

  So START_RHO 0 is no longer excluded by P8, and the base's "miss" disappears.
- **Alternative.** Keep P8_pre_post as a fit band, not a guard, until P1 is decided, and disclose why.
- **Caution.** The band conversion uses MAP's marginal reliability. That is a within-sitting reliability, as is patterns'
  parallel-forms one (two forms in one sitting, no occasion). Do not divide by a reliability that also removes the
  occasion error: this study's registered latent did that, and it over-corrects (every cell reads above the band).

## P2. START_G: a learner-general part in the start's independent draw

- **What.**
  - Under START_RHO < 1, draw u = mean + sd (sqrt(START_G) z + sqrt(1 - START_G) e_k), where z is one draw per learner
    on its own stream and e_k is the current per-component draw.
  - Default START_G 0 keeps today's code byte-identical (at START_RHO 1 nothing is drawn).
  - START_G 1 gives a start that is fully consistent across a learner's components and still independent of L.
- **Files.** **Needs a world.py change** (build(), at the START_RHO block), built by the main session behind a
  default-off switch. Proposed, not built.
- **Why.**
  - Today START_RHO < 1 decouples the start from L and also from the learner's other components: the cross-component
    correlation of log theta0 falls from .82 to .24.
  - That shrinks the score's true spread, which lowers the observed P8 (attenuation) and raises P5_rich_pt.
  - The emulation with the existing START_H (h also loads L, and START_H moves the start's mean) restored the
    cross-component correlation to .67 and kept rNG inside Simonsmeier's CI (-.070 at START_RHO 0).
  - But it raised P8 only [sealed] (observed) and [sealed] (staged), and lowered P5_rich_pt by [sealed].
  - So P2 is second to P1. It removes the confound in the switch, so that START_RHO can be read as what it is meant to be:
    "the start's tie to L".
- **Source status.** Simonsmeier et al. (2022), Table 2 and Table S1, report rNG -.059 alongside a pre-post correlation
  rP+ .531 (same test .642) in the same studies. A near-zero prior-gain correlation with high pre-post stability is the
  source's own pattern. That the start should keep a learner-general factor is a **model-internal hypothesis**; no
  primary source was read for it.

## P3. Carry into the final calibration pass

- START_RHO on [0, .28] (row 423), with P8 read through P1.
- If P1 is adopted, row 423's rival test should be re-run with P8_pre_post_dis in place of P8_pre_post in the guard. On
  this study's numbers START_RHO 0 would then pass P8 (P5_rich_pt's mean sits [sealed] above its band edge, with its
  interval overlapping).
- If P1 is not adopted, P8_pre_post cannot separate START_RHO's levels for the reason it misses at REL. It should then be
  disclosed as instrument-bound rather than used to keep START_RHO at 1.

## Sources relied on that are not in the research repository's articles register

- NWEA (2026). MAP Growth Technical Report for 2024-2025, Section 7.6 and Tables 7.7 and 7.10. Read here through the
  target registry's FULL-level record; not re-read.
- Simonsmeier et al. (2022) is registered (25 Nov, full text not read for that entry). It was read for rows 410 and 414
  (`SOURCE-CHECKS.md`).

**Correction, 26 Nov (independent review).** The mechanism behind P1 is partly reliability and partly rank instability
(about 42-45% of the drop on the staged form is the latter); P1 and P3 stand because on the staged form the base and
START_RHO [sealed] and 0 read inside the band, but the P5_rich_pt means at START_RHO [sealed] and 0 ([sealed], [sealed]) sit just above
its edge (.85), so P5 binds in the calibration pass as well as P8.
