# Retrospective panel timing and measurement

## Procedure

1. Identify the exact panel, waves, release, and target concepts. Consult the official panel-specific users' guide and Source and Accuracy Statement before using a current generic webpage; generic documentation may describe later designs.
2. Build a timing table with panel label, interview date, reference months, and released unit. Match policy exposure to the variable's actual reference date, not the file name or interview year.
3. Trace each outcome and baseline covariate through the questionnaire, dictionary, official recodes, and user notes. Record question universe, self/proxy response, current versus retrospective timing, spell limits, missing codes, and allocation flags.
   - For an imputed outcome, check how donors or predictions were chosen. Within each group and period, the released mean minus the respondent mean equals the imputed share times the difference between imputed and respondent means, using the same weights and mutually exclusive, exhaustive categories with positive weight. Compare these shifts across cells before interpreting a change. They can widen or narrow a gap; respondent means alone need not represent nonrespondents. Treat imputed group membership separately because it changes who enters each cell.
4. Separate monthly statuses from wave-level/current statuses repeated on monthly rows. Do not treat the latter as contemporaneous monthly measurements or automatically as pretreatment covariates.
5. Define the desired aggregation explicitly: any-month coverage, all-month coverage, point-in-time coverage, coverage duration, or transitions. Specify treatment of missing months and incomplete annual observation; these definitions have different denominators.
   - For overlapping “any occurrence” reports on the same person and event definition, map each report to its exact reference months. Remove the union of all negative windows from each positive window: an empty remainder means the reports cannot all be accurate, and a single remaining month locates at least one occurrence there. For example, reports of no, yes, no for months {1,2}, {2,3,4} and {4,5} place an occurrence in month 3; the same pattern for {1,2}, {2,3}, {3,4} is inconsistent. Two positive windows can share one occurrence if their remainders overlap, so they do not establish recurrence; disjoint remainders establish at least two occurrence months. To classify any occurrence within a target period, code yes if some positive remainder lies entirely inside the period, no if the negative windows cover the whole period, and unknown otherwise. With positive reports for {1,2,3,4} and {3,4,5,6} and a negative report for {3,4}, occurrence is established in both {1,2} and {5,6} without an exact month. This classification assumes accurate reports of a repeatable event with no further restriction on its timing or frequency. Keep the original reports and flag conflicts instead of choosing which answer to overwrite. Do not treat missing answers as negatives, and do not apply the rule to point-in-time status, threshold counts or changes in question universe.
6. Inspect transitions at wave boundaries and ordinary months before interpreting sharp policy-date changes. Retain rather than automatically delete boundary observations: real policy changes and reporting seams can coincide.
7. For cross-panel pooling, verify substantive equivalence of wording, universe, insurance categories, and recoding with official crosswalks. Keep panel/design identifiers and audit within-panel patterns before interpreting pooled changes.
   - When auditing follow-up age or eligibility in a frozen cohort, apply the declared observation-validity mask to those follow-up fields as well as outcomes. A nonmissing demographic field on an invalid interview row does not establish observed eligibility. Preserve reported age reversals/large jumps as separate diagnostics rather than silently correcting ages or reassigning baseline groups; verify that a validity-mask repair leaves unrelated path outcomes and model samples unchanged.
8. Verify actual project date coverage and upstream exclusions separately from documentation. Report which conclusions come from manuals and which come from inspecting the analysis file.

## SIPP: reference periods and redesign

The 2014 Panel has four annual waves: Wave 1 was interviewed in 2014 and primarily references January–December 2013; Waves 2–4 were interviewed in 2015–2017 and primarily reference calendar years 2014–2016. Each person can have up to twelve reference months per wave, not necessarily complete observations for all four years.

Earlier panels, including 2008, generally interviewed every four months about the preceding four months. Both generations provide monthly information. The redesign changed interview frequency and recall structure, not simply monthly data into annual data. The Event History Calendar reconstructs spells and their monthly statuses using retrospective reports. Much formerly rotating topical-module content was integrated into the annual questionnaire; do not assume every old item survived unchanged.

Use these official sources:
- Panel-specific Source and Accuracy Statement: https://www2.census.gov/programs-surveys/sipp/tech-documentation/source-accuracy-statements/2014/sipp-2014-SA-statement-wv1-wv4-public.pdf
- Panel users' guide: https://www2.census.gov/programs-surveys/sipp/tech-documentation/methodology/2014-SIPP-Panel-Users-Guide.pdf
- Design history: https://www.census.gov/programs-surveys/sipp/about/sipp-introduction-history.html

## SIPP insurance and education construction

