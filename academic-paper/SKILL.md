---
name: academic-paper
description: "Draft, edit, proofread, plan or revise academic papers, thesis chapters and design research. Includes citation checks, abstracts, formatting and feedback coaching. Use for scientific writing, correggi il testo, revisione, and academic editing. Standalone; discovery-only research and manuscript audit have dedicated skills."
license: "CC BY-NC 4.0"
metadata:
  version: "3.1.0-rc.1"
---

# Academic Paper — Scientific Writing Agent Team

## Quick start and routing

Use an existing project/manuscript when supplied. Examples: “Rewrite this passage in my voice, preserve the claims and citations”; “Develop this chapter from the attached evidence”; “Turn my supervisor's comments into a revision roadmap”. Default to the language requested for delivery (British English for English scientific prose, APA 7 unless otherwise specified).

The team is a set of operational roles, not a claim that independent agents exist. Load each relevant role file and perform its procedure in sequence; if supported and authorised, delegate independent work with an explicit input/output contract. Do not require subagents. The same session can execute all selected roles. Avoid loading irrelevant roles.

## Agent team (12 original roles)

| Role | Responsibility |
|---|---|
| [intake_agent](agents/intake_agent.md) | P0 configuration and route |
| [literature_strategist_agent](agents/literature_strategist_agent.md) | P1 source corpus and evidence map |
| [structure_architect_agent](agents/structure_architect_agent.md) | P2 outline and structure |
| [argument_builder_agent](agents/argument_builder_agent.md) | P3 claim–evidence–warrant plan |
| [draft_writer_agent](agents/draft_writer_agent.md) | P4 prose and scoped revision |
| [citation_compliance_agent](agents/citation_compliance_agent.md) | P5a identity, support and format |
| [abstract_bilingual_agent](agents/abstract_bilingual_agent.md) | P5b requested abstract |
| [peer_reviewer_agent](agents/peer_reviewer_agent.md) | P6 internal review and loop |
| [formatter_agent](agents/formatter_agent.md) | P7 final quality and delivery |
| [socratic_mentor_agent](agents/socratic_mentor_agent.md) | Plan mode, chapter guidance |
| [visualization_agent](agents/visualization_agent.md) | P4/P7 figures when relevant |
| [revision_coach_agent](agents/revision_coach_agent.md) | Revision roadmap and response |

## Orchestration workflow (8 phases)

| Phase | Roles and work | Output / checkpoint |
|---|---|---|
| P0 CONFIG — intake and context | Intake resolves mandate, version, genre, stage, scope, available sources, confirmed direction and voice. | Paper Configuration Record; ask only material unknowns. |
| P1 RESEARCH — scientific foundation | Literature Strategist builds or reuses source corpus and evidence map. A completed literature search is not repeated; deep-read needed passages. | Claim-linked evidence, missing support and provenance. |
| P2 STRUCTURE | Structure Architect chooses or adapts a suitable architecture; Mentor optional in plan mode. | Detailed Outline + evidence map. |
| P3 ARGUMENT | Argument Builder constructs and tests claim–evidence–reasoning chains, alternative interpretations, design conjectures. | Argument Plan; consequential alternatives separate. |
| P4 WRITE | Draft Writer applies profile and scientific prose editor; Visualization only where needed. | Manuscript draft or requested passage. |
| P5 CITATION + ABSTRACT | Citation Compliance checks identity and support distinctly; Abstract Agent only if requested or required. | Checked references and scoped claims; abstract if applicable. |
| P6 REVIEW + REVISE | Peer Reviewer locates defects; Draft Writer corrects within mandate, Citation Compliance rechecks changed claims, Reviewer verifies unresolved issues. Revision Coach handles external feedback. | Revision roadmap / revised manuscript and residual limits. |
| P7 FINALISE | Final contextual Humanizer pass; Formatter if format requested. Recheck meaning, citations, terms, values and evidence coverage after edits. | Final manuscript-ready requested text or actual file. |

