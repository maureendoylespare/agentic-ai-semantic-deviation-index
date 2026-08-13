# Doyle-Spare Agentic AI Governance Construct Registry

**Status:** Corpus index and provenance guide\
**Version:** 0.1\
**Date:** August 2026\
**Authority rule:** The *Agentic AI Systems Governance* Semantic Control
Plane capstone is the canonical architectural authority where
terminology, layering, or relationships differ across earlier
publications. The SDI Reference Specification governs the technical
representation of the Semantic Deviation Index within its stated scope.

## What this is

This registry is a human-readable map of the named constructs across the
Doyle-Spare agentic AI governance research corpus. It does not create a
new framework, specification, control layer, or implementation
requirement. It gives researchers, reviewers, implementers, and
institutional readers one place to determine:

1.  what a construct means;
2.  what role it plays in the architecture;
3.  which part of the research corpus primarily develops it; and
4.  how it relates to adjacent constructs.

The registry is descriptive of the published corpus. It is not a
substitute for the underlying papers, the Semantic Control Plane
capstone, or the SDI Reference Specification.

## Why it exists

The research program has developed through multiple papers, executive
briefs, a capstone reference architecture, and an executable SDI
specification. Individual publications address different risk,
measurement, control, cyber, economic, and domain-application questions.
This registry makes the connected body of work easier to navigate
without collapsing those distinct contributions into one document.

Its purpose is therefore **provenance, discoverability, terminology
control, and corpus navigation**.

It also provides a stable review surface for checking whether the
repository represents the published research accurately. A reviewer can
evaluate the registry against the corpus without having to evaluate the
validity of every underlying research claim at the same time.

## Source-precedence rule

The registry follows these rules:

1.  The Semantic Control Plane capstone governs the integrated
    architecture.
2.  The originating papers retain their independent contributions where
    incorporated unchanged into the capstone.
3.  The SDI Reference Specification governs machine-readable and
    conformance-oriented representation of SDI within its stated scope.
4.  Domain and economic papers extend the research into their stated
    domains without silently redefining the canonical architecture.
5.  Where a conflict cannot be resolved from the published corpus, this
    registry does not invent a resolution.

------------------------------------------------------------------------

# I. Foundational risk and governance constructs

  -------------------------------------------------------------------------
  Construct         Corpus definition / Architectural     Primary corpus
                    meaning             role              source
  ----------------- ------------------- ----------------- -----------------
  **Reasoning       The runtime         Establishes the   Agentic 3 C's;
  Layer**           governance surface  governance        SCP Capstone
                    where an agent      boundary          
                    resolves            addressed by the  
                    operational meaning research program. 
                    before execution.                     
                    It is governed                        
                    through observable                    
                    runtime                               
                    representations                       
                    rather than latent                    
                    cognition or                          
                    internal                              
                    chain-of-thought.                     

  **Agentic         The cumulative      Names the         AWD/AWS paper;
  Workflow Drift    reasoning-layer     accidental /      incorporated into
  (AWD)**           failure condition   emergent risk     SCP Capstone
                    in which agentic    mechanism that    
                    systems operate     motivates runtime 
                    through divergent   semantic          
                    or unauthorized     governance.       
                    operational                           
                    interpretations                       
                    across a workflow.                    

  **Agentic         The enterprise risk Extends the risk  AWD/AWS paper;
  Workflow          surface arising     taxonomy from     incorporated into
  Subversion        when                local divergence  SCP Capstone
  (AWS)**           reasoning-layer     to propagated     
                    divergence          enterprise        
                    propagates across   exposure.         
                    functions and                         
                    control boundaries,                   
                    including                             
                    deliberate                            
                    exploitation.                         

  **Runtime         The single-decision The condition     SCP Capstone; SDI
  Semantic          condition in which  measured by SDI.  Reference
  Divergence**      an agent's runtime  It is distinct    Specification
                    Operational         from cumulative   
                    Interpretation      Agentic Workflow  
                    diverges from the   Drift.            
                    institution's                         
                    authorized                            
                    Reasoning Baseline.                   

  **Agentic Blast   The downstream      Defines the       SCP corpus /
  Radius**          field of            containment and   Agentic 3 C's;
                    operational         propagation       reused in Token
                    activity affected   surface governed  Economics
                    when an             through           
                    unauthorized        Coordination.     
                    interpretation                        
                    propagates across                     
                    an agentic system.                    

  **Semantic Layer  A reasoning-layer   Extends the       SLIA paper;
  Integrity Attack  cyber threat class  architecture into related to SCP
  (SLIA)**          directed at the     deliberate        architecture
                    integrity of        semantic          
                    operational meaning manipulation and  
                    rather than only at reasoning-layer   
                    model output, data, cyber risk.       
                    or infrastructure.                    
  -------------------------------------------------------------------------

