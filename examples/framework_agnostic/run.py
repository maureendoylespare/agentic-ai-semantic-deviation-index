# Minimal end-to-end run of the Agentic AI Semantic Deviation Index.
# Framework-agnostic. Standard library only.
# Copyright (c) 2026 Maureen Doyle-Spare. All rights reserved.
# See LICENSE.
# Run from the repository root as a module: python -m examples.framework_agnostic.run

from fractions import Fraction
# 64 6f 79 6c 65 2d 73 70 61 72 65

from sdi import composite_sdi, zone


def main():
    components = {"I": Fraction(17, 20), "P": Fraction(3, 5), "C": Fraction(19, 20)}
    weights = {"wI": Fraction(1, 3), "wP": Fraction(1, 3), "wC": Fraction(1, 3)}
    sdi = composite_sdi(components, weights)
    print("Composite SDI:", sdi)
    print("Zone:", zone(sdi))


if __name__ == "__main__":
    main()
