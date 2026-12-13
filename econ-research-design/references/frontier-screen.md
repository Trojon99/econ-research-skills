# Screening a research frontier without changing the agenda

## Refresh Ideas from New NBER Papers

Read [weekly-nber-idea-refresh.md](weekly-nber-idea-refresh.md) when the user asks to collect new NBER working papers, monitor them on a schedule, identify research trends, or update current ideas against new releases.

Separate the two responsibilities:

- Use a scheduled task to retrieve and review each new weekly batch.
- Use this skill to interpret how those papers affect the user's questions, evidence, and possible contributions.
- Scan the entire official new-paper batch before filtering; configured priority fields guide deep-reading recommendations but must not narrow the initial inventory.
- A scheduled run does not inherit the originating conversation's context: put priorities, evidence gates, output format, and permission boundaries in its self-contained task prompt.
- When ongoing skill accumulation is authorized, integrate full-text-supported transferable lessons into existing topic references; keep abstract-only insights as reading candidates, not verified method rules. Skill updates and literature accumulation are reusable instructions, not model retraining.

Process only papers released since the last successful run when prior-run state is available. Use official NBER sources and verify the paper number, title, authors, release date, abstract, and URL. State whether analysis relies only on metadata or an abstract rather than full text.

Compare the new batch with the user's uploaded materials, current idea ledger, and relevant Zotero items. Classify each material change as:

- **Collision:** a new paper directly weakens a novelty or closest-literature claim.
- **Refinement:** a new paper sharpens the question, mechanism, measurement, design, or boundary.
- **Extension:** a new paper creates a defensible adjacent question or complementary test.
- **Method or data opportunity:** a new tool or source changes feasibility without itself constituting the contribution.
- **New candidate:** a paper exposes an important unresolved tension that may support a genuinely different project.
- **No material update:** the paper is recent but does not change the active idea.

Report deltas rather than rewriting the user's entire idea portfolio each week. Require an economic uncertainty, feasible evidence path, and relative literature position before calling anything a new research idea. Treat NBER as one high-value source, not a comprehensive representation of economics research.

Do not generate an RP or full research plan during a weekly run unless the user explicitly requests one. Do not silently modify the baseline idea ledger; propose the change and ask the user whether to adopt it.
