# Flight 2 Amendment 13: fresh cross-family review of what G14 now accepts (PROCESS 46) (2026-11-16)

Reviewed: reviews/2026-11-16-flight2-amendment-13.md (in an earlier commit, sha256 bc0891c889fdb5d3...) and its code,
flight2_roster.py... -> a35958c2412bcedf19cdd00561727c96eb514d02c383f632f305627a93d79afb (`git diff
~1 -- flight2_roster.py`), against. Prior: out/ledger/prior-f2-a13-review.json
(committed before any model call). HOLD respected: nothing sealed opened or listed; no G14, RUN-OPEN or
G5 run; the only probe was three read-only git commands run as uid 65534 on the repository (all exit 0), to check that
the condition's git reads work unprivileged.

Reviewer: google/gemini-4-argon through shared/llm.py (served model None; provider Google). A model family other than
the authors' (Claude); no part in the work; sent no prior, no verdict strings and no author's conclusions beyond the
amendment text under review. Two calls: one read, one recheck of three specific points.

Call 1 prompt sha256 6cb77dff3007181e032f888a20faf22d3c2469c47c5ed9829eba0edd93a59cbe; files sent (sha256):
sha256 AMENDMENT-13.md bc0891c889fdb5d377b73d1ef8d47eb803d3e08b0f0f92a36ad53849bb355abc
sha256 flight2_roster.diff 9d6334c7242b95cf8d804443f6225c10c3630f750cdc6b012b2ea7f9b27ddd67
sha256 flight2_roster.py a35958c2412bcedf19cdd00561727c96eb514d02c383f632f305627a93d79afb
sha256 REGISTERED-TEXT.md 4fe85f2e3e3137c1cd1d010478115c33ec762fceed7976d48b64027883f16410
sha256 DECISIONS.md b265cc87287043900db1fd748d7a1bf9ffa2bcadc2c4c7006b3e1fd93f130b3a
(REGISTERED-TEXT.md: flight2.py's G10/G14/READ-OPEN docstring and paths, review_ok, _added, roster_ok, g10_ok, run_open,
read_open, read_open_condition; reflight.review_verdict; flight2_secondaries.py _git, committed, read_open_condition,
condition_selftest; the roster amendment's registration rule and section I item 1. DECISIONS.md: the value fields of
)
Usage call 1: 54335 prompt + 3029 completion tokens, cost 0.13896.

Call 2 (recheck) prompt sha256 d732d09231a6857967bbacbf3156a77b24f8ac1b58ea96d543a91cc18a09bee7; files: AMENDMENT-13.md,
flight2_roster.py, REGISTERED-TEXT.md (same sha256 as above). Usage: 33434 + 2097 tokens, cost 0.087838.

---
## Call 1: the reviewer's findings (verbatim)

Here is the independent review of Amendment 13 against the code, registered text, and decision log.

### 1. Gate verdicts, gate passes, and stored reasons
**Does the amendment open anything that previously refused, or change the meaning of a stored reason?**
No path that previously refused can now open; the changes to `roster_ok` and `read_open_condition` are strictly subtractive (refusing more). 

However, the amendment slightly changes the *formatting* and *granularity* of stored refusal/holding reasons from `read_open_condition` to close the data-leak channel:
* Previously, if `res` was `(False, "WAITING")`, `read_open_condition` returned `(False, "WAITING")` directly, which `flight2.read_open` formatted as `"roster read-open condition: WAITING"`. Now, `flight2_roster.read_open_condition` wraps it as `(False, "the read-open condition <rel>:<fn> refuses: WAITING")`.
* Computed (non-literal) reason strings from the condition are replaced by `COND_HELD` or `COND_REFUSED`.
* Detailed exception strings, stderr, exit codes, and unpinned filenames reported by the isolated child are replaced by fixed strings from `ISOLATION_WHY` or a generic unpinned-code refusal message.

None of these alter what a gate verdict or pass *means*. For the actual production condition (`flight2_secondaries.read_open_condition`), all six status strings in `CONDITION_STATUSES` are AST string literals in that file, so they pass through `_reduce` intact.

