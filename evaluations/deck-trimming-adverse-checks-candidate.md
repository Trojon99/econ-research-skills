# Which checks leave the main deck when a talk is shortened?

Target: `econ-slides/references/talk-structure.md`, “Limitations, cuts and backups”, next to the first bullet. Related existing rules in the same file: “Main result and its checks” already asks which adjustment best addresses the main identification concern and whether it would still be shown if the estimates traded places, and says a smaller positive estimate is not stability in magnitude. The job-talk entry asks for “a small number of checks the audience can hold in mind”. None of these says which checks to remove first when a deck is cut to fit a shorter slot. This candidate narrows that gap. It does not override the existing rule that the author makes the final choice after hearing which claims lose support.

**Proposed rule.** When trimming checks for a shorter talk, remove redundant corroborating checks first. Keep a check that materially narrows, weakens or reverses the headline estimate in the main deck, or keep one line summarising it next to the main result. Apply the mirror test: would you still cut this check if it had agreed with the headline? If the author still moves an adverse check to the backups, apply the existing limitation rule. Name once the claim that loses its support on the main slides, keep the backup and prepare the spoken answer.

**Synthetic check (not from any paper; arithmetic only).** The headline is +10 pp (SE 3; 95% CI [4.1, 15.9]). Five alternative specifications give +9 to +11 pp. A sixth specification is at least as defensible as the baseline and gives +2 pp (SE 4; 95% CI [−5.8, 9.8]).

- A 15-minute deck that keeps two +10 pp checks and moves the +2 pp check to the backups shows only agreement. The audience leaves with “robust”, which the full set of checks does not support.
- Keeping the +2 pp row costs one line. It forces the answer to state that the magnitude depends on the specification choice, or it sends the author back to the design.
- How informative the gap is depends on how correlated the two estimates are. They usually share a sample, so the correlation is high. With SE 3 and SE 4, the SE of the 8 pp difference is 5.0 at correlation 0, 3.6 at 0.5 and 2.6 at 0.75, giving z ≈ 1.6, 2.2 and 3.0. Report the difference, or a test of it, when one is available. Do not judge from overlapping intervals.

**Boundaries and counterexamples.**

- **Uninformative check.** The same +2 pp point estimate with SE 12 (95% CI [−21.5, 25.5]) is consistent with both 0 and +10. It can go to the backups. Report it as inconclusive, not as support for the headline.
- **Invalid specification.** A specification that controls for a post-treatment channel targets a different estimand when the object is the total effect (see “Keep post-event channels out of controls” in the same file). Its divergence is expected and is not a robustness failure. Move it to the backups with that reason, not because it disagrees.
- **Changed estimand or sample.** A check that changes the population or the estimand is a different result rather than a robustness check, and the existing rule asks you to flag that change. Treat its disagreement as heterogeneity, not fragility.
- The rule governs selection for display. It does not decide what the evidence supports, and it does not require every diagnostic, placebo or mechanical relabelling check to appear in the main slides.

**Scope of verification.** Only the interval and difference-SE arithmetic above was computed. No deck was produced, no assistant behaviour was tested, and no published source was relied on.
