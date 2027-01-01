# Economics Editorial Linter

Use this reference for substantial English drafting, rewriting, or manuscript audits. It turns broad economics-writing principles into an operational editing sequence. Treat it as a diagnostic framework, not a phrase blacklist or a substitute for research judgment.

## 1. Protect the paper before editing

Before changing structure or wording, identify the content that cannot disappear:

- the research question and the paper's main intellectual claim;
- any secondary contribution that materially changes how the paper should be understood;
- the empirical design, measurement contribution, model mechanism, or counterfactual object that supports the claim;
- key signs, magnitudes, units, benchmarks, uncertainty, and scope conditions;
- defined terminology, notation, citations, labels, and cross-references.

For a rewrite, compare the output with the source after editing. Restore protected content that was accidentally compressed away. Concision should remove redundancy before it removes an analytical object.

## 2. Edit function before diction

Determine what each sentence or paragraph is doing before polishing its wording. Useful functions include:

- **Question:** define the economic relationship, puzzle, or policy object.
- **Environment or institution:** establish the actors, rules, timing, market, policy, or friction needed for the argument.
- **Data and measurement:** map observed variables, samples, or constructed measures to economic concepts.
- **Variation and identification:** state the comparison, source of variation, estimand, and maintained assumption at the warranted level.
- **Model setup:** introduce agents, choices, states, timing, information, payoffs, constraints, or equilibrium objects.
- **Assumption:** state a maintained restriction and explain the economic role it plays when that role matters for interpretation.
- **Result:** report an estimate, descriptive fact, model implication, fit result, or counterfactual outcome.
- **Mechanism or intuition:** connect incentives or constraints to behavior and outcomes, or connect observed evidence to a proposed channel.
- **Literature relation or contribution:** state the precise margin on which the paper complements, contrasts with, or extends verified prior work.
- **Scope or limitation:** bound the claim by population, setting, time, design, model assumptions, or evidentiary strength.
- **Reader guidance:** explain why the next section, exercise, table, figure, or counterfactual is needed.

A sentence may perform two tightly related functions, but it should not survive merely because it sounds polished. If the main function is hidden by setup or rhetoric, reorder before line-editing.

## 3. Put information in reader order

When the supplied evidence permits it, place the information a reader needs to interpret the paper before supporting detail.

- In an abstract, do not make the reader wait for the question, design or model, and main finding.
- In an introduction, reveal the economic object, approach, and central result early enough that a skimming economist can recover the paper's claim.
- In a results section, state the estimand or plotted pattern before secondary specification detail.
- In a theory section, explain the economic environment before dense notation.
- In an empirical-strategy section, explain the comparison and source of variation before treating the estimator or equation as self-explanatory.

Do not front-load a stronger claim than the supplied material supports. Reader-first ordering is an ordering rule, not permission to overclaim.

## 4. Audit abstracts

A compact abstract will usually make the following objects recoverable, though the exact order and sentence count should adapt to the paper:

1. the question, object, or puzzle;
2. the setting, data, design, measurement contribution, or model used to answer it;
3. the main result with direction and an interpretable magnitude when supplied;
4. a central mechanism, counterfactual, or second contribution when it is genuinely part of the paper's claim;
5. the warranted interpretation or contribution.

Flag an abstract that spends substantial space on broad motivation while hiding the main result, names a method without the economic comparison behind it, or drops a central mechanism merely to meet an arbitrary word target.

## 5. Audit introductions

Check whether the introduction performs the following functions without forcing a fixed paragraph count:

- establish the economic object, puzzle, institutional change, or friction before a long literature inventory;
- state the research question and how the paper answers it;
- make the main quantitative result or theoretical insight visible early;
- explain the central mechanism, measurement problem, or model need when it is part of the contribution;
- position verified literature by substantive margins rather than by a sequence of paper summaries;
- preserve the hierarchy between the main contribution and strategically important secondary contributions;
- use a roadmap only when it tells the reader something paper-specific about the argument.

If an introduction uses a case to explain why a measure matters, carry that same case through the competing definitions. For example, if supplied records show a worker moving between employers without a gap, show how an employer-exit measure and an employment-interruption measure classify that same spell. Changing cases between definitions hides whether the rule or the underlying history produced the difference. The case illustrates the distinction; the table, not the case, must establish how often it matters. Do not invent a record or require a running example. Adapted from [running example design, §§3–4](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/intro-drafter/references/running-example.md).

