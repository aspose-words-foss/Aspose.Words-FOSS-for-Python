"""
API examples for document conversion between all supported formats.

Input:  DOCX, DOC, RTF, TXT, MD
Output: Markdown, PDF, TXT

Run:
    python ApiExamples/convert_document.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase, output_text

# Each input format with a representative test file and the first line of its text
INPUT_FILES = {
    "docx": ("test_full_article.docx", "Introduction to Python"),
    "doc": ("test_full_article.doc", "Introduction to Python"),
    "rtf": ("test_full_article.rtf", "Introduction to Python"),
    "txt": ("test_plain.txt", "Hello World"),
    "md": ("test_markdown.md", "Heading 1"),
}

OUTPUT_FORMATS = {
    "md": aw.SaveFormat.MARKDOWN,
    "pdf": aw.SaveFormat.PDF,
    "txt": aw.SaveFormat.TEXT,
}


class ConvertDocument(DocsExamplesBase):
    """Demonstrates every supported input -> output format pair."""

    def test_all_conversions(self):
        """Convert each input format to every output format."""
        for in_label, (in_file, first_line) in INPUT_FILES.items():
            for out_ext, save_format in OUTPUT_FORMATS.items():
                doc = aw.Document(MY_DIR + in_file)
                output = ARTIFACTS_DIR + f"ConvertDocument.{in_label}_to_{out_ext}.{out_ext}"
                doc.save(output, save_format)
                assert first_line in output_text(output), f"{in_label} -> {out_ext} lost the text"

    def test_get_text_from_all_formats(self):
        """Extract plain text via get_text() from every input format."""
        for in_file, first_line in INPUT_FILES.values():
            doc = aw.Document(MY_DIR + in_file)
            assert first_line in doc.get_text(), f"get_text() lost the text of {in_file}"


if __name__ == "__main__":
    ConvertDocument.run_all()
