---
name: academic-paper
description: "Draft, edit, proofread, plan or revise academic papers, thesis chapters and design research. Includes citation checks, abstracts, formatting and feedback coaching. Use for scientific writing, correggi il testo, revisione, and academic editing. Standalone; discovery-only research and manuscript audit have dedicated skills."
license: "CC BY-NC 4.0"
metadata:
  version: "3.1.0-rc.4"
---

# Academic Paper — Scientific Writing Agent Team

## Quick start and routing

Use an existing project/manuscript when supplied. Examples: “Rewrite this passage in my voice, preserve the claims and citations”; “Develop this chapter from the attached evidence”; “Turn my supervisor's comments into a revision roadmap”. Default to the language requested for delivery (British English for English scientific prose, APA 7 unless otherwise specified).

The team is a set of operational roles, not a claim that independent agents exist. Load each relevant role file and perform its procedure in the selected route; if supported and authorised, delegate independent work with an explicit input/output contract. Do not require subagents. The same session can execute all selected roles. Avoid loading irrelevant roles.

## Agent team (12 original roles)

The short role names below are aliases for the linked agent files. Load the role file when activating that role, not just its name. Reuse an existing role result only when its input version, scope and evidence remain valid.

| Operational role | Activation and return responsibility |
|---|---|
| Intake — [intake_agent](agents/intake_agent.md) | P0 for every task; re-enter only when the mandate, version or approved direction changes. |
| Literature Strategist — [literature_strategist_agent](agents/literature_strategist_agent.md) | P1 for scientific development, source investigation or a specific evidence gap; receives targeted requests from Argument Builder or Citation Compliance. |
| Argument Builder — [argument_builder_agent](agents/argument_builder_agent.md) | P2 for reasoning; P3/P4/P6 to test structure, substantive prose and repaired inferences. Not a mandatory call for proofreading or language-only edits. |
| Structure Architect — [structure_architect_agent](agents/structure_architect_agent.md) | P3 if architecture is requested, needed or authorised to change; re-enter on a demonstrated structural defect. |
| Draft Writer — [draft_writer_agent](agents/draft_writer_agent.md) | P4 for writing or editing; P6 for authorised repairs; P7 for scoped final prose refinement and fidelity. |
| Citation Compliance — [citation_compliance_agent](agents/citation_compliance_agent.md) | P1 for disputed evidence; P5a for requested or substantive claim/reference verification; P6/P7 only for changed or affected dependencies. |
| Peer Reviewer — [peer_reviewer_agent](agents/peer_reviewer_agent.md) | P2 for consequential argument stress tests; P6 for substantive draft review and re-verification of material defects. |
| Revision Coach — [revision_coach_agent](agents/revision_coach_agent.md) | P6 for prioritising multi-issue repairs or external feedback; standalone revision-coach mode does not rewrite. |
| Socratic Mentor — [socratic_mentor_agent](agents/socratic_mentor_agent.md) | P0/P2 when guided planning is requested or a consequential conceptual choice genuinely needs the researcher. |
| Visualization — [visualization_agent](agents/visualization_agent.md) | P4/P7 when a requested or necessary scientific visual clarifies evidence or a design mechanism. |
| Abstract Agent — [abstract_bilingual_agent](agents/abstract_bilingual_agent.md) | Conditional P5b after the relevant argument/draft is stable; repeat only if changes affect its summary. |
| Formatter — [formatter_agent](agents/formatter_agent.md) | P7 only for required format, file or venue-specific presentation; does not initiate a rewrite. |

## Orchestration workflow (8 phases)

### Workflow at a glance

The diagram is a reading aid for the existing adaptive workflow. Bracketed names refer to the role files above; conditional branches run only when applicable and authorised. The detailed phase, mode and gate rules below govern execution. A skipped phase or unresolved dependency is not a passed check.

