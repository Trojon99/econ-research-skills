# Assembling a Presentable Research Story

Use when the user wants a complete story to present (to an advisor, coauthors, or a group meeting), not a paper. For the slide deck itself, use the `econ-slides` skill. Every number must come from a verified module output and carry its source tag. Do not run new estimates inside the document step.

## Order of work

1. **Inventory.** List the module result files: regression tables, result notes, and figures. Map each likely audience question to an existing result.
2. **One completion module for the true gaps.**
   - Freeze one protocol with testing families labeled in advance, for example: competing-policy timing, alternative exposure anchor, pre-listed heterogeneity, and bootstrap inference.
   - Estimate everything in one run, verify independently, and register the figures once.
   - Do not split this into several turns.
3. **Summary figures.**
   - Robustness forest: the main specification plus every check, read programmatically from each module's result file, saved with a source table, and colour-coded by threat type (timing, rival shocks/composition, measurement). State the inference method (for example a wild-bootstrap p-value) in the title or note.
   - Heterogeneity: the pre-listed dimensions from a fully interacted model, with both groups' effects and the difference p-value beside each row, and a multiplicity adjustment (for example BH) within each outcome.
4. **Pitch document** (a new dated file beside the project's working documents, with a copy in the report folder). Sections, in this order:
   1. One sentence at the strength of the evidence.
   2. Question and why it matters.
   3. Design and definitions (definition figure).
   4. Raw group-by-period cells, saying which cell moves.
   5. Main result with its time shape.
   6. An outcome that does not condition on the event.
   7. "Is it the policy?" table: threat → test → result → source.
   8. Who benefits (heterogeneity).
   9. Mechanism: what is known and what is not.
   10. Relation to the closest paper.
   11. Contribution.
   12. Limitations on one page.
   13. Next steps.
   14. Appendix: Q&A quick table and figure list.
5. **Magnitude.** Lead with the defensible comparison. If a credible same-target alternative changes the magnitude materially in either direction, show both and explain the difference. A sensitivity range is neither a confidence interval nor a selection rule. Give any back-of-envelope conversion (for example per 1,000 people per year) only with its assumptions written beside it, and keep it out of formal writing.
6. **Q&A preparation.** For each must-answer question, write:
   - a 30-second oral version;
   - backup details, with source-tagged numbers;
   - a "do not say" line.
   When a check is later completed, update the matching answer in place: replace "not yet done" with the result.
7. **Figure pack.** Copy (never move or rename) the core figures into a `figures/` folder under the report, numbered 01.. in speaking order with descriptive names. A typical set: definitions; raw cells; cumulative paths; event study; unconditional risk set; robustness forest; placebo distribution; specification curve; measurement check; heterogeneity; first stage; secondary margin.
8. **Close.** Recommend presenting and gathering feedback over adding more checks. List the gaps that only new data or sample can close.

## Advisor-facing version

The internal briefing (how to tell it, Q&A, oral script, "do not say" lines) is for the user's rehearsal. When the user wants a version to show an advisor or outside reader:

1. Run the hard-flaw wording audit in [empirical-story-development.md](empirical-story-development.md) first and apply every agreed edit; the external version must not contain any sentence that turns a mitigated concern into an excluded one.
2. Build it with a new generator beside the old one; never overwrite the internal report. When two language versions are needed, produce both from one script with parallel text, so numbers cannot drift between languages. Keep it self-contained (embedded images, no external links).
3. Per figure keep only "What it shows" and "Interpretation"; drop coaching, Q&A and the oral script. Use a threat table with a **"what remains"** column, a limitations list with one item per distinct threat, and a "next steps (proposed, not run)" section.
4. Use figure text in the reader's language. Redraw from each module's saved plot-source data: copy only the plotting logic (never rerun module scripts that register results), write to a separate folder, check that plotted values equal the sources, and inspect every image. Use one glossary of internal labels so terms stay consistent. Drop internal module numbers from in-image titles.
5. Validate statically in the generator: unique ids, navigation anchors resolve, image count, embedded images byte-identical to the figure files, table count, no external links, and a banned-phrase assertion for removed overclaims (match a specific string so legitimate negations pass).

## Pitfalls

- Name sections by substance, not by internal sample labels. Translate internal labels into their definitions on first use.
- Read heterogeneity as a test of rival group-specific shocks only through the CI of the formal difference: similar point estimates across the groups a rival shock would hit weaken that rival only if the difference interval excludes economically large gaps. A non-significant difference with a wide CI is not evidence of a "universal" effect; write "no evidence of concentration; sizeable heterogeneity not ruled out".
- Report a large subgroup gap that is not significant after multiplicity adjustment as descriptive only. Do not make it a finding.
- Define every headline rate for the audience: the unit (events or persons), the conditioning (only events that occurred), the weighting, how pre/post is assigned, and percent versus percentage points. The audience will ask what the percentage is a percentage of.
- When the user says a check "is not significant", read the exact row in its result file before agreeing or disagreeing. Then list every row that truly is not significant and say why: lost precision from a smaller split sample, or a shrunken point estimate.
- In the figure note of a robustness forest, say the checks share the comparison and most of the sample (not independent confirmations), and list any evidence that is not in the forest (placebo distributions, specification curve), so the forest does not look like the whole evidence base.
