from __future__ import annotations
from aspose.words_foss.model.footnotes.footnote import Footnote
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.text.absolutepositiontab import AbsolutePositionTab
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_2:
    @staticmethod
    def get_choice_requires(dml: ShapeBase) -> str:

        if dml.markup_language == ShapeMarkupLanguage.Vml:
            return "v"

        dml_type = dml.dml_node.dml_node_type

        if dml_type == DmlNodeType.WordprocessingCanvas:
            return "wpc"
        if dml_type == DmlNodeType.WordprocessingGroupShape:
            return "wpg"
        if dml_type == DmlNodeType.WordprocessingShape:
            return "wps"
        if dml_type == DmlNodeType.ContentPart:
            return "wpi"
        if dml_type == DmlNodeType.ChartEx:
            return "cx1"
        raise ArgumentException("Unexpected DrawingML type.")

    @property
    def shape_types_written(self) -> list[str]:
        return self._DocxDocumentWriterBase__builder.shape_types_written

    def start_alternate_content(self, shape: ShapeBase) -> None:
        builder = self._DocxDocumentWriterBase__builder
        builder.start_element("mc:AlternateContent")
        builder.start_element("mc:Choice")
        builder.write_attribute("Requires", self.get_choice_requires(shape))

    def visit_absolute_position_tab(self, tab: AbsolutePositionTab) -> VisitorAction:
        builder = self._DocxDocumentWriterBase__builder
        builder.start_element("w:r")  # ptab is stored in a run per spec.
        builder.start_element("w:ptab")
        builder.write_attribute(
            "w:relativeTo",
            docxenum.absolute_position_tab_positioning_base_to_docx(tab.positioning_base))
        builder.write_attribute(
            "w:alignment",
            docxenum.absolute_position_tab_alignment_to_docx(tab.alignment))
        builder.write_attribute(
            "w:leader",
            docxenum.absolute_position_tab_leader_char_to_docx(tab.leader_char))
        builder.end_element("w:ptab")
        builder.end_element("w:r")
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        self._DocxDocumentWriterBase__fields_writer.write_fld_char(fieldEnd)
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        self._DocxDocumentWriterBase__fields_writer.write_fld_char(fieldSeparator)
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        self._DocxDocumentWriterBase__fields_writer.write_fld_char(fieldStart)
        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: Footnote) -> VisitorAction:
        footnote_type = footnote.footnote_type
        if footnote_type == FootnoteType.Footnote:
            writer = self._DocxDocumentWriterBase__footnotes_writer
            elem_name = "w:footnoteReference"
        elif footnote_type == FootnoteType.Endnote:
            writer = self._DocxDocumentWriterBase__endnotes_writer
            elem_name = "w:endnoteReference"
        else:
            raise InvalidOperationException("Unknown footnote type.")

        id_ = writer.write_footnote_end()

        # WORDSNET-4993 writing customMarkFollows attribute if required along with element id.
        builder = self._DocxDocumentWriterBase__builder
        builder.start_element(elem_name)
        builder.write_attribute_if_true("w:customMarkFollows", not footnote.is_auto)
        builder.write_attribute("w:id", id_)
        builder.end_element(elem_name)

        if not footnote.is_auto:
            self.write_reference_mark(builder, footnote)

        self._DocxDocumentWriterBase__run_writer.write_run_end(footnote.run_pr)
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        run_writer = self._DocxDocumentWriterBase__run_writer
        run_writer.write_run_start(footnote.run_pr, footnote.run_pr, False)

        footnote_type = footnote.footnote_type
        if footnote_type == FootnoteType.Footnote:
            run_writer.current_footnote_type = FootnoteType.Footnote
            self._DocxDocumentWriterBase__footnotes_writer.write_footnote_start()
        elif footnote_type == FootnoteType.Endnote:
            run_writer.current_footnote_type = FootnoteType.Endnote
            self._DocxDocumentWriterBase__endnotes_writer.write_footnote_start()
        else:
            raise InvalidOperationException("Unknown footnote type.")

        return VisitorAction.Continue

    def write_element_with_id(self, elemName: str, id: int) -> None:
        builder = self._DocxDocumentWriterBase__builder
        builder.start_element(elemName)
        builder.write_attribute("w:id", id)
        builder.end_element(elemName)

    @staticmethod
    def write_reference_mark(builder: NrxXmlBuilder, footnote: Footnote) -> None:
        is_written = False
        reference_mark = footnote.reference_mark

        # C# Length counts UTF-16 code units.
        utf16_length = len(reference_mark.encode("utf-16-le", "surrogatepass")) // 2
        if utf16_length == 1:
            ref_mark = reference_mark[0]
            if ref_mark == controlchar.LineBreakChar:
                is_written = True
                builder.write_element("w:br", reference_mark)
            if ref_mark == controlchar.TabChar:
                is_written = True
                builder.write_empty_element("w:tab")
            elif stringutil.is_private_use_category(ref_mark):
                is_written = True
                builder.write_element_with_attributes(
                    "w:sym",
                    "w:font", footnote.run_pr.name_ascii,
                    "w:char", formatterpal.int_to_str_x_4(ord(ref_mark)))

        if not is_written:
            element_name = "w:t"

            if footnote.is_delete_revision:
                element_name = "w:delText"
            elif footnote.is_insert_revision:
                element_name = "w:instrText"

            # WORDSNET-5858 We should specify xml:space="preserve", to preserve space char in footnote's referenceMark.
            builder.write_element_with_attributes_start(element_name, "xml:space", "preserve")
            builder.write_string(reference_mark)
            builder.end_element()