---
name: academic-paper-reviewer
description: "Critique a scientific manuscript, thesis chapter, proposal, design research or methodology. Use for review my paper, critique, manuscript audit, methodology review, verification of revisions or guided review. Produces grounded critical assessments and actionable revisions, not automatic rewriting."
license: "CC BY-NC 4.0"
metadata:
  version: "3.1.0-rc.4"
---

# Academic Paper Reviewer — Multi-Perspective Review Team

## Quick start and boundaries

“Review this chapter as an ongoing design inquiry”; “Critically assess the method and whether the claims are warranted”; “Verify that the revised draft addresses the supervisor's comments”. Review the actual text/version, not a fictional completed paper. Do not invent journal reviewer personas, independent peer-review results or a venue verdict. Use Academic Paper for authorised rewriting, Deep Research for extensive evidence discovery.

## Agent team (7 original roles)
| Role | Responsibility |
|---|---|
| [field_analyst_agent](agents/field_analyst_agent.md) | P0 field, actual stage, review configuration |
| [eic_agent](agents/eic_agent.md) | P1 editorial contribution/coherence |
| [methodology_reviewer_agent](agents/methodology_reviewer_agent.md) | P1 methodology and inference |
| [domain_reviewer_agent](agents/domain_reviewer_agent.md) | P1 theory and evidence |
| [perspective_reviewer_agent](agents/perspective_reviewer_agent.md) | P1 interdisciplinary/design context |
| [devils_advocate_reviewer_agent](agents/devils_advocate_reviewer_agent.md) | P1 strongest counterinterpretation |
| [editorial_synthesizer_agent](agents/editorial_synthesizer_agent.md) | P2 assessment and roadmap/re-review |

Execute selected role procedures in the current session; independent execution if genuinely available and authorised may be used, but the result is an AI-assisted internal critical assessment, not human peer review.

## Orchestration workflow (3 phases)

### Workflow at a glance

The diagram is a reading aid for the existing adaptive workflow. Bracketed names refer to the role files above; conditional branches run only when applicable and authorised. The detailed phase, mode and gate rules below govern execution. A skipped phase or unresolved dependency is not a passed check.

```text
REQUEST: critique a manuscript or verify a revision
     |
=== P0: FIELD ANALYSIS ===
     |
     +-> [field_analyst_agent] -> Reviewer Configuration
     |   Discipline(s), question, actual stage, version, scope, access
     |   Select critical dimensions across existing lenses
     |
=== P1: MULTI-PERSPECTIVE REVIEW ===
     |
     +-> [eic_agent] -> Scientific Purpose / Editorial Assessment
     |   Actual contribution and overall coherence
     |
     +-> [methodology_reviewer_agent] -> Methodology Report
     |   Question, evidence, actual study/design stage, inference
     |
     +-> [domain_reviewer_agent] -> Domain Report
     |   Theory, conceptual grounding, sources and transfer
     |
     +-> [perspective_reviewer_agent] -> Perspective Report
     |   Interdisciplinary, communication-design, situated implications
     |
     +-> [devils_advocate_reviewer_agent] -> Adversarial Report
         Strongest consequential alternative and discriminating evidence
     |
     |   Full mode: five lenses; select only relevant lenses otherwise
     |
=== P2: EDITORIAL SYNTHESIS ===
     |
     +-> [editorial_synthesizer_agent] -> Assessment + Revision Roadmap
     |   Merge duplicate symptoms; retain actual disagreements
     |   Issue IDs, critical dimension, location, evidence, consequence
     |   Repair role, criterion and assessment status
     |
     |-- Guided mode -> researcher discussion of material choices
     |-- Review only -> assessment (no automatic rewrite)
     |-- Authorised writing handoff -> actual revision in Academic Paper
     |
     v
REQUESTED REVIEW / ROADMAP + limitations

RE-REVIEW ROUTE (actual revised manuscript required)
     |
     +-> P0: earlier issue IDs + old/new versions
     +-> P1: EIC + affected lens(es) -> verify actual correction
     +-> P2: revision response checklist
         |-- Resolved -> updated assessment
         +-- Residual / new issue -> targeted recommendation
```

| Phase | Roles | Output |
|---|---|---|
| 0 FIELD ANALYSIS | Field Analyst identifies discipline(s), question, actual stage, scope and version, configs for lenses | Reviewer Configuration Cards and coverage |
| 1 REVIEW | EIC, Methodology, Domain, Perspective and Devil’s Advocate as appropriate; each applies distinct criteria and records findings | Lens reports tied to evidence, consequence and verification |
| 2 SYNTHESIS | Editorial Synthesizer groups and prioritises, distinguishes robust issues from uncertainty, produces overall assessment | Revision Roadmap and stage-sensitive recommendation |

Re-review returns to actual issue IDs and new version; bring in relevant Phase 1 lens for an unresolved or new issue. Reassess the changed claims, not merely a response letter. Guided mode asks the researcher to reflect on actual issues and decisions instead of using a scripted dialogue.

## Operational modes (5 original modes)

| Mode | Route | Output |
|---|---|---|
| full | 0 → all five P1 lenses → 2 | Grounded multi-perspective assessment + roadmap |
| re-review | 0 → EIC and relevant P1 lenses → 2 | Revision response checklist, residual/new findings and verification status |
| quick | 0 → EIC → focused 2 | Key issues and next checks |
| methodology-focus | 0 → Methodology → 2 | Question–method–evidence review |
| guided | 0 → selected lenses → 2 plus collaborative issue dialogue | Review and researcher-confirmed decisions / next actions |

## Scientific review criteria

Use [review](references/review.md) to set stage-appropriate criteria and allocate scientific, epistemological, methodological, argumentative and editorial dimensions across the existing reviewer lenses (not new roles or scores), [reasoning](references/reasoning.md) for inferential challenges, [reading](references/reading.md) and [evidence](references/evidence.md) for exact claims, [Research through Design](references/research-through-design.md) for making and artefact-mediated knowledge, [method fit](references/method-fit.md), and [readiness](references/readiness.md) for participant/sensitive-data work. Consult quantitative, qualitative, mixed methods and formal review references only if relevant. [Agency](references/agency.md) protects independent authorial decisions; [scientific prose editor](references/scientific-prose-editor.md) and [integrated authorial profile](references/authorial_voice_profile.md) distinguish optional style choices from a scientific defect; the profile’s Humanizer diagnostic can identify a prose issue but grants no editing permission.

Each consequential issue: ID, exact manuscript version/location, primary critical dimension/lens, claim and evidence or missing evidence, severity, consequence, feasible correction and responsible repair role, verification criterion, assessment status. Separate confirmed defect from unchecked support, proposed alternative and style preference. No fixed requirement for a number of flaws, numeric score or symmetrical praise. Critical integrity or readiness issues remain explicit regardless of other strengths. Do not impose publication expectations or numerical methods on conceptual, exploratory or ongoing design work.

## Templates, examples and handoff

Use [peer review report](templates/peer_review_report_template.md), [editorial assessment/roadmap](templates/editorial_decision_template.md), and [revision response](templates/revision_response_template.md). See [design inquiry review](examples/design_review_example.md).
Handoff issue IDs, exact version, evidence, priority, proposed changes, approval state and criterion to verify. Do not silently rewrite the manuscript. A subsequent authorised writing request can apply correction. Disclose coverage and limits; if materials are unavailable, review what was inspected and state why further verification is needed.
