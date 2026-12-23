from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.rw.nrx.writer.nrxfieldswriter import NrxFieldsWriter
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.rw.docx.writer.docxrunwriter import DocxRunWriter
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class DocxFieldsWriter(NrxFieldsWriter):
    def __init__(self, writer: DocxDocumentWriterBase, runWriter: DocxRunWriter) -> None:
        super().__init__()
        self.__writer: DocxDocumentWriterBase = writer
        self.__run_writer: DocxRunWriter = runWriter

    @property
    def builder(self) -> DocxBuilder:
        return self.__writer.current_builder

    def can_write_as_hyperlink(self, fieldChar: FieldChar) -> bool:
        can_write = NrxFieldsWriter.can_write_as_hyperlink(self, fieldChar)
        doc = fieldChar.document
        if not isinstance(doc, Document) or not can_write:
            return can_write

        # WORDSNET-23465 Word does not write hyperlink tag in case bookmark node adjacent to parent paragraph.
        field = fieldChar.get_field()
        parent_para = field.start.parent_paragraph
        prev_sibling = parent_para.previous_sibling

        if prev_sibling is not None and nodeutil.is_bookmark_node(prev_sibling):
            return False

        return True

    def get_hyperlink_shape(self, shape: Shape) -> Shape:
        hyperlink_shape = shape.clone(True)

        field_code = FieldCodeHyperlink.parse(self.top_field_char.get_field().get_field_code())

        # The hyperlinked node is a shape, the hyperlink is stored as attributes of the shape.
        hyperlink_shape.set_shape_attr_internal(
            shapeattr.HyperlinkAddress,
            uriutil.append_sub_address(field_code.address, field_code.sub_address))

        if stringutil.has_chars(field_code.target):
            hyperlink_shape.set_shape_attr_internal(shapeattr.HyperlinkTarget, field_code.target)

        if stringutil.has_chars(field_code.screen_tip):
            hyperlink_shape.set_shape_attr_internal(shapeattr.ScreenTip, field_code.screen_tip)

        return hyperlink_shape

    def is_hyperlink_last_child(self, lastChild: Node) -> bool:
        field_char = self.top_field_char
        if field_char.field_type != FieldType.FieldHyperlink:
            return False

        field_end = field_char.get_field().end
        return lastChild.next_sibling is field_end

    def write_check_box(self, formFieldPr: FormFieldPr) -> None:
        self.builder.start_element("w:checkBox")

        if formFieldPr.check_box_size_auto:
            self.builder.write_empty_element("w:sizeAuto")
        else:
            self.builder.write_val("w:size", formatterpal.int_to_xml(formFieldPr.check_box_size_half_points))

        self.builder.write_bool_val_explicit("w:default", formFieldPr.check_box_default)

        if formFieldPr.has_check_box_checked:
            self.builder.write_bool_val_explicit("w:checked", formFieldPr.check_box_checked)

        self.builder.end_element("w:checkBox")

    def write_drop_down(self, formFieldPr: FormFieldPr) -> None:
        self.builder.start_element("w:ddList")

        if formFieldPr.drop_down_default != 0:
            self.builder.write_val("w:default", formFieldPr.drop_down_default)

        if formFieldPr.has_drop_down_result:
            self.builder.write_val("w:result", formFieldPr.drop_down_result)

        for list_entry in formFieldPr.drop_down_items:
            # andrnosk: WORDSNET-8030 MS Word crashes when empty listEntry value appears.
            if not stringutil.has_chars(list_entry):
                self.__writer.warn(
                    WarningType.MinorFormattingLoss,
                    "Empty value is not allowed inside DropDown ListEntry, and will be ignored")

            self.builder.write_val("w:listEntry", list_entry)

        self.builder.end_element("w:ddList")

    def write_ff_data_if_needed(self, fieldChar: FieldChar) -> None:
        if fieldChar.node_type != NodeType.FieldStart:
            return

        if not fieldutil.is_form_field(fieldChar.field_type):
            return

        form_field = fieldChar.form_field
        if form_field is None:
            return

        # RK This code is a quick hack to make 6137 pass. In this document there is no field end and the
        # export-import-export gold will not match because when loading our document, the form field will not be created.
        # A proper fix will be to add field validation logic to document validator then this code can be removed.
        if form_field.field is None:
            return

        self.builder.start_element("w:ffData")
        self.builder.write_val_even_if_empty("w:name", form_field.name)
        self.builder.write_val("w:enabled", form_field.enabled)
        self.builder.write_val("w:calcOnExit", form_field.calculate_on_exit)
        self.builder.write_val("w:entryMacro", form_field.entry_macro)
        self.builder.write_val("w:exitMacro", form_field.exit_macro)
        self.write_form_text_property("w:helpText", not form_field.own_help, form_field.help_text)
        self.write_form_text_property("w:statusText", not form_field.own_status, form_field.status_text)

        field_type = fieldChar.field_type
        if field_type == FieldType.FieldFormTextInput:
            self.write_text_input(form_field.form_field_pr)
        elif field_type == FieldType.FieldFormCheckBox:
            self.write_check_box(form_field.form_field_pr)
        elif field_type == FieldType.FieldFormDropDown:
            self.write_drop_down(form_field.form_field_pr)
        else:
            raise InvalidOperationException("Unknown form field type.")

        self.builder.end_element("w:ffData")

    def write_field(self, fieldChar: FieldChar, fldCharName: str) -> None:
        # MS Word does not seem to write rsids for field chars of some field types, so do we.
        is_write_rsid = not fieldutil.is_dead(fieldChar.field_type)
        self.__run_writer.write_run_start(fieldChar.run_pr, fieldChar, is_write_rsid)

        self.builder.write_element_with_attributes_start(
            "w:fldChar",
            "w:fldCharType", fldCharName)

        if fieldChar.node_type == NodeType.FieldStart:
            self.builder.write_attribute_if_true("w:dirty", fieldChar.is_dirty)
            self.builder.write_attribute_if_true("w:fldLock", fieldChar.is_locked)

        self.write_ff_data_if_needed(fieldChar)
        self.write_field_data_if_needed(fieldChar)
        self.write_numbering_change_if_needed(fieldChar)

        self.builder.end_element("w:fldChar")
        self.__run_writer.write_run_end(fieldChar.run_pr)

    def write_field_data_if_needed(self, fieldChar: FieldChar) -> None:
        if fieldChar.node_type != NodeType.FieldStart:
            return

        field_data = fieldChar.field_data
        if field_data is None:
            return

        # The fldData element was removed in ISO Strict.
        if self.__writer.compliance == OoxmlComplianceCore.IsoStrict:
            self.__writer.warn(
                WarningType.DataLoss,
                warningstrings.NotSupportedByIsoStrict.format("fldData"))
            return

        self.builder.start_element("w:fldData")
        self.builder.write_attribute_string("xml:space", "preserve")
        self.builder.write_base_64(field_data, 0, len(field_data))
        self.builder.end_element()  # w:fldData

    def write_form_text_property(self, elementName: str, isAuto: bool, value: str) -> None:
        if stringutil.has_chars(value):
            self.builder.start_element(elementName)
            self.builder.write_attribute_string("w:type", "autoText" if isAuto else "text")
            self.builder.write_attribute_string("w:val", value)
            self.builder.end_element(elementName)

    def write_hyperlink_end(self) -> None:
        self.__writer.builder.end_element("w:hyperlink")

    @overload
    def write_hyperlink_start(self, dest: str, bookmark: str, target: str, screenTip: str, docLocation: str, history: bool, /) -> None: ...
    @overload
    def write_hyperlink_start(self, shape: Shape, /) -> None: ...
    def write_hyperlink_start(self, dest: str | Shape, bookmark: str = ..., target: str = ..., screenTip: str = ..., docLocation: str = ..., history: bool = ..., /) -> None:
        if isinstance(dest, Shape):
            NrxFieldsWriter.write_hyperlink_start(self, dest)
            return

        self.builder.start_element("w:hyperlink")

        if stringutil.has_chars(dest):
            self.builder.write_attribute("r:id", self.__writer.add_hyperlink_relationship(dest))

        self.builder.write_attribute("w:anchor", bookmark)
        self.builder.write_attribute("w:tgtFrame", target)
        self.builder.write_attribute("w:tooltip", screenTip)
        self.builder.write_attribute("w:docLocation", docLocation)
        self.builder.write_attribute_if_true("w:history", history)

    def write_numbering_change_if_needed(self, fieldChar: FieldChar) -> None:
        if fieldChar.node_type != NodeType.FieldEnd:
            return

        number_revision = fieldChar.number_revision
        if number_revision is None:
            return

        self.builder.write_revision(number_revision, self.__writer.get_next_annotation_id())

    def write_text_input(self, formFieldPr: FormFieldPr) -> None:
        self.builder.start_element("w:textInput")
        self.builder.write_val("w:type", docxenum.text_form_field_type_to_docx(formFieldPr.text_input_type))
        self.builder.write_val("w:default", formFieldPr.text_input_default)

        # WORDSNET-18021 The value may be in the Int32 range.
        text_input_max_length = formFieldPr.text_input_max_length
        text_input_max_length = 32767 if text_input_max_length > 32767 else text_input_max_length
        self.builder.write_val_if_positive("w:maxLength", text_input_max_length)

        self.builder.write_val("w:format", formFieldPr.text_input_format)
        self.builder.end_element("w:textInput")