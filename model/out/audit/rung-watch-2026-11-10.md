# Rung watch reconciliation, 10 Nov 2026

`python3 rung_watch.py` printed 13 warnings at an earlier commit. This file is the plan, written and committed before any
`items.py` move or `mechanisms.yaml` edit (brief: ledger maintenance, not a study). No model runs, no data read.

Rule applied: a rung goes up only when the evidence its definition (OVERVIEW.md §5.3) requires exists in a committed
output, and rungs are cumulative (a rung needs every rung below it). Otherwise the item is corrected, or the warning is
a documented hold. A C4 warning is a hold by design (§10 candidate 8).

One property of `rung_watch.py` shapes every line below: it reads every state an item **ever** reached, and infers
BUILT from any later main-line state. A corrective move back to an earlier state therefore does not clear a warning;
only a terminal REJECTED/PRUNED, a rung recorded with evidence, or a rule change does. The rules are not changed here
(brief); a decision line is proposed instead (end of file).

## Plan, one line per warning

| # | Item | Component (rung) | Warning | Planned action | Evidence read |
|---|---|---|---|---|---|
| 1 | effort-state-support | effort-state (none) | BUILT, C2 | HOLD. STATE_HL_SHORT is a switch, byte-identical off, but checks.py has no closed-form case for it, and C2 cannot count while C0 is blocked (ENGAGE unsourced: quop-l2, assist2012 19-23 d and EDM Cup week-lag tests all failed to separate). No rung change. Hold note on the item | traces/effort_state_rig.md; a separate study (via item note); mechanisms.yaml effort-state rung_blockers; checks.py (no STATE_HL_SHORT case) |
| 2 | effort-state-support | effort-state (none) | DATA-TESTED, C4 | HOLD by design (candidate 8): day-lag test with floor passed (a separate study). Hold note on the item | a separate study (via) |
| 3 | finding-common-rate | response-and-within-task-learning (none) | BUILT inferred from SCREENED, C2 | HOLD, heuristic false positive. SCREENED is a rig-3 screen of the RATE_COMMON **removal rival** on spent seeds, set through OVERRIDE; it is no build or closed-form check of the component, and C0 is blocked (blend and ability scale unsourced). No rung change. Hold note on the item | out/audit/greybox-removal-2026-11-10.md; mechanisms.yaml rung_blockers |
| 4 | finding-greybox-simulator | coupling (C1) | BUILT inferred, C2 | HOLD, same reason as 3 (R_INTRINSIC removal screen). Coupling's C2 still lacks the checks.py cases (rho(M) = c, rest point, C_COUPLING 0) | out/audit/greybox-removal-2026-11-10.md; checks.py (no coupling case) |
| 5 | finding-greybox-simulator | response-and-within-task-learning (none) | BUILT inferred, C2 | HOLD, as 3 | as 3 |
| 6 | finding-greybox-simulator | effort-state (none) | BUILT inferred, C2 | HOLD, as 3; DRIFT_SD was NOT RUN (no drift in the base) | out/audit/greybox-removal-2026-11-10.md |
| 7 | finding-greybox-simulator | item-memory (C0) | BUILT inferred, C2 | HOLD, as 3; C1 itself is blocked (no falsification signature) | mechanisms.yaml item-memory rung_blockers |
|   | (4-7) | | | One hold-note move on finding-greybox-simulator covers all four | |
| 8 | g2-gaming | help-seeking-gaming (C1) | BUILT, C2 | HOLD. GAME_HARD switch byte-identical off exists (reconstructed move), but checks.py has no closed-form case for the ask probability or the onset logit (rung_blockers, confirmed: checks.py covers gamed attempts as non-retrievals only). C2 not raised | checks.py; mechanisms.yaml help-seeking-gaming rung_blockers |
| 9 | g2-gaming | help-seeking-gaming (C1) | CALIBRATED, C3 | HOLD until C2. fitted GAME_BASE by a pre-stated rule (G2 5/5, no gated harm; out/audit/gbase-refit.txt), but it predates one-SD margin and the item has no fresh-eyes level 1-4 audit. A hold-note move at CALIBRATED needs that audit, so it will be refused; the hold is recorded here and in the report instead, and the refusal is reported, not routed around | out/audit/gbase-refit.txt; |
| 10 | observation-model | observation-measurement (C2) | DATA-TESTED, C4 | HOLD by design (candidate 8): Eedi 2PL fit with floor, TIMSS G4 spreads. C3 stays blocked on IDIO_SD (bound only) and the contested SD b / SD theta. Hold note on the item | the observation-model study (via) |
| 11 | v8h-value-refit | value-achievement (C2) | CALIBRATED, C3 | CORRECT THE ITEM. The re-fit did not qualify (traces/v8h_refit.md, Step 3: VS6 out of band, EY4 and r_value_beta inside one SD); nothing was staged and the miss went to form triage under value-form. CALIBRATED recorded the attempt, not a pass. Move to REJECTED (a failed calibration earns no rung) with the reason | traces/v8h_refit.md §Results |
| 12 | value-form | value-achievement (C2) | DATA-TESTED, C4 | HOLD by design (candidate 8): TIMSS 2019 within-class age trend separates P from R4 (floor 10/10). Hold note on the item | microdata_test.json (via) |
| 13 | value-panel | value-achievement (C2) | DATA-TESTED, C4 | HOLD with a caveat: found the panel target NOT ROBUST and its prediction interval spans zero, so it cannot be an acceptance test; what it yields is a fit target (.065), which bears on C3, not C4. Hold note on the item saying so | robustness.json (via) |

## Rungs raised

None planned. No component named above has, in a committed output, the evidence for the rung the warning points at
together with every rung below it.

## Found while checking

- observation-measurement's `rung_blockers` says OBS_2PL is "not yet screened or adopted". It was screened
  and rode in the adopted flight 1 pre-flight stack. The C3 blocker itself (IDIO_SD judgement, bounded only)
  still stands. Recorded as a discovery; the yaml line is left to the next registry edit, since a simulator agent is
  editing mechanisms.yaml.

## Proposed decision line (not written to decisions.ndjson)

rung_watch.py: a warning on an item whose work is a rival's or a removal's screen (not the component's own build), and
the C2-C3 warnings on a component whose lower rung is blocked, are holds, not errors; let an item carry
`rung_hold: <reason>` read by rung_watch.py (shown, not counted), so a corrected or held item stops re-warning from its
history.

## Outcome (after the moves)

- Hold notes written through `items.py --add` on effort-state-support (1, 2), finding-common-rate (3),
  finding-greybox-simulator (4-7), observation-model (10), value-form (12) and value-panel (13). Each repeats the
  item's current state; none changes a state.
- v8h-value-refit (11) moved to REJECTED with its reason (traces/v8h_refit.md Step 3). That warning
  clears through rung_watch.py's documented skip for a failed calibration.
- g2-gaming (8, 9): the hold-note move was **refused** by `items.py` (a move at CALIBRATED or at the parameter
  level needs a fresh-eyes level 1-4 audit on record, and g2-gaming has none). Not routed around: the hold stands
  here and in help-seeking-gaming's existing `rung_blockers` (C2: no checks.py case for the ask probability or onset
  logit). A fresh-eyes audit of g2-gaming would let the note be written.
- No rung raised; mechanisms.yaml not edited. One discovery entry.
- `rung_watch.py`: 13 warnings -> 12, every one a hold listed above.
