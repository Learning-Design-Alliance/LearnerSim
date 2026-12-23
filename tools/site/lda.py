"""The Learning Design Alliance's top bar and footer, and the site's own menu, shared by the pages build.py writes and
the model explorer (tools/build_explorer.py). The bar and footer follow reports.learningdesignalliance.org; their style
is site/assets/lda.css. Change them here and there together."""
REPO = "https://github.com/Learning-Design-Alliance/LearnerSim"
HOME = "https://www.learningdesignalliance.org"
MARK = """<svg aria-hidden="true" focusable="false" width="157" height="68" viewBox="35 40 157 68" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M156.697 100C157.088 100 157.444 100.228 157.606 100.584L160.353 106.584C160.655 107.246 160.171 108 159.442 108H139.303C138.912 108 138.556 107.772 138.394 107.416L135.648 101.416C135.345 100.754 135.829 100 136.558 100H156.697ZM53.4473 40C54.4823 40.0001 54.9531 40.3765 54.9531 41.0352C54.9531 41.694 54.6705 41.9767 54.0117 42.4473L51.0938 44.6113C50.0585 45.3643 49.9648 45.6474 49.9648 47.1533V97.7881H69.0703C73.8702 97.7881 75.2818 96.9407 77.1641 93.835L79.7998 89.5996C80.1365 89.0104 80.3981 88.6483 80.9883 88.5781V47.1533C80.9883 45.6474 80.8937 45.3643 79.8584 44.6113L76.9414 42.4473C76.2826 41.9767 76 41.694 76 41.0352C76.0001 40.3764 76.4706 40 77.5059 40H103.671C122.871 40.0002 136.235 53.0826 136.235 72C136.235 90.9174 122.871 104 103.671 104H36.5059C35.4708 104 35.0002 103.623 35 102.965C35 102.306 35.2826 102.023 35.9414 101.553L38.8584 99.3877C39.8937 98.6348 39.9883 98.3526 39.9883 96.8467V47.1533C39.9883 45.6474 39.8937 45.3643 38.8584 44.6113L35.9414 42.4473C35.2826 41.9767 35 41.694 35 41.0352C35.0001 40.3764 35.4707 40 36.5059 40H53.4473ZM145.312 40C146.169 40 146.456 40.2792 146.885 41.1855L176.27 102.536C176.77 103.512 176.127 104 175.197 104H167.619C166.69 104 166.475 103.651 166.046 102.814L136.589 41.4639C136.16 40.5577 136.733 40 137.662 40H145.312ZM160.867 40C161.725 40 162.011 40.2792 162.44 41.1855L191.825 102.536C192.326 103.512 191.682 104 190.753 104H183.175C182.245 104 182.031 103.651 181.602 102.814L152.145 41.4639C151.716 40.5577 152.288 40 153.218 40H160.867ZM90.9648 97.9766H100.847C115.058 97.9766 125.694 90.0704 125.694 72C125.694 53.9295 115.058 46.0234 100.847 46.0234H90.9648V97.9766Z" fill="currentColor"/>
</svg>"""
NAV = [("how-it-works.html", "How it works"), ("theory.html", "Theory of learning"), ("progress.html", "Progress"),
       ("methods.html", "Methods and results"), ("proofs.html", "Proofs"), ("glossary.html", "Glossary"),
       ("explorer.html", "Model explorer"), ("take-part.html", "Take part")]
OUT = ' <span aria-hidden="true">↗</span>'


def bar(cur: str) -> str:
    here = ' aria-current="page"' if cur == "index.html" else ""
    return (f'<nav class="lda-top" aria-label="Learning Design Alliance sites">\n'
            f'  <span class="l"><a href="index.html"{here}>LearnerSim</a></span>\n'
            f'  <a class="mark" href="{HOME}" aria-label="Learning Design Alliance">{MARK}</a>\n'
            f'  <span class="r"><a href="https://reports.learningdesignalliance.org">Reports{OUT}</a>'
            f'<a href="https://wiki.learningdesignalliance.org">Wiki{OUT}</a><a href="{REPO}">GitHub{OUT}</a></span>\n</nav>')


def menu(cur: str, theme: bool = True) -> str:
    def a(f, label, cls=""):
        return f'  <a{cls} href="{f}"' + (' aria-current="page"' if f == cur else "") + f">{label}</a>"
    button = ('\n  <button type="button" class="theme-btn" id="theme-btn" aria-pressed="false" hidden>Dark theme</button>'
              if theme else "")
    return ('<nav class="sitenav" aria-label="LearnerSim site">\n' + a("index.html", "LearnerSim", ' class="home"') + "\n"
            + "\n".join(a(f, label) for f, label in NAV) + button + "\n</nav>")


def foot() -> str:
    return (f'<footer class="lda-foot"><nav aria-label="Learning Design Alliance"><a class="mark" href="{HOME}" '
            f'aria-label="Learning Design Alliance">{MARK}</a><a href="{HOME}">Learning Design Alliance</a>'
            '<a href="https://reports.learningdesignalliance.org">Research reports</a><a href="index.html">Simulator</a>'
            '<a href="https://wiki.learningdesignalliance.org">Wiki</a></nav></footer>')
