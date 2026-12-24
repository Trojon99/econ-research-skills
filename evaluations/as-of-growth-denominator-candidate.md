# Can a stale denominator reverse the sign of growth?

Target: `econ-project-workflow/references/external-data-provenance.md`, “Public indicators: what was measured, and when was it known?” (after the table).

For growth as reported by a given cutoff, reconstruct the series as of that cutoff **before** taking lags. Trace both endpoints to the values then in force and check that they share a comparable basis. A panel that stores each period's first print can pass every release-date check yet retain a superseded denominator.

**Synthetic check.** An index first shows 100 for March. By the April release the publisher has rescaled March to 80 and reports April at 84. Did the index fall? The first-print splice gives 84/100 − 1 = −16%, but the April snapshot gives 84/80 − 1 = +5%. The splice measures neither comparable growth nor a revision to March alone.

**Boundary.** If the April update lists only changed records and March remains valid at 100 on the same scale, −16% is correct. A common information cutoff does not require a common file or publication timestamp. If March's status or scale cannot be established, leave that growth rate unresolved. To measure a revision instead, compare March with March across releases and account for any scale change.
