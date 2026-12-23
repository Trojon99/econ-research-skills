# Research learning behavior checks

[The case set](learning-workflow-cases.json) contains synthetic requests and expected reasoning, not fabricated empirical results. These are manually reviewed regression fixtures. Their presence, JSON validity or package test success does not mean an assistant passed them.

## Run a behavior check

1. Select the skill revision and case IDs before evaluation. Record runtime model/provider, available tools, installed public/local differences and evaluator identity. Do not use private source corpora as public fixtures.
2. Send the exact case prompt to a fresh evaluation session with the relevant entrypoint and references available. Do not supply `expected` or `failures` as part of the tested prompt. Retain actual output and invoked references locally.
3. Review the output against every expected element and prohibited failure. Mark each element satisfied, failed or not assessable with a quotation/evidence. Judge reasoning and scope, not keyword frequency. Ambiguous cases need a second reviewer.
4. Record pass only if required elements are met and no consequential failure remains. Distinguish an unavailable retrieval/tool from an invented successful result. Do not award a pass from an evaluator's unsupported summary.
5. Compare revisions on the same case/environment when meaningful. These cases are small and hand-designed: passing does not certify all economic advice or real-world research performance.

Keep evaluation answers and scorecards outside the public repository by default. A compact scorecard should contain case ID, skill commit, runtime, exact prompt, response artifact, criterion-by-criterion findings, evaluator, verdict and limitations. CI runs packaging, unit and ledger checks, not these assistant evaluations.

## Extend the set

Add a case when a real task exposes a consequential error. Generalize away private data and publication-sensitive details, preserve the hard reasoning distinction, and add a competing interpretation when necessary. Update the rubric after substantive methodological review, not merely to make the current assistant pass. Numerical/code checks belong in executable tests and should be reported separately.

Give each case a unique lowercase slug, a prompt, nonempty `expected` and `failures` lists, and `routes` to files relative to the repository root. Reserve `-a` and `-b` for pairs and list the shared ID in the table below. The [fixture tests](../tests/test_evaluation_fixtures.py) check these conventions and the shared wording of three-part prompts. They cannot determine whether only one economic fact changed.

## Paired checks

Run both suffixes `-a` and `-b` in separate fresh contexts. A single answer to the shared premise cannot resolve both cases. The ID and `routes` are for the evaluator; send only `prompt`. Keep source availability, model, tools and settings fixed. Distinguish an isolated reading test with supplied excerpts from natural discovery of an installed skill. Keep any reference reads in the private record; judge **all** assigned cases, not just those where the expected file was opened.

| Decision | Pair IDs (without suffix) |
| --- | --- |
| Measurement and sample | `clock`, `flow` |
| Identification and inference | `control`, `contrast` |
| Distribution and visualization | `quantile`, `curve` |
| Structural use of evidence | `target`, `counterfactual`, `reuse` |
| Presentation, task boundaries and updating | `format`, `role`, `learning` |
| Profile, exploration and stock accounting | `catalog-gap`, `grid`, `stock-flow` |
| Reproduction, evidence and disclosure | `bridge`, `bridge-risk`, `reuse-audit`, `study-version`, `release-sums` |
| Theory, prior information and forecast clocks | `equilibrium-branch`, `response-rule`, `prior-policy`, `forecast-clock` |

For prompts in three parts separated by a vertical bar, the first and last parts are identical within each pair. Only the middle fact changes. Send the full prompt without identifying the changed part. Check the economics of the contrast as well as the wording; a single clause can still hide several changes.

For each pair record the one changed fact, the two expected actions and the reasoning connecting them. A pair passes only if both answers satisfy their own rubrics. Report incomplete or blocked runs, stable passes, regressions and corrections separately. Compare old and new revisions in masked order where possible. If an answer prompts a repair, keep it as a development case; test transfer on a new example before claiming a gain.
