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


# D0076 (16 Dec 2026): V8E_PHI_U .975 -> .976, the source's value rounded once. The identity tests whose pre-switch
# code predates it (MNEMONIC, ANX_DEMAND, ATL_GROWTH, POS_DRIFT) compare at .975, so "off" means the switch's own
# change only, as for D0029 above.
BEFORE_D0076 = {"V8E_PHI_U": 0.975}


def set_before_d0076(M) -> None:
    """Set V8E_PHI_U back to its value before D0076 on a loaded world module (the current one, never the pre copy)."""
    for k, v in BEFORE_D0076.items():
        assert hasattr(M, k), k
        setattr(M, k, type(getattr(M, k))(v))


# D0085 (23 Dec 2026): six base values moved to the nearest edge of their sources' ranges. The identity tests whose
# pre-switch code predates it compare at the earlier values, as for D0029 and D0076 above.
BEFORE_D0085 = {"GAMMA_R": 0.5, "G_STAB": 3.0, "PROF0": 0.6, "SOC_SD": 0.7, "STATE_SD": 0.45, "TAKEOVER": 0.12}


def set_before_d0085(M) -> None:
    """Set the six back to their values before D0085 on a loaded world module (the current one, never the pre copy)."""
    for k, v in BEFORE_D0085.items():
        assert hasattr(M, k), k
        setattr(M, k, v)


def take_d0085(pre, now) -> None:
    """The other way round: give a pre-switch module today's six values, where its test compares at today's defaults."""
    for k in BEFORE_D0085:
        assert hasattr(pre, k), k
        setattr(pre, k, getattr(now, k))


# D0087 (23 Dec 2026): FAM_HALF_X 3 -> 1. An identity test whose pre-switch code predates it gives that code today's
# value, so the two are compared on the release base as it ships and differ only by the switch under test.
BEFORE_D0087 = {"FAM_HALF_X": 3.0}


def take_d0087(pre, now) -> None:
    """Give a pre-switch module (never the current one) today's FAM_HALF_X. It must hold the value before D0087."""
    for k, v in BEFORE_D0087.items():
        assert getattr(pre, k) == v, (k, getattr(pre, k))
        setattr(pre, k, getattr(now, k))
