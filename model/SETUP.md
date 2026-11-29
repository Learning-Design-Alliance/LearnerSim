# Setting up a machine or a new session for the whole-learner model

Written 2 November 2026, after a work queue to a new account found scipy missing and the container's numpy and scipy
newer than the reference. Read with `OVERVIEW.md` (the front door: what the work is and where each fact lives) and
`PROCESS.md` §9 (how runs are made). §6 holds the standing rules the 2 Nov work queue carried (`a working note not in this repository`).

## 1. Python and packages
- Python 3.12 or later (the cloud containers have 3.13). Standard library otherwise.
- **Pinned packages:** `requirements.txt` (numpy 2.4.6, scipy 1.17.1), the versions `rent.py` installs on rented
  machines and the versions that produced `out/reference-n500-seed0.json`.
  - `python3 -m pip install -r requirements.txt` (or a venv: `python3 -m venv .venv && .venv/bin/pip install -r
    requirements.txt`).
  - Other versions run, but not bit-exactly: on 2 November numpy 2.5.3 / scipy 1.18.1 reproduced every pattern
    verdict and differed from 2.4.6 runs only in the last bits (≈ 1e-16) of regression statistics.
  - **Installed automatically** at session start by the repository's SessionStart hook
    (the session's pin-packages.sh settings (not in this repository), David 2 November). It skips, and says so, when a model run is in progress or a
    job log under `out/consolidate/` was written in the last 3 hours (a resumed container mid-batch); install by hand
    between batches then.
  - **Never change versions while a batch runs**: every run of one study, wave or registration uses the same versions
    (a batch's runs must be comparable bit for bit). Change between batches, and say so in the commit.
- Every run sets `OMP_NUM_THREADS=1` (PROCESS §9 "Determinism").

## 2. Checks on a new machine (in this order)
1. `python3 checks.py` (126 tests; needs scipy: `srl.py` imports it).
2. `python3 score.py --selftest` (scorer rules and their mutants).
3. Reference reproduction, with the pinned versions:
   `OVERRIDE=N_LEARNERS=500 TAG=selfcheck OMP_NUM_THREADS=1 python3 patterns.py --seed 0`, then compare
   `out/patterns-v7k-ee-selfcheck-seed0.json` with `out/reference-n500-seed0.json`: every statistic of the reference must
   be identical (NaN equals NaN). This is the check `rent.py`'s boot script runs. **When the model's defaults change,
   regenerate the reference with the pinned versions in the same commit** (the reference was found stale on
   2 November: it predated PSTATE and W1b, so every rented machine would have failed its self-check; the old file is
   kept as `out/reference-n500-seed0-stale-pre-pstate.json`).

## 3. Secrets (environment, never in the repo or in chat)
Set in the cloud environment's secrets (claude.ai environment settings), read by `rent.py` and `shard.py`:
- `DIGITALOCEAN_TOKEN`: droplet create, read, delete.
- `RUNNER_GH_TOKEN`: a fine-grained token for this repository only, Contents read/write. It travels to each rented
  machine in its boot script.

## 4. Rented machines (`rent.py`, `shard.py`)
- **Read first:** the programme's RENTED-COMPUTE-LESSONS.md (not in this repository), the lessons of the benchmark's plan 2 run (device and provider choice by measurement, multi-job machines, re-attach after a restart, network and data-host failures, sizing, disk and memory, money). Its checklist applies before any new rented or GPU work.
- **Standing approval (David, 2 Nov 2026):** start rented machines for any batch of about 40 or more runs
  (history-matching rounds, ablation sets, registered batches) without asking each time. Trial: identical results,
  each rented vCPU ≈ 1.8× slower, so smaller batches run locally. Every launch: a dry run first; a `reap` reminder
  scheduled at launch; at the end, `reap`, then confirm that `status` lists no droplets and report the cost.
  Launches run from a fresh session (the tokens reach only new sessions), whose permission prompt may still ask once.
- `python3 rent.py up <job list> <machines> <study> [--size c-48] [--hours 3] [--dry-run]`: the job list is one
  `patterns.py` command per line with `TAG=` and `--seed` (the `out/consolidate/*-jobs.txt` files), not a `a working note not in this repository*.sh`
  script. Each machine installs
  the pins, clones only this directory, runs the self-check (§2.3) and pushes its result to `claude/<study>-rent-<k>`,
  then runs its share of the job list with `shard.py`, pushing outputs as it goes.
- `python3 rent.py status`; `python3 rent.py reap` deletes machines whose branch says complete or whose deadline has
  passed. Schedule a check-in that runs `reap`: machines are not deleted by themselves.
- Run `--dry-run` first and read the boot script. A machine whose self-check differs from the reference pushes
  `Selfcheck ...: DIFFERS, complete (no jobs run)` and stops, so `reap` deletes it. The clone line runs with tracing
  off, so the token is not written to the machine's log. (Dry run 2 Nov, fresh session: token masked, `status` accepted
  the DigitalOcean token, no droplets; these two fixes came from it.)
- **Self-check failure, 5 Nov (overlay 1):** an `s-8vcpu-16gb` droplet in nyc3 (no `c-` size was offered there that day)
  pushed `DIFFERS` on 48 of 343 reference statistics, while the current code on this container (pins 2.4.6 / 1.17.1, two
  runs, identical to each other) reproduced `out/reference-n500-seed0.json` on all 343, as the 2 Nov droplet (`wm-rr-0`)
  did. The reference is not stale; the machine is the suspect (CPU or BLAS code path on a shared-CPU size). Before the
  next launch, check which size `wm-rr-0` used and pin it (rent.py hard-codes nyc3), or have the boot script record the
  CPU model and the size of each difference.
- **CPU and overlap (5 Nov 2026).** Two droplets failed a bit-exact self-check (a shared nyc3 machine, 48 of 343
  stats; a "Premium Intel" machine refused for lacking AVX-512). Forcing this machine onto AVX2 maths reproduced the
  failure on the same hardware: 38 stats differ, every one in the last bits of rounding (largest relative difference
  6e-14, median 6e-16), and the run does not diverge. So the self-check now accepts agreement to a relative 1e-9
  (absolute 1e-12 near zero), records the CPU and the largest difference, and any droplet size works (default
  `s-8vcpu-16gb` in `sfo3`). The self-check no longer runs first: the jobs start at once on all but one core and the
  self-check runs on the last (PROCESS 38); `shard.py` pushes nothing until `out/.selfcheck-ok` exists, and on a
  mismatch the jobs are killed and none of their outputs is pushed. A registration whose integrity check says
  "reproduces exactly" (overlay1's I2) must state this tolerance before it is run.
- Merging: fetch each `claude/<study>-rent-<k>` branch by name (a plain fetch of main does not show it; PROCESS §9).

- **Other job lists on a droplet (5 Nov 2026, `a separate study`).** For work that is
  not a `patterns.py` job list (training KT networks on assist17), a study can carry its own launcher that reuses
  `rent.api`, `TAG` and `REGIONS`, so `status` and `reap` still see the machine. Lessons from its first launch:
  (1) the account offered only sizes up to 8 vCPU that day (`s-16vcpu-*` "unavailable" in every region; list them with
  `api("GET", "/sizes?per_page=200")`); (2) the repository ignores `*.log`, so a machine that pushes logs must name
  them `.txt` or `git add -f` them, or a failure is invisible; (3) a sparse checkout must include every folder the code
  puts on `sys.path` (`estimator.py` needs a separate study's engine replay, graph-state, state-timescales, grey-box, filter-recheck,
  xes3g5m-build); (4) use a fresh result branch per launch: the proxy here refuses `git push --delete`, and a relaunch
  onto an existing branch is a non-fast-forward push. A corpus is fetched by the machine itself
  (`data/data_sources.py --fetch`, with `LDA_SCRATCH_DIR` set and `shared/` in the checkout) onto its own disk, and
  only aggregates are pushed. (6 Nov, e3-gap-term) E3's calibration also imports `guessing-gaming` (calibrate.py ->
  irt_guess): a launch without it lost every E3 job; test the sparse set in a `git worktree` before launching, and push
  each job's log tail in the progress commits so a stall is visible. GNU `nproc` honours OMP_NUM_THREADS, so with
  OMP_NUM_THREADS=1 exported `xargs -P $(nproc)` runs ONE job at a time: use `nproc --all` (e3-gap-term lost most of
  its parallelism to this, 6 Nov). CPU torch installs in about a minute (`pip install torch --index-url
  https://download.pytorch.org/whl/cpu`); Gervet's DKT on assist17 takes about 200 s an epoch on one rented vCPU.

### The pool: long-lived workers over one queue (6 Nov 2026, `rent.py pool`, `pool.py`)

DigitalOcean bills a droplet by the started hour, so a machine created for a 15-minute job pays an hour, plus boot
and clone, every time. David (6 Nov): "queue up tasks that use as many of those cores for as much of the hour as
possible ... reusing it for multiple tasks rather than building and destroying machines every 15 min". **Rented work
goes to the pool** (PROCESS 43 rule 3); `rent.py up` stays for a single large job list split across machines.

- `python3 rent.py submit <study> <job list | script.sh> [--outputs a,b] [--cores 1] [--sealed <gate-id>]
  [--branch a working branch...] [--est-minutes M] [--sparse d1,d2] [--pip p1,p2] [--dry-run]`: one job per line (or
  one for a `.sh` script that lives in the study). `<study>` is the path from the repository root (or a study's
  folder name). A `patterns.py ... TAG=t --seed N` line knows its output; any other line needs `--outputs` (paths or
  globs relative to the study), or write the line as a JSON object with its own `command`, `outputs`, `cores`,
  `est_minutes`, `sealed`, `sparse`, `pip`. Jobs run at this checkout's HEAD, which must be pushed first. `--cores`:
  1 = single-core (several run side by side), N = needs N cores, 0 = the whole machine. `--sparse` lists every folder
  the job imports from (see the lessons above); `--pip` adds packages under the pins as constraints. Give
  `--est-minutes` whenever you can: `pool up` uses it to say whether the queue justifies a machine.
- `python3 rent.py pool up <n> [--size s-8vcpu-16gb] [--hours 3] [--dry-run]`: start n workers. Each boots once
  (pins, a sparse clone of this directory at HEAD, the overlapped self-check on one core with the CPU recorded), then
  loops: claim the oldest job that fits its free cores, run it in its own clone at the job's commit
  (`OMP_NUM_THREADS=1`, `POOL_CORES` = its cores), push its outputs and log as an outputs-only commit on the job's
  branch, record it done or failed, take the next. RENT_BUDGET_USD covers the pool's projected spend (n x --hours
  rounded up x price), every create and destroy goes to the ledger under study `pool`, and `--hours` is the hard
  ceiling (`shutdown -h`; a worker stops claiming 5 minutes before it, and skips a job whose `est_minutes` would
  overrun it).
