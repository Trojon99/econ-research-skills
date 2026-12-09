---
name: econ-descriptive-analysis
description: Use when producing graph-first descriptive analysis.
---

# Empirical Descriptive Analysis

## Task triggers

Empirical-economics descriptive analysis with a graph-first workflow. Use when ChatGPT is asked to plan, code, review, or interpret descriptive statistics, trends, subgroup comparisons, sample composition, seasonality, baseline characteristics, raw DID/DDD cells, parallel-trends graphs, event-study figure diagnostics, or pre-regression diagnostics for microdata or panel data, especially in Stata projects. Prefer informative figures over tables, preserve exact-value audit files when useful, and align every descriptive output with the research design rather than mechanically summarizing all variables.

## Core rule

Treat descriptive analysis as a design-diagnostic stage, not a catalog of summary statistics.

Prefer figures whenever a figure can communicate the empirical pattern clearly. Do not create tables by default simply because descriptive statistics are requested. Retain tables only when exact values, sample counts, variable definitions, baseline balance, or compact coefficient summaries materially help interpretation or reproducibility.

## Workflow

1. Identify the research design before selecting outputs.
   - Determine the outcome, treatment/exposure, comparison group, timing, baseline variables, subgroup dimensions, and unit of observation.
   - Distinguish cross-sectional, panel, event-time, repeated cross-section, DID, DDD, RDD, and other designs.
   - Do not interpret descriptive differences as causal effects.
   - For a new-database exploration, cover the database's measurement structure and broad demographic, attainment, outcome, exposure, resource and dynamic distributions before imposing a policy-design sample. Distinguish exploratory coverage from later paper selection; do not prune outputs by statistical significance.
   - When the first request is to compare pre/post rates or see a long-run pattern, answer the descriptive feasibility question first and proceed with a comparable measurement plan. Keep the causal caveat brief and separate; do not turn a request to see the facts into a prerequisite demand for a complete causal design. Distinguish a policy-unexposed baseline from an otherwise comparable counterfactual.

2. Audit the analysis sample first.
   - Check observations and unique persons/units.
   - Check missingness and support in the cells needed for the design.
   - Check whether weights are cross-sectional, longitudinal, replicate, or otherwise design-specific.
   - Flag small cells and attrition before emphasizing subgroup patterns.
   - In a dynamically eligible sample, decompose falling group counts into age eligibility, eligibility-based exclusions, degree attainment, invalid or absent interviews, and item missingness before calling the decline attrition. Report overlapping exclusion masks or declare the ordering of mutually exclusive reasons; compare prior outcomes of retained and excluded people. Distinguish observation on both sides of a cutoff from a balanced panel with every required period, and check whether a narrow current-age window mechanically prevents full-window balance.
   - When joining survey panels, compare actual valid/NIU/missing distributions as well as code labels. A composite outcome requiring every component to be explicitly negative can lose almost all negative support in one panel. Do not plot its complete-case mean as comparable coverage; audit universes first, and if unresolved show confirmed-positive/unknown shares or transparent missing-data bounds (not confidence intervals).
   - Separate complete calendar/rotation-group administrative follow-up from individual follow-up. A year can pass the first check while subsampling or attrition prevents complete outcome identification; show unknown outcomes alongside confirmed-event contributions without redefining the risk set as future complete cases.

3. Build a small descriptive summary layer from the analysis master.
   - For continuation or redraw tasks, inspect the named prior reports, figure/source manifests and active analysis jobs before building anything. Prefer existing summary CSVs and person/person-month ledgers over rereading the master; inspect entry-point side effects before importing an old module, because a cache hit can still hash or load a prohibited upstream file. If an approved cache is missing, report that dependency rather than silently rebuilding it.
   - Aggregate once where possible, then draw multiple figures from the summary data.
   - For large person-month panels, prefer `collapse`, `contract`, `egen`, or equivalent grouped operations over deeply nested loops that repeatedly scan the full master.
   - Keep summary `.dta`/`.csv` outputs when useful for auditing, but treat them as supporting files rather than the main deliverable.
   - Reuse an existing working/analysis master unless upstream construction has changed.

