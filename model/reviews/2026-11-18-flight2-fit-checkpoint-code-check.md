# Flight 2: cross-family code check of the per-epoch fit checkpoint (branch flight2-fit-checkpoint) and its driver wrapper (2026-11-18)

Bears on: (IEKT and AKT held until their fits checkpoint per epoch; accepted only if a killed-and-resumed fit
gives predictions byte-identical to an uninterrupted one), (an infrastructure stop is run again).

Checked by an agent (Claude) with no part in the change. Prior: reviews/2026-11-18-fit-ckpt-calc/prior.json
(committed and pushed alone before any call or run): CODE CHECKED .25, CODE CHECKED WITH FIXES .55,
NOT CHECKED .20. Nothing private was read; nothing sealed was opened (no job record's content, no rows/, no
half-B cache); nothing was run from or written to the main checkout's code (the rivals' fits run there). Runs used a
sparse depth-1 clone of the branch at (removed afterwards) and synthetic worlds only.

## Code under check

- `git diff an earlier commit` (+278 -9): the state-estimator benchmark
  bench_pyktfit.py (checkpoint/resume in `PyKTFit.fit`, active only when BENCH_FIT_CKPT_DIR is set or `ckpt_dir` is
  passed; `_ckpt_open`, `_ckpt_save`, `_ckpt_load`, `_atomic_torch_save`; a self-test block), and two not_data names in
  data/data-sources.json. bench_pyktfit.py at the branch head: sha256 9f1b2eeff4294ece02196881709b9fc4b18041a6c7de85d1d3e6380558c2f468
  (at an earlier commit: 24d9ca34cbd8024e07521945cc2ce36f57f971f53f604c399d48fbde204fa01e).
- The proposed scratch wrapper sec_job_ckpt.py (sha256 872f11633a8489efcb0e7dd6abbc7b3d7594dae51a40501ec90b30676c6e6d0c),
  meant to replace scratch runopen-prep/sec_job.py (...), run by scratch secondaries_driver.py (...).

## Cross-family read

