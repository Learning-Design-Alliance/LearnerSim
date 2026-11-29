# Row 400: separability and advice relevance of the open rivals (24 Nov 2026)

**Asked (David, 22-24 Nov).** Sort every open rival in the rival records (rival_audit.yaml, RIVAL-AUDIT.md,
mechanism_map.yaml, mechanisms.yaml) into (a) does not change the advice (row 195's advice test), (b) separable
(separating power = rival difference / target noise over 1 on some target), (c) changes the advice and cannot be
separated. Report separating power for every rival on every target, and which weak targets could be pooled under a model
of their correlated errors. Run on the release base as it stands, before the V1 freeze and the three-constant re-score
(David waived both for this row, 24 Nov).

**Design.** `diag/row400_separability.py`; its docstring is the pre-registration, committed alone before any run.
Amendments 1-3 are plumbing made before any result was read (a report renderer; string constants on the targets readout
and the three memory rivals that G9 refuses; an import path). Addendum 1 was registered **after** the registered read and
before its own runs; it is reported beside the registered classes, never in their place. Development evidence on spent
seeds only. No held-out target, no corpus, no sealed data read. No model file or constant changed.

Outputs (aggregates only): `diag/out/row400/report.json`, `report.md` (every rival's verdict line, the full
separating-power table rival x target, the pooled SP), `addendum1.json`. Per-seed records stay in the session scratch.
Compute: about 1,250 jobs, 4 workers, about 6.5 h wall.

## Floor: PASS

All seven floors passed: rival_score's self-test; the null (a constant set to its own default equals the base by
digest on all four readouts); every rival constant took at every design-world install, and all 33 banded rows are role
tuned; the advice plant (R188_NOHALF 0) confirmed at E6 (-.070, SE .005) and E7 (-.130, SE .023), the expected
direction; the deranged control (the base on disjoint seeds) gave no advice candidate and no separable target (max SP
.81); the separability plant (GAMMA_R 2.7) moved H1_bottom up (+.021, SE .002) and the synthetic SP check was exact; a
planted family on the real targets won (posterior 1.00).

## The rival list

150 rivals across the four records; 4 not open (two are the base, two absorbed into the base). Of the 146 open:

