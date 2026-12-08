# Export tests adapted from Yuan1z0825/nature-skills (Apache-2.0).
# Extended for computer-science and STEM search profiles.
from __future__ import annotations

import argparse
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
import xml.etree.ElementTree as ET


SCRIPT = Path(__file__).parents[1] / "scripts" / "cs_citation.py"
SPEC = importlib.util.spec_from_file_location("cs_citation_under_test", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def candidate(**overrides):
    values = {
        "title": "A complete computer-science reference",
        "journal": "Proceedings of the Example Conference",
        "family": "Conference",
        "year": "2026",
        "y1": "2026/01/01",
        "doi": "10.1000/example",
        "url": "",
        "volume": "",
        "issue": "",
        "start_page": "10",
        "end_page": "18",
        "issn": "",
        "authors": ["Smith, Alice", "Chen, Rui"],
        "abstract": "",
        "type": "proceedings-article",
        "score": 0.0,
        "source_query": "test",
    }
    values.update(overrides)
    return MODULE.Candidate(**values)


class ExportTests(unittest.TestCase):
    def test_bibtex_is_the_default(self):
        self.assertEqual(MODULE.DEFAULT_EXPORT_FORMAT, "bibtex")
        self.assertEqual(MODULE.infer_export_format(None), "bibtex")
        self.assertEqual(MODULE.infer_export_format(Path("refs.bib")), "bibtex")
        self.assertEqual(MODULE.export_filename("bibtex"), "references.bib")

    def test_conference_candidate_exports_as_inproceedings(self):
        record = MODULE.build_bibtex_record(candidate())
        self.assertTrue(record.startswith("@inproceedings{"))
        self.assertIn("booktitle = {Proceedings of the Example Conference}", record)
        self.assertIn("author = {Smith, Alice and Chen, Rui}", record)
        self.assertIn("doi = {10.1000/example}", record)

    def test_journal_and_preprint_entry_types(self):
        journal = candidate(type="journal-article", journal="IEEE Transactions on Example")
        preprint = candidate(
            type="preprint",
            family="Preprint",
            journal="arXiv",
            doi="",
            arxiv_id="2601.01234v2",
            url="https://arxiv.org/abs/2601.01234v2",
        )
        self.assertTrue(MODULE.build_bibtex_record(journal).startswith("@article{"))
        preprint_record = MODULE.build_bibtex_record(preprint)
        self.assertTrue(preprint_record.startswith("@misc{"))
        self.assertIn("eprint = {2601.01234v2}", preprint_record)
        self.assertIn("archivePrefix = {arXiv}", preprint_record)

    def test_ris_uses_conference_type_and_traceable_ids(self):
        item = candidate(dblp_key="conf/example/Smith26", arxiv_id="2601.01234")
        record = MODULE.build_ris_record(item)
        self.assertIn("TY  - CONF", record)
        self.assertIn("AN  - DBLP:conf/example/Smith26", record)
        self.assertIn("AN  - arXiv:2601.01234", record)

    def test_complete_display_names_are_allowed_but_surname_only_is_blocked(self):
        MODULE.validate_author_integrity([candidate(authors=["Alice Smith", "Rui Chen"])])
        with self.assertRaisesRegex(ValueError, "Author metadata integrity check failed"):
            MODULE.validate_author_integrity([candidate(authors=["Smith"], author_warnings=[])])

    def test_write_bibtex_makes_duplicate_keys_unique(self):
        first = candidate(doi="10.1000/a")
        second = candidate(title="A second reference", doi="10.1000/b")
        with mock.patch.object(
            MODULE.Candidate,
            "zotero_citation_key",
            new_callable=mock.PropertyMock,
            return_value="smithExample2026",
        ):
            with mock.patch.object(Path, "write_text") as write_text:
                output = Path("references.bib")
                MODULE.write_bibtex([first, second], output)
                text = write_text.call_args.args[0]
        self.assertIn("@inproceedings{smithExample2026,", text)
        self.assertIn("@inproceedings{smithExample20262,", text)


class MetadataParsingTests(unittest.TestCase):
    def test_crossref_preserves_authors_and_conference_type(self):
        item = {
            "title": ["Conference metadata test"],
            "container-title": ["Proceedings of the Example Conference"],
            "published": {"date-parts": [[2026, 2, 3]]},
            "DOI": "10.1000/conference",
            "type": "proceedings-article",
            "publisher": "Example Society",
            "author": [
                {"family": "Smith", "given": "Alice", "suffix": "Jr."},
                {"name": "Example Consortium"},
            ],
        }
        result = MODULE.candidate_from_crossref(item, "test query")
        self.assertIsNotNone(result)
        self.assertEqual(result.type, "proceedings-article")
        self.assertEqual(result.family, "Conference")
        self.assertEqual(result.authors, ["Smith, Alice, Jr.", "Example Consortium,"])
        self.assertEqual(result.publisher, "Example Society")

    def test_dblp_parser_handles_conference_records(self):
        hit = {
            "@score": "9.5",
            "info": {
                "authors": {"author": [{"text": "Alice Smith"}, {"text": "Rui Chen"}]},
                "title": "A DBLP Conference Paper.",
                "venue": "ExampleConf",
                "pages": "10-18",
                "year": "2026",
                "type": "Conference and Workshop Papers",
                "key": "conf/example/SmithC26",
                "doi": "10.1000/dblp",
                "ee": "https://doi.org/10.1000/dblp",
            },
        }
        result = MODULE.candidate_from_dblp(hit, "test query")
        self.assertIsNotNone(result)
        self.assertEqual(result.type, "proceedings-article")
        self.assertEqual(result.authors, ["Alice Smith", "Rui Chen"])
        self.assertEqual(result.dblp_key, "conf/example/SmithC26")
        self.assertEqual(result.author_warnings, [])

    def test_arxiv_parser_keeps_version_and_abstract(self):
        xml = """
        <entry xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
          <id>https://arxiv.org/abs/2601.01234v2</id>
          <updated>2026-01-10T00:00:00Z</updated>
          <published>2026-01-05T00:00:00Z</published>
          <title>An arXiv Computer Science Paper</title>
          <summary>We evaluate the method on an example benchmark.</summary>
          <author><name>Alice Smith</name></author>
          <author><name>Rui Chen</name></author>
          <arxiv:doi>10.1000/final</arxiv:doi>
        </entry>
        """
        result = MODULE.candidate_from_arxiv(ET.fromstring(xml), "test query")
        self.assertIsNotNone(result)
        self.assertEqual(result.arxiv_id, "2601.01234v2")
        self.assertEqual(result.type, "preprint")
        self.assertEqual(result.doi, "10.1000/final")
        self.assertIn("example benchmark", result.abstract)

    def test_published_version_wins_over_title_equivalent_preprint(self):
        preprint = candidate(type="preprint", doi="", arxiv_id="2601.01234", family="Preprint")
        published = candidate(type="proceedings-article", doi="10.1000/final", family="Conference")
        result = MODULE.dedupe([preprint, published])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].doi, "10.1000/final")


