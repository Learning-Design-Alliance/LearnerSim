# Rig 1 wind tunnel: block B48 (discrimination @ P3 attempt: response)

Rule written 4 Nov 2026 (claude/unspecified, wind-tunnel agent) **before the counted runs**; driver
`windtunnel_block.py` (PLAYBOOK 5d rig 1; phase blocks). Spent seeds 0-2 only.

## The block

- Unit: `discrimination @ P3 attempt: response`, the only unit discrimination has, so a pass here covers the whole
  mechanism (level **isolated**).
- Slice of world.py, by the mechanism's equation (mechanisms.yaml: P(confuse) = 1 - (1 - sim_l sigmoid(-disc_l))
  (1 - sim_r sigmoid(-disc_r)); disc += DISC_G (1 + DISC_ERR confused)): `attempt()` from `q_now = ...` to the
  `if learn and not GUESS_NO_RETRIEVAL:` increment, and the `if GUESS_NO_RETRIEVAL:` increment (lines 1704-1719 and
  1770-1776 today; anchors, not line numbers, so the slice cannot drift silently).
- Store: `w.discrim`. Boundary inputs: the attempt's locals at that line (p before confusion, mc, cued, support,
  guess, is_short, k_c, k_short, idx, sel_hi, learn), `w.sim`, `w.day`, and the random stream.
- Finding before any run: the phase ledger's statement set for this unit (tangle_classification, `equation lines`
  tags) is lines 1672-1682, the **peer-help and misconception-passing code**, and the actual confusion lines
  (p_l, p_r, confused) are tagged `help-seeking-gaming` or untagged. The equation-line references in mechanisms.yaml
  (world.py 1578-1588) are stale by about 120 lines, so the tagger reads the wrong statements. The ledger's boundary
  for B48 (fires(), the misconception readout) is therefore not this block's boundary. Only 1 of the 12 tagged
  statements lies inside the slice (`windtunnel_block.py --check`).

## Target, pass rule, null world

Target: **IL1_d1** (held-out; band [sealed]-[sealed]; mapping provisional, staged disclosed transfer). Under a pass on
a provisional row validates nothing toward criterion (d); here it decides only the rig-1 question: can the block alone
produce its target when everything around it is held fixed.

The test (`il_block`): IL1's own schedule (patterns.il_interleaving: same arms seed 6112, same sequences seed 6113, same
"tell" lessons, same test forms 6114-6115) on a branch of the day-300 world, with the rest of the model held fixed: the
live branch practises with `learn=False`, so theta, item stability, spacing, familiarity, span and attribution do not
move; the only state the practice moves is the tunnel's own `discrim`, driven by the live attempts' boundary inputs.
The test is world.py's own `test_score`, one day later, on the held-fixed branch with the tunnel's store put in.

PASS when all hold:
1. byte identity: over the whole year of each run, the identity tunnel (world.py's constants, every boundary input
   replayed) reproduces the live `discrim` and every local the slice assigns, at every call (float tolerance 1e-12
   relative);
2. the planted perturbation (DISC_G x 1.01 in the tunnel only) is detected (the identity check is not blind);
[sealed] block-alone IL1_d1, mean over seeds 0-2 at N = 1,500, inside [[sealed], [sealed]];
4. the null world (DISC_G = 0 in the tunnel: discrimination never trains) gives a seed-mean IL1_d1 outside the band.

FAIL otherwise; "FAIL (null passes)" when 4 fails (the target cannot see the block).

On PASS: discrimination's `validation_levels.isolated` becomes C2 (verified alone: byte identity, its own target
reproduced alone, its null fails; not C3, since no constant was fitted by a pre-stated rule). On FAIL: no rung.

## Prior and what was known in advance

A smoke run of the driver (N = 500, seed 0) was read before this rule was written: identity held, the perturbation was
detected, block-alone IL1_d1 [sealed], null [sealed], integrated [sealed]. N = 500 is not screening-safe for IL1_d1
(out/WINDTUNNEL.md), and .241 sits near the band's lower edge. **Prior P(PASS) = .55.**

## Result

Runs: `windtunnel_block.py --run --seed {0,1,2}` at N = 1,500 (about 10 minutes each, 2 cores), aggregate out/windtunnel-rig1.json (`--report`). Byte identity held on every seed for all three blocks (B08 about 72,000 calls a year, B07 37,000, B48 26,000; 0 store or output mismatches); the planted 1.01 perturbation was detected on every seed for every block. Outside writes replayed: 48,000 cells a run into B08's `half` and B07's stores (1,500 learners x 32 cells, one reset event), none into B48's `discrim`.

**PASS.** Block-alone IL1_d1 [sealed], [sealed], [sealed] (seeds 0-2; mean [sealed], inside [sealed]-[sealed]); null (DISC_G 0) [sealed], -.097, .036 (mean -.024, outside). The integrated harness on the same worlds read .399, .161, .308: the block alone, with nothing else learning, reproduces the integrated effect (seed 1 is below the band in both). Interleaving moves discrimination by .15-.16 per neighbour pair, blocked practice by 0 (a cued item trains no discrimination). Recorded: discrimination `validation_levels.isolated` C2. The row is provisional: this counts toward no criterion (d) pass. Prior .55, so surprise about 0.9 bits.
