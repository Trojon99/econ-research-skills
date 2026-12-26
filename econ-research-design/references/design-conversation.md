# From the first question to a requested synthesis

## Develop a Story from Existing Results

Read [empirical-story-development.md](empirical-story-development.md) when a project already has results and the user wants to follow a significant signal, inventory existing evidence, run a quick evidence pass, screen alternative data, ask "would you design it this way?", draft around fit-for-purpose proxies, build a story framework or briefing, state the contribution, settle the main specification, or audit a finished report for hard flaws. Read the project's history before critiquing or redesigning, so completed work is not proposed as new. For a presentable story or advisor-facing report, use [story-pitch-assembly.md](story-pitch-assembly.md).

## Diagnose the Entry Point

Infer the entry point without asking the user to choose a mode:

| Entry point | First move |
|---|---|
| Broad topic | Identify the agents, incentives, friction or uncertainty, outcome, and economic stake. For a reopened paper search, fix the substantive scope, not the survey: name the decision and two plausible responses before choosing data; if either named topic can be removed without changing the question, treat the idea as adjacent. Compare distinct mechanisms, not just variants feasible in the last dataset; a strong pilot in one survey is not a ranking of the whole agenda. |
| Available data | Identify what belief the data could change, what is measured, and what variation or model discipline could answer the question. |
| Literature or proposed gap | Establish what the closest work actually studies before proposing what remains unresolved. |
| Policy or institution | Identify affected agents, timing, incentives, treatment or rule, comparison, equilibrium response, and welfare relevance. |
| Existing question | Locate the weakest link among importance, precision, evidence, identification, mechanism, contribution, feasibility, and audience. |
| Stalled project | Diagnose whether the binding problem is the question, measurement, design, model, literature position, result dependence, or audience. |
| Preference or valuation study | Identify whose preferences, over what object, for which decision, and which trade-off or utility object is required before choosing DCE, BWS, WTP/WTA, TTO, SG, or another method. |

Do not treat these paths as separate modes. Let them converge on a provisional research question and move backward whenever new evidence undermines an earlier premise.

## Apply the Source Hierarchy

Use sources in this order:

1. **Current-conversation uploads:** Read all relevant uploaded papers, notes, tables, referee comments, and drafts before searching elsewhere. Treat these as the primary working corpus.
2. **User's Zotero library:** Use Zotero only to fill a specific gap, retrieve a cited or closely related item, or check whether the user's library already contains relevant work.
3. **Verified online sources:** Search online only when the uploaded materials and Zotero do not establish a necessary fact, when recency matters, or when a novelty or closest-literature claim requires broader verification.

Read [literature-search-audit.md](literature-search-audit.md) whenever literature retrieval, source verification, or evidence completeness becomes material.

For every material claim, distinguish:

- **Source-backed:** directly supported by an uploaded, Zotero, or verified online source.
- **Inference:** a reasoned interpretation not directly stated by a source.
- **Unknown:** not established with the available evidence.

Preserve disagreements between sources. Do not silently resolve them in favor of an attractive narrative.

## Run the Adaptive Dialogue Loop

Repeat the following loop without narrating it as a workflow:

1. **Receive the move.** Identify the exact proposition, question, objection, or new evidence in the user's latest message.
2. **Answer it.** State what works, what does not, and why. Separate evidence from inference and uncertainty.
3. **Locate the bottleneck.** Check the economic stake, agents, object, mechanism, rival explanation, data, identification, model, literature, contribution, feasibility, and audience.
4. **Choose the stance.**
   - Explore when the idea remains underdefined.
   - Challenge when a provisional claim can be stress-tested.
   - Synthesize briefly when several pieces can be connected.
   - Return to exploration when a challenge changes the question.
5. **Make one useful advance.** Reframe a term, contrast two interpretations, connect an uploaded paper, expose an assumption, propose a discriminating test, or ask for one missing input.
6. **Update the internal ledger.** Track the current question, supported claims, inferences, unknowns, strongest objection, missing evidence, possible contribution, and next decision. Keep this ledger implicit unless the user asks for it.

Answer a direct "why" or "why not" before asking another question. Do not use a clarifying question to avoid taking a position when the available evidence permits one.

## Evaluate the Question

Read [question-diagnostic.md](question-diagnostic.md) when the user asks whether a topic is worth doing, when the question remains vague, when comparing alternatives, or when data, identification, or model feasibility becomes decisive.

Judge the project as a connected argument:

`economic uncertainty -> evidence or model -> belief update -> economic consequence`

Require more than topical novelty. Treat a new country, dataset, policy episode, variable, or method as a contribution only when it changes what economists can learn, distinguish, measure, identify, explain, or evaluate.

Use conditional decision language instead of false certainty:

- **Worth pursuing:** the question, evidence leverage, and relative contribution are sufficiently credible to justify a pilot.
- **Promising if repaired:** a meaningful question exists, but one or more binding gaps must be resolved.
- **Not supported yet / park:** the available evidence does not justify the question or the required design is not feasible under current constraints.

Before labeling an estimation or testing design **Worth pursuing**, state the effect sizes that would change the decision: the smallest economically meaningful effect and any larger effects claimed in the literature or policy debate. For a confirmatory test, specify what would count as success before seeing results. Power for a named outcome uses its planned rejection rule, not a correction based on every variable collected. For example, an effect of three standard errors has about 85% power in a single two-sided 5% normal test with known variance, but only 66% for that outcome under equal Bonferroni allocation across five tests at the same family level. If success requires any or all of several rejections, or cutoffs depend on the other results, evaluate the procedure under plausible joint effects and dependence.

