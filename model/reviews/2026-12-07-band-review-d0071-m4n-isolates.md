# Band review: M4_isolates restated as M4N_isolates (D0071)

Written 7 Dec 2026 for the pull request that records D0071. **No band edge changed.** M4N_isolates is scored on
M4_isolates's band, [.02, .10], unchanged, from the same source record; the band is carried by `targets.RESTATED`
(`current()` copies a restated statistic's band to its new name), not written anew.

| file | change | band effect |
|---|---|---|
| `model/targets.py` | `RESTATED["M4_isolates"] = "M4N_isolates"` | M4N_isolates enters `current()` and `bands()` on [.02, .10]; M4_isolates leaves `bands()` (still in `current()` under its old name, as every restated key) |
| `model/patterns.py` | the M4 verdict reads M4N_isolates | the M4 pattern is judged on the restated key; its other three statistics unchanged |
| `model/targets-2.yaml` | M4N_isolates entry; M4_isolates's role basis reads retired | role diagnostic for both (no role moves); band [.02, .10], `band_from` targets.current |
| `model/target-ages.json` | M4N_isolates gets M4_isolates's age record | age status OFF, as before |
| `checks/fast-targets.yaml` | M4_isolates leaves the gated list; M4N_isolates confirmed out | one gated fast target fewer; one printed, not gated |
| `checks/fast-targets-sd.json` | remeasured (16 spent seeds, the fast world) | M4N_isolates added, M4_isolates removed; every other entry identical |
| `model/mechanisms.yaml` | peer-help-networks lists M4N_isolates | none |

**Why the band carries over.** The source, van Rijsewijk et al. (2018, PLOS ONE; Table 1, Results), reports the share
of isolates per classroom in a nomination network ("Who helps you with problems?"): 54 classrooms, M .06, SD .09,
range 0 to .50, 22 classrooms with none. An isolate there names no helper and is named by nobody. M4N_isolates computes
that quantity: the per-class share of learners with no nomination in or out under the registered count rule (D0042),
averaged over classes. M4_isolates counted a learner as tied after a single help event, which no survey would record
as a nomination. The two blind grades of the clauses (6 Nov 2026) and the blind estimand audit (1 Dec 2026) are of
the source, not the harness, so they carry over with it. The band admits neither 0 nor the model's reading.

**What the reading shows.** At full size on the release base (main of 7 Dec 2026, spent seeds 20-31, 1,500 learners) M4N_isolates
reads .197, 0 of 12 seeds in band; M4_isolates read .037, 12 of 12 in band. The fast tier lists M4N_isolates as
confirmed out (D0061's rule): a band is not moved to make the model pass, and the misfit (the help network's density)
is for the model to fix.

**Exposure.** The author of this review had read M4N_isolates's and M4_isolates's simulated values (above) before
writing it. No band was set or moved by the author: the band is the registered one, carried unchanged. No held-out
statistic's value or band was read.
