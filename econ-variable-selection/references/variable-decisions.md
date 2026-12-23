# From a dictionary to a variable decision

## Recover the comparison before reading the column list

Write one line: *For whom, at what decision date, compare which alternatives, on what outcome scale, over what horizon?* Name the source of variation. An offer effect and the effect of participation answer different questions. If the analysis measures both, keep separate decision records. For exposure recodes (eligibility versus receipt, level versus change, binary versus intensity), identify who switches groups, who drops out and how the unit of the contrast changes.

Start from mechanisms, not a list of significant correlates. Ask what drives assignment, what drives the outcome absent treatment, what generates their measurement, and who remains observable. Propose missing variables even when there is no column for them. Do not manufacture a proxy or assume it blocks a path through its latent cause.

## Read the actual data contract

For each material source field and derived term, follow the code to the instrument or administrative rule. Record:

- unit and level, raw name and version, labels, units, coding direction, aggregation, transformation, linkage and cross-wave comparability;
- the period described, when the quantity became fixed, when it was reported, when a decision maker could know it, and the first possible anticipatory response;
- question universe, skip logic, known zeros, refusals, imputation inputs and flags, source availability versus retained extract, and consequences of complete-case selection.

A variable recorded after assignment may describe a genuinely earlier state. Check whether treatment can change recall, reporting, linkage or eligibility to be asked. A nominally lagged field can still include post-exposure months, especially after an earlier treatment or within a rolling window. Prefer a verified clean window; label a mixed one rather than silently treating it as baseline. Check the vintage of derived scores and their ingredients, not just their labels.

For a large dictionary, group exact variants by economic construct and clock. Keep the name-to-group mapping, any exceptions and a list of unreviewed groups. Do not call a search over field names a complete dictionary review. Use only the minimum authorized metadata. No private microdata, labels or notes need to go to another service.

When reviewing in batches, reconcile every source field to a reviewed row, a documented variant group or the unreviewed list. Then review **across** batches: two fields may use the same inputs, define treatment jointly, or become unsafe only in combination. Keep an explicit list of constructs still missing after the search. Do not treat an omitted column as an economic exclusion.

## Use the literature to test a proposed role

Find the closest study by variation, institution, observation unit, time window and estimand. Check the exact specification, notes, appendix and available code. Track `paper/version | exhibit | actual term and date | explicit author rationale | our interpretation | transferable here?`. Distinguish a shown coefficient from an included control, an absorbed effect, an eligibility filter and a balance diagnostic. Missing rationale stays unknown. Secondary references are leads. A citation must support the **specific timing or channel** claimed; even an accurate replication may answer a different question.

## Two passes with an explicit challenge

1. **Propose.** Give the analyst the comparison and definitions, not a target sign or significance. For each candidate state its possible roles, causal direction, reason, evidentiary basis and missing facts. Name one omitted common cause and one observation rule if plausible. State when no such claim is warranted. Do not claim blindness if earlier outputs informed the proposal.
2. **Challenge.** Ask which single changed arrow, clock, missingness mechanism or policy interaction would reverse a decision. Test that alternative against primary evidence. List disagreements as assumptions, not confidence scores. Separate an original estimate, an analyst's proposal and a researcher's decision. New evidence may justify a revision; retain the prior graph and why it changed. If no prior reason or approval is documented, leave that history unknown.

A single analyst can do both passes; label self-critique as such. The second pass is not independent replication. The user's judgment is needed for genuine trade-offs, not every field.

## Decision record

Maintain one row per **field version × contrast × design**. Roles can overlap: a prognostic variable can also modify effects; a node may be a collider on only one path. Record the action separately from the role.

`field / construction | source and clock | role and path | disposition | evidence or assumption | sample consequence | reversal check`

Use dispositions such as *defines contrast, required by design, core adjustment, optional for precision, modifier, diagnostic only, excluded for this target, unresolved*. Keep instruments, running scores, fixed effects, survey design variables, weights and clustering IDs in their actual jobs, outside indiscriminate selection. A mediator may be an informative outcome in its own right. A possible variable with no observed counterpart is a gap, not a fitted regressor.

### Example: a training offer and earnings (hypothetical)

Suppose offices prioritize low prior earnings when offering training, past earnings predict future wages and take-up can change hours. Estimate the total effect of the offer on next year's earnings among eligible workers.

| Candidate | Decision under these assumptions | What could change it? |
| --- | --- | --- |
| Earnings in a year ending before the offer was anticipated | Candidate core: closes offer ← prior earnings → future earnings. Check common support. | Under a randomized offer within strata, it may instead serve precision. If it determines offers perfectly, adjustment cannot create comparisons. |
| Prior earnings recalled only at follow-up | Earlier economic state, later measurement. Check against dated records and compare response rates. | Selective recall or follow-up can invalidate the measured proxy even if the economic state was fixed. |
| Rolling earnings through the first training month | Rebuild the pre-period; otherwise defer as baseline. | A different cohort may have a clean window. |
| Hours worked after the offer | Leave out of total-effect adjustment; study the hours response separately. | For a forecast made after hours are released they may be usable. A direct effect needs its own assumptions. |
| Employer match at follow-up | Audit selection from the full eligible frame, not an ordinary right-hand-side fix. | A complete register changes observability; verify who is still missing. |

These choices do not establish that prior earnings suffice. Unmeasured motivation could drive both targeting and earnings. Treat that graph as a competing explanation, not an inconvenience to edit out.

Workflow inspirations, not evidence of accuracy: [CausalLab-AI, role proposal](https://github.com/shrividya-subramaniam/CausalLab-AI/blob/3cb77bec4627f1d77376c0622aaf2d931fdacccb/src/causallab/agent/prompts.py#L15-L39), [LLM-DAG-Protocol, staged critique](https://github.com/Noddlesteacher/llm-dag-protocol/blob/9b6311dbd55cb924b61e9f2e8cb813976cdaed8e/prompts.py#L99-L260), [CARE-TRACE, unresolved evidence](https://github.com/Elyasirankhah/CARE_TRACE/blob/dc3b66c6946a5e3c50742552c22350fc514bad3e/src/care_trace/audit.py#L19-L55). The example and decision rules are independent syntheses.
