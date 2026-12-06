# Estimand audit: the two readers reconciled (4 Nov 2026)

Reader 1: reviews/2026-11-04-estimand-audit.md (blind, with a disclosed breach: it saw text and a
PREREGISTRATION grep). Reader 2: reviews/2026-11-04-estimand-audit-second-reader.md (fully blind; did not see reader
1). **Reconciliation rule, written before comparing with any simulator result:** where the readers disagree, take
the reading that follows the pre-stated band rule (a single study or cohort uses its 95% CI; a heterogeneous
meta-analysis uses its printed PI; otherwise the CI, labelled mean-matching) with no extra derivation; where both
do, take the wider band. Bands come from printed numbers only.

| Row | Reader 1 | Reader 2 | Reconciled | Harness change |
|---|---|---|---|---|
| Z3_increase | ([sealed], [sealed]) | [[sealed], [sealed]] | **[[sealed], [sealed]]** (agree) | difficulty-adjusted baseline; Feng's hint metrics |
| G4_map | ([sealed], [sealed]) PI | [[sealed], [sealed]] PI | **[[sealed], [sealed]]** (agree) | goal read at reliability ~.85 before the window; dishonesty-vs-harvesting declared (David's question) |
| P3_d10 | none | none | **report-only** (agree) | - |
| KPa_intuitive | none | none | **report-only** (agree) | - |
| LA_r | none | none | **report-only** until the full text is read (agree) | - |
| AT3_quit | ([sealed], [sealed]) MM | [[sealed], [sealed]] MM | **[[sealed], [sealed]]** mean-matching (agree) | mindset through a readout; year-2 window; drop non-practisers |
| P8_pre_gain | ([sealed], [sealed]) normalised, PI | [[sealed], [sealed]] raw, MM | **[[sealed], [sealed]]** mean-matching | none: the harness computes raw gain and the source prints raw gain (reader 1's normalised gain is a preference, not the rule) |
| AT5_d | ([sealed], [sealed]) overall; halves | [[sealed], [sealed]] overall; halves | **[[sealed], [sealed]]** mean-matching, overall | dose +0.33 SD observed, converted by reliability; median-split halves reported, not gated |
| V8E_r_value_pre | (.15, .22) interpolated to 9.5 | [.168, .271] Grade 4 CI | **[.168, .271]** | pre-test reliability stated (.81); age offset 0.64 years declared (interpolation is an extra derivation) |
| V8E_ach_to_value | (.02, .16) hull of both cohorts | [.059, .158] Grade 2-4 | **[.059, .158]** | both value waves through a readout; observed uncontrolled cross-lag; 2-year vs 1-year lag declared (the age-matched cohort) |

Derived intervals are computed from rounded printed cells (reader 2's note).