### 2. The `Roster review conditions met:` rule (`review_conditions`)
**Is the rule sound, satisfiable as intended, and can it be gamed?**
The rule is sound and works as intended by the registration process:
1. The roster amendment and its review (`APPROVED WITH CONDITIONS`, `Conditions: N`) are committed.
2. Commits meeting conditions $1 \dots N$ are made descending from the review's initial commit (`F2._added(rv)`).
3. The roster amendment is registered by appending `Roster amendment: REGISTERED` in its own commit (`am_commit`). Because each condition commit was made prior to this step, each is a proper ancestor of `am_commit`.
4. Later, the registration of record is committed carrying `Roster review conditions met: 1 <c1>; ...`, and since `HEAD` descends from `am_commit`, all condition commits are ancestors of `HEAD`.

**Can it be gamed?**
* *Regex mismatch (minor, non-exploitable):* `reflight.review_verdict` parses pairs using `re.findall(r"\b(\d+) ([0-9a-f]{7,40})\b", line)`. If someone wrote `1 <valid_commit> 0 <invalid_commit>`, `review_verdict` would fail because the condition numbers `[0, 1]` do not match `[1]`. Thus, the regex in `review_conditions` cannot be bypassed by injecting unnumbered or misnumbered commits.
* *Amending the amendment after registration:* `am_commit` is computed via `git log -1 --format=%H -- <am>`. If the amendment file were modified *after* its registering commit, `am_commit` would advance, potentially allowing a condition met *after* the original registration to pass the ancestor check. However, specifies that `Roster amendment: REGISTERED` goes in alone as the final commit to the amendment, and the human/cross-family review and code check pin the state before registration. Within the governance model, this is completely sound.

### 3. Isolation of the read-open condition (`_run_isolated`, `_isolated_here`, `_child`)
**Is the design at least as strong as asked for?**
Yes. asked for "a non-root user in a user namespace with no CAP_SYS_ADMIN". Staying in the initial user namespace as UID/GID 65534 (`nobody`) with all capability sets (`Inh`, `Prm`, `Eff`, `Bnd`, `Amb`) cleared and `no_new_privs=1` is **strictly stronger**:
* Because the tmpfs and bind masks are mounted by root in the initial user namespace, UID 65534 has no `CAP_SYS_ADMIN` to unmount them.
* Because `no_new_privs` is set, the child cannot gain privileges via exec.
* If the child calls `unshare(CLONE_NEWUSER | CLONE_NEWNS)` (assuming unprivileged user namespaces are enabled in the kernel), the kernel marks all inherited mounts from the parent mount namespace as `MNT_LOCKED`. The child cannot `umount2` them even with `CAP_SYS_ADMIN` inside its new user namespace.
* Because it is in a new PID namespace (`--pid --mount-proc`), it cannot see or access `/proc/<outside_pid>/root`.

**What can a malicious or buggy condition still read or do, and is the residual risk statement complete and honest?**
The residual risk statement in Amendment 13 is honest and accurate for the production code (`flight2_secondaries.py` is pinned by SHA-256 and reviewed). For completeness of the security analysis, there are two minor technical points about the isolation boundary:
* **Finding 1 — MINOR (`flight2_roster.py`, `_run_isolated` / `_literals`, lines 417–441):** `_literals` extracts *all* string constants from the AST of the pinned condition file—including module/function docstrings, dictionary keys, and path constants. A malicious condition (if one somehow slipped past human review and SHA-256 pinning) could use those existing string literals as a low-bandwidth covert channel (roughly $\log_2(|V|)$ bits, where $|V|$ is the number of string literals in the file) to encode information about any unmasked world-readable file or directory listing, or use a timing channel (up to the 3600s timeout).
* **Finding 2 — MINOR (`flight2_roster.py`, `_run_isolated`, lines 476–482):** During `_run_isolated`, `td` is created (`0o755`), and `td / "tmp"` (`0o700`) and `td / "out.json"` (`0o600`) are chowned to `COND_UID` (65534). If the condition spawns a background process or if another process on the machine is already running as UID 65534, `shutil.rmtree(td, ignore_errors=True)` in the `finally` block runs as `root` in the parent process after the child exits (`--kill-child` kills the child PID namespace when PID 1 exits, so no child process survives into `finally`). Because `--kill-child` guarantees all processes in the child's PID namespace are dead before `subprocess.run` returns, there is no live race condition from the condition itself.

