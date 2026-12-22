# Candidate: show unit support and a balanced-window companion for raw event-time plots

**Target.** `econ-descriptive-analysis/references/parallel-trends-figures.md`, section "Staggered treatment timing", the sentence "Also inspect event-time support and cohort composition"; cross-reference from `econ-descriptive-analysis/references/figure-design.md` (the "Do treatment and comparison groups move similarly before policy?" row and the cell-count/support items).

**Status.** Candidate for review only. Not merged into any active skill; no behavior test or installation has been run.

## Relation to existing guidance

Main already asks to inspect event-time support and cohort composition when timing is staggered, and to compute a support count before collapsing non-unique unit-period data. It does not say what to put in the figure, and it ties the composition warning to staggered adoption. The same artifact arises with a common policy date whenever units enter or leave the panel (rotating survey samples, attrition, late entry). This candidate is that narrow extension.

## Proposed wording

For a raw mean plot by relative (event) time built from an unbalanced panel or staggered entry, report the number of contributing units at each relative period beside the plotted means, and add a companion version restricted to units observed throughout a fixed window. A level change at a relative period where the set of contributing units changes is not evidence of a pre-trend or of a post-policy change until it survives the fixed-window version. Keep the full-support plot as the primary display when the fixed window is short or selective, and state the window and the number of units retained.

## Synthetic check (verified arithmetic)

Unit A is observed at event times −3 to 0 with outcome 10 throughout; unit B at −1 to +2 with outcome 20 throughout.

- Pooled means at −3, …, +2: 10, 10, 15, 15, 20, 20, with contributing units 1, 1, 2, 2, 1, 1. The plot shows a rising "pre-trend" and a further jump after 0, although neither unit's outcome ever changes.
- Fixed window [−1, 0] (both units observed): 15, 15, flat.
- A regression of the outcome on unit fixed effects and event-time indicators (reference −1) fits exactly with all event-time coefficients equal to zero, because the overlap at −1 and 0 links the two units.

## Counterexample and boundary

- A balanced window is itself a selected sample: if leaving the panel depends on the outcome (for example, attrition after a bad shock), the fixed-window path describes survivors and can be biased in the opposite direction. It is a companion diagnostic, not a replacement, and differences between the two plots should be reported rather than resolved by choosing one.
- Unit fixed effects remove composition differences in levels, as in the check above, but not differences in trends across entering and exiting units; a fixed-effects event-study plot does not make the raw support display redundant.
- Not needed for calendar-time plots of a fixed population or for panels already balanced over the displayed window. Survey weights that change composition across periods raise a related but separate issue.

## Provenance

Distilled from a locally generated proposal (claude-code, 2026-12-23) against public `main` f602844e662da05a8c87e78da5cae39c3e6d2e30, rewritten in original wording. The fixed-effects result, the selection counterexample for balanced windows and the trend boundary were added in review. The raw proposal is not published.
