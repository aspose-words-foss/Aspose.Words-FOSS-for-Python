from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart


class DocumentBuilder_partial_part_4:
    def check_can_serious_break(self, throwOnError: bool) -> bool:
        is_outside_main_story = self.current_story.story_type != StoryType.MainText
        is_inside_table = self.cur_table_builder is not None

        if throwOnError:
            if is_outside_main_story:
                raise InvalidOperationException("Cannot insert the requested break outside of the main story.")

            if is_inside_table:
                raise InvalidOperationException("Cannot insert the requested break inside a table.")

        return throwOnError or not (is_outside_main_story or is_inside_table)

    def delete_row(self, tableIndex: int, rowIndex: int) -> Row:
        row = self.fetch_row(tableIndex, rowIndex)
        table = row.parent_table

        if self.cur_table_builder is not None:
            raise InvalidOperationException("Cannot delete a table row while building a table.")

        if self.cursor.is_ancestor_node(row):
            # If the cursor is inside the deleted row, then need to move the cursor.
            is_last_row = row is table.last_row
            if not is_last_row:
                # Move the cursor to the next row.
                self.move_to_cell(tableIndex, rowIndex + 1, 0, 0)
            else:
                # Move the cursor to just after the table.
                next_para = table.next_non_markup_composite_limited
                self.move_to(next_para, 0)

        # Remove the table row and also remove the table if this was the last row.
        row.remove()
        if table.first_row is None:
            table.remove()

        return row

    def fetch_row(self, tableIndex: int, rowIndex: int) -> Row:
        # Need recursive search for tables since they can be nested.
        tables = self.current_story.get_child_nodes(NodeType.Table, True)
        table = tables[tableIndex]
        if table is None:
            raise ArgumentOutOfRangeException("tableIndex")

        row = table.get_child(NodeType.Row, rowIndex, False)
        if row is None:
            raise ArgumentOutOfRangeException("rowIndex")

        return row

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.para_pr.get_direct_attr(key)
        return self.para_pr.get_direct_attr(key, revisionsView)

    @overload
    def get_direct_run_attr(self, fontAttr: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, fontAttr: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._DocumentBuilder__run_pr.get_direct_attr(fontAttr)
        return self._DocumentBuilder__run_pr.get_direct_attr(fontAttr, revisionsView)

    @overload
    def insert_field(self, fieldType: FieldType, updateField: bool, /) -> 'Field': ...
    @overload
    def insert_field(self, fieldCode: str, /) -> 'Field': ...
    @overload
    def insert_field(self, fieldCode: str, fieldValue: str, /) -> 'Field': ...
    def insert_field(self, fieldType: FieldType | str, updateField: bool | str = ..., /) -> 'Field':
        from aspose.words_foss.model.fields import fieldappender

        self.ensure_current_run_is_split_by_char_offset()

        # FieldAppender has different behavior than e.g. the CompositeNode.Insert method. To append field
        # nodes to a composite node, the 'refNode' argument must be 'null' and isAfter must be 'true': pass
        # ReferencedNode == null as isAfter.
        if isinstance(fieldType, str):
            if isinstance(updateField, str):
                return fieldappender.insert_field(fieldType, updateField, self.get_run_pr_copy(),
                                                      self.current_parent, self.reference_node,
                                                      self.reference_node is None)
            return fieldappender.insert_field(fieldType, self.get_run_pr_copy(),
                                                  self.current_parent, self.reference_node,
                                                  self.reference_node is None)
        return fieldappender.insert_field(fieldType, updateField, self.get_run_pr_copy(),
                                              self.current_parent, self.reference_node,
                                              self.reference_node is None)

    def insert_field_code(self, fieldCode: str) -> Run:
        from aspose.words_foss.model.fields import fieldappender

        # FieldAppender has different behavior than e.g. the CompositeNode.Insert method. To append field
        # nodes to a composite node, the 'refNode' argument must be 'null' and isAfter must be 'true': pass
        # ReferencedNode == null as isAfter.
        return fieldappender.insert_field_code(fieldCode, self.get_run_pr_copy(), self.current_parent,
                                                   self.reference_node, self.reference_node is None)

    def insert_field_end(self, fieldType: FieldType, hasSeparator: bool) -> FieldEnd:
        from aspose.words_foss.model.fields import fieldappender

        # FieldAppender has different behavior than e.g. the CompositeNode.Insert method. To append field
        # nodes to a composite node, the 'refNode' argument must be 'null' and isAfter must be 'true': pass
        # ReferencedNode == null as isAfter.
        return fieldappender.insert_field_end(fieldType, hasSeparator, self.get_run_pr_copy(),
                                                  self.current_parent, self.reference_node,
                                                  self.reference_node is None)

    def insert_field_separator(self, fieldType: FieldType) -> FieldSeparator:
        from aspose.words_foss.model.fields import fieldappender

        # FieldAppender has different behavior than e.g. the CompositeNode.Insert method. To append field
        # nodes to a composite node, the 'refNode' argument must be 'null' and isAfter must be 'true': pass
        # ReferencedNode == null as isAfter.
        return fieldappender.insert_field_separator(fieldType, self.get_run_pr_copy(), self.current_parent,
                                                        self.reference_node, self.reference_node is None)

    def insert_field_start(self, fieldType: FieldType) -> 'FieldStart':
        from aspose.words_foss.model.fields import fieldappender

        self.ensure_current_run_is_split_by_char_offset()

        # FieldAppender has different behavior than e.g. the CompositeNode.Insert method. To append field
        # nodes to a composite node, the 'refNode' argument must be 'null' and isAfter must be 'true': pass
        # ReferencedNode == null as isAfter.
        return fieldappender.insert_field_start(fieldType, self.get_run_pr_copy(), self.current_parent,
                                                    self.reference_node, self.reference_node is None)

    def move_to_cell(self, tableIndex: int, rowIndex: int, columnIndex: int, characterIndex: int) -> None:
        row = self.fetch_row(tableIndex, rowIndex)

        cell = row.get_child(NodeType.Cell, columnIndex, False)
        if cell is None:
            raise ArgumentOutOfRangeException("columnIndex")

        cell.ensure_minimum()

        self.move_to_char_index(cell, characterIndex)

    def remove_para_attr(self, key: int) -> None:
        self.para_pr.remove(key)

    def remove_run_attr(self, key: int) -> None:
        self._DocumentBuilder__run_pr.remove(key)


from inspect import getattr_static as _static

DocumentBuilder_partial_part_4.delete_row = _api.keywords(_static(DocumentBuilder_partial_part_4, 'delete_row'), False, [['tableIndex', 'rowIndex']])
DocumentBuilder_partial_part_4.insert_field = _api.keywords(_static(DocumentBuilder_partial_part_4, 'insert_field'), False, [['fieldType', 'updateField'], ['fieldCode'], ['fieldCode', 'fieldValue']])
DocumentBuilder_partial_part_4.move_to_cell = _api.keywords(_static(DocumentBuilder_partial_part_4, 'move_to_cell'), False, [['tableIndex', 'rowIndex', 'columnIndex', 'characterIndex']])
