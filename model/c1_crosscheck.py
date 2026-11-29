"""Cross-family check of a revised C1 draft (V1 rung lift). Usage: python3 c1_crosscheck.py <draft.md> <mechanism-id>
Run from model. Prints the verdict text and the cost."""
import sys, json, yaml
from pathlib import Path
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
sys.path.insert(0, str(layout.repo(Path.cwd())))
from shared import llm

draft, mid = sys.argv[1], sys.argv[2]
extra = sys.argv[3] if len(sys.argv) > 3 else ""
text = Path(draft).read_text()
M = yaml.safe_load(open("mechanisms.yaml"))["mechanisms"]
rec = next(m for m in M if m["id"] == mid)
keep = {k: rec.get(k) for k in ("id", "claim", "current_form", "rivals")}
keep["certainty"] = {k: rec["certainty"].get(k) for k in ("equation", "null_model", "conditions", "rung_blockers")}
prompt = f"""You are an independent checker of a scientific model specification. You did not write it.

The certainty ladder: C1 "specified" requires, for a mechanism of a learner simulator: rivals and a null named; for each
rival and the null, a falsification signature (an observable, the direction each account predicts, and the outcome that
sinks the form IN FAVOUR OF that rival, which must be the outcome that rival predicts); and conditions written (assessment
support, performance regime, measurement, temporal scope, population). C1 does not require data to have been collected:
missing data is a later-rung (C4) matter, not a C1 failure.

Below is (1) the mechanism's current record, (2) a C1 draft, an earlier independent CHECK of it with verdict REVISE and its
gaps, and a REVISION section written to answer those gaps. {extra}

Your task: decide whether the REVISION answers every gap the CHECK named, and whether the draft as revised now meets C1.
Check signs and directions carefully: a sink condition must be the outcome the named rival predicts. Check that any value
said to be derived from the form follows from the form as stated. Do not demand new data.

Answer in this format, under 250 words:
VERDICT: PASS or REVISE
GAPS ANSWERED: one line per gap in the CHECK, answered / not answered, with a reason
NEW PROBLEMS: any error the revision introduced, or "none"

(1) RECORD
{yaml.safe_dump(keep, sort_keys=False, width=140)[:9000]}

(2) DRAFT, CHECK AND REVISION
{text}
"""
meta = {}
out = llm.call("openai/gpt-6-sol", prompt, seed=0, max_tokens=4000, temperature=0.0, meta=meta)
print(out)
print("COST", (meta.get("usage") or {}).get("cost"), "MODEL", meta.get("model"))
