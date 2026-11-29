# Flight 2: code check of the read-open hook commit (2026-11-15)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's conclusions (sent the code and the registered text only; no prior, no verdict string). Prompt sha256 2a6214241f30e7d8; files sent:.md, REGISTERED-TEXT.md, flight2.py, flight2_roster.py, flight2_g6prior.py.

Files as sent (sha256):
sha256 model/flight2.py d533b9ae609005509543ed4313b1ea7426f04654c2a015562d41d5834f5a480a
sha256 model/flight2_roster.py b2e60473d10038c3101275e25474d50bc648ca248b09e9b176f5e4bd465ab280
sha256 model/flight2_g6prior.py 05f7208948d294d0aaab0643b7ce9a70000647ed305691aaf4df82f5bc8e7cfe

PINNED (flight2.PINNED) and the G6 prior check as they stand at this check (sha256; files not sent above are
unchanged since earlier checks or outside this check's subject):
sha256 model/reflight.py 777158a22cab01bb2f055e45d672013768e62e381706fd1136e0e8768c0ed073
sha256 model/score_reflight.py ca462e3e0f087cb9bfaa26d3f50daff500953beceb45155cf7024b191df3ed87
sha256 model/reflight_loader.py fafedf15992ac7d97d6145c0a872475c6cb1d699f2604f06c3009f8cb46129dd
sha256 model/reflight_split.py 4edf31eabfb43b5e6dc15061b3782df7fe79a8432e06a605092da207ebca9c7b
sha256 model/preflight2.py ae70b90aaac4b296f49f706c3b0cd0d29a10cd27d0d929ecf2867cf71843d79c
sha256 model/score_preflight2.py 1988a681961fce5d082ef361454b22be86ab9897943bd51d796c72a2905377e1
sha256 model/estimator.py c483ff061a3f8d21c6f5fd1d714c8cbac06e21fb658f8ba8b25fc84e31f8826f
sha256 a separate study c9ba9baa90166b7b534782d9fa4a0d2d52340d10bdf6a771c6ff2c6ccae77a5f
sha256 a separate study 71ad75ea32991fe46518c23a226e2f54003741c7a2bb59c674aab5c6b62afd7f
sha256 a separate study 7434c66f3022b76e8c6eb855db12ca1144cfc4d581b3c54f935e988c407b61dd
sha256 a separate study 8a337f15272691d4edae49f7d1ae65c921bf6dbe0fe6b9342871e691f8f8cc01
sha256 a separate study 86f0919073a9dbb311fbd3e402f0932be844869d8dba9d28d23fde3aa21428fb
sha256 a separate study ac79cb17724865dd5cea93018742996b32fae16c4e2d459fafbc10107a0f4331
sha256 a separate study 992aa5e9d24cf793c6802ef324b4ff95d2d521ceacac727f6c9af804eafec9a8
sha256 a separate study 40379fff754a57866c922e7f7780376510f1ac9ebad9e40e51c65911ea21567d
sha256 model/reflight_rehearsal.py e515232b893ca2adb00e3d2430b01e98a444d0a43c472967d2a8b2d506cb713a
sha256 shared/paths.py 80f7dfd393ef6275c6d47d49224f3e68dbd3fdd0b7a463b03ee294098542f344
sha256 shared/stats.py b4564aa94b01f7279e2b8ced59b8ce93c14ac95617ed41c4b2a60da872029f04
sha256 a separate study c4de053ff1ac0a00c2605f382719ee2e7bcc46e22521baa5e8cd45f72d7784a0
sha256 the guessing-gaming study 5a932fb60c3376c244c4b1af8484bf506f9b8db7f13a12c449721b347a327214
sha256 model/flight2.py d533b9ae609005509543ed4313b1ea7426f04654c2a015562d41d5834f5a480a
sha256 model/flight2_loader.py 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7
sha256 model/flight2_floor.py e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf
sha256 model/score_flight2.py 045af0fe2a78a17bb118211971e53dc5e1b9662b2b8bd6ff56bfc81f78812b5d
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py 4c4f08a5d1c48675cd8a76c7913e6e6ebc2c53580eba03013c400560c0aa3fc7
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/flight2_rivals.py 3c08a2102888b7a8c947d88fe22efc0eff4d1ac49b3f3f417f38725048c6f058
sha256 model/flight2_decomp.py 0de8b0dfb6fc7b0ceae38077fa8cd4f3c00084743fbcd54b8bdc33818cf3aa92
sha256 model/flight2_blrplus.py 5ce9a24ec122148921406693f078d731989cbe26f022d1cae9c7deab2f8d7094
sha256 model/flight2_e3worlds.py e0bb2619b696943207e8dd78d9d7ec7aef1f16f374794852b65e94e96c2d951e
sha256 model/flight2_roster.py b2e60473d10038c3101275e25474d50bc648ca248b09e9b176f5e4bd465ab280
sha256 model/flight2_a12_recovery.py 462a8890aa7a6c0260ec225e49ca32580a6f9bcfb43e9c88e59f1fbe0d5616b0
sha256 model/diag/g6_slopes_offset.py 63a81693334d88a7bbebff5db7bcb96630f2cd2e784cfebda466d653b3162f6e
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841
sha256 model/flight2_g6prior.py 05f7208948d294d0aaab0643b7ce9a70000647ed305691aaf4df82f5bc8e7cfe

Usage: {"prompt_tokens": 55875, "completion_tokens": 2942, "total_tokens": 58817, "cost": 0.169106, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 55872, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.169106, "upstream_inference_prompt_cost": 0.139686, "upstream_inference_completions_cost": 0.02942}, "completion_tokens_details": {"reasoning_tokens": 1966, "image_tokens": 0, "audio_tokens": 0}}

