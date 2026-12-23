"""
API examples for MarkdownSaveOptions.

Demonstrates underline formatting, encoding, paragraph breaks, tables as HTML,
table content alignment, list and link export modes, empty paragraphs,
an images folder and images embedded as base64.

Mirrors the Aspose.Words for Python DocsExamples:
  file_formats_and_conversions/save_options/working_with_markdown_save_options.py

Run:
    python ApiExamples/working_with_markdown_save_options.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import re
from pathlib import Path

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase, output_text


class WorkingWithMarkdownSaveOptions(DocsExamplesBase):
    """Demonstrates saving documents as Markdown."""

    def test_export_underline_formatting(self):
        # ExStart:ExportUnderlineFormatting
        doc = aw.Document(MY_DIR + "test_underline_text.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.export_underline_formatting = True

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.export_underline.md", save_options)
        # ExEnd:ExportUnderlineFormatting

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.export_underline.md")
        assert "++" in output.read_text(encoding="utf-8"), "underlined text is wrapped in ++"

    def test_set_encoding(self):
        # ExStart:SetEncoding
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.encoding = "utf-16"

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.encoding_utf16.md", save_options)
        # ExEnd:SetEncoding

        raw = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.encoding_utf16.md").read_bytes()
        assert raw[:2] == b"\xff\xfe", "UTF-16 LE BOM expected"
        assert "Introduction" in raw.decode("utf-16")

    def test_set_paragraph_break(self):
        # ExStart:SetParagraphBreak
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.paragraph_break = "\n"

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.paragraph_break_lf.md", save_options)
        # ExEnd:SetParagraphBreak

        content = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.paragraph_break_lf.md").read_bytes()
        assert b"\n" in content and b"\r\n" not in content, "LF line endings instead of the default CRLF"

    def test_markdown_from_all_input_formats(self):
        """Save DOC, DOCX, RTF, TXT as Markdown with default options."""
        inputs = {
            "docx": "test_full_article.docx",
            "doc": "test_full_article.doc",
            "rtf": "test_full_article.rtf",
            "txt": "test_plain.txt",
        }
        save_options = aw.saving.MarkdownSaveOptions()
        for label, filename in inputs.items():
            doc = aw.Document(MY_DIR + filename)
            doc.save(ARTIFACTS_DIR + f"MarkdownSaveOptions.from_{label}.md", save_options)
            first_line = "Hello World" if label == "txt" else "Introduction to Python"
            assert first_line in output_text(ARTIFACTS_DIR + f"MarkdownSaveOptions.from_{label}.md")

    def test_export_tables_as_html(self):
        # ExStart:ExportTablesAsHtml
        doc = aw.Document(MY_DIR + "image_in_table.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.export_as_html = aw.saving.MarkdownExportAsHtml.TABLES

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.tables_as_html.md", save_options)
        # ExEnd:ExportTablesAsHtml

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.tables_as_html.md")
        assert "<table" in output.read_text(encoding="utf-8")

    def test_set_table_content_alignment(self):
        # ExStart:SetTableContentAlignment
        doc = aw.Document(MY_DIR + "image_in_table.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.table_content_alignment = aw.saving.TableContentAlignment.CENTER

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.table_center.md", save_options)
        # ExEnd:SetTableContentAlignment

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.table_center.md")
        assert re.search(r"\|\s*:-+:\s*\|", output.read_text(encoding="utf-8")), "centered columns: |:---:|"

    def test_list_export_mode(self):
        # ExStart:ListExportMode
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.list_export_mode = aw.saving.MarkdownListExportMode.PLAIN_TEXT

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.lists_plain_text.md", save_options)
        # ExEnd:ListExportMode

        content = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.lists_plain_text.md").read_text(encoding="utf-8")
        assert "Easy to learn" in content
        assert "- Easy to learn" not in content, "list items are plain text, not Markdown list syntax"

    def test_link_export_mode(self):
        # ExStart:LinkExportMode
        doc = aw.Document(MY_DIR + "test_markdown.md")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.link_export_mode = aw.saving.MarkdownLinkExportMode.REFERENCE

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.reference_links.md", save_options)
        # ExEnd:LinkExportMode

        content = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.reference_links.md").read_text(encoding="utf-8")
        assert "](https://example.com)" not in content, "no inline links"
        assert "]: https://example.com" in content, "the link target is a reference definition"

    def test_empty_paragraph_export_mode(self):
        # ExStart:EmptyParagraphExportMode
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.empty_paragraph_export_mode = aw.saving.MarkdownEmptyParagraphExportMode.MARKDOWN_HARD_LINE_BREAK

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.empty_paragraphs.md", save_options)
        # ExEnd:EmptyParagraphExportMode

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.empty_paragraphs.md")
        assert "<br>" in output.read_text(encoding="utf-8"), "empty paragraphs become hard line breaks"

    def test_images_folder(self):
        # ExStart:ImagesFolder
        doc = aw.Document(MY_DIR + "multi_image_ordered.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.images_folder = ARTIFACTS_DIR + "MarkdownImages"
        save_options.images_folder_alias = "MarkdownImages"

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.images_folder.md", save_options)
        # ExEnd:ImagesFolder

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.images_folder.md")
        assert "MarkdownImages/" in output.read_text(encoding="utf-8")
        assert any(Path(ARTIFACTS_DIR + "MarkdownImages").iterdir())

    def test_export_images_as_base64(self):
        # ExStart:ExportImagesAsBase64
        doc = aw.Document(MY_DIR + "simple_inline.docx")

        save_options = aw.saving.MarkdownSaveOptions()
        save_options.export_images_as_base64 = True

        doc.save(ARTIFACTS_DIR + "MarkdownSaveOptions.images_base64.md", save_options)
        # ExEnd:ExportImagesAsBase64

        output = Path(ARTIFACTS_DIR + "MarkdownSaveOptions.images_base64.md")
        assert "data:image/" in output.read_text(encoding="utf-8")


if __name__ == "__main__":
    WorkingWithMarkdownSaveOptions.run_all()
