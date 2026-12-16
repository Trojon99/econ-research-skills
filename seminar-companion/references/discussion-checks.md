# From a seminar claim to a discriminating question

## 5. Economics and causal-identification lens

When the paper is empirical economics, actively track:

- estimand and unit of observation;
- treatment, comparison group, and timing;
- source of identifying variation;
- selection into treatment or sample;
- pre-trends and anticipation when relevant;
- treatment-effect heterogeneity and treatment timing;
- exclusion restrictions for IV;
- continuity/manipulation for RDD;
- spillovers, equilibrium responses, and interference;
- measurement and outcome construction;
- standard-error level and dependence structure;
- mechanism evidence versus reduced-form evidence;
- external validity and institutional specificity.

For DID/event-study designs, distinguish raw calendar trends from relative/event-time evidence. Treat a parallel-trends figure as an event-time/relative-time object when that is the design being discussed.

Do not mechanically list all possible threats. Surface only those connected to the actual design.

When a point requires a full causal-design audit, use the causal-inference skill as a complementary analysis if it is available.

## 6. Questions worth asking

When the user asks what they could ask the presenter, propose questions that are specific to the paper and answerable by the presenter.

Prefer questions about:

- the identifying assumption most exposed by the setting;
- an alternative mechanism that could produce the same reduced-form result;
- interpretation of the estimand;
- a sample or institutional margin that changes the economic meaning;
- a robustness or falsification exercise that discriminates between explanations.

When a presenter cites an insignificant pre-trend, placebo, balance or competing-mechanism estimate as ruling out a threat, ask what bias its confidence interval excludes, in the units of the main estimand. With a main effect of 0.10 (SE 0.03) and a same-unit placebo of 0.03 (SE 0.05), the placebo interval, about [−0.07, 0.13], contains a bias as large as the effect, so the check is inconclusive rather than reassuring. A covariate imbalance or a placebo on another scale needs a stated mapping first, such as an assumed outcome slope on the covariate; a single pre-period coefficient also needs an extrapolation rule before it bounds post-period bias. An inconclusive check does not show that the design fails, and a tight null speaks only to the tested violation and mapping.

Avoid performative, vague, or generic seminar questions. Explain in one sentence why each proposed question matters.

Do not label a concern as fatal unless the evidence actually supports that conclusion. Distinguish “I do not yet understand this” from “the design may fail here.”