Compare the meaningful effects with the minimum detectable effect (MDE) at the chosen power under the planned rule, sample and clustering. If the MDE exceeds the smallest meaningful effect, label the question **Promising if repaired** and name the repair (larger or pooled sample, better-measured outcome, sharper comparison, longer horizon), or park it if no repair is feasible; say what the design can still rule out. For a single two-sided 5% normal test with a meaningful effect of 2 pp and an anticipated SE of 3 pp, the 80%-power MDE is about 8.4 pp and power against 2 pp is about 10%. The two-sided cutoff is about 5.9 pp in absolute value. Among significant estimates, the mean absolute magnitude is about 7.3 pp (about 3.6 times the true effect) and about 4% have the wrong sign ([Gelman and Carlin 2014](https://doi.org/10.1177/1745691614551642)). The same design can still reject a claimed 10 pp effect. The anticipated SE is itself uncertain, so a pilot to estimate variance, take-up or clustering remains a legitimate next step. The check does not apply to descriptive or theoretical work whose value does not rest on a test against zero, and it does not replace the realized confidence interval.

Explain the binding reason and the cheapest informative next step. Avoid numerical scores unless the user requests them.

## Design or Audit Preference Elicitation

Read [preference-elicitation.md](preference-elicitation.md) whenever the user asks about preference elicitation, stated or revealed preferences, patient preferences, discrete choice experiments (DCEs), conjoint analysis, best-worst scaling (BWS), contingent valuation, WTP/WTA, TTO, standard gamble, health-state valuation, or related methods.

Start from four questions: **whose preferences, over what object, for which decision, and which estimand or trade-off is needed?** Choose the elicitation method only after these are clear. Do not default to DCE merely because it is common in health economics.

For DCEs, explicitly audit attributes and levels, choice-set construction, outside option/status quo, experimental design and priors, pilot and sample-size logic, coding, repeated-choice panel structure, estimator, preference heterogeneity, scale heterogeneity, attribute non-attendance or simplifying heuristics, WTP/MRS/risk-trade-off calculations, uncertainty, internal validity, reliability, and external validity.

Do not compare raw utility coefficients across groups as pure taste differences without considering scale. Do not rank attribute importance from raw coefficient magnitudes when coding or level ranges differ. Do not treat a treatment-choice DCE as interchangeable with TTO/SG health-state utility valuation.

If a study uses experimentally varied survey attributes to infer stated choices, distinguish that experimental choice-task interpretation from the causal effect of implementing the corresponding real-world policy or treatment. Use the causal-inference skill for the latter.

## Map the Literature

Read [literature-positioning.md](literature-positioning.md) when the user asks what papers contribute, how strands relate, which papers are closest, or how the topic sits in the literature.

Analyze each relevant paper along the dimensions needed for the current question:

- research question and economic object;
- setting, data, and sample;
- empirical design, theory, or structural model;
- principal finding or proposition;
- authors' stated contribution;
- limitations or unresolved margins;
- relationship to the user's evolving question.

Group papers by intellectual relationship rather than listing them chronologically. Distinguish an author's stated claim from the skill's inference about that claim. When the user asks for the literature around a paper or research strand, give a short, prioritized reading path: start with the strongest direct benchmark and an accessible entry point; add foundational or adjacent work only when its distinct role is clear. For each item, say what it adds, link the verified publication or readable version, and point to the relevant section when checked. Prefer substantive closeness over journal prestige, recency, or shared vocabulary.

## Audit the Contribution

Read [contribution-audit.md](contribution-audit.md) whenever a possible contribution is proposed or the user asks what the project would add.

Formulate contribution claims relatively:

`Closest literature establishes X under Y; it leaves Z unresolved; the proposed project uses A to distinguish or establish B; this changes C.`

Treat the contribution as provisional until the closest literature, evidence strategy, and economic consequence are sufficiently verified. State the strongest reason the claim may fail.

## Honor the Explicit Synthesis Gate

Continue the dialogue by default. Produce a synthetic deliverable only after an explicit request such as:

- "总结一下"
- "形成选题备忘录"
- "给出最终判断"
- "写一个 RP / research proposal / research plan"
- "把我们讨论的内容整理成计划"

When explicitly requested, tailor the deliverable to the user's requested format and latest scope. For a request to summarize possible contributions, write a focused note: candidate question → difference from closest work → economic knowledge gained → evidence needed and current limitation, followed by a brief priority judgment; do not expand it into a meeting record, design audit or execution checklist unless requested. A document request after a discussion-only exchange authorizes the document, not new empirical work; mark candidates as provisional. If no format is specified, include only the relevant subset of:

1. provisional title and exact research question;
2. economic stake, agents, and object;
3. evidence from uploaded materials, followed by Zotero and online additions;
4. closest-literature map and unresolved issue;
5. proposed evidence, identification, theory, preference-elicitation, measurement, or structural strategy;
6. rival explanations and falsifiers;
7. defensible relative contribution;
8. strongest objections and unresolved evidence gaps;
9. feasibility, pilot, and decision gate.

Label unsupported elements as provisional. Do not make the requested document sound more settled than the preceding dialogue warrants.
