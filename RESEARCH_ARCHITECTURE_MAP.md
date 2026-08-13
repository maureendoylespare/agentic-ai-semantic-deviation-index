# Doyle-Spare Agentic AI Governance Research & Architecture Map

**Status:** Corpus navigation and architecture map\
**Version:** 0.1\
**Date:** August 2026\
**Authority rule:** The *Agentic AI Systems Governance* Semantic Control
Plane capstone is the canonical architectural authority where
terminology, layering, or relationships differ across earlier
publications. The SDI Reference Specification governs the technical
representation of the Semantic Deviation Index within its stated scope.

## What this is

This map shows how the seven Doyle-Spare agentic AI governance research
streams relate to the integrated runtime governance architecture.

It is a **navigation artifact**, not a new framework, specification,
maturity model, implementation architecture, or claim of equivalence
among the papers. Each research stream addresses a different problem
surface. The map identifies where that contribution enters the broader
body of work and points readers toward the appropriate source.

The companion **Construct Registry** answers: *What does each named
construct mean?*

This **Research & Architecture Map** answers: *Where does each research
contribution fit?*

## Purpose

The research program developed across risk taxonomy, runtime
measurement, operating principles, integrated architecture, cyber
threat, economics, and domain application. Readers entering through one
paper may not immediately see the relationship to the rest of the
corpus.

This map is intended to make the research program navigable from GitHub;
preserve the distinct contribution of each paper; show how individual
research streams connect to the canonical runtime architecture; prevent
extensions from being mistaken for replacements or redefinitions; and
provide a stable corpus-level surface for reviewers, researchers,
implementers, and institutional readers.

# I. Corpus at a glance

  ---------------------------------------------------------------------------
  Research stream   Primary problem       Contribution      Relationship to
                    addressed                               canonical
                                                            architecture
  ----------------- --------------------- ----------------- -----------------
  **AWD/AWS**       Agentic systems can   Establishes the   Defines core risk
                    reconcile valid       reasoning-layer   conditions the
                    sources into          risk taxonomy.    runtime
                    operational meaning                     architecture
                    the institution never                   governs.
                    authorized, and                         
                    divergence can                          
                    propagate.                              

  **SDI**           Runtime semantic      Establishes       Operates within
                    divergence requires a per-decision      Control after
                    measurable control    measurement of    Runtime Semantic
                    object before         divergence        State formation
                    execution.            between           and before
                                          Operational       Semantic
                                          Interpretation    Authorization.
                                          and Reasoning     
                                          Baseline.         

  **Agentic 3 C's** Governance requires   Establishes       The SCP
                    principles for        **Context,        operationalizes
                    authorized meaning,   Control,          these principles.
                    pre-execution         Coordination**.   
                    constraint, and                         
                    propagation.                            

  **SCP Capstone**  Earlier contributions Integrates        **Canonical
                    require an integrated applicability,    architectural
                    runtime architecture. semantic state,   authority.**
                                          measurement,      
                                          enforcement,      
                                          evidence,         
                                          containment,      
                                          oversight, and    
                                          supervisory use.  

  **SLIA**          Deliberate actors can Extends the       Applies to the
                    target the integrity  program into      semantic surface
                    of operational        reasoning-layer   governed by the
                    meaning.              cyber threat.     SCP; not a
                                                            separate control
                                                            plane.

  **Token           Enterprise AI         Introduces        Economic
  Economics**       economics includes    Preventable       extension; does
                    execution-dependent   Computation,      not redefine the
                    computation permitted Governance Cost   SCP.
                    under institutional   Stack, Economic   
                    authority.            Blast Radius,     
                                          Externalized      
                                          Institutional     
                                          Knowledge,        
                                          Governed Semantic 
                                          Reuse, Token      
                                          Liability.        

  **Life Sciences   GxP controls do not   Applies the       Domain extension;
  AWD/AWS**         formalize runtime     existing taxonomy not a separate
                    Operational           and controls to   life-sciences
                    Interpretation as a   pharmaceutical    architecture.
                    distinct governed     and biotechnology 
                    object.               operations.       
  ---------------------------------------------------------------------------

# II. Research progression

## 1. What is the failure? --- AWD/AWS

AWD/AWS identifies the semantic rather than merely procedural failure:
autonomous execution can proceed under meaning the institution never
authorized. It establishes the risk taxonomy.

## 2. How can divergence be measured? --- SDI

SDI supplies a per-decision runtime measurement of divergence between
Operational Interpretation and the authorized Reasoning Baseline before
execution.

