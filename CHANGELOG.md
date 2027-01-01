# Changelog

This repository is actively maintained. Significant changes to skill behavior, routing, methodology coverage, or repository structure are recorded here.

The project uses a lightweight Semantic Versioning convention. During `0.x`, MINOR releases may include architectural or naming changes while the skill system is still stabilizing. Starting with `1.0.0`, standard SemVer compatibility rules apply.

## [0.7.9] - 2027-01-02

- Count only months after the proposed start in both feasibility checks. Bound repeat exits and returns from monthly participation counts, and use known exit flows to narrow the range of distinct people who left.
- Check whether renaming a summation index changes what the equation measures.

## [0.7.8] - 2027-01-01

- Bound how many people exited at least once from participation curves. Use exact activity totals to recover feasible inactive durations and distinguish path-dependent outcomes from additive counts in regression bounds.

## [0.7.7] - 2026-12-31

- Use the gap between cumulative and current participation to count time out after first entry, even across repeated spells.
- Account for regression weights and window lengths when bounding coefficients on incomplete histories.

## [0.7.6] - 2026-12-30

- Check whether joint treatment and outcome frequencies contradict the assumptions behind a binary IV estimate.
- Bound a fitted coefficient when overlapping windows share missing observations, including cases with a known total.

## [0.7.5] - 2026-12-29

- Check whether alternative treatment definitions imply the same reduced form after rounding.
- Distinguish mean balance imposed by overlap weights from evidence about omitted covariates.
- Use jointly feasible histories for changes in hazards and signed regression weights for missing outcomes.

## [0.7.4] - 2026-12-28

- Check the membership date behind a data request before treating a complete download as the intended cohort.
- Bound a discrete first-event hazard using the same feasible histories for events and people at risk.
- Compare covariate gaps on a common scale and distinguish coefficient stability from a bound on omitted bias.

## [0.7.3] - 2026-12-27

- Match power calculations to the planned claim and check which restrictions a clustered joint test covers.
- Bound transition counts across gaps and classify differences between spell lengths on the same history.
- Check which robustness guarantee survives a fixed cap on residual weights.

## [0.7.2] - 2026-12-26

- Check forecast update schedules, group composition after weight caps, and inherited resources in welfare comparisons.
- Distinguish rate gaps from indexed growth, use verified totals to classify incomplete spells, and check both limits of practical equivalence.

## [0.7.1] - 2026-12-25

- Clarify the untreated change behind a difference-in-differences slide and when a common treatment slope is estimable across strata.
- Reconstruct growth from comparable values available at the cutoff and distinguish joint months from separate durations.

## [0.7.0] - 2026-12-24

### New skills

- Add `econ-variable-selection` for choosing and explaining controls or predictors, with a variable decision record, design-specific checks, a small-DAG classic back-door checker and tests, and guidance on high-dimensional selection and specification comparisons.
- Add `econ-replication-audit` to distinguish cited results, original runs, repairs and extensions. Include a calculator for partial and complete data-by-specification comparisons.

### Research workflows

- Connect research design, causal inference, project workflow and descriptive analysis to distinguish variable timing, joint adjustment, actual estimation samples and reporting choices.
- Group exploration by estimand, realized fit and contrast, with separate inference variants. Replace rank-based headlines and correct stock-flow accounting. Add resumable grids and targeted tests.
- Connect field catalogs, result-led discovery, study overlap, cross-document dependencies, revision decisions and release checks. Include optional CSV, numeric-use and exact linear disclosure checks.
- Add proof dependencies, Bayesian policy sensitivity and shock-versus-forecast guidance, a paired forecast scoring utility and new manual reasoning pairs.

### Maintenance

- Include the bundled graph tests and case inventory checks in CI. Test for inconsistent forecast realizations across horizons and reject overlapping text markers in the numeric checker.
- Add runnable examples, group references by topic and document the release review process. Existing skill paths remain unchanged.

## [0.6.13] - 2026-12-24

- State what the Ding–Li bracket compares and under which observable conditions, distinguish standardized lagged-outcome adjustment from a pooled common-slope regression, and test baseline-level dependence on a non-overlapping earlier period.
- Flag regression-to-the-mean bias from matching on pre-period levels before DID, correct the randomized DID versus ANCOVA precision comparison for unequal variances and allocation, and evaluate solver residuals off the solution grid.

