"""
API examples for loading documents from files and streams.

Mirrors the Aspose.Words for Python via .NET loading examples:
https://github.com/aspose-words/Aspose.Words-for-Python-via-.NET

Run:
    python ApiExamples/loading_document.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import io
from pathlib import Path

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase


class LoadingDocument(DocsExamplesBase):
    """Demonstrates loading documents from files and streams."""

    def test_open_document_from_file(self):
        """Load a document from a file path string."""
        # ExStart:OpenDocument
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        # ExEnd:OpenDocument
        assert "Introduction to Python" in doc.get_text()

    def test_open_document_from_file_doc_format(self):
        """Load a .doc file from a file path string."""
        doc = aw.Document(MY_DIR + "test_bold.doc")
        runs = [node.as_run() for node in doc.get_child_nodes(aw.NodeType.RUN, True)]
        assert any(run.get_text() == "Important" and run.font.bold for run in runs), "the bold word survives"

    def test_open_from_stream(self):
        """Load a document from a binary stream."""
        # ExStart:OpeningFromStream
        with open(MY_DIR + "test_full_article.docx", "rb") as stream:
            doc = aw.Document(stream)
        # ExEnd:OpeningFromStream
        assert doc.get_text() == aw.Document(MY_DIR + "test_full_article.docx").get_text()

    def test_open_from_stream_doc_format(self):
        """Load a .doc document from a stream (auto-detected)."""
        with open(MY_DIR + "test_bold.doc", "rb") as stream:
            doc = aw.Document(stream)
        assert doc.original_load_format == aw.LoadFormat.DOC, "the format is detected from the content"
        assert doc.get_text() == aw.Document(MY_DIR + "test_bold.doc").get_text()

    def test_open_from_stream_with_load_options(self):
        """Load a document from a stream with explicit LoadOptions."""
        load_options = aw.loading.LoadOptions()
        load_options.load_format = aw.LoadFormat.DOCX

        with open(MY_DIR + "test_full_article.docx", "rb") as stream:
            doc = aw.Document(stream, load_options)
        assert doc.get_text() == aw.Document(MY_DIR + "test_full_article.docx").get_text()

    def test_open_from_bytes_io(self):
        """Load from a BytesIO stream (in-memory)."""
        file_path = Path(MY_DIR + "test_full_article.docx")
        raw = file_path.read_bytes()

        with io.BytesIO(raw) as stream:
            doc = aw.Document(stream)
        assert doc.get_text() == aw.Document(MY_DIR + "test_full_article.docx").get_text()

    def test_open_and_save(self):
        """Load from stream, then save to file."""
        with open(MY_DIR + "test_full_article.docx", "rb") as stream:
            doc = aw.Document(stream)

        doc.save(ARTIFACTS_DIR + "LoadingDocument.OpenAndSave.md", aw.SaveFormat.MARKDOWN)
        markdown = Path(ARTIFACTS_DIR + "LoadingDocument.OpenAndSave.md").read_text(encoding="utf-8-sig")
        title = next(line for line in markdown.splitlines() if "Introduction to Python" in line)
        assert title.startswith("# "), "the title becomes a level-1 Markdown heading"


if __name__ == "__main__":
    LoadingDocument.run_all()
