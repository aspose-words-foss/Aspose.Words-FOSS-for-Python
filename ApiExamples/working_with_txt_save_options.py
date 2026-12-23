"""
API examples for plain-text export.

Mirrors the Aspose.Words for Python DocsExamples:
  file_formats_and_conversions/save_options/working_with_txt_save_options.py

Run:
    python ApiExamples/working_with_txt_save_options.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase, output_text


class WorkingWithTxtSaveOptions(DocsExamplesBase):
    """Demonstrates saving documents as plain text."""

    def test_text_from_all_input_formats(self):
        """Save DOCX, DOC, RTF, MD as plain text."""
        inputs = {
            "docx": ("test_full_article.docx", "Introduction to Python"),
            "doc": ("test_full_article.doc", "Introduction to Python"),
            "rtf": ("test_full_article.rtf", "Introduction to Python"),
            "md": ("test_markdown.md", "Heading 1"),
        }
        for label, (filename, first_line) in inputs.items():
            doc = aw.Document(MY_DIR + filename)
            doc.save(ARTIFACTS_DIR + f"TxtSaveOptions.from_{label}.txt", aw.SaveFormat.TEXT)
            assert first_line in output_text(ARTIFACTS_DIR + f"TxtSaveOptions.from_{label}.txt")

    def test_get_text(self):
        """Extract text via get_text() without saving to file."""
        # ExStart:GetText
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        text = doc.get_text()
        # ExEnd:GetText
        assert "Introduction to Python\rPython is a versatile programming language.\r" in text, "paragraphs end with \\r"


if __name__ == "__main__":
    WorkingWithTxtSaveOptions.run_all()
