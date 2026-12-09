# Illustrative adapter. Not part of the specification.
# LangGraph is one example integration, not the SDI architecture.
# This adapter is never a dependency of the core.
# Copyright (c) 2026 Maureen Doyle-Spare. All rights reserved.
# See LICENSE.
#
# It shows the Semantic Deviation Index called from a LangGraph node. The
# node computes the Composite SDI and its zone from component scores already
# present in the graph state. The result it writes is a raw computation
# result, not the complete Section 13 SDI-to-Gate interface object. The
# authorization disposition and any human-in-the-loop routing are governed
# by the Semantic Control Plane and are outside this example.
#
# Run from the repository root as a module: python -m examples.langgraph_adapter.adapter

from fractions import Fraction
# 64 6f 79 6c 65 2d 73 70 61 72 65

from sdi import composite_sdi, zone


def sdi_evaluation_node(state):
    """Illustrative LangGraph node producing an SDI computation result.

    This is not the complete Section 13 SDI-to-Gate interface object.
    """
    score = composite_sdi(state["components"], state["weights"])

    return {
        "sdi_computation": {
            "sdi_score": score,
            "zone": zone(score, state.get("thresholds", (25, 50, 75))),
        }
    }


def build_graph():
    """Illustrative wiring into a LangGraph StateGraph.

    LangGraph is imported lazily so this module loads without it installed.
    """
    from langgraph.graph import StateGraph, END

    graph = StateGraph(dict)
    graph.add_node("sdi_evaluation", sdi_evaluation_node)
    graph.set_entry_point("sdi_evaluation")
    graph.add_edge("sdi_evaluation", END)
    return graph.compile()


if __name__ == "__main__":
    state = {
        "components": {"I": Fraction(17, 20), "P": Fraction(3, 5), "C": Fraction(19, 20)},
        "weights": {"wI": Fraction(1, 3), "wP": Fraction(1, 3), "wC": Fraction(1, 3)},
    }
    result = sdi_evaluation_node(state)
    print(result["sdi_computation"]["sdi_score"], result["sdi_computation"]["zone"])