Use official monthly coverage recodes for coverage estimates rather than interpreting EHC screeners as annual coverage indicators. Census warns that Wave 1 variables such as EPR_SCRNR and EMD_SCRNR can underestimate coverage by type. Relevant monthly recodes include RHLTHMTH (comprehensive coverage), RPRIMTH (private), RPUBMTH (public), RPRITYPE1 (non-military employer-related), RPRITYPE2 (direct purchase), and RPUBTYPE2 (Medicaid/medical assistance). Verify value codes in the exact release before programming. Public and private coverage can overlap; do not force mutually exclusive categories without an explicit research rule. Do not equate employer-related coverage with own-job coverage, or direct purchase with Marketplace enrollment; identify policyholder and Marketplace-specific fields when those distinctions matter.

Compare the documented no-link codes and identifier ranges with the released household roster by wave. Among non-sentinel values, count unique same-household, same-period matches above a proposed cutoff, including later entrants. Do not classify an unmatched or ambiguous pointer as a verified link.

For pre-2014 SIPP parent-source audits, distinguish EHIOWNER/ENONHH/EHEMPLY wave reports from monthly EHIMTH, EHIUNT and released owner recodes. Link RCUOW58A/B to same-household, same-month parent pointers and verify shared units rather than treating other-name coverage as parental. The official insurance crosswalk warns specifically that RCUTYP58/57 alternate coverage-recode editing was undocumented; audit disagreements with edited coverage without extrapolating that warning into proof that all owner IDs are wrong. State whether the deliverable measures released recode-defined co-resident source, wave-level reported source, or verified plan-specific monthly coverage; internal agreement among edited fields is not an independent gold standard. A failed stronger measurement gate should preserve useful proxies separately, not turn uncertified positive cases into substantive zeros.

For 2004/2008 SIPP core files, EENLEVEL codes the year of study (3–6 = college years 1–4, 7–8 graduate, 9 vocational, 10 non-degree), not the type of institution (verify the codes in the panel dictionary). The core files carry no two-year/four-year or public/for-profit indicator. A heterogeneity test that needs institution type can therefore only use year of study (upper versus lower division) as a partial proxy, and the write-up must say so.


Universe-restricted insurance items need an explicit coding rule. In pre-2014 panels, for example, RCHAMPM is asked only of people reporting military coverage and EHIOWNER only of people with a non-Medicare/Medicaid plan in some wave month (verify universes in the release dictionary). Decide whether not-in-universe means "not covered by that source" or missing, document the rule, and apply it identically across panels before pooling: coding NIU as missing can make a composite indicator that requires explicit negatives missing for most people. EHIOWNER is a wave-level item repeated on monthly rows.

Health items carried in topical modules are person-wave records with their own reference anchors and module schedules; the same wording can appear in different modules or panels with different anchor months. Verify each module's anchor month and wording before pairing waves, harmonize variable-name case before merging with core files on the documented person-wave keys, and apply the valid-interview mask at both anchor and follow-up: imputed or noninterview rows otherwise inflate support and can shift group gaps.

Distinguish educational attainment from enrollment spells. Enrollment content captures months and attributes such as level, school type, full/part-time status, and credential pursued. Do not label every enrolled-to-not-enrolled transition as dropout: inspect graduation, summer breaks, later re-entry, and right-censoring, and document the chosen persistence window.

Check each health variable's time anchor separately. Disability status can refer to interview time; being repeated on reference-year monthly rows does not make it a reference-year baseline measure. Do not generalize this timing to all health questions without inspecting them.

For interview-current student subgroups in annual public-use releases, trace the current enrollment screener into the released variable definition rather than assuming the questionnaire screen survives unchanged. A released reference-year screener, monthly reference-year enrollment or continuation flag conditional on December enrollment cannot by itself identify all interview-current students, especially new entrants in the interview year. If the needed timestamp or full status cannot be recovered, stop that subgroup and preserve feasible overall descriptives; do not silently substitute prior-December students. Before selecting one monthly row for person-level health, verify all copies within each person-wave agree and report the records excluded by the chosen weight-month snapshot.

Official measurement sources:
- Insurance guide with old/new crosswalk: https://www.census.gov/content/dam/Census/topics/health/health-insurance/Health%20Insurance%20User%20Guide-6.5.17.pdf
- Screener warning: https://www.census.gov/programs-surveys/sipp/tech-documentation/user-notes/2014-usernotes/2014w1-clarif_SCRNR_health_ins_var.html
- Content overview, including Marketplace questions from Wave 2 onward: https://www.census.gov/programs-surveys/sipp/about/sipp-content-information.html

## Household payments in rotating panels: CE feasibility check

