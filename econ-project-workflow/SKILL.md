---
name: econ-project-workflow
description: Use when building reproducible economics workflows.
---

# Economics Project Workflow

## Task triggers

Economics research project workflow across Stata, Python, R, Julia, and mixed-language projects. Use when creating, editing, organizing, debugging, optimizing, refactoring or auditing a research pipeline, its data lifecycle, entrypoints, logs, validation or outputs. Preserve existing project conventions. Use this skill also when articles, books or chapters should become source-grounded knowledge, topic references and reusable procedures.

## Learning and distillation

For forwarded research material or explicit learning requests, read `references/knowledge-distillation.md` and `references/research-article-intake.md`. Work in coherent reading–checking–integration cycles, use the private ledger template and record actual text/image/chapter coverage. Route conceptual or methodological lessons to their natural existing parent. Keep candidates and contradictions visible; do not claim execution or complete-book reading from partial material. A requested knowledge base uses its established subject notes; do not implicitly write to a vault or publish private material.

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

## Stable project contract

Use this project layout by default unless the user explicitly specifies another structure:

```text
project_root/
├── code/
├── data/
│   ├── original/
│   ├── work/
│   ├── temp/
│   └── output/
├── doc/
└── log/
```

Read [project structure and orchestration](references/project-structure.md) when creating, reorganizing, or auditing a project repository, and for moving from exploration to a bounded change, independent review or sign-off. An open research question need not become an implementation task.

Keep these meanings stable across languages:

- `code/`: executable research code and orchestration.
- `data/original/`: immutable source data; never overwrite during analysis.
- `data/work/`: meaningful cleaned, merged, analysis-ready, cached, model-ready, or machine-readable supporting data that downstream work depends on.
- `data/temp/`: disposable intermediates that are safe to delete and regenerate.
- `data/output/`: final human-facing figures, tables, reports, and presentation-ready research outputs; do not use it as a general data cache.
- `doc/`: codebooks, questionnaires, technical notes, data manuals, research documentation, and related reference material.
- `log/`: execution logs, diagnostics, and run records.

Do not introduce alternative top-level folders such as `results/`, `processed/`, `figures/`, or `tables/` merely because a language or package defaults to them. Put final human-facing artifacts under `data/output/` and reusable machine-readable products under `data/work/` unless the user explicitly chooses a different convention.

## Use one clear project entrypoint

Every project should have a clear normal entrypoint that can reproduce the intended pipeline.

Examples:

- Stata: `00_master.do`.
- Python: a clear driver such as `run_pipeline.py` or `main.py`.
- R: a clear driver such as `run_pipeline.R`.
- Mixed-language projects: use the simplest orchestration layer that can reliably express dependencies and execution order.

Do not introduce Make, Snakemake, targets, containers, environment managers, or other workflow infrastructure solely for sophistication. Use them only when the user asks or the project has enough cross-language/dependency complexity to justify them.

The entrypoint should define paths/configuration, establish run/rebuild switches when useful, create required folders, open logging, and call substantive modules in dependency order. Keep detailed estimation/model specifications inside their substantive modules rather than turning the entrypoint into a monolith.

## Organize by substantive stage

Separate stages when they have different inputs, outputs, or research responsibilities. Typical stages include:

1. source-data cleaning;
2. core master construction;
3. auxiliary/module merges;
4. variable/sample construction;
5. descriptive analysis and figures;
6. main estimation or model solution;
7. robustness/validation;
8. mechanisms, heterogeneity, counterfactuals, or extensions;
9. paper-facing outputs.

Use ordered filenames when execution order matters. The exact numbering and file extension may vary by language.

Avoid both extremes:

- one enormous script containing the entire research project;
- dozens of tiny files whose boundaries add navigation cost without clarifying data flow or research responsibilities.

## Track inputs, outputs, units, and keys

Start substantive modules with a concise header or docstring that states, when relevant:

