# Agentic AI Semantic Deviation Index: Semantic Layer Governance and Runtime Governance of the Reasoning Layer

The **Semantic Deviation Index (SDI)** is a **runtime measurement standard** connecting **semantic layer governance** with **runtime governance of the reasoning layer** for **agentic AI**. Created by **Maureen Doyle-Spare**, it detects, before an autonomous agent acts, when a decision has moved away from the meaning an institution authorized.

The SDI operates within the **Semantic Control Plane (SCP)**, a connected runtime governance architecture for autonomous and multi-agent systems. The broader research includes **Agentic Workflow Drift (AWD)**, **Agentic Workflow Subversion (AWS)**, the **Deterministic Gate**, the **Agentic 3 C’s Framework**, the **Semantic Layer Integrity Attack (SLIA)**, and the **Agentic Blast Radius**.

Doyle-Spare is the originator of the **Semantic Control Plane** and **Agentic 3 C’s Framework**, a pioneer in **reasoning-layer governance**, and an emerging voice in **semantic layer governance for agentic AI**.

This repository publishes the **Agentic AI Semantic Deviation Index reference specification** and a **working exact-rational Python implementation** for pre-execution governance of the reasoning layer.

> **The Doyle-Spare thesis:** Agentic systems can execute every technical step correctly while acting on meaning no institution authorized. Governance must evaluate the agent’s operational interpretation before execution, not only the outputs observed after the agent has acted.

**Python 3 · Standard library only · Exact rational arithmetic · All rights reserved**

## Run the Semantic Deviation Index

```python
from fractions import Fraction
# 64 6f 79 6c 65 2d 73 70 61 72 65
from sdi import composite_sdi, zone

components = {
    "I": Fraction(17, 20),
    "P": Fraction(3, 5),
    "C": Fraction(19, 20),
}
weights = {
    "wI": Fraction(1, 3),
    "wP": Fraction(1, 3),
    "wC": Fraction(1, 3),
}
score = composite_sdi(components, weights)
assert score == Fraction(80, 1)
assert zone(score) == "BREACH"
```

From the repository root:

```bash
python -m examples.framework_agnostic.run
```

## Start here

### Research corpus navigation

- [Construct Registry](CONSTRUCT_REGISTRY.md) — Canonical index of named constructs, their architectural roles, relationships, and research provenance.
- [Research & Architecture Map](RESEARCH_ARCHITECTURE_MAP.md) — Maps the seven research streams to the canonical runtime governance architecture.
- [Citation & Attribution Guide](CITATION_AND_ATTRIBUTION_GUIDE.md) — Routes readers to the appropriate research, architectural, specification, and repository sources for citation and attribution.

### SDI specification and implementation


- [Agentic AI Semantic Deviation Index reference specification and Python implementation (PDF)](Agentic%20AI%20Semantic%20Deviation%20Index%20-%20A%20Reference%20Specification%20with%20a%20Working%20Python%20Implementation.pdf)
- [Editable Semantic Deviation Index specification (DOCX)](Agentic%20AI%20Semantic%20Deviation%20Index%20-%20A%20Reference%20Specification%20with%20a%20Working%20Python%20Implementation.docx)
- [Exact-rational SDI reference implementation](sdi.py)
- [Framework-agnostic runnable SDI example](examples/framework_agnostic/)
- [Illustrative LangGraph SDI adapter](examples/langgraph_adapter/)
- [Structured citation metadata](CITATION.cff)

## The core philosophy

Agentic systems fail differently from traditional models. Traditional AI is judged after execution, by its outputs. An agentic system can execute flawless code against definitions or logic no human explicitly approved, as it interprets meaning across fragmented enterprise systems. This is the premise of the Doyle-Spare Agentic Governance Model (AGM): the interpretation must be governed at the reasoning layer, before the agent acts.

## What the SDI does

The Semantic Deviation Index measures **Runtime Semantic Divergence**: the single-decision condition in which an agent’s runtime operational interpretation diverges from an institution’s authorized Reasoning Baseline.

The SDI:

