# D0025 The same-day rule joins the release base (R401_SD 3)

Recorded 24 Nov 2026. Decided by the maintainer (David), who decided on 21 Nov 2026 that the refit adds the same-day
rule in FSRS-6's form; setting 3 (D0024) is that rule in its corrected form. A change to the release base (D0002):
`R401_SD` 3 is added to `REL` in `model/release_base.py`. World.py's defaults do not change here.

**Decision.** The release base reads `R401_SD` 3: a success on an item whose last graded review (an attempt, success
or failure) fell on the same learning day sets S' = S max(1, 1.0507 S^-.0658), FSRS-6's rule for a Good same-day
review, in both item-memory updates; a study neither takes the rule nor writes the stamp it reads (D0021, D0024). The
FSRS-6 parameters are unchanged (`R401_SD_W17` .5425, `R401_SD_W18` .0912, `R401_SD_W19` .0658).

**Evidence** (D0024; `model/diag/row401sd3_testing.py`, `model/diag/out/row401sd3/report.md`). On the release base at
N 1500, spent seeds 0-3, setting 3 against the switch off:

- The model's testing-effect plumbing check `P9_testing` stays in its band [.2, .9] on every seed: +.356 (SD .074;
  per seed +.374, +.453, +.303, +.292), "PLUMBING OK" on all four, against +.795 (SD .033) off.
- KA-C08 (Cepeda et al. 2008's spacing design on the fact engine, recall at gap 11 over gap 0 at a 35-day test; band
  [1.2, 2.5], source 1.59) moves into its band: 1.541, against 1.057 off (below the band).
- The known-answer battery: no verdict changes (B1 g .554 -> .537).
- Every fast target's 4-seed mean is inside its band under setting [sealed] `AT5_d`, a near miss in the fast world, reads
  .016 at full size (per seed .031, -.082, .093, .020), inside [-.02, .15].

**The fast tier on the new base** (`python3 checks/fast_tier.py`; reference and seed SDs regenerated with
`--update-reference` and `--measure-sd` in this commit; `checks/EQUIVALENCE.md` section 10). The base digest moves
from 86d19a688bb91113 to 7d366b40e642d4f8. RULE, BASE, IDENTITY (376 of 376 exact) and PLANTS pass; TARGETS 42 of 43
in band with one near miss, `AT5_d` [sealed] against [[sealed], [sealed]] ([sealed] seed SDs), which the full-size reading above puts in
band (.016), as D0023 requires before a base is adopted. Over the 16 SD seeds only `P9_testing`'s mean moves by more
than 3 standard errors (.753 -> .367). The RULE self-test assumed the reference is in band on every target; on this
base it is a near miss on `AT5_d`, so that one case now checks that value moved to its band edge passes (section 10).
E3's smoke check runs on the release base too; its reference was regenerated in this commit (section 10).

**Disclosed.**

- The testing effect falls from +.795 to +.356. It stays inside its band, but it is less than half its size off.
- What remains of it rests on the engine's growth for the day's first graded review, which no source sets: FSRS says
  nothing about a tested-against-restudied contrast, so it cannot supply the testing effect's size.
- FSRS's same-day failure rule (x .355 S^-.0658) is not built, as in D0021: a same-day failure keeps the engine's rule.
- The pre-registered cause verdict of D0024's diagnosis read "CAUSE NOT ESTABLISHED", because the registration
  expected no rule cell with a factor above 1 on P9 and 280 cells of the last round (about 2% of its rule cells, facts
  halved twice to S 1.69) get one, at most about x1.05. The mechanism itself is clear: a study wrote the review stamp
  that setting 1's same-day test reads, so the tested facts' first retrieval was read as a same-day review; setting 3
  reads the stamp of the last graded review instead (setting 3 minus setting 1 on the instrumented P9's d +.604, SE
  .018).
- The parameters come from adult flashcard users and were fitted with FSRS-6's own forgetting curve; there is no
  school-age source (sourced, partial match, off-population; D0021).

**Replaces** nothing: D0021 and D0024 stay as the records of the switch; this record adopts setting 3 into the base.
