# Stata causal-identification audit

Use this file when reviewing or proposing Stata code. The goal is to determine what the code estimates and whether it matches the causal design.

## First pass: reconstruct the code

Extract:

1. dependent variable;
2. treatment/exposure/instrument/running variable;
3. unit and time identifiers;
4. treatment cohort or event-time variable;
5. controls;
6. fixed effects;
7. sample restrictions;
8. analytic/frequency/probability weights;
9. clustering or other VCE choices;
10. estimator/package and important options;
11. post-estimation aggregation or plotting code.

Then state the implied estimand as precisely as possible.

## Generic regression and fixed-effects commands

For commands such as `regress`, `areg`, `xtreg`, or `reghdfe`:

- identify the coefficient that the user interprets causally;
- state the variation left after absorbed fixed effects;
- inspect whether treatment is collinear or nearly absorbed;
- inspect interactions and omitted categories;
- flag post-treatment controls;
- check whether group-by-time or unit-specific trends change the estimand or remove identifying variation;
- check whether clustering matches assignment and serial dependence;
- do not call a TWFE coefficient a valid DID estimate solely because unit and time FE are present.

## DID and event-study code

Possible commands include official Stata DID commands and community packages such as `csdid`, `eventstudyinteract`, `did_imputation`, `did_multiplegt_dyn`, `honestdid`, and related packages.

Because syntax and package versions can change, verify current documentation or the authors' repositories before giving exact syntax.

Audit these concepts regardless of command:

- cohort/first-treatment variable is correct;
- never-treated values are coded as the command expects. Test the *constructed formula inputs* as well as the raw cohort variable. For example, if a verified never-treated unit has a missing adoption year, the R expression `0 * (year >= NA)` is `NA`, not zero. Listwise deletion can silently remove the intended comparison group. Distinguish verified never-treated, verified treated and adoption status unknown; construct exposure separately for each and use the particular estimator's never-treated convention for relative time. Do not globally replace missing cohort or event time by zero. Compare group-by-calendar-period counts and the identities of retained controls before and after estimation. This is a failure case in a possible use of the [worked R example](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/econometrics/r-econometrics/SKILL.md#L99-L132), not a claim about the author's data; see [base R missing-value semantics](https://stat.ethz.ch/R-manual/R-devel/library/base/html/NA.html);
- not-yet-treated observations are handled as intended;
- treatment is absorbing if the estimator assumes it;
- event time is defined relative to first treatment and not accidentally reset;
- omitted reference period is intentional;
- anticipation periods are handled explicitly;
- event-time support is adequate at each horizon;
- aggregation weights match the desired ATT/event-study estimand;
- standard errors are clustered at an appropriate level;
- code does not use already-treated units as controls when the estimator is intended to avoid that;
- post-estimation plots are not mixing coefficients from incompatible estimators or normalizations.

For conventional TWFE event-study code such as interactions of leads/lags plus unit/time FE, explicitly assess contamination from heterogeneous treatment effects under staggered adoption.

## RDD code

For `rdrobust`, `rdbwselect`, `rdplot`, `rddensity`, or related commands:

- verify the running variable and cutoff;
- confirm whether the running variable is centered or the cutoff option is used correctly;
- identify sharp versus fuzzy treatment assignment;
- check bandwidth selection and whether manual bandwidths were chosen ex ante or after inspecting results;
- check polynomial order and avoid defaulting to high-order global polynomials;
- distinguish conventional versus robust bias-corrected estimates/inference;
- check covariate use and whether covariates are predetermined;
- inspect mass points/discreteness and manipulation concerns;
- confirm clustering or sampling assumptions;
- ensure plots and formal estimators are not being interpreted as identical procedures.

## IV code

For `ivregress`, `ivreg2`, `ivreghdfe`, or related commands:

- identify endogenous regressors and excluded instruments;
- ensure included exogenous controls are treated consistently in first and second stages;
- inspect first-stage output and weak-identification diagnostics;
- inspect overidentification tests only as limited diagnostics, not proof of exclusion;
- verify robust/clustered inference choices;
- assess many-instrument concerns;
- check whether fixed effects remove most instrument variation;
- check whether standard first-stage rules are appropriate for the number of endogenous variables, instruments, heteroskedasticity, and clustering;
- use weak-ID-robust inference when needed and verify the implementation against current documentation.

## Shift-share code

If the instrument is constructed as a sum of shares times shocks:

- inspect the base period for shares;
- inspect whether shocks mechanically include the observation's own outcome/exposure and whether leave-one-out construction is needed;
- inspect concentration of shares/shocks and effective number of shocks;
- determine whether identification is shock-based or share-based;
- check inference at the correct level for that identification story.

Do not audit only the final `ivreg2` line; audit construction of the instrument upstream.

## Synthetic control code

Possible implementations include `synth`, `sdid`, or other community packages. Verify package provenance and current syntax.

Audit:

- treated unit and treatment period;
- donor-pool exclusions;
- predictor/pre-treatment windows;
- pre-fit metrics;
- placebo loops and their comparison set;
- whether donor units are contaminated or treated later;
- whether inference is valid for the number of treated units and design;
- whether a staggered setting requires a method designed for staggered adoption rather than repeated ad hoc SCM runs.

## Common code traps

Flag these when present:

- generating event time after dropping observations in a way that changes treatment cohorts;
- replacing missing treatment dates with arbitrary large/small numeric values without checking command semantics;
- using `post` indicators that switch on before actual treatment because of date coding;
- using calendar year instead of exact policy timing when treatment starts mid-period;
- coding treatment at the individual level when assignment occurs at a cluster level;
- clustering below the assignment level;
- absorbing a treatment-by-group interaction that is supposed to identify the effect;
- including outcomes or mediators measured after treatment as controls;
- selecting bandwidths/specifications by statistical significance;
- reporting only preferred horizons after looking at all event-time coefficients;
- interpreting an omitted base coefficient as estimated zero rather than a normalization;
- writing an event study as `ib#.period#c.g` when `g` is time-invariant and absorbed by unit FE: with no `c.g` main effect Stata keeps every level and then silently drops another one for collinearity, so the reported reference period is not the intended one. Generate explicit `g×1(period==k)` dummies omitting the reference, and check the log for `omitted` before reading coefficients;
- independently re-computing `areg ..., absorb(id) vce(cluster id)` standard errors with K = slope + other dummies + constant only: areg's small-sample factor (N−1)/(N−K) also counts the absorbed FE levels (number of ids − 1), so leaving them out gives a constant SE ratio (≈√((N−K)/(N−K−G+1))) rather than a real discrepancy;
- using `preserve`/`restore`, merges, duplicates, or collapse operations that silently change the estimation sample.

## How to report a code audit

Use three separate labels:

- **Implementation**: Does the code run the intended estimator?
- **Identification**: Would that estimator identify the stated causal parameter in this setting?
- **Inference**: Are the reported standard errors/confidence intervals/tests appropriate?

A code fix cannot repair a failed identification assumption. State this explicitly when relevant.
