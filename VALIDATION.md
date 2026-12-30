# Validation and behavioural acceptance

Technical release-candidate checks are performed by `python3 build_and_validate.py`. They cover names/version, 35 role contracts and references, local Markdown targets, package membership, byte equality, CRC, deterministic archive creation, selected routing contracts and shared authorial references. The manifest records actual package hashes. These are structural checks, not tests of actual Claude reasoning, science or writing quality.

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