- **Billing-aware exit.** A worker with nothing running and nothing it can take waits until 5 minutes before its
  current billed hour ends (counted from the launch time, taken before the create, so never short of DigitalOcean's
  count), then records `exited` and powers off; a job queued meanwhile is taken. It never starts a new hour idle.
  A powered-off droplet still bills until deleted, so **run `python3 rent.py reap --watch` as a tracked background
  task beside every pool** (it reaps each minute and stops when no pool worker is listed), and schedule a `reap`
  check-in as a backup. `reap` deletes a worker that has exited, is powered off or is past its deadline, and moves
  every job it still held back to the queue.
- **RunPod pods (10 Nov 2026, the benchmark's rented route).** `bench_rent.py` writes their ledger lines with
  `provider: runpod`. `reap` and `spend` judge those lines only against RunPod's own pod list (`rent.runpod_pods`, the
  RunPod key read by code from the environment): a pod RunPod no longer lists is closed, a listed pod past its
  deadline is terminated and closed, and when RunPod cannot be listed nothing is closed and the open lines are
  reported. (Before the cross-family code check, reap closed every open pod line as absent from DigitalOcean's list.)
- **Stale heartbeats (10 Nov 2026, ported from its own branch).** A worker started by
  `pool up --beat-every 300` beats: the worker rewrites its `workers/<w>.json` record every 300 s
  (`pool.py work --beat-every 300`), and the record carries `beat_every`. Off unless asked (cross-family code check,
  10 Nov 2026: the first port turned it on for every new launch): a plain `pool up` writes no `beat_every`, and
  stale-beat reaping never applies to it. `reap` also deletes a worker whose record says it beats and has not been updated for
  `STALE_BEATS` (3) beats, so a hung worker (not exited, not off) is caught after about 15 minutes instead of at its
  deadline, and its jobs go back to the queue. A record without `beat_every` (an older worker) is judged by the rules
  above only. The branch's `heartbeat.py` and its fixed output names were not ported.
- `python3 rent.py pool status`: workers (droplet state, worker state, cores, which billed hour and minutes left in
  it, running jobs), queue length and estimated core-hours, running / done / failed counts, failed ids with exit codes,
  and the pool's cost so far and to the open workers' deadlines.
- **The queue** is the orphan branch `pool-queue` (no code): `queue/<id>.json` waiting, `claimed/<worker>/` running,
  `done/`, `failed/` (never retried by itself; resubmit), `workers/<worker>.json`, `selfcheck/<worker>.json`. A claim
  is a commit moving the job file from `queue/` to `claimed/<worker>/`; a rejected push means another worker moved
  the branch first, so it re-pulls and picks again (two workers never hold one job; `test_rent.py` races two). A
  session's checkout of the branch is a worktree kept outside the repository (`POOL_QUEUE_DIR`, default
  `~/.cache/lda-pool-queue`), with its own index, so queue writes never take the session's index lock. A job file or
  record that matches the pre-commit hook's credential patterns is refused (the queue branch has no hook of its own).