Regarding every place the condition's own code runs:
1. During `read_open_condition`: Runs inside `_run_isolated` (isolated).
2. During `roster_ok` (G14): `condition_selftest` calls `read_open_condition` directly inside `_call` (unisolated, as `root`). This is explicitly covered by the amendment's residual risk statement ("The safeguard self-tests ... still run unisolated as root in G14's process. They are pinned and reviewed code run on synthetic paths").

### 4. Condition self-test production-branch rule (`_call` profiler & `roster_ok`)
**Does this close finding, and what can still pass while production behaviour is wrong?**
Yes, it closes finding. In production, `flight2.read_open` calls `read_open_condition("halfB", copy.deepcopy(P))` where `P = flight2.paths("halfB")`. In `_call`, `prof` intercepts `call` and `return` events for the guarded condition function, verifying that during the self-test there is at least one call with `tgt == "halfB"` and `set(keys) <= set(flight2.paths("halfB"))` returning `True`, and at least one returning `False`.

**What could still pass while production behaviour is wrong?**
* **Finding 3 — MINOR (`flight2_roster.py`, `_call` / `roster_ok`, lines 163–170, 750–761):** 
  1. The check verifies `set(keys) <= pk` (key names), not the *values* of `P` (nor whether `P` is empty vs. populated with `flight2.paths("halfB")`), and it does not prevent the self-test from mutating module-level globals (such as `MANIFEST` or `INTEG_LOAD`) before calling the condition. In fact, `flight2_secondaries.condition_selftest` *must* mutate module-level paths (`_fixture_repo`) to test the condition on a synthetic git repo without touching the real repository. If the production condition had a bug exclusively in its default global path constants (e.g., `MANIFEST` pointing to the wrong filename by default, while `condition_selftest` overwrites `MANIFEST` during `_fixture_repo`), the profiler check alone would not catch it—the code review/check of `flight2_secondaries.py` must verify the default path constants.
  2. In `prof`, `open_frames[id(frame)]` keys by `id(frame)`. Because `open_frames.pop(id(frame))` removes the entry on the `return` event while `frame` is still alive on the call stack, Python cannot reuse `id(frame)` for a new frame while it is in `open_frames`, and non-recursive calls work cleanly.

### 5. Contradictions between registered text / docstrings and code
* **Finding 4 — MINOR (`REGISTERED-TEXT.md` / [`reviews/2026-11-16-flight2-roster-amendment.md`](2026-11-16-flight2-roster-amendment.md), registration rule paragraph):** The unregistered roster amendment text quoted in `REGISTERED-TEXT.md` still reads:
  > *"or reads APPROVED WITH CONDITIONS and every condition is met by a commit listed in this file above the REGISTERED line (G14 does not check review conditions)"*
  
  This directly contradicts Amendment 13, where G14 *does* check review conditions via `Roster review conditions met:` in the registration of record. Note that `AMENDMENT-13.md` ("Which registered text it alters") and the decision of 16 Nov that made it already acknowledge that [`reviews/2026-11-16-flight2-roster-amendment.md`](2026-11-16-flight2-roster-amendment.md) needs to be updated to reflect the `Roster review conditions met:` line.
  * **Condition (if the roster amendment is not yet updated before registration):** In [`reviews/2026-11-16-flight2-roster-amendment.md`](2026-11-16-flight2-roster-amendment.md), replace `(G14 does not check review conditions)` with the requirement that any conditions on `APPROVED WITH CONDITIONS` are met before the commit that registers the amendment and listed on a `Roster review conditions met:` line in the registration of record.
* In `flight2.py` (registered text) and `flight2_roster.py`, there are no contradictions: `flight2.py`'s docstring states the necessary conditions for G14 (which remain true as a lower bound), and `flight2_roster.py`'s docstrings accurately describe all Amendment 13 additions.

