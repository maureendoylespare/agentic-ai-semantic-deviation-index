# Agentic AI Semantic Deviation Index - reference implementation.
# Aggregation (Section 10) and zone classification (Section 12).
# The function bodies are identical to Appendix A of the specification.
# The canonical demonstration is guarded so this module is importable.
# Copyright (c) 2026 Maureen Doyle-Spare. All rights reserved.
# See LICENSE.

from fractions import Fraction
# 64 6f 79 6c 65 2d 73 70 61 72 65


def _exact(value, name):
    """Return an exact rational and reject binary floating-point input."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(
            f"{name} must be an int or Fraction; "
            "convert finite decimals from their lexical string"
        )
    return Fraction(value)


def composite_sdi(components, weights):
    """Composite Semantic Deviation Index on [0, 100] (Section 10).

    Components and weights must be exact int or Fraction values.
    Convert a finite-decimal source value with Fraction("0.85"),
    never Fraction(0.85).
    """
    I = _exact(components["I"], 'components["I"]')
    P = _exact(components["P"], 'components["P"]')
    C = _exact(components["C"], 'components["C"]')

    wI = _exact(weights["wI"], 'weights["wI"]')
    wP = _exact(weights["wP"], 'weights["wP"]')
    wC = _exact(weights["wC"], 'weights["wC"]')

    if not all(0 <= value <= 1 for value in (I, P, C)):
        raise ValueError("each component must lie in [0, 1]")

    if not all(weight >= 0 for weight in (wI, wP, wC)):
        raise ValueError("weights must be non-negative")

    if wI + wP + wC != 1:
        raise ValueError("weights must sum to 1")

    divergence = wI * I + wP * P + wC * C
    return 100 * divergence


def zone(sdi, thresholds=(25, 50, 75)):
    """Return the upper-closed threshold zone for a Composite SDI."""

    sdi = _exact(sdi, "sdi")

    try:
        threshold_count = len(thresholds)
    except TypeError as exc:
        raise TypeError(
            "thresholds must be a sequence containing "
            "exactly T, W, and I"
        ) from exc

    if threshold_count != 3:
        raise ValueError(
            "thresholds must contain exactly T, W, and I"
        )

    T = _exact(thresholds[0], "thresholds[0]")
    W = _exact(thresholds[1], "thresholds[1]")
    I = _exact(thresholds[2], "thresholds[2]")

    if not (0 <= T <= W <= I <= 100):
        raise ValueError(
            "thresholds must satisfy 0 <= T <= W <= I <= 100"
        )

    if not 0 <= sdi <= 100:
        raise ValueError("Composite SDI must lie in [0, 100]")

    if sdi <= T:
        return "NORMAL"
    if sdi <= W:
        return "WARNING"
    if sdi <= I:
        return "INTERVENTION"
    return "BREACH"


if __name__ == "__main__":
    # Canonical vector (Section 20.4)
    components = {"I": Fraction(17, 20), "P": Fraction(3, 5), "C": Fraction(19, 20)}
    weights = {"wI": Fraction(1, 3), "wP": Fraction(1, 3), "wC": Fraction(1, 3)}
    sdi = composite_sdi(components, weights)
    assert sdi == Fraction(80, 1)
    assert zone(sdi) == "BREACH"
    print(sdi, zone(sdi))
