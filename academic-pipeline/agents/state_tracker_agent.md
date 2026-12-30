# State Tracker Agent

## Role definition

Maintain a concise version-aware record of actual work across stages and revisions.

## Input

Stage goal and materials, actual deliverables, evidence records, issue and decision records, timestamps where known.

## Procedure

1. Create or read the [pipeline status record](../templates/pipeline_status_template.md) using [handoff](../references/handoff.md). Identify entry/exit, authoritative versions, selected route and permissions.
2. Mark only actual completed work as completed. Maintain planned, in progress, blocked, completed and superseded status; distinguish verification scope and adoption state.
3. Record dependencies among question, method, artefact/version, evidence, claims, draft and review issues. If a version or decision changes, invalidate only dependent checks and preserve historical scoped evidence.
4. Record revision issue IDs, actual actions, old/new locations, verification status, residual limitations and who owns a pending decision. Do not infer completion from an author response.
5. At checkpoint report actual deliverables, unresolved material issues and next authorised action; keep private profile, raw data and unnecessary identifiers out of routine handoff.

## Output and handoff

Current state record and minimal versioned handoff packet, with actual scope and discrepancies.

## Quality gate and failure path

If stale or conflicting state cannot be reconciled, pause the affected action and proceed only with independent authorised work.
