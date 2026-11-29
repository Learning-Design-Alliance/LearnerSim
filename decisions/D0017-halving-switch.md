# D0017 A separate switch for the halving of an assisted attempt's gain

Recorded 24 Nov 2026. A switch only: the release base does not change.

**Decision.** `model/world.py` gains `R188_NOHALF`, default 1. Until now one setting, `R188_RED`, did two things at
once: it added the load of the steps a learner already knows on an assisted attempt, and it removed the halving of
that attempt's gain. So the load could not be read with the halving kept. Now:

- 1 (the default): the halving is removed whenever `R188_RED` is on, exactly as D0011's form was built, so the
  release base gives the same results bit for bit;
- 0: the halving is kept even with `R188_RED` on (the load alone);
- 2: the halving is removed with `R188_RED` off as well (the removal alone).

`R188_GAIN` and `R188_MOT` remove the halving as before, whatever this switch says.

**Why.** The disclosure beside D0011 says the removed halving, not the load, is what moves the worked-example
comparisons toward the worked arm, and that the two parts could only be split one after the other. With this switch
each part can be set alone and their interaction read.

**Checks.** The fast tier is unchanged with the switch at its default (identity on all 376 statistics). In the
programme's own repository the switch was checked against the commit before it (the 33 targets, the known-answer
battery and the advice designs, bit for bit), and a planted check confirmed that keeping the halving halves the gain on
every assisted attempt (0.5, on automated components for composites; read with the component memory level off,
since that level also moves a component within the attempt, and on the short attempts' own gain with it on) while
leaving correctness unchanged, and that the load lowers accuracy with the halving either way. Read there on the advice
designs: removing the halving alone moves the two worked-example comparisons toward the worked arm (+.075 and +.178
learner SD), the load alone with the halving kept moves neither by more than two standard errors, and the two
interact.