class ReferenceIdentityTests(unittest.TestCase):
    def test_same_doi_merges_title_variants_and_keeps_index_metadata(self):
        crossref = candidate(title="The baseline study", doi="https://doi.org/10.1000/Example")
        pubmed = candidate(
            title="Baseline study", doi="10.1000/example", pmid="12345",
            publication_types=["Clinical Trial"], abstract="The study compared two groups.",
        )
        records = MODULE.dedupe([crossref, pubmed])
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].key, "doi:10.1000/example")
        self.assertEqual(records[0].pmid, "12345")
        self.assertEqual(records[0].publication_types, ["Clinical Trial"])

    def test_same_title_with_different_dois_remains_distinct(self):
        first = candidate(title="External Validation", doi="10.1000/first", year="2024")
        second = candidate(title="External Validation", doi="10.1000/second", year="2025")
        self.assertEqual(MODULE.dedupe([first, second]), [first, second])
        self.assertNotEqual(first.key, second.key)

    def test_ambiguous_metadata_fallback_preserves_a_doi_less_record(self):
        first = candidate(title="External Validation", doi="10.1000/first")
        second = candidate(title="External Validation", doi="10.1000/second")
        unresolved = candidate(title="External Validation", doi="")
        self.assertEqual(MODULE.dedupe([unresolved, first, second]), [unresolved, first, second])

    def test_unambiguous_metadata_fallback_links_a_doi_less_record(self):
        indexed = candidate(doi="", dblp_key="conf/example/Smith", authors=["Alice Smith", "Rui Chen"])
        published = candidate(doi="10.1000/published")
        records = MODULE.dedupe([indexed, published])
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].doi, "10.1000/published")
        self.assertEqual(records[0].dblp_key, "conf/example/Smith")


