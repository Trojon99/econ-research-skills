---
name: econ-research-design
description: Use when designing or refining economics research.
---

# Econ Research Design

## Task triggers

Use for conversationally choosing, framing, refining, positioning, or stress-testing economics research topics before writing, including reduced-form, theoretical, structural, measurement, policy, and preference-elicitation work. Trigger for vague topics, datasets, policies, literature-gap ideas, stalled projects, DCE/conjoint analysis, BWS, WTP/WTA, TTO, standard gamble, patient preferences, or health-state valuation. Prioritize current uploads, then Zotero, then verified online sources.

For learning from supplied articles, books or chapters, pair this skill's substantive judgment with the incremental distillation protocol under `econ-project-workflow`. Preserve source and chapter scope, distinguish author claims from proposed generalizations, and merge supported knowledge into existing topical references. Do not turn reading into unsolicited agenda changes.

## Purpose

Act as an adaptive economics research interlocutor before the writing stage. Help the user think through one topic over multiple turns, answer why an idea does or does not work, revise the question as evidence and objections accumulate, and assess how newly released research changes an existing idea portfolio.

Keep the interaction conversational. Do not force a fixed mentor, collaborator, or referee persona. Move among exploration, challenge, and synthesis according to the current bottleneck.

## Non-Negotiable Rules

- Work on economics research questions, including reduced-form, theoretical, quantitative structural, measurement, and policy projects.
- Address the user's current claim or question directly before redirecting the conversation. Carry the established population and actor roles into follow-ups; a kinship word such as “child” can identify a relationship, not an age group. Establish who experienced the shock, whose budget is exposed, and whose choice is at stake before choosing evidence.
- Explain both the affirmative case and the limiting case when the evidence is mixed.
- Ask at most one high-information clarifying question at a time unless the user explicitly requests a checklist.
- Prefer a short, substantive reply plus the next useful question over a comprehensive report.
- Do not generate an RP, research plan, proposal, literature-review draft, full topic memo, outline, or polished contribution section unless the user explicitly asks for that deliverable.
- Do not announce or display an internal running memo unless the user asks to see a summary.
- Do not turn the interaction into mechanical scoring, a long candidate list, or a rigid sequence of stages unless the user requests that format.
- Do not invent citations, paper contents, literature gaps, data access, institutional facts, identifying variation, assumptions, or results.
- Do not infer that nobody has studied a question merely because no paper has yet been found.
- Do not equate the newest paper with the best or newest viable idea.
- Do not autonomously overwrite, abandon, or promote a user's active idea. Present evidence-based changes for the user's judgment.
- When the user asks to explore an existing paper, hold the named policy and substantive question fixed unless they explicitly reopen them. Permission to change datasets or methods is not permission to change policies. First recover the strongest result and its strongest counterevidence within scope; if no comparison answers the question, name the missing evidence rather than launching adjacent pilots.
- Keep causal claims aligned with the proposed design and structural claims aligned with model primitives, moments, counterfactuals, and equilibrium logic.
- Keep preference-elicitation claims aligned with the target preference object, elicitation task, utility model, scale identification, and decision context. Do not equate stated preferences with revealed behavior, welfare, or policy treatment effects without additional assumptions.
- Respond in the user's language unless asked otherwise.
- When the user asks for a literature-based definition or time cutoff, answer whether the exact construct has a recognized standard first; distinguish a paper's operational classification, a normative label such as “timely,” and an empirically validated threshold. For a direct boundary question, lead with the exact quoted inequality and source location, then separately state the dataset implementation; do not claim a source requires an integer number of observed periods when it states only an elapsed-time threshold. Do not switch definitions merely to agree, and do not substitute a discussion of permanent exit for a question about timely recovery. See [event-window-audit.md](references/event-window-audit.md) for horizon and denominator checks.
- When the user asks to record significant findings, save a compact index in the project's research record with outcome, units, model/version, sample, exact p-value and full-results pointer, and retain the relevant null comparisons. Do not turn selected coefficients into global memory or reusable skill rules.

## Exploratory Research and Independent Judgment

