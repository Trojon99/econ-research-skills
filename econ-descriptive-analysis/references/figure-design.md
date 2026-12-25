# Figure Design Reference

## Overall trends and subgroup contributions

Check two coverage windows in the actual extract: periods with valid outcome data and periods with both valid outcomes and subgroup measures. Plot the full overall series first; do not truncate it to the shorter window or display an unasked subgroup item as zero. Use all eligible respondents for population prevalence, not just outcome-positive respondents or those matched to another interview.

When the bar top is an overall rate, divide each subgroup’s weighted positive count by the common eligible population weight. To answer whether outcomes changed *within* a subgroup, divide that same numerator by the subgroup’s eligible weight instead; report these rates and raw event/eligible counts separately. Do not stack within-group rates or rescale contributions to 100%. Reconcile the segments to an independently calculated period rate before rounding, accounting explicitly for unknown subgroup status. Check that mutually exclusive and exhaustive components, such as full-time and part-time college enrollment, sum to their total on the same denominator.

Before comparing surveys, align or disclose the measurement month, school level and contemporaneous versus baseline group assignment. Repeated cross-sectional shares do not establish individual switches between states.

## Match the figure to the empirical question

| Empirical question | Preferred figure |
|---|---|
| Do treatment and comparison groups move similarly before policy? | Two-line or event-time trend plot |
| Does a baseline-risk gap change after policy? | Four-line group plot or gap-over-time plot |
| Are exits concentrated in school-break months? | Month-of-year lines for raw exit, return, completion, cleaned dropout; linked exit-month × return-lag heatmap, exit-cohort cumulative return curves and monthly exit-category decomposition (see “Linked exit–return spell diagnostics”) |
| Is a first stage visible? | Coverage/exposure trend by treatment status |
| Are subgroup patterns heterogeneous? | Faceted trend plots |
| What does one-time baseline composition look like? | Dot/bar plot; table only if exact values are central |
| Is attrition differential? | Follow-up share plot by baseline group |
| Are topical-module measures comparable over waves? | Wave-specific prevalence/mean trend |

For a gap in percentage points, plot the rates or subtract them directly. Setting each series to 100 in the base period compares proportional growth instead: a rise from 20% to 25% and one from 40% to 50% both end at 125, yet the gap widens by five points. Label the base period and omit the ratio index for a zero base.

## Diagnostic versus paper figures

Create diagnostic figures liberally when they help detect data or design problems. Keep publication figures selective.

A diagnostic figure may show:
- raw and cleaned definitions together;
- unresolved or missing categories;
- cell counts or support warnings;
- alternate age windows or timing definitions.

A paper figure should usually answer one substantive question cleanly and avoid unnecessary series.

## Graph-first hierarchy for empirical projects

A typical order is:

1. Main outcome by treatment/comparison group.
2. First stage or exposure outcome.
3. Main baseline-risk heterogeneity.
4. Transition/seasonality diagnostics.
5. Raw DID/DDD gap evolution.
6. Selected subgroup heterogeneity.
7. Mechanism-related descriptive patterns.
8. Attrition/support diagnostics.

Do not force all eight categories when they are irrelevant.

## When flows or duration are the object

See [Transition paths, spells and common denominators](transition-paths.md).

## Long-run trends across survey panels and policy phases

Use this sequence when extending a pre/post description across separate longitudinal panels or survey redesigns. A long calendar-time chart is not necessarily a continuous person-level panel or a causal event study.

