---
name: econ-variable-selection
description: Use when selecting regression controls or predictors.
version: 0.1.0
metadata:
  hermes:
    tags: [economics, covariates, adjustment, prediction]
    related_skills: [econ-research-design, causal-inference, econ-descriptive-analysis, econ-project-workflow]
---

# Choosing variables for an economic question

## When to use

Use for “控制变量怎么选”, “这个变量该不该控”, AI-assisted covariate review, choosing among proxies, building an adjustment set, high-dimensional selection or interpreting changes across specifications. Start with the disputed variable if the question is narrow. For an existing study, reconstruct the implemented baseline before proposing a replacement.

The deliverable is a defensible **choice for a particular comparison**, not a universal ranking of columns. Keep the user's original specification alongside proposed alternatives. No external model, data upload or package installation is required.

## Start with the target

State the decision maker and unit, eligible population, exposure contrast and earliest possible response, outcome and horizon, comparison, identifying variation and inference unit. Separate intervention, assignment, eligibility, receipt and intensity. If a key fact is missing, look it up or give the conditional branches; ask only for the distinction that changes the recommendation.

- **Description:** define the raw gap first. If standardizing, specify the reference population, weights, comparable cells and which differences are deliberately held fixed.
- **Prediction:** set the date at which a forecast must be made, the deployment population and loss. A useful later predictor can be a bad control for an earlier intervention.
- **Causal effect:** identify the design and target (including total versus direct). Use `causal-inference` for the counterfactual, assumptions, estimator and inference. A graph check alone is not a design for IV, RD, DiD or treatment histories.
- **Model inputs:** a choice, an information state and a shock are not interchangeable predictors. For policy responses, take the timing and measurement map to `econ-structural-research`.

## Procedure

1. **Construct the short list.** Use the actual dictionary, questionnaire, code, institutions and closest studies. Separate candidate definitions of the exposure and outcome from candidate controls. Read [from variable definitions to decisions](references/variable-decisions.md). Return exact names, versions, clocks and unresolved measurements, not invented fields.
2. **Make the AI proposal contestable.** First reason from definitions without regression results when feasible. Record any outcomes already seen. Propose roles, paths, missing causes and consequential missing arrows. Challenge the recommendation with the nearest plausible alternative timing or selection rule. Save both accounts if unresolved. Do not vote over models or papers.
3. **Check combinations.** Distinguish required design terms, a defensible adjustment core, optional additions, exclusions and unresolved fields. For causal adjustment, read [whole-set and design checks](references/adjustment-sets.md). Audit the actual joint set, support and selection, not just individual labels. Distinguish a defensible empty set from failure to find a set. Use the [optional checker](scripts/audit_adjustment.py) on a supplied small DAG, not to infer edges from data.
4. **Select or explore within that design.** Read [statistical selection and specification comparisons](references/selection-and-comparison.md) when fitting models, exploring controls or comparing estimates. Keep broad searches possible. Separate theory-driven comparisons, statistical nuisance fitting, deliberately diagnostic failures and changes of target. Preserve nulls, errors and result-informed revisions.
5. **Check what was fitted.** Match realized columns, absorbed or dropped terms, observation keys, weights, support and uncertainty to the proposal. Separate changes in the estimation sample from changes in adjustment. A stable or more significant estimate is not by itself a reason to prefer a set.

## Deliver and verify

For a grid, hand off the verified term blocks, choice set, screening history and actual key-set identifiers to `econ-project-workflow`. Group only like targets. Preserve inference changes without treating them as additional point estimates.

Lead with **what to include, omit or defer, for which target, and why**. For a full audit return a variable decision table, the baseline and admissible alternatives or the remaining open path, the specification comparison and a short decision record. State which assumption would reverse the most consequential choice and how to check it. Keep routine answers short.

Check that every proposed term has a measured counterpart or an explicit gap, every material exclusion has a reason, and each reported comparison traces to the actual run or is labeled proposed. Keep versioned records in the authorized project workspace, not in this skill. Distinguish documentary checks, executable graph checks, estimates and post hoc interpretations. A failed adjustment argument can still leave a useful descriptive or exploratory analysis.