class ScopeAndInputTests(unittest.TestCase):
    def test_scope_filters_publication_types(self):
        journal = candidate(type="journal-article")
        conference = candidate(type="proceedings-article")
        preprint = candidate(type="preprint", doi="", arxiv_id="2601.01234")
        self.assertTrue(MODULE.in_scope(journal, "peer-reviewed"))
        self.assertTrue(MODULE.in_scope(conference, "peer-reviewed"))
        self.assertFalse(MODULE.in_scope(preprint, "peer-reviewed"))
        self.assertTrue(MODULE.in_scope(preprint, "peer-reviewed", include_preprints=True))
        self.assertTrue(MODULE.in_scope(conference, "conference"))
        self.assertFalse(MODULE.in_scope(journal, "conference"))

    def test_exact_venue_filter(self):
        item = candidate(journal="USENIX Security Symposium")
        self.assertTrue(MODULE.venue_allowed(item, ["usenix security symposium"]))
        self.assertFalse(MODULE.venue_allowed(item, ["ACM CCS"]))

    def test_arxiv_ids_normalize_urls_and_reject_invalid_values(self):
        args = argparse.Namespace(
            arxiv=["arXiv:2601.01234v2", "https://arxiv.org/abs/cs/9901001", "2601.01234v2"],
            arxiv_file=None,
        )
        self.assertEqual(MODULE.read_arxiv_ids(args), ["2601.01234v2", "cs/9901001"])
        args.arxiv = ["not-an-arxiv-id"]
        with self.assertRaisesRegex(ValueError, "Invalid arXiv identifier"):
            MODULE.read_arxiv_ids(args)

    def test_failed_explicit_arxiv_does_not_write_empty_success_export(self):
        output = Path(__file__).parent / "_never_written.bib"
        with mock.patch.object(
            MODULE,
            "fetch_arxiv_candidates",
            return_value=([], [{"arxiv_id": "2601.01234", "error": "network unavailable"}]),
        ):
            code = MODULE.main(["--arxiv", "2601.01234", "--output-file", str(output), "--sleep", "0"])
        self.assertEqual(code, 4)
        self.assertFalse(output.exists())


class ExportProtectionTests(unittest.TestCase):
    def existing_export(self):
        with tempfile.NamedTemporaryFile(dir=SCRIPT.parent.parent, suffix=".bib", delete=False) as handle:
            handle.write(b"prior references")
        output = Path(handle.name)
        self.addCleanup(output.unlink, missing_ok=True)
        return output

    def test_search_miss_or_outage_preserves_existing_bibliography_and_checkpoint(self):
        for error, expected_code in ((None, 0), (TimeoutError("simulated outage"), 4)):
            with self.subTest(error=error):
                output = self.existing_export()
                checkpoint = MODULE.make_partial_path(output)
                self.addCleanup(checkpoint.unlink, missing_ok=True)
                checkpoint.write_text("prior checkpoint", encoding="utf-8")
                with mock.patch.object(MODULE, "fetch_crossref", return_value=[], side_effect=error):
                    code = MODULE.main([
                        "--claim", "diagnostic accuracy", "--output-file", str(output),
                        "--max-retries", "0", "--sleep", "0",
                    ])
                self.assertEqual(code, expected_code)
                self.assertEqual(output.read_text(encoding="utf-8"), "prior references")
                self.assertEqual(checkpoint.read_text(encoding="utf-8"), "prior checkpoint")

    def test_failed_writer_does_not_replace_an_existing_export(self):
        def fail_after_writing(records, path, allow_incomplete_authors):
            path.write_text("partial data", encoding="utf-8")
            raise OSError("simulated write failure")

        output = self.existing_export()
        with (
            mock.patch.object(MODULE, "write_bibtex", side_effect=fail_after_writing),
            self.assertRaises(OSError),
        ):
            MODULE.export_references([candidate()], output, "bibtex")

        self.assertEqual(output.read_text(encoding="utf-8"), "prior references")
        self.assertEqual(list(output.parent.glob(f".{output.name}.*.tmp")), [])