## [0.6.12] - 2026-12-23

- Correct specification counts and the small-denominator statement in the borrowed-elasticity section, and check each outcome's own baseline rate and the implicit aggregation weights before reusing an elasticity.
- Treat difference-in-differences and lagged-outcome adjustment as distinct identifying assumptions, and show unit support with a fixed-window companion for raw event-time plots.

## [0.6.11] - 2026-12-22

- Match the numerator and denominator when converting a borrowed reduced-form effect into a simulation elasticity, evaluate incentives at entrants' margin, avoid ratios with near-zero denominators, and read equal-weight specification grids as sensitivity rather than sampling distributions.

## [0.6.10] - 2026-12-22

- Correct relative-effect and two-report bound statements under binary misclassification, and separate single-period error rates from transition misclassification.
- State what fixed first-stage thresholds guarantee for single-instrument t-ratio inference, and keep adverse checks visible when a talk is shortened.

## [0.6.9] - 2026-12-21

- Recompute stratum shares, treatment shares and contrasts under within-stratum weights, and keep index tests separate from component adjustment.
- Treat binary misclassification and panel differencing as nonclassical measurement problems, use valid single-instrument t-ratio inference, compare detectable with decision-relevant effects, and match solution order to welfare comparisons.

## [0.6.8] - 2026-12-20

- Impose the tested value in wild restricted bootstraps, interpret logit DID and uninteracted OLS weights correctly, and state units and denominators for log(1+Y) and percentage DID effects.
- Date first occurrence within a horizon from overlapping recall windows, and state the family size behind a highlighted significant estimate.

## [0.6.7] - 2026-12-19

- Estimate survey subgroups as domains on the full design, test rather than assume seam–season collinearity, and classify at-most-once events from overlapping recall windows.
- State the tie convention behind the few-cluster wild bootstrap p-value floor, and note that deflating money outcomes can change a pooled PPML coefficient.

## [0.6.6] - 2026-12-18

- Classify occurrence within a target period from overlapping recall windows, weight cross-products in fixed-effects slope decompositions, and keep variance totals when reducing partitioned cells.
- Report the root used as a steady-state expansion point, the discrete p-value floor of a few-cluster wild bootstrap, and the nominal or real basis of money outcomes.

## [0.6.5] - 2026-12-17

- Show how two-way fixed effects can give individual slopes negative weights and how significance filters inflate imprecise benchmark estimates.
- Locate occurrences from overlapping recall windows and ask which bias an insignificant diagnostic rules out.

## [0.6.4] - 2026-12-16

- Check selection into published comparisons and identify whose variation drives a within-person slope.
- Distinguish marginal from conditional odds ratios, individual mediator changes from net shifts, and repeat-choice forecasts from population predictions.

## [0.6.3] - 2026-12-15

- Distinguish delivery from absorption of shared information when interpreting randomized add-on interventions.

## [0.6.2] - 2026-12-15

- Bound first returns within a time window from feasible histories and distinguish coverage of a parameter from coverage of a set.
- Check the baseline risks behind a marginal risk ratio, the geography behind a district rate and the elapsed time behind a panel lag.
- Adapt exhibit order to what readers need to interpret each result.

## [0.6.1] - 2026-12-14

- Separate confirmed events from known event dates, check person-time denominators and bound adjusted contrasts using outcome weights.
- Check the reference behind each event-study point and the contribution of imputed outcomes to group differences.
- Distinguish transport of an additive effect from transport of outcome levels, and a failed proof step from a counterexample.

## [0.6.0] - 2026-12-13

- Keep eight stable entrypoints. Move detailed review, production and application instructions into task-specific references. Separate design choices from implementation, observable consequences and identification.
- Separate event windows, linked paths, panel classification and exhibit sequencing from broader references. Keep pointers at the original paths.
- Distill new material against an existing decision and a boundary case. Distinguish coverage, correction and unresolved conflicts. Extend the empirical-to-model handoff with simulated contrasts, observational equivalence and policy sensitivity.
- Add twelve paired manual reasoning checks. They are prompts and rubrics, not model scores.

