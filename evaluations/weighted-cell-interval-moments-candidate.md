# Can cell totals reproduce a weighted interval?

Candidate for `econ-descriptive-analysis/references/data-pipeline-validation.md`, “Keep a partition boundary from changing the statistic”, bullets “Combine amounts before computing a rate” and “Check what will be read, then what was produced”. Narrowed extension: the reference already asks to keep interval endpoints in the figure source, to combine weighted positive and eligible totals across partitions, and to reconcile counts and weighted sums. It does not say which totals an interval needs when cells are reduced before collection. This candidate adds that step. It does not change the active skill.

When partitioned microdata are reduced to cell totals and the figure's interval endpoints are computed afterwards, carry the totals the chosen variance estimator needs and combine them by the correct key. Counts, weighted positives and weighted eligibles determine the point estimate, not its uncertainty. Reconcile the recomputed endpoints against a full-data reference on diagnostic cells, alongside the counts and weighted sums.

## Synthetic checks

All numbers below are synthetic and were recomputed with the linearized variance of a weighted proportion, `Σ w²(y − p)² / (Σ w)²`, without a finite-sample or degrees-of-freedom correction, and Wald 95% intervals.

**A. Same totals, different weights.** One cell has 100 records, weighted eligible total 100 and weighted positive total 50 (rate 0.50). With all weights equal to 1, `Σ w² = 100`, the SE is 0.050 and the interval is [0.40, 0.60], which excludes a benchmark of 0.35. With 4 records at weight 13 and 96 at weight 0.5, half positive in each group, every count and weighted total is identical, but `Σ w² = 700`, the SE is 0.132 and the interval is [0.24, 0.76], which includes 0.35.

**B. Same totals and same `Σ w²`.** Use the second weight pattern from A but a rate of 0.26: either 2 of the weight-13 records are positive, or 52 of the weight-0.5 records are. Counts, weighted positive total 26, weighted eligible total 100 and `Σ w² = 700` all match. `Σ w² y` is 338 in the first case and 13 in the second, giving SE 0.145 versus 0.073. Thus `Σ w²` is sufficient for a binary rate only at p = 0.5, where `(y − p)²` is constant. In general carry `Σ w²` and `Σ w² y` (for continuous outcomes also `Σ w² y²`) per cell.

**C. A cluster split across files.** Under a cluster-robust or design-based variance, the summed quantity is the square of each cluster's score total. If one cluster contributes a score total of 3 in each of two files, its contribution is (3 + 3)² = 36. Squaring within files and adding gives 18. Combine cluster score totals by cluster (and stratum) key across partitions before squaring, as the reference already requires for distinct-person counts. Record the number of clusters and strata used for the degrees of freedom.

## Decision and boundary

- Choose the variance estimator before reducing the data and keep its sufficient statistics: weighted moments for an independent-observation linearization, cluster-by-stratum score totals for a design-based or clustered variance, and one set of weighted totals per replicate for replicate weights. When a cluster or replicate structure cannot be summarized safely across partitions, compute the interval in the step that sees whole clusters.
- Check B also shows that a Wald interval can fall below 0 when the effective sample is small. Totals that reproduce the variance do not make the interval shape appropriate. Choosing a different interval method is a separate decision.
- Not needed for point-only figures, or for complete-population counts with no sampling uncertainty. A matching interval on a diagnostic slice does not replace reconciling the endpoints for all cells.