For a methods or measurement contribution, trace the argument backwards as well as forwards. Pick a claimed advance, locate the exhibit or proposition that supports it, and identify which stated obstacle it overcomes. Then pick a prominent design step and ask which claim would have to change if that step were removed. If none, it may be necessary implementation detail, not a contribution. Several steps can jointly support one claim; do not invent a separate novelty claim for each. Adapted from the [technical-paper consistency checks](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/tech-paper-template/SKILL.md#step-3-run-four-self-consistency-checks).

Do not force every introduction to begin with the same template. A fact, puzzle, institution, or sharply stated question can all work if they expose the paper's economic object quickly.

## 6. Audit empirical prose

For empirical sections, check the logic in this order:

1. **Comparison:** who or what is being compared, over what timing or margin?
2. **Variation:** what generates the identifying or descriptive variation?
3. **Measurement:** how do the observed variables map to the economic objects?
4. **Estimand:** what parameter or relationship does the specification recover under the stated assumptions?
5. **Estimate:** what is the sign, magnitude, unit, reference group or baseline, and uncertainty?
6. **Interpretation:** what does the estimate mean economically at the strength warranted by the design?

Treat robustness checks as responses to named threats, not as an unexplained inventory. Treat mechanism evidence as evidence for a channel only to the degree that the auxiliary outcome, timing pattern, subgroup result, or additional design bears on that channel. Plain heterogeneity is not automatically mechanism identification.

When a paragraph attributes a coefficient change to added controls, compare the estimation samples first. If observations also change, report both changes; the two columns alone do not isolate the role of the controls. Equal counts do not establish identical observations. On the same sample, a stable coefficient shows little movement under those adjustments. Even a large gain in fit can come from predictors unrelated to treatment. To claim a bound on omitted bias, give the assumptions connecting observed and omitted factors and show the implied bound.

For a claim that two groups respond differently, locate inference for the *difference* on the scale claimed. One estimate passing a significance threshold and another missing it does not test that difference; neither does visual overlap of their separate intervals. Without a reported contrast, describe the point estimates without claiming a statistically established gap.

Before calling an effect negligible, check both decision thresholds on the reported scale. Use the study’s equivalence test or its specified interval rule. An interval that rules out a material loss can still allow a material gain. Report only the direction and magnitude excluded if the evidence is one-sided. Without justified margins, give the estimate and uncertainty; failure to reject zero alone says nothing about practical equivalence.

When prose singles out a significant estimate from a family of related outcomes, subgroups or specifications, check that the text states the family size and points to adjusted inference that covers that specific hypothesis, such as q-values or family-wise adjusted p-values. A pre-specified summary index tests a different hypothesis, so a significant index does not adjust the tests of its components: with independent component z-statistics of 2 and 1, the equal-weight index has p ≈ 0.034 while the first component's Bonferroni-adjusted p over the two outcomes is ≈ 0.091. When several indices are tested, multiplicity across the indices remains. Without adjustment, report it as one estimate from a family of stated size ("one of 20 outcomes examined"): with 20 independent null tests at 5%, at least one has p < 0.05 with probability about 0.64. Flag the missing adjustment and any mismatch with the analysis log to the author; do not compute a correction or choose the family yourself. A single pre-specified primary test, including a test of an index, does not need the count; pre-specifying one outcome does not settle selection across subgroups, horizons or specifications.

Use verbs that match the inferential object. For example, descriptive analysis can document a pattern; causal designs can estimate or identify an effect when their assumptions warrant it; models can imply or generate outcomes. Do not use a stronger verb to make a weak claim sound important.

## 7. Audit theory and structural prose

For model-based sections:

- introduce the agents, choices, timing, information, and central friction in prose before relying on notation;
- distinguish assumptions that are economically central from those that are mainly simplifying when the supplied material supports that distinction;
- after a proposition or comparative static, state the economic force behind the result rather than leaving the reader with only the sign of a derivative;
- translate parameter changes into incentives, constraints, behavior, and outcomes when that mapping is part of the model;
- keep primitives, estimated parameters, calibrated objects, endogenous outcomes, targeted moments, untargeted fit, and counterfactual objects conceptually distinct;
- state which conclusions are model implications rather than direct empirical estimates.

Do not invent an intuition, assumption role, or identification argument that the author has not supplied. If the omission is material, use the main skill's pause protocol.

When a sequence problem is rewritten as a Bellman equation, trace each dated input into the recursive form. For example, if the wage varies by date, what lets the reader recover the relevant wage from the stated time or state? A suppressed subscript may be shorthand; check the author's definition before assuming a constant wage or adding a state variable.

When editing a sum, check which indices label the answer. For a square flow table with the same regions on both axes, `sum_j x_ij` reports shipments by origin. An unused `k` can replace `j` throughout over the same range. Using `i` instead gives `sum_i x_ii`, one total for shipments within regions. Expand two rows to check the difference. If the intended quantity is unclear, ask the author rather than changing the formula.

## 8. Run the language linter

Flag and repair these patterns when they reduce precision:

- **Vague research action:** broad announcements of an intention to study a topic instead of stating the actual question or operation.
- **Empty contribution language:** claims of importance, novelty, or gap-filling without naming the margin added.
- **Method label without design content:** naming OLS, DiD, IV, RDD, an event study, or a structural model without explaining the relevant variation, comparison, or mapping.
- **Significance without scale:** describing an estimate as significant, large, or meaningful without the supplied magnitude, unit, baseline, or uncertainty needed to interpret it.
- **Causal or mechanism overstatement:** verbs such as prove, establish, drive, or explain when the design or exercise supports only association, suggestive evidence, or a model implication.
- **Empty passive or meta framing:** sentences whose subject is a writing act rather than the economic object, unless the writing act itself matters.
- **Translation-shaped openings:** broad contextual phrases that can be replaced by the actual institution, policy, friction, actor, or empirical object.
- **Generic roadmap language:** a section-number travelogue that gives no paper-specific information.
- **Jargon without analytical payoff:** technical or inflated terms that do not identify a method, model object, literature concept, or substantive distinction.
- **Unbounded extrapolation:** conclusions stated more broadly than the population, period, setting, design, or model assumptions permit.
- **Author-memo leakage:** draft-management comments, instructions to the author, or explanations of editing choices appearing in manuscript-facing prose.
- **Synonym cycling:** replacing a defined economic object with stylistic synonyms that blur whether the object has changed.

Do not mechanically delete every passive construction, hedge, technical term, or familiar transition. Keep them when they serve the argument.

## 9. Run the preservation check

After a substantial rewrite, ask:

- Is the paper still the same type of paper: descriptive, causal reduced-form, theory, structural, quantitative, or hybrid?
- Is the main contribution still visible at the same substantive strength?
- Did a secondary contribution, mechanism, data feature, design feature, key magnitude, or scope condition disappear?
- Did the revision accidentally strengthen a descriptive statement into a causal one or turn a model implication into an empirical fact?
- Read newly specific wording backwards: where does the source say who chose, who was required to act, or which diagnostic was run? Changing voluntary participation to compulsory assignment changes the comparison, even if the outcome and citation are unchanged. Restore the supported description rather than supplying a plausible design.
- Are the comparison group, unit, sample, time period, and terminology still consistent?
- Are citations, equations, labels, and LaTeX commands intact? When a citation is disputed, separate an unavailable library or failed lookup from a successful search that found no match in the authorized materials. Neither proves the paper does not exist. If the record resolves, return to the sentence: a correct key and year do not verify the attributed result. Narrow the attribution to the passage actually available or flag the missing source to the author; do not silently delete or substitute a paper on a retrieval error. See [citation verification, §§4–6](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/paper-writer/references/verification-ladder.md).

If an important answer changed unintentionally, revise again before delivery.

## 10. Reject mechanical style rules

Do not impose the following without an explicit user, journal, or project requirement:

- fixed abstract word counts or introduction page counts;
- active voice in every sentence;
- artificial sentence-length variation intended to defeat AI detectors;
- blacklists of ordinary academic words;
- mandatory numbers of citations or contribution bullets;
- generic top-journal scoring rubrics;
- journal stereotypes presented as submission requirements;
- a rule that the literature review must always appear in one particular section;
- invented descriptive statistics, benchmarks, robustness checks, or citations added only to make prose look complete.

Prefer function, evidence, and reader comprehension over cosmetic regularity.

## Design provenance

This reference was independently written after reviewing the public `juliaError/econ-TopJournal-writing-Skill` repository as one source of workflow ideas, especially its sentence-function, section-audit, and revision-linter organization. The source repository states that its original content is licensed CC BY-NC 4.0, with some third-party material under separate terms. This file does not reproduce its examples or long-form rules; it restates general editorial methods in a form designed for this skill's stricter source-grounding and research-design boundaries.

The sample, recursive-notation and rewrite checks above are editorial readings of three illustrative passages in the Barrios Skills collection: the [specification table](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/academic-paper-writer/SKILL.md#L139-L152), [firm problem](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/latex-econ-model/SKILL.md#L152-L168), and [before/after prose](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/econ-humanizer/SKILL.md#L239-L255). The subgroup check draws on the collection's K-Dense [subgroup testing](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/scientific-critical-thinking/references/statistical_pitfalls.md#L70-L82) and [interval-overlap](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/scientific-critical-thinking/references/statistical_pitfalls.md#L325-L330) examples, not a visual rule for comparing estimates.