## 3. What operating principles make the reasoning layer governable? --- Agentic 3 C's

**Context** establishes authorized meaning. **Control** constrains
action before execution authority is emitted. **Coordination** governs
propagation across agents and systems.

## 4. How do the pieces operate as an integrated architecture? --- SCP Capstone

The capstone integrates the research into the Semantic Control Plane,
the runtime trust boundary between interpretation and execution. It is
the canonical architectural authority.

## 5. What happens when the semantic surface is deliberately attacked? --- SLIA

SLIA extends the research into deliberate compromise of semantic
integrity at the reasoning layer.

## 6. What is the economic consequence of allowing unauthorized reasoning to continue? --- Token Economics

The economic work distinguishes optimization of authorized computation
from governance of whether computation should proceed and identifies
execution-dependent costs that may be preventable at a governable
checkpoint.

## 7. Does the problem persist outside financial services? --- Life Sciences AWD/AWS

The life-sciences work applies the taxonomy to GxP workflows and
examines the boundary between traditional validation and runtime
Operational Interpretation.

# III. Canonical architecture map

## Operating principles

**Context → Control → Coordination**

## Canonical runtime sequence

**Semantic Resolution → Operational Interpretation → Runtime Semantic
State → Semantic Authorization → Authorization Emission → Execution
Authority**

Operational execution proceeds under Execution Authority.

SDI evaluation occurs after Runtime Semantic State formation and before
Semantic Authorization. The Deterministic Gate produces the Semantic
Authorization verdict. Semantic Authorization crosses the runtime trust
boundary through Authorization Emission. Execution Authority is the
downstream permission state after emission. These elements remain
architecturally distinct.

# IV. Where each research stream enters the architecture

## A. Risk and applicability

AWD/AWS identifies why runtime semantic governance is required. RGAT,
within the capstone, determines whether a decision class is in scope.
Reasoning Baseline establishes the authorized definitional reference.
Context provides the operating principle for authorized meaning.

## B. Formation of governable meaning

Semantic Resolution produces an Operational Interpretation. That
interpretation is represented as Runtime Semantic State so governance
evaluates an observable runtime artifact rather than latent cognition.

## C. Measurement

SDI evaluates divergence between runtime meaning and the Reasoning
Baseline. Its role is measurement; it does not grant execution
authority. The SDI Reference Specification supplies technical
representation and conformance boundaries within its stated scope.

## D. Pre-execution enforcement

The Deterministic Gate consumes governed runtime inputs and produces
Semantic Authorization before Authorization Emission. Control governs
this portion of the architecture.

## E. Authority transition and execution

Authorization Emission is the event at which Semantic Authorization
crosses the runtime trust boundary. Execution Authority is the
downstream permission state. Execution proceeds under that authority.

## F. Evidence

RSSR preserves per-decision runtime evidence. The Semantic Audit Trail
persists and aggregates evidence for reconstruction, oversight, audit,
and supervision.

## G. Propagation and containment

Coordination governs propagation. The Knowledge Graph provides
relationship governance. Agentic Blast Radius identifies the downstream
field affected when unauthorized meaning propagates.

## H. Adversarial integrity

SLIA addresses deliberate attacks against the integrity of the semantic
surface. It is a cyber extension, not a separate architecture.

## I. Economics

Preventable Computation identifies execution-dependent activity that
could have been held at the earliest institutionally available
governable checkpoint. Governance Cost Stack organizes related costs.
Economic Blast Radius maps downstream cost propagation. Externalized
Institutional Knowledge and Governed Semantic Reuse address governed
persistence and reuse of authorized meaning.

## J. Domain application

Life Sciences AWD/AWS applies the same reasoning-layer problem to GxP
workflows while preserving existing architecture and established
validation disciplines.

# V. Architecture-to-research crosswalk

  -----------------------------------------------------------------------
  Architecture / problem  Primary research stream Supporting stream(s)
  surface                                         
  ----------------------- ----------------------- -----------------------
  Reasoning-layer failure AWD/AWS                 Life Sciences; SLIA
  taxonomy                                        

  Context / authorized    Agentic 3 C's; SCP      AWD/AWS
  meaning                                         

  Operational             SCP                     AWD/AWS; Life Sciences;
  Interpretation                                  Token

  Runtime Semantic State  SCP                     SDI

  Runtime semantic        SDI                     SCP
  measurement                                     

  Deterministic           SCP                     SDI; 3 C's
  pre-execution                                   
  enforcement                                     

  Semantic Authorization  SCP                     SDI Reference
  / Authorization                                 Specification
  Emission / Execution                            
  Authority                                       

  Runtime evidence / RSSR SCP                     3 C's
  / Semantic Audit Trail                          

  Propagation /           3 C's; SCP              AWD/AWS
  Coordination / Agentic                          
  Blast Radius                                    

  Semantic cyber          SLIA                    SCP; AWD/AWS
  integrity                                       

  Runtime governance      Token Economics         SCP
  economics                                       

  GxP domain application  Life Sciences AWD/AWS   AWD/AWS; SDI; SCP

  Technical SDI           SDI Reference           SDI paper; SCP
  representation and      Specification           
  conformance                                     
  -----------------------------------------------------------------------