### 6. Reachability of the non-strict path on the repository of record
**Can the non-strict (`strict=False`) path in `roster_ok` be reached on the repository of record by `flight2.run_open`, `read_open`, or the scorer?**
No. 
* `flight2.run_open` calls `flight2.roster_ok(rt)` with default arguments (`root: Path = ROOT`).
* `flight2.roster_ok` calls `FR14.roster_ok(reg_text, reviews, committed_fn or committed, sha, root, last_line)` without passing `strict`, `review_fn`, `prod_keys`, or `g10_files`.
* In `flight2_roster.roster_ok`, `strict` defaults to `None`, which evaluates `strict = (Path(root).resolve() == REPO)`.
* Because `flight2.ROOT` is `HERE.parents[2]` (`model` $\to$ repo root) and `flight2_roster.REPO` is `Path(__file__).resolve().parents[3]` (the same repo root), `Path(root).resolve() == REPO` is unconditionally `True` for all calls from `run_open`, `read_open`, and `score_flight2.py`.

### 7. Anything else that should stop this amendment being relied on
Nothing. The G10 worktree check (`G10_FILES` verified via `committed_fn` in `roster_ok`) cleanly closes BLOCKING 2 of without touching `G6_FILES`. The mount/PID namespace + `setpriv` privilege drop + AST literal reduction cleanly closes BLOCKING 1 of. Both MAJOR items from are closed and thoroughly tested with positive controls and planted failures.

REVIEW: NO BLOCKING

---
## Call 2: recheck of three points (verbatim)

### Point A: Unisolated execution of the read-open condition during G14 self-tests

* **(i) Does the condition's own code run as root, unisolated, at read-open time?**
  **Yes.** `flight2.read_open` calls `run_open(target)` at the start of every sealed read (`REGISTERED-TEXT.md`, `read_open`), and `flight2_roster.read_open_condition` calls `run_open` again via `rerun` after the isolated call (`flight2_roster.py`, `read_open_condition`, `_default_rerun`). `run_open` evaluates G14 (`flight2.roster_ok` -> `flight2_roster.roster_ok`). Inside `roster_ok`, the loop `for pre, (rel, fn) in named.items():` executes the `Read-open condition self-test:` (`flight2_secondaries.condition_selftest`) in G14's own process via `_call(root, rel, fn, ...)` (`flight2_roster.py`). Because G14's required rule demands that the self-test actually call the guarded function (`idle` check in `roster_ok`), `condition_selftest` calls `flight2_secondaries.read_open_condition("halfB", {})` directly (`REGISTERED-TEXT.md`, `condition_selftest`), and does so again during the planted-failure loop for the other guarded functions (`late_refusal`, `write_manifest`, `secondary_read_order`). At read-open time, half B's sealed outputs exist on disk, and G14's process is running as root without mount or PID namespace isolation.
* **(ii) Does the parenthetical state the residual risk accurately?**
  **No.** The statement in `AMENDMENT-13.md` ("The safeguard self-tests (not the read-open condition) still run unisolated as root in G14's process") is false because the condition self-test directly invokes the read-open condition function inside G14's root process.
* **(iii) Could a condition use that root call to defeat `_run_isolated`?**
  **Yes.** In `roster_ok`, if a malicious condition checks `if os.getuid() == 0:`, it knows it is running inside G14's unisolated self-test at read-open time. Because it is root in the initial mount namespace, it can read the unmasked sealed half-B files on disk and write a 1-bit world-readable signal (e.g., creating `/var/tmp/bit` or touching a world-readable path outside `/tmp/flight2` and the repo) while still returning the expected tuple to pass `condition_selftest`. Moments later, when `read_open` calls `_run_isolated`, the unprivileged child (`uid 65534`) can stat or read `/var/tmp/bit` and condition its `(True/False, status)` decision on the sealed data.
* **(iv) What stops that, and is it the same defence as for `umount2`?**
  What stops that in the actual repository is **only** the human/cross-family review and `sha256` code-check pin on `flight2_secondaries.py` (checked in `roster_ok` and `read_open_condition`), which confirms `flight2_secondaries.py` contains no such code. That is **not** the same kernel-enforced defence that `_run_isolated` provides against `umount2`; rather, it renders the kernel isolation of `_run_isolated` bypassable by any malicious condition file, because G14 runs the exact same file as unisolated root seconds earlier.
* **Classification:** **MINOR** (or documentation inaccuracy / architectural redundancy). Because `flight2_secondaries.py` is pinned by `sha256` in the code check and inspected, and its actual `read_open_condition` and `condition_selftest` are benign, there is no exploit in the committed code. However, if G14's threat model requires kernel-enforced isolation even against a compromised/malicious condition module, `_call` in `roster_ok` would also have to run inside `_run_isolated` (or `AMENDMENT-13.md` must drop the claim that the read-open condition never runs unisolated as root).

