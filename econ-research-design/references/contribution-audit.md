# Economics Contribution Audit

Use this reference to test whether a proposed contribution is real, important, and supported relative to the closest literature.

## Build the Contribution Chain

Require a complete chain:

`Prior knowledge -> unresolved uncertainty -> new evidence or model -> belief changed -> economic consequence`

If any link is missing, describe the contribution as provisional and identify what must be established.

## Classify the Contribution

Use one or more defensible categories:

- **Theory:** reveal a mechanism, proposition, equilibrium force, or boundary not captured by existing theory.
- **Measurement:** construct or validate a measure that changes an economic conclusion or decision.
- **Identification:** isolate an object that prior designs could not credibly recover.
- **Mechanism:** distinguish among competing explanations rather than add another correlation.
- **Structural or counterfactual:** identify primitives and evaluate a necessary counterfactual, equilibrium response, or welfare object.
- **Boundary or external validity:** show why a result changes under economically meaningful institutions, constraints, populations, or equilibrium conditions.
- **Distribution or welfare:** reveal incidence, heterogeneity, aggregation, or welfare consequences hidden by average effects.
- **Policy or market design:** change the interpretation, targeting, design, or expected effects of a policy or institution.
- **Descriptive fact or data:** establish a fact that constrains theory or policy; do not treat new data alone as sufficient.
- **Synthesis or reconciliation:** explain why credible findings conflict or integrate previously separated literatures.

Do not require every project to contribute in several categories. Prefer one precise contribution over several decorative claims.

## Test the Claim

Ask:

1. **Existence:** Does the proposed project actually deliver the claimed object?
2. **Relativity:** Relative to which verified closest papers is it new or different?
3. **Importance:** Why would the difference change an economic belief, decision, or interpretation?
4. **Result dependence:** Does the contribution survive a null, opposite-signed, or heterogeneous result?
5. **Design fit:** Can the proposed evidence or model support the claim?
6. **Mechanism:** Does the project distinguish a mechanism from plausible rivals?
7. **Feasibility:** Can the largest uncertainty be tested before major investment?
8. **Audience:** Which economists would update, and why?

If the contribution hinges on a difference from an earlier estimate, align the populations, units and estimands first. Plan for the precision of the **difference**: add the two sampling variances and subtract twice the covariance. Overlapping samples can make independence implausible. A fixed theoretical benchmark adds no sampling variance. For independent estimates with anticipated standard errors of 0.02 and 0.04, the gap has a standard error of about 0.045. A two-sided 5% normal test has only about 20% power against a gap of 0.05. If that gap matters economically, non-rejection would do little to establish agreement.

Ask how an estimate entered the benchmark. If a review admits only estimates above a cutoff, its average cannot fall below that cutoff even when all studies share a smaller true effect. An independent replication and a small standard error for the gap do not remove that selection. Where complete results are available, repeat the comparison using eligibility criteria fixed independently of the estimates, keeping the outcome, horizon and weighting rule unchanged. Otherwise treat a proposed selection filter as a sensitivity scenario; the gap alone does not establish selective reporting.

The cutoff is often on the t-statistic rather than the estimate, so the implied threshold rises with the standard error. If all studies share a true effect of 0.05, a study with standard error 0.04 passes a one-sided z > 1.96 filter only about 24% of the time, and passing estimates average about 0.10; with standard error 0.02 the pass rate is about 71% and the passing mean about 0.06. In the example above, the whole 0.05 gap could come from the filter. Before presenting a smaller, more precise estimate as new, plot benchmark estimates against their standard errors and compare with the most precise ones. A slope in that plot fits selection, but also true effects that vary with study size or design. Corrections such as Andrews and Kasy (2019) identify the publication probability from systematic replications, or from a meta-study when true effects are independent of standard errors; the corrected estimate inherits that assumption and does not repair bias within the underlying studies.

For a claim about protection during a transition, start with the pre-policy population at risk. Cross the subsequent transition (changed/stayed) with the protection outcome (retained/lost); keep unknown endpoints explicit. Estimate all four joint probabilities on the same denominator and identify which cell accounts for the aggregate change. A decline in “changed and lost” need not mean more people “changed and retained”: fewer transitions, replacement coverage or differential observation can give a different economic interpretation. Do not infer individual counterfactual moves from net cell changes. If the distinguishing cell is too imprecise, report a useful decomposition, not a demonstrated mechanism.

