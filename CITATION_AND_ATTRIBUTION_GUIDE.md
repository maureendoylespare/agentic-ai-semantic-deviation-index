# Citation & Attribution Guide

**Doyle-Spare Agentic AI Governance Research Corpus**\
**Version:** 0.1 \| **Date:** August 2026\
**Status:** Human-readable citation, attribution, and provenance guide

## What this is

This guide provides a single human-readable citation and attribution
layer for the Doyle-Spare agentic AI governance research corpus and the
GitHub materials that implement or map portions of that research.

It does **not** replace citation instructions in an individual paper,
DOI or SSRN record, `CITATION.cff`, or the SDI Reference Specification.
It tells readers **which source should be cited for which type of
claim** while preserving the distinction among originating research
contributions, the integrated canonical architecture, the SDI technical
specification and implementation, later cyber/economic/domain
extensions, and repository navigation artifacts.

## Why it exists

The program spans seven research streams, seven executive briefs, an
integrated Semantic Control Plane capstone, and an SDI Reference
Specification with working code. A reader may encounter a construct
through GitHub rather than the publication in which it was developed.

This guide therefore provides:

1.  **Citation routing** --- which research source to cite for a
    contribution.
2.  **Authority routing** --- when the canonical SCP capstone should
    also be cited.
3.  **Repository attribution** --- how to cite the SDI
    specification/code and how to use the corpus-navigation artifacts
    without treating them as originating research.

# I. Citation principles

### 1. Cite the contribution, not merely the repository

Use AWD/AWS for its risk taxonomy; SDI for the measurement construct;
Agentic 3 C's for Context, Control, and Coordination; SLIA for the cyber
threat class; Token Economics for its economic constructs; and Life
Sciences AWD/AWS for the GxP application.

### 2. Cite the capstone for integrated architectural claims

The Semantic Control Plane capstone is the canonical authority for
integrated architecture. Where useful, cite both the originating paper
and capstone: the first for provenance and the second for canonical
architectural placement.

### 3. Cite the SDI Reference Specification for implementation and conformance

Use the specification for machine-readable SDI behavior, exact-rational
implementation requirements, specification terminology, threshold-zone
representation, evidence/conformance requirements within its scope, and
the reference implementation.

### 4. Executive briefs are explanatory surfaces

Prefer the underlying research paper or specification for scholarly and
technical claims. Cite a brief when the brief itself is being discussed,
quoted, reproduced, or referenced.

### 5. Navigation artifacts do not establish research priority

`CONSTRUCT_REGISTRY.md` and `RESEARCH_ARCHITECTURE_MAP.md` organize the
corpus. Follow their provenance routes to the underlying research for
substantive citation.

# II. Citation routing

  --------------------------------------------------------------------------
  Topic / contribution    Primary source          Also cite SCP Capstone
                                                  when...
  ----------------------- ----------------------- --------------------------
  Agentic Workflow Drift  AWD/AWS paper           discussing integrated
                                                  architectural placement

  Agentic Workflow        AWD/AWS paper           discussing propagation,
  Subversion                                      containment, or SCP
                                                  relationships

  Reasoning-layer risk    AWD/AWS paper           presenting it inside the
  taxonomy                                        integrated architecture

  Semantic Deviation      SDI paper               discussing canonical
  Index                                           architectural placement

  SDI implementation /    SDI Reference           broader SCP architecture
  conformance             Specification           is material

  Agentic 3 C's           Agentic 3 C's paper     discussing SCP
                                                  operationalization

  Context / Control /     Agentic 3 C's paper     architectural realization
  Coordination                                    is material

  Semantic Control Plane  SCP Capstone            always the primary
                                                  integrated source

  Operational             SCP Capstone            ---
  Interpretation                                  

  Reasoning Baseline      SCP Capstone            ---

  Runtime Semantic State  SCP Capstone            ---

  Runtime Semantic        SCP Capstone            SDI paper/spec may
  Divergence                                      additionally be relevant

  Deterministic Gate      SCP Capstone            SDI spec may be relevant
                                                  for interface constraints

  Semantic Authorization  SCP Capstone            SDI spec may be relevant
                                                  for implementation
                                                  terminology

  Authorization Emission  SCP Capstone            ---

  Execution Authority     SCP Capstone            ---

  RGAT                    SCP Capstone            ---

  RSSR                    SCP Capstone            ---

  Semantic Audit Trail    SCP Capstone            ---

  Agentic Blast Radius    Originating corpus +    containment/coordination
                          SCP as applicable       architecture is discussed

  Semantic Layer          SLIA paper              relating the threat to SCP
  Integrity Attack                                runtime governance

  Preventable Computation Token Economics         the SCP checkpoint/control
                                                  is material

  Governance Cost Stack   Token Economics         ---

  Economic Blast Radius   Token Economics         relating it to Agentic
                                                  Blast Radius

  Externalized            Token Economics         SCP supply of governed
  Institutional Knowledge                         meaning is material

  Governed Semantic Reuse Token Economics         runtime authorization
                                                  conditions are material

  Token Liability         Token Economics         ---

  GxP application of      Life Sciences AWD/AWS   canonical architecture is
  AWD/AWS                                         also described

  Runtime Operational     Life Sciences AWD/AWS   broader cross-industry
  Interpretation as GxP                           architecture is claimed
  gap                                             
  --------------------------------------------------------------------------

