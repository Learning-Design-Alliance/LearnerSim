# v8f re-review addendum (2026-11-02): the registration on the current base

The registration (`reviews/2026-11-01-v8f-registration.md`) was drafted and screened on the W1b base. Since then the
base changed and three scoring changes were made. This addendum states them; nothing in the registered spec is altered
except where marked **proposed**.

## What changed in the base
- **PSTATE** (adopted, scope-limited): one procedure state per component per probe sitting (no constant).
  KP-c fails on the base since (carried 24 → 23). GUESS_NO_RETRIEVAL (W1b) on by default.
- The v8f constants (world.py P2 values) were fitted on the W1b base; they were **not** refitted.

## Scoring changes since the registration (disclosure required by PREREGISTRATION)
1. **C4: carried, not credited** (no veto; harm reported). Ground: bottom-third trap errors are .47–.51 guessed on the
   current base (full size, seeds 0–4), against sources' ≈ 1–25%. Raised while C4 vetoed the value series: by PROCESS
   §10 this may not count as a correction serving v8f, so v8f's verdict must report C4's harm beside it.
2. **KP-b, EE1, EE3, S1: carried, not credited** (standing right-reason audit, all 23 carried patterns on their own
   evidence). KP-b vetoed v8f's first screen.
3. **NW-h harness corrected** (rule NWh_flat_late > NWh_wicked_late / 2; the old rule decided on a value within ±.001
   of 0). NW-h vetoed v8f's first screen (3 → 2 under the old rule).

## Go/no-go screen re-run on the current base (spent seeds 0–4, full size, harness on; not a verdict)
`a working note not in this repository`, report `out/V8F-SCREEN-PSTATE.md` (the reviewer may read this one file).
- v8f vs base: credited harm **none**; not credited harmed: C4 (5 → 0), KP-b (5 → 2). The v8e5 configuration alone
  harms the same two; v8f vs the v8e5 configuration harms nothing.
- NW-h: old rule base 3/5, v8f 2/5 (would be harm); corrected rule 5/5 and 5/5. **Under the rules as registered
  (before the three changes) the screen would be NO-GO (C4, KP-b, NW-h); under the current rules it is GO.**
- Large moves (> 5 base SDs, report only): P13_summer_loss −[sealed], C4S_gap [sealed], P1_gain_1101b [sealed], AT4_r [sealed] (AT4
  4/5), G3_value −6.3 (edge-sitting; 5/5).
- Patterns calibration rows pooled over 0–4 (part of the registered calibration pool): all 14 in band (closest to
  edges: VS6 .191 [.17, .76], EY4 .360 [.33], effort on value | SC .265 [.25], r(value, pre) .286 [≤ .32]).
  Self-concept rows were not re-run.

## Proposed (for the reviewer to accept or reject)
- Keep t = 0 and the registered verdict rule; the result line states C4 and KP-b harm and the NW-h old-rule verdict.
- Self-concept rows run on 32–36 as registered (explore_selfconcept), unchanged.
- B3/B4 (H 30 / 78 arms; calibration compared in zero and H arms) as already applied to `a working note not in this repository`,
  `score_v8f.py`.
- No re-fit of the constants on the PSTATE base (the rows still hold on 0–4); seeds 32–36 unspent.