1. Define whose budget, whose expense and what payment is observed. For college support, identify enrolled children before the medical payment using the MEMI roster (`CU_CODE`, `IN_COLL`; verify release-specific labels), never positive tuition. A consumer unit paying tuition is not proof that a parent paid for a particular child; an inside/outside-unit recipient flag does not identify the individual.
2. Link interviews using the documented consumer-unit key and visit sequence. Date each MTBI payment by `REF_YR` and `REF_MO`, not the file quarter. Use the release-matched expenditure classification and publication flags; state treatment of reimbursements, premiums and drugs. An expenditure threshold measures a large payment, not an unexpected illness. Use amounts for the main budget comparison: an education share can fall mechanically when only medical spending rises.
3. Tabulate positive payments by reference month alongside observed consumer-unit months before fixing the tuition window; transaction counts alone can reflect unequal calendar coverage. Choose a plausible billing interval independently of the estimated effect. Require complete observation of that interval, then distinguish positive, net zero, negative and unobserved outcomes. A recorded zero in one month is not zero support for the term.
4. Before pooling releases or estimating effects, report distinct unweighted units at baseline, with fully observed exposure, with complete billing-window follow-up, and with positive payments by exposure group. Recount narrow- and wide-window payers within the same fully observed households to separate newly captured payments from sample turnover. Also report how many households are lost to exposure overlap, rotation end, file end and missed visits. Keep these support counts separate from effect or power estimates.
5. Before calling another release an independent replication, match the overlap quarter on interview ID and month, then check the household key across *all* quarters after verifying ID resets and visit numbering. Excluding duplicate rows alone can leave the same family on both sides. Report how many complete windows the exclusion costs; freeze release selection before viewing signs.
6. For liquidity strata, distinguish the balance reference date from its collection date. A final-visit question about last year's balance may describe pre-payment resources but still select on surviving follow-up. Count missing final visits separately from missing amounts among respondents; never classify either as zero liquidity.

## Common-horizon transition diagnostics

1. Reuse a validated fixed-endpoint or term rule only if it implements the requested horizon: an autumn any-month indicator is not a fixed October endpoint. Record all aggregation and conflict rules before estimation; do not select months from the estimated effects.
2. Check each component's measurement frequency before constructing mutually exclusive states. In pre-redesign SIPP, monthly EENRLM combined with wave-reported RENROLL yields “enrolled this month, with a wave FT/PT report,” not independently observed monthly FT/PT. Even enrollment in all reference months does not locate intensity month by month. Preserve a monthly enrollment ledger and a separately labeled wave-report ledger rather than inventing a monthly four-state variable.
3. Freeze eligibility at the origin. Left-join exact scheduled endpoints and retain unknown destinations, age-outs, insurance changes and degree acquisition in that origin denominator. Report distinct people, person-intervals, unweighted events, weighted rates and endpoint observability, explicitly distinguishing all-origin from known-outcome denominators. Separate missing records, invalid records, item unknowns and administrative absence; terminal absence is an attrition proxy, not a verified cause.
4. Cross-tabulate attainment signals with destinations instead of converting graduation to dropout or deleting graduates. Name the enrollment scope: departure from undergraduate study may be movement to graduate or other education, not departure from schooling. Label entry as observed entry unless prior lifetime enrollment is actually measured.
5. For a non-summer adjacent-wave supplement, reconstruct both full reference windows by rotation, require the exact scheduled next wave, and check every covered month against the exclusion set. Filtering only wave-end months can leave summer in the reference period. Report which rotations survive and count distinct pre-policy calendar cycles separately from staggered rotation observations; several rotation-specific dates in one winter/spring are not several annual pretrend observations.
6. Date exposure using the entire relevant interval, including the reference window of a wave report. Keep enactment/phase-in intervals separate where the protocol requires it. Explain whether an alternative implementation date changes actual classification rather than mechanically refitting an identical sample.
7. For descriptive returns, fix a common follow-up window and distinguish confirmed observed returns, complete-window nonreturns and unresolved follow-up. If the window starts at a scheduled non-enrolled endpoint rather than the actual exit, call it return after observed non-enrollment, not duration since exit. Never bridge an unknown month and describe the linked observations as adjacent.

## Pre-anchor intensity views

When defining a baseline FT/PT view from a completed pre-anchor reference period, name it “prior-period FT/PT report, enrolled at the anchor,” not “anchor-month FT/PT.” Report the reference start/end, lag to the anchor, and whether policy-pre means pre-announcement or pre-implementation. Reference-period end is not actual interview date. Specify whether the rule selects the latest scheduled wave or latest observed report; never silently skip missing or adverse reports to find an earlier FT. Keep unknown prior reports outside the FT subset but inside the full baseline support table, and retain baseline-denominator outcomes within each explicitly named view.

