# Result Interpretation and External-Facing Report Protocol

Use this reference whenever interpreting figures or tables, assembling a results story, or producing an HTML/PDF/Word-style results report from empirical outputs.

## Numbering is mandatory

- Number figures and tables separately and sequentially: `Figure 1`, `Figure 2`, ... and `Table 1`, `Table 2`, ... .
- Give every displayed figure and table a concise substantive title.
- Do not mix ad hoc labels such as `Diagnostic A`, `D1`, or unnumbered mechanism tables into the main sequence unless the user explicitly asks for appendix-style labels.
- If an item belongs in an appendix, use an appendix convention consistently, such as `Figure A1` or `Table A1`.

## Every figure and table gets the same interpretation structure

For each item in a report or full figure walkthrough, provide all five components below. Do not omit a component merely because it seems obvious. For a conversational follow-up about one label or one missing-data pattern, answer just that question.

### 1. What the figure/table shows

Describe the visible or tabulated empirical pattern first. Report the economically relevant direction, magnitude, timing, group comparison, and uncertainty when available. Keep this section descriptive before moving to broader interpretation.

### 2. Importance and role in the paper

State why the item matters for the research question and classify its role using one of these labels:

- **Core**: central evidence without which the main story would materially weaken.
- **Supporting**: strengthens a central result, mechanism, or interpretation but is not itself the headline evidence.
- **Diagnostic**: primarily evaluates identification, measurement, sample support, timing, or data quality.
- **Appendix**: useful verification or robustness evidence that should normally stay out of the main narrative.

Also state the likely placement when useful: main text, results section, mechanism section, identification section, or appendix. Do not equate statistical significance with importance.

### 3. What the pattern can and cannot establish

State the warranted inferential content. Distinguish descriptive association, first-stage evidence, raw DID/DDD variation, adjusted regression evidence, event-study diagnostics, and causal interpretation. Do not turn a visual pattern or a non-rejected pre-trend test into proof of identification.

### 4. Connection to identification, sample support, or mechanism

Explain how the item contributes to the research design. Connect it to the relevant counterfactual comparison, support across design cells, treatment/exposure variation, timing, baseline-risk heterogeneity, dynamic mechanism, or other substantive channel. If the item does not materially inform identification or mechanism, say what narrower role it serves.

### 5. Interpretation notes

Use this final block to state the minimum contextual qualification needed to read the result correctly. Tailor the heading and tone to the audience as described below.

## Internal versus external-facing reporting

Distinguish working diagnostics from material intended to be shown to supervisors, seminar audiences, coauthors, referees, or other readers.

### Internal working memo

For private/internal analysis, be explicit. The fifth block may be titled **Concerns and next steps**, **Potential issue**, or **Follow-up**. State suspicious discontinuities, composition changes, weak cells, measurement concerns, nonparallel movements, unresolved robustness questions, or additional checks directly.

### External-facing HTML/report

For material intended to be shown to others, do not use headings such as **Problems**, **Weaknesses**, **Concerns**, or **Next steps** by default. Use neutral headings such as:

- **Interpretation notes**
- **Scope and context**
- **Reading this result**
- **Additional context**

Keep this section concise and proportionate. Do not expose an internal to-do list or speculative concern merely because it appeared during exploratory analysis. Separate private workflow tasks from reader-facing interpretation.

At the same time, do not conceal a limitation that would materially change the meaning, credibility, or scope of the result. If omitting a caveat would make the claim misleading, include it in neutral factual language and calibrate the substantive claim accordingly. External-facing presentation should be polished, not deceptive.

Examples:

- Internal: `Concern: the control group moves before treatment; test alternative windows.`
- External: `Interpretation notes: pre-policy movements are not perfectly flat, so the figure is treated as a diagnostic rather than proof of parallel trends.`

- Internal: `Next step: investigate small Black subgroup cells.`
- External: `Scope and context: subgroup estimates are less precise where cell sizes are small.`

## HTML/report layout

For HTML UI structure, navigation, and search behavior, also read `references/html-report-layout.md`.

When producing an HTML interpretation report, use a consistent card or section for each item:

`Figure N. Title` or `Table N. Title`

1. **What it shows**
2. **Importance: Core / Supporting / Diagnostic / Appendix**
3. **What it can and cannot establish**
4. **Connection to identification, support, or mechanism**
5. **Interpretation notes** for external-facing output, or **Concerns and next steps** for an explicitly internal working memo

After the item-by-item interpretation, add a separate synthesis section that builds the overall economic story. Do not let the synthesis replace the required interpretation of individual figures and tables.

## Assembling a briefing from existing outputs

Use this recipe when a briefing or report is built from figures and estimates that already exist.