- **Sealed jobs (PROCESS 38).** `--sealed <gate-id>` requires every output under `out/sealed/<gate-id>/`; the log is
  written there too, and no record, status line or worker log carries any of its output. The scorer's gate still
  decides when it is opened.
- **Self-check gate.** Jobs start at once beside the boot self-check; nothing is pushed until `out/.selfcheck-ok`
  exists (SHARD_GATE). On `out/.selfcheck-bad` (SHARD_BAD) the running jobs are killed, every job the worker holds goes
  back to the queue unread, and the worker exits.
- Security as for `up`: the DigitalOcean key is proxy-injected and never reaches a droplet; the GitHub token travels in
  the boot script and is used with tracing off; jobs run without `POOL_CLONE_URL` in their environment, and any error
  text a worker records is scrubbed of token-shaped strings.

### Sub-budgets and volumes (10 Nov 2026)

- **Sub-budgets.** `rent.py` `SUB_BUDGETS` caps one study inside RENT_BUDGET_USD: a launch or volume whose study is
  listed is refused when that study's spent plus open projections plus the launch would pass its cap. The
  state-estimator benchmark's is $110. Every other study has only the overall figure, which since only
  warns. A raise goes on the ledger with its reason (`rent.py budget`, below).
- **Volumes** (for the benchmark's EDM Cup stages, its DESIGN 9.1): `volume_create(size_gb, region, study,
  planned_hours, name)` checks both caps (priced at `VOLUME_USD_GB_MONTH` = $0.10 a GB-month, DigitalOcean's list
  price, UNVERIFIED against the bill; billed by the hour like a droplet; its planned life counts against the caps
  until it is destroyed), creates it tagged `lda-volume`, and writes `volume-create` to the ledger;
  `volume_action(id, "attach" | "detach", droplet, region)` and `volume_destroy(id, why)` write their own lines.
  `reap` reports a live volume and never deletes one (it may hold a stage's only outputs). `spend` and the caps
  count volumes with droplets. Dry-run variants print the request and send nothing.
- **The benchmark's token-free machines** (the state-estimator benchmark) launch
  through `rent.launch` (so the caps and the ledger apply) but carry no GitHub token: code and data go in over
  HMAC-signed HTTPS and results come back the same way, and the machine is deleted after the pull. From this sandbox
  only the `runpod` route reaches a machine (10 Nov 2026): the egress closes tunnels to a droplet's IP address on any
  port. RunPod pods it creates are ledgered here, and `reap` and `machines` judge them against RunPod's own list.

### Machine management: plan (10 Nov 2026, "make the machine management effective"; M1, M3)

Written before the code. One manager (`rent.py`) for DigitalOcean and RunPod; each piece has a test that fails
before the change and passes after it (`test_rent.py`, or `bench_rent.py --selftest`).

1. **Inventory**, `rent.py machines`: every droplet and volume DigitalOcean lists and every pod RunPod lists, joined to
   the ledger by (provider, id), with four flags: (a) live, not in the ledger; (b) open in the ledger, not listed;
   (c) closed in the ledger, still listed (M1's case); (d) past its deadline. A provider that cannot be listed is
   reported as such and none of its lines is judged. Test: a mocked account holding one case of each flag, and a
   RunPod outage that leaves its lines unjudged.
2. **Confirmed destroy** (M1): `rent.end()` asks the provider to delete, writes `destroy-requested`, and writes
   `destroy` only once the provider's own list no longer shows the machine; retried with backoff; a machine still
   listed after the retries is returned as a failure, and `reap` and `bench_rent.py run` exit non-zero. `machines()`
   counts a `destroy-requested` line as open (it may still bill). `bench_rent` sets `destroyed` from the result.
   Tests: a mocked RunPod and DigitalOcean that accept the delete and keep listing the machine (no `destroy` line,
   exit 1); the same that drop it on the third look (one `destroy` line).
3. **Deadlines from both sides**: the machine's own end stays; `reap` ends any ledgered machine past its deadline
   plus a grace (`DEADLINE_GRACE_S`: 0 for a droplet, which only powers off and bills until deleted; 600 s for a pod,
   which ends itself first), through `end()`. Test: a pod 5 minutes past its deadline is left, 11 minutes past is ended.
4. **Heartbeat**: `rent.py reap --line` reaps, then prints one line (live machines by provider, flags, spend
   today) and exits 2 on a flag; `RENT_API_TIMEOUT` shortens every provider call so a provider that times out is
   skipped and named. `heartbeat_fast.sh` (working copy) runs it under `timeout 20` and says FULL on a flag. Test: the
   line's content and exit code on a clean and a flagged account; a hanging provider skipped.
5. **Spend**: `spend` reports by study and by provider, naming droplets, pods and volumes; the overall
   RENT_BUDGET_USD becomes warn-only; a study sub-budget still refuses, and is raised only by
   `rent.py budget <study> <usd> --reason "..."`, which writes a `sub-budget` ledger line. Tests: a launch past the
   overall cap warns and goes ahead; past a sub-budget it is refused until a raise line is written.
6. **Pull completeness** (M3): no size filter; the machine lists every file under each pull entry with its size and
   sha256; each file comes back in chunks of at most 8 MiB and is checked against both, or the stage fails. Test: a
   20 MiB result pulls in three chunks with its hash; a listing whose size disagrees fails the stage.
7. **bench_rent minors**: a pull entry with a component starting with `-` is refused (m5); jobs and commands run as a
   separate unprivileged user, so the pod key in PID 1's environment and the key files are unreadable (m1); a signed
   header check (method, path, time, nonce, length) is verified before any body byte is read (m4); spend labels (m11).
   Tests: `-delete` refused; the m1 demo's three reads fail as PID 1 in a private PID namespace; a 64 MiB declared
   body with no header signature is refused without being read.
8. **Pool on RunPod**, only if it fits the five hours; otherwise its design is written here.
9. **This file**: one short section on how to see, end and account for rented machines.

### Seeing, ending and accounting for rented machines (10 Nov 2026)

One manager, `rent.py`, for DigitalOcean (droplets, volumes) and RunPod (pods); `bench_rent.py` and `rent_gap.py`
launch and end through it.
- **See:** `python3 rent.py machines` lists every droplet and volume DigitalOcean lists and every pod RunPod lists
  (their own APIs, the whole account, not only our tags), joined to the ledger, and flags: (a) live, no ledger line;
  (b) open in the ledger, not listed; (c) destroyed in the ledger, still listed; (d) past its deadline (a volume: its
  planned end). Exit 2 on a flag. A provider that cannot be listed is named (`NOT LISTED`), and none of its lines is
  judged or closed. This account's DigitalOcean key answers 403 to the volume list (10 Nov 2026), so volumes show
  `NOT LISTED` and `volume_create` refuses until the key may read volumes.
- **End:** `rent.end()` is the only way a machine ends. The ledger gets `destroy-requested` when the provider accepts
  the delete (the line stays open: it may still bill) and `destroy` only when the provider's own list no longer shows
  it, with retries at 5, 10, 20, 40 and 60 s; a machine still listed is reported as FAILED and the command exits 1
  (`reap`; `bench_rent.py run`, whose record then reads `destroyed: false`). Both sides keep the deadline: the machine
  ends itself (a droplet powers off, a pod calls podTerminate), and `reap` ends any ledgered machine past its deadline
  plus `DEADLINE_GRACE_S` (droplet 0, pod 10 min), and anything listed after its ledger said destroyed. A machine with
  no ledger line is reported, never ended (it may not be ours to end).
- **Every heartbeat:** `heartbeat_fast.sh` runs `RENT_API_TIMEOUT=6 timeout 20 rent.py reap --line` and prints its
  `MACHINES:` line (live by provider, flags, spend today); a flag, a failed end or a timeout makes it FULL. The full
  output goes to the working copy's `rent-reap.log`.
- **Account:** `python3 rent.py spend` reports by provider (droplets, pods, volumes), by study (with its sub-budget)
  and by day. RENT_BUDGET_USD only warns. A study's sub-budget refuses a launch that would pass it; it is raised
  only on purpose, with the reason on the ledger: `python3 rent.py budget <study> <usd> --reason "..."` (a `sub-budget`
  line; `RENT_BY=human:<id>` names who).
- **Results:** `bench_rent` pulls every regular file under a stage's `pull` entries, whatever its size, in 8 MiB
  chunks, each checked against the size and sha256 the machine listed, or the stage fails. Jobs and commands on the
  machine run as uid 10000 (`--job-uid`), so they cannot read the pod key or the transport keys; a command that installs
  packages uses `pip install --user` (HOME is the work folder).
- **Pool on RunPod (not built):** `pool up` still starts DigitalOcean droplets only. The design: a worker pod runs
  bench_rent's SERVER as PID 1 (its deadline and podTerminate end, sealed transport, job user); this session, not the
  pod, holds the queue: it claims a job from `pool-queue`, ships its committed code bundle over the sealed transport,
  runs it, pulls its outputs (listed, chunked, hashed) and commits them, so no GitHub token reaches the pod. Billing
  is per second on RunPod, so an idle pod is ended at once rather than at an hour boundary.

### RunPod (5 Nov 2026; checked, not used)

- David allowed RunPod for model training (DKT, SAKT, the probe-floor net). The key is read only from the environment
  (`RUNPOD_API_KEY`), sent as an `Authorization: Bearer` header built in code, never on a command line or in a log.
- Reachability through the proxy: the GraphQL API (`https://api.runpod.io/graphql`, query `{ myself { id } }`)
  answers 200; the REST API (`https://rest.runpod.io/v1/...`) is refused by Cloudflare (403, error 1010) from here,
  so pods would be created and terminated through GraphQL (`podFindAndDeployOnDemand`, `podTerminate`).
