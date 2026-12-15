# Whose next choice is being forecast?

Target: `econ-structural-research/references/discrete-choice-identification.md`, section `持久taste的序列likelihood`, after the sequence likelihood discussion.

The sequence likelihood gives the probability of a history. To forecast another choice by the same person, divide the probability of the extended history by that of the observed history, provided the latter is positive. Equivalently, weight each persistent type by its prior mass times the likelihood of the history available at the forecast date, normalize, and average the next-choice probabilities using those weights. Use the menus and covariates actually faced at each date.

**Synthetic check.** Two equally common types renew with probabilities 3/4 and 1/4. Choices are independent given a fixed type, with unchanged terms. A randomly drawn customer renews with probability 1/2. The probability of two renewals is ((3/4)^2 + (1/4)^2)/2 = 5/16. For a customer who renewed once, the next forecast is (5/16)/(1/2) = 5/8. For one who declined, it is 3/8. Averaging over the two histories recovers 1/2.

**Boundary.** If type is instead drawn independently each period and nothing else carries over, both forecasts are 1/2. Even in the fixed-type example, the forecast gap arises without any causal effect of past renewal on current preferences.