| how sorted | n |
|---|---:|
| run on the base (a world switch exists) | 38 |
| targets readout only (form of V8F / V8E2, off in the base's advice) | 4 |
| by construction (a reading of a statistic, or the estimator) | 8 |
| no switch: not sortable by run (audit classes B, C, D; newer mechanisms.yaml rivals; the v7a selector) | 96 |

## Classes

Registered read (16 seeds for the advice test), with Addendum 1 (E7 at all 31 spent seeds) beside:

| class | registered | after Addendum 1 |
|---|---:|---:|
| (a) does not change the advice, by run | 3 | 27 |
| (a) by construction (8 not run; 4 targets-only) | 12 | 12 |
| (b) separable, and the advice moves or is unsettled | 9 | 4 |
| (c) changes the advice, no target separates it | 1 | 1 |
| (c?) advice not settled, not separable | 20 | 1 |
| switch does not reach the base (inert) | 2 | 2 |
| not expressible on the base (G9 refuses it) | 3 | 3 |
| no switch: unsorted | 96 | 96 |

Every "advice changes" result is a **size change of at least .05 SD inside the same settled label**: no recommendation
flips sign or class. They are:

| rival | comparison | D search (8 seeds) | D confirmation (8 fresh seeds) | label | separable at |
|---|---|---|---|---|---|
| coupling/no-intrinsic-growth (c) | E3 | -.090 (SE .011) | -.081 (.014) | REFERENCE AHEAD both | none (max SP .57, G1R_pav) |
| spacing/v7f-deficient-processing (b) | E1 | +.069 (.013) | +.069 (.014) | ARM AHEAD both | V8E_r_effort_pre 3.20, RE2 2.95, P13 2.28 (toward), G1R_map 1.68 |
| spacing/m1f-failure-as-study (b) | E1 | +.056 (.010) | +.058 (.008) | ARM AHEAD both | V8E_r_effort_pre 2.77, RE2 2.46, G1R_map 1.89 |
| response/common-rate (b) | E2 | +.068 (.013) | +.071 (.013) | ARM AHEAD both | RE2 2.36, V8E_r_effort_pre 1.99, V8E_ach_to_value 1.91, P13 1.56 |
| lesson/curriculum-ceiling (b) | E1, E2 | +.116, +.114 | +.122, +.128 | ARM AHEAD both | V8E_ach_to_value 2.34 |

Every separating move of these four (b) rivals is AWAY from the source except v7f's P13 and H1_bottom: the targets that
separate them disfavour them.

Separable but advice-irrelevant once E7 resolves (registered (b), Addendum 1 (a)): spacing/forgetting-only (P13 2.37,
RE2 1.74), item-memory/persistent-recall-state (H1_top 1.10), parental/none (H1_top 1.31), ae-interest and ae-efficacy
(V8E_r_P_value_within_a70 1.57, 1.56). value/R1-slow-consolidation separates strongly (V8E_ach_to_value 5.73) but its
mechanism does not run in the base's advice.

**Class (c) disclosure.** coupling/no-intrinsic-growth (R_INTRINSIC 0): E3 (massed restudy against massed practice at
30 days) moves -.09 SD, staying REFERENCE AHEAD, and no target separates it (largest SP .57; pooled .69). The first
candidate for a designed experiment. **(c?)** after Addendum 1: known-state/logistic-only, E7 still unresolved at 31
seeds (D +.008, SE .017); it is also a pooling candidate (pooled SP 1.07).

**Why E7.** All 25 rivals left unsettled at 16 seeds were unsettled at E7 alone (paired SE .019-.021 against the
.0167 the rule needs). At 31 seeds every one resolved to no change except known-state/logistic-only. Five rivals move
E7's label from "open" to "settled: no material difference" with |D| under .03; that is a label wording change in an
open comparison, not an advice change.

## Pooling candidates (rho .5 within a shared source; 0 and .9 beside)

Rivals no single target separates, whose weak moves (2 paired SE, SP at most 1) pool past 1:
- discrimination/spacing-only: 1.83 (1.53 / 3.22) over 13 targets, B2 and B5 among them;
- self-concept/general-factor-noise and suppression-artefact: 1.26 (1.29 / 1.26) over 12 self-concept and value rows
  (targets readout only; the two switches read identically on these rows);
- known-state/logistic-only: 1.07 (1.08 / 1.07) over 9 targets.
Caveat: with 4 seeds on the 33 rows, "moves at 2 SE" admits seed noise (t, 3 df), so some weak moves are chance; the
error model (rho within a primary source, 0 across) is ours. A pooling candidate is a proposal, not a separation.

## Rivals that could not be sorted

- **Not expressible on the base:** memory/power-no-floor, memory/storage-retrieval, memory/interference
  (world.py `_g9_init` refuses them; G9 is in the release base).
- **Switch inert on the base:** effort/no-rate-drift, discussion/confidence-only (bit-identical on every readout).
- **No switch (96):** single-reader record leans only. The audit codes 14 as "(c) candidate" (a gap coded as changing
  advice, and no target that sees it): coupling/directed, coupling/conjunctive, load/context-cued-chunks,
  item-memory/teaching-value, response/step-process, chunking/relational-state, transfer/multidimensional-distance,
  options/nominal-response, options/plausibility-floor, gaming/content-placed and four reading-media rivals. These are
  not findings.

## Provisional on the three-constant re-score

transfer/no-span (NOTICE_0 beside NOTICE_K), attribution/error-run-quitting (Q_RUN, Q_AB), belonging/none (BEL_SKIP in
the skip logit), and two unsorted (attribution/content-driven-quitting, reading-media/interruptions). All three run ones
read (a) after Addendum 1. Every class here rests on the base before the re-score.

## Caveats

Development evidence on spent seeds. A class is about the switch as built (the rival screen's NOT YET EXPRESSIBLE states
still apply). The 33 rows' noise is their band read as +-2 sigma (a convention). Addendum 1 was decided after the
registered read. Five value and self-concept rivals are scored by the targets readout's C2 configuration, which runs V8F
and V8E2 while the advice base does not.

## Proposals (not made)

1. Read E7 at 31 seeds in any later advice test of this kind: 16 seeds cannot resolve it.
2. coupling/no-intrinsic-growth's E3 size change goes to a discriminating-design search (the (c) route).
3. The four (b) rivals that move advice sizes are each disfavoured by the targets that separate them; disclose with
   their SPs rather than carry them as flags.
4. The memory rivals need forms built on G9's store before they can be sorted.
