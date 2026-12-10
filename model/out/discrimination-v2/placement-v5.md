# Placement, Amendment 5 (all 29 arms, `no_board` included; written before the run)

155 patterns.py runs at N 1500 (base seeds 0-9, 29 arms x seeds 0-4), one job each.

| job | measured time | peak memory | source | device | limit |
|---|---|---|---|---|---|
| one patterns.main run at N 1500 | 390.7 s with 5 at once; 305 s alone | 1287 MB | diag/out/final-calibration/PLACEMENT.md (26 Nov smoke); row 408's record; placement-v4.md | local: 4 cores, 15 GB, 3 workers at nice 15 | 3 x 1.3 GB under 15 GB (the bash cgroup sets no memory limit); 3 local processes at most |

Local estimate: 155 x 390 s / 3 = about 5.6 h, written per run (each run file lands within about 7 minutes of its start),
resumable from the files on disk.

Rented, considered and not used. A pool worker on DigitalOcean (`s-8vcpu-16gb`, 8 vCPU, about 1.8x slower per vCPU)
would take about 155 x 305 s x 1.8 / 8 x 1.5 = about 2.4 h for about $0.3 an hour; a `c-48` about 0.5 h for a few dollars.
Neither is used, for three reasons:
- The research programme's rented machines clone only its private research repository, so no route runs LearnerSim's
  code on them. A new route needs building and a kill test before its first real use.
- The held-out statistics' per-run values (Amendment 5's sealed half) may not leave the machine that ran them. A
  rented run would have to compute the report on the droplet before it is deleted.
- Amendment 4 ran locally for the same reasons.
So the rented route is about 3 h faster at most, against a route not yet built. Cost of the local run: $0.

Restart safety. Each run writes its file when it finishes and a relaunch skips it. The public half of each run is
copied to the research repository's checkpoint and pushed every 10 minutes, so a container replacement keeps every
statistic except the sealed ones. The sealed half is not copied anywhere. After a replacement, only the held-out keys'
decisions would need the runs again.
