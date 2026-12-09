# Stata Backend Conventions

Apply these rules when the economics project uses Stata. They supplement the generic `econ-project-workflow` contract.

## Contents
1. Project entrypoint and modular do-files
2. Paths and file headers
3. Performance: bulk operations and loops
4. Safe data reduction and I/O
5. `preserve` / `restore` and temporary storage
6. Figures and tables
7. Fail-fast validation and merges
8. Weighted-statistics semantics
9. Reproducible execution
10. Regression code
11. Code-review checklist

## 1. Project entrypoint and modular do-files

Use `00_master.do` as the normal entrypoint for a Stata project unless the project has an established alternative.

A typical sequence is:

```text
code/
├── 00_master.do
├── 01_clean_core.do
├── 02_build_core_master.do
├── 03_merge_topical_modules.do
├── 04_construct_analysis_variables.do
├── 05_descriptives.do
├── 05_figures.do
├── 06_regression_analysis.do
├── 07_robustness.do
└── 08_mechanisms.do
```

Keep substantive stages separate when they have distinct responsibilities. `00_master.do` should set paths/globals, create required folders, define coarse rebuild/run switches, open the workflow/logging, and call stage files in order.

Subordinate do-files should use project globals established by the master. Avoid repeated `cd` calls and duplicated machine-specific path definitions.

## 2. Paths and file headers

Use the generic project folders:

```stata
global BaseFolder     "/path/to/project"
global CodeFolder     "${BaseFolder}/code"
global OriginalFolder "${BaseFolder}/data/original"
global WorkFolder     "${BaseFolder}/data/work"
global TempFolder     "${BaseFolder}/data/temp"
global OutputFolder   "${BaseFolder}/data/output"
global DocFolder      "${BaseFolder}/doc"
global LogFolder      "${BaseFolder}/log"
```

Start every substantive `.do` file with a concise header stating purpose, main inputs, main outputs, unit of observation, and key/panel order when relevant.

Example:

```stata
*===============================================================================
* File:    04_construct_analysis_variables.do
* Purpose: Construct the analysis sample and downstream variables.
*
* Inputs:
*   ${WorkFolder}/core_master.dta
*
* Outputs:
*   ${WorkFolder}/analysis_master.dta
*
* Unit of observation:
*   Person-month
*
* Key / panel order:
*   person_id ym
*===============================================================================
```

Add short comments before substantial blocks explaining statistical intent and data flow, not every trivial command.

## 3. Performance: bulk operations and loops

Prefer operations that process many observations/groups in one pass:

- `collapse`
- `contract`
- `egen`
- `bysort`
- `reshape`
- `merge`
- `append`
- direct `generate` / `replace`

For grouped descriptives, prefer one grouped operation to nested loops that repeatedly scan the full dataset.

Avoid using `foreach` or `forvalues` merely to make code shorter. Especially avoid nested loops whose bodies repeatedly call expensive commands such as `summarize`, `count`, `preserve`, `use`, `save`, `merge`, or `append` on a large master.

A repeated explicit block is acceptable when it is faster and easier to audit.

Retain a loop when it is technically necessary, materially safer for a systematic specification grid, or cheap enough that performance is irrelevant. Explain non-obvious retained loops briefly.

## 4. Safe data reduction and I/O

Load only needed variables from wide datasets when practical:

```stata
use person_id wave age_group outcome analysis_weight ///
    using "${WorkFolder}/analysis_master.dta", clear
```

Reduce observations early only after confirming the dropped records are not needed to construct lags, leads, baselines, transitions, future outcomes, or person-level variables.

Avoid repeatedly reading, saving, merging, or appending a large master. Prefer to prepare small extracts first, combine small files before a large merge when appropriate, and reuse stable work datasets when upstream construction has not changed.

## 5. `preserve` / `restore` and temporary storage

A small number of clear `preserve` / `restore` iblocks is fine. Do not place repeated large-data `preserve` / `restore` inside high-iteration loops.

Use storage according to lifetime:

- Stata `tempfile`: only within the current do-file/session;
- `data/temp/`: disposable intermediates that may need to survive across do-files or debugging;
- `data/work/`: stable cleaned/merged/analysis/supporting datasets used downstream;
- `data/output/`: final human-facing figures/tables only.

If a collapsed/intermediate dataset is reused later or underlies a final output, save it in `data/work/`, not `data/temp/`.

## 6. Figures and tables

Use `.png` by default for exploratory/review figures because they are easy to browse. Change format at publication stage only when required.

Use Word-readable tables by default, preferably `.docx` with `putdocx` when appropriate. Use legacy `.doc` only when specifically required.

Save final figures/tables under `data/output/`; save their machine-readable source datasets under `data/work/`.

For HTML figure-review reports, follow the generic `references/figure-review-html-benchmark.md` and `assets/figure-review-template.html` from `econ-project-workflow`.

