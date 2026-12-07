# P8_pre_post v8h miss: superseded, and the fresh-eyes level 1-4 audit (5 Nov 2026)

Item `p8-pre-post-miss` (TRIAGED, form). Full audit: `traces/audit_P8_pre_post_v8h.md` (PROCESS 28; the auditor had no
part in the P8 work but had read P8's model values, so nothing here is blind).

**Asked.** Does the v8h miss (observed r(pre, post) .830 against [.85, .89]; base .905) still need triage above level 4,
or did flight 1's pre-flight pass on `P8_pre_post_dis` ([sealed] in [[sealed], [sealed]]) supersede it?

**Answer: superseded.**
- The estimand is different. The v8h key is an *observed* r on an instrument whose reliability is .83-.89, read against
  the source's observed r on an instrument whose reliability is .95-.98 (MAP, Table 7.7). That is a level 2 mismatch,
  first found in. The counted key divides out the harness's one-sitting reliability, and the source's band is
  converted the same way.
- The band source is the same: MAP 2024-25 Table 7.10, converted blind (`reviews/2026-11-05-blind-band-P8.yaml`). I
  recomputed it and it reproduces.
- In scoring the observed key is not live: flight 1 prints it as a counterfactual. In the record it is still live (see
  below).
- Levels 1-4 are clean for `P8_pre_post_dis`. Occasion state is shared within a sitting and independent across
  sittings, so the divisor is the same kind of reliability as MAP's. The identity observed = dis x sqrt(rel_pre x rel_post)
  holds on the pooled means (.786). The scorer follows the registration.

**Caveats to print with the verdict.**
1. On the model's own ages (grades 3-5) the band is [.890, .922]. Flight 1 reads 4/5 seeds in it (.894, .910, .910,
   .894, .888), mean 0.9 between-seed SD inside the lower edge. That is still a pass under the counted rule, but it is an
   edge fit, and it fails the GO-margin rule.
2. The value is rival-dependent (memory rival r1 .845), as says.
3. OCC_SD and the band share the MAP source, as says.

**Record fixes proposed (not applied).**
- `targets.yaml`: `P8_pre_post` becomes diagnostic. Add a `P8_pre_post_dis` record, which has none today (score_flight1.py
  builds it at run time by copying P8_pre_post, grade included).
- `patterns.py` l.2140: the P8 pass check still reads the observed key.
- `flight.yaml`: about ten open actions to "make P8_pre_post pass" or move its v8h miss on.
- Before any further P8 value is read, choose flight 2's band: grades 3-5, or six grades with the age-matched reading
  beside it.

**Proposed decision (for the main session).** Record `p8-pre-post-miss` as resolved. The level 2 fix was and the
sourced form term was, both adopted at the counted batch in. Apply the three record fixes. Settle the
age-matched band question for flight 2 under 19b, by an agent blind to P8 values.

Bears on: p8-pre-post-miss.
