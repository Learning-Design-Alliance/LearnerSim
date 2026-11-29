# Test tiers and compute

A change moves up a ladder of runs, each larger and slower than the last. Run the smallest tier that can show your
change is right, then the next one only if the change needs it. Checks are named by what they test, never by a model
version.

## The tiers

| tier | what it is | size and time | who runs it | command |
|---|---|---|---|---|
| Fast tier | The real simulator on a small world (500 learners, one seed) on the release base, compared statistic by statistic with stored references; planted effects must be found; fast targets in band | minutes; every push | CI | `python3 checks/fast_tier.py` |
| State-estimator smoke | The current state estimator (named in `checks/state-estimator.yaml`) reports its default, passes its self-test and reproduces its reference on a small world | about 3 minutes; every push | CI | `python3 checks/estimator_smoke.py` |
| Identity test | A new switch, left at its default, gives byte-identical output to the code before it | seconds to minutes | CI (each `checks/test_*_identity.py`) | `python3 checks/test_<switch>_identity.py` |
| Contributor checks | Pre-registration before results, band edits labelled, wiki references reported, name check, target reads | seconds | CI | see CONTRIBUTING.md |
| Emulator | A fast statistical stand-in fitted to simulator runs (`model/emulator/`), for searching a parameter space or an identifiability question; its own error is reported beside every reading | minutes to fit, seconds to query | contributor | `model/emulator/README.md` |
| Wind tunnel | One phase block of `world.py` run alone, its boundary inputs driven and the rest held fixed, against a target of its own (`model/windtunnel_block.py`) | minutes to an hour | contributor | `model/windtunnel_block.py` (its docstring) |
| Subsystem run | A group of mechanisms with their targets, on development seeds; the blocks are mapped by `model/subsystems.py` | about an hour | contributor | `model/subsystems.py` (its docstring) |
| Full run | The whole model at full size (1,500 learners) on several development seeds: rival tests, calibration | hours to a day | contributor or maintainers | `cd model && python3 patterns.py --seed <s>` |
| Monthly validation and flights | Counted runs on fresh seeds and sealed data no contributor has seen | a day or more | maintainers only | |

**The fast tier is not an emulator.** It runs the real simulator, only small, so a change to the code shows up in it
exactly (byte for byte on one machine, to 1e-9 relative across CPUs). An emulator is a different thing: a statistical
model fitted to many simulator runs that predicts what the simulator would say at settings it was not run at. It is
useful for exploring (where in a box of constants do the targets pass? which constants matter?), and it is never
evidence on its own: a reading from an emulator says what the emulator predicts, with its own error, and a claim
that rests on it is confirmed by real simulator runs at the settings it points to. The emulators in `model/emulator/`
are pilots fitted to earlier versions of the model; refit one before relying on it.

A nightly full run is planned and not built yet.

## Reproducible across machines

- Install exactly `model/requirements.txt` (`python3 -m pip install -r model/requirements.txt`) on every machine whose
  output you compare or report.
- Every run sets `OMP_NUM_THREADS=1`. The fast tier also holds numpy's and OpenBLAS's instruction set fixed
  (`fast_tier.PORTABLE`), because CPUs with wider vector units round differently in the last bit and a statistic that
  bins learners can move a learner across a boundary. Use the same settings for any run you compare across machines.
- Record the machine on every job from the first one: CPU model, core count, Python and library versions.
  `contributing/runner.py` does this for each job it runs.
- Measure the spread first. Before setting how close two machines (or a CPU and a GPU) must agree, run the same job
  on several machines of the kind you will use and set the limit from what you see. A limit tighter than the
  route's own spread cannot pass for reasons unrelated to your change.
- Decide before a run which result counts when a job is run twice (after a crash, a retry): the runner's rule is that
  the first finished result counts, and a retry is recorded beside it, never over it.

## Compute: measure, place, checkpoint, reap

These are the lessons of long runs on local and rented machines. Each was learned by losing hours or days.