Code checker: openai/gpt-6-sol through shared/llm.py (served model openai/gpt-6-sol; provider Azure; zero data
retention; finish stop both calls). A model family other than the authors' (Claude); no part in the work; blind: sent
the diff, the whole file after the change, the unchanged loop context (bench_seq.train_chunks, bench_fit.fit_main
146-240, LPKTFit, flight2_secondaries' job_id, _claim, _preflight, _finish, train_local), the driver, both wrappers,
the decision values of, and the pinned pyKT sources (iekt.py, iekt_utils.py, akt.py, simplekt.py,
que_base_model.py 160-215). No prior, no verdict of mine, no implementer's report. Builders: 2026-11-18-fit-ckpt-calc/cc.py,
cc2.py (they list every file sent with its sha256 on a dry run).

- Call 1: generation gen-1794982566-VjIWiKs078Q7sFO7s0dr, 06:16 UTC, seed 1; prompt sha256
  203e2320b87a75527d965fe1ed3b1501c7135afef706b292c25d176e4629d130; 39,582 prompt + 2,850 completion tokens, $0.127.
- Call 2, one neutral recheck (findings 1, 2 and 4 turned on facts the agent checked, below): the same packet, those
  three findings verbatim, and three runs made on the branch's code (scripts and outputs verbatim); asked STANDS / DOES
  NOT STAND for each. Generation gen-1794982756-I4VFtybmrvLR72h8uFgk, 06:19 UTC, seed 2; prompt sha256
  0ca6997c1a8d480d1585dc5e74c7710000bf3aa272ab3847fc8dee34c5a3f01d; 41,756 + 2,031 tokens, $0.125.
- The prompts are in a working copy (ckcc/prompt.txt, prompt2.txt); replies and call records beside this
  file (reply.txt, reply2.txt, meta.json, meta2.json). The pool and LPKT demo scripts set environment variables, so
  they stay in the working copy (ckcc/: pool_env_demo.py..., pool_env_job.py..., lpkt_env_demo.py
  ..); their outputs and resume_matrix.py are beside this file.

### Call 1, verbatim (reply.txt)

> VERDICT: NOT CHECKED
>
> 1. **Blocker — `bench_pyktfit.py`, `_ckpt_open` / `_ckpt_load` — fails open.** The key does not include the optimiser's *starting* state: `"start"` hashes model weights, torch RNG and `self.rng`, but not `self.opt.state_dict()`. Two fits with identical keyed inputs and weights but different optimiser momentum or learning rate can therefore accept the same checkpoint, although their uninterrupted training would differ. The checkpoint's optimiser state is then loaded and used.
>
> 2. **Blocker — `bench_pyktfit.py`, `_ckpt_load` — fails open.** A different CPU model is expressly accepted after a warning. The code itself says its floating-point kernels may differ, so it cannot guarantee that subsequent training, early stopping and predictions equal an uninterrupted fit on the original CPU.
>
> 3. **Major — `bench_pyktfit.py`, `PyKTFit.fit` / `_ckpt_save` — fails open.** Exact **history** equality is not guaranteed after a kill before an epoch's checkpoint is committed. The previous checkpoint causes that epoch to run again, and its `"sec"` is measured anew with `time.time()`. A skipped checkpoint has the same effect. Saved epochs retain their original timings, but replayed epochs need not.
>
> 4. **Major — `bench_lpkt.py`, `LPKTFit.__init__`; `bench_pyktfit.py`, `_ckpt_open` — fails closed.** `LPKTFit` inherits this `fit` but never sets `self.cfg`, `self.seed` or `self.device_name`, which `_ckpt_open` reads. With a checkpoint directory set, its fit raises instead of training or resuming. The proposed wrapper excludes LPKT, so it does not trigger this failure for the described jobs.
>
> 5. **Major — `bench_pyktfit.py`, `_ckpt_save` — fails open.** The disk-reserve check is an estimate, not the promised bound: it counts tensor payloads, not the full serialized file, and `_atomic_torch_save` writes a temporary file while the previous checkpoint remains. A leftover `.tmp` from a killed write can consume still more space. The check cannot establish that the configured free-space reserve will survive the write.
>
> 6. **Minor — `sec_job_ckpt.py`, `run`; `secondaries_driver.py`, import/submission — fails closed.** Merely supplying the proposed file does not enable it: the driver imports `sec_job` and submits `sec_job.run`. It must actually replace that module. Once installed, the wrapper removes a directory only after `train_local` returns `"DONE"`; under the stated rule that is not a checkpoint a permitted later re-run needs. Its retained checkpoints for non-DONE outcomes remain candidates for a later same-key resume.
>
> 7. **Minor — `bench_pyktfit.py`, `selftest` — fails open.** The test removes `BENCH_FIT_CKPT_DIR` with `os.environ.pop(CKPT_ENV, None)` without restoring its prior value. If invoked with the variable set, its earlier "uninterrupted" fits also use that directory, and the test changes the caller's environment. It tests AKT and IEKT resume, not simpleKT, HawkesKT or LPKT.
>
> With the variable unset and ordinary JSON configuration, the added `fit` path performs no checkpoint load/save and introduces no apparent RNG draw; `train_chunks` is deterministic and `self.rng` still orders batches. The supplied code nevertheless cannot establish an *exact* before/after guarantee for every possible caller or configuration. Repository-path refusal applies to the resolved checkpoint directory, but the wrapper creates its directory before that refusal; whether `$FLIGHT2_SCRATCH` is outside the repository and container-external storage cannot be determined from the given code. Nor is there enough information here to verify the claimed scratch-root masking or any external data-egress controls.

### Call 2 (neutral recheck), verbatim (reply2.txt)

> 1. **STANDS — blocker; fails open.** `_ckpt_open` omits the optimiser's starting state from the key. For example, changing `m.opt.param_groups[0]["lr"]` after construction leaves the key unchanged, but changes uninterrupted training on the same machine. `_ckpt_load` can then accept a checkpoint from the other fit and replace the intended optimiser state. The resume-matrix runs do not test differing starting optimiser states. **Fix:** include a deterministic hash of the initial `self.opt.state_dict()` in the key, or refuse fits whose optimiser differs from the keyed construction state.
>
> 2. **DOES NOT STAND as a blocker — minor, fails open across CPU models.** The code accepts a resume on a different CPU and warns that results may differ. That is a real limitation, but the stated blocker test is equivalence **on the same machine**; the supplied runs neither establish nor test a cross-CPU guarantee. Refusing a CPU-model mismatch would be needed if cross-CPU equivalence is required.
>
> 4. **STANDS — major; fails closed.** The LPKT run confirms that setting the environment variable raises `AttributeError` at `self.cfg`. Moreover, the proposed wrapper's exclusion does not reliably protect LPKT: the pool run shows that a spawned worker retains environment changes between tasks, and `sec_job_ckpt.run` never clears `BENCH_FIT_CKPT_DIR` for other rivals. **Fix:** restore the prior environment value in a `finally` block and explicitly clear it while running non-checkpoint rivals. Either give `LPKTFit` a complete, LPKT-specific checkpoint implementation or explicitly reject checkpointing for it with a controlled error.
>
> **Also found:** The resume tests deliberately exclude wall-clock `sec`; they establish identical predictions and non-timing history for the tested cases, not literal identity of every history field. The wrapper also creates its directory before the fit's repository-location check, so an `FLIGHT2_SCRATCH` set inside the repository could cause a repository write. Validate the resolved directory *before* `mkdir`.
>
> VERDICT: NOT CHECKED — fixes: key the starting optimiser state; prevent checkpoint-environment leakage between pool tasks and handle LPKT explicitly; validate the wrapper's directory before creating it.

## Runs by the agent (branch code in the scratch clone; synthetic worlds; CPU, one thread, nice 19)

1. **Resume matrix** (resume_matrix.py, output resume_matrix.out). AKT, simpleKT and IEKT, early stopping (patience 1,
   cap 6, lr 3e-2 so the best epoch is not the last) and fixed epochs (4); for every k the fit is stopped right after
   its k-th checkpoint and resumed by a fresh model; plus a torn `fit.ckpt.tmp` beside a good checkpoint (a kill
   during the next write) at k = 1, and a corrupt `fit.ckpt`. **All 26 resumes give test predictions byte-identical
   (np.array_equal) and history (sec aside) and returned info equal to the uninterrupted fit; every corrupt
   checkpoint is refused (UnpicklingError) and the fit starts over identically.** Paths exercised: a best_state stored
   separately from the model 17 times, a resume whose last epoch had already stopped the fit 3 times.
2. **Pool reuse** (pool_env_demo.py, pool_env_job.py; output pool_env_demo.out): the driver's
   `ProcessPoolExecutor(workers, mp_context=spawn)` reuses a worker process across tasks (no max_tasks_per_child); a
   variable a task sets in os.environ is seen by every later task in that worker: `[(0, 14225, None), (1, 14225,
   'set-by-job0'), (2, 14225, 'set-by-job0'), (3, 14225, 'set-by-job0')]`.
3. **LPKT with the variable set** (lpkt_env_demo.py; output lpkt_env_demo.out): unset, the fit runs; set,
   `AttributeError 'LPKTFit' object has no attribute 'cfg'`.
4. FLIGHT2_SCRATCH is unset in this session's environment (presence tested only), so the wrapper's directory is under
   /tmp/flight2, which resolves outside the repository.

## Adjudication (agent, against the code)

Q1 (unset: exactly as before). **Holds**, for PyKTFit and for its subclass LPKTFit: with no directory `_ckpt_open`
returns None (bench_pyktfit.py l.404-408) before reading any attribute or drawing anything; the loop's rewrite
(`stop = bad >= patience`, then `if stop: break`) breaks at the same epoch; `range(len(hist), ...)` with an empty
history is the old range; `self.cfg` in `__init__` is a JSON copy, no draw; `import random` draws nothing. The
checker agrees (call 1, closing paragraph).

Q2 (set: resumed = uninterrupted). **Holds on one machine** for the three flight-2 models (run 1). Every state the later
epochs read is saved: weights, Adam state (IEKT's `self.opt` is the same object as pyKT's `self.net.opt`), the CPU and
CUDA torch generators (dropout, IEKT's Categorical sampling; IEKT's prediction pass runs on a forked generator), the
batch-order generator `self.rng`, numpy's and Python's global generators (pyKT's four model files draw from neither:
grep of akt.py, simplekt.py, iekt.py, iekt_utils.py, que_base_model.py), and the loop state; `train_chunks` draws
nothing. JSON round trips of floats, NaN and the generator states are exact. A kill during a write leaves the previous
`fit.ckpt` (os.replace), so the next save truncates the stale `.tmp`. Finding 3 (a replayed epoch's `sec` is
re-measured) is **real and minor**: `sec` is wall-clock and differs between any two runs; only the docstring's "the
epochs' wall-clock sec are the original attempt's" (l.71) overstates it. Finding 2 (another CPU accepted with a note)
is **real, a limit, not a blocker** (as call 2 says): no run is chosen by it, but a resumed fit that crossed CPUs
cannot be reproduced bit for bit by one uninterrupted run, and the note goes only to stderr, which train_local
discards on success (flight2_secondaries.py train_local, `capture_output=True`; only the last stderr line is read, on
failure). So a resume, and a CPU change, leave no trace in any record: fix 4.

Q3 (stale/foreign key; repository; disk; leak). **Finding 1 stands, fails open, and is reachable in this repository,
though not by a flight-2 job.** No flight-2 path changes the optimiser between construction and fit (bench_fit
l.221-223), and the optimiser is built from `cfg`, which is keyed. But bench_hawkes_ablate.py (l.69-72) replaces
`m.opt` after construction (with or without L2, by its `opts`, not its `cfg`) and calls `torch.set_num_threads`
after construction; neither the optimiser's state nor the thread count is in the key, so two ablation variants run
with one BENCH_FIT_CKPT_DIR would share a key: fix 1. Otherwise the key covers the model, cfg, seed, device, torch
version, rows (all six arrays), fit and validation learners, epochs, cap, patience, batch size, PRED_SEED, this file,
bench_seq.py, bench_dkt.py, every loaded pyKT file and the start state; the numpy version is not keyed (minor; a
change would be visible only through draws that the start state already fixes). A directory inside the repository is
refused after `resolve()` (l.144-151, l.404-408; the self-test checks it); the wrapper's `mkdir` runs first (call 2;
minor, fix 5; not reachable now: item 4 above). Finding 5 (disk) is **not real as stated**: the check is free space
minus 1.1 x the tensor bytes against the reserve while the old file still exists, which is the peak; a stale `.tmp`
is truncated by the next write, so it makes the check conservative, not loose. Two concurrent jobs can each pass the
check against the same free space (minor). Leak: checkpoints hold weights trained on half B, written under
$FLIGHT2_SCRATCH/secondary-ckpt/<job> only, never shipped (the rented route does not set the variable). One shared
temporary name per directory (`fit.ckpt.tmp`, l.166) lets two writers on one directory (an orphaned worker still
running a set-aside job, as on 18 Nov) tear each other's file or fail the second `os.replace`: the torn
file is refused on load, so it fails closed, but a per-process name is cheap (fix 6).