## 7. Fail-fast validation and merges

Before important transformations, use checks such as:

```stata
confirm file "${OriginalFolder}/source.dta"
confirm variable person_id wave analysis_weight
isid person_id wave
assert inlist(binary_var, 0, 1, .)
```

For merges:

- verify intended keys with `isid` when appropriate;
- inspect `_merge` immediately;
- assert or explicitly check allowed merge states before dropping `_merge`;
- treat unexpected using-only rows, duplicate keys, or update conflicts as errors unless the design permits them.

Do not use:

```stata
merge ...
drop _merge
```

without validating the merge first.

Use `capture` only when an error is genuinely expected and handled. Do not blanket-wrap important construction in `capture` to keep the pipeline running.

## 8. Weighted-statistics semantics

Do not trade statistical correctness for speed.

If a table needs weighted means but unweighted nonmissing counts, construct explicit indicators and preserve the intended denominator, for example:

```stata
gen byte n_y = !missing(y)
collapse (mean) mean_y=y (rawsum) n_y [aw=analysis_weight], ///
    by(group1 group2)
```

Check that optimizations do not alter sample eligibility, treatment timing, health/education definitions, risk sets, missingness, weighting, denominators, transitions, or event timing.

## 9. Reproducible execution

Default practices:

- start substantive do-files with the intended Stata `version` and `set more off`;
- keep absolute machine paths in the master/configuration layer;
- set and document a fixed seed before stochastic operations;
- write logs to `log/` with stable names;
- explicitly sort on full key/order variables before order-sensitive panel operations;
- do not rely on state left by a previously run do-file;
- keep work datasets deterministic given the same inputs/code/settings/seeds.
- When a summary ledger intentionally retains unknown subgroup keys, use `egen ...=tag(keys person_id), missing` and `isid keys outcome, missok`; otherwise unique-person counts for unknown cells can silently become zero or validation can fail. Keep substantive missing categories missing rather than recoding them to Other.
- Check representative exported faceted bar plots visually: a shared category axis can insert all categories into every panel and overlap labels. Render different categorical dimensions separately from their small summaries, then combine graphs when needed. For same-category sex comparisons, reshape stored percentages wide into male/female series and use `(asis)` adjacent bars; if native `hbar, by()` still compresses category spacing, render each small panel independently and combine. A two-row legend reduces the plotting region: increase canvas height and use `graph combine, iscale(*.8)` as needed, then visually recheck both short and long category panels. Keep zero as the meaningful bar baseline and let each outcome's upper percent axis follow observed support rather than forcing 100. Wrap long Stata notes into several lines and explicitly label month-of-year ticks 1–12 rather than accepting a generic numeric axis.
- Run large figure export batches as tracked background jobs with a completion signal, then inspect Stata logs. A foreground timeout in the calling tool can terminate Stata mid-export without a do-file error; rerender from saved small summaries rather than rerunning expensive construction when only layout changes.

**Batch completion.** A zero shell exit code does not establish that the do-file finished: batch Stata can exit zero after a failed assertion, and even print `end of do-file`. Check the current run's log for an unhandled `r(#);` and its preceding command. Require an explicit completion message emitted *after* final assertions, and check the expected artifacts from this run; an echoed `display` command or a file left by a previous run is not evidence of success.

## 10. Regression code

Declare `double` separately before each precision-sensitive `postfile` field (for example `double b double se double p double lo double hi`); a single `double` before `b` does not give subsequent fields double precision. Integer keys can remain integer. If a cross-software check fails, first verify one-to-one model keys, sample and cluster counts and matching nonmissing fields; then compare maximum absolute discrepancies by column. Agreement on coefficients but not SEs or p-values is a reason to inspect the saved DTA storage types, not proof that estimation differs. If storage rounded the results, fix the declaration in the do-file or its generator and repeat the original check at unchanged tolerance. Size string ID fields for the longest composed ID (for example a `str20` field for a composed specification ID that concatenates design, sample and time-FE codes), and key downstream verification on structured columns (definition, outcome, time-FE) rather than on the composed ID string; a short `str8` silently truncates IDs so that distinct models collide on lookup. Read exported DTA dtypes and independently compare inference before reporting precision-sensitive results. Archive rejected low-precision output before re-estimation rather than treating rounded caches as exact native estimates.

Do not replace substantively distinct regression specifications with `collapse` or other data-reduction shortcuts.

Keep regression-specific controls, fixed effects, clustering variables, and common samples inside the regression do-file rather than in `00_master.do`.

Example:

```stata
local controls_main   "female married parent_coreside"
local fixed_effects   "i.calendar_year i.calendar_month"
local cluster_var     "person_id"
```

Use locals only for genuinely shared ingredients. Keep substantively different robustness specifications explicit rather than hiding meaningful differences behind overly generic macros/programs.

