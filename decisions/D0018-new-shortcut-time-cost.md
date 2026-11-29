# D0018 A switch where a newly found shortcut costs time, not accuracy

Recorded 24 Nov 2026. A switch, off by default; nothing is adopted.

**Decision.** `model/world.py` gains `R407_NEW`, default 0 (off, the code before). The simulator starts a newly found
shortcut (the chunked route) at proficiency `PROF0` .6, so its arrival can lower accuracy below the worked method's.
With the switch at 1:

- the chunked route's level is the higher of its own (mean of the components' levels times proficiency) and the
  worked route's (half the lowest plus half the mean), so a new shortcut is never less accurate than the old method;
- its response time starts at the worked route's time for the same attempt and falls to the chunked time `RT_CHUNK`
  as proficiency rises from `PROF0` to 1.

Not covered: the rich-task contraction (`CHUNK_1104` change 2, off in the release base) keeps its own level.

**Sources.** Siegler, R. S., & Stern, E. (1998). Conscious and unconscious strategy discoveries: A microgenetic
analysis. *Journal of Experimental Psychology: General, 127*(4), 377-397. doi:10.1037/0096-3445.127.4.377. Table 4
(p. 383): the new shortcut was correct on 100% of trials, the old computation on 73-74%. Delaney, P. F., Reder, L. M.,
Staszewski, J. J., & Ritter, F. E. (1998). The strategy-specific nature of improvement: The power law applies by
strategy within task. *Psychological Science, 9*(1), 1-7. doi:10.1111/1467-9280.00001. Page 6 and Fig. 3: the first
uses of a newly taught strategy lie above the old strategy's time line; the cost is in time. Neither prints a size for
the time cost, so starting it at the old method's time and letting it fall with proficiency is a judgement. One study
each; Siegler & Stern pool every trial, not first uses alone.

**Checks.** The fast tier is unchanged with the switch off (identity on all 376 statistics). In the programme's own
repository the switch was checked against the commit before it (bit for bit when off), and a planted check confirmed
that, when on, no chunked attempt sits below the worked level, no random draw is added, and the time starts at the
worked route's and never rises with proficiency. Whether the switch should become the default is a separate rival test.