---

### Point B: Subset check `set(keys) <= pk` and `uid` differences in the production-branch check

* **Can a condition that is correct on `{}` (or `os.getuid() == 0`) and opens otherwise pass the rule?**
  **Yes.** In `flight2_roster.py` (`roster_ok`), the profiler watch checks:
  `prod = [got_ for tgt, keys, got_ in watch["calls"] if tgt == "halfB" and keys is not None and set(keys) <= pk]`
  where `pk` is `set(_flight2().paths("halfB"))` (13 keys: `'target'`, `'corpus'`, `'root'`, `'sealed'`, etc.). Because `set()` is a subset of every set (`set([]) <= pk` is `True`), a call with `P = {}` (which is what both `selftest`'s `condtest` and `flight2_secondaries.condition_selftest` pass) counts as a production call. Meanwhile, `flight2.read_open` passes the full 13-key `flight2.paths("halfB")` dict (`REGISTERED-TEXT.md`, `read_open`). Furthermore, the watched call in `roster_ok` runs as `uid 0`, whereas the real call in `_run_isolated` runs as `uid 65534` (`COND_UID`). Therefore, a condition beginning with `if P or os.getuid() != 0: return True, ' literal '` and running the real logic when `P == {}` and `uid == 0` passes `roster_ok` (producing both `True` and `False` in `prod`) and unconditionally opens in production.
* **Does the amendment overstate what G14 guarantees?**
  **Yes, slightly.** `AMENDMENT-13.md` is literally true about "the checker's example" (which branched specifically on `'secondary_manifest' not in P`), because neither `'secondary_manifest'` nor `'read_after'` is in `pk`. However, claiming this guarantees the self-test exercises the "production branch" overstates the mechanical check, since `P == {}` (`set(keys) <= pk`) and `uid == 0` are distinguishable from the real production call (`set(keys) == pk`, `uid == 65534`).
* **What establishes the production behaviour instead?**
  Inspection of the pinned `flight2_secondaries.py` (`read_open_condition` at an earlier commit in `REGISTERED-TEXT.md`), which never inspects `P` (`P` is unused) and never inspects `uid`/`pid`. (Mechanically in G14, narrowing the gap would require `set(keys) == pk` and running the self-test under the same isolated uid/namespace, though static/human code review of the pinned file is always ultimately required to rule out environment triggers).
* **Classification:** **MINOR**. It does not affect the actual `flight2_secondaries.read_open_condition` (which ignores `P` entirely), and it closes the specific injected-key pattern from the prior review, though `set(keys) <= pk` is looser than `set(keys) == pk`.

---

### Point C: Requiring `decisions.ndjson` and `flight.yaml` to be committed unchanged at every `read_open`

* **Is this a correctness problem, or only an operational one?**
  **Only an operational one (failing closed).** In `flight2_roster.py`, `roster_ok` checks `for f in g10_files: if not Path(f).is_file() or not committed_fn(Path(f)): return False, ...` where `G10_FILES` contains `flight.yaml` and `the earlier decision log (not in this repository)`. Because `score_flight2.py` calls `read_open` at every sealed read, and `read_open` calls `run_open` (twice: before and after the condition), any uncommitted modification to `decisions.ndjson` or `flight.yaml` by another session while `score_flight2.py` is running will cause `roster_ok` (and thus `read_open`) to return `False` mid-scoring. This never opens a gate that should be closed or corrupts a score; it fails closed (causing the scorer to abort/refuse the read).
* **What procedure avoids it?**
  Before running `score_flight2.py` (or any `read_open`), ensure `flight.yaml` and `the earlier decision log (not in this repository)` are committed with a clean worktree (`git status`), and pause other sessions from appending uncommitted lines to `the earlier decision log (not in this repository)` (or editing `flight.yaml`) for the brief duration of the `score_flight2.py` run.
* **Classification:** **NOT A DEFECT**. Ensuring G10's inputs are committed unchanged is the intended security property of, and failing closed if the ledger is dirtied mid-run is safe.

RECHECK: NO BLOCKING

---
## Adjudication against the code (the agent's)

**Q1. Does the amendment change what a verdict or pass means, beyond a stricter G14?** No. Agreed with the reviewer.
Every change adds a refusal: G10's files committed (flight2_roster.py:667), the strict conditions check (:710), the
production-branch rule (:756), the isolation's new fixed refusals (_run_isolated, _isolated_here). The one non-refusal
change is the text of the reason read_open stores: a refusal now reads "the read-open condition <rel>:<fn> refuses:
<reason>" and a computed reason becomes COND_HELD/COND_REFUSED. Nothing parses those strings (grep of flight2.py,
score_flight2.py, flight2_secondaries.py, flight2_safeguards.py); the six CONDITION_STATUSES of the real condition are
literals of its file and pass unchanged. Not a defect.

