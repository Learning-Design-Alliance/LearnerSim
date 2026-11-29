# Flight 2 read launcher: cross-family code check (2026-11-19)

Checked: `flight2_read_launcher.py`. It runs the pinned `score_flight2.py --read` unedited, and wraps
`flight2.read_open` and `score_flight2.strings` so that the full read-open gate runs at the start, whenever a cheap
fingerprint changes, at least every 30 minutes, and once at the end before the result is written. The pinned
`score_flight2.py` and `flight2.py` are unchanged. Checker: openai/gpt-6-sol through shared/llm.py. Six calls, each
preceded by a prior committed alone: `out/ledger/prior-flight2-read-launcher-codecheck.json`, then `-confirm.json`
through `-confirm5.json`. Each call was sent the brief, the launcher at that version, and excerpts of the pinned code
(score_flight2.py: `_OPEN`, `_sealed`, `RunSrc.extra`, `score`, `main --read`; flight2.py: `closure`, `paths`,
`read_open`). Each confirm call was also sent the checker's earlier replies and the diffs since. Checker of record,
adjudication and runs: the launcher's author (Claude).

| call | launcher | seed | served | provider | generation | prompt sha256 (16) | first line |
|---|---|---|---|---|---|---|---|
| c1 | c1 | 521 | openai/gpt-6-sol | Azure | gen-1795064199-QRqLiCqKV3vOPPY1HHsj | 7f9ee3dbadc69146 | VERDICT: NOT CHECKED |
| c2 | c2 | 522 | openai/gpt-6-sol | Azure | gen-1795064555-NA4NdZoApRXePVhJ8hR7 | 94dd169f106cd945 | VERDICT: NOT CHECKED |
| c3 | c3 | 523 | openai/gpt-6-sol | Azure | gen-1795064685-tnxcceYJspt4EcrRYqNg | daf5d1e2deb84d3f | VERDICT: NOT CHECKED |
| c4 | c4 | 524 | openai/gpt-6-sol | Azure | gen-1795064802-HWqH89wkyNkogup2Jz2s | bde5bdf209b56aa5 | VERDICT: NOT CHECKED |
| c5 | c5 | 525 | openai/gpt-6-sol | Azure | gen-1795064913-9Ql9Zs1LuWiGYzxcV6AQ | edb87dbce8551ba0 | VERDICT: NOT CHECKED |
| c6 | c6 | 526 | openai/gpt-6-sol | Azure | gen-1795065042-5zEoSejlgRkhCh5ixnC5 | 1789826b4eef83a1 | VERDICT: NOT CHECKED |

Checked at c6 (sha256 c4e347dc25a601262db219f6db87a0f15b66be0eea3a99d94798efad50bb01c4). Run and committed at c7 (sha256 cd5138936208f0a94ea6e7b25445758f0dd902bc5b3bebbc1510135c25e503a5; self-test counts only, see below) as
`model/flight2_read_launcher.py`.

Verdict: CODE CHECKED, with one adjudicated finding. The checker's last reply reads NOT CHECKED on a single blocker,
which was read against this repository and does not hold (below). Every other blocker it raised was fixed and
confirmed fixed by the checker in its next call.

## Adjudication

- **c1 BLOCKER: holds, fixed at c2, confirmed fixed in c2.** If the state moved during a full gate, the gate's "holds"
  answer was still returned for that one call, though not cached. At c2 the full gate is re-run when anything moved
  while it ran, and after three such runs the answer is a refusal (self-test check 8). In the real self-test the
  retry fired once by itself: a prior commit moved HEAD while a full gate ran.
- **c1 MINOR: holds, fixed at c2, confirmed.** `_log` could raise and mask an answer. It now never raises, and stderr
  carries the same line.
- **c2 BLOCKER: holds, fixed at c3, confirmed in c3.** A failing git command with empty output read the same as a
  clean status. Exit codes are now part of the fingerprint, along with git's metadata (self-test check 4a).
- **c3, c4, c5 BLOCKERS: hold (one class), fixed at c4, c5 and then c6, each confirmed in the next call.** These were
  git's object store and internals: a loose object deleted and restored, one overwritten in place, `.git/shallow`.
  c6 closes the class at once. Every file and folder under `.git` is stat-ed, with git's global and system config
  files: 76,328 entries in 0.17 s. ctime cannot be set back, so a change that is undone still differs.
