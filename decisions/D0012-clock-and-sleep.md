# D0012 A clock within the day, and the sleep form

Recorded 23 Nov 2026 (adopted 22 Nov 2026), under D0003.

**Decision.** `WD_CLOCK = 1`: each learner has a clock within the calendar day, and item memory reads time in seconds
rather than whole days. `R401_CS = 1` with `R401_T = 13.649`, `R401_SIGMA = 1.0`, `R401_RHO = 0.0`, `R401_TS = 1.896`,
`R401_IOTA = 0.0`, `R401_TAU = 0.0`, `R401_BRANCH = 0` (form C3-ND): the fast item trace decays over waking hours, at
the first bedtime all of it moves to a stabilised share, and that share fades over about 1.9 days.

**Sources.** The forms were fitted to the sleep studies the fit names as Gais (2006, the refit of `R401_T`), Payne,
Bailes and Ellenbogen (2009) and Wilhelm, so none of these is held out; Wilhelm's coding as feedback rests on
Backhaus (2008), pp. 78-80, not checked. Their full references join this record with the source checks they come
from.

**Evidence.** C3-ND had probability .539 [.518, .559] and was best in 100% of seed resamples; rivals disclosed with
their scores (C1 .174, C2-NB .143, C1-NI .135, the rest under .01). The confusion check recovers each leader as itself
with probability .31 to .46, so the four leading forms are one family (a sleep step whose stabilised share fades over
1.4 to 1.9 days). No form reproduces the testing-by-sleep interaction (Bauml et al. 2014; Abel et al. 2019, about
-10.6 points) or Abel's 7-day result. Interference: none adopted.