4. Produce figures in research-priority order.
   - Main outcome trends by treatment/comparison group.
   - First-stage or exposure trends when relevant.
   - Baseline-risk or health-group heterogeneity central to the design.
   - Transition, persistence, entry, exit, or dropout diagnostics for dynamic outcomes.
   - Seasonality when transitions may reflect school calendars, survey timing, or other recurring cycles.
   - Raw DID/DDD cell patterns or health gaps before regression adjustment.
   - Selected demographic heterogeneity only when it helps assess support, external validity, or a substantive mechanism.
   - Attrition, missingness, or follow-up plots when panel retention matters.
   - Place points at actual reference dates, not equally spaced category positions. Mark survey redesigns separately from policy markers, and do not confuse enactment, implementation and survey changes. Inspect every rendered figure for clipped notes, readable labels and marker placement, and verify the delivered outcome count and time coverage.

5. Add tables only for information that is awkward or misleading as a figure.
   - Baseline characteristics with exact values.
   - Sample-support and small-cell counts.
   - Variable-definition or timing audits.
   - Compact regression/robustness summaries when the user explicitly wants exact coefficients.
   - Do not duplicate a figure with a large table unless exact numbers are needed.

6. Interpret the figures and tables economically.
   - Read `references/result-interpretation.md` whenever interpreting results, assembling a results story, or producing an HTML/PDF/Word-style interpretation report.
   - When producing an HTML interpretation/showcase report, also read `references/html-report-layout.md` and use its standard navigation row, section anchors, and functional search field.
   - Number every displayed figure and table consistently.
   - For each item, state what it shows, why it matters, what it can and cannot establish, how it connects to identification/sample support/mechanism, and the minimum interpretation notes needed for the intended audience.
   - Classify each item's role as Core, Supporting, Diagnostic, or Appendix.
   - Keep internal diagnostic concerns separate from external-facing presentation. Do not expose an internal to-do list in material intended for supervisors, coauthors, seminars, or other readers, but do not hide a limitation that would materially change the meaning or credibility of the result.

## Figure selection rules

Use `references/figure-design.md` when choosing figure types or organizing a figure set; its “Long-run trends across survey panels and policy phases” section governs joining panels into calendar-time comparisons. For long-run trends that connect survey panels, cross-panel measurement lookups and harmonization crosswalks, read `references/survey-panel-measurement.md`. For DID/event-study parallel-trends figures, pre-trend diagnostics, or dynamic-effect plots, also read `references/parallel-trends-figures.md`.

Prioritize the following:

- Two-group trend plots for treatment versus comparison groups.
- Four-line or faceted plots for treatment/comparison crossed with a binary baseline-risk group.
- Facets for race, sex, or other multi-category heterogeneity when putting every category on one axis would be unreadable.
- Relative event-time plots for parallel-trend diagnostics. If the figure is labeled or described as a parallel-trends figure, its x-axis must be relative to treatment/policy timing (for example, -4, -3, -2, -1, 0, +1, +2), not absolute calendar time.
- Seasonal month-of-year plots for entry/exit/dropout transitions.
- Gap plots for DID/DDD descriptives when the research question is about changes in disparities.
- Bar or dot plots for one-time baseline composition or topical-module prevalence.
- On coefficient or forest plots that display p-values, label each estimate with its significance stars next to the number (for example *** p<.01, ** p<.05, * p<.1) and state the star convention in the figure note. Widen the x-limit and place the legend in empty space so no label is clipped or covered. Phrase titles with an explicit level ("none significant at 5%") so that a 10%-level star does not contradict the title.

Avoid:

- Pie charts for empirical-economics research outputs.
- Dense spaghetti plots with too many groups.
- Large table dumps as the primary descriptive deliverable.
- Plotting every available variable mechanically.
- Smoothing away economically meaningful timing or policy discontinuities without justification.

## Stata conventions

When generating Stata code:

