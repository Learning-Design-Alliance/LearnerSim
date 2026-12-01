# D0040 The author adds the band-review label once a band review is linked

Recorded 1 Dec 2026. Decided by the maintainer (David), 1 Dec 2026: "I don't know why labels need my review."

D0028 requires a band review for any pull request that edits a band, a target's band or role, a fast target, a plant or
a stored reference, and the `band-review` label as the statement that the review exists. It had the maintainer add the
label. From this record the pull request's author adds it, once the review is linked from the pull request. The review
itself is still required; what changes is who states that it is there. The check (`tools/check_band_review.py`) is
unchanged: it reads the label, as before.
