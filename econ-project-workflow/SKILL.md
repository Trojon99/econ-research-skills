---
name: econ-project-workflow
description: Use for data, research pipelines, grids and skill updates.
---

# Economics Project Workflow

## Task triggers

Economics research project workflow across Stata, Python, R, Julia, and mixed-language projects. Use when creating, editing, organizing, debugging, optimizing, refactoring or auditing a research pipeline, its data lifecycle, entrypoints, logs, validation or outputs. Preserve existing project conventions. Use this skill also when articles, books or chapters should become source-grounded knowledge, topic references and reusable procedures.

## Learning and distillation

For forwarded research material or explicit learning requests, identify which existing decision the source changes. Before adding text, test the existing guidance and the proposed revision on the same case and a boundary case. Read `references/knowledge-distillation.md` and `references/research-article-intake.md`. Work in coherent reading–checking–integration cycles, use the private ledger template and record actual text/image/chapter coverage. Route conceptual or methodological lessons to their natural existing parent. Keep candidates and contradictions visible; do not claim execution or complete-book reading from partial material. A requested knowledge base uses its established subject notes; do not implicitly write to a vault or publish private material.

The portable learning bundle includes `templates/learning-ledger.json`, `templates/learning-ledger.schema.json`, `templates/topic-knowledge-note.md` and `scripts/validate_learning_ledger.py`. Load these explicitly when registering or checking a new learning task; the checker is read-only and does not validate source truth or publish artifacts.

Treat the research project as a reproducible system rather than a collection of scripts. Keep the project architecture stable across programming languages while allowing the implementation backend to change.

## Core priority

Use this priority order:

1. Preserve the correct statistical, economic, and data definitions.
2. Preserve a reproducible and auditable project/data flow.
3. Minimize unnecessary runtime, repeated large-data passes, and duplicated expensive work.
4. Make code and artifacts explicit enough to review and debug.
5. Only then optimize for brevity, abstraction, or stylistic elegance.

Never trade a correct sample, denominator, weight, timing definition, model object, or estimand for speed.

## Make the implementation auditable

Use the established project structure. When starting fresh, separate `code/`, `data/original/` (immutable), `data/work/` (reusable), `data/temp/` (disposable), `data/output/` (human-facing), `doc/` and `log/`. Start from a reproducible entry point with sources, parameters, versions, seeds and a bounded rerun path. Read [project structure](references/project-structure.md) for scope and orchestration and [pipeline decisions](references/pipeline-decisions.md) for building modules, performance, figures and registry changes.

## Data lifecycle and reproducibility

Read `references/data-lifecycle-reproducibility.md` whenever the task involves raw-data protection, intermediate files, caching, reruns, randomness, logs, merge/join validation, or cross-language handoffs.

Core rules:

- Treat `data/original/` as read-only.
- Build downstream objects deterministically from source data and code where possible.
- Cache expensive stable products in `data/work/` rather than recomputing them unnecessarily.
- Keep scratch products in `data/temp/` only when they are genuinely disposable.
- Preserve the machine-readable data behind important figures and tables in `data/work/`.
- Restrict observations/variables early only when doing so cannot alter required lags, leads, baselines, transitions, joins, model states, or future-status definitions.
- Set and document seeds for stochastic operations.
- Keep machine-specific absolute paths in the entrypoint/configuration layer rather than scattering them through substantive code.

## Fail fast and validate structural assumptions

Prefer explicit validation near the source of an error.

Check, when relevant:

- required files and variables/columns/objects exist;
- keys are unique at the intended level;
- joins/merges have the expected match structure;
- categories, ranges, dates, and panel order are valid;
- observation/person/entity counts are plausible;
- transition/risk-set definitions are internally consistent;
- weights and missing-value rules are preserved;
- model inputs have valid dimensions/support.

Do not silently discard unexpected join states, duplicate keys, failed assertions, or malformed objects just to let the pipeline continue.

## Survey timing and measurement audits

First establish whether a transition occurred. Current non-employment alone does not show a prior job or a job loss: report the transition as unknown, not a known left-censored exit. With status snapshots, bound a change only between verified contrasting observations. Distinguish the first reported month out from the exact exit date. A retrospective month-by-month history or a dated spell record can support a finer clock than a copied interview value.

