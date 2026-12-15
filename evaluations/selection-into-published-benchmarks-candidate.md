# Could the benchmark selection rule produce the apparent gap?

Candidate for `econ-research-design/references/contribution-audit.md`, “Test the Claim”, after the precision check.

When a proposed contribution rests on a gap from published estimates, ask which results could enter the benchmark. Even with aligned estimands and independent samples, the usual precision calculation does not undo selection on the estimate. Where possible, reconstruct the comparison using all eligible results from a registry with complete reporting, holding the outcome, horizon and weighting rule fixed. If the gap disappears, reconsider the claim that the gap reveals a new economic mechanism. Assess any independent evidence for that mechanism separately.

**Synthetic check.** Suppose independent studies estimate a common effect of 0.04 with normal errors and known standard error 0.12. A review retains the first 16 estimates at or above 0.24. Their mean must be at least 0.24. An independent, unfiltered study reports 0.04 with standard error 0.04. Ignoring selection gives a benchmark standard error of 0.12 / 4 = 0.03 and a gap standard error of 0.05. The gap is at least four nominal standard errors even though the true effects coincide. The selected mean is not centered on the common effect, so the usual zero-centered test is miscalibrated.

**Boundary.** If the review instead includes the first 16 eligible studies regardless of results, the lower bound vanishes and the ordinary independent-sample calculation applies under the stated model. A large observed gap or low power alone does not establish selective reporting. If missing results cannot be recovered, label any assumed filter as a sensitivity scenario, not an estimated correction.