- purpose;
- main inputs;
- main outputs;
- unit of observation or model object;
- key/panel/index structure;
- important sample restrictions or dependencies.

Keep these descriptions factual and update them when responsibilities change.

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

Before constructing survey outcomes or matching policy exposure, map panel labels, interview dates, reference periods, and released observation frequency separately. Verify each key variable's question wording, universe, time anchor, official recodes, and missing/imputation treatment; a person-month row does not imply every attached variable was measured monthly. Distinguish documentation-level availability from what the project's actual extracts retain. When combining survey generations, establish a substantive crosswalk before appending: matching variable names or labels is not evidence of identical measurement.

For retrospective panels, spell-based coverage/enrollment, survey redesigns or irregular household payments, read [survey timing and measurement](references/survey-measurement.md); it includes SIPP reference-period mapping and a CE expenditure-window feasibility recipe.

For family-transfer studies, audit the paying unit, recipient, purpose, and reference window independently. A parent-child ID cannot split a pooled kin contribution, and linking medical costs in a particular wave cannot date a cumulative transfer. For NLS public cohort archives, inspect the bundled question index and codebook before streaming selected columns from the compressed CSV; keep enrollment skips, confirmed nonattendance and missing dollar amounts separate.

## Reuse the existing implementation for similar requests

For follow-up analyses and figure revisions, first locate and read the script that produced the closest prior result. Prefer a small in-place edit or an option in that script over a near-duplicate new script. Reuse validated summaries for display-only changes and run only the affected stage; preserve prior outputs when needed by choosing a separate output name rather than copying the implementation.

## Optimize the expensive operations

Focus optimization on operations that materially affect runtime or memory:

- repeated full-data scans;
- repeated large-file reads/writes;
- repeated joins/merges of a large master;
- unnecessary reconstruction of stable intermediates;
- deeply nested loops around expensive data operations;
- carrying hundreds of unused variables/columns through later stages.

Prefer bulk/grouped/vectorized operations when they preserve the intended statistical definition. Code repetition is acceptable when it is faster, clearer, and less error-prone than an abstraction that repeatedly scans large data.

## Route to the implementation backend

Identify the language/tool from the files, request, or existing repository conventions.

### Stata

Read [Stata execution and audit](references/stata.md) whenever the project uses `.do`/`.ado` files, Stata commands, Stata merges/weights/macros, interactive follow-ups or clean reruns, or the user requests Stata implementation. Apply the Stata-specific performance and code-style rules in addition to this generic workflow. Choose the execution path within the authorized task: use a named interactive session when the previous result determines the next question, a fresh batch for a reproducible exhibit, and both for an interface-parity test. A numerical match is an execution result; whether the manuscript describes the implemented sample and estimator is a separate review.

### Python, R, Julia, or mixed-language projects

Apply the generic workflow first, then use idiomatic, current practices for the actual language and libraries. Preserve the same folder semantics, entrypoint discipline, validation, data lifecycle, and output contract unless the user has an established project convention that should take precedence.

Do not invent a language-specific house style before the user has one. When repeated patterns become stable and opinionated enough to justify reusable guidance, add a dedicated backend reference rather than bloating this `SKILL.md`.

## Figures, tables, and result-review outputs

Default project contract:

- exploratory/review figures: `.png` unless another format is requested;
- paper/presentation formats: change only when the downstream workflow requires it;
- tables: use a human-readable format appropriate to the user's workflow;
- figure/table source data: `data/work/`;
- final human-facing artifacts: `data/output/`.

When the user asks for a figure/result review HTML, read `references/figure-review-html-benchmark.md` and use `assets/figure-review-template.html`. The report should evaluate the empirical role and interpretation boundary of each figure, not merely display an image gallery.

