# Does a shared downturn justify the slide's counterfactual?

Target: `econ-slides/references/talk-structure.md`, “Mechanism and interpretation”, first bullet. Keep the group-by-group story. Replace “heading the same way” with a question the speaker can answer: **Why would the treated group's mean have fallen by as much as the comparison group's mean without the policy?** This makes the untreated-outcome assumption in `causal-inference/references/method-map.md` explicit on the slide.

## Paired reasoning check

Suppose employment falls from 80% to 74% in the treated group and from 70% to 68% in the comparison group. A speaker says a common recession explains both declines and attributes the remaining four percentage points to the policy. What premise is missing?

- If employment would have fallen to 74% without the policy, the policy effect is zero. Both groups would have declined, yet the observed difference in changes is −4 percentage points.
- Change only the treated group's untreated endpoint to 78%. Now each untreated mean falls by two points and the same observed contrast recovers an effect of −4 points.

The endpoints are hypothetical, not two observable checks. A good answer distinguishes the two stories despite identical data and asks what supports equal exposure or offsetting responses to the recession. If only the direction is defensible, report the differential decline as a comparison.

## Boundary

For a simple two-group, two-period additive DiD with no anticipation and an unaffected comparison group, compare expected **signed** untreated changes over the same interval on the chosen outcome scale. Equal starting levels are unnecessary. For conditional parallel trends, apply the restriction within the relevant covariate strata on common support rather than demanding equality of raw trends. A similar pre-period plot does not establish the missing endpoint.
