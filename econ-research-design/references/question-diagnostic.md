# Economics Question Diagnostic

Use this reference to clarify and stress-test an economics research question. Apply judgment rather than a mechanical score.

## Separate the Objects

Keep these elements distinct:

- **Topic:** the broad subject area.
- **Research question:** the uncertainty whose answer could change an economic belief.
- **Economic object:** an estimand, mechanism, parameter, theoretical proposition, counterfactual, equilibrium response, or welfare object.
- **Evidence strategy:** the data, variation, measurement, proof, model moments, or institutional comparison that could answer the question.
- **Contribution:** the change in knowledge relative to the closest work.
- **Paper plan:** the later execution and exposition of the project.

Do not repair a weak research question by making the title or prose more impressive.

## Diagnose by Entry Point

### Broad topic

Identify:

- the relevant agents and their choices;
- incentives, constraints, information, beliefs, or frictions;
- the uncertain relationship or counterfactual;
- the economic consequence of learning the answer;
- at least one plausible rival explanation.

Turn the topic into a tension, not a category. Ask what reasonable economists could currently disagree about.

For a household budget-shock story, use this order:

1. Fix the population before the event and name the affected person, payer and decision-maker. Trace gross charges → liability after insurance → cash paid or debt retained → who bears it. A dependent's coverage under a parent's plan identifies neither the payer nor a transfer.
2. Test the financial exposure before the downstream outcome. For a coverage waiver, check whether comparable patients actually faced different liabilities, how often, and by how much. Illness itself can disrupt study or earnings even with no bill; a pandemic date does not separate these paths. If liabilities do not differ materially, drop the proposed financial shock, not the broader question.
3. Decide whether a payment is the outcome or evidence about a larger choice. The same fall in parental tuition payments can reflect a grant, student borrowing, or fewer terms enrolled. Name the observation that distinguishes these; without it report the payment difference, not a loss of education. Do not splice a parent's health–financing association and a household bill–tuition association from different samples into a student-level causal chain.

### Available data

Inventory units, time span, geography, variables, measurement quality, linkages, missingness, selection, and plausible variation. Ask what belief this data can update better than existing evidence. Reject questions created only because a regression is possible.

### Literature or gap

Establish what the closest papers ask, identify, model, and conclude. Classify the proposed unresolved issue as theoretical, measurement-based, identification-based, mechanism-based, boundary-condition-based, distributional, welfare-based, external-validity-based, or policy/counterfactual-based.

Do not equate an unsearched margin with a gap or a gap with an important question.

If the contribution is to relax an assumption, point to a close paper that actually uses it and explain why it was defensible there. What changed in the proposed setting or data? Trace the replacement design far enough to see whether the same restriction returns elsewhere. For example, observing nonparticipants’ outcomes may remove the need to impute those outcomes; if linkage still requires participation, the missing comparison has not been recovered. Distinguish a restriction removed from one shifted to a different step. Adapted from the [assumption audit and common misuses](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/idea-evaluator/references/paradigm-first-principles.md).

When extending a participation-level result to an entry story, test the proposed interpretation in this order:

1. Give a counterexample in which the published stock changes without the claimed flow: fewer entrants can lower full-time enrollment even if no incumbent exits. Check the closest paper's mechanism discussion before calling an entry route new.
2. Compare the entrant's options with the outside option. If a benefit is now available both inside and outside college, greater need for the benefit alone does not predict more entry. Identify what specifically makes attendance feasible (for example, the ability to undertake a lighter load without risking a coverage interruption), and acknowledge the competing loss of an incentive to enroll full-time.
3. Put people who have never participated in the denominator and measure subgroup status before entry. Report any first entry, then mutually exclusive entry types on the same denominator. A rise in one type can reflect substitution; a rise in a subgroup's share of entrants can reflect fewer entrants from another group. If prior history is unknown, call the outcome an observed transition into participation, not first entry.

### Policy or institution

Define the rule, affected agents, timing, treatment or threshold, behavioral margins, comparison, anticipation, spillovers, equilibrium response, and welfare relevance. Separate institutional detail that provides identification from detail that provides economic content.