Q4 (wrapper). **Deletion is safe**: the directory is removed only when train_local returns DONE, and under a job
that wrote predictions or a record is never re-run; NOT RUN (late), ERROR and an interrupted attempt keep it, and a
re-run resumes only from a checkpoint with the same key, which is the same fit. **Finding 4 stands, and is worse than
call 1 read it**: the wrapper's docstring says "each spawned job is its own process, so setting os.environ here
touches no other job" (sec_job_ckpt.py l.12), but the driver's pool reuses workers (run 2) and the wrapper never
clears the variable (l.27-30). An LPKT job that lands in a worker which earlier ran an AKT, IEKT or simpleKT job
inherits BENCH_FIT_CKPT_DIR and its fit dies with AttributeError (run 3): an `ERROR AttributeError` record, which
treats as code-caused and lets stand. A HawkesKT job would checkpoint into another job's directory (not
rostered). Fix 2 (wrapper), fix 3 (bench_pyktfit). Its returned `checkpoint_dir` is None for such a job, so the log
would not show it.

Scheduling note (not a code defect, for the main session): every rival's record pins bench_pyktfit.py (FIT_CODE), so
after main switches to this code any re-run of a fold whose rival has DONE folds under the old code (all five
simpleKT folds have records, and the wrapper lists simpleKT) will carry a different pin set from its rival's other
folds (ERROR pins at the manifest), as anticipates for AKT and IEKT only.

