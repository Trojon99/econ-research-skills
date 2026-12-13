# When does reweighting a trial recover another population's ATE?

Target for editorial review: `causal-inference/references/causal-graphs-adjustment.md`, section 3, after the standardization formula.

Ask whose outcomes enter the conditional means and whose covariates supply the weights. If they come from different populations, align treatment versions, outcome scale and horizon. Check that the source identifies both arm means in every baseline stratum represented in the target. Then ask why the treatment contrast should carry over within strata. Randomization in the source does not answer that question.

Synthetic check: a randomized trial has two equally common strata with mean effects of 1 and 5 units. The target shares are one quarter and three quarters. Standardizing gives 0.25 × 1 + 0.75 × 5 = 4 units. If the target effects are instead 3 and 7, its ATE is 6. The trial data and target shares are identical in both scenarios. Without a credible link, report 4 as the source contrast averaged over the target mix.

Boundary: equal conditional effects suffice for this additive ATE even if both arm means shift by the same amount within each stratum. That argument does not identify either target arm mean separately. Equality is not necessary either: target effects of 4 and 4 also average to 4 because the discrepancies cancel under these particular weights.