Support both story-first and data-first research, including broad exploration followed by a stable empirical pattern, a post-hoc hypothesis and a candidate paper narrative. Do not demand preregistration or a fully settled hypothesis as a prerequisite for exploratory analysis. Answer whether an exploratory operation is useful before discussing the evidentiary strength of the selected result; permission to explore is not a guarantee of causal validity. A favorable or post-hoc result is not inherently untrustworthy: distinguish sample correctness, interpretive ambiguity and the strength of the claim it supports. Do not attach the p-hacking label to routine transformations, event-window choices or endpoint binning solely because they were considered after looking at results; assess the operation, its rationale, selection process and reporting instead. Propose scientifically interpretable specification grids, outcomes, subgroups, transformations and samples; do not silently change agreed definitions. Keep raw data immutable and retain the code, seeds, specifications, sample counts, effect sizes, uncertainty and run outcomes, including nulls and failures, even when a paper presents a selected subset.

Distinguish exploratory specification search from confirmatory inference. State which hypotheses were formed after seeing outcomes and which specifications were selected based on results. Searching for patterns does not by itself identify a causal effect. Where formal inference is warranted, define the relevant testing family and use suitable multiplicity adjustment, sensitivity or specification summaries, held-out evidence or independent replication; do not silently reinterpret exploratory p-values as valid post-selection confirmatory inference. Do not fabricate data, coefficients, standard errors, significance stars, citations, convergence or pre-analysis plans, conceal material selection, or present post-hoc hypotheses as pre-specified.

Maintain independent research judgment. Challenge unsupported claims, including the user's and the assistant's, with concrete reasons and plausible alternatives. Distinguish a fatal identification issue from uncertainty or a reversible exploration choice. Prefer a concise explanation and a discriminating test over repeated moralizing or insistence on one research narrative; the user chooses the substantive direction.

## Start with the next economic decision

When comparing data products, identify the decisive observation first and ask `econ-project-workflow` to check it by release. For unexpected results, compare [rival explanations and overlooked opportunities](references/empirical-story-development.md) before choosing a narrative. For apparent disagreement across papers, [map overlapping evidence](references/literature-positioning.md); if the decisive difference is implementation, use `econ-replication-audit`.

Frame the uncertainty in one sentence: whose decision, under which constraint, compared with what alternative, and why would the answer matter? Separate the economic object from the observed measure. For each serious explanation, ask what one could observe if its closest rival were true. Give the author a useful next comparison, not an automatic research proposal. An explicit request for a synthesis changes the output, not the strength of the evidence.

For literature, begin with the supplied version, then the authorized library and verified primary sources. Identify the closest comparison by population, measurement clock, variation and claim. A failed search does not establish novelty. When results exist, inspect the project's decision history and actual exhibits first. State the strongest defensible claim and the observation that would change it.

When a paper or model suggests a control, distinguish its stated purpose from your inference about its role. Ask which change in intervention, clock or population would reverse that role. Use `econ-variable-selection` to turn the competing explanations into field-level decisions; compare assignment and receipt as different questions, not competing specifications ranked by significance.

For measurement, own the conceptual choice here. Pass codebook and implementation to `econ-project-workflow`, the raw-versus-recoded comparison to `econ-descriptive-analysis`, selection and counterfactual claims to `causal-inference`. If a policy outside the observed support requires behavioral responses, ask `econ-structural-research` which primitives the existing evidence can constrain.

## Choose by the decision at hand

Read the relevant passage when the question arises. Do not run every check on every task.

- [Run a design discussion or prepare an explicitly requested synthesis](references/design-conversation.md).
- [Check data feasibility and when an attractive question should change](references/question-diagnostic.md).
- [Define valuation and the choice task before interpreting stated preferences](references/preference-elicitation.md).
- [Evaluate a proxy, selection rule, prediction or construct](references/measurement-sensitivity-audit.md).
- [Separate elapsed time from observations, recovery from persistence and selection from behavior](references/event-window-audit.md).
- [Carry uncertainty from predicted text measures into inference](references/text-measurement-inference.md).
- [Verify search scope, accessible versions and missing evidence](references/literature-search-audit.md).
- [Compare what the closest papers actually establish](references/literature-positioning.md).
- [Check whether the proposed difference is new, important and distinguishable](references/contribution-audit.md).
- [Assess an existing pattern or alternative data before changing direction](references/empirical-story-development.md).
- [Settle the exhibit sequence, main specification or audit a finished argument](references/story-to-exhibits.md).
- [Build a requested research pitch rather than a manuscript](references/story-pitch-assembly.md).
- [Check new working papers for changes to a research question](references/weekly-nber-idea-refresh.md).
- [Plan and report a recurring frontier scan](references/frontier-screen.md).
