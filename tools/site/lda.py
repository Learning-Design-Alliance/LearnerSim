"""The LDA header and footer (lda_bar.py, shared with the reports and wiki sites) and the site's own menu, on the pages
build.py writes and the model explorer (tools/build_explorer.py). The menu's style is site/assets/lda.css."""
import hashlib, pathlib, re

import lda_bar

SITE = pathlib.Path(__file__).resolve().parents[2] / "site"

NAV = [("how-it-works.html", "How it works"), ("theory.html", "Theory of learning"), ("progress.html", "Progress"),
       ("methods.html", "Methods and results"), ("proofs.html", "Proofs"), ("glossary.html", "Glossary"),
       ("explorer.html", "Model explorer"), ("take-part.html", "Take part")]


def bar() -> str:
    return lda_bar.header("simulator", "index.html")


def menu(cur: str) -> str:
    return ('<nav class="sitenav" aria-label="LearnerSim site">\n' + "\n".join(
        f'  <a href="{f}"' + (' aria-current="page"' if f == cur else "") + f">{label}</a>" for f, label in NAV) + "\n</nav>")


def foot() -> str:
    return lda_bar.footer("simulator", "index.html", '<a href="https://lazuli.design">Lazuli</a>')


def versioned(page: str) -> str:
    """The page with ?v=<number made from the file's content> on every link to a script or stylesheet in assets/. Browsers keep those files
    for four hours, so without it a returning reader gets a new page with the old script. A six-digit number, because
    tools/namecheck.py takes a longer hex hash for a commit id."""
    return re.sub(r'((?:href|src)="(assets/[\w.-]+\.(?:css|js)))"',
                  lambda m: f'{m[1]}?v={int(hashlib.sha256((SITE / m[2]).read_bytes()).hexdigest(), 16) % 10**6:06d}"', page)
