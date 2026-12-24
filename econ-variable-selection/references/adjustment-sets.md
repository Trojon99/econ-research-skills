# Which combinations are defensible?

## Identify the design first

| Design | What must survive selection? | Common mistake |
| --- | --- | --- |
| Randomized offer | Assignment probabilities, blocks, assignment unit and the target weighting. Distinguish adjustment for design from baseline precision. | Selecting controls by observed imbalance or conditioning the offer effect on take-up. |
| Observational adjustment | A credible route to exchangeability for the target, appropriate support, consistent exposure and outcome measurement. | Treating all early, predictive or commonly used fields as eligible. |
| DiD or panel | A comparison cohort, time origin including anticipation, untreated trend restriction and residual within-design variation. If trends are conditional, specify how baselines enter the **change** comparison and aggregation. | A time-invariant level absorbed by unit effects cannot by itself adjust for different trends. A lag can follow earlier exposure. |
| IV | Excluded instrument, endogenous regressor, exogenous terms, weights and common rows for the actual first stage, reduced form and IV. Check relevance and exclusion under those conditions. | Using an unconditional first-stage statistic for a conditional design or penalizing away the excluded instrument. |
| RD | Assignment rule, score, cutoff, side-specific terms and local support. Distinguish predetermined precision covariates from balance outcomes. | Trying to fix sorting or selective outcome coverage by adding controls. |
| Longitudinal decisions | Past treatment, covariate and observation histories at each decision. | A covariate affected by past treatment can confound the next dose. Specify a longitudinal estimand and sequential assumptions instead of indiscriminately controlling for it. |

Use the relevant method guidance in `causal-inference` for identification and inference. A concurrent policy may be a co-treatment, a separate cause or a response. If it is inseparable from the exposure, describe the bundle or find different variation; putting both in a regression cannot create that variation.

## Check a total-effect adjustment argument

1. Freeze a dated graph for the target. Include unobserved parents, treatment definitions and plausible selection mechanisms. For each disputed arrow or exclusion, record the economic channel, timing, source or maintained assumption, strongest objection, and an alternate graph if warranted. Resolve cycles by evidence on timing, not arbitrary orientation.
2. For **one exposure and one outcome in a DAG**, the classic sufficient back-door test excludes descendants of the exposure and blocks every path whose first arrow points into it. A conditioned noncollider blocks a path. A collider blocks unless it or a descendant is conditioned on. Check the entire path: another node may still block it. Being a collider is path-specific. See [Pearl, Definitions 1 and 3, §3.3.1](https://ftp.cs.ucla.edu/pub/stat_ser/r354-corrected-reprint.pdf).
3. Separate measured eligible nodes from forced conditioning. Enumerate alternative **inclusion-minimal** sets where feasible. No proper subset may still work within the stated restrictions; that need not imply fewest variables, uniqueness or best precision. Check plausible extensions and the exact proposed combination again. Do not union or intersect the variables from different solutions and assume validity. Across plausible graphs compare **whole passing sets**, including nonminimal ones; report which assumption each solution needs. Absence of a shared set is not failure of every design.
4. Compare relation to the target, measurement quality, missingness, overlap, remaining variation and precision. For an ATE check both treatment states over the target support; an ATT needs a credible untreated comparison over treated support. Standardize to the intended population; an arbitrary projection need not estimate its average effect. Tight overlap restrictions can change the target.
5. Keep observation distinct from intervention. Selection into linked, responding or employed records can open paths and change the population. Diagnose who was lost and what assumptions would recover the original target. Including a constant selection indicator in already selected rows does not repair selection. Holding a mediator fixed in a regression is not a direct-effect design.

If no admissible set is supported, name a remaining path or violated restriction, what could close it, and a feasible descriptive comparison or alternative design. Distinguish *no passing set among these choices* from *the empty set works*. The classic test is sufficient, not a general nonidentification theorem. A generalized adjustment procedure may make a different determination; check the criterion, graph type, effect and search limit first ([DAGitty manual, Covariate Adjustment Sets and Adjustment Criterion](https://cran.r-project.org/web/packages/dagitty/refman/dagitty.html)).

### When two graphs disagree

Suppose A and B both cause Y, and D also causes Y. In one account only A causes D; in another only B does. With no other edges, the minimal sets are `{A}` and `{B}`. Neither minimal set works in both graphs, yet `{A,B}` passes both. Now compare the second account with one where A causes D but **D causes B**. Every passing set in the second account needs B; the last account excludes B for the total effect. Check when B was determined relative to D. Until then report the two conditional analyses separately. The practical rule is to intersect lists of **passing sets**, not lists of variables or just the minima.

## Optional executable check

Run the bundled [checker](../scripts/audit_adjustment.py) with Python 3.9+ (standard library), from this bundle: `python3 -B scripts/audit_adjustment.py graph.json`. Use `-` for standard input. Run [regression tests](../scripts/test_audit_adjustment.py) with `python3 -B scripts/test_audit_adjustment.py`. These operations need no records or network.

Use exactly these seven keys; edges are directed pairs. Include both endpoints in `observed`. Keep observed and latent names distinct. `required` and `optional` are disjoint observed non-endpoints. A declared node outside both stays on paths but is not adjusted for. For an exact-set check put all proposed controls in `required` and leave `optional` empty. To find unconstrained minima over an eligible pool, make `required` empty. Run each plausible graph separately.

```json
{
  "treatment": "D", "outcome": "Y",
  "observed": ["D", "Y", "C", "A", "B", "M"], "latent": ["U", "V", "W"],
  "edges": [["C","D"],["C","Y"],["D","M"],["M","Y"],["U","D"],["U","A"],["V","A"],["V","B"],["W","B"],["W","Y"]],
  "required": ["C"], "optional": ["A", "B", "M"]
}
```

Here C blocks the ordinary fork. Adding A or B individually passes; together they open `D ← U → A ← V → B ← W → Y`. Any set containing M fails the no-descendants clause. A list of individually defensible additions is therefore not a license to search over their arbitrary combinations.

- `checks` covers the required set plus every subset of optional nodes. Read `passes_classic` for each. `descendants` names disallowed descendants; if present the path search is skipped. Otherwise `open_path` gives one open path in traversal order, not arrow directions or the sign of bias.
- `minimal_given_required` gives full sets minimal subject to the forced terms. `[]` means none passed; `[[]]` means no adjustment was required. `all_subsets_pass` refers only to this fixed core and optional pool, not to all possible specifications.
- Exit 0 means the audit ran, **not** that a set passed. Invalid input, cycles or resource limits give exit 2 with no partial report. Limits: 40 total nodes, 10 optional nodes and 50,000 visited path prefixes across the run. For larger designs check prespecified sets individually when feasible or use a suitable validated graph method. Do not remove substantive edges to make it run.
- Only the classic graph predicate is tested. No graph learning, statistical selection, support, temporal verification, missing-data correction, selected-population transport, effects of dynamic regimes or direct effects. Mixed graphs, uncertain directions and feedback are not inputs. A pass is conditional on the supplied DAG and does not certify causal identification in the study.
