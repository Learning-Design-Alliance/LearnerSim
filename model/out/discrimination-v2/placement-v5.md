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

## Second placement: split over rented machines (10 Dec 2026, after the local measurement; before any rented run)

Measured at launch, three local runs at once took about 634 s each, so the local run would take about 9.1 h. CLAUDE.md
says such a job goes to a rented machine when that is several times faster for a few dollars. A machine split
(docstring, "The split by machine") gets around both blockers above. Each machine clones this repository (public) at the
pinned commit, and computes its own part's report, so sealed halves never leave it. The research programme's launcher
(`studies/simulation/whole-model/search/dv5/rent_dv5.py` there) creates the machines through its `rent.launch`, which
applies the budget, the ledger and the `check_restart` gate.

| part | runs | device | estimate | limit |
|---|---|---|---|---|
| local | base 0-9, no_growth_coupling, no_anchor_encoding (20 runs; the local run's first 20 by priority) | this machine, 3 workers | about 70 min from launch (634 s x 20 / 3) | as above |
| rent-0 ... rent-5 | base 0-9 plus 5, 5, 5, 4, 4, 4 of the other 27 arms (30 to 35 runs each) | DigitalOcean `s-8vcpu-16gb` ($0.143 an hour; the account offered no larger CPU size on 10 Dec), 8 workers | 35 runs x about 600 s (305 s alone x 1.8 per rented vCPU, plus contention) / 8 = about 45 min, plus about 5 min boot | 8 x 1.3 GB under 16 GB; billed at most 2 h each: at most 6 x 2 x $0.143 = $1.72, under the $15 cap |

Rented wall time is about 1 h, against about 8 h of local runs still to go: about 8 times faster.

**Restart.** Each machine runs on its own (driver: autonomous). Every 10 minutes it pushes its public run halves, its
log tail and at the end its part file, so results leave it at least every 15 minutes. Its sealed halves stay on it
until its part is written. If it dies before that, its part is relaunched and the public halves already pushed show
how far it got.