## [0.5.1] - 2026-12-13

- Check whether a sample quantile stabilizes at a mass point, whether pooled curves mask group differences, and whether a design can distinguish estimates across studies.
- Clarify how slides convey uncertainty: verify star thresholds and judge precision against economically meaningful effects. Select comparisons by design, label transformed outcomes and measure the space for figures in the actual layout.

## [0.5.0] - 2026-12-11

- New skill [econ-slides](econ-slides/SKILL.md) for writing, revising, reviewing and walking through economics talk decks and posters. Its house conventions apply to every deck by default: projection sizing with figures drawn at displayed size, no roadmap slides, a story-style background, a short-answers slide after the questions with a conclusion that repeats the same pairs, finding-style titles, one sources slide and one significance legend, separately numbered backups and the thank-you slide last.
- New references [talk structure](econ-slides/references/talk-structure.md) (order by talk type, background, estimation slide, main result and checks, mechanism slides that separate same-direction from supported evidence, group-defining-date artefacts, `log(x + 1)` reporting, limitations, cuts and backups) and [exhibits and projection](econ-slides/references/exhibits-and-projection.md).
- Merge slide and poster exhibit rules ("Shorten the exhibit, not the claim", staged figures and reveal states) and their source notes from the manuscript handoff reference into `econ-slides`; `econ-paper-writer`, `seminar-companion` and the story pitch reference now route deck work there.

## [0.4.19] - 2026-12-09

- Reconcile cohort-level composition products before aggregation, and distinguish descriptive accounting from causal mechanisms.
- Verify exhibit identities and physical page order when extracting a shortlist from a finalized atlas.
- Check proposed identifier cutoffs against unique same-household, same-period roster matches; verify output ownership and completeness separately when retrying interrupted workflows.

## [0.4.18] - 2026-12-09

- Reconcile generic improvements accumulated in a deployed copy back into all seven core skills; project overlays, personal preferences, host and agent operations, and project results remain outside the public bundle.
- New on-demand references: [policy-design workflows](causal-inference/references/policy-design-workflows.md), [descriptive follow-up requests](econ-descriptive-analysis/references/follow-up-requests.md), [survey-panel measurement](econ-descriptive-analysis/references/survey-panel-measurement.md), [survey timing and measurement](econ-project-workflow/references/survey-measurement.md), [empirical story development](econ-research-design/references/empirical-story-development.md) and [story pitch assembly](econ-research-design/references/story-pitch-assembly.md).
- Extend existing references with event-study tail handling, changing DID groups, spell clocks and unknown-outcome bounds, Stata factor-variable and `areg` pitfalls, figure and HTML verification, public-microdata acquisition checks, manuscript review and handoff checks, seminar disambiguation, and equation-to-code solver audits. Upstream wording is retained; cited sources keep their stated reading scope, and some unverified documentation details are marked for verification.

## [0.4.17] - 2026-12-07

- Revise defensive manuscript prose into supported claims while preserving uncertainty, identification limits and the distinction between proposed and tested mechanisms.

## [0.4.16] - 2026-12-07

- Extend existing design, causal inference, descriptive analysis and workflow references with sourced diagnostics from *The Effect*. Distinguish attrition bounds from confidence intervals, trace actual weighting and outcome-model steps, and check event windows and counterfactuals across implementations. No upstream code or data are bundled.

## [0.4.15] - 2026-12-01

- Distinguish relative subgroup responses to administrative hurdles from each group's contribution to lost utilization; document eligibility imputations and interpretation limits.

## [0.4.14] - 2026-11-24

- Distinguish outcome coverage from joint subgroup coverage, and stacked contributions from within-group rates, in repeated cross-sectional figures.

## [0.4.13] - 2026-11-24

- Extend existing audits with worked-example checks for loss of never-treated controls, row completeness, forecast origins, predicted count frequencies and raster validity.
- Trace search eligibility, citation corrections and potentially offsetting mechanisms. In editorial review, check sample and specification changes, subgroup contrasts, recursive notation and unsupported additions during rewriting.
- Refines existing passages after a second comparison with the pinned Barrios material; no new skill, dependency or upstream code import.

