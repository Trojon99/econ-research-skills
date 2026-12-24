# Talk Structure

Use when outlining or revising the order and content of an economics deck. Every number must trace to a recorded source; this reference governs how the argument is presented, not what the evidence supports.

## Order by talk type

**Author talk, 15–25 minutes.**

1. Title.
2. Background told as a story: the institution, how it developed, and the population studied, ending at the change the paper uses.
3. One or two descriptive facts that make the outcome concrete (when events happen, how most of them end), placed where the audience first needs them.
4. Research questions; short answers.
5. Policy timing or setting, channels, data, estimation.
6. Main result; the checks that bear on it; robustness.
7. Interpretation; conclusion; thank-you.

**Author talk, 45–60 minutes.** The same spine, with more of the design (identification threats and how each is addressed), the full set of checks and the relation to the closest papers in the main deck rather than in backups.

**Job talk.** Lead with the question and the answer within the first few slides; the audience decides early whether to follow. Keep one clear main result and a small number of checks the audience can hold in mind.

**Advisor or group-meeting update.** Lead with what changed since the last meeting and the one decision needed; put the full results behind it.

**Discussant.** Summarise the paper's claim in the authors' terms first, then separate the authors' result from the discussant's objection, calculation or proposed test (see [exhibits and projection](exhibits-and-projection.md), "Shorten the exhibit, not the claim").

## Background

- Tell it as a sequence the audience can follow: how the institution works, how it came to be, who it left out, what changed. End on the gap the paper studies.
- Reproduce background statistics from the project's own data where the data allow, and say which numbers are computed and which are cited. Prefer a statistic for exactly the population the paper studies.
- Before using a variable for a headline statistic, confirm that its definition matches the construct named on the slide (a coverage flag that excludes one public program is not "any coverage"). Combine the components that define the construct and check the combination against the raw indicators.
- Check every institutional date, eligibility rule and legal citation against a primary source. If a fact cannot be verified, cut it rather than soften it.

## Questions, answers and conclusion

- Write each question in terms of the economic behaviour. The comparison group built for the design is a proxy and belongs on the data or design slide, not in the question.
- Distinguish the question from the closest prior paper in one bridging line (what that paper measures versus what this one follows) instead of repeating its framing.
- Do not open with what the paper cannot do. Put the strength of the evidence into the wording of each answer ("came back less, did not leave more"; "our reading is ...", "the evidence fits ...").
- Map answers one-to-one onto questions; the conclusion repeats the same pairs. After any edit to an answer, re-read both slides together.
- Keep a short-answers slide immediately after the questions; do not make the audience wait for the conclusion to learn the result.

## Estimation slide

- Give the regression in one line and define the key coefficient in words ("how much more group 1 changed than group 0"). Put weighting and clustering in the note; the audience needs them to read the stars.
- Match stars to the underlying test and check the source legend before translating symbols. For a verified 0.05 ≤ p < 0.10, include that category or print the p-value. A 95% interval spanning zero alone cannot tell you whether to add a 10% star. Keep the interval and its stated level rather than guessing from rounded endpoints.
- Define each headline rate: its unit (events, people, person-months), its conditioning and its denominator. The audience will ask what a percentage is a percentage of.

## Main result and its checks

- Show both groups before and after, and say which cell moved. "The gap comes from the comparison group's decline" and "the treated group rose" are different stories with different implications.
- When the outcome is measured over a follow-up window, pre-period cohorts whose window crosses the policy date are partly exposed. Add a row that keeps only cohorts whose whole window ended before the policy, beside the main estimate.
- Ask which reported adjustment best addresses the main identification concern. Would you still show it if the estimates traded places? Put that comparison next to the baseline even when it weakens the result. Flag changes in sample, target population or estimand. Keep post-event channels out of controls for the total effect and explain why.
- For a decomposition or an outcome that does not condition on the event, show the treated group's numbers beside the comparison group's even when only one group is decomposed. Equal baselines are themselves evidence.
- When converting a rate into an intuitive unit (per 100 people per year), say it is approximate and state the conversion.
- Report the number of events behind a rate that moves a lot. A large denominator does not make a rate stable if few events drive it; say so before the audience asks.
- On a robustness slide, separate checks that relabel the same observations from checks that change the sample, and give direction, size and precision separately. A smaller positive estimate is not stability in magnitude.

## Mechanism and interpretation

- Lay out the interpretation as one chain for each group (event → what absorbs it → outcome). For a simple additive difference-in-differences comparison, ask why, without treatment, the two means would have changed by the same amount in the same direction over that interval on the displayed scale. A recession can depress both means by different amounts. If parallel trends are conditional, explain the comparison within comparable strata rather than asserting equality of raw changes.
- When mechanism evidence is shown, give each link its own slide: the title states the check, the box states the finding. End with a table of prediction → finding → fits.
- A sign in the predicted direction is not confirmation. Show the direct test separately from any derived measure. If the mechanism requires a response of at least one percentage point, a 95% interval of [−0.02, 0.06] points challenges that magnitude while [−1.92, 5.92] leaves it open. Justify the benchmark independently. A non-significant p-value alone tells you neither how precise the estimate is nor whether the effect is negligible.
- When groups are defined by a status measured at a date, an outcome measured at that same date is mechanically extreme for the selected groups. Do not use that period as "before"; keep a backup that shows the artefact.
- Label the original units when the outcome is `log(1 + Y)` or `asinh(Y)`. With zeros, switching units can even reverse a transformed mean contrast. Report it with uncertainty on its own scale, not as a percentage. For claims about participation or average levels, use the corresponding reported estimates; restricting to positive outcomes can select different people across groups.
- A null difference across a subgroup split is "no evidence of concentration", not proof of a uniform effect.
- If the author chooses to present the interpretation without its supporting checks, phrase it as the authors' reading ("our reading is ...") rather than as a finding.

## Limitations, cuts and backups

- Keep each material limitation on a slide, in a backup, or in a prepared answer. When the author removes one, name once the claims that lose their support on the slides and how the question would be answered if raised; then follow the author's choice.
- When checks are cut for a shorter slot, remove redundant agreeing checks before one that materially narrows, weakens or reverses the headline. Keep that result on the main slides or as one line beside the main result, and apply the traded-places test above to the cut itself. Judge the gap from the difference and its standard error, not from overlapping intervals: estimates of 10 (SE 3) and 2 (SE 4) differ by 8 with SE 5.0 if independent but 2.6 at correlation 0.75, which is common when they share a sample. An imprecise check consistent with both (2, SE 12) can go to the backups labeled inconclusive. A specification that changes the estimand or population is reported as a different result, not as fragility.
- Keep cut slides in a separate file beside the deck so they can be restored.
- Choose backups by the questions most likely to be asked (pre-trends, where the unobserved cases went, measurement timing, the closest rival explanation). Number them separately so the page count shows the talk length.
- If per-slide source lines are removed, collect the sources on one slide. If that slide is also removed, remind the author that cited facts now have no attribution in the deck.
- After removing a section, search the remaining slides for text that refers to it ("Check 1", "see below") and rewrite those sentences.
