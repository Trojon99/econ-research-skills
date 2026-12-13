# Building or changing a reproducible pipeline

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

Read [project structure and orchestration](project-structure.md) when creating, reorganizing, or auditing a project repository, and for moving from exploration to a bounded change, independent review or sign-off. An open research question need not become an implementation task.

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

## Optimize the expensive operations

Focus optimization on operations that materially affect runtime or memory:

- repeated full-data scans;
- repeated large-file reads/writes;
- repeated joins/merges of a large master;
- unnecessary reconstruction of stable intermediates;
- deeply nested loops around expensive data operations;
- carrying hundreds of unused variables/columns through later stages.

Prefer bulk/grouped/vectorized operations when they preserve the intended statistical definition. Code repetition is acceptable when it is faster, clearer, and less error-prone than an abstraction that repeatedly scans large data.

## Figures, tables, and result-review outputs

Default project contract:

- exploratory/review figures: `.png` unless another format is requested;
- paper/presentation formats: change only when the downstream workflow requires it;
- tables: use a human-readable format appropriate to the user's workflow;
- figure/table source data: `data/work/`;
- final human-facing artifacts: `data/output/`.

When the user asks for a figure/result review HTML, read `references/figure-review-html-benchmark.md` and use `assets/figure-review-template.html`. The report should evaluate the empirical role and interpretation boundary of each figure, not merely display an image gallery.

For user-requested figure filename numbering, maintain a stable old-name/new-name registry separately from graph-source filenames. Reset IDs in each thematic subfolder, retain descriptive stems, and append new figures rather than renumber existing IDs. Update current figure manifests and prose references; preserve historical audit records as historical records. Integrate finalization into both the main pipeline and independent redraw entrypoints, including any validators that resolve output paths. Test dry runs, repeated runs, append behavior and redraw replacement on a temporary filesystem, then verify all renamed images retain their hashes and source summaries are unchanged. Consult repository rules for project-specific details. Before appending new rows to registries, assert that every source file the numbering tool requires exists, for example both the `.csv` and the `.dta` behind each figure. The registration step writes some registries before the tool validates sources, so a missing source leaves partial rows. If registration fails midway, remove only the rows just appended, using the same reader and writer the step used. Then confirm that all registries again have equal length before retrying. Before any global finalizer write, independently compare the recursive PNG inventory with registered target paths: a dry run that discovers only immediate child folders can report zero renames while apply later fails on unregistered nested legacy figures, after rewriting registries. Stop that global step and retain local numbering when unrelated legacy entries would require repair; preserve and verify backups of every registry/index that apply can touch.