1. **Build a coverage crosswalk before promising the chart endpoint.** From official documentation and actual files, distinguish panel label, collection/release year, reference months, rotation-specific coverage, interview frequency, and person-following rules. Store panel identity in keys; never link unrelated respondents across panels. Check overlapping releases for duplicate records and the intended weighting before pooling them. A release labelled with one year may describe the preceding year.
2. **Agree on a common population without silently replacing the existing sample.** Align age, education sector, baseline/entry timing, and health measurement. A cohort frozen at a policy month cannot simply be transplanted into a panel that never observes that month. Offer a separately named common-age or panel-entry comparison; distinguish genuinely pre-policy health from health merely measured at the start of a post-policy panel.
3. **Crosswalk measurement, not just variable names.** Compare question wording, monthly versus wave-level concepts, recall windows, completion signals, skip patterns, and missing-value codes. Short exits and returns are especially sensitive to changes in interview frequency. Use overlap years to compare matched calendar months and comparable populations in separate panels before averaging them; overlap is a diagnostic, not randomized evidence about survey mode, because old-panel attrition and new-sample composition also differ.
4. **Define the rate before aggregating.** Separate the share of exits classified as interruption from the incidence of interruption among previously enrolled risk observations. Preserve a common denominator for raw and classified event contributions. An annual aggregation of monthly risks is not automatically the probability a person drops out during a year. Check partial-year month coverage before comparing annual values; seasonality can make partial years misleading.
5. **Extend outcome follow-up beyond the last displayed exit date.** For an h-month non-return outcome, obtain linkable observations through that horizon, not merely through the final plotted year. Align administratively eligible exit windows across panels, then separately report individual missingness and complete-case selection. Known early returns need not be discarded because later follow-up is missing; unsupported non-return must remain unknown. Do not equate verified persistent-event contributions to a fully identified population dropout rate.
6. **Split policy phases when the environment changes.** Verify the provisions, implementation timing, affected ages/incomes/states, and plausible effects on the comparison group. Later reforms may be an extension of the research question rather than a reason to abandon the descriptive chart. For a specific policy effect, common year effects do not remove differential exposure to subsequent reforms. Check the whole outcome interval: an exit before a later reform may have return/non-return follow-up after it.
7. **Draw the evidence without manufacturing continuity.** Use aligned monthly small multiples when the user requests raw exit and classified paths; use annual summaries as a complement rather than replacing the requested monthly history. Apply support requirements outcome by outcome: do not automatically impose the longest forward horizon on raw exits or every panel merely to obtain matching years. If a strict common-support chart leaves only one annual point, label it as a restricted comparison and retain the broader supported paths separately. Explain whether blank space is a survey gap, an administrative-horizon display mask, or individual missingness; a masked month may still contain usable observations. Distinguish shaded unsupported regions from observed zero rates. Prefer aligned annual small multiples for long-run summaries and monthly companion charts for seasonality. Mark panel identity, redesigns, and distinct policy phases without automatically breaking a comparable population series at each panel boundary. Distinguish scheduled sparse measurement from missing or unidentifiable estimates: a line may connect actual comparable measurement occasions as a visual guide, with markers only at observed dates and a caption saying intervening years were not measured; it must not manufacture annual data or bridge failed estimates or incompatible instruments. Use outcome/group colors rather than panel-by-adjustment combinations for the main long-run chart, and put raw versus standardized paths in separate aligned plots when they overlap. Show overlap-panel estimates separately during comparability checks. Freeze an exploratory classification rule for an independent-panel replication before re-tuning it; cross-panel replication supports portability, not direct verification of exit reasons.

For example, in SIPP-based studies of the Affordable Care Act, verify the reference-year crosswalk against Census panel/release documentation and distinguish the youth dependent-coverage phase from the later Medicaid/Marketplace expansion phase. Do not label the entire post-enactment period as one homogeneous treatment or use a survey panel name as the policy date. Official starting points: https://www.census.gov/programs-surveys/sipp/methodology/organizing-principles.html and https://aspe.hhs.gov/reports/affordable-care-act-adolescents-0 . Recheck the applicable historical provisions rather than substituting current eligibility rules.

## Age-by-wave topical distributions

