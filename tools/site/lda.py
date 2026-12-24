"""The LDA header and footer (lda_bar.py, shared with the reports and wiki sites) and the site's own menu, on the pages
build.py writes and the model explorer (tools/build_explorer.py). The menu's style is site/assets/lda.css."""
import lda_bar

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
