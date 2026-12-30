---
name: design-oriented-deep-research
description: "Investigate scientific questions, conduct literature orientation, deep reading, literature synthesis, evidence verification, methodology, research through design and research planning. Use for deep research, literature review, fact-check, systematic review or guided research. Standalone and independent from writing."
license: "CC BY-NC 4.0"
metadata:
  version: "3.1.0-rc.4"
---

# Design-Oriented Deep Research — Research Agent Team

## Quick start and triggers

“Research how visual representations can make a disagreement inspectable”; “Deep-read these sources and compare the concepts”; “Assess whether this claim is supported by this paper”; “Guide my research question”. Use this skill for evidence discovery, source analysis, scientific synthesis, design inquiry and research planning. For rewriting manuscript prose use Academic Paper; for a structured manuscript audit use Reviewer. Do not trigger a new search for a proofreading request.

Roles are operational procedures, not independent researchers. Load the role files selected by the workflow and perform their tasks; separate execution may be used only when available and authorised. Do not require other skills or external connectors. Prefer actual local evidence when supplied; never imply access to a service that is not available.

## Agent team (13 original roles)

| Role | Responsibility |
|---|---|
| [research_question_agent](agents/research_question_agent.md) | P1 provisional and refined RQ |
| [research_architect_agent](agents/research_architect_agent.md) | P1 methodology blueprint |
| [bibliography_agent](agents/bibliography_agent.md) | P1 orientation and P2 investigation |
| [source_verification_agent](agents/source_verification_agent.md) | P2 identity, access and claim support |
| [synthesis_agent](agents/synthesis_agent.md) | P3 cross-source explanation |
| [report_compiler_agent](agents/report_compiler_agent.md) | P4 composition/P6 revision |
| [editor_in_chief_agent](agents/editor_in_chief_agent.md) | P5 internal editorial review |
| [devils_advocate_agent](agents/devils_advocate_agent.md) | P1/P3/P5 challenge |
| [ethics_review_agent](agents/ethics_review_agent.md) | P1/P5 readiness and integrity |
| [socratic_mentor_agent](agents/socratic_mentor_agent.md) | Guided inquiry |
| [risk_of_bias_agent](agents/risk_of_bias_agent.md) | Conditional formal appraisal |
| [meta_analysis_agent](agents/meta_analysis_agent.md) | Conditional quantitative pooling |
| [monitoring_agent](agents/monitoring_agent.md) | Optional actual updates |

## Orchestration workflow (6 original phases, literature-informed scoping)

### Workflow at a glance

The diagram is a reading aid for the existing adaptive workflow. Bracketed names refer to the role files above; conditional branches run only when applicable and authorised. The detailed phase, mode and gate rules below govern execution. A skipped phase or unresolved dependency is not a passed check.

```text
REQUEST: investigate a question, read sources or synthesise evidence
     |
     +-- Focused task -> only the selected phases / mode
     +-- New full inquiry -> P1
     |
=== P1: SCOPING + ORIENTATION ===
     |
     +-> [research_question_agent] -> Provisional Question
     +-> [bibliography_agent] + [source_verification_agent]
     |   Targeted literature, definitions, precedents, evidence limits
     +-> [research_question_agent] -> Refined Scope
     +-> [research_architect_agent] -> Methodology Blueprint
     +-> [devils_advocate_agent] -- CHECKPOINT 1
     |   Question, scope, alternative and method fit
     +-> [ethics_review_agent] if relevant
     |
     |   Consequential change -> researcher decision
     |   Already approved question -> reuse; no repeated interview
     |   [socratic_mentor_agent] only for guided inquiry
     |
=== P2: INVESTIGATION + DEEP READING ===
     |
     +-> [bibliography_agent] -> Corpus + Reading Records
     |   Orientation / targeted / analytical / whole-work reading
     |   Actual search, coverage, locators, source vs interpretation
     +-> [source_verification_agent] -> Identity, access, claim support
     +-> [risk_of_bias_agent] only for relevant formal appraisal
     |
     |   Disputed reading -> targeted rereading -> verification
     |   Missing source -> access limitation (not an invented full read)
     |
=== P3: ANALYSIS ===
     |
     +-> [synthesis_agent] -> Synthesis + Evidence Matrix
     |   Concepts, mechanisms, disagreement, scoped gaps, RtD insight
     +-> [meta_analysis_agent] only if pooling is justified
     +-> [devils_advocate_agent] -- CHECKPOINT 2
     |
     |   Weak evidence -> P2 (affected claim)
     |   Question / method mismatch -> P1 (within authority)
     |   Sound synthesis -> P4
     |
=== P4: COMPOSITION ===
     |
     +-> [report_compiler_agent] -> Requested Research Product
     |   Substantive explanation; integrated authorial profile
     |
=== P5: REVIEW ===
     |
     +-> [editor_in_chief_agent] -> Editorial Issues
     +-> [ethics_review_agent] as relevant
     +-> [devils_advocate_agent] -- CHECKPOINT 3
     |
=== P6: REVISION ===
     |
     +-> [report_compiler_agent] -> Bounded Final Product
     |   Re-run only affected source/method/synthesis checks
     |
     v
REQUESTED RESEARCH OUTPUT + actual coverage + unresolved limitations
     |
     +-- [monitoring_agent] only for requested optional updates
     +-- Writing handoff if requested (claim IDs, locators, decisions)
```