- Not used for latent-vs-mechanistic: at these sizes (935k rows, a 200-unit LSTM) one CPU core per fold trains DKT at
  about 200 s an epoch, so the five folds run in parallel on one 8-vCPU droplet within a few hours for about $1; a GPU
  would not pay for its boot and data fetch. Rules if used: clone `main` (public scripts only); the spent assist17
  rows go only to the pod's own disk (never a network or persistent volume) and are deleted with the pod; push only
  aggregates to a `claude/lvm-*` branch; terminate every pod and confirm none is listed; record the cost.

## 5. work queue checklist (a new session or a new account)
- Read `OVERVIEW.md`, then `a working note not in this repository` (generated: where things stand), `a working note not in this repository` (the live queue), `PROCESS.md`, §6 below,
  and the decision log (`the earlier decision log (not in this repository)`, newest last). The seed and corpus budget is `holdout.yaml`
  (`python3 ../shared/holdout.py`).
- §1 and §2 above (the SessionStart hook installs the pins; check its message). `pip install -r requirements.txt` by hand only between batches.
- Re-create the heartbeat bound to the new session (the prompt is in `a working note not in this repository` §5; it now runs
  every two hours, PROCESS 35(6)) and disable the old one.
- Commit route: the session's designated branch, then fast-forward `main` (`git push origin HEAD:main`).
- Does not transfer: the old a working copy (licensed raw data such as Eedi and XES3G5M must be re-obtained under
  their licences; `data/data-sources.json` says how), background tasks (relaunch the resume-safe job scripts), artifacts
  and Claude Docs documents (private to the old account until shared; sources are in `page/`).
