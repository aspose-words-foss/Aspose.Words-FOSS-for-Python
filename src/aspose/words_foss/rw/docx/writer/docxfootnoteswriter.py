from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.nrx.writer.nrxfootnoteswriter import NrxFootnotesWriter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')


class DocxFootnotesWriter(NrxFootnotesWriter):
    def __init__(self, footnoteType: FootnoteType, writer: DocxDocumentWriterBase) -> None:
        if footnoteType == FootnoteType.Endnote:
            has_notes = writer.save_info.HasEndnotes or not writer.document.footnote_separators.is_default
        else:
            has_notes = writer.save_info.HasFootnotes or not writer.document.footnote_separators.is_default
        super().__init__(footnoteType, has_notes, writer)
        self.__writer: DocxDocumentWriterBase = writer
        self.__builder: DocxBuilder | None = None
        self.__id: int = 0
        if self.has_footnotes:
            if footnoteType == FootnoteType.Footnote:
                part_name = "footnotes.xml"
                content_type = docxcontenttype.Footnotes
                rel_type = writer.rel_types.footnotes
                root_name = "w:footnotes"
            elif footnoteType == FootnoteType.Endnote:
                part_name = "endnotes.xml"
                content_type = docxcontenttype.Endnotes
                rel_type = writer.rel_types.endnotes
                root_name = "w:endnotes"
            else:
                raise InvalidOperationException("Unknown footnote type.")
            self.__builder = self.__writer.create_child_part_and_builder(part_name, content_type, rel_type)
            self.__builder.start_document_with_standard_namespaces(root_name)

    def close(self) -> None:
        if self.__builder is not None:
            self.__builder.end_document()

    def number_style_to_xml(self, value: NumberStyle) -> str:
        return docxenum.number_style_to_docx(value)

    def write_footnote_end(self) -> int:
        self.__builder.end_element()

        # Restore the writer's builder to the previous setting.
        self.__writer.pop_builder()

        footnote_id = self.__id
        self.__id += 1
        return footnote_id

    @overload
    def write_footnote_start(self) -> None: ...
    @overload
    def write_footnote_start(self, separatorType: FootnoteSeparatorType, /) -> None: ...
    def write_footnote_start(self, separatorType: FootnoteSeparatorType = ..., /) -> None:
        self.__builder.start_element("w:endnote" if self.is_endnote else "w:footnote")
        if separatorType is not ...:
            self.__builder.write_attribute_if_not_default(
                "w:type",
                docxenum.footnote_separator_type_to_docx(separatorType, self.is_endnote),
                "normal")
        self.__builder.write_attribute("w:id", self.__id)

        # We need to write all the following story nodes to "Footnotes"/"Endnotes" part, so save the current builder in the main writer.
        self.__writer.push_builder(self.__builder)

    def write_separator(self, separator: FootnoteSeparator) -> None:
        if separator is None:
            return

        self.write_footnote_start(separator.separator_type)
        separator.accept(self.__writer)
        footnote_id = self.write_footnote_end()

        self.__writer.write_element_with_id("w:endnote" if self.is_endnote else "w:footnote", footnote_id)