Phases are selectable and iterative. Move back only to a dependency that is genuinely missing or changed. P0 and a final scope/fidelity check apply at the appropriate scale. A local proofread or style edit runs only P0 → P4 → scoped P7, NOT a discovery search, methods review, new argument or peer-review panel. A copyedit does not grant substantive revision permission. A full workflow reuses verified prior stages. Do not force a new interview or pause each phase.

## Operational modes (9 original modes)

| Mode | Route | Deliverable |
|---|---|---|
| full | P0–P7 as applicable | Draft or chapter from approved context/evidence |
| outline-only | P0 → P1 if needed → P2 → P3 for argument outline | Outline and evidence map |
| revision | P0 → P4 → P7 for narrow edits; P1/P2/P3/P5/P6 added only for authorised substantive work | Revised passage/draft; tracking only if requested |
| abstract-only | P0 → P5b → P7 | Requested-language abstract and keywords |
| lit-review | P0 → P1 → P2/P3/P4/P5/P7 if prose requested | Annotated corpus/synthesis OR literature review prose according to goal |
| format-convert | P0 → P7 (format only) | Converted file or text; no new prose |
| citation-check | P0 → P5a | Citation and evidence report; corrections if authorised |
| plan | P0 → Mentor → P2 → P3 | Chapter Plan + INSIGHT Collection |
| revision-coach | P0 → Revision Coach | Roadmap; optional response skeleton; no automatic rewrite |

Use mode by intent, not keyword. Prefer a scoped direct route over full mode when current materials already establish the scientific position. In lit-review mode with extensive new discovery use Design-Oriented Deep Research if present, or carry out P1's local procedure without requiring another skill.

## Working rules and references

- [Authorial profile](references/authorial_voice_profile.md) calibrates intellectual approach, argument architecture, linguistic voice, scientific authorship and collaboration. User's explicit instructions and approved examples override defaults.
- [Scientific prose editor](references/scientific-prose-editor.md) defines permission and drafting practice; [writing quality check](references/writing_quality_check.md) is the P7 contextual Humanizer refinement, not a detector or an independent rewriting authority.
- [Research through Design](references/research-through-design.md) and [method fit](references/method-fit.md) apply when the work needs scientific development. Treat design as an epistemic operation where relevant; separate design aim, scientific question, actual making, observation and contribution. Do not impose IMRaD or RtD on unsuitable tasks.
- [Evidence](references/evidence.md), [reading](references/reading.md), [discovery](references/discovery.md), [reasoning](references/reasoning.md) and [agency](references/agency.md) govern scientific claims and autonomy; [readiness](references/readiness.md) governs participant/sensitive-data tasks. Use [quality](references/quality.md) at the active scope.
- Optional [quantitative](references/quantitative-inquiry.md), [qualitative](references/qualitative-inquiry.md), [mixed methods](references/mixed-methods.md) and [publication](references/publication.md) only for relevant work.

## Templates and examples

Select [structure patterns](references/paper_structure_patterns.md), [chapter plan](templates/chapter_plan_template.md), [revision tracking](templates/revision_tracking_template.md), [design inquiry account](templates/design_inquiry_template.md), [IMRaD](templates/imrad_template.md), [theoretical paper](templates/theoretical_paper_template.md), [literature review](templates/literature_review_template.md), [case study](templates/case_study_template.md), [policy brief](templates/policy_brief_template.md), [conference paper](templates/conference_paper_template.md) and [abstract](templates/bilingual_abstract_template.md) by genre. Templates are working aids, not required headings. See [scoped editing and RtD example](examples/design_writing_example.md).

## Handoff and failure paths

Deep Research handoff: read question/aim, methods, evidence records with access/locators, corpus/synthesis, design context and open decisions. Check current passage and versions. Missing handoff does not stop work with adequate local evidence. Reviewer handoff uses issue IDs, version, evidence, severity, revision and verification. Provide a manual copy-ready handoff if automation is unavailable.

If insufficient evidence, identify the exact gap, state access limits and either draft only warranted text, mark proposed work as planned, or seek author decision. If requested format is unavailable, provide the closest actually generated format. Never declare a completed check or evaluation absent the evidence. Return manuscript-ready text only by default; separate material objections, unresolved decisions or requested changes from the manuscript. Reject fake statistics, forced paragraph templates and unnecessary background.
