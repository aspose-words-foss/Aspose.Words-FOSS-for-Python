"""
API examples for PDF export.

Demonstrates PdfSaveOptions: PDF version (compliance), the document title in the
viewer's title bar and heading levels in the PDF outline.

Mirrors the Aspose.Words for Python DocsExamples:
  file_formats_and_conversions/save_options/working_with_pdf_save_options.py

Run:
    python ApiExamples/working_with_pdf_save_options.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

from pathlib import Path

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase, output_text


class WorkingWithPdfSaveOptions(DocsExamplesBase):
    """Demonstrates saving documents as PDF."""

    def test_pdf_from_all_input_formats(self):
        """Save DOCX, DOC, RTF, TXT as PDF."""
        inputs = {
            "docx": "test_full_article.docx",
            "doc": "test_full_article.doc",
            "rtf": "test_full_article.rtf",
            "txt": "test_plain.txt",
        }
        for label, filename in inputs.items():
            doc = aw.Document(MY_DIR + filename)
            doc.save(ARTIFACTS_DIR + f"PdfSaveOptions.from_{label}.pdf", aw.SaveFormat.PDF)
            first_line = "Hello World" if label == "txt" else "Introduction to Python"
            assert first_line in output_text(ARTIFACTS_DIR + f"PdfSaveOptions.from_{label}.pdf")

    def test_save_with_pdf_save_options(self):
        """Save with default PdfSaveOptions."""
        # ExStart:SaveWithPdfSaveOptions
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.PdfSaveOptions()

        doc.save(ARTIFACTS_DIR + "PdfSaveOptions.with_options.pdf", save_options)
        # ExEnd:SaveWithPdfSaveOptions

        assert "Introduction to Python" in output_text(ARTIFACTS_DIR + "PdfSaveOptions.with_options.pdf")

    def test_set_compliance(self):
        # ExStart:SetCompliance
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.PdfSaveOptions()
        save_options.compliance = aw.saving.PdfCompliance.PDF20

        doc.save(ARTIFACTS_DIR + "PdfSaveOptions.pdf20.pdf", save_options)
        # ExEnd:SetCompliance

        pdf = Path(ARTIFACTS_DIR + "PdfSaveOptions.pdf20.pdf").read_bytes()
        assert pdf.startswith(b"%PDF-2.0"), "PDF 2.0 instead of the default PDF 1.7"

    def test_display_doc_title(self):
        # ExStart:DisplayDocTitle
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        doc.built_in_document_properties.title = "Full article"

        save_options = aw.saving.PdfSaveOptions()
        save_options.display_doc_title = True

        doc.save(ARTIFACTS_DIR + "PdfSaveOptions.display_doc_title.pdf", save_options)
        # ExEnd:DisplayDocTitle

        import pdfplumber  # from the dev extra: pip install aspose-words-foss[dev]
        from pdfminer.pdftypes import resolve1

        with pdfplumber.open(ARTIFACTS_DIR + "PdfSaveOptions.display_doc_title.pdf") as pdf:
            assert pdf.metadata["Title"] == "Full article"
            viewer = resolve1(pdf.doc.catalog["ViewerPreferences"])
        assert viewer["DisplayDocTitle"] is True, "the viewer's title bar shows the title, not the file name"

    def test_headings_outline_levels(self):
        # ExStart:HeadingsOutlineLevels
        doc = aw.Document()
        body = doc.first_section.body
        body.remove_all_children()
        headings = [
            (aw.StyleIdentifier.HEADING1, "Chapter 1"),
            (aw.StyleIdentifier.HEADING2, "Section 1.1"),
            (aw.StyleIdentifier.HEADING3, "Section 1.1.1"),
            (aw.StyleIdentifier.HEADING4, "Section 1.1.1.1"),
            (aw.StyleIdentifier.HEADING2, "Section 1.2"),
            (aw.StyleIdentifier.HEADING1, "Chapter 2"),
        ]
        for style, text in headings:
            paragraph = aw.Paragraph(doc)
            paragraph.paragraph_format.style_identifier = style
            paragraph.append_child(aw.Run(doc, text))
            body.append_child(paragraph)

        # Headings of levels 1-3 go into the outline, nested by level; level 4 is left out.
        save_options = aw.saving.PdfSaveOptions()
        save_options.outline_options.headings_outline_levels = 3

        doc.save(ARTIFACTS_DIR + "PdfSaveOptions.outline_levels.pdf", save_options)
        # ExEnd:HeadingsOutlineLevels

        import pdfplumber  # from the dev extra: pip install aspose-words-foss[dev]

        with pdfplumber.open(ARTIFACTS_DIR + "PdfSaveOptions.outline_levels.pdf") as pdf:
            outline = [(level, title) for level, title, *_ in pdf.doc.get_outlines()]
        assert outline == [
            (1, "Chapter 1"),
            (2, "Section 1.1"),
            (3, "Section 1.1.1"),
            (2, "Section 1.2"),
            (1, "Chapter 2"),
        ]


if __name__ == "__main__":
    WorkingWithPdfSaveOptions.run_all()
