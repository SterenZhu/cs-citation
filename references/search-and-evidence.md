# Search and evidence by field

Start with a claim-specific query using the method or phenomenon, the setting, and the outcome. Try an alternate term or name before broadening to the subject area. Use title search or identifier lookup for named methods and known papers.

| Field | Discovery and primary sources | What to compare |
| --- | --- | --- |
| AI, ML, NLP, and vision | DBLP, Crossref, ACL Anthology, PMLR, official proceedings and accepted OpenReview records | Task, dataset and split, baseline, metric, evaluation protocol, and model or release version |
| Computing systems, networking, security, data, and software | DBLP, Crossref, ACM DL, IEEE Xplore, USENIX and other official proceedings | Workload, hardware, scale, topology, metric, and assumptions. For security, also match the threat model and evaluation environment |
| Medical AI | PubMed, Crossref, and DBLP, then journal articles and relevant registries or clinical guidance | Intended use and population, reference standard or comparator, validation setting, and actual outcome. See [medical AI](medical-ai.md). |
| Mathematics and theoretical computing | Crossref, DOI and publisher pages, DBLP for computing, and arXiv when suitable | Formal problem, assumptions, theorem statement, and what is guaranteed |
| Physics, chemistry, materials, and engineering | Crossref, society and publisher archives, arXiv for relevant fields, and official registries for standards | Instrument or simulation, system or material, operating conditions, observable, units, and uncertainty |
| Earth and life sciences | Crossref, relevant society archives, dataset repositories, and PubMed for indexed subjects | Organism, population or study site, experimental design, exposure, outcome, and whether the evidence is observational or causal |

For exact results such as a statistical estimate or a theorem, cite the paper that produced it. Reviews fit broader context and terminology. For a standard or dataset claim, check the relevant version and cite its official record.

## CCF A and recency

Use the [CCF directory](https://www.ccf.org.cn/Academic_Evaluation/By_category/) and its current official edition. The [AI category](https://www.ccf.org.cn/Academic_Evaluation/AI/) is a starting point. For cross-area work, also check the subject area that matches the paper, such as data mining, HCI, systems, or theory.

- Select the most relevant A venues for the specific claim. Run at least one venue-directed query when the broad search returns few relevant A results. Use the query terms plus a venue name or search the venue's archive directly. Keep the broader query for comparison.
- Check the official English title or established alias and the paper's publication year and track. A conference grade covers the main proceedings' full or regular paper tracks. Independently check Findings, workshops, demos, short papers, and companion proceedings.
- Use the latest five publication years as a preference. For a fast-moving question, focus first on its most recent two or three years. For historical statements, cite the originating work regardless of age. Within comparable evidence, list timely CCF A results first.
- For CLI searches, pass verified venue titles and any exact metadata aliases with repeated `--prefer-venue`. It boosts candidates while preserving other matches. Use `--venue` to enforce an explicit venue restriction. Verify the directory and track before reporting a CCF A designation.

## Evidence grades

- **Direct** — the paper states, tests, or proves the same claim in a matching setting.
- **Partial** — it supports a narrower claim or one component.
- **Background** — it supplies field context, terminology, or history.
- **Limiting/contradictory** — the result imposes a boundary or conflicts with the claim.
- **Candidate** — identity or relevance may be promising and content verification is still pending.