# II. Agentic 3 C's operating principles

  ------------------------------------------------------------------------
  Construct          Corpus definition Architectural     Primary corpus
                     / meaning         role              source
  ------------------ ----------------- ----------------- -----------------
  **Agentic 3 C's    Three operating   Provides the      Agentic 3 C's
  Framework**        principles        operating         paper; SCP
                     required for      principles        Capstone
                     agentic reasoning through which     
                     to be governable: reasoning-layer   
                     Context, Control, governance is     
                     and Coordination. organized.        

  **Context**        Establishes the   Anchors runtime   Agentic 3 C's
                     authoritative     reasoning to      
                     meaning the agent institutionally   
                     is permitted to   authorized        
                     resolve against.  meaning.          

  **Control**        Constrains how    Houses runtime    Agentic 3 C's
                     the agent acts on measurement and   
                     resolved meaning  deterministic     
                     at the boundary   pre-execution     
                     between reasoning enforcement.      
                     and execution.                      

  **Coordination**   Governs how       Governs           Agentic 3 C's
                     meaning,          dependency        
                     authority, and    relationships,    
                     execution         propagation       
                     propagate across  paths, and        
                     agents and        blast-radius      
                     systems.          containment.      
  ------------------------------------------------------------------------

# III. Semantic Control Plane and runtime lifecycle

  --------------------------------------------------------------------------------
  Construct          Corpus definition /       Architectural     Primary corpus
                     meaning                   role              source
  ------------------ ------------------------- ----------------- -----------------
  **Semantic Control The runtime governance    Operationalizes   SCP Capstone
  Plane (SCP)**      architecture for the      reasoning-layer   
                     reasoning layer,          governance and    
                     positioned as a runtime   the Agentic 3     
                     trust boundary between    C's.              
                     interpretation and                          
                     execution.                                  

  **Ontology**       The semantic authority    Supports the      Agentic 3 C's;
                     layer serving             Reasoning         SCP Capstone
                     institutionally           Baseline /        
                     authoritative definitions Context function. 
                     from governed sources.                      

  **Semantic Layer** The runtime evaluation    Performs runtime  Agentic 3 C's;
                     layer that evaluates      semantic          SCP Capstone
                     Operational               evaluation before 
                     Interpretation against    authorization     
                     the Reasoning Baseline,   crosses into      
                     computes SDI, and         execution.        
                     supplies the result to                      
                     the Deterministic Gate.                     

  **Knowledge        The                       Supports          Agentic 3 C's;
  Graph**            relationship-governance   Coordination and  SCP Capstone
                     layer governing           Agentic Blast     
                     dependency relationships  Radius            
                     and propagation paths     containment.      
                     through which decisions                     
                     move.                                       

  **Reasoning        The institutionally       Provides the      SCP Capstone
  Baseline**         authorized definitional   authorized        
                     reference against which   reference state.  
                     runtime interpretation is                   
                     evaluated; maintained                       
                     under governance and                        
                     change control and                          
                     resolvable at runtime.                      

  **Operational      The resolved operational  Represents the    SCP Capstone
  Interpretation**   meaning formed by an      meaning the agent 
                     agent for a specific      would act upon.   
                     decision.                                   

  **Runtime Semantic The evidentiary           Creates the       SCP Capstone
  State**            representation of the     governable        
                     operational meaning       runtime           
                     assembled at the moment   representation    
                     of decision and evaluated used for          
                     against the Reasoning     evaluation.       
                     Baseline.                                   

  **Semantic         The runtime verdict       Represents the    SCP Capstone; SDI
  Authorization**    produced by the           authorization     Reference
                     Deterministic Gate.       decision before   Specification
                                               it crosses the    
                                               runtime trust     
                                               boundary.         

  **Authorization    The runtime event at      Separates the     SCP Capstone; SDI
  Emission**         which Semantic            authorization     Reference
                     Authorization crosses the verdict from      Specification
                     runtime trust boundary    downstream        
                     into execution.           execution         
                                               permission state. 

  **Execution        The downstream permission Defines the       SCP Capstone; SDI
  Authority**        state under which         post-emission     Reference
                     execution proceeds after  authority state.  Specification
                     Authorization Emission.   It is not the     
                                               object emitted.   

  **Deterministic    The pre-execution         Converts runtime  SCP Capstone
  Gate**             enforcement checkpoint    semantic          
                     that consumes governed    evaluation into   
                     runtime inputs and        deterministic     
                     produces a binding        enforcement       
                     Semantic Authorization    before            
                     disposition.              Authorization     
                                               Emission.         

  **Runtime          Determines whether a      Establishes       SCP Capstone
  Governance         decision class is in      applicability     
  Applicability Test scope for runtime         before the        
  (RGAT)**           governance.               runtime assurance 
                                               sequence is       
                                               invoked.          

  **Pre-Execution    The governed runtime      Organizes the     SCP Capstone
  Assurance          sequence that establishes pre-execution     
  Protocol**         the baseline,             control           
                     forms/extracts runtime    lifecycle.        
                     semantic state, evaluates                   
                     divergence, enforces the                    
                     Gate decision, and                          
                     generates evidence.                         
  --------------------------------------------------------------------------------

