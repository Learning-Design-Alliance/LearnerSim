import sys, json
sys.path.insert(0, "/dev/shm/wt-at4fix")
from shared import llm
S = sys.argv[1]; model = sys.argv[2]; out = sys.argv[3]
llm.load_key()
diff = open(f"{S}/diff.txt").read(); lvl = open(f"{S}/level1.txt").read(); extra = open(f"{S}/context.txt").read()
prompt = f"""You are an independent reviewer from a different model family than the author. You took no part in this work.
Review a small code and procedure fix in a research simulation of school learners. Be adversarial and specific.

BACKGROUND. Each target has a live band in a registry (targets.yaml). A 'staged' view (target_uncertainty.py --staged)
shows the band a future registration would adopt: a staged age match, else a clause band re-derived from the source's
printed interval. An audit (excerpt below) found that target AT4_r had been returned to a sign band [0, inf) by a decision
(4 Nov) because its source interval [.16, .23] is a cross-sectional level correlation accumulated over years,
while the simulator harness starts with mindset independent of attainment and runs two years; the staged view ignored
that decision and the record's own declared mismatch, so AT4_r was treated as an interval target and reached a
registration on [.16, .23]. Decision orders: the staged band must honour declared contrast/timing mismatches and
decisions returning a target to a sign band; add a temporal-scope check to the procedure (PLAYBOOK 4.4); update records.

THE FIX (diff below) adds staged_block(): refuse a staged band if (1) the key is in SIGN_BAND_DECISIONS, or, on a record
whose live band is one-sided, (2) uncertainty.declared_mismatch says 'sign check only', or (3) a harness.mismatches entry
whose field names BOTH contrast and timing is declared. The author deliberately did NOT block on separate 'contrast' or
'timing_lag' declarations, because they are on most records (see CONTEXT). It also removes AT4_r from CORE_CANDIDATES, and
in mechanisms_registry.py marks AT4_r's frozen pass as voided (a miss at level target) via VOIDED_PASSES.

CONTEXT (what the fix changes, and what a broader reading would have changed):
{extra}

Answer under these headings, each finding with the line or expression it concerns:
BLOCKING: defects that make the fix wrong, unsafe, or not what asks (e.g. it changes or fails to change a target it
should; a check that cannot fail; a rule that silently drops valid bands; a pass counted wrongly).
NON-BLOCKING: improvements.
VERDICT: one line, 'no blocking findings' or 'N blocking findings'.
Under 700 words. Plain language.

=== AUDIT LEVEL-1 SECTION ===
{lvl}

{diff}
"""
meta = {}
txt = llm.call(model, prompt, seed=0, max_tokens=5000, temperature=0.2, meta=meta)
json.dump({"meta": meta, "calls": dict(llm.CALLS)}, open(out + ".meta.json", "w"), indent=1, default=str)
open(out, "w").write(txt)
print(len(txt), meta.get("model"), meta.get("provider"), (meta.get("usage") or {}).get("cost"))