# III. Canonical architectural citation

For integrated architectural claims:

**Doyle-Spare, M. (2026). *Agentic AI Systems Governance: A Runtime
Reference Architecture for the Reasoning Layer and the Semantic Control
Plane in Regulated Financial Institutions* (Version v1, published 18
June 2026). Zenodo. DOI: 10.5281/zenodo.20749051.**

The SDI Reference Specification identifies this as its operative
architectural model. Where earlier research and the capstone differ in
level of architectural detail, the capstone governs the integrated
architecture.

# IV. SDI citations

### SDI originating research

**Doyle-Spare, M. (2026). *The Semantic Deviation Index (SDI): A Runtime
Measurement Standard for the Governance of Agentic AI in Financial
Services*. SSRN Working Paper No. 6531238.**

### SDI Reference Specification / repository

**Doyle-Spare, M. (2026). *Agentic AI Semantic Deviation Index: A
Reference Specification with a Working Python Implementation*, Version
0.1.0. Zenodo. DOI: 10.5281/zenodo.21477665.**

Use the repository's existing `CITATION.cff` when Citation File Format
is supported.

# V. Other research streams

### AWD/AWS

**Doyle-Spare, M. (2026). *Agentic Workflow Drift and Agentic Workflow
Subversion: A New Risk Taxonomy for the Governance of Agentic AI in
Financial Services*. SSRN Working Paper No. 6459612.**

### Agentic 3 C's

**Doyle-Spare, M. (2026). *The Agentic 3 C's Framework: A
Reasoning-Layer Risk Governance Model for Agentic AI in Financial
Services*. SSRN Working Paper No. 6674761.**

### SLIA

**Doyle-Spare, M. (2026). *Agentic AI Cyber Subversion: The Semantic
Layer Integrity Attack as a New Threat Class Against the Reasoning
Layer*. SSRN Working Paper No. 6926219.**

### Token Economics

**Doyle-Spare, M. (2026). *The Economics of Agentic AI: Runtime
Governance as a Distinct Determinant of Enterprise AI Cost*. SSRN
Working Paper No. 7129939.**

### Life Sciences AWD/AWS

**Doyle-Spare, M. (2026). *Agentic Workflow Drift in Life Sciences:
Extending the Reasoning-Layer Risk Taxonomy to GxP-Regulated
Pharmaceutical and Biotechnology Operations*.**

**Canonical DOI:** https://doi.org/10.5281/zenodo.21223427

# VI. Multiple-source citation patterns

**SDI + architecture:** cite SDI for what the Index measures; add the
capstone when explaining its position after Runtime Semantic State and
before Semantic Authorization.

**3 C's + architecture:** cite Agentic 3 C's for the operating
principles; add the capstone for the mechanisms that operationalize
them.

**SLIA + architecture:** cite SLIA for the threat class; add the
capstone, and SDI where specifically relevant, for canonical runtime
control.

**Token + architecture:** cite Token Economics for its economic
constructs; add the capstone when an economic claim depends on a
particular SCP control or authorization boundary.

**Life Sciences + architecture:** cite Life Sciences for the
GxP-specific application; add the capstone when describing the
underlying canonical architecture.

# VII. Attribution for reuse

Attribute named research constructs to the relevant source identified
above. Follow the rights statement attached to each publication for
prose, figures, and tables.

For repository documentation, follow the repository documentation
license. For code, follow the repository code license. Do not infer that
the code license governs separately published research or that the
documentation license changes the terms of those publications.

# VIII. Repository navigation artifacts

### `CONSTRUCT_REGISTRY.md`

Human-readable construct, role, relationship, and provenance index. Use
it to locate the correct source and understand terminology. Do not
substitute it for the originating research citation.

