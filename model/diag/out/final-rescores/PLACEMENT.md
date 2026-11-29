# Placement table (written before the run; the run is expected to exceed an hour)

Registration: `diag/final_rescores.py`. Device: this machine (4 cores, 15 GB, no memory cgroup limit:
`memory.limit_in_bytes` is 9223372036854771712, so the host's 15 GB binds). Another study shares the cores: the run
starts at 2 workers and moves to 4 when it ends (the driver re-reads `<scratch>/workers` before each batch). Nice 10.
Times below marked "smoke" were measured on 25 Nov on this machine with the other study's 4 processes running (so they
are high); the rest are the originals' recorded measurements.

| job | count | time per job | peak memory | source | device | limit |
|---|---|---|---|---|---|---|
| PAT (patterns.main, N 1500) | 7 x 16 + 1; stage 3 up to 3 x 15 | 304.9 s | 1281 MB | row408_joint_rescore.py docstring | local | 15 GB, 4 cores |
| W26E (180 days) | 7 x 10 + 1 | 36.7 s | 703 MB | row408_constant_rivals.py docstring | local | same |
| W26B (180 days) | 7 x 10 + 1 | 33.7 s | 241 MB | same | local | same |
| KA (full battery, N 400) | 37 x 10 + 4 | 24.4 s | 148 MB | same | local | same |
| SA1 (N 1000) | 7 x 10 + 1 | 27.7 s | 342 MB | same | local | same |
| SA1C (N 1000, override form) | 23 x 10 + 2 | 37.2-42.4 s | 356 MB | smoke | local | same |
| R30 (design a, N 400) | 22 x 6 + 3 | 21.2 s | 168 MB | row408_constant_rivals.py docstring | local | same |
| TGT (33 C2 rows, N 1500) | 29 x 4 + 3 | 169-236 s | 675 MB | row 408 docstring; smoke 236 s | local | same |
| SRC (B6SRC, N 400) | 15 x 10 + 1 | 23.7-24.1 s | 162 MB | smoke | local | same |
| P4 (N 1500, day 270) | 15 x 20 + 1 | 82-119 s | 393 MB | smoke | local | same |
| SLP (sleep designs, N 1500) | 6 x 10 + 1 | 45-63 s | 416 MB | smoke | local | same |
| E3 world cache | 9 + the cut-off | 367 s | 913 MB (99 MB on disk each) | smoke | local | same; disk 16 GB free |
| E3 scoring job | 34 | ACTR 619 s (others 180-512 s, original records) | 2266 MB (ACTR) | smoke; out/e3-forgetting/jobs | local, at most 4 at once (9.1 GB) | same |

PROJECTION: group A about 44,000 core-s, stage 3 at most about 14,000, group B about 55,000, group C about 9,000,
group D about 12,400, E3 about 15,000 (caches 3,300, scoring 12,100): about 150,000 core-s, 42 core-hours, about 11-12 h
of wall time (2 workers for the first hour or two, then 4). Peak memory 4 x 1.3 GB (PAT) or 4 x 2.3 GB (E3, run after
the lab jobs) against 15 GB. LOCAL: it fits within 24 hours beside the other study, so no rented machine is used (and
rent.py's machines clone only the private research repository, so a route to this repository would have to be built,
which the lessons warn against). A CPU-bound numpy job gains nothing from a GPU.

Seen before this placement: the smoke's seconds and memory only (B0, CLK, OLD267, KS64 at seed 0 or 1 in throwaway labs;
an E3 cache and one ACTR scoring job in a scratch folder); no readout value was printed or read.

Launch: `FINAL_SCRATCH=<scratch> python3 diag/final_rescores.py go all`, detached (setsid), with a tracked watcher
(`while pgrep -f "final_rescores.py go all"; do sleep 120; done`, timeout 7200000, restarted at its limit until the
driver writes `<scratch>/ALL.done`). Resumable: the per-job records and E3's job files are the checkpoint; a restarted
driver skips what is done.

## Amendment 3 (26 Nov 2026)

E3's MCM scoring jobs peak at about 4.5 GB (the kernel's out-of-memory records: 3.5-4.5 GB resident), not ACTR's 2.3 GB;
four at once passed the 15 GB host limit and three MCM jobs were killed. They are re-run two at a time (about 9 GB).