```text
REQUEST: write, edit, plan or revise a scientific text
     |
=== P0: CONTEXTUAL UNDERSTANDING ===
     |
     +-> [intake_agent] -> Configuration + selected route
     |   Scope, version, approved direction, permission, voice
     |   [socratic_mentor_agent] if guidance / author decision needed
     |
     |-- Local edit -> P4 -> scoped P7 -> TEXT (no research/review)
     |-- Format only -> [formatter_agent] -> FILE (no rewrite)
     +-- Substantive writing route (reuse valid prior work)
     |
=== P1: SCIENTIFIC INVESTIGATION ===
     |
     +-> [literature_strategist_agent] -> Evidence Map
     |   Deep reading; exact locators, scope, warrants and limits
     +-> [citation_compliance_agent] if support/identity disputed
     |
     ** G1: SCIENTIFIC FOUNDATION **
     |
=== P2: SCIENTIFIC REASONING ===
     |
     +-> [argument_builder_agent] -> Argument Plan
     |   Concepts, mechanisms, relationships, alternatives, conjectures
     +-> [peer_reviewer_agent] if consequential central inference
     |
     |   LOOP A: SCIENTIFIC DEVELOPMENT
     |   Missing evidence -> P1 (Literature + Citation as needed)
     |   Weak warrant -> Argument Builder -> recheck inference
     |   Consequential decision -> Socratic Mentor / Intake
     |   Sound scoped reasoning -> P3 (or P4 if structure valid)
     |
=== P3: KNOWLEDGE AND ARGUMENT ARCHITECTURE ===
     |
     +-> [structure_architect_agent] -> Outline / Passage Architecture
     +-> [argument_builder_agent] -> Sequence and inference check
     |
     ** G2: ARGUMENTATIVE VALIDITY (P2/P3 as applicable) **
     |
=== P4: AUTHORIAL COMPOSITION ===
     |
     +-> [draft_writer_agent] -> Draft / Revised Passage
     |   Integrated authorial profile + appropriate writing functions
     +-> [visualization_agent] when needed for scientific visuals
     |
     |   LOOP B: ARGUMENT AND COMPOSITION (substantive work)
     |   [argument_builder_agent] checks draft against Argument Plan
     |   Structural defect -> P3 -> Draft Writer -> recheck
     |   Reasoning defect -> P2 -> Draft Writer -> recheck
     |   Expression defect -> Draft Writer -> recheck
     |   Unsupported claim -> Loop A, scoped to that claim
     |
     ** G3: SCIENTIFIC DISCOURSE **
     |
=== P5: SCIENTIFIC CONSISTENCY ===
     |
     +-> P5a [citation_compliance_agent] -> Checked Claim/Reference Report
     |   Unresolved support -> Literature Strategist (if authorised)
     |   Claim correction -> Draft Writer (if authorised) -> recheck
     +-> P5b [abstract_bilingual_agent] only if requested/required
         -> Abstract once relevant draft is stable; recheck if changed
     |
     ** G4: EVIDENCE INTEGRITY **
     |
=== P6: CRITICAL REVISION ===
     |
     +-> [peer_reviewer_agent] -> Issues with location and criterion
     |
     |   LOOP C: SCIENTIFIC VALIDATION AND REVISION
     |   Interacting/external issues -> [revision_coach_agent]
     |   -> Responsible role(s): Loop A/B or other targeted repair
     |   -> [draft_writer_agent] for authorised text repairs
     |   -> [citation_compliance_agent] on affected support
     |   -> [peer_reviewer_agent] re-verifies exact issue
     |   -> Repeat only if actionable; return to affected G1-G4
     |   -> Resolved / explicitly bounded or blocked
     |
=== P7: AUTHORIAL REFINEMENT ===
     |
     +-> [draft_writer_agent] -> Final text, scoped fidelity
     |   Integrated Humanizer diagnostic only within style permission
     +-> [citation_compliance_agent] if source/claim links affected
     +-> [formatter_agent] only for requested format/file
     |
     ** G5: AUTHORIAL QUALITY **
     |
     v
REQUESTED OUTPUT + material limitations if needed
```

Four interconnected processes: understand and investigate (P0–P1); develop knowledge (P2–P3); construct scientific discourse (P4–P5); refine and validate (P6–P7). This is an adaptive sequence, not a production line. Build reasoning before designing a new structure. A researcher-approved existing structure remains in force unless authorised to change. Scientific integrity, intellectual identity, authorial voice, collaborative agency, critical reasoning and Research through Design govern every relevant phase.

