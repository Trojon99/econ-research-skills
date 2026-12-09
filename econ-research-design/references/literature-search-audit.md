# Literature Search and Evidence Audit

Use this reference to retrieve and verify literature without allowing external search to displace the user's uploaded materials.

## Enforce Source Priority

1. Read relevant current-conversation uploads completely enough to answer the live question.
2. Search the user's Zotero library for specific missing or closely related work.
3. Search online only for unresolved gaps, recent work, closest-paper checks, or verification.

Do not begin with a broad online search when relevant uploaded materials remain unread.

## Audit Uploaded Materials

For each relevant uploaded item, record internally:

- filename and bibliographic identity, if available;
- research question and economic object;
- setting, data, and sample;
- method, identification, theory, or structural model;
- principal finding or proposition;
- authors' stated contribution;
- assumptions, limitations, and unresolved margins;
- relevance to the user's current claim;
- page, section, table, or figure supporting important details when available.

Distinguish the paper's claims from the user's interpretation and from the skill's inference. If a paper cannot be fully read or text extraction is incomplete, state the limitation.

## Decide Whether Retrieval Is Necessary

Retrieve beyond the uploads only when at least one of these conditions holds:

- the user asks to find or update literature;
- a novelty, gap, or closest-paper claim depends on a broader search;
- an uploaded item cites a pivotal paper that must be checked;
- recent literature or a policy change could alter the conclusion;
- the current corpus lacks evidence for a material claim;
- conflicting claims require primary-source verification.

If none holds, continue reasoning from the uploaded corpus and mark unknowns.

## Search Zotero

Search by exact title, author, citation, keywords, mechanisms, outcomes, setting, and method. Prefer full text or detailed notes over bare metadata. Use Zotero to recover papers already curated by the user before expanding online.

Do not infer a paper's findings from its title, tags, citation context, or abstract alone when the claim requires full-text evidence.

## Search Online

Build several query families from:

- the economic question and agents;
- the proposed mechanism and rival mechanisms;
- the outcome or economic object;
- the institutional setting or policy;
- the empirical design, measurement problem, or structural counterfactual;
- titles, authors, and citations from anchor papers.

Use backward citation tracing, forward citation tracing when available, related-paper searches, recent working papers, reviews, and handbook chapters. Prefer journal pages, working-paper repositories, author or university pages, research institutions, and DOI records over unsourced summaries.

Treat search-engine snippets as discovery aids, not evidence. Open and inspect the underlying source.

Before calling a synthesis one-sided, write the strongest contrary result that would actually answer the same question. Search for that result in the vocabulary a critic or adjacent field would use, not just the original keywords with “no effect” added. If a contrary hit concerns a different population, margin or design, state the boundary rather than counting it as a vote. If the search returned nothing, record the attempted terms and coverage, not “no contrary evidence exists.” See the [post-synthesis counter-search](https://github.com/HKUSTDial/Supervisor-Skills/blob/364d96236dab51eacbeb45bcfb56ebd7e3938d5c/skills/deep-research/references/self-adversarial.md).

## Select and Stop

Prioritize papers that are closest in question, object, mechanism, evidence, or counterfactual. Include adjacent papers only when they clarify a distinct literature strand or method.

Stop expanding when new searches mostly repeat the same anchor papers and claims, the closest-paper set is stable, and the remaining unknowns are stated. Do not call a search comprehensive unless its database coverage and procedure justify that claim.

Keep the dates searched separate from the dates eligible for synthesis. For example, a [minimum-wage review template](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/research-tools/lit-review-assistant/SKILL.md#L76-L100) lists a 2010–2024 search and discusses a 1994 paper. Record how the older paper was found. If the date restriction applies only to the database query, screen the paper under the same eligibility criteria and label its retrieval route. If it applies to eligible studies, cite the paper as background without counting it in the synthesis, or document an amended rule and re-screen affected records. Do not assume the example establishes which route was used.

## Run a Collision (Scoop) Check for an Active Project

When the user asks whether someone has already done the project, run the check against the project's actual estimand, margin and design, not its broad topic.

1. Start from the project's own literature records and the closest papers already read, so you do not re-search ground already covered.
2. Search online in batches, crossing the policy and treatment terms with every outcome word for the project's margin (for an enrollment-continuity margin, for example: stop-out, re-enroll, return, persistence, dropout, completion, and continuity). Add one batch of forward-citation queries on each closest paper, plus searches of NBER, SSRN and recent field journals.
3. Open the abstract or full text of every hit that touches the margin. Full-text-search the closest paper for the project's outcome terms and report the hit counts. A count of zero is a bounded fact; it does not prove that the topic is unstudied.
4. Report a collision table with these columns: paper, what it studies (data, policy, outcome margin), and how it relates to this project (same design, different margin; adjacent concept; different policy). Mark each row as read in full or abstract-only.
   - **Forward citations without a browser:** query the OpenAlex API from the terminal; it needs no login. Use `curl -s "https://api.openalex.org/works?search=<title>&per-page=3&mailto=<email>"` to get every version's work ID: journal, SSRN and RePEc versions are separate IDs, so query each one. Then use `.../works?filter=cites:<ID>&per-page=50` to list the citing papers. Rebuild each abstract from `abstract_inverted_index` by sorting the words on their positions. Follow with `filter=from_publication_date:` keyword searches that cross the policy terms with the margin terms. Treat OpenAlex as narrower than Google Scholar for working papers, and state that limit in the verdict.
5. State the verdict as "no paper found on X", together with the search scope and its gaps (blocked sites, no full Google Scholar forward citations, abstract-only rows). Name the highest scoop risk. That risk is usually the authors of the closest paper, who already hold the same data and comparison. Recommend a manual forward-citation check by the user before external presentation.

## Maintain an Evidence Ledger

For each material claim, track:

| Field | Record |
|---|---|
| Claim | The precise proposition being used |
| Status | Source-backed / inference / unknown / disputed |
| Source tier | Upload / Zotero / online |
| Citation | Verified authors, year, title, and link or file |
| Support | Page, section, abstract, table, figure, or passage |
| Limits | Coverage, version, access, or interpretation limits |

Verify authors, year, title, version, and bibliographic details before presenting a citation. Never manufacture a DOI, URL, finding, quotation, or publication status.

For a bibliography delivered with a review, reconcile in both directions: every citation in the text, tables, notes and supplements resolves to one intended entry; every **displayed** entry is cited or deliberately listed as further reading. Two keys may name one paper; two versions may support different claims. Inspect the actual edition and locator before merging. Unused entries in a shared `.bib` library need not be removed. For a pivotal result, check the publisher's update notice or [Crossmark](https://www.crossref.org/documentation/crossmark/) where available. If the cited estimate was corrected or retracted, revisit the claim and record the affected version; a resolving DOI or absence of a notice in an index is not a clean bill of health. See the [citation checklist, duplicate and final checks](https://github.com/Barrios88/barrios-skills/blob/680c98370381593141bf1d39da4353354958e2f0/skills/research-tools/citation-management/assets/citation_checklist.md#L150-L205).

When sources conflict, report the disagreement and investigate whether it reflects different settings, estimands, samples, designs, models, or versions.
