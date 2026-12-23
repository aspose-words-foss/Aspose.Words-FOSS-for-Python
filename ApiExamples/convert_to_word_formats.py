"""
API examples for saving to Word formats: DOCX, DOCM, DOTX, DOTM and Flat OPC.

Every supported input (DOC, RTF stored as DOC, TXT, Markdown) is loaded into the
document model and saved by the DOCX writer; output can go to a file or a stream.

Mirrors the Aspose.Words for Python DocsExamples:
  file_formats_and_conversions/convert_between_formats.py

Run:
    python ApiExamples/convert_to_word_formats.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import io

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase

INPUT_FILES = {
    "doc": "test_full_article.doc",
    "rtf": "test_full_article.rtf",
    "txt": "test_plain.txt",
    "md": "test_markdown.md",
}


class ConvertToWordFormats(DocsExamplesBase):
    """Demonstrates saving documents in Word formats."""

    def test_all_inputs_to_docx(self):
        """DOC, RTF (DOC inside), TXT and Markdown to DOCX."""
        for label, filename in INPUT_FILES.items():
            doc = aw.Document(MY_DIR + filename)
            output = ARTIFACTS_DIR + f"ConvertToWordFormats.{label}_to_docx.docx"
            doc.save(output, aw.SaveFormat.DOCX)

            original = aw.Document(MY_DIR + filename)
            reloaded = aw.Document(output)
            assert reloaded.get_text().strip() == original.get_text().strip()

    def test_docx_to_other_word_formats(self):
        # ExStart:DocxToOtherWordFormats
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        doc.save(ARTIFACTS_DIR + "ConvertToWordFormats.docm", aw.SaveFormat.DOCM)
        doc.save(ARTIFACTS_DIR + "ConvertToWordFormats.dotx", aw.SaveFormat.DOTX)
        doc.save(ARTIFACTS_DIR + "ConvertToWordFormats.dotm", aw.SaveFormat.DOTM)
        doc.save(ARTIFACTS_DIR + "ConvertToWordFormats.flat_opc.xml", aw.SaveFormat.FLAT_OPC)
        # ExEnd:DocxToOtherWordFormats

        for name in ("docm", "dotx", "dotm", "flat_opc.xml"):
            reloaded = aw.Document(ARTIFACTS_DIR + "ConvertToWordFormats." + name)
            assert reloaded.get_text().strip() == doc.get_text().strip()

    def test_doc_to_docx_with_load_format(self):
        # ExStart:DocToDocxWithLoadFormat
        load_options = aw.loading.LoadOptions()
        load_options.load_format = aw.LoadFormat.DOC

        doc = aw.Document(MY_DIR + "test_full_article.doc", load_options)
        doc.save(ARTIFACTS_DIR + "ConvertToWordFormats.doc_load_format.docx", aw.SaveFormat.DOCX)
        # ExEnd:DocToDocxWithLoadFormat

        reloaded = aw.Document(ARTIFACTS_DIR + "ConvertToWordFormats.doc_load_format.docx")
        assert reloaded.get_text().strip() == doc.get_text().strip()

    def test_save_docx_to_stream(self):
        # ExStart:SaveDocxToStream
        doc = aw.Document(MY_DIR + "test_full_article.doc")

        stream = io.BytesIO()
        doc.save(stream, aw.SaveFormat.DOCX)

        stream.seek(0)
        reloaded = aw.Document(stream)
        # ExEnd:SaveDocxToStream

        assert stream.getvalue()[:2] == b"PK", "DOCX is a ZIP package"
        assert reloaded.get_text().strip() == doc.get_text().strip()


if __name__ == "__main__":
    ConvertToWordFormats.run_all()