class DiscoveryPreferenceTests(unittest.TestCase):
    def test_computing_prefers_recent_records_and_verified_venue_names(self):
        current_year = MODULE.date.today().year
        old_preferred = candidate(journal="ACL", year=str(current_year - 8))
        recent_other = candidate(journal="Other", year=str(current_year))
        recent_preferred = candidate(journal="acl", year=str(current_year - 1))
        candidates = [old_preferred, recent_other, recent_preferred]

        computing = MODULE.parse_args(["--domain", "ai", "--prefer-venue", "ACL"])
        self.assertEqual(
            MODULE.rank_candidates(candidates, computing),
            [recent_preferred, recent_other, old_preferred],
        )
        physics = MODULE.parse_args(["--domain", "physics"])
        self.assertEqual(MODULE.rank_candidates(candidates, physics), candidates)

    def test_only_computing_profiles_search_dblp_by_default(self):
        segment = MODULE.Segment(id="S001", text="topological phases", search_query="topological phases", order=1)
        with (
            mock.patch.object(MODULE, "fetch_crossref", return_value=[]),
            mock.patch.object(MODULE, "fetch_dblp", return_value=[]) as dblp,
        ):
            MODULE.search_segment(segment, MODULE.parse_args(["--domain", "physics"]))
            dblp.assert_not_called()
            MODULE.search_segment(segment, MODULE.parse_args(["--domain", "ai"]))
            dblp.assert_called()


