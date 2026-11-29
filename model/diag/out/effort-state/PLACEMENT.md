# Placement table (written before the run; the run is expected to exceed an hour)

Source of the measurements: the code smoke test of diag/effort_state_rival.py (EFFSTATE_SMOKE=1: N 300, 24 school days, one
cell), run on this machine (4 cores, 15 GB, no memory cgroup limit: memory.max is unlimited, so the local limit is the
machine's 15 GB and 4 cores). Full-size figures are the smoke figures scaled (world job: x5 learners x 7.5 days; target job:
x5 learners), an estimate, replaced by the measured figures in result.json ("placement") after the run.

| job | count | measured (smoke) | estimated at N 1500 | peak memory (smoke / est.) | device | limit it must fit under |
|---|---|---|---|---|---|---|
| world job (180 days, effort recorded) | 52 | 1.7 s | about 65 s | 69 MB / about 350 MB | local, 3 workers, nice 10 | 15 GB, 4 cores |
| target job (33 C2 rows, one seed) | 21 | 94.5 s | about 8 min | 194 MB / about 1 GB | local, 3 workers, nice 10 | 15 GB, 4 cores |

Total about 55 + 170 = 225 core-minutes, about 75 minutes on 3 workers. Local, no rented machine: peak memory is far under
the limit and the cost of renting exceeds the benefit. Resumable from the per-job records.

## Measured (from the 72 scored records; local, 3 workers, nice 10)

| job | count | median / max time | peak memory |
|---|---|---|---|
| world job | 51 | 43 s / 48 s | 251 MB |
| target job | 21 | 222 s / 234 s | 661 MB |

About 55 minutes of wall time. Both sit far under the local limit (15 GB, 4 cores); the estimate above was high on time.