1. **Read the current sources.** Read the project's research-purpose document, the latest results index, and each module's results notes. Then read the regression CSVs themselves; the prose summaries are not enough. For a large or unfamiliar module set, delegate a read-only check of the estimation code and CSVs that returns path:line evidence. Have it confirm: sample, treatment/grouping timing, policy clock, outcome definitions, weights, controls, clustering, the testing family behind each q value, and which heterogeneity analyses actually exist.
2. **Select the figures.** Choose by role (Core/Supporting/Diagnostic), not by significance. Inspect every chosen image with vision before using it.
3. **Build with a script.** Use a generator script, not hand-written HTML. Pull numbers from the CSVs and copy figures byte-for-byte. Record the SHA-256 of every source and the generator, plus git HEAD, in a manifest. Assert after the build that source hashes are unchanged and that each embedded image is byte-identical to its source. Embed images as base64 so the report works offline.
4. **Deliver.** Hand over the actual report and figure files (or embedded copies), not a path on another machine that the reader cannot open.

Pitfalls:

- **Old figure numbers.** Existing figures often carry their source module's numbers or English titles inside the image. Renumbering them externally creates visible conflicts during a talk. Either redraw the titles from the saved plotting data, or flag the conflict in the report and to the user. Do not leave it silent.
- **Mixed testing families.** BH q values from different testing families (one per module) must not share a single unlabeled column. Name the family in each table note so readers do not compare q values across families.
- **Denominators.** State each figure's denominator: fixed administrative pool, outcome-known sample, or common-support sample. Rates from different denominators must not be subtracted or divided into shares. Note any figure whose rows use different denominators even when the original caption does not.
- **Raw-cell direction.** Report the raw group×period cells next to the adjusted coefficient. If both groups fall and the comparison group falls more, say so explicitly. Never describe this as an absolute improvement in the exposed group.
- **Oral script.** Write the oral script at the evidence level actually reached. Words such as "protect" or "rescue" claim more than a conditional relative association supports.

## Explaining timing rows and cumulative bounds interactively

For a selected forest-plot row, inspect the plotted label, its source result key, the estimation command and construction of time indicators in that order. Then explain in plain language: the concern being tested → retained observations → unchanged outcome horizon → comparison/reference → estimate and limitation. Keep follow-up questions focused on the selected rows rather than repeating the entire figure walkthrough.

- Distinguish a pure-pre restriction from truncating follow-up: retaining only exits whose full outcome window ends before policy removes crossing-window pre events; it does not shorten their outcome horizon or necessarily alter post events.
- Check whether early and late post coefficients come from a single model with two group-by-period interactions and a shared pre reference. Explain each as its period's group gap minus the common pre gap, not late minus early. Retrieve the formal contrast before claiming attenuation or persistence differences.
- Do not inherit a preceding row's restrictions unless the code does so. A forest is a collection of specifications, not necessarily a cumulative sequence of sample filters.
- Separate exit-calendar timing from months-since-exit. Early-policy exits can have follow-up extending beyond a later competing-policy cutoff; splitting exit dates alone does not isolate exposure during the entire outcome window.
- When comparing a pooled post bin with unpooled event-study periods, disclose within-bin fluctuation and sparse support. A significant pooled coefficient does not establish a persistent effect in every constituent period; post-period fluctuation is not itself a failed pretrend test.

For cumulative-return bounds, first verify that each horizon partitions a fixed weighted event pool into confirmed return R, confirmed non-return N, and unresolved U. If so, explain lower = weighted R / total and upper = weighted (R + U) / total = 1 − weighted N / total. The upper bound is not 100% because confirmed non-return remains excluded. Missing records are not observed non-enrollment: a gap can hide an earlier return even if a later month is non-enrolled. Conversely, a confirmed return within the horizon establishes the cumulative outcome despite later attrition. Reclassify uncertainty at each horizon; do not add a constant unknown share to the entire curve. State that these are observed-sample identification bounds conditional on measurement, not confidence bands or predicted probabilities, and that cumulative ever-return is not current enrollment.

## Explaining a subgroup gap in linkage success

1. Start from the figure's eligible records **before** requiring a successful link. Left-join the existing linkage ledger on its verified key (e.g. `validate='many_to_one', indicator=True` for repeated events linked to a person-level ledger). Check that event keys and row counts survive. Keep unmatched ledger rows visible; they do not establish that a relative was absent.
2. Trace the actual classification code and the roster dictionary. Distinguish a missing roster from a roster explicitly listing no resident relative, a valid ID from a match at the required date, and an absent or invalid interview from a missing insurance answer. Assign each unclassified record to its first failed requirement in a stated order; if flags overlap, the attributed shares depend on that order. Keep the roster date, measurement date and event age distinct.
3. Using each subgroup's **full plotted denominator** and original weights, calculate the share successfully classified and the share lost at each step. Reproduce the plotted counts and rates group by group; verify the difference in success rates equals the negative sum of differences in loss shares before rounding. The most frequent failure overall need not explain the subgroup gap.
4. Lead with the step that accounts for the gap and give its rates in the two groups, alongside the classification rates. State the narrow inference: a roster can show that neither parent was listed in that household; it cannot tell who moved, why, whether the student was insured elsewhere, or the direction of bias. If a stage cannot be distinguished with the available flags, leave it unresolved.

## Checking exit-to-work claims in a rotating panel