## [0.4.12] - 2026-11-24

- Add on-demand checks for partitioned and geospatial data, prediction splits, and the values actually shipped with a figure.
- Trace data vintages, search coverage, filings and financial text to their source records. Reconcile actual estimation keys and inference settings across programs; audit effective-dated links before aggregation.
- Trace numerical claims into referee reports, response letters and talks without turning an unread cell into a result or a conditional estimate into a causal headline.
- Original topical guidance informed by the [Barrios Skills catalog](https://github.com/Barrios88/barrios-skills/tree/680c98370381593141bf1d39da4353354958e2f0); no third-party skill bundles, scripts, services or credentials installed. Seven core entrypoints retained.

## [0.4.11] - 2026-11-17

### Changed
- Extended causal measurement guidance with a sample-and-clock crosswalk for auxiliary insurance coverage and selected utilization evidence, grounded in NBER w36033.
- Preserved the distinction between program enrollment, net coverage, induced service use and a health-effect estimand; added minimal reference routing.

### Boundaries
- Main-text and selected appendix reading only; no full visual audit or estimation replication. Working-paper evidence remains provisional.
- No private overlays, papers, task ledgers or research project records are published; no core identification rules are rewritten.

## [0.4.10] - 2026-10-20

### Changed
- Extended existing preference-elicitation guidance with subjective-rating calibration assumptions, few-question measurement error, and coefficient-ratio interpretation boundaries, grounded in NBER w35925.
- Extended evidence-to-equilibrium guidance with migration outside options, network-consistent exposure, and parameter-combination identification, grounded in NBER w35921.

### Boundaries
- Provisional working-paper lessons based on extracted-text reading and scoped original-source checks; no author-code replication, complete visual audit, or independent proof certification.
- Independent web appendices for w35925 remain unread. Private ledgers, full papers and project overlays are not published; no core identification rule or research agenda changed.

## [0.4.9] - 2026-10-15

### Added
- Three foundational references connecting causal graphs/adjustment, potential outcomes/assignment, and conditional means/linear projection/inference.
- Bounded extensions to matching/weighting, RD, IV, DID/DDD and synthetic-control topics; minimal routes under existing skills, with no new top-level module.

### Boundaries
- Distilled from the requested first-edition Mixtape website snapshot and scoped supporting sources, not a chapter-summary collection or public errata catalogue.
- Textbook definitions and conditional concepts may retain reading-level evidence; calculations and documentation checks do not certify full proofs, original applications, current installations or source-code replication.
- Private coverage, source caches, promotion decisions and project overlays remain outside the repository; transparent exploratory specifications remain supported.

## [0.4.8] - 2026-10-15

### Added
- Eight topical references on spatial equilibrium, DSGE solvers, production-function identification, frontier efficiency, discrete choice, dynamic-panel moments, matching/weighting, and survival risk sets.
- Extended equilibrium evidence, matrix-completion and prediction/measurement guidance, preserving existing entrypoints and local deployment overlays.

### Boundaries
- Synthesis follows 48 additional tutorial-text reading records and scoped source checks; not a claim of complete image coverage, whole-paper proof review or source-software replication.
- Unresolved versions, image/formula gaps and unsupported candidates are not promoted to universal rules. No raw ledgers, reading reports, source bodies or private project material are published.

## [0.4.7] - 2026-10-14

### Added
- A shared incremental reading-to-distillation protocol for articles, books and chapters, with edition/coverage, evidence declarations, conflicts and replacement states.
- A portable private learning-ledger contract, empty ledger and topic-note templates, and a dependency-free declaration/cross-reference checker.
- Manual reasoning regression cases and read-only CI for packaging and ledger checks; no automatic LLM evaluations or paid API calls.

### Changed
- Shortened skill discovery descriptions while retaining substantive triggers in the body; connected intake and weekly learning to the shared protocol.
- Extended repository path checks to load-on-demand code-span references as well as inline Markdown links.

### Boundaries
- Source acquisition, source truth, mathematical proofs, scientific correctness and assistant case performance are not certified by schema or CI checks. No new source-reading counts, model training, full-source publication or license changes are claimed.

## [0.4.6] - 2026-10-14

### Added
- Integrated 36 additional tutorial-text reading records and selected source checks into five topical references: panel/dynamic DML, mediation, AI measurement, bounded/quantile outcomes, and common-factor panels.
- Extended existing DID and applied-estimand guidance for outcome scales, treatment versions, generated event outcomes and transparent heterogeneity exploration.

### Boundaries
- Retained partial-source, image, version and software-execution limits; no full proof audit, model training or research-code replication is claimed. Public entrypoints use the maintained public baseline, not private overlays.
- Aligned VERSION/README at 0.4.6; no licensing changes.

## [0.4.5] - 2026-10-14

- Clarify per-image reading coverage and cross-check article prose against visible regression outputs.

## [0.4.4] - 2026-10-14

### Added
- Consolidated evidence from 36 additional tutorial-text readings and targeted original-source checks into six topical applied audits: DID, IV, RD, synthetic controls, sample transformations, and measurement/sensitivity.
- Added minimal routes, a model-onboarding extension, and a weighted rawsum denominator caveat while retaining earlier references.

### Boundaries
- Preserved transparent exploratory workflows, source/reading-level distinctions, access failures and unresolved software/version issues. No Stata/R/MATLAB execution or complete proof review is claimed.
- Public entrypoints originate from the current public baseline, not private profile overlays. Aligned VERSION and README at 0.4.4; no license change.

## [0.4.3] - 2026-10-14

### Added
- Added the article-intake protocol under project workflow: source-coverage checks, canonical topic-note consolidation, evidence-gated skill promotion, and local/remote execution boundaries.
- Clarified local deployment versus authorized GitHub maintenance, privacy whitelisting, optimistic-concurrency writes, and end-to-end receipts.

### Boundaries
- No new methodological conclusions, full article bodies, private knowledge-base content, machine-specific paths or licensing changes were published.
- Aligned VERSION and README at 0.4.3. Packaging checks do not establish that any specific deployment or article has passed end-to-end verification.

## [0.4.2] - 2026-10-14

### Added
- Added applied references synthesizing eight Lianxh tutorials with selected primary-source checks: estimands and inference, nonlinear binned functions, and reduced-form evidence to equilibrium counterfactuals.
- Added minimal on-demand routing in causal inference, descriptive analysis, and structural research without copying deployment-specific entrypoint overlays.

### Boundaries
- Preserved source links, reading levels, identification and software caveats. No software execution, full proof audit, or complete site coverage is claimed.
- Aligned VERSION and README at 0.4.2; no license or local project data changes.

## [0.4.1] - 2026-10-13

### Added
- Added provisional frontier references on sensitive-outcome measurement (NBER w35891), indirect variational inference (w35877), and capacity-constrained allocation counterfactuals (w35893), with source versions, reading scope, support pages, and bounded interpretation.
- Added minimal on-demand routes in causal inference and structural research.

### Changed
- Strengthened the generic weekly NBER workflow with programmatic batch coverage, persistent reading states, explicit full-text/appendix boundaries, and evidence-gated incremental publication. Deployment-specific preferences remain local.
- Documented owner-authorized normal pushes to main after source, privacy, validation, tests, and staged-diff checks; authorization does not bypass protections or substantive review.
- Aligned VERSION and README at 0.4.1. No license change. Packaging checks remain distinct from research-claim verification.

## [0.4.0] - 2026-10-13

Unified empirical and structural research coverage and repository maintenance.

### Added
- Added `econ-structural-research`, adapted from the Economic Research bot's local workflow, for structural identification, calibration and estimation, solver validation, counterfactual closure, and auditable welfare analysis.
- Added its `agents/openai.yaml` presentation metadata.
- Added `CONTRIBUTING.md` with scope, source verification, versioning, validation, and safe synchronization guidance.
- Added `scripts/validate_repository.py` and regression tests for repository metadata and local Markdown-link consistency. These checks validate packaging, not the truth of methodological claims or external citations.

### Changed
- Updated README coverage, module links, installation instructions, and planned expansion.
- Aligned README and `VERSION` at `0.4.0`; corrected the prior README/`VERSION` mismatch.
- Preserved all six existing skill names, entrypoint content, and supporting files.

### Maintenance
- GitHub `main` remains the maintained source of truth. Installing these documents provides reusable instructions, not model retraining or permanently loaded context.
- No license was selected or added; licensing remains an explicit owner decision.

## [0.3.1] - 2026-09-16

HTML results-report presentation refinement.

### Added
- Added `econ-descriptive-analysis/references/html-report-layout.md` for reusable external-facing HTML report structure.
- Standardized a compact navigation card immediately below the report header, with language-matched links for Summary/Figures/Tables/Interpretation Scope/Overall Story.
- Added a functional client-side search field at the far right of the navigation row, including responsive behavior and no external JavaScript dependency.

### Changed
- Updated `econ-descriptive-analysis` so HTML interpretation/showcase reports explicitly load the HTML layout protocol in addition to the result-interpretation protocol.
- Kept the established navigation-row visual composition as the default when an existing report or screenshot provides that pattern.
- Preserved the distinction between internal diagnostic notes and polished external-facing interpretation.

## [0.3.0] - 2026-09-16

Project-workflow architecture expansion.

### Added
- Added `econ-project-workflow` as the language-independent economics research project workflow.
- Added a stable cross-language project contract for `code/`, `data/original/`, `data/work/`, `data/temp/`, `data/output/`, `doc/`, and `log/`.
- Added language-independent guidance for a single project entrypoint, modular stages, data lifecycle, caching, fail-fast validation, reproducibility, cross-language handoffs, and research outputs.
- Added `references/stata.md` as the first detailed implementation backend, preserving the existing Stata performance, validation, output, and coding conventions.
- Added explicit extension points for future Python, R, Julia, and mixed-language backend guidance without creating one top-level skill per language.

### Changed
- Replaced the top-level `stata-project-workflow` skill with `econ-project-workflow`.
- Generalized figure/result review guidance so it is not tied to Stata-generated figures.
- Updated `seminar-companion` routing so implementation/workflow questions across Stata, Python, R, Julia, and mixed-language projects route to `econ-project-workflow`.
- Updated README architecture and versioning rules to reflect the broader workflow layer.

### Migration
- Existing Stata projects should continue using the same folder contract and Stata conventions; those rules now live under `econ-project-workflow/references/stata.md`.
- ChatGPT installations should replace `stata-project-workflow` with the validated `econ-project-workflow` package to avoid duplicate workflow skills.
- GitHub `main` remains the source of truth.

## [0.2.1] - 2026-09-16

Maintenance and synchronization patch.

### Fixed
- Fixed invalid YAML frontmatter in `stata-project-workflow` by quoting the long trigger description so the skill passes the official validator.
- Kept the public Stata workflow generic by referring to the project-designated review benchmark and to collaborators/supervisors rather than project-specific filenames or people.

### Synchronized
- Confirmed `econ-research-design`, `causal-inference`, `econ-descriptive-analysis`, and `econ-paper-writer` are aligned between GitHub and the current ChatGPT skill set.
- Confirmed the GitHub `seminar-companion` includes method routing to causal inference, preference elicitation, descriptive analysis, Stata workflow, and paper writing; the matching validated package is used for ChatGPT-side update.
- GitHub `main` remains the source of truth.

## [0.2.0] - 2026-09-16

First formally versioned release.

### Added
- Added a comprehensive preference-elicitation reference to `econ-research-design`, covering DCE/conjoint analysis, BWS, WTP/WTA, TTO, standard gamble, health-state valuation, preference/scale heterogeneity, validity, and interpretation boundaries.
- Added explicit preference-elicitation routing to `econ-research-design`.
- Added repository-level version and maintenance metadata.

### Changed
- Clarified the intended division of labor across research design, causal inference, descriptive analysis, Stata workflow, paper writing, and seminar support.
- Began standardizing skill metadata and trigger descriptions under the current ChatGPT Skills format.

### Maintenance
- GitHub `main` is the source of truth for the maintained skill library.
- Methodological references are treated as updateable snapshots rather than a frozen canon; current guidance should be re-verified when recency matters.

## Pre-versioning

Before `v0.2.0`, the repository was developed iteratively without formal release numbers. Earlier commits remain available in Git history, but no retrospective semantic-version labels are assigned to them.