- Preserve the project's existing code style and naming conventions.
- Prefer explicit, auditable blocks for the most important figures.
- Use small loops for genuinely repetitive graph exports, but do not use nested loops that repeatedly rescan a large master when one grouped collapse can do the work.
- Build figure-ready datasets first, then graph from those datasets.
- Save figures into clearly named subfolders by purpose, such as `core_trends`, `health_heterogeneity`, `dropout`, `raw_ddd`, and `design_audit`.
- Export publication-friendly formats such as PDF, while preserving graph-ready data separately.
- Keep labels economically interpretable rather than exposing cryptic variable names in final figures when practical.
- Show the relevant time unit explicitly: month, quarter, wave, or event time. For parallel-trends figures, recode the x-axis to relative event time even when the underlying data are stored in calendar months/quarters/waves.
- Use weights only when their interpretation is appropriate; do not silently treat a cross-sectional weight as a panel weight.

## DID and DDD descriptives

Before formal regression, visualize the identifying variation.

For DID:
- Treat **relative event time** as mandatory for any figure called a parallel-trends figure. Construct event time as period relative to the policy/treatment date and use labels such as `-4, -3, -2, -1, 0, +1, +2` (or clearly ordered `Pre 4 ... Post 2` labels if needed). Do not use absolute calendar dates on the x-axis of the parallel-trends figure.
- Default to two complementary relative-time diagnostics when data permit: (1) raw treated/comparison outcome trends in levels aligned to event time, and (2) an event-study coefficient plot from the design-appropriate estimator.
- Show more than two pre-treatment event-time points when data permit and retain enough history to reveal differential dynamics.
- Mark the treatment boundary at event time 0 and any substantively important announcement/transition window in relative-time units.
- An absolute calendar-time outcome plot may be created separately to diagnose seasonality, composition, or calendar shocks, but label it as a calendar-time/raw-trend diagnostic rather than a parallel-trends figure and never substitute it for the relative-time parallel-trends figure.
- State the event-study normalization/reference period and show uncertainty.
- Do not call similar-looking raw trends, individually insignificant pre-coefficients, or a failed-to-reject joint pretrend test proof of parallel trends.
- If treatment timing is staggered or treatment effects may be heterogeneous across cohorts, do not default to a conventional TWFE lead-lag event study; route estimator choice through the causal-inference workflow.
- When parallel trends is a central threat, consider sensitivity analysis to bounded violations rather than relying only on pretesting.

For DDD:
- Plot the four underlying group paths when readable, or plot the within-group gap over time.
- Show how the relevant disparity changes for eligible versus comparison units.
- Report raw cells only as descriptive evidence; do not present the raw DDD as a causal estimate without the full identification argument.

For policy transitions:
- Mark or clearly describe enactment, implementation, and excluded transition windows when relevant.
- Avoid coding ambiguous transition months into pre or post merely to simplify a graph.

## Dynamic education outcomes

When studying enrollment, persistence, exit, or dropout:

- Distinguish raw exits from confirmed dropout, temporary breaks, completion, and unresolved follow-up when the data permit.
- Examine calendar-month seasonality before interpreting exit spikes as dropout.
- Plot risk-set denominators or flag weak support when transition rates are based on small numbers.
- Prefer a persistence/dropout definition based on observed future status over a hard-coded assumption that particular months are school breaks, unless the data or institutional rules justify the hard coding.
- Trace the same individuals from enrollment through non-enrollment and return; aggregate exit and later enrollment peaks need not involve the same people. Use `references/figure-design.md`, “Linked exit–return spell diagnostics,” for the ordered audit and figure recipe.
- Reclassify events rather than deleting holiday months or people from the risk denominator. Label finite non-return as “not recovered by the stated cutoff,” and keep return-risk sets separate from future-defined dropout outcomes.
- Keep unknown outcomes as a third state (confirmed target, confirmed non-target, unresolved); never silently code an unresolved exit as zero. Pair any IPW or tipping-point analysis with transparent worst/best-case bounds.
- Build full origin-by-destination matrices for study-intensity transitions before selecting headline cells; a change in cross-sectional shares is not an individual transition.
- Read `references/survey-panel-measurement.md`, “Dynamic education outcomes: detailed checks,” for classification audits, policy-crossing outcome windows, censoring and attrition diagnostics, tipping-axis explanations and sustained-exit denominators.

