# flags: placement table (section 11)

Written before the reads (about 2 hours at two workers), after the floor measured each job. Measurements: this study's
floor, 19 Nov 2026, two jobs at a time on this container (`diag/out/model-flags/records/branch/<readout>/*/base/seed*.json`,
field `seconds`); peak memory sampled every 5 s over every floor job (`ps` RSS).

| job (readout) | jobs | measured time per job (local, 2 at once) | peak memory per job | source | device | limit |
|---|---|---|---|---|---|---|
| main-c2-n1500 (patterns.main, C2, N 1500) | 18 | 536-545 s | about 1.05 GB (largest of any floor job) | floor records, seeds 0-1 | local, 2 workers | cgroup 13,674 MB (2 x 1.05 GB fits) |
| ilr-stub-c2-n1500 | 17 | not measured here; row 230's 37 s single-worker (diag/README 'Row 230'), expected about 100 s | under main's (a prefix of it) | row 230 records | local | as above |
| ilr-full-c2-n1500 | 1 | as main-c2 (about 540 s) | as main-c2 | floor | local | as above |
| b5tr-n400 | 18 | row 230: 15-16 s single (b5r-n400 records); ka-n400 here 42 s | under 1 GB | row 230 records, floor | local | as above |
| evals-e1-e13-h1 | 8 | 152-164 s | under 1 GB | floor records | local | as above |

Total about 14,000 job-seconds, about 2 hours at two workers. Chosen device: local. Renting would cut the wall time,
but the brief caps local work at two processes and not the hours, the jobs are short and checkpointed per record
(`Lab.run` keeps every finished record; a restart re-runs only the unfinished), and there is no GPU path. The run is
launched detached with a tracked watcher (CLAUDE.md, the long-job rule).