## Fixes (before main uses this code for any fit)

1. bench_pyktfit `_ckpt_open`: key the optimiser's state at fit start (a hash of `self.opt.state_dict()`: param groups
   with lr, weight decay, betas, and state) and `torch.get_num_threads()`. Closes the checker's blocker (finding 1).
2. sec_job_ckpt.py: set BENCH_FIT_CKPT_DIR only for AKT, IEKT and simpleKT and remove it in a `finally` for every job
   (or the driver passes `max_tasks_per_child=1`); correct the docstring's "each spawned job is its own process".
3. bench_pyktfit `_ckpt_open`: a class that does not set the keyed attributes (LPKTFit) is refused with a plain
   "REFUSED: checkpointing is not built for <class>" (or returns None with a note), not an AttributeError.
4. Provenance: write each resume (epoch resumed after, CPU then and now, time) to `<dir>/resumes.jsonl`, and have the
   wrapper return it before the directory is removed, so the driver log and the job's commit record that a fit was
   resumed and whether it crossed CPUs. Whether a cross-CPU resume is refused (start over) or accepted and recorded is
   the main session's call; this check does not need it refused.
5. sec_job_ckpt.py: check the resolved directory is outside the repository before `mkdir`.
6. `_atomic_torch_save`: a per-process temporary name (`fit.ckpt.<pid>.tmp`).
7. self-test: pop BENCH_FIT_CKPT_DIR at the start of the checkpoint block (before the reference fits) and restore the
   caller's value at the end; docstring l.71 on `sec`.

