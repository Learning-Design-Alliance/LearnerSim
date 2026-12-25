"""Build the LearnerSim site's hand-written pages (site/*.html except explorer.html) from the fragments in src/,
the theory entries (theory_gen.py), the Progress page (progress_gen.py) and the glossary (glossary_data.py), with one
nav and one footer. [[id|text]] in any fragment becomes a link to that glossary term; an unknown id stops the build.
{{name}} in the home page is filled from progress_gen.home_figures(), so its dated figures match the Progress page; an
unknown name stops the build.

    python3 tools/site/build.py           fetch the open issues into issues.json, then write the pages into site/
    python3 tools/site/build.py --offline write the pages from the committed issues.json
    python3 tools/site/build.py --check   exit 1 if a committed page differs from a fresh build (never fetches)

The issue counts on the Progress page come from issues.json, a committed snapshot, so a check is deterministic. A
build refreshes it with the GitHub REST API (`gh api`); if that fails, the build says so and keeps the snapshot.
"""
import sys, re, json, pathlib, subprocess, datetime
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
CHECK = "--check" in sys.argv[1:]
OFFLINE = CHECK or "--offline" in sys.argv[1:]


def fetch_issues():
    try:
        out = subprocess.run(["gh", "api", "-X", "GET", "--paginate",
                              "repos/Learning-Design-Alliance/LearnerSim/issues?state=open&per_page=100",
                              "--jq", ".[] | select(.pull_request | not) | [.number, [.labels[].name]]"],
                             capture_output=True, text=True, timeout=120, check=True).stdout
    except (OSError, subprocess.SubprocessError) as e:
        print(f"issues not fetched ({type(e).__name__}); keeping tools/site/issues.json")
        return
    rows = sorted((json.loads(l) for l in out.splitlines() if l.strip()), key=lambda r: r[0])
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (HERE / "issues.json").write_text(json.dumps({"fetched_at": now, "issues": rows}, indent=0) + "\n")
    print(f"fetched {len(rows)} open issues into tools/site/issues.json")


if not OFFLINE:
    fetch_issues()
