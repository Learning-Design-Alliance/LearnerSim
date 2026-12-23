# D0086 Score the second eigenvalue over the first, in classes with ordinary teaching: KPc_ratio restated

Recorded 23 Dec 2026. Built by an agent; the maintainer merges it. It ships with the release after 1.2.0.

**The question.** `KPc_ratio` reads, for each misconception, how far one way of answering dominates a year group: the
model density's first eigenvalue over its second (Bao & Redish 2006), averaged over misconceptions. It has two faults.

1. **It has a pole.** When nearly every learner answers in one way the second eigenvalue nears 0 and the ratio grows
   without limit, so one misconception can set the average. The band's own noise is then unusable.
2. **It pools classes the source did not have.** The band is reconstructed from Steinle & Stacey 2003, Fig. 3, whose classes
   had ordinary teaching. The statistic pools them with classes whose teacher knows the misconception and corrects it.

**What changes.**

- `model/patterns.py`: `kp_end` gains `KPc_second_ord`, the second eigenvalue over the first, among learners whose class
  teacher does not know the misconception, averaged over misconceptions. The first eigenvalue is at least 1/3, so there is no
  pole. It reads the answers `kp_end` already drew, so no other statistic moves. With no such class it is undefined, not 0.
  The KP-c check reads it in place of `KPc_ratio`, which is still computed and reported.
- `model/targets.py`: `RESTATED` gains `KPc_ratio -> KPc_second_ord`, and `INVERTED` says that this restatement is an
  inverse, so the band is the live band through 1/x: 1.3 to 5 becomes .20 to .77. No edge is typed in.
- `model/targets.yaml`, `model/target-ages.json`: an entry for the new key, from `KPc_ratio`'s source record.

**Evidence.** Eight forms were compared on 44 short runs with spent seeds, across a wide spread of settings, by a rule fixed
before any was computed. Only the two inverses were steady enough to score. This one was preferred because it has no pole at
any misconception and reads the classes the source describes. It says little that `KPc_l1` does not, so the two count as one
piece of evidence.

**What moved.** Nothing in the model: the statistic only reads its answers. The old key is still computed.
The base moved in the same pull request (D0085), and its effects are listed there.

**Rivals, not adopted.** *The log of the ratio*: it still has the pole. *One over the old average, on all classes*: also steady,
but it keeps the wrong population. *Move `KPc_l1`, the first eigenvalue, to ordinary classes as well*: the two rows would then
nearly repeat each other.

**Limits.** Which classes a "teacher knows" is the model's own division. The source did not test its teachers.

**Tests.** `checks/test_scored_statistics.py` recomputes the key from singular values on made-up classes, among them classes
where every teacher knows and components left out for that reason. `checks/test_base_six_values.py` checks that it stays in
[0, 1], ignores the order of learners and the naming of models, inverts the old ratio where that exists, and that its band
is the old band inverted.

Band review: `model/reviews/2026-12-23-band-review-d0085-d0086.md`.