# VI. Recommended reading paths

**New to the program:** Agentic 3 C's brief → AWD/AWS brief → SCP
Capstone brief → full SCP as needed → SDI/specification.

**Governance, risk, audit, supervisory:** AWD/AWS → Agentic 3 C's → SCP
→ SDI → SLIA where cyber integrity is relevant.

**Technical implementers:** SCP → SDI paper → SDI Reference
Specification → Python implementation → Construct Registry → relevant
extensions.

**Cybersecurity:** SLIA → AWD/AWS → SCP → SDI.

**CFO / enterprise economics:** Token Economics → SCP → SDI → Agentic 3
C's.

**Life sciences:** Life Sciences AWD/AWS → AWD/AWS → SCP → SDI.

These are navigation paths only, not a hierarchy of validity.

# VII. Corpus boundaries

1.  The capstone is the integrated architectural authority.
2.  SDI is a measurement standard/control measurement within the
    architecture, not the architecture itself.
3.  The Deterministic Gate is the pre-execution enforcement point; SDI
    does not itself authorize execution.
4.  Semantic Authorization, Authorization Emission, and Execution
    Authority remain distinct.
5.  Runtime Semantic Divergence is a per-decision condition and is not
    interchangeable with cumulative AWD.
6.  RSSR is per-decision evidence; the Semantic Audit Trail is the
    persisted record system.
7.  SLIA extends the threat model without creating a new control plane.
8.  Token Economics extends economic analysis without redefining the
    SCP.
9.  Life Sciences applies the taxonomy and architecture without creating
    a separate GxP governance architecture.
10. The SDI Reference Specification governs SDI technical representation
    only within its stated boundary.

# VIII. Relationship to the Construct Registry

  -----------------------------------------------------------------------
  Artifact                            Question answered
  ----------------------------------- -----------------------------------
  **Construct Registry**              What does each construct mean, what
                                      role does it play, and where is it
                                      primarily developed?

  **Research & Architecture Map**     How do the seven research streams
                                      relate and where does each enter
                                      the canonical runtime architecture?
  -----------------------------------------------------------------------

They remain separate to avoid recreating the capstone inside GitHub.

# IX. What this map does not do

This map does not introduce a framework or architecture; modify the SCP;
redefine corpus constructs; establish new conformance requirements; make
the repository a full SCP implementation; convert economic or domain
extensions into core SCP components; prescribe technology choices; or
substitute for the underlying papers and specifications.

# X. Recommended peer-review scope

Review this artifact as a **corpus-navigation and architecture-mapping
document**.

Evaluate:

1.  **Corpus coverage** --- Are all seven research streams represented
    accurately?
2.  **Architectural placement** --- Is each contribution located
    correctly relative to the canonical SCP?
3.  **Canonical alignment** --- Does the map defer to the capstone where
    the architecture matured beyond earlier papers?
4.  **Boundary preservation** --- Are measurement, enforcement,
    authority, evidence, propagation, cyber, economics, and domain
    application kept distinct?
5.  **No architecture drift** --- Does the map avoid introducing
    unsupported constructs, layers, requirements, or relationships?
6.  **Navigation value** --- Can a new reader identify the appropriate
    paper for a particular question?

Reviewers should not reassess all substantive claims across all seven
papers. The review object is the **accuracy and usefulness of this map
as a representation of the corpus**.

# XI. Corpus represented

1.  Agentic Workflow Drift / Agentic Workflow Subversion
2.  Semantic Deviation Index
3.  Agentic 3 C's Framework
4.  Agentic AI Systems Governance / Semantic Control Plane Capstone
5.  Semantic Layer Integrity Attack
6.  The Economics of Agentic AI / Token Economics
7.  Agentic Workflow Drift / Subversion in Life Sciences

Each stream is paired with an executive brief. The SDI stream
additionally includes the SDI Reference Specification and working Python
implementation.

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
