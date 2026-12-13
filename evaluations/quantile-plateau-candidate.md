# Candidate diagnostic: a quantile at a flat part of the CDF

Target for editorial review: `econ-descriptive-analysis/references/bounded-quantile-outcomes.md`, section 5. This proposal does not change the installed skill.

Before interpreting a reported quantile at a mass boundary, specify the quantile convention and inspect whether the CDF stays flat at the target probability over a nontrivial interval. A unique value selected by convention does not guarantee a stable sample quantile. Do not use the usual smooth, positive-density standard error without checking its assumptions.

Synthetic check: let an outcome equal zero or one with equal probability. Its lower population median is zero, but every point between zero and one minimizes expected absolute loss. In any odd-sized independent sample, exchanging zeros and ones pairs every majority-zero sample with an equally probable majority-one sample. Thus the sample median equals one with probability one half, however large the odd sample. This is a boundary example, not a claim that every discrete median is inconsistent: when the probability of zero is strictly above one half, the sample median instead converges to zero.