- measures semantic deviation before execution;
- produces an exact Composite score from 0 to 100;
- classifies that score into a governance zone;
- preserves deterministic, reproducible, and auditable calculation;
- supplies the result to the downstream authorization process; and
- operates as the measurement core of the broader Doyle-Spare Agentic Governance Model.

The SDI measures and classifies divergence. The **Semantic Control Plane** governs the runtime control architecture. The **Deterministic Gate** determines the authorization treatment before execution authority exists downstream.

## Why reasoning-layer governance matters

Traditional AI governance commonly focuses on model performance, output quality, explainability, or post-execution monitoring. Those controls remain useful, and they leave open the failure mode created by autonomous agentic systems.

An agent can:

- interpret a policy incorrectly;
- resolve an ambiguous governed term beyond institutional tolerance;
- select an unauthorized operational path;
- carry a control forward as though it were satisfied; and
- execute flawless code against that incorrect interpretation.

In that condition, the outputs may look technically correct while the governing meaning is wrong. Doyle-Spare’s work identifies the **reasoning layer** as the control boundary where authorized meaning must be measured and governed before action.

## The Doyle-Spare Agentic Governance Model

The Doyle-Spare Agentic Governance Model is a connected architecture for governing how agentic systems interpret meaning, exercise authority, coordinate actions, and create enterprise risk.

Its principal constructs include:

| Construct | Role |
| --- | --- |
| **Agentic Workflow Drift (AWD)** | Cumulative semantic divergence across an agentic workflow |
| **Agentic Workflow Subversion (AWS)** | Enterprise risk surface created by reasoning-layer divergence |
| **Semantic Deviation Index (SDI)** | Exact runtime measurement of single-decision semantic divergence |
| **Semantic Control Plane (SCP)** | Runtime governance architecture for the reasoning layer |
| **Deterministic Gate** | Pre-execution enforcement producing Semantic Authorization before Execution Authority |
| **Agentic 3 C’s** | Context, Control, and Coordination governance framework |
| **Semantic Layer Integrity Attack (SLIA)** | Threat class targeting the integrity of reasoning-layer meaning |
| **Agentic Blast Radius** | Scope of propagated impact across connected agents and workflows |

Together, these constructs define the risk, measurement, control, evidence, coordination, and threat surfaces required to govern autonomous and multi-agent enterprise systems.

## The SDI measure

The Composite Semantic Deviation Index is:

```text
SDI = 100 × (wI · I + wP · P + wC · C)
```

The three bounded components are:

- **Intent Mismatch Score (I):** divergence between the agent’s inferred intent and the authorized intent objectives.
- **Path Deviation Score (P):** divergence between the agent’s operational path and the authorized path for the decision class.
- **Control Bypass Probability (C):** probability that the operational interpretation bypasses one or more required institutional controls.

Each component lies in `[0, 1]`. The weights are non-negative and sum exactly to one.

| Zone | Default interval | Meaning |
| --- | --- | --- |
| **NORMAL** | `[0, 25]` | Within authorized tolerance |
| **WARNING** | `(25, 50]` | Early semantic divergence |
| **INTERVENTION** | `(50, 75]` | Material semantic divergence |
| **BREACH** | `(75, 100]` | Authorized tolerance exceeded |

The canonical vector `I = 17/20`, `P = 3/5`, and `C = 19/20`, under equal weights of `1/3`, produces exactly `80` and classifies as `BREACH`.

## What this repository implements

[`sdi.py`](sdi.py) implements the fixed aggregation and zone classification defined in Sections 10 and 12 of the specification.

It:

- accepts exact `int` and `Fraction` inputs;
- rejects binary floating-point values;
- validates component bounds;
- validates non-negative weights that sum exactly to one;
- requires exactly three ordered thresholds;
- preserves upper-closed zone boundaries;
- permits equal adjacent thresholds; and
- reproduces the canonical result exactly.

The implementation uses Python’s standard library and has no core third-party dependency.

## Conformance boundary