1. **Link adjacent interviews first.** In basic monthly CPS, match adjacent calendar months within a four-interview block: origin month-in-sample 1–3 or 5–7, destination one higher. Check uniqueness of household identifiers plus person line within month, demographic agreement, plausible age change and endpoint question eligibility. Never link interview 4 to 5 as consecutive months. Define exits from observed in-school to explicitly out-of-school responses; distinguish observed credential gains and unknown attainment from exits with no observed gain.
2. **Count the transition that distinguishes the stories.** Among all linked exits, report employed at both interviews, newly employed, unemployed at exit and out of the labor force at exit, plus unknowns if present. Then divide the weighted employed-at-both count by the weighted employed-at-exit count: this answers how many workers were already working. Use the survey's reference week or month, not an assumed full month of work. Check the same share outside school-break months. Neither two employment reports nor a new employment report identifies the employer, hours change or reason for leaving school.
3. **Audit the delayed endpoint separately.** For a same-month-next-year comparison, tabulate scheduled reinterviews → validated links with known school status → out of school without observed credential gain → known labor status. Report the last group's composition with its own denominator. Non-enrollment at two interviews cannot establish no intervening return; employment at the endpoint cannot validate months worked during the gap.
4. **Test the group claim where the grouping variable exists.** If a supplement measures household coverage but the extract used for the large transition sample does not, reproduce the supplement benchmark's eligible, linked and positive counts in each group × period cell before adding work status. State whose policy is measured, its reference year and the co-residence restriction. Show four endpoint employment rates and their difference-in-differences with an interval accounting for shared households. Call an imprecise endpoint contrast inconclusive for that endpoint—not a replication or rejection of a duration result. Conditioning on observed non-return describes those respondents, not the people whose schooling the policy changed.

## Reconciling an apparent contradiction with a published result

For a paper or code audit, use `econ-replication-audit` to keep the quotation, original run, repairs, reconstruction and extension in separate columns. Plot matched contrasts on a common scale. Distinguish a blocked run from a discrepancy; show changes of target in a separate panel. If data and specification both differ, compare both orders where supported.

Use this sequence when local descriptive trends or a subgroup DID seem to have the opposite sign from a paper.

1. **Verify what the paper actually reports.** Read the outcome definition, sample restrictions, treatment/control construction, descriptive figure discussion and relevant regression table. Separate author-manuscript details from verified final-publication claims. A paper may report both an absolute decline in a figure and a negative adjusted effect; acknowledging only the latter can evade the user's actual objection.
2. **Retrieve the local replication before explaining.** Locate prior reproduction code and machine-readable tables, including nulls and specification changes. Read the exact rows rather than relying on project summaries. Distinguish historical estimates inspected now from regressions rerun now; do not propose as missing a comparison already completed.
3. **Construct a comparison map.** Record each analysis's population, period, outcome measurement, group identity, fixed versus time-varying assignment, parent or household linkage, health-observation restrictions, weights, controls and fixed effects. A health-group contrast and an access-group contrast are different estimands even if the outcome and policy date match.
4. **Check the common observations.** Join the smallest existing analysis caches on the exact unit-time key, validate uniqueness and report intersection/exclusion counts. Compare outcome values and weights on the intersection before blaming measurement. Recompute original-sample and intersection-sample group-by-period weighted means; preserve source files and save the reconciliation table.
5. **Compute the aggregate, do not infer it.** Sum weighted outcomes and weights over the intended population. Report subgroup shares and omitted or unknown groups when they matter. For period means, pool person-period numerators and denominators rather than taking an unweighted average of monthly percentages. Report own-group changes and the raw DID alongside adjusted historical estimates.
6. **Classify the reconciliation narrowly.** Distinguish a verified coding discrepancy, a verified difference in comparison or sample, and a remaining unexplained difference. A sequence of changing restrictions is not an additive causal decomposition. Opposite-signed contrasts can coexist without validating either causal interpretation.
7. **Do not splice separate DIDs into effect heterogeneity.** To claim that the paper's policy effect differs by health or another moderator, retain its exposure comparison within a common moderator-observed sample, estimate subgroup policy contrasts, and test their difference in an appropriately interacted model with lower-order terms. Describe this as a next analysis unless actually authorized and executed; a health-by-post coefficient alone does not establish heterogeneity in an access-by-post effect.

Lead the response with the strongest verified reconciliation and a compact numerical comparison, not a hypothetical example when actual cached data are available. Retain any true descriptive discrepancy rather than forcing agreement with the paper.

## Story construction

Build the story only after interpreting every relevant item. Organize the synthesis around economic logic rather than significance hunting:

1. motivating empirical pattern;
2. treatment/exposure or first stage;
3. main outcome result;
4. heterogeneity central to the research question;
5. mechanism evidence;
6. identification evidence and scope;
7. robustness/supporting evidence.

Distinguish headline evidence from diagnostics. A result can be statistically insignificant yet economically important as a bound, falsification check, first-stage diagnostic, or source of scope information.
