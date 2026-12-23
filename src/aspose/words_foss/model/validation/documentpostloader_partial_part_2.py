from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.rw.ole.ole2.compobjstream import CompObjStream
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.validation.tablevalidator import TableValidator
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    CompObjStream = _lazy_import(globals(), 'CompObjStream', 'aspose.words_foss.rw.ole.ole2.compobjstream', 'CompObjStream')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    OleObject = _lazy_import(globals(), 'OleObject', 'aspose.words_foss.model.drawing.ole.core.oleobject', 'OleObject')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    TableValidator = _lazy_import(globals(), 'TableValidator', 'aspose.words_foss.model.validation.tablevalidator', 'TableValidator')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocumentPostLoader_partial_part_2:
    def fix_up_image_shape_zero_size(self, shape: Shape) -> None:
        if shape.has_image:
            if mathutil.is_zero(shape.width) and mathutil.is_zero(shape.height):
                # WORDSNET-11685 This seems to be the value that MS Word uses when image shape size is zero.
                self.warn_unexpected(warningstrings.ZeroShapeSize)

                shape.set_width_safe(Shape.DefaultShapeSize)
                shape.set_height_safe(Shape.DefaultShapeSize)

            # WORDSNET-21857 Word uses different sizes when width is absent and when width is zero.
            if not shape.shape_pr.contains(shapeattr.Width):
                shape.set_width_safe(Shape.InvalidShapeSizeDefault)

            if not shape.shape_pr.contains(shapeattr.Height):
                shape.set_height_safe(Shape.InvalidShapeSizeDefault)

    @staticmethod
    def fix_up_paragraph_outline_level(para: Paragraph, style: Style) -> None:

        para_pr = para.para_pr
        if not para_pr.contains(paraattr.OutlineLevel):
            return

        # Word removes directly set outline level value or sets value from style when paragraph is in cell.
        if para.is_in_cell:
            para_pr.outline_level = style.para_pr.outline_level
        else:
            para_pr.remove(paraattr.OutlineLevel)

    @staticmethod
    def remove_first_columns_from_grid(tablePr: TablePr, removeCount: int) -> None:
        grid = tablePr[tableattr.Sys_TableGrid]
        DocumentPostLoader_partial_part_2.remove_first_columns_from_list(grid, removeCount)

        grid_attr = tablePr[tableattr.Sys_TableGridForNewAlgorithm]
        if grid_attr is not None:
            DocumentPostLoader_partial_part_2.remove_first_columns_from_list(grid_attr.GridColumns, removeCount)

    @staticmethod
    def remove_first_columns_from_list(list: IntList, removeCount: int) -> None:
        if list is None:
            return

        checked_count = min(list.count, removeCount)
        if checked_count > 0:
            list.remove_range(0, checked_count)

    def repair_field_without_end(self, doc: Document, fieldSeparator: FieldSeparator) -> None:
        parent_para = fieldSeparator.parent_paragraph
        if parent_para is None:
            return

        field_end_ref_node = fieldSeparator.next_sibling_of_type(NodeType.FieldStart)
        is_last_field_in_the_para = field_end_ref_node is None

        field_end_ref_node = parent_para.last_child if is_last_field_in_the_para else field_end_ref_node.previous_sibling
        field_end_ref_node_run_pr = (
            RunPr() if fieldSeparator.run_pr is None
            else attrcollectionextension.clone(fieldSeparator.run_pr)
        )
        field_end = FieldEnd(doc, field_end_ref_node_run_pr, fieldSeparator.field_type, True)

        # if last node determined is the field separator, then insert expected end after the current node.
        if field_end_ref_node is fieldSeparator or is_last_field_in_the_para:
            parent_para.insert_after(field_end, field_end_ref_node)
        else:
            parent_para.insert_before(field_end, field_end_ref_node)

        # Extract start of the field.
        field_start = self._DocumentPostLoader__field_nodes_stack.pop()
        # End node is missing for this field, so type of the field has to be updated from the start node.
        field_end.field_type = field_start.field_type
        fieldSeparator.field_type = field_start.field_type

    def resolve_invalid_field_parts(self, doc: Document) -> None:
        field_nodes_stack = self._DocumentPostLoader__field_nodes_stack

        # There are not nodes of fields which pending to be resolved.
        if len(field_nodes_stack) == 0:
            return

        while len(field_nodes_stack) > 0:
            field_part = field_nodes_stack.pop()
            is_next_node_field_start = (
                len(field_nodes_stack) > 0
                and field_nodes_stack[-1].node_type == NodeType.FieldStart
            )

            # Mimic Word and try to repair problematic field. For example, see TestDefect12929.
            if is_next_node_field_start and field_part.node_type == NodeType.FieldSeparator:
                self.repair_field_without_end(doc, field_part)
            else:
                # See TestJira15795 for details.
                field_part.remove()

        warningutil.warn(
            self.warning_callback,
            WarningType.UnexpectedContent,
            WarningSource.Validator,
            "Invalid fields were updated or removed.",
        )

    @staticmethod
    def restore_prog_id_from_ole_data(shape: Shape) -> None:
        if not shape.is_ole_object:
            return

        shape_pr = shape.shape_pr
        prog_id = shape_pr[shapeattr.OleProgID]
        ole_object = shape_pr[shapeattr.OleObject]
        if not isinstance(ole_object, OleObject):
            ole_object = None

        if (prog_id is not None and stringutil.has_chars(prog_id)) or ole_object is None:
            return

        # WORDSNET-18205 Try to obtain missing "ProgId" from the OLE data.
        comp_obj = CompObjStream.read(ole_object.data)

        if (
            comp_obj is not None
            and comp_obj.prog_id is not None
            and stringutil.has_chars(comp_obj.prog_id)
        ):
            shape.set_shape_attr_internal(shapeattr.OleProgID, comp_obj.prog_id)

    def set_selected_value_by_sdt_content(self, sdt: StructuredDocumentTag) -> None:
        # ListItems is only accessible for ComboBox or DropDownList SDT types.
        if sdt.sdt_type == SdtType.DropDownList or sdt.sdt_type == SdtType.ComboBox:
            if sdt.list_items.selected_value is None:
                sdt_content_value = sdt.content_value

                for idx in range(sdt.list_items.count):
                    if sdt.list_items[idx].display_text == sdt_content_value:
                        sdt.list_items.selected_value = sdt.list_items[idx]
                        return

                self.warn(
                    WarningType.MinorFormattingLoss,
                    WarningSource.WordML,
                    "Structured Document Tag content is messed up.",
                )

    @staticmethod
    def update_nested_table_grids(table: Table, nestedTables: list[Table], isLoading: bool) -> None:
        nestedTables.append(table)

        if not table.is_nested:
            while len(nestedTables) != 0:
                next_table = nestedTables.pop()

                # FOSS The "new" table grid re-calculation from table/cell properties is removed.
                # The column widths stored in the document are used as is for all tables.
                # The removed calculation accessed the table style as a side effect,
                # which materialized the default TableNormal style in the document model.
                # Keep the access so that saved documents preserve the TableNormal style
                # until the model creates it unconditionally.
                unused = next_table.style

    @staticmethod
    def validate_paragraph_style(style: Style, para: Paragraph) -> None:
        # WORDSNET-11034 Remove reference to style if style is a character style.
        if style.type_ == StyleType.Character:
            para.para_pr.remove(paraattr.Istd)
        elif style.is_heading:
            # WORDSNET-19542 Mimic the Word behavior for paragraphs formatted with a "Heading" style and outline level.
            DocumentPostLoader_partial_part_2.fix_up_paragraph_outline_level(para, style)

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        if self.read_formatting:
            # RK This is a quick fix for a problem in some readers (RTF especially).
            # The reader tends to leave null here and I don't want to crash.
            if cell.cell_pr is None:
                cell.cell_pr = CellPr()

            # WORDSNET-5164 RK Zero widths in normal non-merged cell are bad for us, correct them.
            cell.cell_pr.validate_width()

        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        self._DocumentPostLoader__field_nodes_stack.append(fieldSeparator)
        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        # WORDSNET-12368 Should verify that style type is 'Table'.
        # We do this check here as well as in DocumentValidator because some of operations
        # can be performed before DocumentValidator is invoked. For example,
        # document comparison has thrown an exception before this fix.
        row.ensure_table_style_is_valid()

        TableValidator.remove_invalid_attributes(row)

        return VisitorAction.Continue

    def visit_structured_document_tag_start(self, sdt: StructuredDocumentTag) -> VisitorAction:
        sdt.update_placeholder_reference(False)

        # We follow MS Word in ID 'always present and unique' behavior,
        # meaning that if we've read document with no id, we will create our own one.
        sdt.update_id()

        self.set_selected_value_by_sdt_content(sdt)

        if self._DocumentPostLoader__load_options.update_xml_mapping:
            # WORDSNET-18112 Update SDT bound content.
            if sdt.xml_mapping.checksum_not_equal(self._DocumentPostLoader__xml_mapping_context):
                # WORDSNET-16209 Do not update SDT marked for deletion.
                if sdt.delete_revision is None:
                    sdt.xml_mapping.update_content(self._DocumentPostLoader__xml_mapping_context)

        return VisitorAction.Continue

    def visit_table_start(self, table: Table) -> VisitorAction:
        # WORDSNET-23913 Remove empty rows.
        rows = table.rows.to_list()
        for row in rows:
            if row.cells.count == 0:
                self.warn(
                    WarningType.MinorFormattingLoss,
                    WarningSource.Validator,
                    warningstrings.TableValidatorEmptyRow,
                )
                row.remove()
            # dmatv: ValidateAlignedIndent() moved to VisitTableEnd()
            # as it had been removing some indents needed to merge adjacent tables correctly.

        if self.read_formatting:
            row = table.find_different_positioning_or_style()
            if row is not None:
                row.break_table_before()
                # Next sibling is cached in our visitor implementation so accept new table explicitly.
                row.parent_table.accept(self)

            table.fix_nested_table_layout()

        return VisitorAction.Continue

    def warn(self, warningType: WarningType, warningSource: WarningSource, description: str) -> None:
        if self.warning_callback is not None:
            self.warning_callback.warning(WarningInfo(warningType, warningSource, description))