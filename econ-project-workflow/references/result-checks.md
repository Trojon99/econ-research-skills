# Verify changed results and protect restricted outputs

## Build a trace, not a list of numbers

Keep the claim register in the authorized project, separate from the learning ledger. Start with the most consequential disputed claim. Trace the claim to a named contrast in the frozen machine output, upstream model, actual record keys, data and code version, then enumerate its uses in tables, source text, captions, appendix, responses, slides and notes. Record the input and output identifier of each transformation. Include omitted and unresolved checks. List changes, affected locations and the needed action: refit, recompute a contrast, regenerate an exhibit, revise meaning, or check display only.

A usable source row records its locator, units, sign convention, numerator and denominator, risk set, clock, weight, variance method, clustering, sample-key reference, model specification, fit version, inputs, derived formulas and every reported interval endpoint. Pin the source row, not its line number. If a change affects a transformation, recompute its dependent rows and inherit the upstream revision identifier. Traverse downstream dependencies in order. A matching N, rounded coefficient or filename does not clear a changed sample. A changed PDF timestamp with unchanged inputs and display does not require refitting.

### Optional plain-text checks

Use [claim_check.py](../scripts/claim_check.py) on approved local text only. Inspect the file list before running. Example dry-run inputs for a deliberately synthetic number (one use per location):

```json
{"gap":{"version":"demo1","target":"Y, A minus B, year 1","unit":"pp","sample":"keys-a","inference":"cluster-region","values":{"b":"-2.315","lo":"-3.8","hi":"-0.83"}}}
```

```json
{"abstract-gap":{"file":"paper.md","row":"gap","field":"b","digits":2,"prefix":"Illustrative gap: ","suffix":" pp."}}
```

In this example the exact text is `Illustrative gap: -2.32 pp.`. Specify a unique, meaningful prefix and a suffix including the unit or a verified delimiter. The rows object accepts extra provenance fields; include them. Each `values` entry is a finite decimal **string**, already in the display unit. Recompute conversions independently (e.g., share difference versus percent change relative to a nonzero baseline). Check magnitude, direction words, bounds, stars and sign manually. Keep full precision; the checker rounds once to fixed decimals, nearest with ties away from zero. For other conventions verify separately. Register estimates, lower and upper limits individually.

Register each **resolved file and exact prefix** under one use ID only. Both `freeze` and `check` reject duplicate locations as malformed, even if the paths are aliases or the rows, fields or suffixes differ. Hard links and case aliases count as one file where the filesystem provides a usable file identity. Distinct prefixes in one file and the same prefix in different files are valid.

- In the workflow bundle use `python3 scripts/claim_check.py freeze ROWS.json USES.json` through `terminal`. Use a trusted local directory for ROWS and non-hidden, regular `.md`, `.tex`, `.csv` or `.txt` files beneath it. Supply relative paths without a root, drive or `..` component under either host or Windows path rules. After an independent source-row and display check, save the successful JSON output as a new protected BOOK. Never overwrite the old baseline with current data to make a mismatch disappear.
- On change, run `python3 scripts/claim_check.py check ROWS.json BOOK.json`. A nonempty result reports affected use IDs (exit 1); malformed inputs fail separately (exit 2). Each BOOK pin must be a string of exactly 64 lowercase hexadecimal characters (SHA-256). A valid but mismatched pin reports `source`. Review source flags even if the displayed text still matches. Correct downstream items and separately approve the next baseline. Preserve the old register and log newly added, relocated or retired uses.
- The check pins each supplied row and locator. It neither discovers missing registrations nor reads an underlying regression, formula graph or rendered PDF. A duplicated claim elsewhere can go undetected. Compare the expected exhibit inventory to the register in both directions and inspect renders. On a copy, reverse a sign, change keys without changing N and perturb one interval endpoint. Each affected use should be flagged; changing an unrelated row should not affect it.

## Before release

Classify each item as internal only, verifiable by an authorized reviewer in a permitted environment, cleared for this release, or pending. Identify the controlling agreement, release channel and approval record. No universal cell threshold substitutes for the provider's rules. Check both the item and the combined release, including earlier versions: counts, complements, margins, small effective groups, weighted and unweighted outputs, denominators, extreme values and geographic or time linkage. Check underlying plot data, interactive filters and tooltips, hover text, cached notebooks, logs, paths, metadata, archives and example extracts. Keep restricted material inside the permitted environment. If unclear, hold the affected output for review; where authorized provide code and access instructions instead.

### Value-free complementary suppression screen

For exact published sums (including differences across tables or releases), write each known equality after moving known cells to the right. Retain only coefficients on unknown cells. Use opaque IDs, consistent units and the **same underlying cells** across equations. List every unknown, including protected and secondary suppressions. Do not include amounts, names or raw records. For example, if the sums a+b, b+c and a+c are all known, combining the first and third and subtracting the second isolates twice a. A single withheld cell whose complement and total are public is similarly exposed.

```json
{"hidden":["a","b","c"],"equations":[{"a":1,"b":1},{"b":1,"c":1},{"a":1,"c":1}]}
```

Use `python3 scripts/disclosure_check.py MAP.json` through `terminal`. The [screen](../scripts/disclosure_check.py) flags individually determined coordinates by exact row reduction (exit 1). It assumes consistent equalities with known right-hand sides, 1–80 hidden labels, 1–160 equations and nonzero integer coefficients of absolute value at most 10,000. Do not split a larger system and declare it safe. Rounded values, unknown denominators, noise, inequalities, nonnegativity, integer and external-information constraints require separate review. No flag means only that exact real linear equalities supplied do not isolate a listed coordinate. It is never clearance. Withhold, aggregate or apply authorized primary and complementary suppression; recheck all combined outputs under the actual release rules.
