# High-dimensional selection and interpretable comparisons

## Decide what the algorithm may change

Keep exposure, outcomes, design terms and target fixed. Build an explicit map from each construct to the entered terms, including reference categories, transforms, interactions and absorbed effects. Separate a justified core from optional predictors, exclusions and unresolved variables. Never send weights, identifiers or assignment labels into a generic feature search simply because they are numeric. Check which columns actually vary and which are collinear after the design transformation. VIF, predictive importance, balance or a t-statistic alone cannot decide which cause to omit.

**Two different uses of a selected set:**

- If every fitted subset will be described as independently identifying an effect by adjustment, check each **complete** set. Testing only the core, individual additions or even the full pool can miss an invalid intermediate set. For example on `D ← U → A ← V → Y`, the empty set and `{A,V}` pass the classic test but `{A}` opens the path. Restrict the search to defensible bundles or show unsupported specifications separately.
- If selection approximates nuisance functions of a fixed, justified information set, the learner dropping a column does not assert that its causal arrow is absent. Justify that full information set and the estimation assumptions; assess approximation error, overlap and sensitivity to forcing key causes. A selected subset is not a newly discovered adjustment set. Recheck the interpretation if using it later as an ordinary regression specification.

## Choose the statistical job

| Job | Implementation check | What it does not deliver |
| --- | --- | --- |
| Linear post-double-selection (PDS) | With eligible controls X and protected terms handled as specified, select X for Y and separately for each target regressor D. Refit Y on D, protected terms and the **union** of selected controls. Preserve the per-equation lists, penalty rule, scaling, sample and final variance procedure. | Outcome-only Lasso and the intersection can lose treatment predictors. An arbitrary tuned Lasso followed by naive inference inherits no automatic guarantee. |
| Partialling out | In a partially linear model, estimate the conditional means of Y and D given X; use the respective residuals in the target equation. Verify remaining treatment variation and the target under heterogeneity. | Not the same operation as refitting on a union. A residual slope is not generically the population ATE. |
| Double/debiased ML | Choose a score for the actual target and identifying assumptions. Learn nuisances off-fold, evaluate the orthogonal score on held-out units, then combine scores and estimate uncertainty for the dependence structure. Record split IDs, seed, repetitions, tuning and overlap. | Cross-fitting alone is not orthogonality, good prediction is not exchangeability, and fold assignment is not a variance estimator. |
| Forecasting | Define the prediction date, horizon and loss. Split first by the deployment unit and time; fit imputation, scaling, feature selection and tuning inside training data. Reserve a final evaluation sample. Compare with a simple benchmark. | A field available only after the forecast origin leaks information, even if called baseline. Predictive importance does not identify a mechanism. |

For PDS justify approximate sparsity, design conditions, penalty and sampling assumptions for the implementation. No fixed ratio of predictors to observations settles suitability. Verify protected terms **at each stage**: unpenalized in learning, partialled out, and forced only at refit can differ. Inspect actual versions and commands, not just an estimator label. For clustered panels keep dependent histories together when independence is across units; address common shocks or time ordering separately. Learn preprocessing within the relevant training split. Distinguish effect modifiers from other adjustment variables and independently assess a discovered targeting rule. See `causal-inference` for panel DML and policy evaluation.

Method checks: [Stata dsregress, controls, missingok and Methods and formulas](https://www.stata.com/manuals/lassodsregress.pdf), [inferential lasso assumptions](https://www.stata.com/manuals/lassolassoinferenceintro.pdf), [pdslasso: protected terms by stage](https://github.com/statalasso/pdslasso/blob/207fb156c11b4fef3f8d46964f186ad4f57573a2/ivlasso.ihlp#L93-L100) and [PDS union](https://github.com/statalasso/pdslasso/blob/207fb156c11b4fef3f8d46964f186ad4f57573a2/ivlasso.ihlp#L300-L311), [hdm implementation, double selection and partialling out](https://github.com/cran/hdm/blob/82e5d709a5887ee593f720c27076fdc571940b13/R/rlassoEffects.R#L206-L271), [DoubleML scores](https://docs.doubleml.org/stable/guide/scores.html) and [resampling](https://docs.doubleml.org/stable/guide/resampling.html), [scikit-learn data leakage](https://scikit-learn.org/stable/common_pitfalls.html). These are method-specific references, not interchangeable command defaults.

## Did the controls change, or did the sample change?

Reconstruct actual keys at the estimation unit, not just N. Track eligibility, observed outcome, candidate completeness, fold membership, selection and final estimation separately. Inspect dropped singletons, absorbed terms, imputation, links, trimming, weights and support by treatment, period or cohort. A variable absent from the final formula may have removed observations earlier. In Stata `dsregress`, the default uses the candidate-complete estimation sample; `missingok` can re-admit records missing only unselected optional controls in the final fit, not in the initial lassos. Verify both samples. Re-entry is not a solution to nonrandom missingness.

When comparable, hold outcome, treatment coding, design, weights, estimator, reference population and inference convention fixed:

| Column | Rows | Specification |
| --- | --- | --- |
| A | All eligible for the base | Base, retaining necessary design terms |
| B | Verified common keys | Same base |
| C | Same common keys | Base plus the proposed block |

Label a raw or underadjusted base as a diagnostic if it cannot identify the target. A→B shows the change under sample restriction; B→C shows the change under adjustment there. Neither establishes the sign of confounding, a mechanism or mediation. For noncollapsible measures compare marginal contrasts on a common target; for weights learned from X, changing X may change the weights too. If fitting changes the sample again, rerun on reconciled keys or explicitly separate that change. Distinguish freezing a previously selected model for this diagnostic from **reselecting** on new rows. Do not force a tiny global complete-case sample across unrelated questions; label pairwise comparisons.

## Preserve broad exploration

Assign separate IDs to the realized point fit, requested contrast and inference variant. An alternative variance command can change the fitted keys; compare them before labeling the row variance-only. Preserve equal-valued distinct fits and record verified aliases. For planned grids, failures and resumption use the specification exploration guide in `econ-project-workflow`.

Start with the economic baseline, then vary coherent blocks, measurement windows, proxies, functional forms and samples. Distinguish adding each block to a common base from accumulating all previous blocks. Keep estimates on different populations, scales, interventions or horizons in separate families. A change only in standard errors is not a change in the point estimate. Report the full range and a specification plot or compact comparison when helpful; distinguish a displayed subset from all attempted variants.

For each attempt save `spec ID and parent | question/graph version | reason and prior results seen | exact term blocks and omissions | sample-key reference and counts | estimator, weights and inference | code/data version, settings, folds and seed | effect, units and uncertainty or failure | reporting decision`. Log the planned versus visited grid, screening, stop rule and untried branches. Keep non-significant fits and failed runs distinct. Explain post hoc discoveries as such. For formal claims define the family, account for selection and dependence or use genuinely held-out evidence. A permutation needs a defensible assignment mechanism; replay the relevant search if that is what is being calibrated. Multiplicity corrections cannot repair invalid controls.
