# v7w4: v7w3's self-concept setting, re-submitted on fresh seeds (draft, before any run)

## Why a re-submission
v7w3 ([PREREGISTRATION.md](../PREREGISTRATION.md); `out/v7w3-RESULT.md`) was not adopted for two reasons:
- **Replication missed on one row of 11.** DC3's near ratio averaged .152 over seeds 1–4, against a limit
  of .150.
- **P13 was harmed:** 2 of 5 seeds, under its old band (.03–.20).

P13's band has since been corrected to .05–.35 after review K15 ("Correction to P13"). Under it, P13
passes on all five seeds in both base and v7w3.

The v7w3 verdict stands. This is a new registration of the **same setting**, tested on **seeds never used
for any self-concept statistic (5–8)**, with the rules registered for v7w3.

## Setting (unchanged)
OVERRIDE:
`SC_V7W=1,SC_LAMBDA=0.5,SC_A=0.8,SC_C=-0.05,SC_PHI=0.35,SC_PSI=0.3,SC_SIGMA=2.0,SC_RESID_TAU=24.0,SC_SCALE=0.56`.
RHO_SELF .10. Code as in an earlier commit (`world.py` unchanged since).

## What is already known, and decides nothing new
- **No-harm on seeds 0–4.** Known from v7w3: under the corrected P13 band no carried pattern passes on
  ≤ 2 of 5. LA falls to 3 of 5; it is not edge-sitting by the rule (base mean more than one SD from its
  edge). Disclosed; it is not re-run.
- **The panel on seeds 0–4/1–4,** known: value SD −3% and −11%; P2's achievement r +.03, inside ±.05.

## The open test (decides adoption)
- **Replication on seeds 5–8** (`explore_selfconcept.py`, the OVERRIDE above). For each of the 11 rows
  (DC1, DC2, DC3 near, DC3 far, DC4, DV1, BF1, BF2 observed; RE1, RE4 coefficient and RE4 r latent), the
  mean over seeds 5–8 must lie in its K14 band. All 11 must hold, as registered for v7w3.
- **Expected:** most rows hold. DC3 near is the risk: v7w3's mean was .152 with a between-seed SD of about
  .03, so this row passes with roughly even odds. RE4 r (.569, band from .55) is the second risk.
- **Value-SD panel on seeds 5–8,** against a null on seeds 5–8: within ±15% at both waves.
- **Adoption:** replication holds and the panel holds on seeds 5–8.

## Reported, not counted
- Year-2 rows, DV2, RE2 and RE3 on seeds 5–8, against v7w3's registered prediction intervals.
