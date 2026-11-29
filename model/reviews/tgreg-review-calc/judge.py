"""Send the targets-registration review packets to two outside judges through shared.llm (adversary.py's excerpt form;
PROCESS 46, 48). Blind: the prompts carry no finding of the Claude reviewer's and no model output for the targets.
Writes <packet>.<model>.md (verbatim reply), .meta.json and <packet>.prompt.txt.
    python3 judge.py packets.json [--preflight] [packet ...]"""
import json, sys, threading
from pathlib import Path
HERE = Path(__file__).resolve().parent
WM = HERE.parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
ROOT = layout.repo(WM)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(WM))
from shared import llm
import adversary
MODELS = ["openai/gpt-6-sol", "deepseek/deepseek-v4-pro-0813"]
PROV = lambda m: "DigitalOcean" if m.startswith("deepseek") else True
MAXTOK = 48000
PROMPT = """You are an independent reviewer of a registration for a scientific simulation of school learners: the text
and code fixed BEFORE a counted run, which decide what that run may show. You are one of two outside judges from
different model families; a third reviewer reads the same material. Your job is to find where the registration or its
code, as written, breaks a stated property, or leaves a rule open that could be decided after a counted number is seen.
Be concrete (file, line or section, expression, and a case that shows it). Do not praise. For each finding give:
severity (BLOCKING = a stated property is broken and you can show the case; MAJOR; MINOR), the property, the evidence,
and a fix in one line. Where a property holds, say so in one line with the reason. You are not shown any model output
for the targets, on purpose. Plain language, under 1,400 words.

AREA: {area}

PROPERTIES TO CHECK:
{props}

EXCERPTS:
{excerpts}
"""


def run_packet(name, area, props, specs, models=MODELS):
    text = PROMPT.format(area=area, props=props, excerpts="\n\n".join(adversary.excerpt(s) for s in specs))
    (HERE / f"{name}.prompt.txt").write_text(text)

    def one(m):
        meta = {}
        rep = llm.call(m, text, seed=0, max_tokens=MAXTOK, temperature=0.2, meta=meta, cache=HERE / "cache",
                       attempts=4, provider=PROV(m), rate_limit_budget=600)
        tag = m.split("/")[1]
        (HERE / f"{name}.{tag}.md").write_text(rep or "(no reply)")
        (HERE / f"{name}.{tag}.meta.json").write_text(json.dumps({k: v for k, v in meta.items() if k != "request"}, indent=1, default=str))
        print(name, m, meta.get("served_model") or meta.get("model"), meta.get("provider"), (meta.get("usage") or {}).get("cost"),
              len(rep or ""), flush=True)
    ts = [threading.Thread(target=one, args=(m,)) for m in models]
    [t.start() for t in ts]; [t.join() for t in ts]


if __name__ == "__main__":
    llm.load_key()
    a = sys.argv[1:]
    if "--preflight" in a:
        for m in MODELS:
            r = llm.preflight(m, provider=PROV(m))
            print(m, "OK" if not r else "NOT READY: " + r, flush=True)
        sys.exit(0)
    packets = json.loads(Path(a[0]).read_text())
    only = a[1:] or list(packets)
    ths = [threading.Thread(target=run_packet, args=(k, packets[k]["area"], packets[k]["props"], packets[k]["specs"])) for k in only]
    [t.start() for t in ths]; [t.join() for t in ths]
