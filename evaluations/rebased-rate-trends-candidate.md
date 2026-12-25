# Can rebasing hide a widening rate gap?

Target: `econ-descriptive-analysis/references/figure-design.md`, “Match the figure to the empirical question”, pre-policy trends and gap rows.

For a percentage-point comparison, keep the raw rates visible. If a chart sets each group to 100 at baseline, recover the original rates before interpreting the gap. The index divides each change by a different baseline when starting rates differ. Label any companion index with its base period and retain the same observations and weights.

## Paired check

Two synthetic groups have 100 people each at both pre-policy dates. Event counts rise from 20 to 25 in A and from 40 to 50 in B. Both indices end at 125. Does the B minus A gap stay fixed?

- No. It rises from 20 to 25 percentage points even though both rates grow by 25%.
- Change only B's final count to 45. Its index ends at 112.5, yet the gap stays at 20 points. Diverging indices can coexist with equal absolute changes.

## Boundary

For proportional growth, indexing is informative with positive starting rates. A zero endpoint can appear on that index but not on a log axis. A zero baseline makes the index undefined. Logging a positive group rate is not averaging logged binary outcomes: individual zeros belong in the denominator.

Neither pattern alone is a statistical test or establishes how untreated rates would have moved after the policy. Choose the comparison from the question, not from which lines look parallel.
