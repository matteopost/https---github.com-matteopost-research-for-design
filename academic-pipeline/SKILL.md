---
name: academic-pipeline
description: "Coordinate optional academic research, writing, review, revision and integrity stages, including mid-entry, external feedback and manual handoff. Use only for explicit cross-stage orchestration, not routine standalone research or editing."
license: "CC BY-NC 4.0"
metadata:
  version: "3.1.0-rc.4"
---

# Academic Pipeline — Optional Research Workflow Orchestrator

## Quick start

“Start at WRITE using my finished research”; “I have a revised chapter and reviewer comments; verify then finalise”; “Coordinate all stages for this research project”. This skill is optional. Do not invoke it automatically for Research, Writing or Reviewer requests. Do not force work through earlier phases or require separate skill installation.

## Agent team (3 original roles)

| Role | Responsibility |
|---|---|
| [pipeline_orchestrator_agent](agents/pipeline_orchestrator_agent.md) | Entry, stage execution, adaptive checkpoints |
| [state_tracker_agent](agents/state_tracker_agent.md) | Versioned scope, decisions and handoff state |
| [integrity_verification_agent](agents/integrity_verification_agent.md) | Pre-review and final factual/claim checks |

## Pipeline stages (10 original identifiers)

| Stage | Name | Role / Skill and deliverable |
|---|---|---|
| 1 | RESEARCH | Design-Oriented Deep Research: RQ Brief, methodology, bibliography, synthesis |
| 2 | WRITE | Academic Paper: plan, full or scoped drafting; current manuscript |
| 2.5 | INTEGRITY | Integrity Verification: pre-review reference/claim/data audit |
| 3 | REVIEW | Academic Paper Reviewer: assessment, issue IDs and revision roadmap |
| 4 | REVISE | Academic Paper revision/coaching: actual authorised changes and response |
| 3' | RE-REVIEW | Reviewer re-review: verify exact earlier issues and new ones |
| 4' | RE-REVISE | Academic Paper: additional warranted revisions if needed |
| 4.5 | FINAL INTEGRITY | Integrity Verification: audit final scoped claims/references and changed dependencies |
| 5 | FINALISE | Academic Paper format-convert or authorised final editing; recheck content after editing |
| 6 | PROCESS SUMMARY | Optional Orchestrator/State Tracker: actual process record, decisions, limitations |

## Orchestrator workflow and state transitions

### Workflow at a glance

The diagram is a reading aid for the existing adaptive workflow. Bracketed names refer to the role files above; conditional branches run only when applicable and authorised. The detailed phase, mode and gate rules below govern execution. A skipped phase or unresolved dependency is not a passed check.

```text
EXPLICIT PIPELINE REQUEST
     |
     +-> [pipeline_orchestrator_agent]
     |   Detect requested entry/exit, materials, scope and permission
     +-> [state_tracker_agent]
     |   Versions, completed work, decisions and pending dependencies
     |
     |   Enter at any selected stage; stop at requested exit.
     |   Update tracker after actual stage outputs.
     |
=== STAGE 1: RESEARCH ===
     |
     +-> Design-Oriented Deep Research -> RQ / Evidence / Synthesis
     |
=== STAGE 2: WRITE ===
     |
     +-> Academic Paper -> Current Manuscript
     |
=== STAGE 2.5: INTEGRITY (PRE-REVIEW) ===
     |
     +-> [integrity_verification_agent] -> Scoped Claim/Evidence Audit
     |   Material issue -> affected role/stage -> recheck or blocked
     |
=== STAGE 3: REVIEW ===
     |
     +-> Academic Paper Reviewer -> Issues + Revision Roadmap
     |
     |-- No material revision needed ---------------------> 4.5
     |
=== STAGE 4: REVISE (IF WARRANTED) ===
     |
     +-> Academic Paper -> Authorised Revision / Response
     |
=== STAGE 3': RE-REVIEW (IF CHANGED) ===
     |
     +-> Academic Paper Reviewer -> Actual Issue Re-verification
     |-- No unresolved material issue --------------------> 4.5
     |
=== STAGE 4': RE-REVISE (IF NEEDED) ===
     |
     +-> Academic Paper -> Additional Authorised Repair
     |   Changed dependencies -> check affected issue again (3')
     |
=== STAGE 4.5: FINAL INTEGRITY ===
     |
     +-> [integrity_verification_agent] -> Final Scoped Audit
     |   Unresolved material issue -> needed prior work / blocked
     |
=== STAGE 5: FINALISE ===
     |
     +-> Academic Paper -> Requested Text/File + Post-edit Fidelity
     |
=== STAGE 6: PROCESS SUMMARY (OPTIONAL) ===
     |
     +-> [pipeline_orchestrator_agent] + [state_tracker_agent]
         Actual process, decisions and residual limitations
     |
     v
REQUESTED EXIT

At any stage: unavailable skill -> authorised local work or manual handoff
              consequential decision -> researcher approval
              stale version -> recheck only dependent work
```

1. INTAKE: detect user-requested stage/output and materials. Confirm only substantive unknowns; do not assume completion from a draft.
2. SELECT: choose modes and required stages. For complete research-to-finalisation use stages 1 → 2 → 2.5 → 3 → 4 (if revision needed) → 3' (if changed) → 4' (if material issues) → 4.5 → 5; optional 6. A reintroduced major issue can reopen a relevant stage. For a partial goal enter and stop where requested.
3. EXECUTE: orchestrator uses relevant skill where genuinely available, following its own mode routing, or performs authorised local task / produces a manual handoff. Reuse existing verified material where exact versions and scope apply. No made-up dispatch, autonomous timers or tools.
4. TRANSITION: update tracker and parent dependencies. Provide concise status of actual output, remaining issues and next action. Continue authorised reversible work; seek researcher approval for consequential change, irreversible action, publication or participant activity, or unresolved scope.
5. INTEGRITY: pre-review and final checks in full pipeline. A partial task not requesting a comprehensive audit does not claim one. Distinguish source existence, metadata, access, claim support and actual data. Material unresolved issues prevent certification, not all unrelated work.
6. EXTERNAL REVIEW: preserve actual feedback, map IDs and scope, plan responses with revision coaching, adopt substantive changes only when authorised, recheck actual revision; human reviewers decide acceptance.

## Mid-entry, revision loops and handoff

Use [handoff](references/handoff.md), [agency](references/agency.md), [evidence](references/evidence.md) and [quality](references/quality.md). [Pipeline status](templates/pipeline_status_template.md) records current versions, actual output and unresolved decisions. [State machine](references/pipeline_state_machine.md) specifies branches and checks. See [mid-entry example](examples/mid_entry_example.md).

For research through design, earlier inquiry may reopen when actual making or feedback reveals a different question. Do not automatically revise adopted premises; record which claims and evidence depend on the change. A prototype's existence or planned expert review does not certify its efficacy. Preserve stage and evaluation status in every handoff. Use short status messages, not mandatory dashboards or scores. If an automated handoff is unavailable, supply a paste-ready prompt with scope/version and the actual materials required.
