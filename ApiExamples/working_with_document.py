"""
API examples for working with the document model before saving.

Demonstrates document properties, page setup, walking and removing nodes,
updating fields and getting the text of a document.

Mirrors the Aspose.Words for Python DocsExamples:
  programming_with_documents/working_with_document.py

Run:
    python ApiExamples/working_with_document.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""


import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase


class WorkingWithDocument(DocsExamplesBase):
    """Demonstrates changing a document before saving it."""

    def test_set_document_properties(self):
        # ExStart:SetDocumentProperties
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        doc.built_in_document_properties.title = "Full article"
        doc.built_in_document_properties.author = "ApiExamples"
        doc.custom_document_properties.add("Reviewed", True)
        doc.save(ARTIFACTS_DIR + "WorkingWithDocument.properties.docx", aw.SaveFormat.DOCX)
        # ExEnd:SetDocumentProperties

        reloaded = aw.Document(ARTIFACTS_DIR + "WorkingWithDocument.properties.docx")
        assert reloaded.built_in_document_properties.title == "Full article"
        assert reloaded.built_in_document_properties.author == "ApiExamples"

    def test_landscape_page(self):
        # ExStart:LandscapePage
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        for section in doc.sections:
            section.as_section().page_setup.orientation = aw.Orientation.LANDSCAPE

        doc.save(ARTIFACTS_DIR + "WorkingWithDocument.landscape.docx", aw.SaveFormat.DOCX)
        doc.save(ARTIFACTS_DIR + "WorkingWithDocument.landscape.pdf", aw.SaveFormat.PDF)
        # ExEnd:LandscapePage

        reloaded = aw.Document(ARTIFACTS_DIR + "WorkingWithDocument.landscape.docx")
        assert reloaded.first_section.page_setup.orientation == aw.Orientation.LANDSCAPE

    def test_walk_paragraphs_and_tables(self):
        # ExStart:WalkParagraphsAndTables
        doc = aw.Document(MY_DIR + "test_full_article.docx")

        paragraphs = doc.get_child_nodes(aw.NodeType.PARAGRAPH, True)
        for node in paragraphs:
            paragraph = node.as_paragraph()
            text = paragraph.get_text().strip()
            if text:
                print(paragraph.paragraph_format.style_name, "|", text[:60])

        tables = doc.get_child_nodes(aw.NodeType.TABLE, True)
        for node in tables:
            table = node.as_table()
            print("table:", table.rows.count, "rows")
        # ExEnd:WalkParagraphsAndTables

        texts = [node.as_paragraph().get_text().strip() for node in paragraphs]
        assert "Introduction to Python" in texts
        assert tables.count == 1, "the article has one comparison table"

    def test_remove_first_paragraph(self):
        # ExStart:RemoveFirstParagraph
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        first = doc.first_section.body.first_paragraph
        first_text = first.get_text()
        first.remove()
        doc.save(ARTIFACTS_DIR + "WorkingWithDocument.first_paragraph_removed.docx", aw.SaveFormat.DOCX)
        # ExEnd:RemoveFirstParagraph

        reloaded = aw.Document(ARTIFACTS_DIR + "WorkingWithDocument.first_paragraph_removed.docx")
        assert reloaded.first_section.body.first_paragraph.get_text() != first_text

    def test_update_fields_and_get_text(self):
        # ExStart:UpdateFieldsAndGetText
        doc = aw.Document(MY_DIR + "test_full_article.docx")
        doc.update_fields()
        text = doc.to_string(aw.SaveFormat.TEXT)
        # ExEnd:UpdateFieldsAndGetText

        assert "Introduction to Python\r\nPython is a versatile programming language.\r\n" in text


if __name__ == "__main__":
    WorkingWithDocument.run_all()