## Canonical runtime sequence

**Semantic Resolution → Operational Interpretation → Runtime Semantic
State → Semantic Authorization → Authorization Emission → Execution
Authority**

SDI evaluation occurs after Runtime Semantic State formation and before
Semantic Authorization. Semantic Authorization is what is emitted.
Execution Authority is the downstream state that exists after emission.

# IV. Measurement and evidence

  ------------------------------------------------------------------------
  Construct         Corpus definition  Architectural     Primary corpus
                    / meaning          role              source
  ----------------- ------------------ ----------------- -----------------
  **Semantic        A per-decision     Quantifies        SDI paper;
  Deviation Index   runtime control    Runtime Semantic  operative
  (SDI)**           measurement of     Divergence before architecture in
                    divergence between authorization     SCP Capstone;
                    an agent's         proceeds into     technical
                    Operational        execution.        representation in
                    Interpretation and                   SDI Reference
                    the authorized                       Specification
                    Reasoning                            
                    Baseline.                            

  **Intent Mismatch A bounded SDI      One component of  SDI corpus / SDI
  Score (IMS / I)** component          Composite SDI.    Reference
                    representing                         Specification
                    divergence between                   
                    inferred/runtime                     
                    intent and                           
                    authorized intent                    
                    objectives.                          

  **Path Deviation  A bounded SDI      One component of  SDI corpus / SDI
  Score (PDS / P)** component          Composite SDI.    Reference
                    representing                         Specification
                    divergence between                   
                    the operational                      
                    path and the                         
                    authorized path                      
                    for the decision                     
                    class.                               

  **Control Bypass  A bounded SDI      One component of  SDI corpus / SDI
  Probability (CBP  component          Composite SDI.    Reference
  / C)**            representing the                     Specification
                    probability that                     
                    an operational                       
                    interpretation                       
                    bypasses required                    
                    institutional                        
                    controls.                            

  **Runtime         The persistent     Preserves         SCP Capstone
  Semantic State    per-decision       decision-level    
  Record (RSSR)**   evidence record    evidence at the   
                    carrying the       point of runtime  
                    runtime semantic   governance.       
                    state /                              
                    interpretation,                      
                    relevant baseline                    
                    and measurement                      
                    evidence, and Gate                   
                    outcome.                             

  **Semantic Audit  The persisted,     Provides durable  SCP Capstone
  Trail**           reconstructable    evidence for      
                    governance record  reconstruction,   
                    aggregating        oversight, audit, 
                    per-decision       and supervision.  
                    evidence of the                      
                    baseline in force,                   
                    resolved                             
                    interpretation,                      
                    measurement, and                     
                    Gate outcome.                        
  ------------------------------------------------------------------------

# V. Economic extension

These constructs extend the canonical runtime-governance architecture
into enterprise AI economics. They do not redefine the SCP.

  --------------------------------------------------------------------------------------
  Construct         Corpus definition /      Role in the economic      Primary corpus
                    meaning                  analysis                  source
  ----------------- ------------------------ ------------------------- -----------------
  **Preventable     Additional reasoning,    Defines the               Token Economics
  Computation**     tool use, downstream     execution-dependent       
                    execution,               economic object that      
                    failure-related review,  runtime governance may    
                    audit, or remediation    prevent.                  
                    that would not occur if                            
                    an institutionally                                 
                    available runtime                                  
                    control held an                                    
                    unauthorized or                                    
                    materially divergent                               
                    trajectory at the                                  
                    earliest governable                                
                    checkpoint.                                        

  **Governance Cost A descriptive taxonomy   Organizes where           Token Economics
  Stack**           of inference, additional execution-dependent       
                    reasoning/tool use,      governance-related cost   
                    propagation/execution,   accumulates.              
                    review/escalation,                                 
                    audit/reconstruction,                              
                    recovery/remediation,                              
                    and cross-cutting                                  
                    governance latency.                                

  **Economic Blast  The incremental          Economic counterpart of   Token Economics
  Radius**          downstream field of      Agentic Blast Radius.     
                    compute, coordination,                             
                    review, audit,                                     
                    remediation, and latency                           
                    cost attributable to an                            
                    unauthorized                                       
                    interpretation after it                            
                    enters execution.                                  

  **Externalized    Governed institutional   Treats authorized meaning Token Economics
  Institutional     meaning maintained       as persistent governed    
  Knowledge**       outside the inference    infrastructure rather     
                    context and supplied     than repeatedly           
                    selectively at runtime   transported prompt        
                    according to decision    content.                  
                    class and authorization                            
                    requirements.                                      

  **Governed        Controlled reuse of      Describes reuse of        Token Economics
  Semantic Reuse**  previously authorized    governed meaning under    
                    semantic artifacts under authorized conditions,    
                    matching runtime         not reuse of stored       
                    conditions rather than   answers.                  
                    reconstructing the same                            
                    interpretation through                             
                    repeated inference.                                

  **Token           The inference-cost       Isolates token            Token Economics
  Liability**       component of Preventable expenditure within the    
                    Computation attributable broader                   
                    to a trajectory that an  preventable-computation   
                    institutionally          model.                    
                    available runtime                                  
                    control could have held                            
                    before further                                     
                    execution.                                         
  --------------------------------------------------------------------------------------

