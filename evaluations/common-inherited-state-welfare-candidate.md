# Do both welfare paths start from the same economy?

Target: `econ-structural-research/references/dsge-solver-audit.md`, under “dsgenl：固定、估计、求解各有证据”, after the welfare approximation discussion. The entry already distinguishes transitions from steady states. Even two complete, exact transition paths can compare different inherited resources.

**Decision.** For a reform evaluated from today, record the state immediately before the first policy news. Evaluate both continuation values at that same inherited capital, debt and shock state. With heterogeneous households, use the same starting distribution and explicit welfare weights. Allow prices, choices and subsequent distributions to respond. If a reform immediately cancels debt, match debt before cancellation and account for the write-off within the reform path.

**Paired arithmetic check.** Suppose utility equals consumption and the discount factor is 0.8. An inherited stock `k` pays out once at date zero. Staying gives `2 + k` now and 2 each period thereafter. Switching gives `1.4 + k` now and 2.1 thereafter. For a perpetual flow starting next period, the present value multiplier is `0.8 / (1 - 0.8) = 4`.

- Starting both at `k = 0`, staying yields 10 and switching yields 9.8. The higher long-run flow does not cover the initial cost.
- Change only the switch path's inherited stock to 1. Its value becomes 10.8. The apparent gain of 0.8 includes a windfall, not just the reform. Starting both at 1 restores the comparison: 11 versus 10.8.

**Boundary.** A comparison across each regime's own stationary distribution answers a different question. Label it separately. For anticipated policies, matching stocks at implementation can erase genuine advance responses. This synthetic check tests accounting, not equilibrium feasibility or solver accuracy.
