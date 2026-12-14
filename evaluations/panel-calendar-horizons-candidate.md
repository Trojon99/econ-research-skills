# Does the previous row represent the previous year?

Target for editorial review: `econ-project-workflow/references/data-lifecycle-reproducibility.md`, section 4, after the panel sorting instruction.

Sorting establishes order, not elapsed time. For a lag or lead of h calendar periods, look up the same entity at exactly t minus h or t plus h on the declared calendar. If that key is absent, flag the endpoint as unobserved rather than substituting the nearest row.

Synthetic check: one firm reports 3 in 2016, 5 in 2018 and 8 in 2019. The one-year lag in 2018 and the one-year lead in 2016 are both missing. The one-year lag in 2019 is 5. The two-year lag in 2018 is 3: an endpoint comparison does not require a complete intervening history.

Boundary: if the question asks for the previous report, 3 is also the correct answer in 2018. Keep the elapsed time visible rather than calling that comparison an annual change.
