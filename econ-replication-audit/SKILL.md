---
name: econ-replication-audit
description: Use when replicating a paper or reconciling results.
version: 0.1.0
author: Panfeng Hu (Trojon99), Hermes Agent
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [economics, replication, reconciliation, reproducibility]
    related_skills: [econ-project-workflow, econ-descriptive-analysis, causal-inference]
---

# Replicate a result and explain the difference

## When to use

For “复现这篇论文”, an unexpected discrepancy with a benchmark, an independent reconstruction or a replication package audit. Start with the requested exhibit, not the whole archive unless asked. A redraw from verified rows is a different task. A matching coefficient alone settles neither identification nor external validity.

## Separate the records

Keep a compact row per exhibit and contrast. Start with the paper version, page/table/panel, signed direction, units, estimate, rounding, SE or interval, N and any known fit details. Give the quoted value its own column. Add run ID, track, status, output locator, observed value, discrepancy, first divergent step and remaining gap. Preserve rejected explanations. Never fill a run column from the paper or a cached output.

| Track | Evidence required | What success establishes |
| --- | --- | --- |
| Inventory | input and code versions, rights, expected outputs, correspondence with text | availability or a precise blocker |
| As supplied | inspected original entry point, pristine inputs and fresh outputs, log and environment | what the original package produced in this environment |
| Repaired | copied tree, smallest reviewed patch, before/after logs | what runs with that specific repair |
| Independent | construction from definitions, own program and checks | agreement under the reconstructed interpretation |
| Extension | explicit change in object, period, design or data | evidence for the new question |

## Procedure

1. Preserve the original archive, record a digest and inspect its contents and entry point before execution. Check access rights and output clearance. Reject unsafe paths, links, unexpected network or credential requests and destructive commands. Review dependencies and generated code. Run only authorized code with isolation appropriate to the material, no private mounts or unsolicited installs. If safe isolation or an input is missing, stop that track and record the smallest unblocker. Use `econ-project-workflow` for environment, protected data and rerun checks.
2. Pin the actual software and packages loaded, runtime settings, commands and order, seeds, threads, data vintage and transformations. Start in a fresh output area. Check exit status, warnings, convergence, output creation and the exact expected rows in both directions. A stale table surviving a failed run is not evidence. Record unavailable, failed, produced, or not attempted separately from the comparison verdict.
3. Agree on the comparison unit and precision before comparing. For printed results check the original rounding convention and units. For full precision report signed and absolute differences and a justified tolerance, including an absolute floor near zero. For simulation, try common draws, then estimate run-to-run uncertainty under independent seeds. Do not enlarge tolerance after seeing a mismatch. Record whether the coefficient, uncertainty, sample and interpretation match separately.
4. Locate the first difference. Walk through raw vintages → joins and unmatched rows → eligibility and clocks → recodes → realized estimation keys → outcome and design columns → weights and identifying variation → fitted contrast → variance → display. At each step compare ordered keys or their keyed intersection, not just counts. Check left-only and right-only exclusions by period and group. Recompute common-sample estimates with each weighting convention; this is a diagnostic, not a new main sample. For a second language compare intercept, absorption, dropped singletons, normalization, degrees of freedom and finite-cluster corrections before blaming the software.
5. If feasible, compare both orders of changes below. For a one-cell request, stop once the material discrepancy is located or the missing evidence is named. If a substantive change is needed, propose it as a separate branch. Report the reproduced portion, residual discrepancy, and what would distinguish rival explanations.

## When data and specification both change

Define D0/D1 as the original and alternative data construction and S0/S1 as the original and alternative specifications. Freeze which axis owns restrictions, recoding, weights and time alignment. Keep the target, horizon, comparison population, sign and scale comparable. If a field is unavailable or one cell measures a different risk set, mark that explicitly. Leave unobserved cells empty. A new estimand is an extension, not an estimate of the old contrast.

For estimates b00, b10, b01 and b11, compare data at S0 (b10−b00) and S1 (b11−b01), and specifications at D0 (b01−b00) and D1 (b11−b10). The difference between the two data contrasts equals that between the two specification contrasts. A nonzero interaction means the allocation depends on order. Even zero interaction is not causal attribution. When changes share observations, use the joint covariance or refit the whole comparison within valid common resamples if inference is needed. Do not treat the four cells as independent by default.

## Verification and limits

Optional arithmetic only: in this bundle run `python3 scripts/bridge.py templates/bridge-example.json` using `terminal`. The [synthetic example](templates/bridge-example.json) gives total 8 and interaction 3, not a paper result. Replace the example with a separate private JSON object. Keys are a subset of D0S0, D1S0, D0S1, D1S1. Supply a finite value for `rerun`, `repaired` or `quoted`, null for `blocked` or `failed`. Include target ID, unit and a traceable source for each. A fresh independent run may use `rerun` with its track recorded at the source. Record the repair with `repaired` even if the printed result matches.

The [calculator](scripts/bridge.py) keeps statuses visible and excludes quotes from arithmetic. It reports `total` (D1S1 − D0S0) whenever both endpoints are `rerun` or `repaired` with the same target and unit, even if either or both intermediate cells are missing. Otherwise it omits `total`. Unavailable single-axis contrasts are null. Unless all four are available, `complete` is false and `interaction` is null. Nonfinite estimates or contrasts are rejected.

Check `complete`, not just the exit code. The calculator trusts declared comparability and run evidence, does not open the cited files or estimate anything, and cannot certify a reproduction. Report both the original and repaired outcome. An unresolved discrepancy is not a finding of error or misconduct.