# VI. Domain extension: Life Sciences

The Life Sciences AWD/AWS work applies the existing reasoning-layer risk
taxonomy to GxP-regulated pharmaceutical and biotechnology operations.
It does not create a separate life-sciences governance architecture. It
maps the Reasoning Baseline, SDI, Deterministic Gate, and runtime
interpretation problem into established GxP control practice while
preserving existing validation disciplines.

Its central domain claim is that established controls govern adjacent
objects such as systems, records, data, processes, models, and quality
systems, while runtime Operational Interpretation is not formalized as a
distinct generally recognized GxP governance object in the frameworks
examined by the paper.

# VII. Relationship map

At the highest level:

**Risk taxonomy**\
AWD → AWS → Agentic Blast Radius\
SLIA adds the deliberate reasoning-layer cyber threat surface.

**Operating principles**\
Context → Control → Coordination

**Runtime architecture**\
SCP operationalizes the governance principles through governed semantic
authority, runtime evaluation, deterministic enforcement, relationship
governance, and evidence.

**Measurement and enforcement**\
Reasoning Baseline ↔ Operational Interpretation → Runtime Semantic State
→ SDI → Deterministic Gate → Semantic Authorization → Authorization
Emission → Execution Authority

**Evidence**\
Runtime Semantic State / Gate outcome → RSSR → Semantic Audit Trail

**Economics**\
Unauthorized/divergent trajectory → Preventable Computation → Governance
Cost Stack → Economic Blast Radius\
Externalized Institutional Knowledge + Governed Semantic Reuse describe
potential efficiency mechanisms for authorized meaning.

# VIII. What this registry does not claim

This registry does **not**:

-   establish a new governance framework;
-   replace the Semantic Control Plane capstone;
-   expand SDI conformance beyond the SDI Reference Specification;
-   claim that every construct originated in the same publication;
-   convert domain applications into new architecture;
-   prescribe an orchestration framework, model, ontology technology, or
    knowledge-graph implementation;
-   resolve unpublished ambiguities by invention.

# IX. Recommended peer-review scope for this artifact

A focused review of this registry should answer five questions:

1.  **Corpus fidelity:** Does each entry accurately represent the
    construct as defined in the underlying Doyle-Spare corpus?
2.  **Canonical alignment:** Where earlier papers and the capstone
    differ in wording or architecture, does the registry correctly defer
    to the capstone?
3.  **Construct separation:** Are architecturally distinct terms kept
    distinct, particularly Semantic Authorization, Authorization
    Emission, and Execution Authority; Runtime Semantic Divergence and
    Agentic Workflow Drift; and RSSR and Semantic Audit Trail?
4.  **Provenance:** Does each construct point to the appropriate primary
    corpus source without overstating first publication or priority?
5.  **Scope discipline:** Does the registry remain an index/provenance
    layer rather than silently introducing new architecture,
    requirements, or constructs?

Reviewers should **not** treat this artifact as a request to re-review
the entire substantive thesis of all seven research papers. The primary
object of review is whether the registry faithfully and usefully
represents the published corpus.

# X. Corpus covered

The registry is designed to index the following seven research streams
and their corresponding executive briefs:

1.  Agentic Workflow Drift / Agentic Workflow Subversion
2.  Semantic Deviation Index
3.  Agentic 3 C's Framework
4.  Agentic AI Systems Governance / Semantic Control Plane Capstone
5.  Semantic Layer Integrity Attack
6.  Economics of Agentic AI / Token Economics
7.  Agentic Workflow Drift / Subversion in Life Sciences

The SDI Reference Specification and working Python implementation are
treated as the technical implementation companion to the SDI research
stream, within the boundaries stated in that specification.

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
