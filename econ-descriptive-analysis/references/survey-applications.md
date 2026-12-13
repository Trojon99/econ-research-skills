# Survey applications: education states, health groups and composition

## Dynamic education outcomes

When studying enrollment, persistence, exit, or dropout:

- Distinguish raw exits from confirmed dropout, temporary breaks, completion, and unresolved follow-up when the data permit.
- Examine calendar-month seasonality before interpreting exit spikes as dropout.
- Plot risk-set denominators or flag weak support when transition rates are based on small numbers.
- Prefer a persistence/dropout definition based on observed future status over a hard-coded assumption that particular months are school breaks, unless the data or institutional rules justify the hard coding.
- Trace the same individuals from enrollment through non-enrollment and return; aggregate exit and later enrollment peaks need not involve the same people. Use `references/transition-paths.md`, “Linked exit–return spell diagnostics,” for the ordered audit and figure recipe.
- Reclassify events rather than deleting holiday months or people from the risk denominator. Label finite non-return as “not recovered by the stated cutoff,” and keep return-risk sets separate from future-defined dropout outcomes.
- Keep unknown outcomes as a third state (confirmed target, confirmed non-target, unresolved); never silently code an unresolved exit as zero. Pair any IPW or tipping-point analysis with transparent worst/best-case bounds.
- Build full origin-by-destination matrices for study-intensity transitions before selecting headline cells; a change in cross-sectional shares is not an individual transition.
- Read `references/panel-transitions.md`, “Dynamic education outcomes: detailed checks,” for classification audits, policy-crossing outcome windows, censoring and attrition diagnostics, tipping-axis explanations and sustained-exit denominators.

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
