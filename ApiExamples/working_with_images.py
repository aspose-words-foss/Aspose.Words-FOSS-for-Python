"""
API examples for converting documents that contain images.

Uses DOCX test files with embedded images. Converts each to all three
output formats (Markdown, PDF, Text).

Run:
    python ApiExamples/working_with_images.py
    python -m pytest ApiExamples/ -v --rootdir=ApiExamples -c ApiExamples/pytest.ini
"""

import aspose.words_foss as aw
from docs_examples_base import ARTIFACTS_DIR, MY_DIR, DocsExamplesBase, output_text

# Image-containing test files
IMAGE_FILES = [
    "simple_inline.docx",
    "image_with_caption.docx",
    "image_in_table.docx",
    "consecutive_images.docx",
    "multi_image_ordered.docx",
    "image_in_header.docx",
    "image_in_footer.docx",
    "wide_image.docx",
    "no_images.docx",
]

OUTPUT_FORMATS = {
    "md": aw.SaveFormat.MARKDOWN,
    "pdf": aw.SaveFormat.PDF,
    "txt": aw.SaveFormat.TEXT,
}


def text_lines(text):
    """The non-blank lines of a text."""
    return [line for line in text.splitlines() if line.strip()]


class WorkingWithImages(DocsExamplesBase):
    """Convert image-containing documents to all output formats."""

    def test_image_documents_to_all_formats(self):
        for filename in IMAGE_FILES:
            doc = aw.Document(MY_DIR + filename)
            stem = filename.removesuffix(".docx")
            for ext, save_format in OUTPUT_FORMATS.items():
                doc.save(ARTIFACTS_DIR + f"Images.{stem}.{ext}", save_format)

            shapes = [node.as_shape() for node in doc.get_child_nodes(aw.NodeType.SHAPE, True)]
            images = len([shape for shape in shapes if shape.has_image])
            markdown = output_text(ARTIFACTS_DIR + f"Images.{stem}.md")
            assert markdown.count("![") == images, f"{filename}: one Markdown image per picture"

            import pdfplumber  # from the dev extra: pip install aspose-words-foss[dev]

            with pdfplumber.open(ARTIFACTS_DIR + f"Images.{stem}.pdf") as pdf:
                assert sum(len(page.images) for page in pdf.pages) >= images, f"{filename}: pictures in the PDF"

            text = output_text(ARTIFACTS_DIR + f"Images.{stem}.txt")
            assert text_lines(text) == text_lines(doc.to_string(aw.SaveFormat.TEXT)), f"{filename}: the text is kept"


if __name__ == "__main__":
    WorkingWithImages.run_all()