Before constructing survey outcomes or matching policy exposure, map panel labels, interview dates, reference periods, and released observation frequency separately. Verify each key variable's question wording, universe, time anchor, official recodes, and missing/imputation treatment; a person-month row does not imply every attached variable was measured monthly. Distinguish documentation-level availability from what the project's actual extracts retain. When combining survey generations, establish a substantive crosswalk before appending: matching variable names or labels is not evidence of identical measurement.

For retrospective panels, spell-based coverage/enrollment, survey redesigns or irregular household payments, read [survey timing and measurement](references/survey-measurement.md); it includes SIPP reference-period mapping and a CE expenditure-window feasibility recipe.

For family-transfer studies, audit the paying unit, recipient, purpose, and reference window independently. A parent-child ID cannot split a pooled kin contribution, and linking medical costs in a particular wave cannot date a cumulative transfer. For NLS public cohort archives, inspect the bundled question index and codebook before streaming selected columns from the compressed CSV; keep enrollment skips, confirmed nonattendance and missing dollar amounts separate.

## Reuse the existing implementation for similar requests

For follow-up analyses and figure revisions, first locate and read the script that produced the closest prior result. Prefer a small in-place edit or an option in that script over a near-duplicate new script. Reuse validated summaries for display-only changes and run only the affected stage; preserve prior outputs when needed by choosing a separate output name rather than copying the implementation.

## Route to the implementation backend

Identify the language/tool from the files, request, or existing repository conventions.

### Stata

Read [Stata execution and audit](references/stata.md) whenever the project uses `.do`/`.ado` files, Stata commands, Stata merges/weights/macros, interactive follow-ups or clean reruns, or the user requests Stata implementation. Apply the Stata-specific performance and code-style rules in addition to this generic workflow. Choose the execution path within the authorized task: use a named interactive session when the previous result determines the next question, a fresh batch for a reproducible exhibit, and both for an interface-parity test. A numerical match is an execution result; whether the manuscript describes the implemented sample and estimator is a separate review.

### Python, R, Julia, or mixed-language projects

Apply the generic workflow first, then use idiomatic, current practices for the actual language and libraries. Preserve the same folder semantics, entrypoint discipline, validation, data lifecycle, and output contract unless the user has an established project convention that should take precedence.

Do not invent a language-specific house style before the user has one. When repeated patterns become stable and opinionated enough to justify reusable guidance, add a dedicated backend reference rather than bloating this `SKILL.md`.

## Pass the right object to the next step

- For broad specification searches use [exploration and resumption](references/specification-exploration.md). For an external paper or a discrepancy across data and methods, keep the original run distinct from repairs with `econ-replication-audit`.
- For data discovery, build the concept-by-release catalog in [survey measurement](references/survey-measurement.md) before pooling extracts. Verify source coverage and actual keys, including incomplete histories.
- For changed source rows, cross-document checks or restricted output use [claim and release checks](references/result-checks.md). Test the actual changed path on a passing fixture and a copy with one wrong input (e.g., keys, sign, lag order or vintage). A schema pass does not test a research judgment.

- For a variable search, carry the `econ-variable-selection` decision record into the fit. Save the realized term list, absorbed or dropped columns, and separate key sets for candidate screening, training and final estimation. An unselected field can still exclude rows. Reconcile these sets in both directions before attributing an estimate change to controls.
- If the variable cannot represent the economic construct, take that decision to `econ-research-design`. Verify how the survey actually records the variable here. Compare the resulting distributions in `econ-descriptive-analysis`; assess selection and the counterfactual in `causal-inference`.
- Preserve the sample, clock, unit, estimand, weights and inference alongside each saved contrast. For an equilibrium moment, carry the mapping from observed to simulated records, not just a coefficient. Use `econ-structural-research` for identification, solution checks and counterfactual closure.
- Reconcile expected and observed keys in both directions before comparing values. On a copy, make sure a missing cell and a changed value both fail. A clean run does not certify the research design. Report what was inspected, rerun, reconciled or blocked.

## Choose by the decision at hand

Read the relevant passage when the question arises. Do not run every check on every task.

- [Audit how filters, reshaping or transformations alter the analytic population](references/sample-transform-audit.md).
- [Resolve vintages, revised records or incomplete search results](references/external-data-provenance.md).
- [Produce an HTML review from verified exhibit data](references/figure-review-html-benchmark.md).
- [Inventory existing analyses, bound a diagnostic run, or certify a release from its archive](references/evidence-release.md).
