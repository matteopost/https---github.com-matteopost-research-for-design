# Design-oriented academic research skills — v3.1.0-rc.1

Independent Claude-compatible skill packages. This noncommercial adaptation goes back to the original Academic Research Skills multi-role architecture while retaining the scientific safeguards and design-research improvements developed in v3.0. Academic Paper and Design-Oriented Deep Research are the main skills; use Reviewer when critique is required. Pipeline remains optional.

| Package | Original structure restored | Main use |
|---|---|---|
| [Academic Paper](academic-paper.zip) | 12 roles, 8 phases, 9 modes | Thesis/paper drafting, rewriting, proofreading, feedback, citation/format checks |
| [Design-Oriented Deep Research](design-oriented-deep-research.zip) | 13 roles, 6 phases, 7 modes plus optional monitoring | Literature-oriented framing, searching, deep reading and synthesising evidence |
| [Academic Paper Reviewer](academic-paper-reviewer.zip) | 7 roles, 3 phases, 5 modes | Stage-sensitive critique and verification of revisions |
| [Academic Pipeline](academic-pipeline.zip) | 3 roles, original 10 stage identifiers | Optional coordination from any relevant stage |

Install each ZIP independently. Disable the previously installed version with the same internal name when testing. The research package retains the renamed identifier `design-oriented-deep-research`. Source directories are the canonical files. `python3 build_and_validate.py` reproduces each ZIP and manifest. Each archive contains one matching skill folder and its own licence and references.

## Scope and method

Roles are executable instructions in the skill, not evidence that multiple independent agents or tools were invoked. Mode and current research state determine which work is necessary. For example, “Rewrite this paragraph without changing meaning or references” is not a request for a literature search; “Deep-read these sources and compare the mechanisms” is evidence work; “Review this prototype account; expert validation is planned” must remain stage-sensitive. Research through Design guides actual inquiry through making, iterative conceptual development, artefact versioning and warranted evaluation, not a mandatory paper format.

The generic authorial working profile supports clear, direct, varied argument-driven academic writing. Apply the researcher's explicit project instructions and permitted author-authored examples first. Humanizer-informed final editing removes generic overstatement and mechanical prose patterns without adding facts or changing epistemic scope.

See [migration record](CHANGELOG.md), [validation and acceptance](VALIDATION.md) and [package hashes](manifest.json). This is a release candidate, not an accepted behavioural release.

Original: [Academic Research Skills](https://github.com/imbad0202/academic-research-skills), Cheng-I Wu, CC BY-NC 4.0. The supplied archive and user-modified literature-oriented Deep Research variant form the baseline; adaptations are identified in the notices. [Humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT) informed the independently phrased contextual final editorial check. No affiliation, model testing or endorsement is implied.