1. **Inventory measurement availability before counting survey occasions.** Inspect variable construction and actual valid responses by wave, alongside question wording, universes and codes. Distinguish repeated administration of the same item from an alternate health question in another module; availability of the latter does not justify either silently pooling it or claiming no other health measurement exists.
2. **Choose the population and clock explicitly.** For a request about each wave's current-age distribution, construct separately labeled wave-specific cross-sections rather than carrying forward a baseline age or requiring all waves observed. Keep the original policy sample unchanged; if the descriptive population removes eligibility exclusions (for example program-participation or attained-degree restrictions), disclose that difference. Align age and weight to the chosen record, preserve rotation identifiers, and report the calendar envelope across rotations. A wave spanning a policy boundary is not wholly pre or post.
3. **Reduce to one person-wave observation before aggregation.** Wave-level topical answers replicated across person-month rows must not receive repeated weight. Use a declared reference position, such as reference month four when justified by the data construction, and assert person-wave uniqueness. Do not call reference-month age exact interview-day age. Retain valid-interview and finite-positive-weight rules and count missing/NIU answers separately.
4. **Build a complete wave × age × response grid.** Save raw N, weighted numerator, weighted valid-response denominator and percentage. Include observed-zero categories explicitly, but distinguish an empty age cell from a zero prevalence. Five valid health responses may sum to 100% conditional on responding; report excluded missing responses rather than silently treating them as healthy or erasing them. Recalculate cell shares independently from keyed records and verify category sums within tolerance.
5. **Separate layout-only combinations from sample expansion.** To combine existing wave figures, read their validated aggregate CSV and group bars by age, then chronological wave; do not reread microdata or pool wave denominators. To extend the age range, first inspect cached coverage and the constructor's age/interview/universe filters: a youth flag may silently exclude newly requested ages. If the cache lacks them, read only needed columns from the approved master in one chunked pass, filter to the declared person-wave record, and save a reusable extract. Change only the requested age restriction. Before plotting, merge old and expanded tables one-to-one on wave, age and response; verify all overlapping counts, weight sums, denominators and percentages within explicit tolerance. Preserve the old outputs and record new-age support and missingness separately.
6. **Render comparable figures and inspect small segments.** Use the same category order, colors and percentage scale across waves. For a combined display, place a wave tick under each bar and one centered age label under each cluster, with light separators between ages and valid-response N above each bar. Widen the canvas as ages are added rather than silently binning ages or shrinking labels into illegibility; inspect both the overview and full-resolution export. Keep exact Fair/Poor values in an aligned strip when readable, otherwise retain them in the paired source CSV and say so; never drop small categories or enlarge them misleadingly. Keep timing and denominator visible. A binary aggregation can supplement interpretation but cannot replace requested full-category figures.
7. **Interpret endpoints and intermediate ages separately.** Check the actual cells before asserting a monotonic gradient or a threshold. A lower Excellent share can be offset by a higher Very good share. Different ages within a wave and changing respondents across waves do not trace individual aging; longitudinal change requires a separately constructed linked-person analysis.

## Stata rendering checks

- Put `legend(position(6) ring(1))` inside `by(..., ...)` as well as configuring the outer legend when a faceted figure needs a bottom legend; the outer option alone can leave the combined legend on the right.
- Label panel-specific risk sets and use `yrescale` when faceting outcomes with different denominators; never let one generic probability axis imply identical risk sets.
- Create display-only labels after saving audit summaries, and use a separate recoded display variable for missing categories: Stata cannot attach a value label to system missing `.`.
- Inspect exported images after rendering, not just graph syntax: long panel headings and horizontal-bar notes can clip even when Stata succeeds. Shorten/wrap labels, size subtitles explicitly, and rerender.

## Matplotlib rendering checks

- Force integer tick locations on relative-month or event-time axes. Default locators produce ticks such as −5.0 and 2.5, which read as non-existent periods.
- When group lines cross, put per-cell event counts into multi-line x tick labels (for example `2010H1\nG0 n=…\nG1 n=…`) rather than as point annotations. Annotations collide wherever the lines meet.
- In coefficient plots with value/p labels above each point, extend the y-limits by one row so the first label clears the panel title. Place the legend where it covers no series; check this on the rendered PNG.
- For reference-distribution figures, plot each placebo coefficient with its CI against its cutoff. Draw the actual estimate and its negative as horizontal lines, and print the position counts (|b|, same-sign b, |t|, p<.05) in a box on the figure.

## Repeated-event raw probability cells

When descriptive pre/post cells contain repeated events per person, compute weighted cell means with person-clustered uncertainty rather than independent Bernoulli standard errors. Native Stata intercept-only fits within each cell preserve the descriptive estimand; label them as cell-mean estimation, not new causal regressions. Independently verify the intercept sandwich using person sums of weighted residuals, the finite-cluster correction and Student-t degrees of freedom. Preserve per-cell event/person counts and distinguish them from unique people pooled across cells. Draw cumulative confirmed-return contributions on a fixed administratively supported denominator separately from outcome-known means; unknown-outcome bounds are not confidence intervals.

## Tables that remain useful

Use tables when exact values matter more than visual pattern:

- conventional baseline Table 1;
- sample counts by design cell;
- timing/variable-source audit;
- compact descriptive appendix;
- exact coefficients and standard errors.

If a table merely repeats a figure, omit it unless the user explicitly asks for exact values.