from glossary_data import GROUPS, IDS
from theory_gen import theory_html
from progress_gen import progress_html, home_figures
import lda
SRC = pathlib.Path(__file__).parent / "src"
OUT = pathlib.Path(__file__).resolve().parent.parent.parent / "site"
REPO = "https://github.com/Learning-Design-Alliance/LearnerSim"
REPORT = "https://github.com/Learning-Design-Alliance/learning-research-reports/tree/main/learning-model-2026/1.2.0"
NOT_IN_NAV = {"all-components.html"}  # briefs are linked from the page that introduces them
PAGES = [
    ("index.html", "LearnerSim", "LearnerSim: an open simulator of learning",
     "LearnerSim is an open simulator of learning, a wind tunnel for learning designs: simulated learners whose knowledge, memory, motivation, behavior and observed answers follow explicit, sourced equations. This first version covers school mathematics at ages 8 to 11."),
    ("how-it-works.html", "How it works", "How LearnerSim works",
     "Follow one simulated learner through a task, a test and an estimate, step by step, with the process models behind each part."),
    ("theory.html", "Theory of learning", "LearnerSim's theory of learning",
     "The theory of learning behind LearnerSim: what each process model claims, the research behind it, the rival explanations recorded against it, and what is open."),
    ("progress.html", "Progress", "LearnerSim progress",
     "Where LearnerSim stands now, beside version 1.2.0: how far each process model, target and setting has been checked, the search for settings, rivals, datasets used and held out, and what is needed next."),
    ("methods.html", "Methods and results", "How LearnerSim was built and tested, and what it found",
     "How LearnerSim was built and tested, and what release 1.2.0 found: published targets, calibration, known answers, test flights on real tutor data, mastery claims, and what the records a tutor keeps can and cannot tell apart."),
    ("proofs.html", "Proofs", "What is proved about LearnerSim's mastery claims",
     "What machine-checked proofs in Lean show about mastery claims, under which conditions, what each condition needs checked, and what the proofs do not show."),
    ("glossary.html", "Glossary", "LearnerSim glossary",
     "Plain-language definitions of the terms used on the LearnerSim site, with technical notes."),
    ("explorer.html", "Model explorer", None, None),
    ("all-components.html", "When every part must be passed", "When every part must be passed: a brief",
     "Why requiring a learner to pass every part of a competency is usually a poor rule, what the proofs and the research show, and what to use instead."),
    ("take-part.html", "Take part", "Take part in LearnerSim",
     "How to question LearnerSim's theory, propose a rival explanation, bring a source, a target or a dataset, or report a correction."),
]
assert lda.NAV == [(f, label) for f, label, *_ in PAGES if f != "index.html" and f not in NOT_IN_NAV], "lda.NAV and PAGES differ"
FOOT = f'''<footer class="site">
  <p>LearnerSim is an open simulator of learning, developed in the public repository
    <a href="{REPO}">LearnerSim on GitHub</a>. Its code is under the MIT License; its text, records and documentation
    are under the Creative Commons Attribution 4.0 International license (CC BY 4.0).</p>
  <p>Version 1.2.0 is reported in the research release <a href="{REPORT}"><cite>An Open, Bottom-Up Simulator of Learning</cite></a>
    (Porcaro, 2026; DOI 10.5281/zenodo.25579774). Every number on these pages is copied from that release, except the figures marked "now", on the
    home page and the <a href="progress.html">Progress</a> page, which are dated and move on between releases, and on
    the <a href="proofs.html">Proofs</a> page and the brief <a href="all-components.html">When every part must be
    passed</a>, which name their own sources. Where this site and the release differ, the release is the authority. Terms are defined in the <a href="glossary.html">glossary</a>.</p>
</footer>'''
def page(f, title, desc, body):
    url = "https://sim.learningdesignalliance.org/" + ("" if f == "index.html" else f)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LearnerSim">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://sim.learningdesignalliance.org/assets/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="LearnerSim: an open simulator of learning. How people learn, written as explicit, testable processes, each with its evidence and its rivals.">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baskervville:ital@0;1&family=DM+Mono&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap">
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="assets/lda-bar.css">
<link rel="stylesheet" href="assets/lda.css">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<script src="assets/site.js"></script>
<script src="assets/lda-bar.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
{lda.bar()}
<div class="wrap">
{lda.menu(f)}
<main id="main">
{body.strip()}
</main>
{FOOT}
</div>
{lda.foot()}
</body>
</html>
'''
def terms(html, fname):
    def rep(m):
        tid, text = m.group(1), m.group(2)
        if tid not in IDS:
            sys.exit(f"{fname}: unknown glossary term {tid}")
        href = f"#{tid}" if fname == "glossary.html" else f"glossary.html#{tid}"
        return f'<a class="term" href="{href}">{text}</a>'
    return re.sub(r"\[\[([a-z0-9-]+)\|(.+?)\]\]", rep, html)

def released_version():
    """The newest released version: the first numbered entry of CHANGELOG.md."""
    m = re.search(r"^## (\d+\.\d+\.\d+)\b", (OUT.parent / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else sys.exit("build: CHANGELOG.md has no numbered version")

def figures(html):
    figs = {**home_figures(), "version": released_version()}
    def rep(m):
        if m.group(1) not in figs:
            sys.exit(f"index.html: unknown figure {m.group(1)}")
        return figs[m.group(1)]
    return re.sub(r"\{\{([a-z0-9_]+)\}\}", rep, html)

def glossary():
    out = ['<h1>Glossary</h1>',
           '<p class="lede">The terms used on this site, in plain words first. Where a term has a more exact technical '
           'meaning, a note follows for researchers and engineers.</p>',
           '<ul class="toc">' + "".join(f'<li><a href="#g-{i}">{name}</a></li>' for i, (name, _) in enumerate(GROUPS)) + '</ul>']
    for i, (name, items) in enumerate(GROUPS):
        out.append(f'<section aria-labelledby="g-{i}"><h2 id="g-{i}">{name}</h2><dl class="glossary">')
        for tid, term, plain, tech in items:
            t = f'<dd class="tech"><span class="tag">For researchers and engineers</span> {tech}</dd>' if tech else ""
            out.append(f'<dt id="{tid}">{term}</dt><dd>{plain}</dd>{t}')
        out.append('</dl></section>')
    return "\n".join(out)

stale = []
for f, label, title, desc in PAGES:
    if title is None:
        continue
    if f == "glossary.html":
        body = glossary()
    elif f == "theory.html":
        body = theory_html()
    elif f == "progress.html":
        body = progress_html()
    else:
        src = SRC / f
        if not src.exists():
            print("missing", src); continue
        body = src.read_text()
    if f == "index.html":
        body = figures(body)
    out = lda.versioned(page(f, title, desc, terms(body, f)))
    if "[[" in out or "{{" in out:
        sys.exit(f"{f}: unconverted [[ or {{{{ macro")
    if CHECK:
        if not (OUT / f).exists() or (OUT / f).read_text() != out:
            stale.append(f)
        continue
    (OUT / f).write_text(out)
    print(f"wrote site/{f} ({len(out.encode())} bytes)")
# status.html moved into progress.html (Dec 2026); the stub keeps old links, anchors included (#s-<id> is unchanged)
REDIRECT = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to Progress</title>
<meta name="robots" content="noindex">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://sim.learningdesignalliance.org/progress.html">
<meta http-equiv="refresh" content="0; url=progress.html">
<script>location.replace("progress.html" + location.hash);</script>
</head>
<body>
<p>The status page is now part of <a href="progress.html">Progress</a>.</p>
</body>
</html>
'''
if CHECK:
    if not (OUT / "status.html").exists() or (OUT / "status.html").read_text() != REDIRECT:
        stale.append("status.html")
else:
    (OUT / "status.html").write_text(REDIRECT)
    print("wrote site/status.html (redirect to progress.html)")
if CHECK:
    if stale:
        sys.exit("differ from a fresh build: " + ", ".join(stale) + "; run python3 tools/site/build.py")
    print("site pages match a fresh build")
