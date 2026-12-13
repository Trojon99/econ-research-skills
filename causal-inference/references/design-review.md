# Design review: from a proposed contrast to a verdict

## Choose the mode

Use one or both modes as needed.

### Design mode

Use when the user provides a research idea, institutional setting, treatment, outcome, or tentative empirical strategy and wants help choosing or building identification.

Follow this sequence:

1. State the causal question and target estimand in plain language.
2. Map treatment assignment: who is treated, when, how intensely, and according to what rule or shock.
3. Map available untreated or less-treated counterfactual observations.
4. List candidate designs that are genuinely supported by the setting, not every possible method.
5. For each plausible design, state the identifying variation and required assumptions.
6. Rank candidate designs by credibility, data requirements, and fragility.
7. Recommend the minimum empirical evidence needed before calling the design credible.
8. If Stata implementation is requested, provide code only after the design is specified.

### Audit mode

Use when the user provides identification prose, equations, Stata code, regression tables, or an existing design, or asks whether the project already has a causal result. For a project-wide verdict, search both active and archived design reports by treatment, outcome and comparison; follow each promising report to its machine-readable coefficient and diagnostic tables (search by basename if its original path has moved). Distinguish a recovered estimate from a fresh replication. Rank candidates by the credibility of the counterfactual for the stated outcome, not recency or stars; report the strongest candidate alongside the sensitivity most likely to overturn it. Distinguish using a legal rule as a control from using its variation for identification: check whom the rule covers and whether exposure moves in the predicted cells before crediting an existing regression with the proposed design.

Follow this sequence:

1. Reconstruct the intended estimand.
2. Reconstruct the estimator actually implemented.
3. Reconstruct the observations and comparisons receiving identifying weight.
4. Compare the intended estimand with the estimand actually delivered.
5. Enumerate identification assumptions and identify the most fragile one.
6. Check whether design-specific assumptions match the institutional setting.
7. Check treatment timing, anticipation, reversals, treatment intensity, spillovers, composition, and sample construction.
8. Audit fixed effects and controls for over-control or post-treatment conditioning.
9. Audit standard errors and inference.
10. Audit robustness/falsification tests for whether they address the actual threats.
11. If Stata code is supplied, inspect command semantics, variable construction, options, sample restrictions, absorbed effects, clustering, weights, treatment timing variables, and stored results.
12. End with a verdict and concrete next actions.

## Stata audit

Read `references/stata-audit.md` whenever the user supplies Stata code or asks how to implement a design in Stata.

Never infer causal validity from syntax alone. When code is supplied:

1. Translate each important command into the estimator and sample it implies.
2. Check whether treatment, cohort, event time, running variable, cutoff, instrument, fixed effects, and clustering variables are constructed consistently with the design.
3. Check whether a community command has assumptions or defaults that materially change the estimand.
4. When exact syntax or package behavior could have changed, verify current official documentation or the package author's repository before recommending code.
5. Separate "code bug" from "econometric design problem".

## Current-method literature refresh

Read `references/literature-verification.md` whenever:

- the user asks for the latest/current/best method;
- the design has staggered timing, continuous treatment, treatment reversals, few clusters, weak instruments, spillovers, high-dimensional controls, or another noncanonical complication;
- you recommend a specific modern estimator or software package;
- you are uncertain whether a methodological claim is still current.

For these cases, browse for recent methodological work. Prefer primary and authoritative sources. Verify bibliographic existence before citing. If a paper is a working paper or preprint, label it as such. Search for a published version and prefer it when available.

Do not cite a paper from memory when title, year, journal, DOI, or status is uncertain. Never invent a citation.

## Research-idea behavior

When the input is only an idea:

- Do not immediately prescribe DID, IV, or RDD.
- First ask what generates treatment variation and why it could be quasi-random or conditionally comparable.
- If the user has no defensible source of counterfactual variation, say that the idea does not yet have a causal design.
- Suggest what institutional facts, policy thresholds, rollout rules, lotteries, shocks, eligibility rules, or panel variation would be needed to create a defensible design.

## Policy-timing workflows

For event-study revisions, exploratory pre/post timing, baseline-characteristic × national-policy feasibility screens, whole-design audits after sequential narrowing, first-stage and placebo checks for an established estimate, story-level threats to event-conditioned outcomes, bounded exploratory rounds, and sparse cross-panel comparisons, read `references/policy-design-workflows.md`. For duration/return outcomes and outcome-dependent exclusions, read `references/applied-estimand-inference.md`, section “退出后恢复时间与政策分界”.

## Comparing groups and added controls

When replacing a DID grouping variable or comparing specifications with and without a control, follow the paired-sample and measurement audit in `references/applied-estimand-inference.md`, section “更换DID分组与加入控制变量”. Name the exact outcomes before running or retrieving results: restricted waiting time and returners-only duration are not interchangeable with return probability. Report every requested specification, including null results, rather than only the previously significant outcomes.

## Persistent outcome risk versus recovery

When the user switches from recovery after exit to whether a characteristic predicts exit/drop, rebuild the analysis denominator from the at-risk population; do not reuse an exit-only regression sample. State the persistent-outcome proxy, observation horizon, and unknown-outcome rule before estimation. Report group-specific pre/post changes separately from the group×Post contrast. Follow `references/applied-estimand-inference.md`, section “从恢复样本转向持续退出风险”, for construction and validation.

## Dynamic paths versus structural mechanisms

When the user asks whether a dynamic outcome requires a structural model, separate the tasks before recommending an estimator: a policy's effect on a finite-horizon path can be a reduced-form causal estimand; conditional transition effects, primitive mechanisms, unsupported policy counterfactuals and welfare require additional identification or modeling. Do not present several transition regressions as a fully identified dynamic decision model. Start with a common pre-treatment population and joint path outcomes, then audit the counterfactual; fixing the cohort alone does not establish DID. For implementation and interpretation, read `references/applied-estimand-inference.md`, section “共同分母动态路径与固定队列”. Use `econ-structural-research` if the question actually requires primitives or model-based counterfactuals.