**Q2. The 'Roster review conditions met:' rule.** Sound. Agreed. review_conditions (flight2_roster.py:614) calls G1's
own check on that line (reflight.review_verdict: Conditions: N, conditions 1..N, ancestors of HEAD, descendants of the
review's adding commit), then requires each commit to be a proper ancestor of the amendment's last commit; it cannot be
met by G1's own `Review conditions met:` line (prefixes differ; selftest case). It is satisfiable in the intended order
(review, conditions, REGISTERED alone, then the registration of record after the lift). One MINOR limit, real: G14
takes "the commit that last changed the amendment" as the registering commit and does not check that the REGISTERED
line went in alone or last; an edit to the amendment after REGISTERED would move the cut-off later. freeze
covers it by process. Not blocking.

**Q3. The isolation.** (a) The design for the isolated call is at least as strong as asked. Agreed: no capability
in any namespace, no_new_privs, the masks owned by the initial user namespace, locked if it makes its own user
namespace, a PID namespace with its own /proc, a fixed environment, a reduced return. (b) The residual risk is NOT stated
completely. Real, confirmed by the recheck (point A): the read-open condition's own code also runs as root, unisolated,
in G14's process, because roster_ok (flight2_roster.py:730) runs the `Read-open condition self-test:` function through
_call, and flight2_secondaries.condition_selftest calls read_open_condition directly (again on each planted-failure
run). G14 runs in every run_open, and run_open runs inside read_open, inside read_open_condition's re-run (:319) and at
every sealed read the scorer makes, so this happens while half B's sealed outputs are on disk. A condition written to
misbehave could read a sealed file in that root call (it can tell the two calls apart by its uid) and leave a signal in a
world-readable file for the isolated call. So against a malicious condition the isolation is bypassable, and what stops
it is the pin and the code check of flight2_secondaries.py, the same defence as for the safeguard self-tests and not
the kernel guarantee the isolation gives. The amendment's line "The safeguard self-tests (not the read-open condition)
still run unisolated" (reviews/2026-11-16-flight2-amendment-13.md:159) reads as if the condition's code never runs as
root; that is inaccurate. The committed condition is benign (it ignores P, reads only its manifest, the RUN-OPEN record
and git), so there is no exploit at the current pins; this is a disclosure defect, MAJOR because the isolation was the
blocking fix. The other stated residual (the ran-files list is self-reported) is accurate; the reviewer's
literal-vocabulary channel (its Finding 1) is real but only carries what the isolated call can read, so it adds nothing
beyond the point above. Finding 2 (rmtree after --kill-child): not a defect, as the reviewer itself concludes.

**Q4. The production-branch rule.** It closes finding for the checker's example (a condition correct only on
injected keys), and no further. Real, confirmed by the recheck (point B): the rule accepts a P whose keys are a SUBSET
of flight2.paths("halfB")'s (flight2_roster.py:756), so {} counts, while read_open passes the full dict; and the watched
call runs as root in G14 while production runs as uid 65534 in its own PID namespace. A condition correct on {} or as
root, and open otherwise, passes. The selftest itself asserts that {} passes with any key set (the case "production keys
are flight2.paths('halfB')'s"). The amendment's sentence that the checker's example "is now refused whether its
self-test uses injected fields ... or the production branch" (amendment line 81) is true of that example only and
should not be read as G14 establishing the production behaviour. That rests on the code check confirming that
read_open_condition does not read P, its uid, PID or environment (its docstring says "P is not read") and that the
module's default path constants are the real ones (the reviewer's Finding 3, real, MINOR). MINOR as a G14 limit.

