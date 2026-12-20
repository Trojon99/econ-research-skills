# Is the policy solution accurate to the same order as the welfare comparison?

Target: `econ-structural-research/references/dsge-solver-audit.md`, “dsgenl：固定、估计、求解各有证据”. That passage already requires every delivery to record the approximation order (“近似阶数”) and notes that a linear or log-linear solution around the deterministic steady state is not a global nonlinear solution. This candidate narrows the requirement to one decision: whether the recorded order is high enough for the object being compared.

**Proposed rule.** When ranking policies or regimes by expected welfare, or when reporting risk premia, match the accuracy of the policy solution to the order of the evaluated object. A welfare measure accurate to second order in shock size generally needs a second-order solution for the endogenous variables. Plugging a first-order (certainty-equivalent) solution into a nonlinear utility or loss function omits second-order terms of the same size as the policy differences being ranked, so the ranking can reverse. Report the approximation order used for both the solution and the welfare or premium calculation.

**Synthetic check (not from any paper; computed exactly with rational arithmetic).** Let `u(C) = C − (C − 1)²` and let the shock `e` take the values `−0.1` and `0.1` with equal probability. Policy A has the exact decision rule `C = 1 + e − 2e²`; policy B has `C = 1 + 1.5e`.

- Using A's first-order rule `C = 1 + e` gives `E[u] = 0.99`, which exceeds B's `0.9775`, so A appears preferable.
- A's exact rule gives `E[u] = 0.9696` (a consistent second-order expansion gives `0.97`), below B's `0.9775`, so B is preferable.

The reversal arises because `u′(1) = 1 ≠ 0`: the mean shift `E[−2e²] = −0.02` from A's second-order term enters welfare at first order in C, at the same order as the variance terms.

**Boundary and counterexample.**

- If the linear welfare term vanishes at the expansion point, for example a bliss point or an efficient steady state, a first-order solution can be enough for second-order welfare. With `u(C) = −(C − 1)²` in the same example, A's first-order rule gives `−0.01` and its exact rule `−0.0104`, against B's `−0.0225`. The error is of third order and the ranking is unchanged. A correctly derived quadratic loss can also be paired with linear constraints. Such a loss has to include the second-order terms of the constraints, which is not the same as squaring the variables. Pure linear–quadratic problems with exact linear constraints satisfy certainty equivalence.
- First-order solutions imply zero risk premia, and second-order solutions imply constant ones. A premium that varies over time with the state needs at least third order. "At least second order" is therefore a minimum, not a sufficient condition.
- Perturbation remains local. Large shocks, occasionally binding constraints or kinks still need a global solver or another method; raising the order does not replace this, and the Blanchard–Kahn or determinacy checks and residual checks in the reference still apply.
- The check verifies only the arithmetic of one static, two-point example. It does not solve a DSGE model, run Dynare or Stata, simulate higher-order dynamics, or test pruning.

**Sources (bibliographic check only; full texts not re-read in this review).** Schmitt-Grohé, S. and Uribe, M. (2004), “Solving dynamic general equilibrium models using a second-order approximation to the policy function,” *Journal of Economic Dynamics and Control* 28(4), 755–775. The introduction states that a second-order accurate equilibrium welfare function requires a second-order approximation to the policy function. Kim, J. and Kim, S. H. (2003), “Spurious welfare reversals in international business cycle models,” *Journal of International Economics* 60(2), 471–500, show welfare rankings reversed by inconsistent linear approximations.
