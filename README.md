# Econ Research Skills

**Current version:** `v0.7.8`

**Maintenance status:** Actively maintained

**Last updated:** 2027-01-01

**Source of truth:** GitHub `main`

Research workflows for economists using AI assistants. Start with the question you need to answer, from choosing controls and auditing a replication to evaluating a counterfactual or revising a paper. Each skill works on its own and links to more detailed methods when needed.

[Choose a skill](#skills) · [Install](#installation-and-use) · [Try the examples](#local-tools) · [Find a method](#method-references) · [Changes](CHANGELOG.md) · [Contribute](CONTRIBUTING.md) · [CI](https://github.com/Trojon99/econ-research-skills/actions/workflows/validate.yml?query=branch%3Amain)

## Start with a research question

| Ask | What to expect |
| --- | --- |
| “The coefficient fell after I added controls. Why?” | Compare the baseline on its original sample, the baseline on the common sample and the extended model on that same sample. Check variable timing before interpreting the change. |
| “I cannot reproduce Table 2. Which step matters?” | Separate the published number from fresh results, find the first divergence and compare changes in data and specification in both orders where possible. |
| “The solver converged. Can I recommend the policy?” | Check the equilibrium conditions and selection rule, which parameters the data identify, the financing assumption and whose welfare the comparison measures. |

Include the material you can share, what may be executed and the output you want. You can also read a skill directly on GitHub without installing anything.

## Skills

| Skill | Purpose |
| --- | --- |
| [econ-research-design](econ-research-design/SKILL.md) | Develop and stress-test research questions, literature positioning, evidence strategies, power for planned tests, contributions, and preference-elicitation designs. |
| [econ-variable-selection](econ-variable-selection/SKILL.md) | Choose controls or predictors from definitions, timing and design. Check adjustment sets, statistical screening and sample changes. |
| [causal-inference](causal-inference/SKILL.md) | Design and audit causal identification, estimands, transport across populations, overlap weighting, IV table consistency and testable implications, inference, implementation choices, and real-time forecast comparisons. |
| [econ-descriptive-analysis](econ-descriptive-analysis/SKILL.md) | Produce graph-first descriptive analysis, subgroup rate decompositions, first-event timing, bounds on the number of people exiting and time spent inactive, hazard and regression bounds with shared missing observations, sample diagnostics, and relative-time parallel-trends figures. |
| [econ-structural-research](econ-structural-research/SKILL.md) | Specify and identify structural models, estimate or calibrate parameters, validate solvers, and audit counterfactuals and welfare. |
| [econ-project-workflow](econ-project-workflow/SKILL.md) | Audit source populations and organize reproducible economics projects across Stata, Python, R, Julia, and mixed-language workflows. |
| [econ-replication-audit](econ-replication-audit/SKILL.md) | Reproduce a specific exhibit, distinguish original and repaired runs, and explain gaps across data and specifications. |
| [econ-paper-writer](econ-paper-writer/SKILL.md) | Draft and revise source-grounded economics prose and LaTeX while preserving the author's substantive meaning and checking claims across specifications. |
| [econ-slides](econ-slides/SKILL.md) | Write, revise and walk through economics talk decks and posters: projection sizing, talk structure, question–answer consistency, and claims at the strength of the evidence. |
| [seminar-companion](seminar-companion/SKILL.md) | Find the newest available paper version, provide an opening research briefing, and support live seminar discussion. |

## Architecture and boundaries

Organize by research function, not by individual estimator, language, or dataset.

- **Research design** frames the economic uncertainty, evidence strategy, and relative contribution. It is conversational by default, not an unsolicited proposal generator.
- **Variable selection** maps measured fields to a specific comparison. AI proposes roles and challenges assumptions. A graph check evaluates a supplied DAG; predictive selection does not establish identification.
- **Causal inference** evaluates identifying variation and assumptions. It does not infer causality from statistical significance or an estimator's label.
- **Descriptive analysis** diagnoses patterns and sample support. It does not promote descriptive differences into causal effects.
- **Structural research** addresses primitives, identification, solution validation, equilibrium feedback, counterfactuals, and welfare. It does not treat fit as identification or force every question into a structural model.
- **Project workflow** governs data lifecycle, entrypoints, validation, performance, and outputs. Preserve immutable raw data and auditable transformations.
- **Replication** separates what a paper reports, what runs as supplied, what needed repair and what a changed design can establish.
- **Paper writing** preserves source-grounded research meaning. Writing execution is not permission to silently redesign the study.
- **Slides** present the paper's supported argument for a listening audience. Slide conventions apply to every deck; a talk does not redesign the study or strengthen its claims.
- **Seminar support** is a live cross-cutting workflow, with deeper methodological work handled by the relevant module.

Detailed methods and implementation conventions belong under their natural parent. For example, [preference elicitation](econ-research-design/references/preference-elicitation.md) lives under research design and [Stata conventions](econ-project-workflow/references/stata.md) under project workflow. Keep a small number of distinct top-level modules.

### Find the relevant decision

Pick the decision the new evidence changes. Read its entry and the named topical passage. There is no need to load every skill or follow every reference. The [distillation protocol](econ-project-workflow/references/knowledge-distillation.md) explains how to compare competing rules, keep sources and handle exceptions.

| Question | Start here | Hand off when needed |
| --- | --- | --- |
| Should this variable enter the regression? | [Field roles and timing](econ-variable-selection/references/variable-decisions.md) | [Joint adjustment checks](econ-variable-selection/references/adjustment-sets.md) → [statistical selection and common-sample comparisons](econ-variable-selection/references/selection-and-comparison.md) |
| Which results belong together? | [Specification exploration](econ-project-workflow/references/specification-exploration.md) | [Lead estimate and alternatives](econ-research-design/references/story-to-exhibits.md) |
| Which data can answer the question? | [Field catalog](econ-project-workflow/references/survey-measurement.md) | [Observed implications](econ-descriptive-analysis/references/result-interpretation.md) |
| Did a change invalidate other claims or expose a cell? | [Result and disclosure checks](econ-project-workflow/references/result-checks.md) | [Manuscript handoff](econ-paper-writer/references/manuscript-handoff.md) |
| Are these independent studies or versions? | [Evidence relationships](econ-research-design/references/literature-positioning.md) | [Replication](econ-replication-audit/SKILL.md) |
| Does the policy claim survive a new assumption? | [Proof dependencies](econ-structural-research/references/proof-dependencies.md) | [Bayesian policy sensitivity](econ-structural-research/references/bayesian-policy.md) |
| Is this a shock response or a prediction? | [Macro time series](causal-inference/references/macro-time-series.md) | [Model closure](econ-structural-research/references/evidence-to-equilibrium.md) |
| Is a proxy defensible? | [Construct and selection](econ-research-design/references/measurement-sensitivity-audit.md) | [Survey timing and codebook](econ-project-workflow/references/survey-measurement.md) → [observed classification](econ-descriptive-analysis/references/panel-transitions.md) → [risk-set identification](causal-inference/references/survival-riskset-audit.md) |
| Are we seeing a flow or a changing stock? | [Linked paths and denominators](econ-descriptive-analysis/references/transition-paths.md) | [Event windows and selection](econ-research-design/references/event-window-audit.md) |
| Can this estimate support a different policy? | [Design review](causal-inference/references/design-review.md) | [Observed targets, behavior and equilibrium](econ-structural-research/references/evidence-to-equilibrium.md) |
| Is an existing result ready to present? | [Story to exhibits](econ-research-design/references/story-to-exhibits.md) | [Source reconciliation](econ-project-workflow/references/evidence-release.md), [revision decisions](econ-paper-writer/references/revision-decisions.md) or [talk structure](econ-slides/references/talk-structure.md) |

## Repository structure

Each skill has a standalone entrypoint and optional supporting material:

```text
skill-name/
├── SKILL.md
├── agents/        # optional presentation metadata
│   └── openai.yaml
├── templates/     # optional examples and records
├── scripts/       # optional checked utilities
├── references/    # optional, loaded as needed
└── assets/        # optional
```

`SKILL.md` contains the operating instructions. `agents/openai.yaml` provides presentation metadata for compatible OpenAI skill surfaces; Hermes primarily discovers `SKILL.md`. References contain detailed protocols; assets contain templates or icons. Platform-specific metadata does not imply all platforms expose the same tools.

Repository maintenance files are kept outside skill bundles:

- [VERSION](VERSION): machine-readable library version.
- [CHANGELOG.md](CHANGELOG.md): significant behavior and architecture changes.
- [CONTRIBUTING.md](CONTRIBUTING.md): maintenance and synchronization rules.
- [scripts/validate_repository.py](scripts/validate_repository.py): packaging checks.
- [tests/test_validate_repository.py](tests/test_validate_repository.py): regression tests for those checks.
- [evaluations](evaluations/README.md): manual reasoning cases, separate from software tests.

## Installation and use

These are reusable instructions, not model weights or a training dataset. Installing a skill makes it discoverable; the assistant loads its entrypoint and relevant references when the task requires them. It does not permanently load every document into every conversation.

### Hermes

On the machine that owns the intended Hermes profile, install a skill with:

```bash
hermes -p <profile> skills install Trojon99/econ-research-skills/econ-research-design --category research
```

Replace `<profile>` with the actual profile ID. Repeat using any skill slug listed above. Before replacing an existing installation, back up and compare local changes; do not force-overwrite a locally customized skill without reviewing the differences. Follow the security scan and confirmation prompts. Do not install into a remote research-execution machine merely because the assistant's terminal happens to run there.

The skills are at the repository root, not under `skills/`; do not assume a registry tap's default `skills/` path will discover them. Direct skill identifiers avoid that ambiguity.

After installation, verify each skill is discoverable with `skills_list` and readable with `skill_view`, including linked reference files. Use the installed skill through natural-language tasks; supporting references should be loaded selectively.

### Other skill-compatible assistants

Install the complete skill directory, not just `SKILL.md`, using the platform's supported workflow. Keep relative reference and asset paths intact. Where an instruction names a Hermes tool, use the platform's equivalent permitted capability rather than inventing that tool API.

## Local tools

From a checkout, try these standard-library examples with Python 3.9 or later. Both read synthetic inputs, print JSON and require no research data or assistant account.

```bash
python3 -B econ-replication-audit/scripts/bridge.py econ-replication-audit/templates/bridge-example.json
python3 -B econ-project-workflow/scripts/spec_grid.py econ-project-workflow/templates/exploration-example.json
```

The first reports a total difference of 8 and an interaction of 3. The second lists eight planned combinations, including two exclusions. It does not fit a model. See the [replication comparison](econ-replication-audit/SKILL.md) and [resumable grid](econ-project-workflow/references/specification-exploration.md) for the input contracts and limitations.

| Other checks | What they check | What remains a research decision |
| --- | --- | --- |
| [Adjustment sets](econ-variable-selection/references/adjustment-sets.md) | Classic back-door criterion on a supplied small DAG | Whether the graph is credible |
| [Field catalog](econ-project-workflow/references/survey-measurement.md) | CSV fields, keys and missingness | Whether the field measures the construct |
| [Registered numbers and disclosure](econ-project-workflow/references/result-checks.md) | Marked text against result rows; recovery of cells from linear totals | Interpretation, visual review and permission to release |
| [Forecast comparisons](causal-inference/references/macro-time-series.md) | Losses on matched dates with declared information and vintage | Credibility of the information set and identification of shocks |

## Versioning and maintenance

The library uses lightweight Semantic Versioning:

- During `0.x`, MINOR releases may add modules or change architecture and naming.
- During `0.x`, PATCH releases cover non-breaking corrections and refinements.
- Starting with `1.0.0`, MAJOR indicates breaking changes, MINOR backward-compatible additions, and PATCH fixes.

Keep README, `VERSION`, and the newest changelog entry consistent. The first formally versioned release is `v0.2.0`; earlier history remains in Git without retroactively assigned versions.

Run the same checks as [CI](.github/workflows/validate.yml) from the repository root:

```bash
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -v
python3 -B econ-variable-selection/scripts/test_audit_adjustment.py -v
python3 econ-project-workflow/scripts/validate_learning_ledger.py econ-project-workflow/templates/learning-ledger.json
```

These checks cover packaging, local links, synthetic regressions, case structure and the empty ledger. They do not run an assistant, verify citations, establish a graph's validity, certify solver convergence or identify economic effects.

## Method references

| Task | Selected guides |
| --- | --- |
| Trace a result | [External data](econ-project-workflow/references/external-data-provenance.md) · [Sample transformations](econ-project-workflow/references/sample-transform-audit.md) · [Figure sources](econ-descriptive-analysis/references/data-pipeline-validation.md) · [Manuscript handoff](econ-paper-writer/references/manuscript-handoff.md) |
| Define a measure | [Sensitivity to measurement](econ-research-design/references/measurement-sensitivity-audit.md) · [AI text measurement](econ-research-design/references/text-measurement-inference.md) · [Bounded and quantile outcomes](econ-descriptive-analysis/references/bounded-quantile-outcomes.md) · [Nonlinear binned functions](econ-descriptive-analysis/references/nonlinear-binned-functions.md) |
| Specify a comparison | [Causal graphs](causal-inference/references/causal-graphs-adjustment.md) · [Potential outcomes and assignment](causal-inference/references/potential-outcomes-assignment.md) · [Regression and projection](econ-descriptive-analysis/references/regression-projection-inference.md) · [Estimands and inference](causal-inference/references/applied-estimand-inference.md) |
| Audit identification | [DID trends](causal-inference/references/did-target-sensitivity.md) · [IV](causal-inference/references/iv-identification-audit.md) · [RD support](causal-inference/references/rd-running-variable-audit.md) · [Synthetic controls](causal-inference/references/synthetic-control-audit.md) · [Matching](causal-inference/references/matching-weighting-audit.md) · [Mediation](causal-inference/references/mediation-estimands-audit.md) |
| Follow observations over time | [Dynamic panels](causal-inference/references/dynamic-panel-moments.md) · [Panel DML](causal-inference/references/dml-panel-audit.md) · [Common factors](causal-inference/references/common-factor-panel-audit.md) · [Risk sets](causal-inference/references/survival-riskset-audit.md) |
| Estimate behavior and technology | [Discrete choice](econ-structural-research/references/discrete-choice-identification.md) · [Production functions](econ-structural-research/references/production-function-identification.md) · [Frontier efficiency](econ-structural-research/references/frontier-efficiency-audit.md) |
| Evaluate policy in equilibrium | [Evidence to equilibrium](econ-structural-research/references/evidence-to-equilibrium.md) · [Spatial models](econ-structural-research/references/spatial-equilibrium-implementation.md) · [DSGE solvers](econ-structural-research/references/dsge-solver-audit.md) |

The [weekly review workflow](econ-research-design/references/weekly-nber-idea-refresh.md) explains the evidence behind provisional notes on [sensitive outcomes](causal-inference/references/nber-frontier.md) and [allocation policies](econ-structural-research/references/nber-frontier.md). Distinguish source reading from independent proof checks and software execution. Keep private project extensions local.

## Incremental knowledge learning

For forwarded research articles, the [article-intake protocol](econ-project-workflow/references/research-article-intake.md) separates reading, knowledge-base filing, skill revision and publication.

For supplied articles, books and chapters, use the [shared distillation protocol](econ-project-workflow/references/knowledge-distillation.md): register actual source/edition scope, read a coherent part, extract candidates, check critical support, compare with existing knowledge, integrate or defer, and verify the receipt. Conceptual knowledge goes into subject references; repeatable decisions go into skills; original sources, private project implications and reading records stay local. Chapter completion is not complete-book reading.

Use the [empty ledger](econ-project-workflow/templates/learning-ledger.json), [field contract](econ-project-workflow/templates/learning-ledger.schema.json) and [topic-note template](econ-project-workflow/templates/topic-knowledge-note.md). The source and lesson lifecycle supports candidates, rechecks, explicit conflicts and replacement rather than append-only summaries. No vault writes or schedules are created implicitly.

Check a task ledger through the permitted terminal:

```bash
python3 econ-project-workflow/scripts/validate_learning_ledger.py /authorized/task/learning-ledger.json
```

Replace the illustrative path with the actual authorized task file. Add `--root /authorized/repository` to check promotion targets against the selected checkout. This read-only helper validates declarations, identifiers, cross-references and target containment; it does not read sources, execute tutorial code or prove a claim true. Keep real task ledgers outside public Git.

[Behavior cases](evaluations/README.md) test reasoning only when actually run and reviewed. Keep responses and unresolved source claims out of public bundles.

## Research principles

Prioritize accuracy, skepticism, reproducibility, explicit reasoning, and verifiable sources. Preserve exact samples and economic objects; distinguish description, correlation, identification, maintained assumptions, and interpretation. Never invent citations, data access, statistics, or computation results. Use methods proportional to the question. Discussion defaults to Chinese and formal research writing to academic English unless requested otherwise.

Methodological and software references are updateable snapshots, not a frozen canon. Re-verify current papers, publication status, institutional details, and package behavior when recency matters.

## License

The project's original code and skill documentation are available under the [MIT License](LICENSE). Keep the copyright and permission notices in all copies or substantial portions, including when you redistribute a single skill.

Third-party material retains its own terms. Some adapted passages are for **noncommercial use only**. Check the [third-party notices](THIRD_PARTY_NOTICES.md) before reusing a guide or distributing the full collection.

**Suggested citation (optional):** Panfeng Hu, *[Econ Research Skills](https://github.com/Trojon99/econ-research-skills)*. Include the version or commit you used.
