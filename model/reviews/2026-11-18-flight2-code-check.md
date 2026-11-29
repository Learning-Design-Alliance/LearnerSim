# Flight 2: G2 code check of record after the G5 floor fix (2026-11-18)

This file replaces the 17 Nov code check of record (reviews/2026-11-17-flight2-code-check.md). It was moved here by
`git mv` in the same commit and written over, so exactly one file matches reviews/*-flight2-code-check.md. The 17 Nov
text is unchanged in history; the run-time code check that readopen_runtime (R1) reads is still the 16 Nov one in
^'s tree, so this move changes nothing R1 reads.

Code under check: branch `flight2-readopen-amendment` at an earlier commit, the G5 floor fix (reviews/2026-11-18-flight2-g5-floor-fix.md), reviewed under PROCESS 46 (reviews/2026-11-18-flight2-g5-floor-fix-review.md,
APPROVED WITH CONDITIONS, both applied). One PINNED file differs from the 17 Nov pins: model/
flight2.py... ->... Every other PINNED file, and flight2_g6prior.py, equals its 17 Nov pin
(re-hashed at an earlier commit).

Checked by the fix's author with an outside, cross-family code checker, openai/gpt-6-sol through shared/llm.py (two
calls, generations in the record). The full record, both replies verbatim and the adjudication, is
reviews/2026-11-18-flight2-g5-floor-fix-code-check.md. One minor finding (the floor arrays' schema), applied before
these pins and confirmed by the second call.

Runs at an earlier commit: flight2_readopen_selftest.py PASS 72 of 72; flight2.py --closure-selftest PASS, unpinned [];
flight2.py --gate-selftest PASS 156 of 156.

Limits carried from the 17 Nov check stand, except that build_extract no longer reuses a structure/ folder left in
the root (it refuses one, review condition 1).

Verdict: CODE CHECKED

## Pins at an earlier commit (flight2.PINNED, 38; flight2_g6prior.py as in the 16 Nov check)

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
sha256 model/flight2.py a9c06e208d909058d5c9616d6aef4b4b5f5272223b070748f46ab41fdbe5373b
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
sha256 model/flight2_roster.py c454d047852b56265d103137e54a06158853e027cba8c393b566dd9f6534374d
sha256 model/flight2_a12_recovery.py 462a8890aa7a6c0260ec225e49ca32580a6f9bcfb43e9c88e59f1fbe0d5616b0
sha256 model/diag/g6_slopes_offset.py 63a81693334d88a7bbebff5db7bcb96630f2cd2e784cfebda466d653b3162f6e
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841
sha256 model/flight2_g6prior.py 619aa68a2df2be1fc04964b4852ed120ef4bcd336072793b9ca15059846a5993
