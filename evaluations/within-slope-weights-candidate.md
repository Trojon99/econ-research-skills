# Who gets more weight in a within-person slope?

Target: `causal-inference/references/common-factor-panel-audit.md`, “把组内斜率和组间构成分开报告”. Distinguishing within from between does not tell us how much each person contributes to the within coefficient.

**Synthetic question.** Two people have centered regressor paths (-1, 1) and (-2, 2). Their outcome paths are (0, 0) and (-2, 2). Does an unweighted regression with person intercepts and just this regressor give the equal-person mean slope? What if the second person contributes the same pair twice?

**Check.** Let S_i be the sum of squared deviations of X from person i's sample mean. For S_i > 0, the within cross-product of X and Y equals S_i times the person's fitted slope. Summing cross-products and dividing by total S_i gives the pooled slope. Here the slopes are 0 and 1, but the sums of squares are 2 and 8: the coefficient is 4/5, not 1/2. Repeating the second pair leaves both within variances (divisor T_i) unchanged but raises the coefficient to 16/18. Report normalized S_i shares and flag people with S_i = 0: they contribute no slope information, so averaging estimable slopes need not represent everyone.

**Boundary question.** Add date intercepts to the original two-period example. Does the same weighting argument survive? No: the ratio of differences in changes is (4 - 0)/(4 - 2) = 2, outside the two individual slopes. Reconstruct the comparison after partialling out the actual controls. Use the simple identity for a within/between specification only if its within normal equation matches the one above. This is sample algebra, not identification of causal responses.