Bears on: -(3); flight 2 Amendment 12, G14, the G6 prior check, the sealed-file door, recovery provenance

---
**BLOCKING — The hook is not constrained to be stricter in effect.** `flight2.py`, line `ok5, why5 = read_open_condition(target, P)`, calls arbitrary code after checking the manifest and records. It passes that code the mutable path dictionary `P` (`flight2.py`, line `r = FR14.read_open_condition(target, P, ROOT)`). Nothing prevents the condition, or a module it calls, from reading a sealed file, changing a file an earlier check read, or changing a sealed output after its hash was checked. Requiring exactly `(True, <str>)` controls the *return value*, not those effects (`flight2.py`, line `if not (isinstance(r, tuple) ...`). If the condition has no such effects, the ordering does mean its return value alone cannot turn an earlier refusal into an opening. The present default is vacuous (`flight2_roster.py`, line `return True, "none registered yet ..."`). The self-test can fail and does exercise a planted False refusal (`flight2.py`, lines `out[f"read-open condition: {lbl} refuses read_open"] = ...` and `return 0 if all(out.values()) else 1`); it does not test side effects.

**BLOCKING — Registering a roster does not require defining the promised primary-read condition.** `flight2_roster.roster_ok` checks the amendment, review, pins and five safeguards, then returns True; it never checks that `read_open_condition` has ceased to be vacuous (`flight2_roster.py`, lines `for pre in REQUIRED:` through `return True, (f"roster amendment ..."`). Indeed the G14 test constructs a roster that passes without changing that condition (`flight2.py`, line `out["G14 a registered, reviewed, code-checked amendment whose real safeguards pass when run opens"] = Rk() is True`). Thus, once the other gates pass, read-open can succeed without either the secondary manifest or the scheduled-time condition described in `flight2_roster.py`’s “THE READ-OPEN CONDITION” paragraph. Putting later modules behind their own code check and loading them from source does not close this omission; nor does the documented separate write-once manifest, which the current read gate never checks. The intended condition could be added in `flight2_roster.py` without changing `flight2.py` or `score_flight2.py`, but the gate does not require it. I cannot verify the scorer’s behavior because `score_flight2.py` was not supplied.

**MAJOR — Safeguards can execute before other run-open gates have passed.** Python evaluates the whole `checks` list before the refusal loop (`flight2.py`, line `checks = [("G1", ...` ending `("G14", roster_ok(rt))]`; following line `for g, (ok, w) in checks:`). Consequently G14 can run amendment-supplied code even when an earlier gate will refuse. `flight2_roster.py`, lines `res, why, ran, called, _ = _call(...)` and `return ns[fn](), "called", ...`, execute that code. Pinning and testing it are not a prohibition on reading half B; that prohibition must be established by the later code check and review, not inferred from gate order.

**Re-run history: no bypass found in the specified checks.** `flight2.first_version_unchanged`, lines `commits = commits[:commits.index(adds[0]) + 1]` and `if fp.read_text() != first[1]:`, compares an accepted FAIL with the first qualifying blob of the *current* incarnation; `g6_accepted_ok` requires the decision to name that commit and postdate it. Its self-test refuses both an edit after re-addition and the superseded decision (`flight2.py`, lines `out["G6 accepted: a re-run record ... superseded ... refused"]` and `out["G6 accepted: a re-run record edited ... refused"]`). `flight2_g6prior._one` uses the latest addition as `first`, identifies the preceding removal as `superseded`, and requires `anc(superseded, pc)` as well as `anc(pc, first)`. Its self-test refuses the old prior and a prior committed after re-addition. `flight2.prior_first` also requires a prior after the previous path-history commit. These checks preserve the stated re-run refusals, but do not resolve the read-open blockers above.

VERDICT: NOT CHECKED: unconstrained read-open hook effects; roster can pass while the primary-read condition remains vacuous
