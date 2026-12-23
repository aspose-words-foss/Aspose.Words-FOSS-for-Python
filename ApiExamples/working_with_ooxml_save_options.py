"""
API examples for OoxmlSaveOptions.

Demonstrates pretty-formatted XML, compression level, OOXML compliance, Zip64,
saving as DOCM and the last saved time property.

Mirrors the Aspose.Words for Python DocsExamples:
  file_formats_and_conversions/save_options/working_with_ooxml_save_options.py

Run:
    python ApiExamples/working_with_ooxml_save_options.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase


def read_part(package_path, part_name="word/document.xml"):
    """A part of a saved OOXML package as text."""
    with zipfile.ZipFile(package_path) as zf:
        return zf.read(part_name).decode("utf-8")


class WorkingWithOoxmlSaveOptions(DocsExamplesBase):
    """Demonstrates saving documents as DOCX, DOCM and other OOXML formats."""

    def test_set_pretty_format(self):
        # ExStart:SetPrettyFormat
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.pretty_format = True

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.pretty_format.docx", save_options)
        # ExEnd:SetPrettyFormat

        doc_xml = read_part(ARTIFACTS_DIR + "OoxmlSaveOptions.pretty_format.docx")
        assert "\r\n\t" in doc_xml, "XML should be indented"
        assert len(doc_xml.splitlines()) > 1, "Pretty mode: XML should span many lines"

    def test_pretty_format_off(self):
        # ExStart:PrettyFormatOff
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.pretty_format = False

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.compact.docx", save_options)
        # ExEnd:PrettyFormatOff

        doc_xml = read_part(ARTIFACTS_DIR + "OoxmlSaveOptions.compact.docx")
        assert len(doc_xml.splitlines()) == 1, "Compact mode: whole part on one line"

    def test_pretty_format_round_trip(self):
        """Pretty-formatted DOCX should produce the same text after reload."""
        # ExStart:PrettyFormatRoundTrip
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.pretty_format = True

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.pretty_roundtrip.docx", save_options)

        original = aw.Document(MY_DIR + "test_full_article.docx")
        reloaded = aw.Document(ARTIFACTS_DIR + "OoxmlSaveOptions.pretty_roundtrip.docx")
        # ExEnd:PrettyFormatRoundTrip

        assert original.get_text().strip() == reloaded.get_text().strip()

    def test_set_compression_level(self):
        # ExStart:SetCompressionLevel
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.compression_level = aw.saving.CompressionLevel.MAXIMUM

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.max_compression.docx", save_options)
        # ExEnd:SetCompressionLevel

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.normal_compression.docx", aw.SaveFormat.DOCX)
        maximum = Path(ARTIFACTS_DIR + "OoxmlSaveOptions.max_compression.docx").stat().st_size
        normal = Path(ARTIFACTS_DIR + "OoxmlSaveOptions.normal_compression.docx").stat().st_size
        assert maximum < normal, "maximum compression gives a smaller package"

    def test_set_compliance(self):
        # ExStart:SetCompliance
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.compliance = aw.saving.OoxmlCompliance.ISO29500_2008_STRICT

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.strict.docx", save_options)
        # ExEnd:SetCompliance

        doc_xml = read_part(ARTIFACTS_DIR + "OoxmlSaveOptions.strict.docx")
        assert "http://purl.oclc.org/ooxml/wordprocessingml/main" in doc_xml, "Strict OOXML namespace expected"

    def test_set_zip64_mode(self):
        # ExStart:SetZip64Mode
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.zip_64_mode = aw.saving.Zip64Mode.ALWAYS

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.zip64.docx", save_options)
        # ExEnd:SetZip64Mode

        package = Path(ARTIFACTS_DIR + "OoxmlSaveOptions.zip64.docx").read_bytes()
        assert b"PK\x06\x06" in package, "Zip64 end of central directory record expected"

    def test_save_as_docm(self):
        # ExStart:SaveAsDocm
        doc = aw.Document(MY_DIR + "test_full_article.doc")

        save_options = aw.saving.OoxmlSaveOptions(aw.SaveFormat.DOCM)

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.from_doc.docm", save_options)
        # ExEnd:SaveAsDocm

        content_types = read_part(ARTIFACTS_DIR + "OoxmlSaveOptions.from_doc.docm", "[Content_Types].xml")
        assert "macroEnabled" in content_types, "DOCM content type expected"

    def test_update_last_saved_time_property(self):
        # ExStart:UpdateLastSavedTimeProperty
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.OoxmlSaveOptions()
        save_options.update_last_saved_time_property = True

        doc.save(ARTIFACTS_DIR + "OoxmlSaveOptions.last_saved_time.docx", save_options)
        # ExEnd:UpdateLastSavedTimeProperty

        core = read_part(ARTIFACTS_DIR + "OoxmlSaveOptions.last_saved_time.docx", "docProps/core.xml")
        modified = core.split("<dcterms:modified", 1)[1].split(">", 1)[1].split("<", 1)[0]
        saved_at = datetime.fromisoformat(modified.replace("Z", "+00:00"))
        assert datetime.now(timezone.utc) - saved_at < timedelta(minutes=5), "the last saved time is now"


if __name__ == "__main__":
    WorkingWithOoxmlSaveOptions.run_all()