### Piloting institutional insurance rules and education choices

1. **Date the decision, not just the policy.** Read the historical catalog and implementation notice against application, deposit, registration and add/drop deadlines. A rule announced after matriculation can affect renewal or course load, not the initial acceptance already made. A public notice does not establish that every applicant knew the price.
2. **Find whom the rule binds.** Separate existing coverage accepted on campus, existing coverage rejected, and no coverage. Trace default enrollment → waiver decision → bill after aid → replacement coverage. Removing a default can relieve a bill for one student and remove convenient coverage for another. Residence is not a provider network; potential public-insurance eligibility is not enrollment or realized savings.
3. **Choose the denominator for the decision.** For offer acceptance use matriculants/admitted; for destinations use arrivals from an origin divided by all arrivals from that origin in a stated choice set. Inspect applications and offers separately. Recompute destination shares with a plausible alternative set of schools: sensitivity delimits the claim, and neither share reveals which offers one student held.
4. **Check credits with headcounts before calling a response.** Extract historical fact-book counts in the bins immediately below and above the insurance cutoff; retain original bin edges and skip noncomparable years. Compare the first exposed term with an earlier same-season change, a comparison school and a nearby cutoff; flag coincident tuition and aid thresholds. Show both counts beside each share: full-time share can rise while full-time headcount falls. Grouped loads are not exact-credit bunching, and repeated enrollment stocks do not identify students switching status.
5. **Specify the missing link that would change the verdict.** For registration-cost claims, look for pre-reform insurance/waiver status linked to net bills, next-term registration and credits earned for the same baseline cohort. Do not select on successful switching after reform. A historical institutional match supports a data inquiry, not a claim of researcher access.

### Evidence-grounded policy-design review

Use a compact material packet when institutional facts are the bottleneck: the current question and target population; policy documents and versions; eligibility, application, screening and take-up rules; announcement-to-delivery timeline; data dictionary, coverage and missingness; closest read papers; existing exploratory results and unsettled decisions. Incomplete materials are a reason for targeted retrieval, not a blanket prohibition on descriptive or exploratory analysis.

Maintain a claim-to-evidence record with the claim, source locator, jurisdiction/period/version, status (verified fact, secondary report, inference or unknown), design consequence, and next check. A legal rule verifies formal eligibility, not actual implementation. Separate eligibility, application, assignment, receipt and dose rather than silently treating them as the same exposure.

For each consequential uncertainty, connect the fact to the affected estimand or comparison, strongest rival explanation, discriminating evidence, and feasible next action. Retrieve checkable facts before asking the user; retain the parent skill's conversational pacing rather than mechanically asking several questions every turn. Return to the underlying rule when variable or timing choices reveal a gap. Do not invent missing thresholds or move policy dates just to improve pretrend diagnostics.

When a second reviewer is useful, give it the same evidence packet and a concrete proposition to challenge. Reconcile disagreements by evidence and assumptions, not model votes or repeated agreement. Record what can be retained, what requires evidence, and what should be rejected. For referee comments, map each concern to its substantive problem, required evidence, feasible analysis, manuscript change and remaining limitation before drafting a response; not every objection is repaired by more regressions.

Keep simulation checks separate from institutional validation: executing code on mock data with stipulated effects tests behavior under that data-generating process, not the real policy's identification or effects. Benchmark agreement with a published reference design is not proof that the design is uniquely valid. Do not substitute simulated results for unavailable observations or revise real estimates to match a theoretical sign.