For systematic repeated regressions, suppress unnecessary output rendering where appropriate and provide coarse progress messages. A loop is acceptable when it materially improves correctness or consistency of a specification grid.

**Archive the reported contrast, not just the fitted model.** A marginal effect, nonlinear ratio, joint test or simulated policy difference may appear in the paper without being a row of `e(b)`. Immediately after the postestimation command, inspect its documented returns, export the named contrast or null, scale, point/test statistic, applicable uncertainty and model/sample ID, then generate the exhibit from that record. A joint-test p-value is not an effect size. Verify a clean rerun regenerates the record; a chat transcript or stored baseline fit alone is insufficient. Adapted from [stata-analysis, steps 4–6](https://github.com/Parado-D/stata-copilot/blob/200d9114dca2ef9d40133c936b09964b187e4268/skills/stata-analysis/SKILL.md). Choose clustering from assignment, sampling and dependence—not the panel ID by default.

**Durable model results.** `estimates store` names a fit in memory; `estimates save` writes only the active fit. For a multi-model `.ster` in `data/work/`, restore each named fit before saving (first `replace`, subsequent `append`). Record model ID and archive position, then reload each with `estimates use ..., number(#)` and check a distinguishing coefficient or fit statistic. Preserve keyed sample membership separately when sample identity matters.

**Coefficient extraction.** Key native `e(b)` columns by equation *and* term; align `e(V)` on the same stripe. Distinguish reference levels (`0b.group` with base 0) from nonbase terms omitted for collinearity (e.g. `1o.group`). Neither is an estimated zero effect. A parser that checks only for a leading `o.` misses factor-level omissions. Inspect the native names and omission mask (`_ms_omit_info e(b)` then `matrix list r(omit)`); the mask alone does not distinguish the reason. For a reported contrast, prefer the estimator's native postestimation result over reconstructing its interval from a generic coefficient table.

### Optional interactive Stata MCP

Use an explicitly named session per project or scratch question; save `e(sample)` immediately after each estimate. Do not depend on memory state for paper outputs: rerun the saved do-file in a fresh Stata process and compare samples, coefficients and standard errors. Use bundled example data for installation checks, not project records. For `tmonk/mcp-stata` 3.3.0, use an isolated Python 3.12 environment with the v1 MCP SDK (tested `mcp==1.30.0`); SDK 2.x lacks the FastMCP import used by this release. Verify the route at three levels: the agent client's MCP server test checks the configured server; confirm the Stata run tool appears in the intended conversation's tool list; then issue separate calls with the same session ID to check retained state. A direct stdio-client test exercises the server, not the chat integration. Logs can include Stata licensing information; avoid sharing raw startup output.

For a project parity check, name one table row and its unrounded source estimate before running anything. Use the same frozen input and specification in a new named MCP session and a clean batch process. In each, immediately record `e(sample)`, verify the observation key with `isid`, sort by the full key, run `_datasignature keyvars included` and compare `r(datasignature)` (Stata 19's `datasignature` wrapper does not accept a bare varlist); equal counts can hide different observations. Compare the two runs' N, cluster count, coefficient, SE and interval at a stated tolerance, then compare against the archived estimate separately: agreement between backends cannot catch a specification error shared by both. If the archive has only a rounded table or no saved keys, say exactly what could be checked. Report the tested row, not project-wide equivalence; a prepared script is not an executed test.

## 11. Code-review checklist

Before a long run, set `set varabbrev off` and spell variable names in full: a unique abbreviation today can resolve differently after an input schema change. Review `if flag { ... }` separately from `command ... if flag == 1`: the former branches once on the first observation, not row by row. To branch on whether *any* row qualifies, use `quietly count if flag == 1` followed immediately by `if r(N) > 0 { ... }`. Exercise mixed flag values so a one-row or all-equal test cannot mask the mistake.

Actively look for:

- nested loops containing expensive data operations;
- repeated scans of the same large panel;
- repeated large-master I/O;
- abstractions that cause many small passes over data;
- opportunities for grouped `collapse`/bulk operations;
- data products saved to `data/output/` that belong in `data/work/`;
- wide files loaded with many unused variables;
- restrictions applied too late when they could safely be earlier;
- `preserve`/`restore` inside expensive loops;
- merges whose `_merge` is not validated;
- `capture` hiding unexpected errors;
- panel code relying on implicit sort order.

Do not mechanically remove every loop or abstraction. Prioritize changes with a clear correctness, performance, reproducibility, or auditability benefit.

Weight/sample audit: `(rawsum)` inside a weighted `collapse` ignores weight magnitudes but still excludes zero-weight observations; it is not an all-row raw count. Keep a separately unweighted sample ledger when that denominator is needed. See `sample-transform-audit.md` and the [official collapse manual](https://www.stata.com/manuals/dcollapse.pdf), Weights/rawsum/cw. The example is not a benchmark-tested equivalence claim.
