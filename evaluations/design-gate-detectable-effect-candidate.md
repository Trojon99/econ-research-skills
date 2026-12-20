# Candidate: compare the detectable effect with the decision-relevant effect before "Worth pursuing"

**Target.** `econ-research-design/references/design-conversation.md`, section "Evaluate the Question", the three decision labels; cross-check `question-diagnostic.md`, "Apply the Question Gate", item 3 (evidence leverage).

**Status.** Candidate for review only. Not merged into any active skill; no behavior test or installation has been run.

## Relation to existing guidance

Main already asks whether feasible evidence could move beliefs (question gate, item 3), plans the precision of a difference from an earlier estimate (`contribution-audit.md`), judges MDEs only against a specified comparison and an economically meaningful target (`econ-descriptive-analysis/references/follow-up-requests.md`), and covers pre-trend power and selection on t-statistics in published benchmarks. None of these turns the evidence-leverage item into a numerical check at the moment a new design is labeled, and none applies the significance filter to the user's own planned estimate. This candidate is that narrow extension.

## Proposed wording

Before calling an empirical estimation or testing design "Worth pursuing", write down the effect sizes that would change the decision at stake: the smallest economically meaningful effect and, where the literature or policy debate concerns larger claimed effects, those values too. Compare them with the design's minimum detectable effect from an anticipated standard error that reflects the planned comparison, clustering and sample. If the MDE exceeds the smallest meaningful effect, the design cannot distinguish that effect from zero; label the question "Promising if repaired" and name the repair (larger or pooled sample, better-measured outcome, a sharper comparison, a longer horizon), or park it if no repair is feasible. Report what the design can still do: rule out large effects. A significant estimate from such a design overstates a true effect of the meaningful size on average and occasionally has the wrong sign (Gelman and Carlin 2014, [doi:10.1177/1745691614551642](https://doi.org/10.1177/1745691614551642)).

## Synthetic check (verified arithmetic)

Meaningful effect 2 pp; anticipated SE 3 pp; two-sided 5% normal test.

- MDE at 80% power: (1.960 + 0.842) × 3 ≈ 8.4 pp.
- Power against a true 2 pp effect: about 10%.
- A significant estimate must exceed 1.96 × 3 ≈ 5.9 pp in absolute value, at least 2.9 times the true effect; the expected absolute significant estimate is about 7.3 pp (exaggeration ratio about 3.6). About 4% of significant estimates have the wrong sign.
- A null estimate near 0 has a 95% CI of about ±5.9 pp: uninformative about 2 pp.

## Counterexample and boundary

If prior work claims a 10 pp effect, the same design is informative: an estimate near zero would reject 10 pp. The underpowered label applies to the smallest decision-relevant effect, not to every question the design could answer. Hence the label is "Promising if repaired" rather than automatic parking, and the rule asks for all decision-relevant effect sizes.

Other limits:

- The anticipated SE before a pilot is itself uncertain; a cheap pilot whose purpose is to estimate variance, take-up or clustering remains a legitimate next step.
- It does not apply to purely theoretical work or descriptive measurement projects whose value does not rest on a test against zero. DCE sample-size logic is handled in `preference-elicitation.md`.
- The normal-approximation calculation assumes a correctly specified SE and an unbiased estimator; it does not address identification bias, specification search or multiple outcomes.
- An MDE is not a substitute for reporting the realized confidence interval once results exist.

## Provenance

Distilled from a locally generated proposal (claude-code, 2026-12-21), rewritten in original wording with corrected arithmetic (the proposal's "about threefold" is the minimum exaggeration, not its expectation) and an added large-effect counterexample. The raw proposal is not published. The citation was checked against the publisher record (Perspectives on Psychological Science 9(6): 641–651); its full text was not reviewed for this candidate.
