# From analytic sample to an auditable exhibit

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
