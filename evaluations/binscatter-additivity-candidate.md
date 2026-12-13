# Candidate diagnostic: a flat adjusted curve can hide opposite slopes

Target for editorial review: `econ-descriptive-analysis/references/nonlinear-binned-functions.md`, curve interpretation. This is a proposed check, not an installed rule.

When a single adjusted curve is used to describe both groups, ask whether the specification allows the shape to differ by group or only shifts the intercept. If common shape is consequential, compare group-specific curves or interact the group indicator with the bin basis over common support.

Synthetic check: suppose the two groups are equally represented at every value of X. Conditional means are X squared in one group and minus X squared in the other. At each X the pooled mean is zero, yet the group gap is twice X squared. An additive group intercept cannot capture that changing gap. Equal overall group counts alone do not imply equal representation at each X.

A flat population average can still be the intended target. The check guards against extending it to each group; thin cells can make the comparison uninformative, and it does not establish causality.