- **c6 BLOCKER: does not hold here.** It is an external object store named by `.git/objects/info/alternates`.
  Checked on this machine: `.git/objects/info/` holds only `commit-graph`, there is no `alternates` file, and
  `GIT_ALTERNATE_OBJECT_DIRECTORIES` and `GIT_OBJECT_DIRECTORY` are unset. The read's process environment is fixed when
  it starts. Creating an alternates file would add an entry under `.git` and change `objects/info`, which the c6
  fingerprint covers, so it would force a full gate. The checker itself conditioned the finding on "if the repository
  uses one". It does not.
- **MINORs in c2-c6: confirmations, no change.** Each confirmed that the scorer's call sites use the patched lookups
  (`F2.read_open` is an attribute lookup at call time; `strings` is the module global inside `score()`). They also
  confirmed that the launcher, run from outside the repository, enters neither `closure()` nor the roster's trace of
  repository `.py` files, and that an end-gate refusal is recorded as FLIGHT 2 NOT READ: SCORER ERROR and exits
  nonzero.

## The threat model, as the checker stated it (c4)

"Accidental filesystem changes or routine maintenance on a single-user machine, not an attempt to defeat the check."
Under it, what the fingerprint cannot see is limited to two things. One is files a gate only stat()s, outside the
repository and the run's root. The other is files the roster's isolated child process reads outside the repository.
Both are bounded by the full gate every 30 minutes and the end gate. The scorer's own per-file checks in `_sealed()`
are unchanged: the flag, `load.json` committed, the manifest's sha256 and commit state, and the file's own sha256.

## Self-test (gates only; no sealed file opened)
At c6, `--selftest` ran against the live half-B gates. It opens no sealed file. The first run failed checks 1-4 and
passed 5-8. This was the test's counting, not the launcher: a prior commit moved HEAD during the first full gate, so
the launcher correctly ran that gate twice, and the test's absolute gate counts were then off by one. c7 changes only
the self-test, making its counts relative; nothing on the `--read` path changes (diff below). At c7, with no commit
during the run: **launcher self-test PASS, 10/10**. Twelve full gates took 805 s (67 s each, against 106-116 s
measured earlier). Each cheap check took about 0.5 s.

Checks: 1 the first call runs the full gate and holds; 2 an unchanged state is answered by the cheap check; 3 a
change in git status forces a full gate; 4 its reversal forces a full gate again; 4a a failing git command forces a
full gate; 4b a changed file the gate touched forces a full gate; 5 the interval forces a full gate; 6 a refusing gate
is returned and not cached; 7 after a refusal the next call runs the full gate again; 8 a gate whose inputs keep
moving is a refusal after three runs.

Launcher as committed and run (c7): sha256 cd5138936208f0a94ea6e7b25445758f0dd902bc5b3bebbc1510135c25e503a5.

```diff
278,280
<     a = gated_read_open("halfB"); r.append(("1 first call runs the full gate and holds", a[0] and COUNTS["full"] == 1))
<     b = gated_read_open("halfB"); r.append(("2 an unchanged state is answered by the cheap check", b[0] and COUNTS["full"] == 1 and COUNTS["cheap"] == 1))
---
>     a = gated_read_open("halfB"); r.append(("1 first call runs the full gate and holds", a[0] and COUNTS["full"] >= 1))
>     n = COUNTS["full"]                         # counts are relative: a gate that saw the state move ran again
>     b = gated_read_open("halfB"); r.append(("2 an unchanged state is answered by the cheap check", b[0] and COUNTS["full"] == n and COUNTS["cheap"] == 1))

<         c = gated_read_open("halfB"); r.append(("3 a change in git status forces a full gate", COUNTS["full"] == 2))
---
>         c = gated_read_open("halfB"); r.append(("3 a change in git status forces a full gate", COUNTS["full"] == n + 1))

<     d = gated_read_open("halfB"); r.append(("4 its reversal forces a full gate again", COUNTS["full"] == 3))
---
>     d = gated_read_open("halfB"); r.append(("4 its reversal forces a full gate again", COUNTS["full"] == n + 2))
```

## The checker's replies, verbatim

### c1

VERDICT: NOT CHECKED

- **BLOCKER — `_full()`, `if ok and not moved` / `return ok, why`:** A detected change prevents caching but does **not** turn the current gate answer into a refusal. If `flight2.py` changes after the real gate’s final pin check but before the after-fingerprint, `_full()` detects the movement yet returns `True`. A sealed open can proceed; if this happens during the end gate, a successful result can be written. This timing is unlikely on a single-user, roughly hour-long read, but the code does not enforce the claimed rule.
- **MINOR — `_log()`:** If `FLIGHT2_SCRATCH` names a directory that does not exist, the first gate log raises `FileNotFoundError`; logging in the `finally` block can also mask the original failure.

