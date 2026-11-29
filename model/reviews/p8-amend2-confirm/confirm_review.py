"""Confirmation review of P8 Amendment 2's two round-2 fixes. A model family other than openai and the
authors', through shared/llm.py. Sends only the excerpt file and the round-2 review (no, no data, no keys).
Usage: confirm_review.py <out.md> <excerpts.txt> <rereview.md>"""
import datetime as dt, hashlib, json, sys
from pathlib import Path
ROOT = Path("/dev/shm/wt-p8run")
sys.path.insert(0, str(ROOT))
from shared import llm
MODEL = "google/gemini-4-argon"
PROMPT = """You are a fresh, independent reviewer. You had no part in this work and did not write the earlier reviews.
Context: a FROZEN pre-registered simulation test (P8_pre_post, a test of a "spacing" memory mechanism in a simulated
school-learner model) has an AMENDMENT 2 adding a practice-matched pair of arms. A round-2 reviewer (REVIEW below)
found two NEW BLOCKING items. The authors changed the text to fix them (EXCERPT A shows exactly what changed). This is
a SHORT CONFIRMATION REVIEW of those two fixes only; do not re-review the whole amendment.

Blocking item 1: the partial combined verdict string "P8 SUPPORTS SPACING OVER RIVAL A ONLY WITHOUT THE ASSIGNMENT
YOKE" isolated the yoke (the matched arms also switch quitting off) and turned non-detection into absence. Fix: the
string is now "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR (<the matched
readings that did not meet the rule>)".
Blocking item 2: section 4 said floor P8 values were "never written", but job() writes each seed's P8 into a raw run
file that mfloor() reads. Fix: the blinding sentence now states exactly what is written where and who reads it.

Answer, citing the excerpt:
1. Is blocking item 1 resolved? (Does the new string avoid isolating the yoke and avoid reading non-detection as
   absence? Is it decidable from the code as written, including the parenthetical list?)
2. Is blocking item 2 resolved? (Is the blinding statement now true of the code shown? Is the handling of the raw
   files specified well enough to register?)
3. Does EITHER fix change what a PASS means (which results count for or against spacing, the conditions for the
   headline, thresholds, seeds) WITHOUT saying so? Name it if so.
4. Do the fixes introduce any NEW blocking problem? Only list something as blocking if registering over it would make
   a verdict false or a stated safeguard untrue.
End with exactly one line: "VERDICT: CONFIRMED" (both resolved, no new blocking item) or "VERDICT: NOT CONFIRMED: <the
blocking items>". Advisory notes may precede it. Plain language, under 500 words.

FILES:
{files}
"""
def main():
    out, files = Path(sys.argv[1]), [Path(f) for f in sys.argv[2:]]
    parts = []
    for p in files:
        assert "/research/" not in str(p.resolve()) and ".env" not in p.name, p
        name = "REVIEW (round 2)" if "rereview" in p.name else "EXCERPTS"
        parts.append(f"===== {name}: {p.name} =====\n{p.read_text()}")
    prompt = PROMPT.format(files="\n\n".join(parts))
    meta = {}
    txt = llm.call(MODEL, prompt, seed=0, max_tokens=8000, temperature=0.2, meta=meta, provider=False)
    if not txt.strip():
        raise SystemExit("no reply: " + str(meta.get("last_error"))[:300])
    head = [f"# P8 Amendment 2: confirmation review of the two round-2 fixes ({dt.date.today().isoformat()})", "",
            f"Reviewer: {MODEL} through shared/llm.py (served model: {meta.get('model')}; provider {meta.get('provider')}; "
            f"generation {meta.get('id') or meta.get('generation_id')}). A model family other than openai (the round-1 and "
            f"round-2 reviewer) and the authors'; no part in the work. Prompt sha256 "
            f"{hashlib.sha256(prompt.encode()).hexdigest()[:16]}; files sent: {', '.join(p.name for p in files)} (blind "
            f"excerpts: the round-2 diff, the combined reading and its code, the floor paragraph and the code that writes "
            f"and reads the raw files, section 5, the frozen section 12; and the round-2 review).",
            f"Usage: {json.dumps(meta.get('usage'))}", "", "Bears on: p8-spacing-test", "", "---", ""]
    out.write_text("\n".join(head) + txt.strip() + "\n")
    print(out, json.dumps(meta.get("usage")))
main()
