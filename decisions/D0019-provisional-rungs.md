# D0019 A rung judged against an unsettled target row is provisional

Recorded 24 Nov 2026. A rule the mechanism registry enforces; it was set in the log these records were first kept
under and is restated here so that the checker can cite it.

**Decision.** In `model/mechanisms.yaml`, an isolation pass (`isolation.rung_evidence`) that was judged against a
target row which is itself provisional, or whose role is diagnostic, grants its rung (isolated or subsystem) only
provisionally. Such an entry:

- is marked `provisional: true`;
- names `reverts_if`, the result that would withdraw the rung;
- records the row's state as it was judged (`target_row: {provisional, role}`), which must equal the row in the
  target registry now. A row whose mapping is completed, or that becomes provisional, makes the record stale until the
  pass is judged again against the row as it stands;
- cites this record (`D0019`) in its evidence.

A `provisional: true` marker on an entry whose row is neither provisional nor diagnostic is refused, so the marker is
cleared when the row settles and the pass is judged again.

**Evidence ids.** A rung's evidence is a path in this repository or a decision id of this log (`D` and four digits),
and a decision id must name a record in `decisions/`. Two forms the move to this repository wrote in place of a
pointer, `an earlier decision` (a decision of the earlier log) and `a literature note` (a note not in this
repository), are accepted as they stand and not checked: what they named is not here.

**Why.** A pass against a target that is not settled cannot show more than the target can. Marking the rung, saying
what would withdraw it and recording the row it rested on keeps a reader from taking the rung at face value, and makes
the record go stale on its own when the row changes.

**Where it is enforced.** `model/mechanisms_registry.py --check` (`check_level_evidence`), and
`model/test_mechanisms_registry.py`, which mutates the live records ten ways (the marker removed or set false, the
row's mapping completed, a marker on a settled row, a recorded row that differs, no `reverts_if`, this record not
cited, a missing ladder step, a rung that differs from `validation_levels`, an unknown row) and needs each to fire,
and the live records to pass unmutated. The test runs in CI. Today one rung rests on this rule: item memory's isolated
C2, judged on `P9_testing`, a diagnostic row.
