# D0005 Component memory: storage and retrieval strength

Recorded 23 Nov 2026 (adopted 19 Nov 2026). Decided by the maintainer (David).

**Decision.** `G9 = 1`, `G9_F1_SESS = 4`, `G9_F1_RTRACE = True` in the release base. Each learner and component carries
a labile trace: a stored gain and its retrievability, and the component's skill reads their product (form F1 in
`world.py`: storage strength against retrieval strength, Bjork & Bjork 1992). At most four events per learner,
component and day add storage (`G9_F1_SESS`), and an event's retrieval term is read on the trace (`G9_F1_RTRACE`).

**Sources.** Bjork, R. A., & Bjork, E. L. (1992). A new theory of disuse and an old theory of stimulus fluctuation.
In *From learning processes to cognitive processes* (Vol. 2, pp. 35-67). The rule constants (`G9_T1`, `G9_AS`,
`G9_AR` as committed) follow Roediger, H. L., & Karpicke, J. D. (2006), Test-enhanced learning, *Psychological
Science*, 17(3), 249-255, Experiment 2. The session cap and trace reading are the variant chosen when the form's time
scale was checked against that experiment's five-minute periods.

**Why.** Without a memory level below the component, a component's skill cannot fall between sessions and rise again
on retrieval, so the summer loss and the testing and restudy patterns cannot both be reproduced.