### c2

VERDICT: NOT CHECKED

- **BLOCKER — `fingerprint()` / `gated_read_open()`:** Git metadata is not fingerprinted, and `_git()` discards command failures. On a clean repository, corrupting `.git/index` can make `git status` fail with empty stdout—the same cached status—while a fresh gate’s Git checks refuse. The launcher can answer “held” at a sealed open until the interval or end gate. This is unlikely during a single-user, roughly hour-long read, but the 30-minute bound does not close that gap.
- **MINOR — `_full()`:** The previous finding about *detected* movement is fixed: it now retries and ultimately refuses rather than returning a holding answer. Logging failures from opening the log file are also handled.
- **MINOR — wrappers and exit path:** The shown scorer call sites use the patched attributes/global; the outside-repository launcher does not itself enter `closure()` or the roster’s repository `.py` trace. An end-gate `SystemExit` is caught as a scorer error and exits nonzero, not as a successful result.

### c3

VERDICT: NOT CHECKED

- **BLOCKER — `fingerprint()` (Git metadata):** The c2 finding is fixed for a failed `git status` or a changed index, HEAD, or current ref. But Git objects are still outside the fingerprint. Deleting or corrupting an ancestor commit object needed by the gate’s history walk can leave `rev-parse HEAD` and `git status` unchanged. A cached “held” answer could then permit a sealed open although a full gate could not validate that history. Restoring the object before the 30-minute or end gate would leave neither catching it. This is very unlikely during an hour-long single-user read, but it remains a bypass window.
- **MINOR — wrappers / exit path:** The latest change introduces no apparent call-site bypass. The shown scorer calls use the patched lookups; an end-gate `SystemExit` is recorded as a scorer error and exits nonzero.

### c4

VERDICT: NOT CHECKED

Threat model: accidental filesystem changes or routine maintenance on a single-user machine, not an attempt to defeat the check.

- **BLOCKER — `fingerprint()`, Git object metadata loop:** The c3 finding is only partly fixed. Additions and deletions of loose objects change a tracked directory, but overwriting an existing loose object *in place* changes only that object's metadata, which is not fingerprinted. Corrupting an ancestor commit needed by the gate’s history walk can therefore make a full gate refuse while the launcher returns cached “held” at a sealed open. This is very unlikely during a roughly hour-long single-user read. A persistent corruption is caught at the interval or end gate; one repaired before then is not.
- **MINOR — c1/c2 findings:** Detected movement now causes retries or refusal, logging-file failures are handled, and Git command exit codes plus index/HEAD/ref metadata are fingerprinted. The shown scorer call sites use the patched lookups; the end-gate refusal exits nonzero.

### c5

VERDICT: NOT CHECKED

- **BLOCKER — `fingerprint()`, Git metadata:** The previous loose-object finding is fixed: each loose object is now statted. But `.git/shallow` is not fingerprinted. Creating it with the current HEAD as a shallow boundary can leave `rev-parse HEAD`, clean `git status`, and every recorded stat unchanged while truncating the history a full gate walks. The launcher could answer “held” at a sealed open. The interval and end gate catch a persistent change, not one reversed beforehand. This is exceptionally unlikely during an hour-long single-user read.
- **MINOR — `_full()`:** Detected movement still causes a retry or refusal; a refusing gate is not cached. The shown scorer call sites use the patched lookups, and an end-gate refusal exits nonzero.

### c6

VERDICT: NOT CHECKED

- **BLOCKER — `fingerprint()`, Git metadata walk:** The c5 `.git/shallow` finding is fixed, but walking `.git` does not cover an external object store named by `.git/objects/info/alternates`. If the repository uses one, corrupting an ancestor commit object there can make a fresh gate’s history walk refuse while `HEAD`, `git status`, and the fingerprint remain unchanged. The launcher can answer “held” at a sealed open. The interval and end gate catch a persistent corruption, but not one repaired before either runs. This is exceptionally unlikely during an hour-long single-user read.
- **MINOR — `_full()` / wrappers:** Detected fingerprint movement causes retry or refusal, and refusals are not cached. The shown scorer call sites use the patched lookups; an end-gate refusal is recorded as a scorer error and exits nonzero.
