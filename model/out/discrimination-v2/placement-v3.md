# Placement table: discrimination_v2 Amendment 3 (fix-queue row 221, 20 Nov 2026)

Per section 11, committed before the launch.

| job | unit | measured time per unit | memory | source of the measurement | device chosen | limit it must fit under |
|---|---|---|---|---|---|---|
| base, seeds 0-9 | one patterns.main run at N 1500 under BASE_OV | 285 s alone on this container (same job shape, 19 Nov); 755-1148 s when the cores were shared | about 0.3 GB RSS (observed in `ps`) | diag/out/h4-ablation-arms-port/placement.md; diag/out/h4-ablation-arms/records/fp-n1500/ (`seconds`) | this container, 3 workers, nice 15, OMP threads 1 | the bash cgroup's 13,674 MB (3 x 0.3 GB) |
| 28 arms x seeds 0-4 | the same, with the arm's constants | the same | the same | the same | the same | the same |

- **Why local:** 150 runs at 285-400 s with 3 workers is about 4-6 hours, unattended, at no cost; nothing else in the
  session needs the CPUs for long work meanwhile, and the result is not needed before the freeze (25-26 Nov). The rented
  route of 19 Nov (4 x s-8vcpu-16gb, about 30 minutes, under $2) stays the fallback if the local rate falls below one
  run per 3 minutes overall.
- **The first finished job is the measurement** for this code (rows 250 and 263 changed world.py since 19 Nov); the
  plan's timing is checked against it.
- **Runner:** detached from a frozen copy of this directory at the pinned commit (scratch), resume-safe from its run
  files; a tracked watcher restarted at every 2-hour limit (CLAUDE.md). Only aggregates are committed.