## Health and subgroup descriptives

When health is a baseline moderator or risk measure:

- Separate baseline health from contemporaneous or post-treatment health.
- Do not relabel a broad general-health measure as purely physical or mental health.
- When multiple health measures exist at different waves, show timing and comparability before combining them; verify question wording, universe, category codes and interview timing.
- Reconcile health-stratified trends to the original unstratified sample: better + poorer + unknown health must reproduce N, weighted denominators and positive numerators. Never assign health-unknown people to the poorer group.
- Before estimating health heterogeneity, use all eligible risk periods as the denominator and count risk periods, distinct people, outcomes and unknowns in every health × exposure × period cell; if the agreed support gate fails, report heterogeneity as indeterminate rather than changing cutpoints.
- Read `references/survey-panel-measurement.md`, “Health moderators: detailed checks,” for fixed versus occasion-based grouping, age-by-wave distributions, age-standardization support, persistent-risk histories and access-channel stratification.
- Plot the main baseline health split prominently if it defines the empirical estimand.

For race/ethnicity, sex, and other subgroup plots:
- Preserve the project's agreed category construction.
- Prefer faceting or a small number of targeted subgroup figures over one overcrowded figure.
- Flag small subgroup cells rather than overinterpreting noisy lines.
- For binary-outcome subgroup figures, label three quantities separately on the exhibit: weighted outcome rate, unweighted denominator with its unit (e.g. events with known outcomes), and distinct people with the named rare outcome. Never leave a bare count in parentheses.
- State the conditioning direction on composition charts: composition within each health group is not health composition within each demographic group. When a pooled sample becomes small after grouping, report distinct people and observations per subgroup on the same estimation sample; see `references/survey-panel-measurement.md`, “Subgroup composition and counts: detailed checks.”

## Default deliverable

Unless the user requests otherwise, provide:

1. A short figure plan tied to the research question.
2. Code or analysis that creates the figure-ready summary data.
3. The actual generated figures when execution was requested; graph-export code alone is sufficient only for a code/design-only request.
4. Only the minimum supporting tables needed for exact values and auditability.
5. A numbered, item-by-item interpretation of every displayed figure and table following `references/result-interpretation.md`.
6. A separate synthesis that assembles the results into a coherent economic story after the item-level interpretation.
7. For HTML reports, a compact navigation row immediately below the header with section links on the left and a functional report search field on the far right, following `references/html-report-layout.md`.

If the user explicitly says to prefer figures over tables, make figures the dominant output and keep tables in the background for verification only.

## Follow-up requests on existing results

When continuing, explaining or re-cutting results that already exist—paper-opening descriptives, deepening a promising signal, research briefings, follow-up level/change comparisons, reconciling with a published paper, explaining statistical annotations on a figure, event-study tail edits, or fixed-cohort deliveries—read `references/follow-up-requests.md`. Reuse validated outputs, reconstruct the delivered estimand from code and machine-readable results before writing prose, and do not re-estimate unless asked.

## Optional applied reference

Load `references/nonlinear-binned-functions.md` on demand for nonlinear binned functions, controls and inference boundaries. This reference distinguishes tutorial reading, primary-source checks and unexecuted software; it does not establish numerical validation.

## Targeted learning and outcome audits

- `references/bounded-quantile-outcomes.md`: load for its named target and assumptions; tutorial reading, selected primary-source checks and unexecuted software remain distinct.


## Regression foundations routing

- `references/regression-projection-inference.md`: load for CEF versus structural errors, linear projection/FWL, fixed-effects equivalence, coefficient contrasts and variance/inference objects, and for turning a fixed-horizon time-allocation chart into regressions on time spent in each state; algebraic identities do not establish causal identification.

For partitioned data, spatial joins, held-out predictions or interactive figures, use [data pipeline validation](references/data-pipeline-validation.md) before interpreting a plotted mark.
