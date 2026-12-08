# Python helper

Run from the skill directory with Python 3.10 or newer. The script uses the standard library for its core operations and can use `certifi` when already available. Search and identifier lookup require internet access.

```powershell
python scripts/cs_citation.py --claim "retrieval augmented generation factual accuracy open-domain question answering" --domain ai --prefer-venue "Annual Meeting of the Association for Computational Linguistics" --prefer-venue ACL --outdir ./citation-candidates --with-artifacts
```

- Supply `--claim` more than once for pre-segmented English queries, or `--claim-file` for one claim per line. Use `--text` or `--text-file` for provisional segmentation. For non-English manuscripts, keep the original claim in the answer and pass a concise English query for each claim.
- A computing profile (`cs`, `ai`, `security`, `blockchain`, `systems`, `networking`, `software-engineering`, `data`, `hci`, or `theory`) searches Crossref and DBLP. Other fields use Crossref. The `medical-ai` profile also searches PubMed when journal articles are in scope. Use `--scope journal --no-dblp` for a clinical-focused run, or the default scope for both computing and clinical sources. Pass `--ncbi-email` for NCBI contact information.
- Computing profiles rank recent results higher and use exact preferred-venue matches within the recency groups. For clinical queries in `medical-ai`, topic and study-design matches take priority over year during candidate discovery. `--prefer-venue` is repeatable. Supply aliases as they occur in the index. Directory and track checks happen during evidence screening.
- Use `--venue` for exact-name inclusion, `--from-year` and `--to-year` for hard date limits, and `--scope journal|conference|peer-reviewed|broad|preprint` for publication types. `--include-preprints` enables arXiv discovery. `--rows` and `--per-segment` control retrieval and retained candidate counts.
- Use `--with-artifacts` for an HTML browser and structured review outputs. Use `--batch-size` or split by section for long manuscripts.
- Repeat `--doi`, `--arxiv`, or `--pmid` for verified records. Their file variants accept one identifier per line. Set `--output-file` to control the name and format, or `--format` to choose `bibtex`, `ris`, `enw`, or `zotero-rdf`.

```powershell
python scripts/cs_citation.py --doi-file ./selected-dois.txt --output-file ./references.bib
```

For medical AI evidence about diagnostic accuracy, try:

```powershell
python scripts/cs_citation.py --claim "diabetic retinopathy autonomous artificial intelligence multicenter diagnostic accuracy" --domain medical-ai --scope journal --no-dblp --per-segment 8 --with-artifacts --outdir ./citation-candidates
```

The tool preserves source metadata for review. Choose papers and verify their evidence before using their citation keys in the manuscript. If no references are found, the tool reports the outcome and preserves previous bibliography files. A lookup or source failure with zero results exits with status 4.
