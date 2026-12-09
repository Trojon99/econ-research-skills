# Project Structure and Orchestration

## Contents
1. Stable folder layout
2. Single entrypoint
3. Module boundaries
4. Multi-language projects
5. Documentation and outputs
6. From an open puzzle to a verified change

## 1. Stable folder layout

Use this structure by default:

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

The folder meanings are a project contract, not language-specific conventions.

- `code/`: executable research logic.
- `data/original/`: immutable source data.
- `data/work/`: reproducible research data products and reusable caches.
- `data/temp/`: disposable scratch files.
- `data/output/`: final human-facing artifacts.
- `doc/`: manuals, codebooks, questionnaires, research notes, technical documentation.
- `log/`: run logs and diagnostics.

Do not overwrite `data/original/`. Do not place final human-facing outputs in `data/work/`. Do not place machine-readable analysis datasets in `data/output/` merely because they are generated late in the pipeline.

## 2. Single entrypoint

A project should have one normal entrypoint that makes the intended execution order obvious.

Examples:

- Stata: `00_master.do`
- Python: `run_pipeline.py`
- R: `run_pipeline.R`
- Julia: `run_pipeline.jl`

The entrypoint should remain thin. Typical responsibilities:

- configure project-relative paths;
- define coarse run/rebuild switches;
- create missing required directories;
- initialize logging;
- call substantive stages in dependency order;
- report completion/failure clearly.

Do not put detailed regression grids, model equations, or extensive transformation logic into the entrypoint.

## 3. Module boundaries

Split code when a stage has distinct inputs/outputs or a distinct research responsibility. A useful default sequence is:

```text
00 entrypoint/config
01 source cleaning
02 core master/model input construction
03 auxiliary merges/modules
04 analysis variables/sample/model objects
05 descriptives/figures
06 main estimation/model solution
07 robustness/validation
08 mechanisms/heterogeneity/counterfactuals
```

The exact names should follow the project. Do not create empty ceremonial stages.

Each substantive module should expose enough metadata to audit:

- purpose;
- principal input(s);
- principal output(s);
- observation/model unit;
- key/index structure;
- important dependencies.

## 4. Multi-language projects

Keep the top-level folder contract stable. If several languages are genuinely used, organize `code/` only as much as needed, for example:

```text
code/
├── stata/
├── python/
└── julia/
```

or keep ordered cross-language modules in one `code/` directory if that is easier to follow.

Choose orchestration according to actual complexity. Do not add Make/Snakemake/containers solely because the project is multi-language. Add a workflow manager only when explicit dependency tracking, incremental rebuilding, or cross-language execution is difficult to maintain with a simple driver.

Cross-language handoffs should use stable files or clearly documented interfaces. Record the producing stage, consuming stage, file format, keys/index, and semantic meaning.

## 5. Documentation and outputs

Keep documentation that explains external data or project conventions in `doc/`. Keep code comments near the implementation when they explain a local non-obvious choice.

Final figures/tables/reports belong under `data/output/`. Their machine-readable source datasets belong under `data/work/` when retaining them materially improves reproducibility or auditability.

Before retrying an interrupted workflow, match unexpected outputs to the originating run and exact destination using write receipts or logs. A recent timestamp does not prove which run produced a file, and a matching receipt does not prove completeness. Verify content separately; leave files of uncertain ownership untouched.

## 6. From an open puzzle to a verified change

**Explore before specifying.** For a surprising pattern, state the competing explanations and what observation would distinguish them. Inspect the closest existing table, figure or code path. If a denominator error and an economic change predict different patterns, say which comparison would tell them apart; a new regression is not the price of answering the question. A useful endpoint is a better question. In the existing decision log, distinguish a rejected explanation from an analysis never attempted; record why a dropped path would or would not be worth reopening.

**When implementation is authorized**, use the existing task note, not a new infrastructure stack. Name one output, its input/version, allowed reads, edits and generated files, each acceptance check and the evidence it should produce. State what would stop the task. Order work by the artifact actually needed: a source note may use fixed public URLs while a baseline waits for accepted cleaning; a write-up waits for the baseline. Disjoint filenames alone do not make tasks independent. Planning these handoffs does not authorize dispatching agents, installing hooks, scheduling work or opening external issues.

**Before giving a new tool access**, check what it can read (including context sent elsewhere); what it can write, execute, schedule or publish; what persists and who controls it; where execution happens; who approves use of its output; and what evidence remains. Choose read-only, explicitly authorized isolated writes, no use, or defer for missing information. A branch isolates edits, not data exposure. If the read boundary is unknown, do not send restricted inputs even for a read-only review.

**Review the artifact, not the implementer's confidence.** For a requested independent audit, give a fresh reviewer the exact target, specification, allowed inputs and acceptance checks, without the implementer's verdict. If none is available, label the pass a self-check. Reviewers report, not repair; even an ordinary rerun that writes outputs needs an authorized destination. State which findings were inspected, rerun or independently reconstructed, and from which inputs. Link the report and author response from project status rather than copying them into standing instructions.

**Close by criterion.** Record the evidence, blocker or unperformed check and its consequence. All criteria met means ready for human sign-off, not automatic acceptance. If only noncritical evidence is missing, return the usable artifact with the gap for decision. Stop on unsafe access, a failed core check or a claim the data cannot support. Limit retries in advance; repair only named blockers within scope and return changed questions to the owner. For example, a known synthetic before/after contrast can test implementation; it cannot reproduce the original study. Do not change a fixture or a real sample to make a check pass.

Sources and adaptation: Cunningham's [workflow](https://github.com/scunning1975/MixtapeTools/blob/9163a2e791db841870571598a70aaf6accd816f1/workflow.md), [review protocol](https://github.com/scunning1975/MixtapeTools/blob/9163a2e791db841870571598a70aaf6accd816f1/personas/referee2.md) and [context template](https://github.com/scunning1975/MixtapeTools/blob/9163a2e791db841870571598a70aaf6accd816f1/claude/CLAUDE.md) distinguish exploratory dialogue, reviewer-owned checks and author response. Mele's [workshop guide](https://github.com/meleantonio/AC4E_Padova/blob/fdbc4e918dcda3c2980b16b07f1205fa1560876c/GUIDE.md), [verification loop](https://github.com/meleantonio/AC4E_Padova/blob/fdbc4e918dcda3c2980b16b07f1205fa1560876c/orchestration/verification_loop.md) and [slides 24–27, 31–32](https://www.economia.unipd.it/en/sites/economia.unipd.it.en/files/Mele_slides.pdf) supply dependency, exit and access decisions; the [risk-card form](https://github.com/meleantonio/AC4E_Pavia/blob/3847ae334a07dea9df4093fec74f9a7739520649/agent-harness/autonomous_agent_risk_card.md) is in the linked Pavia repository. The procedure above adapts those decisions to existing local records; neither a fresh agent nor a GitHub workflow is required.