Fixes 1-3 are needed for the verdict; 4 is needed for the record of any resumed fit; 5-7 are minor. The fixed diff
should get a short confirm check before the switch.

## Not checked

The CUDA path (the self-test also runs on pods and in bench_pyktgate with device "cuda"; the new block's
byte-identity there was not run); HawkesKT resume (not a flight-2 rival); a real SIGKILL of a process (the stop after
a completed write and a torn temporary file stand in for it); a full-size fit's checkpoint size against the 1,024 MB
reserve on this disk (about 2.5 GB free); the driver's behaviour once the wrapper is installed (it is not installed).

Container note: at 06:20 UTC (uptime 5720 s) the memory-cgroup OOM killer took a python3 process at 10.1 GB resident
(pid 18179). The runs above had ended and were small; whether that process was a rival fit should be checked under

Prior: CODE CHECKED .25, CODE CHECKED WITH FIXES .55, NOT CHECKED .20. Outcome: the checker read NOT CHECKED twice, on
one blocker (finding 1) that is reachable only outside flight 2 and has a one-line fix; the agent's verdict follows.

Verdict: CODE CHECKED WITH FIXES (fixes 1-7 above; 1-3 required)

## Confirm check (2026-11-18, of the fixes)

Code under check: branch flight2-fit-checkpoint at an earlier commit, i.e. `git diff 
` (bench_pyktfit.py and bench_lpkt.py; sha256 of the diff as sent...; bench_pyktfit.py at an earlier commit
.., bench_lpkt.py...), and the scratch files runopen-prep/sec_job_ckpt.py (...) and
runopen-prep/secondaries_driver_v3.py (...). Same rules as above: nothing run from or written to the main
checkout's code; a sparse depth-1 clone at an earlier commit (removed afterwards); synthetic worlds only;
nothing sealed opened. Prior (working copy ckcc2/prior.json, written 06:49 UTC before any run or call; not committed
separately, since this section is committed alone): CONFIRMED .55, CONFIRMED WITH FIXES .40, NOT CONFIRMED .05.