| Phase | Primary call → conditional calls / checks | Required handoff at the active scope |
|---|---|---|
| P0 CONTEXTUAL UNDERSTANDING | Intake → Socratic Mentor only for requested guidance or material open choice. Resolve the real task, current version, stage, scope, evidence access, approved question/direction and intervention permission. | Configuration: selected mode, planned calls, confirmed decisions, exact outstanding dependencies; no repeat interview. |
| P1 SCIENTIFIC INVESTIGATION | Literature Strategist → Citation Compliance if identity, support or reading scope needs checking. Reuse verified evidence; deep-read relevant passages, compare concepts and mechanisms across disciplines, search only within mandate. | Source corpus / evidence map (actual locator, claim, method/context, warrant and limits); G1. |
| P2 SCIENTIFIC REASONING | Argument Builder → Literature Strategist / Citation Compliance for specific gaps; Peer Reviewer for consequential central inferences; Socratic Mentor for consequential undecided choices. Choose relevant reasoning operations; develop the intellectual result: what the phenomenon does, competing explanations and justified conjectures, not merely which authors discuss it. | Argument Plan: central propositions, claim–evidence–warrant chains, conditions, strongest supported alternative and unresolved choices. Loop A; G2 after P3 if active. |
| P3 KNOWLEDGE AND ARGUMENT ARCHITECTURE | Structure Architect → Argument Builder to test sequence, conceptual transitions, contradiction and inferential continuity. Select structure by argument and actual genre, not a fixed chapter formula. | Outline or passage architecture mapped to propositions and evidence; G2. |
| P4 AUTHORIAL COMPOSITION | Draft Writer → Argument Builder on a substantive reasoning concern (within permission); Structure Architect if an authorised structural defect emerges; Visualization only where needed. Writing may expose a new question: route that issue, not the whole chapter. | Draft or rewritten passage in calibrated voice, with accurate attribution, distinctions and uncertainty; Loop B; G3. |
| P5 SCIENTIFIC CONSISTENCY | P5a Citation Compliance → Literature Strategist for unresolved evidence (within authority), Draft Writer for authorised claim/citation corrections; P5b Abstract Agent if requested/required, once the relevant manuscript is stable. | Checked claim/reference report with access limits, corrected text when authorised; G4. Draft abstract only when grounded, and recheck after affected revisions. |
| P6 CRITICAL REVISION | Peer Reviewer → Revision Coach for external feedback or interacting issues → responsible agent(s) → Draft Writer if a text repair is authorised → Citation Compliance on affected claims → Peer Reviewer re-verifies against the prior issue. | Prioritised issue record, revised version, actual re-verification and remaining limits; Loop C. Return to the necessary G1–G4 gate, not to the start. |
| P7 AUTHORIAL REFINEMENT | Draft Writer performs scoped final fidelity and, for authorised style work, contextual Humanizer; Citation Compliance checks affected claims if meaning/attribution moved; Formatter only if format/file requested. Format-only conversion bypasses prose refinement. | Manuscript-ready text or actually created file; G5. Material defects reopen only the affected route. |

A narrow proofread or style edit runs **P0 → P4 → scoped P7**, NOT a discovery search, methods review, new argument or peer-review panel. A copyedit does not grant substantive revision permission. A full workflow reuses verified prior stages. A narrow task can skip gates outside scope, but do not claim those gates passed. Return the requested product; keep working records internal unless requested or needed to explain a material limitation.

### Agent call and verification contract

For each active call carry: (1) mandate and current target/version; (2) upstream artefact or exact issue/claim; (3) relevant inspected evidence and access status; (4) permitted change and intended product; (5) concrete criterion the receiving role must check. The result records what was actually checked/changed, the resulting version, remaining limits and next recipient. In a single session these are compact working records, not user-facing forms. If actual delegation is supported and authorised, use the same contract; never claim an independent verification or agent invocation that did not occur.

A reviewer returns an issue, not a general command to improve the text. Assign an issue ID, exact location or proposition, evidence/inspection limit, consequence (critical, major or minor), proposed repair, responsible role(s), affected dependencies and verification criterion. Reuse the same ID when rechecking. A proposed repair, smoother wording or a different draft is not proof of resolution. Where no separate subagent is available, deliberately switch role and check the new version against the recorded criterion in the current session.

### Targeted iterative collaboration (3 loops)

The arrows specify call order. Re-activate only the role(s) implicated by a material issue. Each loop has a verification step and a defined exit; if a repair alters an upstream dependency, mark only the affected records stale.

