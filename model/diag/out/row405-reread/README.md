# Row 405 re-read: E10 on the release base with the same-day rule

Script `model/diag/row405_reread.py` (pre-registered in the script's first commit; Amendment 1 in its second, committed before any result was
read: row 405's recall self-check copy was out of date, every job failed at once and wrote nothing). Spent seeds 31;
development evidence, a re-read, nothing changed. Aggregates only: `report.json`. The lab froze HEAD at the first commit; the
amendment touches only the diag script, so the model files are identical.

Bases: (a) the release base, digest 27c8636ceda0d0c5 (R401_SD 3 in); (b) (a) plus R401_SDF 2, SKIP_PAV .53, Q_RUN .74.

## Registered verdict

**ROW 405 REREAD: FLOOR FAIL: NOT READ (FL3/4 INERT).** The inert control on base (a) shifted g by +.032 against the
registered +-.02 (its label, ARM AHEAD, equals the base's). Every other floor check passed: NOTICE_0 x2 bit-identical
(FL1), every switch took (FL2), planted spacing PLUS and MINUS read at the right sign and size on both bases (paired d
shift equals the expected shift to 1e-9; g shift +1.02 and -.92 on (a), +.45 and -.45 on (b), I3 on the planted side),
the inert control on (b) +.013. The readings below were seen and are reported beside the registered verdict; they are
not registered readings.

## Seen readings (not registered)

| | (a) release base | (b) base + pending |
|---|---|---|
| E10 g [I3], seed SE | +4.916 [+4.817, +5.016], .0330 | +4.259 [+4.142, +4.375], .0387 |
| label | ARM AHEAD | ARM AHEAD |
| 30-day recall, drill / mastery | .282 / .673 | .145 / .629 |
| latent R at day 44, drill / mastery | .737 / .973 | .427 / .924 |
| share at the .95 clip, drill / mastery | 0 / .85 | 0 / .69 |
| KA-C08 gap-11/gap-0 ratio (RI 35), band [1.2, 2.5] | 1.360 [1.358, 1.361], d +1.43: INSIDE | 1.602 [1.599, 1.605], d +1.56: INSIDE |
| consistency line | E10 IS CONSISTENT WITH THE SPACING SOURCE | the same |

Source ratio 1.59 (Cepeda et al. 2008, p. 1099). g is large because learner SDs are small (the arms differ by about
.39 and .48 in recall); the registered margin .05 SD is not near.

What moved it: row 405's earlier reading was g -.014 NO MATERIAL DIFFERENCE, both arms at the clip. The drill arm's
same-day credit is now .62 log units a fact (one first-graded-review step after the lesson, D0024: a study neither
takes the rule nor stamps it), against 6.15 before; FSRS-6's rule would add 0 for the rest (S above 2.13). The mastery
arm keeps 2.86 inter-day log units from its later sessions. Exposure is unchanged: drill 1 session, 15 attempts a fact;
mastery 5 sessions, 8.75.

Which pending setting reaches E10: R401_SDF 2 alone reproduces (b) exactly (g +4.259; 0 of 31 digests equal to (a)); SKIP_PAV .53 and Q_RUN .74 alone are
bit-identical to (a) on 31 of 31 seeds (component engine only). R401_SDF 2 lowers both arms (drill more: failures with
the answer shown now lose stability on the same day, drill's S falls) and cuts the gap from +4.92 to +4.26 without
changing its label.

By the registered rule the answer to "may E10 return" is **E10 STAYS OUT** until the floor is re-registered: the
floor failure is an inert-control tolerance of +-.02 on a g scale where the effect is 4.9, and the control's own mechanism
(+.30 logit on every fact of both arms moves the difference through the ceiling) can shift g by that much; a re-registered
tolerance, with the same readings, is the maintainer's call (no amendment is made here after the result was seen).
