# Can a complete download describe the wrong cohort?

Target: `econ-project-workflow/references/external-data-provenance.md`, “Record the acquisition”, before reconciling requested IDs with returned IDs.

Check how the request list was built. Record the date that defines eligibility and the date the provider's filter actually uses. Compare the selected IDs in both directions with a roster valid on the target date, or reconstruct that roster from dated membership changes. A complete response only checks the IDs requested. If historical membership cannot be established, leave the baseline cohort estimate unresolved.

## Synthetic check

A trade association lists plants A and B in January and B and C in December. All three operated throughout the year. Their respective changes in employment from January to December were +9, +3 and −5 workers. The directory filters on December membership even when asked for January observations. It returns both endpoints for every requested plant.

- For the mean change per January member, the request misses A and adds C despite matching the roster size. Retrieve A's observations and use A and B: (9 + 3) / 2 = +6 workers.
- Change only the target to December members. The same download now answers the question: (3 − 5) / 2 = −1 worker. Restricting to continuous members would answer neither question.

The sign reversal illustrates a change of population, not a general direction of bias. Establishing membership does not recover missing outcomes.
