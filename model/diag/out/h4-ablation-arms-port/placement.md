# Placement table: H4's port fingerprint table (Amendment 3b, 19 Nov 2026)

This table follows section 11. It is committed before the launch.

| job | unit | measured time per unit | memory | source of the measurement | device chosen | limit it must fit under |
|---|---|---|---|---|---|---|
| FP base, seeds 0-9 | one patterns.main run at N 1500 under BASE_OV | 285 s on this container with no other load; 755-1148 s now, with the cores shared with other sessions | about 0.3 GB RSS seen in `ps` during a run (an observation, not a measured peak) | diag/out/h4-ablation-arms/records/fp-n1500/ (`seconds`, v1); diag/out/h4-ablation-arms-port/records/fp-n1500/ (`seconds`, port) | DigitalOcean s-8vcpu-16gb, 7 workers per machine | 16 GB per machine (7 x 0.3 GB); the study's $10 sub-budget |
| FP arms, 28 x seeds 0-4 | the same, with the arm's constants | the same | the same | the same | the same | the same |

- **Why rented:** at the measured 755-1148 s with 2 local workers, the 146 remaining runs would take about 20 hours.
  Measured alone, the job takes 285 s, so 150 runs on 4 machines x 7 workers take about 30 minutes, plus the boot.
- **The droplet is not measured yet.** Its first finished job is that measurement; it is read from the machine's log
  before the rest is trusted to the plan's timing. No GPU route exists for patterns.py.
- **Cost:** 4 x s-8vcpu-16gb at $0.14286 an hour, with a --hours 2.5 deadline. Billed in whole hours, that is at most
  4 x 3 x $0.14286 = $1.71.
- **Kept:** the per-seed patterns JSONs (simulator statistics only; no corpus is read). They are copied to
  diag/out/h4-ablation-arms-port/rented/.
- **Rules:**
  - A machine whose self-check differs pushes nothing; its jobs go to another machine or stay local.
  - A job re-run on a second machine counts only if its output is byte-equal to the first.
  - Every machine ends at `reap`, and each destroy is confirmed against the provider's list.
