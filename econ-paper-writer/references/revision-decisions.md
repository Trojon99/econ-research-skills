# Revision choices, requested output and reviewer comments

## Pause for material research problems

Before producing a complete draft or user-facing file, inspect the supplied materials and planned claims for problems that could materially change the paper's correctness, interpretation, or feasibility. Treat a problem as material when it:

- changes or leaves unresolved the research question, estimand, treatment, comparison group, sample, primary outcome, or main variable;
- undermines the identification strategy or the requested causal interpretation;
- makes the proposed data implementation doubtful or inconsistent with the claimed measures, timing, or sample support;
- creates a major contradiction across sections or source materials;
- requires an unsupported contribution, mechanism, factual claim, or evidentiary step.

If a material problem is present, pause before generating the draft or file. Explain the exact problem, why it matters, the defensible options, and the recommended option, then ask the user to decide. Continue only after the user responds. Do not silently resolve the issue by changing the research design. Do not pause for ordinary wording, formatting, minor citation cleanup, or other reversible editorial choices. If no material problem is present, proceed without an extra confirmation step.

Once the user has accepted a limited claim or proxy estimand, carry that decision forward and draft within it; do not reopen the same gate in every section. An acknowledged identification limitation is not itself a reason to block a working draft that does not claim it has been resolved.

First distinguish an editing assignment from an independent review. When the user asks for fixes, deliver them in a new version rather than a list of suggestions. When asked to identify gaps, summarize reviews or prepare a prompt, deliver findings only; a teammate's recommendation does not authorize edits. For a consolidated checklist, verify page and panel labels in the delivered PDF, merge duplicates and omit withdrawn objections. Wording, compression, exhibit placement, cross-references, inconsistent denominators, a reversible title change and an authorized check that can run now are editorial work to apply; name each change and how to undo it. Escalate only choices that change the research question, central framing or the project's stated research purpose, and say in one line why each needs the author.

For a working draft, prioritize a coherent evidence-grounded manuscript over endless preliminary audits. Separate what must be specified now (question, comparison, sample, outcome, variable meaning and warranted claim) from later improvements (richer validation, additional mechanisms, longer follow-up). Imperfect but explicitly defined proxies and inconclusive mechanism tests can be presented honestly; they need not be perfect or significant before supported sections are written. Organize the main text around the economic question and established results, keep diagnostics in their supporting role, and place material qualifications in the relevant strategy, data or scope sections rather than repeating generic warnings throughout. Keep unfinished analyses in a separate working checklist, not as fabricated results or pervasive editorial TODOs. Route substantive reframing to `econ-research-design`; do not silently strengthen causality or narrow the author's approved agenda.

## Select the output mode

Default to one clean, publication-ready version. Add explanations only when requested or when an ambiguity, missing source, or unresolved citation key requires attention.

Support these modes:

- **Direct draft:** deliver paste-ready prose.
- **Polish:** revise wording and flow without changing substance.
- **Translation:** translate meaning, not Chinese syntax, into economics English. For a side-by-side translation of a sealed paper (either direction), verify mechanically that the embedded original's extracted text equals the sealed version page by page and that every decimal and count in the translation occurs in the original; then read for meaning, because a number check cannot catch multi-step sample restrictions collapsed into one (the estimate attributed to the wrong restriction), pooled two-period counts read as one period, a result dropped so only its caveats remain, or an enumerated list replaced with items that contradict the paper's own contribution.
- **Reconstruction:** turn notes, results, or section goals into coherent prose.
- **Literature synthesis:** organize verified sources into a thematic argument.
- **Editorial review:** diagnose problems in logic, density, comparison clarity, tone, and claim calibration without rewriting unless requested.
- **Comparison:** provide original, revision, and concise reasons when requested.
- **Style transfer:** follow the functional structure of designated papers while avoiding copied phrasing.
- **Humanization:** remove formulaic or generic AI-like texture while preserving academic register, substantive content, citations, LaTeX, and authorial voice.
- **AI-flavor diagnostic:** assess stylistic signals across the requested dimensions, identify the weakest patterns, and prioritize repairs without claiming to determine authorship.

