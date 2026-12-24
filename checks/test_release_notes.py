"""tools/release_notes.py: the GitHub release text comes from the right CHANGELOG.md entry, or it stops."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from release_notes import notes  # noqa: E402

LOG = """# Log

## Unreleased

(nothing yet)

## 1.2.10 (tagged v1.2.10)

Tenth patch.

## 1.2.1 (tagged v1.2.1)

First line
of the entry; its own DOI is [10.5281/zenodo.123](https://doi.org/10.5281/zenodo.123).

More.
"""


def refused(tag):
    try:
        notes(tag, LOG)
    except ValueError:
        return True
    return False


def test_entry_and_doi():
    t = notes("v1.2.1", LOG)
    assert t.startswith("First line of the entry;") and "https://doi.org/10.5281/zenodo.123\n" in t
    assert "Tenth" not in t and "More." not in t and "/blob/v1.2.1/CHANGELOG.md" in t


def test_longer_version_is_not_confused():
    t = notes("v1.2.10", LOG)
    assert t.startswith("Tenth patch.") and "Research release" not in t


def test_second_daily_version_is_not_confused():
    log = LOG.replace("## 1.2.10 (", "## 2026.12.27.1 (tagged v2026.12.27.1)\n\nSecond.\n\n"
                      "## 2026.12.27 (tagged v2026.12.27)\n\nFirst.\n\n## 1.2.10 (")
    assert notes("v2026.12.27.1", log).startswith("Second.") and notes("v2026.12.27", log).startswith("First.")


def test_refusals():
    assert refused("v1.3.0") and refused("1.2.1") and refused("v1.2") and refused("v1.2.1; echo")


def test_every_tagged_version_in_the_real_log():
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    for tag in ("v1.0.0", "v1.1.0", "v1.1.1", "v1.2.0"):
        assert notes(tag, log).strip()


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
    print("release notes: all checks pass")
