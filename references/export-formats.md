# Citation export formats

<!-- Adapted from Yuan1z0825/nature-skills (Apache-2.0) for STEM citation exports. -->

## BibTeX — default

Use BibTeX for LaTeX and most computer-science paper workflows.

- Journal article → `@article` with `author`, `title`, `journal`, `year`, and available volume/number/pages/DOI/URL.
- Conference paper → `@inproceedings` with `author`, `title`, `booktitle`, `year`, and available pages/DOI/URL.
- arXiv preprint → `@misc` with `author`, `title`, `year`, `eprint`, `archivePrefix = {arXiv}`, and URL.
- Dataset/software/standard records need type-specific treatment; do not force them into `@article`.

Example:

```bibtex
@inproceedings{smithExampleSystem2026,
  author = {Smith, Alex and Chen, Rui},
  title = {An Example System},
  booktitle = {Proceedings of the Example Conference},
  year = {2026},
  doi = {10.0000/example},
}
```

Preserve all authors in source order. Corporate authors should be protected with braces. Citation keys must be unique within the output but are not evidence identifiers; DOI, arXiv ID or an official URL provides traceability.

## Author-integrity gate

Before any export:

1. Require a complete ordered author list from structured or official metadata.
2. Accept either `Family, Given` or a complete display name when the source does not split name parts.
3. Preserve suffixes, particles, initials and collective authors.
4. Never export an `et al.` display string as the full author list.
5. Block surname-only or missing authors unless the user explicitly accepts an incomplete emergency export.

## RIS and ENW

RIS is suitable for EndNote, Zotero and other reference managers. Use publication-aware types:

- journal → `TY  - JOUR`
- conference paper → `TY  - CONF`
- preprint/electronic item → `TY  - ELEC`

Use one `AU` line per author, `T2`/`JO` for the container, `DO` for DOI, `AN` for arXiv/PMID/DBLP identifiers, and terminate every record with `ER  -`.

For EndNote, import a `.ris` file with the `Reference Manager (RIS)` option. Menu wording can vary by version.

ENW remains available when the user explicitly wants EndNote tagged text. It must preserve the same publication type and complete author list.

## Zotero RDF

Use Zotero RDF only when explicitly requested. Emit an item per work, ordered authors, canonical identifiers and a deduplicated container node. Map journal articles to `journalArticle`, conference papers to `conferencePaper`, and preprints to `preprint`.

## Missing metadata and duplicates

- Leave absent pages, issue, volume, DOI or abstract absent.
- Match stable identifiers first. If a record lacks a DOI, use the normalized title, first author, year and publication context to resolve unambiguous matches. Keep distinct DOIs and ambiguous matches separate.
- Prefer archival journal/conference metadata over a duplicate preprint record, while retaining the alternate arXiv ID in review notes when useful.
- Do not overwrite a venue's official BibTeX blindly: compare it with DOI/DBLP metadata and preserve the canonical title and author order.
