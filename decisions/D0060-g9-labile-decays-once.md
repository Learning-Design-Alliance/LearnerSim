# D0060 G9's labile part decays once (G9_GFIX, a defect fix, off)

Recorded 4 Dec 2026. Found and tested by an agent for the maintainer. One switch, off by default: off, every output is
byte-identical. `checks/test_g9_gfix.py` checks the switch against its closed form, and the fast tier's IDENTITY
passes.

**The defect.** Under G9, theta holds the labile part G x ret. The level's own loss lowers ret between sessions, and
`_g9_set_ret` takes theta down with it. `decay_to` then applies the component decay to the whole of theta above the
floor, labile part included, but leaves G alone. So the labile part is lost twice. Meanwhile G x ret, the record
of what is labile, drifts above what theta still holds. `diag/g9_memory.py`'s docstring called this "a small double
count on the labile part, documented, not corrected".

It is not small. On the release base (N 300, seed 0, day 180), the mean G x ret was .586 against a mean theta gain of
.26, so the level was treating more than twice the gain theta held as labile. Every later retrieval or decay moves
theta by G x the change in ret, so the excess G inflates both the testing effect's rise and the summer's fall.

**What changes.** `G9_GFIX` 1: where `decay_to` applies the component decay to theta, it multiplies G by the same factor.
This keeps the stored labile gain in step with the part of theta it describes. Elsewhere G is untouched. No draws.
Only the one-store decay path is covered. G9 refuses the memory rivals (`_g9_init`), so `_mem_decay` cannot meet it.

**Evidence (release base, R5 on; spent seeds 0-3, N 1500; the memory-form
study's round 2).**
- With G9_GFIX 1 and nothing else changed, every target reading and no-worse guard held.
- P13_summer_loss: .302 to .262 [.231, .293] (R5 off: .203 to .185).
- The testing effect's design contrast keeps its sign.
- B2 paired change: +.013.
- No target newly out of band in the fast tier's configuration.
- Retention by return gap: no bin's paired change has an interval wholly below -.02.
- Implausibility (cut 3) stays below 1.6 on every guard read.

An alternative fix, applying the component decay to the durable part only (theta - G x ret), was rejected: it takes
P13 to .015 on the release base.

**Why off.** A defect fix changes the release base's outputs, and the fitted constants were fitted with the double count
in place. These would need a refit if it is turned on:
- row 102's storage rates `G9_R102_AR` and `G9_R102_AS` (D0006, fitted to B1, B2 and P13);
- `G9_T1` (D0006, D0026);
- `KC_HALF` (SP_G2's effective half-life).

It is also the base on which the memory-form study's candidate (a multiplicative-stability form) is being confirmed.
Turning it on is a release decision.