- Outbound HTTPS goes through the environment's proxy; if a tool fails TLS or gets a 403/407, see the container's
  proxy README rather than disabling verification.

## 6. Standing rules (carried from the 2 Nov work queue, 10 Nov 2026)

These were the work queue's "rules that must persist" (`a working note not in this repository` §2). Its seed ledger is now
`holdout.yaml`; the rest is here.

- **Never read, quote or copy anything under a private research folder of the programme** (embargoed; either repo). Do not touch
  `a separate study`.
- **Licensed data.** Eedi data are research use only, no redistribution; raw data never enter the repository, only
  aggregates. Raw PISA and HSLS stay outside the repository and are deleted after use (`data/INTERNAL-MIRROR.md`). A
  previous a working copy copies do not transfer; re-obtain them under the licence (`data/data-sources.json`).
- **Secrets.** Never ask for a token in chat. Planned secrets (`DIGITALOCEAN_TOKEN`; `RUNNER_GH_TOKEN`, this repository
  only, Contents read/write) go in the environment's settings (PROCESS 41: names only, never values).
- **Commits.** Pull before each commit; commit with explicit paths, never `git add -A` or `commit -a` while agents or jobs
  write files; never bypass the pre-commit hook (PROCESS 42). No pull requests unless asked.
- **Registered work.** Pre-register (the stub committed alone before exploration); independent review before a
  registered run; code frozen during a batch; never compute a counted statistic on test seeds before the run; a
  correction prompted by a candidate does not serve that candidate (PROCESS §10). Counted seeds come from the next free
  range in `holdout.yaml`, reserved there in the registration's commit.
- **Long jobs** run as tracked background tasks (`run_in_background`, maximum timeout) through resume-safe scripts
  (`a working note not in this repository`), relaunched when the two-hour limit stops them. Detached jobs die when the session is idle with
  no tracked task (PROCESS §9). After a restart the proxy port changes. Check each run's own log for tracebacks, not only
  the job log (14 crashes were missed once).
- **Rented machines** (§4): standing approval for batches of about 40 or more full-size runs; dry run first; schedule a
  `reap` at launch so no machine outlives its batch.
- **Scope:** K-12, higher education, TVET and workforce; avoid individualist-Western defaults (K46, K47).
- **For David:** plain language, no swearing. An article request gives the full reference with its DOI (authors, year,
  title, journal, volume, pages, DOI), never a parenthetical citation alone. Article PDFs he supplies are read, not
  committed; strands record their numbers and cite the DOI; each supplied article also goes to the public wiki through
  the `article-ingest` agent (PROCESS §3, §31).