### `RESEARCH_ARCHITECTURE_MAP.md`

Maps the seven research streams to the canonical architecture. Use it
for corpus navigation. Do not substitute it for the capstone or
individual papers.

### `CITATION_ATTRIBUTION.md`

This guide. Use it to determine which source should receive attribution
for a claim.

### `CITATION.cff`

Structured citation metadata for the SDI Reference
Specification/repository. Use it for machine-readable
repository/specification citation.

# IX. Attribution integrity rules

1.  Do not attribute all constructs generically to GitHub.
2.  Do not attribute all constructs to the capstone merely because it
    integrates earlier work.
3.  Do not cite the SDI Reference Specification as the source of
    constructs it references but does not define.
4.  Prefer research papers over executive briefs for scholarly claims.
5.  Do not treat domain or economic extensions as redefinitions of the
    SCP.
6.  Keep Semantic Authorization, Authorization Emission, and Execution
    Authority distinct.
7.  Keep Runtime Semantic Divergence and Agentic Workflow Drift
    distinct.
8.  Preserve version-specific citations for versioned specifications and
    architecture.
9.  Where exact metadata is uncertain, use the canonical DOI, SSRN,
    Zenodo, or publication record rather than inventing fields.
10. When a claim combines an originating construct with later canonical
    architectural placement, cite both where appropriate.

# X. Relationship among the three corpus-level artifacts

  -----------------------------------------------------------------------
  Artifact                            Function
  ----------------------------------- -----------------------------------
  **Construct Registry**              Named-construct navigation and
                                      provenance

  **Research & Architecture Map**     Research-stream and architectural
                                      placement

  **Citation & Attribution Guide**    Correct source routing for citation
                                      and attribution
  -----------------------------------------------------------------------

Together they improve discoverability and provenance without extending
the architecture.

# XI. Recommended peer-review scope

Review this as a **citation-routing and attribution-integrity guide**,
not as a research paper or new governance artifact.

Assess:

1.  **Citation routing** --- Does each contribution point to the correct
    research stream?
2.  **Architectural authority** --- Are integrated SCP claims correctly
    reserved to the capstone?
3.  **Specification boundary** --- Is the SDI research construct
    distinguished from the SDI Reference Specification and
    implementation?
4.  **Provenance preservation** --- Are earlier contributions preserved
    even where later integrated into the capstone?
5.  **Extension boundaries** --- Are SLIA, Token Economics, and Life
    Sciences represented as threat, economic, and domain extensions
    rather than new SCP architectures?
6.  **Attribution integrity** --- Are navigation artifacts, briefs,
    papers, specifications, and code appropriately distinguished?
7.  **No unsupported metadata** --- Does the guide avoid inventing
    publication details not established by the corpus?

Reviewers are not being asked to reassess the substantive validity of
all seven research streams. The review object is whether this guide
routes citation and attribution accurately across the existing corpus.

# XII. Corpus covered

1.  Agentic Workflow Drift / Agentic Workflow Subversion
2.  Semantic Deviation Index
3.  Agentic 3 C's Framework
4.  Agentic AI Systems Governance / Semantic Control Plane Capstone
5.  Semantic Layer Integrity Attack
6.  The Economics of Agentic AI / Token Economics
7.  Agentic Workflow Drift / Subversion in Life Sciences

Each stream also has an executive brief. The SDI stream additionally
includes the SDI Reference Specification, working Python implementation,
and structured `CITATION.cff` metadata.

# Canonical DOI links

## Research corpus

The seven research streams use the following canonical DOI links:

- **Agentic Workflow Drift / Agentic Workflow Subversion:** https://doi.org/10.2139/ssrn.6459612
- **Semantic Deviation Index research paper:** https://doi.org/10.2139/ssrn.6531238
- **Agentic 3 C's Framework:** https://doi.org/10.2139/ssrn.6674761
- **Semantic Layer Integrity Attack:** https://doi.org/10.2139/ssrn.6926219
- **Token Economics:** https://doi.org/10.2139/ssrn.7129939
- **Life Sciences AWD/AWS:** https://doi.org/10.5281/zenodo.21223427
- **Semantic Control Plane Capstone:** https://doi.org/10.5281/zenodo.20749051

## Technical specification

- **SDI Reference Specification v0.1.0:** https://doi.org/10.5281/zenodo.21477665

The SDI Reference Specification DOI identifies the separately deposited specification version. It is distinct from the SDI research paper DOI and does not represent the full current GitHub repository package.
