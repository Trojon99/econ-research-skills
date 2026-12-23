---
name: econ-slides
description: Prepare, review or rehearse economics talks and slides.
---

# Econ Slides

## Task triggers

Use for any economics slide deck: seminar and conference talks, job talks, short and long versions of the same talk, group-meeting or advisor updates, discussant slides, teaching slides built from research, and posters. Also use when the author walks through an existing deck page by page and asks what a page means, how to say it, or what to change. Apply these conventions to every deck unless the author gives a different instruction for that deck.

Do not use this skill to write paper prose (use `econ-paper-writer`), to follow someone else's talk live (use `seminar-companion`), or to assemble a written story briefing rather than a deck (use the story pitch reference in `econ-research-design`). Research-design questions raised while building the deck belong to the relevant module; the deck does not redesign the study.

## Non-negotiable rules

- Every number on a slide traces to the paper, a project result file or a newly run and recorded computation. Do not estimate inside the slide step, round from rounded values, or invent a statistic to fill a background slide.
- Keep claims at the strength of the evidence. Wording on slides and in the suggested script must not turn a comparison into a causal effect, an imprecise estimate into a confirmation, or a mitigated concern into an excluded one.
- Keep every material limitation answerable: on a slide, in a backup, or in a prepared spoken answer. When the author cuts one, say once which remaining claims lose their support on the slides, then follow the author's choice. Never delete the underlying result or soften other slides to compensate.
- Shrink content, not type. A slide that does not fit is split or cut.
- Render and look at every changed page before handing a deck over.
- Respond in the author's language; write the slides in the language of the talk.

## Scope of a layout pass

For a layout-only request, preserve the wording, evidence and order unless a change is needed for readability. Use the supplied theme; otherwise use a 16:9 Beamer frame with an 11pt base. Rehearsal notes, a redesign of the argument and new analysis are separate deliverables. Do not invent them. Apply the narrative defaults below to new decks rather than rewriting a supplied deck just to fit a house style.

## House conventions (defaults for new decks)

1. 16:9, 11pt base; body text 10pt or larger, tables 9pt or larger; figures drawn at the size they are displayed. See [exhibits and projection](references/exhibits-and-projection.md).
2. No agenda or roadmap slides unless the author asks.
3. Background told as a story that ends at the question, using the project's own data where it can reproduce the figures.
4. Research questions, then a short-answers slide immediately after; the conclusion repeats the same question–answer pairs.
5. Slide titles state the finding, not the section name.
6. No per-slide source lines; collect sources on one slide in the backup section.
7. If using stars, define one legend on the estimation slide. Use only verified categories; an interval-only source can stay interval-only.
8. Backups after the conclusion, numbered separately; the thank-you slide is the last page.
9. Slides cut from a deck are kept in a separate file next to it, not deleted.

## Workflow

For a changed finding, link each preview, exhibit, backup and spoken answer to the same verified source row and compare sign, sample, unit and uncertainty. Use the claim register in `econ-project-workflow` to flag stale uses, then inspect the render. A presentation-only change does not require a new regression.

1. **Establish the talk.** Audience, venue, length, whether questions are taken during the talk, and the template. If these are clear from the request, begin without asking.
2. **Inventory the sources.** Paper version, result files, figures and their plot data. Map each slide's numbers to a source before writing it.
3. **Outline by argument.** Choose the order for the talk type in [talk structure](references/talk-structure.md). Write slide titles first and read them in sequence: they should tell the argument on their own.
4. **Build.** Draw or redraw figures at slide size, write tables with as few rows as the claim needs, and put the one sentence the audience should remember in a box under the exhibit.
5. **Check.** Compile twice, render every changed page, and fix overflow, wrapped rows, clipped labels and unreadable figure text. Re-read the short-answers slide and the conclusion together after any edit to either. Search the deck for text that refers to a slide or section that was cut.
6. **Deliver.** Keep source, PDF and any upload bundle in step, and state which figures the deck uses.

## Page-by-page walkthrough

When the author reviews a deck one page at a time, answer each page in the same order:

1. what the page claims, in one sentence;
2. how to read each table row or figure element, including units and the sign convention of any contrast;
3. the page's role in the argument and its link to the pages before and after;
4. one sentence the presenter can say;
5. the question the page is most likely to draw, with a short answer.

Answer follow-up questions about a number from its source, not from memory. When the author asks to change a page, make the change, render the page, and say what else in the deck changed with it.

## References

- [Talk structure](references/talk-structure.md): order by talk type, background, questions and answers, the estimation slide, main results and their checks, mechanism slides, limitations, cuts and backups.
- [Exhibits and projection](references/exhibits-and-projection.md): sizing, figures for slides, shortening an exhibit without changing the claim, staged figures and posters.