State the strongest objection before endorsing the claim.

## Repair Weak Claims

Replace:

- "No one studies this country" with the economically meaningful institution or boundary that changes the prediction.
- "We use new data" with the previously unobservable object or test the data enables.
- "We apply a new method" with the bias, parameter, mechanism, or counterfactual the method resolves.
- "We fill a gap" with the exact unresolved uncertainty and why it matters.
- "We find a significant effect" with the belief, mechanism, distribution, welfare, or policy conclusion that changes.
- "This is the first paper" with a verified, bounded comparison or a more restrained relative claim.

## Formulate a Provisional Claim

Use this structure:

> The closest literature establishes **X** under **Y**. It does not yet establish **Z**. The proposed project uses **A** to distinguish or estimate **B**. If credible, this changes **C**.

Fill every element with source-backed content or label it as inference or unknown.

## Answer "What Is Our Contribution?"

When the user asks what the project contributes, answer with these parts in order:

1. **One main contribution, or a short set of candidates when still exploring.** Use the provisional-claim structure. A levels-to-dynamics extension is only a candidate: explain what economically distinct pathways or accumulated outcomes it separates and what interpretation changes. Opposite-signed coefficients in different selected samples do not by themselves decompose or reconcile an aggregate level effect.
2. **Secondary contributions.** Mark these as not the selling point.
3. **What cannot be claimed.** List mechanisms, concepts and data or design features that the closest papers already own. A mechanism named in the closest paper's abstract cannot be claimed as new.
4. **Strongest objections.** These usually include scoop risk from the closest authors, comparison-group confounding, and specification-dependent magnitude.
5. **Decision and target outlet.** Give the decision and the realistic outlet tier, with the uncertainty stated.
6. **Draft contribution sentence.** Give one draft English introduction sentence.

If the user asks to record the contribution, save the full statement in the project's own records (for example its log and briefing document) and keep any persistent note to a short pointer.

## Verify the Closest Paper Before Proposing Extensions

1. Inspect the empirical specification, variable definitions, secondary outcome tables and appendices—not just the abstract or headline result. A proposed employment, health or alternative-choice extension may already be present outside the main table.
2. Compare treatment-group clocks explicitly: contemporaneous/time-varying versus fixed baseline status, whose exposure is measured, and whether individuals can switch groups. Compare the policy calendar with the outcome/event clock; shared variable names do not establish an identical design.
3. Preserve the exact operational zero category and unknowns. Do not turn “does not meet the qualifying coverage definition” into “has no insurance,” or a parent's coverage into the child's actual coverage; these shortcuts change the implied counterfactual.
4. Distinguish a panel's starting year from entry into education or another economic state. Moving the observation start does not reset individual duration or eliminate completion; an entry-cohort restriction changes the population.
5. Separate contribution from supporting diagnostics. Exposure switching or a better control-group description strengthens interpretation, but becomes a substantive contribution only if it distinguishes an important mechanism or changes an economic conclusion. Post-policy group splits remain descriptive unless their selection is identified.
6. If new source reading contradicts an earlier novelty claim, correct the claim before writing the summary. State the source version and page/table; do not silently promote an author manuscript into a verified final publication.

## Reach a Decision

Use one of these conditional outcomes:

- **Worth pursuing:** the question, evidence leverage, and relative contribution support a bounded pilot.
- **Promising if repaired:** a meaningful contribution may exist, but a named literature, design, measurement, or feasibility gap binds.
- **Not supported yet / park:** the current evidence does not establish importance or distinctiveness, or the required design is infeasible.

Pair the decision with the cheapest informative next step.

## Produce a Synthesis Only on Request

Do not create an RP, research plan, proposal, long contribution memo, or final positioning document unless the user explicitly requests it. Continue the dialogue otherwise.

When requested, preserve uncertainty and source hierarchy. Do not convert provisional ideas into definitive claims for the sake of a polished document.
