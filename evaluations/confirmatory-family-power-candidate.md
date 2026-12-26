# Does the planned rejection rule change the feasibility verdict?

Target: `econ-research-design/references/design-conversation.md`, “Evaluate the Question”, before comparing the minimum detectable effect with the smallest meaningful effect. Candidate only.

The current check accounts for the sample and clustering. The same standard error can support different decisions depending on which claims the study must establish. For a confirmatory family, specify what counts as success (a named endpoint, any endpoint, or all required endpoints). Calculate power or the detectable effect for that event under the planned testing procedure.

## Paired synthetic check

A program must be able to detect a 2.95 percentage point effect on a named outcome with 80% power. Its anticipated standard error is one percentage point. Five outcomes are recorded. Assume a two-sided normal test with known variance.

- If all five belong to an equal-weight Bonferroni family at 5%, the named test uses 1%. Its critical value is 2.576 and power is 64.6%. The design needs more precision for this claim.
- Change only the analysis plan: the named outcome was the sole confirmatory test at 5%, with the others exploratory. The critical value is 1.960 and power is 83.9%. The design clears this precision check. Counting every recorded outcome would incorrectly reject it.

Arithmetic checked using the standard normal CDF: for critical value c, power is `Phi(2.95 - c) + Phi(-2.95 - c)`. These are prospective alternatives, not permission to redefine a family after seeing results.

## Limits

This calculation gives marginal power for a fixed cutoff, not the probability of at least one discovery. For joint success or a stepwise rule, evaluate the actual procedure under plausible joint effects and dependence rather than treating the first cutoff as universal. Retain the existing exceptions for variance pilots and work that does not rely on rejecting zero. No assistant behavior test was run.
