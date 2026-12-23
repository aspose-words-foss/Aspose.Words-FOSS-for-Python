from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1 import write_latent_styles
    from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1 import write_styles
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    write_latent_styles = _lazy_import(globals(), 'write_latent_styles', 'aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1', 'write_latent_styles')
    write_styles = _lazy_import(globals(), 'write_styles', 'aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1', 'write_styles')


def write(writer: DocxDocumentWriterBase) -> None:
    from aspose.words_foss.rw.docx.writer import docxstyleswriter

    builder = writer.create_child_part_and_builder("styles.xml", docxcontenttype.Styles, writer.rel_types.styles)
    writer.push_builder(builder)

    builder.start_styles_document_part()

    docxstyleswriter.write_doc_defaults(writer)

    if writer.save_options.write_latent_styles:
        write_latent_styles(writer)

    write_styles(writer)

    builder.end_document()  # w:styles
    writer.pop_builder()