## Return destinations with wave-reported intensity

- Audit all repeated copies within person-wave and reconstruct reference-window starts from calendar month/reference month before linking an intensity report to a monthly return. A monthly row does not locate the intensity in that month.
- Keep a return-wave report that also covers pre-exit enrollment separately unresolved or explicitly marked as report reuse; copied origin and return values cannot establish a genuine unchanged-intensity path.
- Validate with the first full reference window beginning after first observed recovery; never skip missing or adverse windows to find a favorable intensity. Retain re-exit, mixed monthly enrollment, individual support gaps, administrative support gaps, and report conflicts in the denominator. This future-defined follow-up is descriptive validation, not automatically a fixed-horizon causal outcome.
- Decompose return probability on a common return-status-known sample into mutually exclusive FT-report, PT-report, and returned-but-intensity-unknown outcomes; preserve unresolved return status as missing, not nonreturn. Check both raw-cell and coefficient additivity.
- Compare destination contributions with a joint person-cluster score covariance or an equivalent regression of the within-event outcome difference. A significant component versus an insignificant component is not evidence of unequal contributions. Separate returner composition from DID contribution and relative DID improvement from absolute treated-group improvement.

## Policy-date and seam diagnostics

### Seam robustness for a monthly-transition DID (pre-2014 four-month waves)

Audit seam timing whenever the event or outcome is dated by a monthly status change, such as exit, return, or coverage loss. Reuse applicable existing diagnostics first. Run the regression family below only when a seam robustness exercise is within the authorized scope; a bounded diagnostic request does not automatically authorize five extra models.

1. **Flag the seam.** Flag an event as a seam event when its first-changed month has `srefmon==1`, meaning the t−1→t change crosses two interviews. Merge `srefmon` once on the event key from the person-month history.
2. **Show seam shares before regressing.** Report the seam share overall and by calendar month. One quarter is a reference share only with balanced exposure to all four reference months, not a universal null for event timing. Compare seam and within-wave rates within calendar months; their difference describes reporting-boundary concentration but does not identify which events are real behaviour versus measurement error.
3. **Check the rebuilt timing.** Rebuild first-return timing from the history and check that it agrees exactly with the stored horizon outcome. This confirms that the seam flags attach to the correct events.
4. **Estimate a fixed family and report all of it.** Estimate the main model:
   - with a seam control;
   - on within-wave events only;
   - on seam events only;
   - fully interacted with seam, reporting `seam × (g×post)`;
   - plus a balance regression of the seam share itself on g×post.
   Report all five, with BH within each outcome family.
5. **Interpret with care.**
   - Call the within-wave-only estimate a boundary-excluded estimate, not a measurement-error-free magnitude. Its sample and seasonal composition can differ from the pooled estimate; report both with those differences rather than promoting either as the corrected truth.
   - Do not use the outcome-dated return seam as a control, because it is a post-outcome variable. Describe it only.
   - Seam status is collinear with season (non-summer events). A larger effect among seam events therefore cannot be read as measurement error. State this limit.

### Explaining peaks and troughs in monthly transition figures

Before interpreting peaks and troughs, read the figure's source CSV and average each calendar month across complete years. Split the pattern into three parts:

- **Academic calendar:** the June–July exit peak and the January end-of-term bump.
- **Interview seam:** the gap between seam and within-wave rates in the same calendar month.
- **Right-censoring at panel end:** the risk set shrinks and outcomes that need future months become impossible to compute.

Also check that the figure's sample, such as age range and enrollment type, matches the analysis sample before using it as evidence.

### Annual waves and policy dates

For annual SIPP waves, December–January transitions coincide with wave seams. Around a January policy start, compare levels, within-year transitions, year-boundary transitions, coverage types, and allocation/proxy patterns where available. Do not presume the redesign eliminates seam bias or that all variables suffer equally; benchmark evidence is outcome-specific.

For ACA analysis, distinguish enactment, registration, coverage-effective dates, state Medicaid implementation dates, and later tax settlement. Treat 2013 as before the major 2014 coverage expansion, not before every ACA provision. The 2013 reference year already uses the redesigned SIPP instrument, so a 2013–2014 comparison within the 2014 Panel is not an old-versus-new-instrument comparison, although it still crosses a wave seam. A single pretreatment calendar year supplies monthly diagnostics, not multiple years of pretreatment trend evidence. Verify exact state implementation dates and match them to education decision months; do not substitute a national year indicator for staggered exposure.