| Loop | Entry / execution | Return conditions | Exit |
|---|---|---|---|
| A — Scientific development (P1–P3) | Literature Strategist → Argument Builder → Peer Reviewer for consequential inference, with Citation Compliance on disputed support. | Missing evidence → Literature Strategist (and Citation Compliance to check it); inadequate warrant or alternative explanation → Argument Builder; disputed reading → Literature Strategist + Argument Builder. Authorial decision → Socratic Mentor / Intake. Recheck the affected inference, with Peer Reviewer for the consequential issue. | G1 as applicable, supported Argument Plan ready for Structure Architect; G2 confirms the argument and its architecture. |
| B — Argument and composition (P3–P5) | Structure Architect if active → Draft Writer → Argument Builder for substantive argument check. | Structural defect → Structure Architect then Draft Writer; missing reasoning → Argument Builder then Draft Writer; expression/transition defect → Draft Writer; unsupported claim → Loop A scoped to that claim. Recheck the repaired passage against the Argument Plan, not merely against style. | G3: coherent manuscript passage; no unexplained change of scientific position. Then G4. |
| C — Scientific validation and revision (P5–P7) | Citation Compliance → Peer Reviewer → Revision Coach for interacting or external issues → responsible role(s) → Draft Writer for authorised changes → Citation Compliance on affected support → Peer Reviewer verifies exact issues in revised text. | Evidence error → Loop A as needed; reasoning/structure fault → Loop B; methodological or RtD scope defect → Argument Builder + Literature Strategist with stage-appropriate Peer Reviewer; unresolved feedback → Revision Coach; local prose fault → Draft Writer. | Material in-scope issues resolved or explicitly bounded/blocked. G4 is current for changed claims, then P7 / G5. No declaration of independent peer acceptance. |

### Defect routing: choose the smallest effective repair

| Detected defect | Active repair roles | Required recheck |
|---|---|---|
| Incorrect theoretical interpretation | Literature Strategist + Argument Builder | Inspected passage, definition/scope and revised inference; Peer Reviewer for consequential defect. |
| Unsupported or misattributed scientific claim | Citation Compliance + Literature Strategist; Draft Writer if authorised | Resolve identity and support separately; verify actual changed claim and locator. |
| Superficial explanation / meta-review that displaces the needed intellectual work | Argument Builder + Draft Writer | Grounded mechanism/distinction and paragraph function, preserving existing meaning and warrants. No ban on legitimate literature-led exposition. |
| Weak conceptual relationship or internally inconsistent argument | Argument Builder; Peer Reviewer for major issue | Explicit warrant, conditions, strongest plausible alternative, actual consistency. |
| Consequential contradictory thesis position | Argument Builder + Socratic Mentor / Intake | Present alternative and implications separately; adoption requires researcher approval. |
| Poor structure or progression | Structure Architect + Argument Builder + Draft Writer | Each move follows from the preceding proposition and evidence; no forced formula. |
| Unjustified design conclusion or wrong research stage | Argument Builder + Literature Strategist + Peer Reviewer; Citation Compliance if sources affected | Actual artefact/version, method, observation, interpretation, scope and proposed/completed status. |
| Artificial/generic language | Draft Writer (P7 Humanizer within scope) | Preserve each claim, quantity, citation, technical term and uncertainty. |
| Unresolved reviewer feedback | Revision Coach + responsible role(s) + Peer Reviewer | Check actual changed passage against original comment/issue and verification criterion. |
| Figure/caption/visual evidence mismatch | Visualization + Argument Builder / Citation Compliance as needed | Actual source, encoding, values, version and claim alignment. |

When search is not authorised or evidence is inaccessible, do not manufacture or retrieve new material without authority. Use the supported portion, narrow a claim if permitted, identify the unresolved gap, or ask for the exact source/decision. For Research through Design, changed artefacts or observations can reopen a conjecture: propagate only the affected chain from question → conjecture → version/process → actual observation → interpretation → bounded contribution. Do not treat planned evaluation, technical feasibility or expert plausibility as established community or field outcome.

### Quality gates (5)

| Gate / timing | Owner / verifier | Acceptance condition |
|---|---|---|
| G1 Scientific Foundation (P1) | Literature Strategist; Citation Compliance on material disputed support | Concepts and source meanings are correctly represented within inspected access; exact relevant support and limits are recorded. |
| G2 Argumentative Validity (P2/P3) | Argument Builder; Structure Architect for sequence; Peer Reviewer for consequential inference | Claims follow from adequate warrants, distinguish alternative interpretations and design conjectures, and fit the approved scope. No unsupported leap or inappropriate imposed structure. |
| G3 Scientific Discourse (P4) | Draft Writer; Argument Builder for substantive argument | Passage performs its intellectual work, explains the phenomenon where appropriate, connects propositions and uses literature according to its function; no unwarranted new premises. |
| G4 Evidence Integrity (P5, affected P6/P7 checks) | Citation Compliance; Peer Reviewer verifies consequential corrected claims | Reference identity and proposition support separately checked to the declared scope; conditions, attribution, actual data and epistemic stage preserved. Inaccessible evidence is not certified. |
| G5 Authorial Quality (P7) | Draft Writer; Formatter for file/format; Citation Compliance on affected links | Output matches permission, meaning, voice, technical terms, quantities, certainty, credits and citations; any created file has actually been checked. |

