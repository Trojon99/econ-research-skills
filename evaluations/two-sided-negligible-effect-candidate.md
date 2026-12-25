# Does the evidence exclude meaningful changes in both directions?

Target: `econ-paper-writer/references/editorial-linter.md`, §6 “Audit empirical prose”, after the comparison of group responses. The interval check in `humanizing-prose.md` asks whether a particular decline remains plausible. Ruling out that decline can still leave room for a substantial increase.

**Proposed edit.** For a claim of practical equivalence to zero, look for independently justified lower and upper limits on the reported scale and inference supporting both bounds. Check the supplied equivalence test or compare both endpoints of the appropriate confidence interval with those limits. If only one side is supported, name the magnitude excluded in that direction. If the limits are missing, report the estimate and uncertainty rather than choosing cutoffs from the results.

**Synthetic editing check.** Suppose changes of one percentage point in either direction matter for a decision. The stated rule requires the entire 95% confidence interval to lie strictly between −1 and +1 percentage points. Hold the estimate at +0.4 points and vary only precision:

- [−0.1, +0.9] meets the rule. [−0.3, +1.1] excludes a one-point decline but leaves a one-point gain plausible. Both intervals include zero.
- [+0.1, +0.7] meets the same rule even though the interval excludes zero. A detectable increase can be too small to affect this decision.

**Boundary.** Reporting a failure to reject zero requires no equivalence margin. The interval level here is part of the example, not a default for formal equivalence tests. Preserve the study's stated procedure and distinguish an exploratory benchmark from a prespecified one.
