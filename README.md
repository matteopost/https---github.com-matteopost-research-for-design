# Design-oriented academic research skills — v3.1.0-rc.4

Independent Claude-compatible skill packages. This noncommercial adaptation goes back to the original Academic Research Skills multi-role architecture while retaining the scientific safeguards and design-research improvements developed in v3.0. Academic Paper and Design-Oriented Deep Research are the main skills; use Reviewer when critique is required. Pipeline remains optional.

| Package | Original structure restored | Main use |
|---|---|---|
| [Academic Paper](academic-paper.zip) | 12 roles, 8 phases, 9 modes, 3 iterative loops and 5 quality gates (rc.4) | Thesis/paper drafting, rewriting, proofreading, feedback, citation/format checks |
| [Design-Oriented Deep Research](design-oriented-deep-research.zip) | 13 roles, 6 phases, 7 modes plus optional monitoring (rc.4) | Literature-oriented framing, searching, deep reading and synthesising evidence |
| [Academic Paper Reviewer](academic-paper-reviewer.zip) | 7 roles, 3 phases, 5 modes (rc.4) | Stage-sensitive critique and verification of revisions |
| [Academic Pipeline](academic-pipeline.zip) | 3 roles, original 10 stage identifiers (rc.4) | Optional coordination from any relevant stage |

Install each ZIP independently. Disable the previously installed version with the same internal name when testing. The research package retains the renamed identifier `design-oriented-deep-research`. Source directories are the canonical files. `python3 build_and_validate.py` reproduces each ZIP and manifest. Each archive contains one matching skill folder and its own licence and references.

## Workflow diagrams

Each independent SKILL.md now begins its orchestration section with a plain-text vertical workflow diagram: agent calls, handoffs, conditional paths, iteration and verification. These diagrams follow the original upstream presentation style, but depict only this fork's existing routes and permissions. The detailed phase, mode and gate tables remain the operational reference.

- [Academic Paper workflow](academic-paper/SKILL.md#workflow-at-a-glance)
- [Design-Oriented Deep Research workflow](design-oriented-deep-research/SKILL.md#workflow-at-a-glance)
- [Academic Paper Reviewer workflow](academic-paper-reviewer/SKILL.md#workflow-at-a-glance)
- [Academic Pipeline workflow](academic-pipeline/SKILL.md#workflow-at-a-glance)

## Academic Paper: adaptive orchestration

See the [Academic Paper workflow](academic-paper/SKILL.md): reasoning precedes new structure; role calls and handoffs are explicit; Loop A develops scientific reasoning, Loop B tests written argument and structure, Loop C repairs and re-verifies issues. G1–G5 check foundation, argument, discourse, evidence and final voice/fidelity where applicable. Each material defect is routed only to the responsible roles; review is internal role-based checking, not independent human peer review. Narrow editing and format conversion do not activate research. The three main skills use the same intellectual and authorial protocols introduced in rc.3. The rc.4 update is presentation-only across all four packages, including optional Pipeline.

## Shared intellectual and authorial approach (rc.3)

The [integrated authorial profile](academic-paper/references/authorial_voice_profile.md) now contains five calibrated dimensions (intellectual identity, voice, argument architecture, scientific authorship, collaborative agency) **and the Humanizer-informed final language diagnostic** in the same file. The contextual writing check is a small execution adapter, not a second style authority. Preserve the author's meaning, specific technical terms, uncertainty and evidence; no new material from a style pass, no detector-evasion goal. Research and Reviewer carry byte-identical copies for independent installation.

The [reasoning operations](academic-paper/references/reasoning.md) and [scientific prose editor](academic-paper/references/scientific-prose-editor.md) guide targeted intellectual development and writing functions. [Deep reading](design-oriented-deep-research/references/reading.md) distinguishes source access from actual coverage, reconstructs the intellectual work, and transfers claim-linked evidence with source position and reader interpretation separate. [Research through Design](academic-paper/references/research-through-design.md) distinguishes theory, requirement, conjecture, actual making, observation, interpretation and warranted knowledge. [Stage-sensitive review](academic-paper-reviewer/references/review.md) applies five critical dimensions through existing roles, prioritising the first consequential break rather than polishing its symptoms.

No new agents or mandatory forms. Choose only the reasoning/reading/writing/critical operations the task warrants. User's actual profile instructions and approved examples take precedence within scientific integrity and authorial permission.

## Scope and method

Roles are executable instructions in the skill, not evidence that multiple independent agents or tools were invoked. Mode and current research state determine which work is necessary. For example, “Rewrite this paragraph without changing meaning or references” is not a request for a literature search; “Deep-read these sources and compare the mechanisms” is evidence work; “Review this prototype account; expert validation is planned” must remain stage-sensitive. Research through Design guides actual inquiry through making, iterative conceptual development, artefact versioning and warranted evaluation, not a mandatory paper format.

The calibrated working profile supports clear, direct, varied argument-driven academic writing. Apply the researcher's explicit project instructions and permitted author-authored examples first. The Humanizer lens is embedded in the same profile; use it only in the permitted final prose refinement or direct style request.

See [migration record](CHANGELOG.md), [validation and acceptance](VALIDATION.md) and [package hashes](manifest.json). This is a release candidate, not an accepted behavioural release.

Original: [Academic Research Skills](https://github.com/imbad0202/academic-research-skills), Cheng-I Wu, CC BY-NC 4.0. The supplied archive and user-modified literature-oriented Deep Research variant form the baseline; adaptations are identified in the notices. [Humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT) informed the independently phrased contextual final editorial check. No affiliation, model testing or endorsement is implied.