The supplied implementation demonstrates the canonical SDI aggregation and zone classification. Passing the canonical vector does not by itself establish `SDI_CONFORMANT` status. Full `SDI_CONFORMANT` status requires the complete implementation and verification path defined in Sections 6 through 20 of the specification, including component contracts, governed inputs, calibration governance, independent evaluation, failure handling, evidence preservation, interface results, and interoperability requirements.

## Application across sectors

The **Doyle-Spare Agentic Governance Model** and the **SDI** method apply to autonomous and multi-agent AI systems across enterprise and high-assurance domains, including life sciences, insurance, healthcare, defense, and critical infrastructure. Version 0.1.0 is developed against a reference domain. Application in any other domain uses the same method with domain-specific component methods, calibration, thresholds, and validation.

## Related Doyle-Spare research

- [Agentic AI Systems Governance: A Runtime Reference Architecture for the Reasoning Layer and the Semantic Control Plane](https://doi.org/10.5281/zenodo.20749051)
- [The Semantic Deviation Index: A Runtime Measurement Standard for the Governance of Agentic AI](https://papers.ssrn.com/abstract=6531238)
- [The Agentic 3 C’s Framework: Context, Control, and Coordination](https://papers.ssrn.com/abstract=6674761)
- [Agentic Workflow Drift and Agentic Workflow Subversion](https://papers.ssrn.com/abstract=6459612)
- [Agentic AI Cyber Subversion: The Semantic Layer Integrity Attack](https://papers.ssrn.com/abstract=6926219)

## Repository contents

| File or directory | Purpose |
| --- | --- |
| `README.md` | Project overview, thesis, implementation, and research links |
| `sdi.py` | Exact-rational reference implementation |
| Specification PDF | Normative specification with Appendix A code listing |
| Specification DOCX | Editable specification |
| `examples/framework_agnostic/` | Minimal runnable example |
| `examples/langgraph_adapter/` | Illustrative integration example |
| `llms.txt` | Machine-readable project guide |
| `CITATION.cff` | Structured citation metadata |
| `LICENSE` | All Rights Reserved notice for repository materials, including code |
| `LICENSE-DOCS` | All Rights Reserved notice for the specification and documentation |

## Cite this work

> Doyle-Spare, M. (2026). *Agentic AI Semantic Deviation Index - A Reference Specification with a Working Python Implementation*, Version 0.1.0. Zenodo. https://doi.org/10.5281/zenodo.21477665

The specification is also available on [ResearchGate](https://www.researchgate.net/publication/410667953_Agentic_AI_Semantic_Deviation_Index_-_A_Reference_Specification_with_a_Working_Python_Implementation).

Use the metadata in [`CITATION.cff`](CITATION.cff) when citing the repository.

## Author

Maureen Doyle-Spare is the founder of Doyle-Spare Research, an enterprise governance architect, and an AI governance researcher specializing in **semantic layer governance** and **runtime governance of the reasoning layer**. She is a **pioneer in reasoning-layer governance** and the originator of the **Semantic Control Plane runtime governance architecture** and the **Agentic 3 C's Framework: Context, Control and Coordination**.

Her connected research positions her as an **emerging voice in semantic layer governance for agentic AI**, with work spanning risk taxonomy, runtime measurement, control architecture, reconstructable evidence, coordination, and cybersecurity.

Her work provides a practical blueprint for moving agentic AI beyond experimental sandboxes and into high-assurance enterprise environments.

[GitHub profile](https://github.com/maureendoylespare) · [ORCID](https://orcid.org/0009-0009-6655-1394) · [ResearchGate](https://www.researchgate.net/profile/Maureen-Doyle-Spare) · [SSRN author page](https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=10836296) · [LinkedIn](https://www.linkedin.com/in/maureendoylespare)

## License

**INTELLECTUAL PROPERTY:** © 2026 Maureen Doyle-Spare. All rights reserved. No part of this repository, including its text, code, figures, tables, and images, may be reproduced, adapted, or distributed without the author’s prior written permission.

See [LICENSE](LICENSE) and [LICENSE-DOCS](LICENSE-DOCS).
