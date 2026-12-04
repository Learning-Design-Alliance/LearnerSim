# Band review: the fast tier on the shipped base (D0060)

Written 4 Dec 2026 for the pull request that records D0060. It edits guarded files (`model/targets.py`,
`model/targets-2.yaml`, `checks/fast-targets.yaml`, `checks/fast-targets-sd.json`, `checks/reference/`), so
`tools/check_band_review.py` asks for a band review.

| file | change | band effect |
|---|---|---|
| `model/targets.py` | `CORRECTED` gains P6_support (0.45, 1.50) | P6_support's band in force moves from [0.20, 1.20] to the reviewed [0.45, 1.50] |
| `model/targets-2.yaml` | P6_support's `band` [0.45, 1.5] and a `band_review_2026_12_03` note | the registry matches the code (`target_registry.py --check`, 0 problems) |
| `checks/fast-targets.yaml` | C4S_gap and C4S_bottom move from `targets` to `confirmed_out` | none: their bands stay; the fast tier prints them every run and does not gate them |
| `checks/fast-targets-sd.json` | remeasured on the shipped base (16 spent seeds, N 500) | none |
| `checks/reference/` | regenerated on the shipped base (R5 on); `base.json` digest `ee7be3200aeb46cd` | none: the stored band records are copies the run writes |

No other band, band edge, `band_from`, type, role or clause changed.

## P6_support: the reviewed band, applied

The band [0.45, 1.50] was set in D0044's review (`2026-12-04-band-review-existing-rows.md`) from Lamborn, Fischer &
Pipp 1994, Table 2 and Fig. 1, p. 502 (cells ages 9-12: d_av of the same learners with high against low support), by
reviewers who saw no simulated value. D0044 held it back for one reason: the fast tier read the model with R5 off and
did not pass it there. It was not moved to make anything pass, and it is not moved now: it is applied as reviewed,
because the decision that held it back (the fast tier's R5-off configuration) is reversed by D0060. On the shipped
base it passes (fast tier .501; full size .503, 16 of 16 spent seeds in band, from the near-miss reading recorded in
D0060). The size clause still describes the registered band and its source; restating it waits for two blind grades.

## C4S_gap and C4S_bottom: confirmed out, bands not moved

On the shipped base both are outside their reviewed bands (D0044, Eedi on-age aggregates) on every spent seed at full
size (C4S_gap .106 below [.26, .44]; C4S_bottom .514 above [.23, .44]; C4S_bottom is C4S_top minus C4S_gap from the
same runs) and in the fast world (0 of 16 seeds each). That is a finding about the model: R5 raises the bottom third's
systematic share, and C4S_top does not move. A band edited to make a model pass is what this review exists to stop, so
neither band changes. Dropping the targets would hide the finding, so they stay listed under `confirmed_out`, read and
printed on every run. C4 stays carried, not credited (`score.NOT_CREDITED`).

## Everything else

No other fast target fails. NWi_wicked is a new near miss at seed 0 (0.07 seed SDs; 16-seed mean inside its band),
and C4S_top stays a near miss confirmed in band at full size; neither band is touched. PH_supportive, a near miss
with R5 off, passes on the shipped base.

Written without reading any held-out value or band: the reference and seed SDs are written by `checks/fast_tier.py`,
which drops held-out statistics (D0047), and this review names none.
