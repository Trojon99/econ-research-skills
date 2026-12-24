---
name: econ-descriptive-analysis
description: Use when producing graph-first descriptive analysis.
---

# Empirical Descriptive Analysis

## Task triggers

Empirical-economics descriptive analysis with a graph-first workflow. Use when asked to plan, code, review, or interpret descriptive statistics, trends, subgroup comparisons, sample composition, seasonality, baseline characteristics, raw DID/DDD cells, parallel-trends graphs, event-study figure diagnostics, or pre-regression diagnostics for microdata or panel data, especially in Stata projects. Prefer informative figures over tables, preserve exact-value audit files when useful, and align every descriptive output with the research design rather than mechanically summarizing all variables.

## Core rule

Treat descriptive analysis as a design-diagnostic stage, not a catalog of summary statistics.

Prefer figures whenever a figure can communicate the empirical pattern clearly. Do not create tables by default simply because descriptive statistics are requested. Retain tables only when exact values, sample counts, variable definitions, baseline balance, or compact coefficient summaries materially help interpretation or reproducibility.

## From a question to a figure

For a broad search, plot comparable fitted contrasts once per verified point fit, not once per variance option. Show sample retention, failed branches and inference sensitivity beside them. Label other populations or horizons separately. For a benchmark paper, use `econ-replication-audit` and [reconcile the contrast](references/result-interpretation.md) before attributing a discrepancy.

1. State the comparison in words. Specify the outcome, unit, clock, population, denominator, weight and horizon. A change in a stock does not tell us which flow changed. A repeated cross-section does not identify individual paths.
2. Count rows and unique units. Show who enters, leaves or becomes unobserved. Separate a structural skip from a missing answer and administrative censoring from attrition. Inspect subgroup support before interpreting a gap.
3. Show the original measure beside the recode using common observations first. Then restore the intended samples to isolate composition. Check that the plotted denominator, timing and any weights reproduce a raw cell. If timing is not observed, show intervals or bounds instead of interpolating event dates.
4. Start with levels, then the comparison that distinguishes explanations. For a DID show raw group paths separately from estimated event-time coefficients. Preserve the reference period, sample and cohort weights; a plot alone cannot validate a counterfactual. Pass design questions to `causal-inference`.
5. Reuse the nearest verified output for a redraw. Save the values and counts behind the plot, label uncertainty and inspect the rendered result. State the main fact, a viable alternative explanation and what the exhibit cannot distinguish. Send construction defects to `econ-project-workflow`; take proxy validity to `econ-research-design`.

When comparing control sets, display retention and support by group and period, then compare the base on its own rows, the base on common rows and the expanded model on those same rows. Retain required design terms throughout. Equal counts need not mean equal records. Label a new reference population or weighting rule separately; take variable roles to `econ-variable-selection`.

For substantive analysis or a new figure set, use the relevant steps of [figure workflow](references/figure-workflow.md). For interpretation alone, start with the exhibit and its denominator.

## Default deliverable

Unless the user requests otherwise, provide:

1. A short figure plan tied to the research question.
2. Code or analysis that creates the figure-ready summary data.
3. The actual generated figures when execution was requested; graph-export code alone is sufficient only for a code/design-only request.
4. Only the minimum supporting tables needed for exact values and auditability.
5. A numbered, item-by-item interpretation of every displayed figure and table following `references/result-interpretation.md`.
6. A separate synthesis that assembles the results into a coherent economic story after the item-level interpretation.
7. For HTML reports, a compact navigation row immediately below the header with section links on the left and a functional report search field on the far right, following `references/html-report-layout.md`.

For a follow-up, reconstruct the original contrast and inspect the underlying values before editing. Reuse verified outputs; do not re-estimate just to explain a result.

## Choose by the decision at hand

Read the relevant passage when the question arises. Do not run every check on every task.

- [Choose chart, scale, layout, calendar axis or rendering checks](references/figure-design.md).
- [Reconcile plotted cells with upstream data and exported artifacts](references/data-pipeline-validation.md).
- [Check comparability across survey waves and composition within subgroups](references/survey-panel-measurement.md).
- [Distinguish exit, re-entry, persistence and duration on a common denominator](references/transition-paths.md).
- [Classify reported education states and unknown destinations](references/panel-transitions.md).
- [Apply the general checks to health and education panels](references/survey-applications.md).
- [Separate raw trends, dynamic estimates and the displayed event window](references/parallel-trends-figures.md).
- [Determine what an adjusted curve or a derivative represents](references/nonlinear-binned-functions.md).
- [Interpret endpoints, mass points and distributional contrasts](references/bounded-quantile-outcomes.md).
- [Distinguish projection, conditional means and statistical uncertainty](references/regression-projection-inference.md).
- [Re-cut, explain or reconcile an existing result](references/follow-up-requests.md).
- [Interpret individual exhibits and synthesize the economic pattern](references/result-interpretation.md).
- [Build a requested interactive report](references/html-report-layout.md).