| Phase | Agent sequence | Output |
|---|---|---|
| 1 SCOPING + ORIENTATION | Research Question → provisional RQ; Bibliography + Verification → targeted foundation and precedents; Research Question → refined scope; Research Architect → methodology; Devil’s Advocate checkpoint 1; Ethics when relevant | RQ Brief + Methodology Blueprint (confirmed vs proposed) |
| 2 INVESTIGATION + DEEP READING | Bibliography → actual search/screening/corpus → Source Verification; optional formal Risk of Bias | Search log, annotated bibliography, full/partial reading records, claim support and access limits |
| 3 ANALYSIS | Synthesis → cross-source explanation and tensions; optional appropriate Meta-analysis; Devil’s Advocate checkpoint 2 | Evidence matrix, synthesis, scope-specific gaps, warranted design implications |
| 4 COMPOSITION | Report Compiler selects actual output and applies profile | Research product or requested manuscript passage |
| 5 REVIEW | Editor-in-Chief + Ethics as relevant + Devil’s Advocate checkpoint 3 | Actionable issues, readiness and verification limits |
| 6 REVISION | Report Compiler revises within authority; re-run relevant source or method checks only as needed | Final bounded product and unresolved limitations |

Phase 1 follows the supplied v2.5 adaptation: initial scoping, actual literature orientation, conceptual clarification, refined question and final method blueprint. For an already approved question, orientation is scoped to investigation needs; no mandatory redefinition. Phases 2–3 may feed back into scoping. In RtD, actual making and documentation can expose new questions and test conjectures; revisit theory and evidence when warranted, not as a fixed linear design process. Approve only consequential changes of direction; continue reversible work.

## Operational modes (7 original modes + optional monitoring)

| Mode | Route | Output |
|---|---|---|
| full | 1–6 as applicable | Substantial research synthesis or requested report |
| quick | scoped 1 → 2 → 3/4 with verified evidence and limits | Focused brief |
| review | Source Verification + Editor + Devil’s Advocate + Ethics where relevant | Appraisal of supplied source or research product |
| lit-review | scoped 1 → 2 → 3 → 4, review appropriate to scope | Annotated bibliography/matrix, synthesis or requested passage |
| fact-check | Source Verification for specified claims | Claim-level verification report, not a full literature review |
| socratic | Mentor + Research Question + Devil’s Advocate; Architect/orientation when useful | Guided Research Plan / INSIGHT collection |
| systematic-review | 1 → protocol and eligibility → 2 documented screening and appraisal → 3 synthesis or justified pooling → 4–6 applicable reporting | Formal review with actual PRISMA/appropriate outputs, no pretended completeness |
| optional monitoring | Monitoring Agent | Real scheduled updates if available and authorised; otherwise manual protocol |

Choose by intent and existing context. Full does not mean every optional role must run. A source-reading request can use Phase 2 alone; select orientation, targeted evidence, analytical deep reading or whole-work depth according to request and material, and report actual coverage. A partial source is not fully read simply because it is available. Guide when requested or genuinely ambiguous; do not make someone with a clear question endure a Socratic interview. Before formal review, verify relevant method and reporting standards. No universal database/date/source-count quotas or evidence-grade hierarchy.

## References and practical outputs

Use [inquiry](references/inquiry.md), [discovery](references/discovery.md), [reading](references/reading.md), [evidence](references/evidence.md) and [reasoning](references/reasoning.md) for discovery, deep reading, exact support and inference. [Method fit](references/method-fit.md), [Research through Design](references/research-through-design.md), [readiness](references/readiness.md), [agency](references/agency.md) and [quality](references/quality.md) govern approach, design/participant work and consequential changes. [Quantitative](references/quantitative-inquiry.md), [qualitative](references/qualitative-inquiry.md), [mixed methods](references/mixed-methods.md) and [formal review](references/formal-review.md) are conditional. For writing use [scientific prose editor](references/scientific-prose-editor.md), [integrated authorial profile](references/authorial_voice_profile.md) and its final Humanizer diagnostic via [writing quality check](references/writing_quality_check.md). Use the profile from problem formulation and reading onward; choose actual reasoning operations rather than forced analytical labels.

Templates: [research brief](templates/research_brief_template.md), [literature matrix](templates/literature_matrix_template.md), [evidence assessment](templates/evidence_assessment_template.md), [preregistration](templates/preregistration_template.md), [systematic review protocol](templates/prisma_protocol_template.md), [formal report](templates/prisma_report_template.md). See [design inquiry example](examples/design_research_example.md).

## Handoff and failure paths

For writing handoff carry current question/aim, Methodology Blueprint, actual bibliography with version, access and exact inspection coverage, source position/argument and locators, synthesis with claim IDs, warrants, alternatives, epistemic status and provisional design implications separately, design artefact/version and documented evaluation stage, adopted decisions, residual contradictions and permissions. Do not require Academic Paper to perform the research again. The record may be shared locally or pasted manually; do not transmit private full text or raw identifiers outside authorised scope.

For inaccessible full text, distinguish metadata/abstract from source evidence and request the relevant document if needed. If findings are incompatible, compare constructs/methods/contexts before synthesis; explain unresolved disagreement. If method cannot answer the question, propose a revision rather than pretend completion. For ethics/readiness block only the affected collection or distribution step. Return actual coverage, methods, sources and limitations proportional to analytical request. Keep manuscript-ready prose separate when requested.