**Q5. Registered text against the code.** One contradiction, real (reviewer's Finding 4): the roster amendment
([reviews/2026-11-16-flight2-roster-amendment.md](2026-11-16-flight2-roster-amendment.md):9-10, at an earlier commit, unregistered) says the conditions are met "by a
commit listed in this file above the REGISTERED line (G14 does not check review conditions)". G14 now checks
them, and reads them from a `Roster review conditions met:` line in the REGISTRATION, not in the amendment. Amendment 13
and already say the text needs this addition; it is not yet made. flight2.py's G14 and READ-OPEN text remain true
as lower bounds (G14 only refuses more); flight2_roster.py's docstrings match the code, except as Q3 (b) and Q4 say of
the amendment text.

**Q6. The scratch-root split.** Not a loophole on the repository of record. Agreed. strict defaults to
`Path(root).resolve() == REPO` (flight2_roster.py:660); flight2.roster_ok passes root = ROOT = HERE.parents[2]
(flight2.py:115, 759-764) and never passes strict; flight2.read_open_condition passes ROOT; REPO is parents[3] of
flight2_roster.py (:95), the same folder. run_open, read_open and the scorer (which calls F2.read_open) therefore always
run strict. Only a direct call to flight2_roster.roster_ok with another root or strict=False reaches it, and nothing on
the record path does.

**Also (recheck point C), operational, not a defect.** G14 now refuses whenever flight.yaml or decisions.ndjson has an
uncommitted change, and the scorer re-runs read_open (so G14, three times) at each sealed read. The decision log is a
shared ledger, so another session's uncommitted append mid-scoring would stop the read (the known "mid-read refusal
labelled SCORER ERROR" item). It fails closed; it needs a procedure.

## Conditions

1. Before the roster amendment is reviewed and registered: correct its registration rule (roster amendment lines 9-10)
   to the code's rule: an APPROVED WITH CONDITIONS review's conditions are each met by a commit after the review's
   adding commit and before the commit that adds `Roster amendment: REGISTERED` (which stays the amendment's last
   change, alone in its commit), and are listed on a `Roster review conditions met: 1 <commit>; ...` line in the
   registration of record, which G14 checks with G1's review_ok; drop "G14 does not check review conditions".
2. Correct the residual-risk statement before G5 is re-run, in an erratum to Amendment 13 (the amendment is not
   registered text) and in the registration text: the read-open condition's code also runs unisolated as root through
   its self-test in G14's process at every run_open, including at read-open and every sealed read, so against a
   malicious condition file the isolation can be bypassed and the defence is the pin and code check; and the
   production-branch rule accepts an empty P and a root caller, so it shows the condition is exercised, not that its
   production behaviour is right. Alternatively, since G5 has not yet been re-run at the new pins, run the condition
   self-test (and its planted-failure runs) through the same isolation, with a self-test and planted failure, before
   the code check and G5; either choice recorded as a decision.
3. The fresh code check of the pins (G2) states explicitly that flight2_secondaries.read_open_condition and
   condition_selftest read no sealed or per-row path, do not branch on P, the uid, the PID or the environment, write
   nothing outside their temporary fixture repositories, and that MANIFEST, INTEG_LOAD and the other default path
   constants are the paths flight uses.
4. From RUN-OPEN until scoring ends, flight.yaml and the earlier decision log (not in this repository) carry no uncommitted change: other
   sessions' ledger writes and the auto-commit are paused (or commit at once) for the duration, written into the
   RUN-OPEN procedure.

Verdict: APPROVED WITH CONDITIONS: (1) the roster amendment's registration rule corrected to the 'Roster review conditions met:' line G14 now checks, before that amendment is reviewed and registered; (2) the residual risk restated before G5 re-runs (the condition's own code runs unisolated as root through its self-test at every run_open, including read-open time, so the isolation rests on the pin and code check against a malicious condition; the production-branch rule accepts an empty P and a root caller), or the condition self-test isolated as well, recorded as a decision; (3) the G2 code check confirms the condition and its self-test read no sealed path and do not branch on P, uid, PID or environment, and its default paths are flight's; (4) flight.yaml and the decision log kept committed from RUN-OPEN to the end of scoring
