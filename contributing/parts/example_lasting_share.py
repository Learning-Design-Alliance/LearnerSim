"""A part for the simulator, as one small file. Copy it, rename it, and change it into yours.

THE IDEA (plain words, for a reader who does not code)
  The model says that memory for a question goes on fading for as long as the question is not seen. This part says that a
  share of it never fades.

WHERE IT COMES FROM
  Bahrick, H. P. (1984). Semantic memory content in permastore: Fifty years of memory for Spanish learned in school.
  Journal of Experimental Psychology: General, 113(1), 1-29. https://doi.org/10.1037/0096-3445.113.1.1

Put it into the simulator and see what changes:

    python3 tools/try_part.py contributing/parts/example_lasting_share.py
"""

ABOUT = {
    "name": "A share of memory for a question never fades",
    "part": "question-memory",                       # the sheet: contributing/parts/sheets/question-memory.yaml
    "added_by": "maintainers",                       # your GitHub name, or "anonymous"
    "sources": ["10.1037/0096-3445.113.1.1"],        # DOIs, or "NONE", which is an honest answer
    "measure": "the same questions asked again after several waits, some of them longer than a year",
}
OFF = 0.0           # at this size the part IS the model's own
ON = 0.3            # the size to try
SIZES = (0.0, 1.0)  # the smallest and largest size that make sense


def part(present, strength, days, size):
    """What the sheet lists under 'takes', and the size of your setting. Each is one number for every question asked about,
    all at once, so write np.where(...) where you would write 'if'. `present` is what the model's own part gives."""
    return size + (1 - size) * present