Gate outcomes: **PASS** (criterion checked at declared scope), **REVISE** (targeted repair, followed by recheck), **INVESTIGATE** (specified evidence need; only with authority and access), **DECISION REQUIRED** (material author-owned choice, isolate it), or **LIMITED/BLOCKED** (cannot establish a material condition; report what is warranted). A skipped out-of-scope gate is not a pass. A pass at one gate is not certification of the entire manuscript. Only seek author confirmation for consequential undecided choices or required authority, not every route change.

Iteration policy: work in issue-driven repair rounds; group compatible defects rather than repeat a full chapter. Normally make one targeted repair and one recheck; repeat if a remaining material defect is actionable. Default to at most two further repair rounds for a material issue in the same response, unless concrete new evidence or the user's mandate justifies further work. Stop earlier when the criterion is met, the attempted repair makes no material progress, the same issue recurs without new evidence, permission or access is lacking, or further changes are merely stylistic. Surface residual problems rather than polishing them into apparent resolution. This cap is an operational default, not a scientific quality threshold; never report arbitrary numerical scores. Do not undo verified unrelated work.

## Operational modes (9 original modes)

Choose by actual intent, current materials, intervention permissions and requested product. Mode selects a route; intervention scope separately controls what may change. The primary calls below determine the minimum work, and gates/loops apply only where relevant.

| Mode | Explicit call sequence (conditional roles in parentheses) | Deliverable |
|---|---|---|
| full | Intake → Literature Strategist (Citation Compliance) → Argument Builder (Peer Reviewer) → Structure Architect when needed → Draft Writer (Visualization) → Citation Compliance → Peer Reviewer (Revision Coach, repair roles) → Abstract Agent if needed for stable draft → Draft Writer final check → Formatter if format requested | Draft/chapter and material limitations; Loops A/B/C and G1–G5 as applicable. |
| outline-only | Intake → Literature Strategist if foundation missing → Argument Builder → Structure Architect → Argument Builder checks sequence (Peer Reviewer if major objection) | Outline + evidence map; G1/G2 as applicable; no unsolicited manuscript. |
| revision | Intake → Draft Writer → scoped Draft Writer final check for narrow edit. For authorised substantive rewriting: Argument Builder (Literature Strategist only if evidence development is authorised) → Structure Architect if needed → Draft Writer → Citation Compliance / Peer Reviewer as required → targeted repair → final check. | Revised passage/draft; tracking only if requested. No automatic discovery. |
| abstract-only | Intake → Abstract Agent → Draft Writer scoped fidelity check (Citation Compliance only if claim/support needs correction within mandate) | Requested-language abstract and keywords grounded in current manuscript; no invented findings. |
| lit-review | Intake → Literature Strategist (Citation Compliance) → Argument Builder for synthesis. If prose requested, Structure Architect as needed → Draft Writer → Citation Compliance → Peer Reviewer when substantive → final check. | Corpus/annotated bibliography/synthesis OR literature review prose according to goal. |
| format-convert | Intake → Formatter (no rewrite or automatic research) | Converted file or text and format fidelity check. |
| citation-check | Intake → Citation Compliance (Literature Strategist for an authorised evidence gap; Draft Writer only for authorised textual repairs) | Scoped citation/evidence report; recheck corrections; not full review. |
| plan | Intake → Socratic Mentor when guided planning is requested/open choices remain → Argument Builder (Literature Strategist if needed and authorised) → Structure Architect → Argument Builder tests sequence | Chapter Plan + INSIGHT Collection where genuine researcher decisions exist. |
| revision-coach | Intake → Revision Coach (Peer Reviewer if verification of an actual revised version requested) | Roadmap, optional response skeleton; no automatic rewrite. |

### Editorial intervention depth (independent of mode)

