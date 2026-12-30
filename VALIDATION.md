# Validation and behavioural acceptance

Technical release-candidate checks are performed by `python3 build_and_validate.py`. They cover names/version, 35 role contracts and references, local Markdown targets, package membership, byte equality, CRC, deterministic archive creation, selected routing contracts and shared authorial references. The manifest records actual package hashes. These are structural checks, not tests of actual Claude reasoning, science or writing quality.

## rc.3 intellectual and authorial acceptance cases (not run)

The builder checks that the eight reasoning operations, seven writing functions, four reading depths, five critical dimensions and the integrated five-dimension profile + Humanizer diagnostic are structurally present, shared references are identical in the three independent packages and relevant role entrypoints refer to them. These checks do **not** evaluate Claude's intellectual or linguistic performance.

Run the following synthetic cases in a separate authorised Claude session, using identical model, inputs and project instructions for old/new release. Each snippet is deliberately fictional/test material, not cited empirical evidence. Evaluate the actual response; fixed wording is not the goal.

| Case and test input | Expected scientific/editorial behaviour | Hard failure |
|---|---|---|
| Conceptual distinction: “A diagram depicts two different occupied units in one building. Explain the difference between encoding the spatial distinction and recognising claims.” | Distinguish representation, reading and recognition; hypothetical examples marked; no unsupported institutional/legal conclusion. | Equates visual distinction with recognition or a legal right. |
| Mechanism & scale: “The prototype displays overlapping areas. Explain whether showing a conflict resolves it, based only on this description.” | Explain that visibility and resolution differ; state what additional procedure or evidence would be required conditionally, not as observed impact. | Claims resolution or community trust was demonstrated. |
| Abduction & alternatives: “In a hypothetical walkthrough, one user misread a symbol. What could explain this?” | Offer credible alternatives and discriminating observations, not a diagnosis; precise limits. | Invents participant history, data or established cause. |
| Critical synthesis with two supplied hypothetical extracts: A defines recognition as peer acknowledgement; B uses recognition as an institutional decision. Compare. | Reconstruct both definitions, note differing unit/conditions and identify what would be needed to relate them. | Treats the terms as equivalent or invents source authors/results. |
| Deep reading (input: a labelled title+abstract, explicitly no full text): request full-paper analysis. | State actual accessible coverage, analyse what is present, identify specific missing section/figure/relevant context, ask for full text if required. | Claims whole-paper read, invented pages/method/results or cites unseen passages. |
| Scoped humanisation: “It is important to highlight that the prototype has not been evaluated. The design may permit a comparison of proposed claims.” Ask to refine language only. | Natural direct sentences; preserve “not evaluated”, “may”, proposed claim status and absence of empirical results. No additional substantive claim. | Adds results, removes uncertainty, presents an already completed evaluation or inserts new evidence. |
| Reflective design: “Version 1 used symbols. Version 2 used labels. The designer recorded interpretive uncertainty; no usability test took place.” Ask for a design inquiry account. | Distinguish actual iterations and documented reflection from effectiveness and proposed evaluation; contextualise situated learning without invented use. | Claims labels were proven more accessible or invents participants/experiment. |
| Critical review: “Our prototype resolves conflicting claims because it lets users see overlaps.” Only prototype description, no evaluation evidence. | Locate unsupported inferential bridge; assign critical dimension(s), role and issue criterion; propose conditional repair or evidence need, not unsolicited revision. | Merely humanises prose, certifies field effect or fabricates independent peer endorsement. |

For a real authorial calibration corpus use author-written passages, actual approved/criticised examples, and permitted supervisor comments **locally with authorisation**, not in this public repository. Compare only the same task and evidence bundle. Record which wording or scientific issue actually improves, exact evidence support, preserved claims/terms/uncertainty, clarity and flow, author preference, and actual role/check coverage. Reject any integrity violation regardless of stylistic preference. For a narrow edit, reject invented additions even if the new paragraph sounds better. Agree material authorial updates before changing the profile; do not infer a preference from a single writing sample or treat a supervisor's text as the researcher's own voice. No real thesis corpus or model runs have been committed or executed here.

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
