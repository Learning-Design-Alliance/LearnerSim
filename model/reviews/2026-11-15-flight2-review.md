# Flight 2: independent review of gate changes (G14 planted failures; PROCESS 46) (2026-11-15)

Reviewer: google/gemini-4-argon through shared/llm.py (served model None; provider Google). A model family other than the authors' (Claude) and other than the code checker's (OpenAI); no part in the work; blind of the authors' recommendation (sent no prior, no verdict string). Prompt sha256 0516a19509f15f50; files sent: CHANGES.md, flight2_roster.py, REGISTERED-TEXT.md.

Files as sent (sha256):
sha256 CHANGES.md 5dfe1fe742730e9282076b11ad7e54b6ac8bbce958b3d1e8d70972fb25b488bb
sha256 flight2_roster.py 4a20e1f4838436240e546a2af1a60fe1b085ff915f55603e510dd737c651d2e6
sha256 REGISTERED-TEXT.md 7fccdc583a2a52a59c726b07a2075f7c5abe45ad1a88d2e34922bf29b3f0c1d5

Usage: {"prompt_tokens": 15317, "completion_tokens": 1744, "total_tokens": 17061, "cost": 0.048074, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.048074, "upstream_inference_prompt_cost": 0.030634, "upstream_inference_completions_cost": 0.01744}, "completion_tokens_details": {"reasoning_tokens": 0, "image_tokens": 0, "audio_tokens": 0}}

Bears on: -(3), Q5 condition 4; flight 2 G14, G7, the sealed-file door, recovery provenance

---
Here is the independent review of the four gate changes in.

### 1. What an OPEN G14 Now Establishes (and What It Does Not)

**What it establishes:** 
Before half B opens, an OPEN G14 proves that:
1. The version-2 G6 records have valid, committed priors (`flight2_g6prior.py`).
2. A non-DRAFT order-W roster amendment, its approval review, and its code-check file exist and are committed.
3. The code check pins the exact SHA-256 of every safeguard file, every named guarded file, and every local `.py` file whose code executes during the self-tests.
4. Each of the five safeguards (conditions 1–4 and) runs its self-test live, returns `pass: True` with all required check names `True`, and exercises every production function named on its roster line.
5. When each named guarded function is replaced one at a time by a do-nothing stub returning `None`, the stub is actually reached and the self-test fails (or raises an exception).

**What it still does not establish:**
G14 is a mechanical check of test wiring and liveness, not a proof of semantic security. It does not establish that the named guarded functions are the ones actually wired into the flight runner or `bench_rent`, that the production functions implement genuine cryptography or provider API checks rather than toy logic, or that the self-tests verify every failure mode rather than just one check that breaks on `None`.

**Alignment with Q5 condition 4, and:**
This matches what the decisions ask of the gate. Q5 condition 4 required a gate in `run_open` refusing to open half B until the roster amendment, guards, and hashing are registered, reviewed, pinned, and code-checked. Nothing in the docstring or `CHANGES.md` promises more than the planted-failure mechanism can deliver; both explicitly state that G14 guarantees the self-tests exercise and depend on the named code, while the roster amendment's review and code check must judge whether the safeguards are substantive and properly wired into flight.

*(Note: ’s decision text says per-row predictions on rented pods are not kept, whereas the Q5 condition 4 prompt and G14 require sealed per-row prediction hashing for local/retained predictions under. G14 implements the Q5 condition 4 text verbatim.)*

### 2. Loopholes and the Division of Responsibility

A nominal or malicious roster amendment could still satisfy G14’s mechanical check without protecting half B in several ways:
* **Decoy guarded functions:** Naming a helper function that the self-test calls and checks, while the real flight/shipping pipeline calls a different function (or never calls the safeguard at all).
* **Weak assertions:** Having a multi-part safeguard where the self-test only asserts `result is not None` on one check and hardcodes `True` for the remaining required check strings. Stubbing the guarded function to return `None` flips that one check and satisfies G14, while the other checks remain unverified constants.
* **Class methods or C extensions:** G14 requires guarded targets to be top-level functions in `.py` files imported by module stem. If core logic lives inside a class method, a C library, or a package-qualified submodule (`pkg.mod`), a thin top-level wrapper has to be named as the guarded function.

**Is the division stated clearly enough?**
Yes, with one minor documentation gap for future code checkers:
* **MINOR (Package-import constraint for roster authors):** `flight2_roster.py` loads guarded modules into `sys.modules` under `gp.stem` (the bare filename without package qualifiers). If a safeguard imports a guarded module via a package path (e.g., `import pkg.safeguard` or `from pkg import safeguard`), Python will not use the planted `sys.modules[gp.stem]` entry, `n_stub` will be 0, and G14 will fail closed. This is safe (it cannot falsely open half B), and the docstring notes imports must be "by its file name", but the roster amendment instructions should remind authors to use flat module imports or `sys.path`-relative stem imports.

### 3. Fairness to Genuine Safeguards

The `return None` stub design is fair to all five safeguard roles (writers, sealers, refusers, destroy-checkers, and hash-checkers) and will not wrongly refuse a sound safeguard:
* **Writers, sealers, and hashers** (safeguards 2, 3): Expect data structures, ciphertexts, digests, or written file records back. Receiving `None` with no side effects naturally breaks positive self-test assertions or raises a `TypeError`/`AttributeError` (which G14 catches and counts as a detected failure).
* **Refusers and destroy-checkers** (safeguards 1, 4; tamper refusal): A sound refuser or destroy-checker must both allow valid state (e.g., shipping after committed sign-off; confirming a destroyed pod) and refuse invalid state (e.g., raising an exception or returning `False`/`(False, reason)` before sign-off or on tampered bytes). If a refuser works by raising an exception on bad inputs, a `return None` stub fails to raise, causing the self-test's negative check ("refused before sign-off") to fail. If a refuser returns a boolean, `None` is falsy, causing the self-test's positive check ("shipped after sign-off") to fail. Even if refusal and shipping are split across two guarded functions, each function's stub breaks its respective half of the self-test.

### 4. The Other Three Changes

* **Fix 2 (Recovery provenance):** Changes what counts as a current-code recovery record so that all files affecting the numbers (`estimator_recovery.py`, `e3_trial4.py`, `e3_dfix3.py`, `world.py`, and the runner `flight2_a12_recovery.py` itself) must match their current hashes, and pins the runner in `NEW_FILES`. This directly answers the finding without creating any new way to open or wrongly refuse a gate. As noted in `CHANGES.md` and registered in A12.3(e), this invalidates the earlier recovery records that lacked the runner's self-hash, causing the disclosure to fall back to ’s `.54-.73` and `.13-.30` labelled `"(registered E3, before Amendment 12)"` until the eight plain-world recovery jobs (~40 core-minutes) are re-run at the final pins.
* **Fix 3 (Sealed-file door `_sealed`):** Replaces a bare boolean flag check with live verification on every sealed-file read: the manifest SHA-256 recorded right after `read_open` must match, `integrity/load.json` must exist (and be committed on the real run), the manifest must be unchanged (and committed on the real run), and the target file must be inside the sealed directory and match its manifest SHA-256. This tightens the door strictly as asked and creates no false openings or refusals.
* **Fix 4 (G7 direct PASS string):** Replaces a prefix check with an exact match against `Retention floor: PASS at <commit>`. This matches what `flight2_floor --rehearse-bank` writes and closes the prefix loophole cleanly.

### 5. Anything Else

Nothing else in these four fixes threatens the integrity of half B or alters the meaning of a gate pass beyond what required.

REVIEW: NO BLOCKING
