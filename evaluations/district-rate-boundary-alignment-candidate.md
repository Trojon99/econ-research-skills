# Can a boundary revision create a gap in take-up?

Target: `econ-descriptive-analysis/references/data-pipeline-validation.md`, “Account for records before coloring a map”, after the point assignment check.

## Synthetic check

Two districts retain their codes after a boundary revision. The old register counts 120 and 80 eligible residents. The revised line puts 30 of the first district's eligible residents in the second. Nothing else changes. A separate file counts 9 and 11 distinct recipients by residence under the revised boundaries. Both files reconcile to their regional totals. Can the map show a take-up gap?

Joining on code alone gives 9/120 = 7.5% and 11/80 = 13.75%. Rebuilding the eligible counts on the revised geography gives 9/90 and 11/110, both 10%. The pooled share is 20/200 either way. Even a unique join with no lost records can create the entire gap.

## Decision and boundary

For resident take-up, verify that each count refers to the same footprint and residence rule as its eligible population. Reassign records or sum compatible small-area counts before dividing. If only land overlap is known, it does not establish where eligible residents live. Label any modeled allocation and its assumptions, or report the combined region if its outer boundary is stable and the populations otherwise match.

A release date change alone does not require reallocation: if the footprint and assignments are unchanged, a verified code lookup suffices. Conversely, counting recipients by service location measures something different even on identical polygons.