class MedicalDiscoveryTests(unittest.TestCase):
    def test_pubmed_search_candidate_keeps_clinical_type_and_exports_as_journal(self):
        query = "diabetic retinopathy diagnostic accuracy"
        segment = MODULE.Segment(id="S001", text=query, search_query=query, order=1)
        args = MODULE.parse_args([
            "--domain", "medical-ai", "--scope", "journal", "--no-dblp",
            "--from-year", "2024", "--to-year", "2026", "--per-segment", "1",
        ])
        xml = b"""
        <PubmedArticleSet>
          <PubmedArticle>
            <MedlineCitation>
              <PMID>12345</PMID>
              <Article>
                <ArticleTitle>External validation of a screening model</ArticleTitle>
                <Journal><Title>Example Journal</Title><JournalIssue>
                  <PubDate><Year>2025</Year></PubDate>
                </JournalIssue></Journal>
                <AuthorList><Author><LastName>Smith</LastName><ForeName>Alice</ForeName></Author></AuthorList>
                <PublicationTypeList><PublicationType>Clinical Trial</PublicationType>
                  <PublicationType>Journal Article</PublicationType></PublicationTypeList>
              </Article>
            </MedlineCitation>
          </PubmedArticle>
        </PubmedArticleSet>
        """
        with (
            mock.patch.object(MODULE, "open_pubmed", side_effect=[
                io.BytesIO(b'{"esearchresult": {"idlist": ["12345"]}}'), io.BytesIO(xml),
            ]) as pubmed,
            mock.patch.object(MODULE, "fetch_crossref", return_value=[]),
        ):
            results, errors = MODULE.search_segment(segment, args)

        self.assertEqual(errors, [])
        self.assertEqual(len(results), 1)
        record = results[0]
        self.assertEqual(record.pmid, "12345")
        self.assertEqual(record.source_query, query)
        self.assertEqual(record.publication_types, ["Clinical Trial", "Journal Article"])
        self.assertTrue(MODULE.build_bibtex_record(record).startswith("@article{"))
        endpoint, parameters, _ = pubmed.call_args_list[0].args
        self.assertEqual(endpoint, MODULE.PUBMED_ESEARCH)
        self.assertEqual(parameters["mindate"], "2024/01/01")
        self.assertEqual(parameters["maxdate"], "2026/12/31")
        self.assertEqual(pubmed.call_args_list[1].args[1]["id"], "12345")

    def test_clinical_rank_keeps_a_matched_validation_study_before_newer_reviews(self):
        query = "diabetic retinopathy screening external validation"
        year = MODULE.date.today().year
        validation = candidate(
            title="Prospective external validation of diabetic retinopathy screening",
            year=str(year - 1),
            publication_types=["Validation Study"],
        )
        other_trial = candidate(
            title="Randomized clinical trial of bleeding prevention",
            year=str(year),
            publication_types=["Randomized Controlled Trial"],
        )
        reviews = [
            candidate(
                title=f"Diabetic retinopathy screening: a narrative review {index}",
                year=str(year),
                publication_types=["Review"],
            )
            for index in range(3)
        ]
        args = MODULE.parse_args(["--domain", "medical-ai"])
        ranked = MODULE.rank_candidates([*reviews, other_trial, validation], args, query)
        self.assertTrue(MODULE.clinical_search(args, query))
        self.assertEqual(ranked[0], validation)
        self.assertEqual(ranked[-1], other_trial)

    def test_medication_recommendation_query_can_prioritize_a_trial(self):
        query = "medication recommendation clinical drug interaction randomized trial"
        args = MODULE.parse_args(["--domain", "medical-ai"])
        trial = candidate(
            title="Drug interaction medication recommendation pilot",
            publication_types=["Randomized Controlled Trial"],
        )
        review = candidate(
            title="Drug interaction medication recommendation review",
            publication_types=["Review"],
        )
        self.assertEqual(MODULE.rank_candidates([review, trial], args, query)[0], trial)
        self.assertFalse(MODULE.clinical_search(args, "offline clinical medication recommendation benchmark"))

    def test_conference_only_medical_search_skips_pubmed(self):
        query = "medical image segmentation"
        segment = MODULE.Segment(id="S001", text=query, search_query=query, order=1)
        args = MODULE.parse_args(["--domain", "medical-ai", "--scope", "conference"])
        with (
            mock.patch.object(MODULE, "search_pubmed") as pubmed,
            mock.patch.object(MODULE, "fetch_crossref", return_value=[]),
            mock.patch.object(MODULE, "fetch_dblp", return_value=[]) as dblp,
        ):
            MODULE.search_segment(segment, args)

        pubmed.assert_not_called()
        dblp.assert_called()


class CrossrefDateTests(unittest.TestCase):
    def test_unknown_date_falls_through_to_a_later_date_field(self):
        item = {"published-print": {"date-parts": [[None]]}, "issued": {"date-parts": [[2021, 5]]}}
        self.assertEqual(MODULE.year_from_item(item), "2021")
        self.assertEqual(MODULE.y1_from_item(item), "2021/05/01")

    def test_null_date_objects_and_years_are_omitted(self):
        item = {"published": None, "issued": {"date-parts": [[None]]}}
        self.assertEqual(MODULE.year_from_item(item), "")
        self.assertEqual(MODULE.y1_from_item(item), "")

    def test_null_month_retains_year(self):
        item = {"issued": {"date-parts": [[2021, None]]}}
        self.assertEqual(MODULE.year_from_item(item), "2021")
        self.assertEqual(MODULE.y1_from_item(item), "2021/01/01")


if __name__ == "__main__":
    unittest.main()