Before finalizing, verify that every citation is grounded, every quantitative statement matches the input, LaTeX remains valid, terminology is consistent, and no new research claim has been introduced. For a substantial revision, complete three passes: (1) function and information order, including a protected-content comparison with the source; (2) evidence and claim calibration, including benchmarks, scope, and causal strength; and (3) diction and technical integrity, including citations, notation, cross-references, and LaTeX. Restore any central contribution, mechanism, design or data feature, key magnitude, or scope condition lost during editing. For a humanization task, perform a second pass for inflated importance, generic transitions, vague attribution, false agency, rhetorical padding, and overly regular rhythm while retaining useful technical repetition and appropriately cautious language.

For a referee report, response letter or submission based on an existing manuscript, use [manuscript handoff](manuscript-handoff.md) to trace disputed cells and verify that the revised artifact answers the actual comment. Match review depth to the question: mechanical proofing for labels and numbers; claim-to-code tracing for a disputed estimate; substantive review for whether the evidence answers the economic question. A correct table cell can still have the wrong denominator in prose. A request for proofing alone does not authorize rerunning the analysis or dispatching reviewers. For slides, posters or a talk built from the manuscript, use the `econ-slides` skill.

For an independent review round:

1. Give each named reviewer the same rendered file, fingerprint, generating code, evidence paths and version of the review instructions. If separate reviews are requested, ask each to report directly to the author; do not split the paper between reviewers, relay another verdict or request cross-checks between them.
2. For each material finding, record location → evidence → consequence → smallest correction. Label what the reviewer independently recomputed, what matched existing output, and what was not checked. A successful build is not a replication.
3. Leave synthesis and disposition to the designated paper lead; technical contributors flag evidence or omissions without issuing a competing final decision. A request for a revision prompt is not permission to edit. Prepare one self-contained prompt reflecting the latest verified corrections, not superseded reviewer positions; leave unresolved author choices explicit.
4. Once editing is authorized, apply the accepted fixes in a new isolated version (see manuscript handoff, "Wording-only revision of a sealed version", or "Revision that adds new checks to a sealed version" when the fixes need new estimates) and return the fingerprinted artifact. If the previous round set a stopping line, check the named passages, denominators and dependent exhibits rather than restarting a full review. Record dispositions and do not edit the signed-off file.

### Turn reviewer comments into text without defensive prose

Do not convert every reviewer comment into a new sentence. For each accepted comment, first try to make the original sentence exact (scope, denominator, group, window). State each limitation once where it changes the reading of an estimate, and let the conclusion summarize it once. Keep qualifications that change meaning, such as the denominator or what a group label actually measures (a reported proxy is not eligibility). Cut or move to notes sentences that only tell the reader the authors did not err: anti-cherry-picking preambles, detail answering a reviewer's follow-up, "cannot exclude a small effect" appended to every null. Test each sentence: does it help the reader understand the result, or only defend the authors? Follow the replacement rules in [humanizing-prose.md](humanizing-prose.md) and read [editorial-linter.md](editorial-linter.md) before inserting new prose.

Confidence comes from positive framing at the strength the evidence supports, not from stronger causal claims or deleted results: "We find ...", "The results are robust to X" (one clause and one number per check), null and placebo results reported as findings, "consistent with" links to theory and prior work, and one limitation sentence where it applies. Replace blanket robustness claims with what changed and what persisted: distinguish relabeling the same observations from changing the sample, and report direction, magnitude and precision separately. A smaller positive estimate is not stability in magnitude; an interval crossing zero is not a sign reversal. After such a rewrite, reread the argument end to end: a "robust to the main threats" sentence must not cover a threat listed later as open; when a sentence states one reading of an ambiguous pattern, keep the competing reading too; and the conclusion must list the same open explanations as the introduction. When asked, report which parts of this skill (main rules, references, three passes) were and were not actually applied.