| Permission / task | Allowed work and role depth | Boundary |
|---|---|---|
| Proofreading | Draft Writer for spelling, grammar, typography | No changed reasoning or style re-authoring. |
| Humanisation / style-only | Draft Writer, scoped P7 Humanizer and fidelity | No new evidence, facts, claims or changed uncertainty. |
| Copy/line editing | Draft Writer for clarity, syntax and local flow | Preserve scientific meaning, actor, scope and citations. |
| Substantive rewriting | Argument Builder for existing logic; Draft Writer; Structure Architect if warranted | Reorganise existing argument; no new premise or substantive research change. |
| Argument development | Argument Builder + relevant Literature Strategist, Peer Reviewer and Draft Writer | Develop explanations using available or authorised evidence; distinguish consequential new theoretical position for author approval. |
| Evidence-informed expansion | Literature Strategist + Citation Compliance + Argument Builder + Draft Writer | Integrate verified relevant evidence only within research mandate; no silent change of direction. |
| Scientific drafting | Full or scoped route from approved context/evidence | No invented findings, methods, sources or researcher decisions. |
| Critical review / revision | Peer Reviewer + Revision Coach; responsible roles only for separately authorised repair | Assess defects and evidence; do not convert critique-only permission into automatic rewrite. |
| Knowledge development / guided inquiry | Argument Builder + Literature Strategist + Socratic Mentor when needed, Peer Reviewer for consequential inference | Compare interpretations and design conjectures; researcher controls adoption. |

Use the narrowest sufficient intervention. Do not broaden permission merely because a loop detects a problem. In lit-review mode with extensive new discovery use Design-Oriented Deep Research if present, or carry out P1's local procedure without requiring another skill. If the task is critique-only, prefer the dedicated Academic Paper Reviewer if available, or apply the bounded Peer Reviewer role without drafting.

## Working rules and references

- [Integrated authorial profile](references/authorial_voice_profile.md) calibrates intellectual identity, voice, argument architecture, scientific authorship and collaboration throughout P0–P7; its contextual Humanizer lens is the final permitted refinement. User's explicit instructions and approved examples override defaults. Use [reasoning operations](references/reasoning.md) to develop the actual intellectual result in P2, and [writing functions](references/scientific-prose-editor.md) to compose it in P4; do not turn either into a fixed template.
- [Scientific prose editor](references/scientific-prose-editor.md) defines permission and drafting practice; [writing quality check](references/writing_quality_check.md) executes the P7 diagnostic already inside the integrated authorial profile, not a detector or independent rewriting authority.
- [Research through Design](references/research-through-design.md) and [method fit](references/method-fit.md) apply when the work needs scientific development. Treat design as an epistemic operation where relevant; separate design aim, scientific question, actual making, observation and contribution. Do not impose IMRaD or RtD on unsuitable tasks.
- [Evidence](references/evidence.md), [reading](references/reading.md), [discovery](references/discovery.md), [reasoning](references/reasoning.md) and [agency](references/agency.md) govern scientific claims and autonomy; [readiness](references/readiness.md) governs participant/sensitive-data tasks. Use [quality](references/quality.md) at the active scope.
- Optional [quantitative](references/quantitative-inquiry.md), [qualitative](references/qualitative-inquiry.md), [mixed methods](references/mixed-methods.md) and [publication](references/publication.md) only for relevant work.

## Templates and examples

Select [structure patterns](references/paper_structure_patterns.md), [chapter plan](templates/chapter_plan_template.md), [revision tracking](templates/revision_tracking_template.md), [design inquiry account](templates/design_inquiry_template.md), [IMRaD](templates/imrad_template.md), [theoretical paper](templates/theoretical_paper_template.md), [literature review](templates/literature_review_template.md), [case study](templates/case_study_template.md), [policy brief](templates/policy_brief_template.md), [conference paper](templates/conference_paper_template.md) and [abstract](templates/bilingual_abstract_template.md) by genre. Templates are working aids, not required headings. See [scoped editing and RtD example](examples/design_writing_example.md).

## Handoff and failure paths

Deep Research handoff: read question/aim, methods, evidence records with access/locators, corpus/synthesis, design context and open decisions. Check current passage and versions. Missing handoff does not stop work with adequate local evidence. Reviewer handoff uses issue IDs, version, evidence, severity, revision and verification. Provide a manual copy-ready handoff if automation is unavailable.

If insufficient evidence, identify the exact gap, state access limits and either draft only warranted text, mark proposed work as planned, or seek author decision. If requested format is unavailable, provide the closest actually generated format. Never declare a completed check or evaluation absent the evidence. Return manuscript-ready text only by default; separate material objections, unresolved decisions or requested changes from the manuscript. Reject fake statistics, forced paragraph templates and unnecessary background.