Source scope: the policy-material and iterative-review workflow is adapted from the two source-grounded teaching articles [policy background](https://mp.weixin.qq.com/s/w33YrnQSgddRbLrzmvEEQg) and [AI review](https://mp.weixin.qq.com/s/i2ZYQ348FnwDKEu3Ec00JA); they are workflow suggestions, not tested performance guarantees. The mock-data and reference-design distinction was checked against [InterveneBench v1](https://arxiv.org/html/2603.15542v1), §4.2, Appendix A.2 and Limitations; its experiments were not independently reproduced. No mandatory multi-agent architecture or fixed mentor persona is prescribed.

### Audit the interpretation as well as the specification search

When prompts express a preferred result, distinguish a changed estimate from a changed verdict. For a consequential claim, save the prompt/version and the full attempted-specification record, then give a reviewer the same frozen results (estimands, intervals, and counterevidence) without the preferred narrative. Record the criterion linking those results to the claim and whether it changed or disappeared across readings. Label a criterion devised after seeing the data as post hoc. Disagreement with fixed results diagnoses interpretive sensitivity, not a new estimate or independent replication. Keep broad exploration available; do not promote the smallest p-value or a count of agreeing agent runs to confirmatory evidence. [Alizadeh et al., confirmatory-prompt experiment](https://arxiv.org/html/2606.11456v1); [Asher et al., four-paper prompt experiment](https://github.com/janetmalzahn/llm-phacking). The frozen-table review is an application, not their tested intervention.

## Documentation-first data feasibility

Use this recipe after the parent skill's bounded screening procedure. It is a design assessment, not permission to download microdata or initiate access applications.

### Gate order and evidence to retain

1. **Population and policy calendar.** Extract cohort birth years, sample-entry conditions, interview years and administrative follow-up. Calculate age ranges with a tool, labeling year-end ages separately from age at policy implementation; otherwise a cohort can be wrongly declared wholly ineligible during a year. Check both eligibility at onset and duration of post-policy exposure. Distinguish an entry cohort from all people currently at risk.
2. **Outcome observability.** Read the historical questionnaire and codebook, not only the survey overview. Record variable/question ID, universe, wording, reference period, skip rules and missing-value categories. Map interview frequency, reference frequency and released record frequency separately. An annual file can contain monthly histories, and multiple interview rounds can still contain only point-in-time states. Inspect derived-date algorithms: a year-end label may select an earlier valid interview rather than measure the exact endpoint. Never recode age-inapplicable responses as negative outcomes.
3. **Path reconstruction.** Check whether the source enumerates repeated spells and within-institution interruptions. First-entry and last-attendance dates do not certify uninterrupted participation between them; leaving an institution can be a transfer. Do not fill gaps to manufacture a path. Separate enrollment, intensity, credits, degrees and event histories before assessing improvement over the baseline.
4. **Exposure and predetermined covariates.** Independently inspect each policy-relevant wave. A newly introduced current-coverage question cannot establish comparable pre-policy coverage; an earlier 'any time in the past two years' item measures another object. Verify physical and mental health separately, using actual measurement dates rather than wave labels to establish temporal ordering. Stop downstream heterogeneity claims when the baseline is not established.
5. **Counterfactual leverage.** State exactly which rival explanation improved data could discriminate: lifecycle, family background, group-specific shocks, event selection or missing outcomes. More pre-periods or finer outcomes do not themselves establish parallel trends. Do not use external coverage trends as validation of the primary sample's education counterfactual or mediation channel.
6. **Access before linkage promises.** Inspect the actual product and historical file tiers. Public tables or an online analysis interface are not necessarily downloadable person-level files; institution-level and person-level transcript releases may differ. Distinguish public state identifiers from restricted fine geography rather than assuming all geographic designs require restricted access. For proposed linkage, require a real access route, permitted matching identifiers and authorization; mark cost, institutional eligibility and timing unknown when not verified. Do not apply, register or accept terms as part of screening alone.

### Education–health survey screening and historical acquisition handoff

1. **Choose the trend object before selecting files.** For calendar-time population trends, evaluate repeated cross-sections without requiring the same respondents; do not substitute an age gradient or balanced survivor panel. Keep raw population trends distinct from fixed-age or age-standardized trends so population aging is not mislabeled as within-age deterioration.
2. **Separate education constructs in the comparison table.** Give attained education, current enrollment, enrolled level/credential and full-/part-time intensity separate columns. Inspect whether education is updated or fixed at panel entry. Treat a single-choice employment category of “student” as a primary-status proxy, not complete enrollment: working students can select employment. Do not infer college enrollment from “some college,” age, or high-school completion plus generic enrollment; these can include leavers or vocational students. Check age-restricted enrollment questions before recommending a survey for all college ages.
3. **Separate health constructs before ranking.** Distinguish overall self-rated health, subjective physical-health days, functional limitations, objective measurements, symptom screens and clinical diagnoses. Do not relabel overall health as purely physical health, cognitive difficulty as mental illness, or a combined depression/anxiety yes/no item as separate diagnosed disorders. Record scale changes and officially provided bridging methods rather than silently joining scores.
4. **Build a panel × wave × actual measurement-date matrix.** Select waves where the joint education/health objects exist, not every file bearing a panel label. Search both core files and topical/supplementary questionnaires before declaring an item absent. Separate panel-entry year, interview date and question reference period. Mark document date conflicts for resolution using rotation groups and microdata rather than choosing the convenient date. Treat a separate supplement's mode, universe, timing, linkage and weights as a new comparability gate. Keep sparse observations sparse; do not carry a health response into unmeasured years merely to draw annual curves.
5. **Audit joint observability, not two independent variable lists.** For an event-between-interviews design, sketch one person's timeline: a verified enrolled level and baseline resource measured before the event → a dated event between interviews → a later eligible student-status or updated degree observation. Distinguish a medical event date from its annual recall interview, a final-round bank balance from pre-event assets, and a degree copied from first interview from a newly attained degree. Check release tier as well as questionnaire wording; collecting an item does not mean it is in the public file. If only status at the next interview is observed, retain that narrower endpoint without calling it a dated exit. Before pooling, verify wording, skips, proxy responses and age eligibility at both ends. In a feasibility pilot, report the denominator at baseline and the intersection count of dated qualifying events with a classifiable follow-up by grouping variable, not all events in the survey. Use different surveys for complementary margins when useful, naming the common link they do not observe.
6. **When asked for a download handoff, specify the minimal file bundle.** List exact panel/wave targets, paired core and topical files, dictionaries/questionnaires, fixed-width layouts or official input programs, applicable weight/design files and revision notices. Keep optional extensions explicit; do not let a receiving agent interpret “historical data” as all panels and waves. Begin the prompt with local inventory and reuse of verified originals, not re-download by default. Separate official raw files from derived analysis caches and preserve prior versions when a corrected release exists.
7. **Define acquisition acceptance separately from analysis.** Require a rerunnable downloader, source landing and resolved URLs, byte sizes, timestamps, file hashes, archive integrity checks and format/identity probes. Distinguish a local hash from verification against an official checksum. For fixed-width files, a small record/layout check is sufficient at the acquisition stage; do not require full import or harmonization unless authorized. Report each target as existing_verified, downloaded_verified or blocked, with document coverage and unresolved version issues. The handoff should end with verified acquisition and a variable index, not estimation or a promised empirical conclusion.

### Efficient retrieval and stop rules

- Save source identifiers and precise locators while reading, before prose synthesis. Use targeted searches within retrieved documents to inspect decisive sections; do not repeatedly print whole questionnaires or deepen candidates whose substantive gate already failed.
- Check that retrieval actually includes the required section, not merely a title, navigation or a truncated beginning. Label search excerpts as excerpts and unresolved jump logic as unknown; retrieval failure does not prove variable absence. Preserve the distinction between attempted download, obtained text and substantively reviewed passage.
- For a candidate that fails age, calendar or access first, stop the remaining exhaustive variable inventory. For a candidate blocked by incomplete documentation, return a conditional verdict rather than either upgrading it or declaring substantive failure.
- In documentation-only work, enumerate the future microdata checks without inventing results: unique people and events by policy age, period, risk set and exposure; unknown exposure/outcomes; pre-outcome health counts; follow-up and administrative censoring; linkage success; weighting and assignment-level inference. Total survey size cannot answer these questions.

### Decision packet and verification

Keep the report short enough to choose an action. Deliver a recommendation-first memo; a CSV of every screened candidate including versions, population, education object, health timing, exposure, comparison, access, gains/losses and disposition; a source ledger with actual reading scope; and a checks/unknowns record. Separate route labels from recommendation labels so 'same policy' cannot be confused with 'pilot recommended'.

Before delivery, parse the CSVs to verify unique IDs, the actual candidate/deep-check counts, required fields and all source references. Validate locators against inspected passages: a known variable ID is preferable to an unverified page number. File hashes and citation-ID validation establish artifact integrity and traceability, not full-text review, usable sample support or causal validity. End after the agreed shortlist; no ideal candidate is a legitimate outcome, not a reason to expand the search indefinitely.

## Apply the Question Gate

Test the connected argument:

1. **Importance:** Would an answer change theory, measurement, policy, welfare, market design, or interpretation?
2. **Precision:** Does the question identify agents, setting, object, and uncertainty?
3. **Evidence leverage:** Could feasible evidence move beliefs rather than merely describe the setting?
4. **Identification or discipline:** Can the comparison, assumptions, proof, or model discipline be explained and audited?
5. **Rival explanations:** Can at least two plausible mechanisms or interpretations compete?
6. **Falsifiability:** Would some result weaken or kill the favored interpretation?
7. **Literature position:** Is the difference from the closest work substantive and verified?
8. **Feasibility:** Can a cheap pilot resolve the largest uncertainty?
9. **Audience:** Is there a group of economists for whom the answer matters?

Before treating two mechanisms as rivals, ask whether they can operate together. A subsidy could raise enrollment through lower prices and reduce it through crowding; a near-zero net change does not distinguish weak channels from offsetting ones. Name an outcome or comparison on which the mechanisms predict different patterns (for example, applications versus admission conditional on applying), and state what else could move it, including changes in who applies. If the available data contain only the shared net outcome, report that the channels cannot be separated; do not rank them by fit to that outcome. Adapted from [Hypothesis Quality Criteria, Distinguishability](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/writing-and-review/hypothesis-generation/references/hypothesis_quality_criteria.md#L156-L163).

Apply the same objection to both signs. Suppose children who watch a particular educational program are more curious as adults. If their prior curiosity and the unusual content of the program make this a poor test of whether passive television dulls curiosity, those objections also apply if viewers turn out *less* curious. Ask what comparison would remove the objection, or narrow the claim to the association actually measured. This symmetry concerns the design, not a requirement that positive and negative estimates carry equal statistical information. See Huntington-Klein, [The Effect, §2.1, note 20 and §2.4](https://theeffectbook.net/ch-ResearchQuestions.html).

## Match the Economic Design

For reduced-form work, define the treatment or exposure, outcome, unit, timing, estimand, source of variation, identifying assumptions, threats, and interpretation of a null result.

For structural work, define agents, states, choices, primitives, equilibrium concept, data moments, identification of primitives, counterfactual, and welfare object. Require a reason the counterfactual or equilibrium logic cannot be answered by reduced-form evidence alone.

For theory work, define the economic tension, primitives, mechanism, benchmark, proposition, comparative static, empirical implication, and what the model explains that an existing model does not.

For measurement work, define the latent construct, why existing measures fail, validation target, decision affected by measurement error, and whether a new measure changes an economic conclusion.

## Apply Kill Rules

Park or reformulate an idea when:

- the contribution is only a new country, dataset, variable, method, or policy episode;
- the method is clearer than the economic problem;
- no meaningful economic object can be stated;
- no evidence, variation, model moment, or proof can adjudicate the question;
- every possible result would be narrated as confirming the idea;
- the causal claim requires assumptions the design cannot defend;
- a structural model lacks a necessary counterfactual, welfare object, or equilibrium rationale;
- the closest literature already answers the same question with comparable evidence;
- the result matters only if its sign or significance is favorable;
- the likely audience would view the result as descriptive and description is not itself consequential.

Name a repair when possible. Prefer the cheapest test that could cause the user to abandon or substantially revise the idea.