For user-requested figure filename numbering, maintain a stable old-name/new-name registry separately from graph-source filenames. Reset IDs in each thematic subfolder, retain descriptive stems, and append new figures rather than renumber existing IDs. Update current figure manifests and prose references; preserve historical audit records as historical records. Integrate finalization into both the main pipeline and independent redraw entrypoints, including any validators that resolve output paths. Test dry runs, repeated runs, append behavior and redraw replacement on a temporary filesystem, then verify all renamed images retain their hashes and source summaries are unchanged. Consult repository rules for project-specific details. Before appending new rows to registries, assert that every source file the numbering tool requires exists, for example both the `.csv` and the `.dta` behind each figure. The registration step writes some registries before the tool validates sources, so a missing source leaves partial rows. If registration fails midway, remove only the rows just appended, using the same reader and writer the step used. Then confirm that all registries again have equal length before retrying. Before any global finalizer write, independently compare the recursive PNG inventory with registered target paths: a dry run that discovers only immediate child folders can report zero renames while apply later fails on unregistered nested legacy figures, after rewriting registries. Stop that global step and retain local numbering when unrelated legacy entries would require repair; preserve and verify backups of every registry/index that apply can touch.

## Research article intake

When forwarded articles need reading, critical synthesis, knowledge-base filing or promotion into reusable skills, read [the article-intake protocol](references/research-article-intake.md). Verify reception, source coverage, execution placement, canonical storage and any authorized GitHub publication separately. Prefer existing subject notes and natural parent skill references; preserve private local overlays.

## Work with the other economics skills

Keep workflow implementation separate from methodological judgment:

- `econ-research-design`: research question, evidence strategy, measurement, contribution, and preference-elicitation design.
- `causal-inference`: estimand, identifying variation, assumptions, estimator-design fit, and inference.
- `econ-descriptive-analysis`: graph-first descriptive diagnostics, sample support, event-time/raw-pattern analysis, and parallel-trends figures.
- `econ-project-workflow`: repository architecture, data flow, implementation, performance, validation, reproducibility, and research-output plumbing.
- `econ-paper-writer`: source-grounded paper prose and LaTeX.

If a coding request reveals a causal-identification or research-design problem, surface it and route the substantive issue to the appropriate skill rather than solving it through code architecture alone.

## Packaging existing empirical evidence before drafting

1. Start with the named reports as locators. Build a question → required evidence → artifact and row key → verification status → remaining gap table. Distinguish output inspected, report only, conflicting definitions or versions, confirmed not run, and not identifiable. A bounded search with no hit means *not located*, not *never run*. Reports quoting the same upstream table are one source.
2. Trace each headline from sample flow through raw cells to the fitted contrast. Join by explicit sample, outcome, clock, specification and variance method—not rounded coefficient or row order. Keep starting N, outcome-known N, joint-known N and fitted N separate; adjustment does not imply a joint-known sample. Recalculate the raw contrast from unrounded cells, and label reading a stored estimate, recomputing aggregate arithmetic and refitting a model separately.
3. Audit a proposed missing specification against the generating equation **and the contrast actually saved**. A fully interacted model may contain the requested regressor but report a between-strata difference, not the common coefficient from a model allowing only stratum-specific time shifts. Explain which substantive alternative the requested comparison distinguishes before proposing a fit.
4. For a revision of a sealed release, take the plotting rows from the named archive and record its hash; do not silently substitute a newer working CSV. Give the reader one entry document linking each research question to its exhibit and exact-value table. If positioning against literature is requested, pair each closest paper’s population, starting clock and measured outcome with the specific exhibit that adds information; distinguish a version/page checked directly from a claim inherited from a prior audit.
5. Check figure semantics before sealing. Draw a monthly path from every measured month, not from a landmark table; if its endpoint and the headline rate differ, use one actual cell to explain both denominators. For a linear decomposition fitted on identical rows, weights and regressors, verify mutually exclusive event counts and unrounded component coefficients sum to their respective totals. Put progressively stricter, overlapping outcomes in a separately labeled panel: they are not additional contributions. Carry through the source intervals; two marginal intervals are not a test of their difference.
6. Verify the release from inside the finished ZIP, not the staging folder: use `ZipFile.testzip()`, resolve entry-document links against member names, compare `sha256(z.read(member))` with the manifest, and inspect the rendered figures with their notes. Give archived scripts project-relative member names and use the same names in the manifest — an absolute build path can survive packaging even when the entry document opens. Preserve the prior release. If the user asked for materials only, stop after acceptance; do not draft a paper or run a candidate regression.
7. When asked what a package contains, open that exact release read-only. Start with what changed versus what was reused, then walk through contribution → sample and headline → what the figures distinguish → which explanations remain unsupported. For each, name the file to open and the question it answers. Group provenance files separately instead of listing every member. Say explicitly whether the archive supports checking stored estimates and redrawing aggregates or also contains the inputs needed to refit from scratch.

