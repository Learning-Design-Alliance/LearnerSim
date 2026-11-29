# v7x: a failed spaced retrieval no longer shortens a topic's half-life (draft, before any run)

## Problem
- **P2's achievement half fails.** Maths–verbal achievement r is .833 in the base over seeds 0–4 (band
  .55–.80; Möller et al. 2009, .67).
- **Where the excess comes from.**
  - It is barely moved by any ablation (.80–.85) except the spacing rule: v7f .697, no spacing .765
    (consolidation runs).
  - Broad aptitudes barely move it (.77–.81; exploration).
- P2 is listed among the patterns the base fails. Its self-concept half is now a calibration target for
  the self-concept module (v7t2), so here only its **achievement half** is used.

## Cause
`world.py` `space()`, rule v7h:
- **Success:** a new day's first retrieval multiplies a topic's half-life by 1 + SP_G2 (1 − R).
- **Failure:** it multiplies the half-life by SP_FAIL = .85.

Success depends on general ability, so able learners' knowledge becomes durable in every subject and weak
learners' decays in every subject: a general factor across subjects, built into memory.

**Prediction (direction).** SP_FAIL = 1 lowers the cross-subject achievement r, and narrows the spread of
knowledge across learners. Anything that relies on many learners being weak everywhere moves. Peer
revision's gain (M3_pairs) grows.

## Sources
- **K7** (`a literature note`): a failed attempt followed by
  the answer acts as a study, not as forgetting. In the school model a failed practice item is followed by
  feedback.
- **Möller et al. 2009** for P2's achievement r. Caveat (v7t review M4): the .67 pools grades and tests
  across ages; the model's is a 40-item test at about age 10.
- **Becker et al. 2017** for M3.

## Change
`SP_FAIL = 1.0` (OVERRIDE), with nothing else changed. No new random draws.

## Null
- **Base on seeds 0–8,** already run (`patterns-v7k-ee-base-seed{0..8}.json`). P2's achievement r:
  - .833 over seeds 0–4;
  - over 0–8, from the files, computed by the analysis.

## Calibration
**None.** SP_FAIL = 1 removes a parameter's effect; it is not fitted. Its value comes from K7.

## Tests (seeds 1–8; seed 0 was explored)
| # | Statistic | Band | Pass rule | Why it is not set by a fit |
|---|---|---|---|---|
| P2a | Maths–verbal achievement r at the end of the run (`P2_achievement`) | .55–.80 | Mean over seeds 1–8 in band | Not fitted; predicted from the mechanism |

## Adoption and no-harm (seeds 1–8, paired with the base)
- **Harm.** A carried pattern (the 19 IDs in `out/consolidate/REPORT.md`) is harmed if it passes on ≤ 3 of 8.
  Edge-sitting patterns (base mean over 1–8 within one between-seed SD of a band edge) are harmed by a
  paired shift of more than two base SDs toward that edge.
- **Predicted harm: M3** (pairs −.37 on seed 0 against a band of −.30 to −.03).
  - If M3 is harmed, v7x is **not adopted**.
  - The record then says the base's M3 pass depends on a mechanism, the shrink on failure, that conflicts
    with K7.
- **Decision across the counted patterns:** a two-sided sign test over patterns whose pass counts differ
  (58 IDs as in the spacing comparison), reported.
- **Adoption:** P2a passes and nothing is harmed.

## Reported, not counted
- **Every pattern's pass count against the base.**
- **The spread of knowledge across learners:** the SD of the mean share of limit, base against v7x.
- **P13, LA, AT3_beta:** shifts in base SDs.

## Known caveats and expected result
- **Expected:** P2a passes, and M3 is harmed, so v7x is not adopted as is. The informative result is what
  else moves.
- If M3 alone blocks it, the next step is a look at M3's source design (Becker's adults estimating
  quantities in networks, against simulated pupils answering trap items), not a retuning.
