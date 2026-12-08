---
name: cs-citation
description: Find and verify citations for STEM manuscript claims, with emphasis on computer science, AI, and medical AI. Use for “给这段补引用”, “找近期 CCF A 论文”, evidence matching, and BibTeX or reference-manager export. Use a provided DOI, PMID, or arXiv ID to retrieve known records.
license: Apache-2.0
---

# CS Citation

Turn the user's text into a claim-to-reference map with insertion points and an optional bibliography. Work in the user's language and use English search terms where they retrieve better sources. This skill contains the full workflow and its Python helper.

## Set the scope

- Identify the field, claim or target passage, and any requested years, venues, publication types, or formats. Use the user's scope as given. If the request leaves room, use published research articles and proceedings, and default to BibTeX for a bibliography.
- For CS and AI, search recent work first, using the latest five publication years as the initial window. Prioritize relevant **CCF A journals and full or regular papers in CCF A main proceedings**. Keep foundational works for method attribution and broaden the search when newer or A-tier papers offer weaker support. An A-only restriction applies when the user asks for one.
- For AI-assisted diagnosis and medication recommendation, use the medical AI profile and read [medical AI evidence guidance](references/medical-ai.md). Apply CCF A preferences to computing-method evidence. Use the clinical population, validation setting, and measured outcomes to select clinical evidence.
- Read [field and CCF guidance](references/search-and-evidence.md) for venue verification, venue-directed queries, and field-specific evidence. Include explicitly labeled preprints when requested or when the recency of the topic makes them necessary. Prefer the relevant archival version when available.

## Find and verify

1. Split the passage into independent, citable claims. Keep their order and identify the exact sentence or clause each reference would follow. Separate empirical comparisons, mechanisms, method origins, and formal guarantees when they need different evidence.
2. Search claim-specific terms in the relevant sources. Use [the Python helper](scripts/cs_citation.py) for Crossref and DBLP discovery, PubMed discovery in medical AI, optional arXiv search, and identifier lookup and export. See [CLI usage](references/cli.md) for options. Search official archives directly when coverage or results warrant it.
3. Confirm the publication and version against its DOI, proceedings, or publisher record. Read the abstract for every recommended paper. Read the methods, results, or theorem when those details determine whether the claim holds. Grade each link as **direct**, **partial**, **background**, or **limiting/contradictory**, and give the evidence in one sentence. Leave unread records as candidates.
4. Select the best-supported references for each claim. Within comparable evidence, favor recent, verified CCF A sources for computing. Mark any unsupported part of the claim and suggest a narrower wording only when the available evidence supports it.

## Deliver

Provide a compact table with the claim or insertion point, verified references and links, and the specific evidence each provides. Report applied source, year, and venue limits. For verified CCF A results, include the venue and directory edition when relevant.

When a bibliography is part of the request, export the selected records with complete ordered authors and version-specific metadata. The CLI produces a candidate bibliography on discovery runs. Export a selected list using known identifiers when possible, or retain the selected entries from the candidate output after metadata checks. See [export formats](references/export-formats.md) for BibTeX, RIS, ENW, and Zotero RDF. Edit a manuscript directly when requested.
