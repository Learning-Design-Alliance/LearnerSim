"""The world.py defaults each identity test's pre-build comparison was written against, for the keys the final
calibration pass changed (D0029, D0032). An identity test compares the code at a switch's off setting with the code
before the switch; once the pass moved other defaults, "off" means those keys back at their earlier values too, so each
test sets them here before its identity leg (the maintainer approved updating the identity tests for this pass only).
"""
EARLIER = {
    # D0029
    "R401_SDF": 0, "SKIP_PAV": 0.6, "Q_RUN": 0.5, "SKIP_FORM": 0, "SKIP_K": 1.0, "SKIP_BASE": -3.5, "EFF_HALF": 10.0,
}


def set_earlier(M) -> None:
    """Set the earlier defaults on a loaded world module (the current one, never the pre-build copy)."""
    for k, v in EARLIER.items():
        assert hasattr(M, k), k
        setattr(M, k, type(getattr(M, k))(v))
