from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.nrx import nrxsectenum
    from aspose.words_foss.rw.vml import vmlcolor
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxsectenum = _lazy_import(globals(), 'nrxsectenum', 'aspose.words_foss.rw.nrx', 'nrxsectenum')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DocxBuilder = _lazy_import(globals(), 'DocxBuilder', 'aspose.words_foss.rw.nrx.writer.docxbuilder', 'DocxBuilder')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxDocumentWriterBase_partial_part_13:
    def color_to_vml(self, color: DrColor) -> str:
        color_string = vmlcolor.color_to_vml(color)
        if color_string is None:
            # Restore original 'A' value that was inverted in WordColorUtil.WordXPColorToColor.
            original_color = DrColor(~color.a & 0xff, color)
            color_code = formatterpal.int_to_str_x_8(original_color.to_argb())
            message = warningstrings.UnsupportedVmlColor.format("DOCX", "0x" + color_code)

            self.warn(WarningType.MajorFormattingLoss, message)

        return color_string

    @overload
    def create_child_part_and_builder(self, partName: str, contentType: str, relType: str, /) -> DocxBuilder: ...
    @overload
    def create_child_part_and_builder(self, partName: str, contentType: str, relType: str, /) -> tuple[DocxBuilder, str]: ...
    @overload
    def create_child_part_and_builder(self, parentPart: OpcPackagePart, partName: str, contentType: str, relType: str, /) -> tuple[DocxBuilder, str]: ...
    def create_child_part_and_builder(self, partName: str | OpcPackagePart, contentType: str, relType: str, relId: str = ..., relId_5: str = ..., /) -> DocxBuilder:
        if relId is not ...:
            # Parent-part form: the four arguments arrive one place to the left of their names.
            parent_part = partName
            part_name = contentType
            content_type = relType
            rel_type = relId
            part, rel_id = self.package.create_child_part(parent_part, part_name, content_type, rel_type, None)
            builder = DocxBuilder(
                part,
                self.save_options.pretty_format,
                self.compliance,
                self.ms_word_extensions_version,
                self._DocxDocumentWriterBase__warning_callback,
            )
            return builder, rel_id

        builder, _rel_id = self.create_child_part_and_builder(
            self._DocxDocumentWriterBase__document_part, partName, contentType, relType)
        return builder

    @property
    def current_builder(self) -> DocxBuilder:
        return self._DocxDocumentWriterBase__builder

    def do_create_document_part(self) -> OpcPackagePart:
        raise NotImplementedError

    def do_write(self) -> None:
        raise NotImplementedError

    @property
    def document_part(self) -> OpcPackagePart:
        return self._DocxDocumentWriterBase__document_part

    @document_part.setter
    def document_part(self, value: OpcPackagePart) -> None:
        self._DocxDocumentWriterBase__document_part = value

    def get_next_footer_number(self) -> int:
        self._DocxDocumentWriterBase__footer_number += 1
        return self._DocxDocumentWriterBase__footer_number

    def get_next_header_number(self) -> int:
        self._DocxDocumentWriterBase__header_number += 1
        return self._DocxDocumentWriterBase__header_number

    def write(self) -> None:
        from aspose.words_foss.rw.docx.writer import docxfootnoteswriter
        from aspose.words_foss.rw.docx.writer import docxfonttablewriter
        from aspose.words_foss.rw.docx.writer import docxnumberingwriter
        from aspose.words_foss.rw.docx.writer import docxpeoplewriter
        from aspose.words_foss.rw.docx.writer import docxsettingswriter
        from aspose.words_foss.rw.docx.writer import docxstyleswriter
        from aspose.words_foss.rw.docx.writer import docxwebsettingswriter

        self._DocxDocumentWriterBase__document_part = self.do_create_document_part()

        self._DocxDocumentWriterBase__footnotes_writer = docxfootnoteswriter.DocxFootnotesWriter(
            FootnoteType.Footnote, self)

        self._DocxDocumentWriterBase__endnotes_writer = docxfootnoteswriter.DocxFootnotesWriter(
            FootnoteType.Endnote, self)

        docxsettingswriter.write(self)
        docxwebsettingswriter.write(self, self.save_info.HasHtmlBlockReferences)
        docxfonttablewriter.DocxFontTableWriter.write(self)

        self.push_builder(
            DocxBuilder(
                self._DocxDocumentWriterBase__document_part,
                self.save_options.pretty_format,
                self.compliance,
                self.ms_word_extensions_version,
                self._DocxDocumentWriterBase__warning_callback,
            )
        )

        self.do_write()

        docxnumberingwriter.write(self)
        docxstyleswriter.write(self)
        docxpeoplewriter.write(self)

        # Close all auxiliary part writers.
        if self._DocxDocumentWriterBase__comments_writer is not None:
            self._DocxDocumentWriterBase__comments_writer.close()

        self._DocxDocumentWriterBase__footnotes_writer.close()
        self._DocxDocumentWriterBase__endnotes_writer.close()

        self.pop_builder()

    def write_header_footer(self, headerFooter: HeaderFooter) -> None:
        # WORDSNET-18748 By default, sections other than the first section inherit the previous header and footer
        # references, unless that section specifies header and footer references
        if not headerFooter.is_linked_to_previous:
            if headerFooter.is_header:
                part_name = f"header{self.get_next_header_number()}.xml"
                content_type = docxcontenttype.Header
                root_name = "w:hdr"
                ref_name = "w:headerReference"
            else:
                part_name = f"footer{self.get_next_footer_number()}.xml"
                content_type = docxcontenttype.Footer
                root_name = "w:ftr"
                ref_name = "w:footerReference"

            rel_type = self.rel_types.header if headerFooter.is_header else self.rel_types.footer
            builder, rel_id = self.create_child_part_and_builder(
                self._DocxDocumentWriterBase__document_part, part_name, content_type, rel_type)
            builder.start_document_with_standard_namespaces(root_name)

            # Accept visitor for the header/footer builder.
            self.push_builder(builder)
            headerFooter.accept(self)
            self.pop_builder()

            builder.end_document()

            # Write the relationship source into the main document part.
            main_document_builder = self.current_builder
            main_document_builder.start_element(ref_name)
            main_document_builder.write_attribute_string(
                "w:type",
                nrxsectenum.header_footer_type_to_xml(headerFooter.header_footer_type, True),
            )
            main_document_builder.write_attribute_string("r:id", rel_id)
            main_document_builder.end_element()