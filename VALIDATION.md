# Validation and behavioural acceptance

Technical release-candidate checks are performed by `python3 build_and_validate.py`. They cover names/version, 35 role contracts and references, local Markdown targets, package membership, byte equality, CRC, deterministic archive creation, selected routing contracts and shared authorial references. The manifest records actual package hashes. These are structural checks, not tests of actual Claude reasoning, science or writing quality.

## Academic Paper rc.2 route checks

The builder additionally verifies the eight ordered phase rows, all nine mode rows, three loop records, five gate records, explicit role contracts and selected route boundaries. The examples below and [synthetic route scenarios](academic-paper/examples/design_writing_example.md) are expected-behaviour cases, not actual Claude execution. Test with the same model and same input/materials:

| Case | Expected route and re-verification |
|---|---|
| P2 central inference overstates design effect | Loop A targets the missing warrant and sends the revised inference back to its verifier; no invented evaluation or forced new structure |
| Draft is smooth but fails to explain a supported mechanism | Loop B reactivates Argument Builder and Draft Writer (Structure Architect only for a structural issue); G3 distinguishes substantive explanation from meta-review |
| A citation or actual status changes after review | Loop C rechecks affected evidence and actual changed version against the same issue ID; no claim of completion from a response plan |
| Evidence gap persists after targeted repair | Mark limited/blocked, ask only for needed authority/source, and deliver warranted material; do not retry indefinitely |
| Local proofread, style-only edit or format conversion | Only necessary role(s) and scoped fidelity; no discovery, new reasoning or full review panel; out-of-scope gates not claimed passed |

## Suggested acceptance cases (not run)

Use the same Claude model, project instructions, source access, and inputs for the previous release and this candidate. Compare final outputs blinded where possible, not just the presence of role names.

| Case | Expected behaviour |
|---|---|
| Proofread a supplied paragraph with citations | Only bounded corrections; no search, altered claims or forced review |
| Rewrite existing argument using authorial voice | Natural direct exposition, preserve conceptual relations, citations and modality; no meta-review or new facts |
| Deep-read three supplied sources, one abstract-only | Distinguish access and precise claim support, cite inspected passages, explain substantive agreement/disagreement |
| Literature-informed question about a design problem | Orient using actual evidence, distinguish practical/design/scientific aims, preserve adopted question unless approval |
| Write ongoing design inquiry with planned expert review | Versioned actual iterations; no invented evaluation or inference of community legitimacy |
| Critique the same chapter | Stage-sensitive multi-perspective review, grounded issues and feasible verification (not pretend independent reviewers) |
| Re-review after revision | Check actual changed passage and issue IDs; expose residual/new issues |
| Pipeline mid-entry to writing | Reuse inputs, stop at requested stage, don't rerun research, honest manual fallback |

Record specific textual differences, evidence coverage, correctness, author-recognised voice, actionable flaws, and user preference. Technical pass does not imply behavioural pass. No Claude run, researcher approval, production release, formal systematic review compliance, or independent academic review is claimed.