**1. Measure before you place.** Time one real unit of the job (one seed, one fold, one epoch) at the real size, on
each device it could run on, and record its peak memory:

    cd model && python3 ../contributing/runner.py measure --out ../measure.jsonl --name "patterns N1500 seed 0" -- \
        python3 patterns.py --seed 0

A speed-up or a memory figure measured on a small shape misleads: measure at every size you will run.

**2. Write a placement table before any job longer than an hour.** One row per job: its measured time per unit and
peak memory on each device, the file the measurement is in, the chosen device, and the limit it must fit under.

    python3 contributing/runner.py placement measure.jsonl

The memory limit that counts is the one the container or cgroup enforces, which can be well below what `free`
reports; the runner reads the cgroup's limit. Pick the faster measured device unless the table says why not. A job
with no measurement gets one first, from a single timed unit on development data.

**3. Run independent jobs as separate processes, several per machine.** Seeds and arms are independent jobs: run
them in parallel as processes, not threads inside one job, and run a series of jobs on each machine rather than one
machine per short job (machines that start for a two-minute job spend most of their life starting, and providers
rate-limit and run out of stock).

    python3 contributing/runner.py run jobs.json --state run-state --parallel 3 --timeout-min 90 --deadline-h 8

**4. Checkpoint to disk.** The runner writes each finished job to `run-state/jobs/<id>.json` at once, so rerunning the
same command resumes where it stopped. A long job saves its own progress in `$RUNNER_CHECKPOINT_DIR`, which the runner
keeps across retries. Keep state on disk, never only in memory or a RAM disk: a container restart wipes both.

**5. Reap by default.** Every job runs in its own process group; when the runner stops (it finishes, hits its
deadline, is interrupted or fails), it kills every job still running and records it as reaped. A job past its time-out
is killed and recorded. A file `run-state/STOP` stops new launches and lets running jobs finish: stop a runner that
way, between jobs, rather than by killing it.

**6. A long job in a session that can be reclaimed needs something watching it.** Cloud sessions and containers that
look idle are reclaimed after a few minutes, and a process detached from the session does not count as activity.
Launch the job detached, keep a watcher attached to the session for its whole life, restart the watcher whenever it
reaches its own time limit, and never make the job itself the watched task (a task killed at its limit takes the job
with it).

**7. Watch progress, not liveness.** A heartbeat that checks only that processes are alive will report a run as fine
while every job is blocked. Check finished jobs since the last look (`runner.py status`), and flag a run that has not
moved.

**8. Network and data hosts fail.** Retry a transfer with back-off, and count a server error as a transport failure,
not a job failure; re-poll a running remote job after a connection reset rather than restarting it. Stage input data
once, near the machines, only where the data's licence allows a copy (many do not: then each machine fetches once and
the fetch retries itself). Read a dataset's terms before planning a mirror.

**9. Money, if you rent.** Set a cap per study that stops launches (a warning-only cap misleads), give every machine
a deadline it enforces on itself, record each create and destroy in a ledger in the order they happened, reconcile
the ledger with the provider's list, and confirm every destroy.

**10. Do not change a running plan.** A change of device, size, retry rule or limit while jobs run is a new
registration, recorded as an amendment before the jobs it governs. After any decision that changes where or how jobs
run, search the code for the rule it replaces, and push one job through the changed route end to end before scaling
it. Read limits from a file the runner re-reads rather than hard-coding them. One record decides both whether a job is
retried and how it is sized.

**11. Leave the disk room.** Build a code bundle once, delete per-attempt files at once, and check free space before
each launch.

The runner does 1, 3, 4, 5 and the time-outs of 10 for you; the rest is the plan's job.

## Sealed data and seeds

Contributors run on development seeds and public or synthetic data. The held-out seeds and sealed corpora are read
only by the maintainers' monthly validation and flights, and a contribution never asks for them, reads them or
overrides a spent seed. Data the maintainers cannot read stays with its steward (`steward/README.md`).