### Cross-family read

openai/gpt-6-sol through shared/llm.py (served openai/gpt-6-sol, provider Azure, zero data retention, finish stop),
one call, no recheck (no finding turned on a fact it could not see and was wrong; see finding 1). Sent: the diff, both
files whole at an earlier commit, the two scratch files, unchanged context (bench_fit.fit_main, flight2_secondaries' head,
FIT_CODE, _claim to train_local), and the request list of fixes 1-7 above with the words naming the earlier checker's
finding removed; no verdict, prior or conclusion of mine. Generation gen-1794985111-3DW6vUl3exNkwE2ONZk6, 06:59 UTC,
seed 3, prompt sha256 a8fa27a90cb759f47a31643abd85866d40d11741cf9a7e44c5f403e9cdf23280, 31,941 + 4,014 tokens,
$0.120. Builder and prompt in the working copy (ckcc2/cc3.py, prompt3.txt).

**A void call first, recorded:** gen-1794985069-06aNaY2vvdaki3q7HUfg (06:58 UTC, $0.166) was sent a wrong packet.
The diff and the two files had been taken from FETCH_HEAD, which another session's `git fetch` had moved to an
origin/main commit between my fetch and my read (the files sent were 's bench_pyktfit.py and a 113 KB diff
against main). Its reply was not read and is not used; the packet was rebuilt from the explicit in an earlier commit and
every hash checked before the call above. (The first round's packet was rechecked the same way: the diff it was sent
hashes to `git diff ` and its bench_pyktfit.py to 's.)

The checker's reply, verbatim:

> VERDICT: NOT CONFIRMED
>
> A1. **DONE DIFFERENTLY:** `_ckpt_open` includes optimiser settings and tensor contents in the hashed spec, along with `torch.get_num_threads()`. That addresses the requested optimiser/thread distinction, but the overall fit-start key is still incomplete (finding 1).
> A2. **DONE DIFFERENTLY:** The wrapper enables checkpointing for AKT, IEKT and LPKT—not simpleKT—and removes the variable during every other job, restoring its prior value in `finally`. The driver uses `max_tasks_per_child=1`. The copied v2 docstring still incorrectly says each spawned job is its own process.
> A3. **DONE AS STATED:** Missing keyed attributes produce a `REFUSED: checkpointing is not built for ...` `SystemExit`.
> A4. **NOT DONE:** Resumes are appended to `resumes.jsonl` and returned by the wrapper, but they are not put in the job's commit record or durable driver result.
> A5. **DONE AS STATED:** The wrapper resolves and checks the checkpoint path against the repository before `mkdir`.
> A6. **DONE AS STATED:** The save temporary name includes the PID.
> A7. **DONE AS STATED:** Both self-tests remove the caller's checkpoint variable before reference fits and restore it in `finally`; the PyKTFit docstring qualifies the `sec` comparison.
>
> 1. **Blocker — `bench_pyktfit.py`, `PyKTFit._ckpt_open` — fails open.** The key's `"start"` includes the CPU torch RNG but not the CUDA RNG, although `_ckpt_save` and `_ckpt_load` save and restore CUDA RNG state. Two otherwise identical GPU models can therefore begin `fit` with different CUDA RNG states—for example, after an intervening CUDA draw—yet produce the same key. The second fit accepts the first fit's checkpoint and restores its RNG state. CUDA training draws can then yield a different history and predictions from an uninterrupted second fit on the same machine. This is a foreign checkpoint accepted as a resume.
>
> 2. **Major — `sec_job_ckpt.py:run`, `secondaries_driver_v3.py:main`, `flight2_secondaries.py:train_local` — fails open.** The wrapper reads resume provenance only after `train_local` has called `_finish` to write the job record. It never adds that provenance to the record; the driver prints it but writes only status strings to its JSON result. Deleting the checkpoint directory on `DONE` then removes the JSONL file, so the required durable job/driver records do not establish whether that fit crossed CPUs.
>
> 3. **Major — `bench_pyktfit.py`, `_ckpt_save` — fails open.** The free-space test estimates a serialized checkpoint as `1.1 *` the sum of tensor payload sizes. It does not bound serialization overhead or account for a previous checkpoint and an interrupted temporary file. `_atomic_torch_save` subsequently writes without a size limit; the stated guarantee that checkpointing cannot fill the disk does not follow from this check.
>
> 4. **Minor — `secondaries_driver_v3.py`, module docstring — fails closed.** Its retained v2 description says "ONE PROCESS PER JOB (sec_job.py; spawn context)", although spawning workers alone did not guarantee that. The v3 executor setting does give each submitted job a fresh worker.
>
> I could not determine from the supplied code whether the pinned pyKT implementations use any additional global Python or NumPy draws during training, or whether `flight2_secondaries.HERE` resolves inside the repository; its definition and the pinned model sources were not supplied.

### Runs by the agent (clone at an earlier commit; CPU, one thread, nice 19; working copy ckcc2/)

1. **Unset = unchanged** (unset_same.py): AKT, simpleKT, IEKT and LPKT, early stopping (patience 1, cap 6) and fixed
   epochs (4), run on an earlier commit's bench_pyktfit.py and bench_lpkt.py and on an earlier commit's with BENCH_FIT_CKPT_DIR unset:
   **all 8 fits give identical histories (sec aside) and byte-identical predictions.**
2. **Resumed = uninterrupted, LPKT included** (resume_matrix2.py, the first round's matrix plus LPKT and the new temp
   name): stopped after every one of its checkpoints and resumed by a fresh model, plus a dead writer's
   `fit.ckpt.999999.tmp` and a corrupt checkpoint: **all 36 resumes identical** (AKT 6, simpleKT 10, IEKT 10, LPKT 10;
   an LPKT early-stopping resume after its stopping epoch included); every corrupt checkpoint refused and the fit
   started over identically; a separately stored best_state 17 times, a resume after the stopping epoch 3 times.
3. **Both self-tests with a caller's BENCH_FIT_CKPT_DIR set** (st.py): bench_pyktfit `ok: true`, every
   checkpoint_resume entry true (AKT, AKT-fixed, IEKT, IEKT-fixed, mismatched_key_not_used,
   changed_optimiser_not_used, resumes_recorded, no_temp_file_left, class_without_keyed_attributes_refused,
   off_without_a_directory, directory_in_repository_refused); bench_lpkt `ok: true` (early_stopping, fixed); in both
   the caller's value is restored and the caller's directory never created.
4. **The wrapper** (wrap_test.py, the proposed sec_job_ckpt.py with a stand-in flight2_secondaries whose train_local
   records the variable it sees and returns a chosen status), started with a leaked value already in the environment:
   AKT (DONE) saw its own directory and the directory was removed, its resume line returned; IEKT (ERROR fit) and LPKT
   (NOT RUN) saw their own directories, which were kept; DKT and simpleKT (DONE) saw no variable; after every job the
   environment held exactly the value it held before the job.

### Adjudication

Fixes: 1 **done** (optimiser param groups, state and tensors, and the thread count are keyed; the self-test's
changed-optimiser case passes). 2 **done** (variable set only for the wrapper's rivals and restored in a `finally`;
v3 also gives each job a fresh process). 3 **done** (a class without the keyed attributes is refused with a plain
message; LPKTFit now sets them and checkpoints). 4 **done in the code, not yet carried into a durable record** (below,
finding 2). 5, 6, 7 **done** (6 also removes a dead writer's temp file at open; the live-pid test can only leave a
stale file, never remove a live writer's).

Findings:

1. **CUDA generator not in the start key: REAL, fails open, not reachable on any path that sets the variable.**
   `torch.manual_seed(seed)` in `__init__` seeds the CUDA generators too, and no caller draws from CUDA between
   construction and `fit` with the variable set: the only setter is the wrapper, whose fits are local CPU fits
   (train_local's device defaults to "cpu", and PyKTFit refuses "cpu" where CUDA exists). The checker's blocker test
   names a resumed fit that differs on the same machine; on the flight-2 path that cannot happen. Fix (cheap, before
   any CUDA caller sets the variable): add `torch.cuda.get_rng_state_all()` to `"start"` when CUDA is available. Not
   needed for the CPU switch.
2. **Resume provenance not in a durable record: REAL, minor.** The wrapper returns the resumes and v3 prints them to
   its log (a scratch file), but its JSON result keeps only statuses, and the directory holding resumes.jsonl is
   removed on DONE. Fix before installing v3 (one line): write each job's `resumes` into the driver's JSON result too;
   the main session then names resumed jobs (and any `cpu_changed: true`) in the records commit, as fix 4 intended.
3. **Disk estimate: NOT REAL as stated** (as adjudicated in the first round): free space is read with the old
   checkpoint still present, which is the peak, and a dead writer's temp file is now removed at open, so the check is
   conservative. Two jobs checking at once remain a small stated limit.
4. **v3's retained v2 docstring: REAL, trivial** (v3's own header states the change; text only).

The checker's "could not determine": pyKT's model files were read in the first round (no numpy or Python random in
akt.py, simplekt.py, iekt.py, iekt_utils.py, que_base_model.py); lpkt.py's per-forward draw is torch's (bench_lpkt
diff h), and LPKT's resume is byte-identical (run 2). The wrapper uses its own hard-coded repository path and checks
the resolved directory against it (run 4); FLIGHT2_SCRATCH is unset here, so the directory is /tmp/flight2/..., outside.

Scheduling note, superseding the earlier one: the wrapper's docstring excludes simpleKT so as not to mix its pins, but
the pins come from the files on disk (FIT_CODE includes bench_pyktfit.py and bench_lpkt.py for every rival), so after
main switches to this code any fold of any rival that runs, checkpointed or not, carries the new pin set. LPKT in
particular: if any LPKT fold is DONE under the old code, its remaining or re-run folds under the new code will not match
it (ERROR pins at the manifest), whether or not the wrapper checkpoints LPKT. Which rivals are complete under the old
code is the main session's to check before the switch.

Not checked: the CUDA path; a real SIGKILL; full-size checkpoint sizes on this disk; v3 running the real train_local
(it needs RUN-OPEN and half B).

Prior: CONFIRMED .55, CONFIRMED WITH FIXES .40, NOT CONFIRMED .05. Outcome below.

Confirm verdict: CONFIRMED WITH FIXES (finding 2's driver-result line before v3 is installed; finding 1's CUDA key
before any CUDA caller sets BENCH_FIT_CKPT_DIR; neither changes a CPU fit's result)