## Bounded diagnostic estimation rounds

For diagnostic estimation rounds, inventory and reuse before estimating: record the code/table paths, file versions, actual outcome horizon, risk set, comparison, restrictions, weights, controls, fixed effects and inference. Separate a previously approved main model from the newest exploratory module; neither a recent filename nor an old significant result authorizes changing the current design. If competing designs remain genuinely unresolved after retrieval, ask one targeted choice rather than silently selecting a comparison or treating ambiguity itself as evidence that the data fail.

Freeze the requested common horizon and definitions before viewing new estimates. Produce the origin-by-destination table and missingness/support ledger first, then run only the authorized core estimable outcomes. Do not change months or populations to obtain a sign or significance, and do not automatically add robustness families. Report complementary outcomes as one margin rather than independent findings.

Apply stop rules at the affected outcome or design level: identify exactly what is blocked by measurement, identification or precision, and preserve feasible authorized work without pretending a proxy is the requested measure. A measurement blocker for one margin (for example, intensity) does not itself establish that other transitions are infeasible. When stopping before estimation, label the deliverable a diagnostic stop, list omitted estimates explicitly, and do not claim to have assessed coefficient precision from counts alone. Close with the requested research decision, distinguishing descriptive transition information from credible policy effects; successful file validation is not causal-design validation.

## Default review behavior

For a project-memory or handoff question, audit the existing record before assessing the research. Read the current-status opening and the latest decision-log entries, then follow the links for the main result and its most important diagnostic. Look for exhibits outside the latest package: absence from a figure atlas does not mean a diagnostic was never run. If the user asks to make progress durable and the evidence exists but is buried, patch the existing status opening with the verified result, its interpretation limit, the evidence link and the next decision. Put the rationale in the decision log; label a proposal as discussed, approved or executed according to the record. A handoff passes when a reader without the chat can find the evidence and tell what is **not** authorized to run. Do not create a second overview or reopen estimation just to document progress.

For a research progress assessment, assess progress toward a publishable contribution, not readiness for an adviser meeting. Lead with the strongest claim the evidence currently supports, what it adds relative to the closest work (or what remains unverified), and the single unresolved issue most likely to change the paper's prospects. Recommend the comparison or analysis that would discriminate between the competing interpretations. Treat adviser feedback as a way to resolve that issue, not as the deliverable unless a presentation was requested.

When reviewing an existing research project:

1. reconstruct the project entrypoint and dependency order;
2. map inputs and outputs by stage;
3. verify folder/data-lifecycle semantics;
4. identify correctness and reproducibility risks;
5. identify the largest runtime/I/O bottlenecks;
6. distinguish project-architecture problems from language-specific code problems;
7. recommend the smallest set of structural changes that materially improves the project.

Do not refactor merely for style. Preserve working project conventions unless a change has a clear correctness, performance, reproducibility, or auditability benefit.

## Applied audit routing

- `references/sample-transform-audit.md`: load on demand for the corresponding applied audit; source reading and static checks are not software execution or complete proof verification.

Use [external data provenance](references/external-data-provenance.md) for indicator vintages, paginated searches, filing amendments or derived text measures. For cross-program FE reconciliation or effective-dated security links, see [data lifecycle](references/data-lifecycle-reproducibility.md).
