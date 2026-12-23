from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks import bookmarkutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    bookmarkutil = _lazy_import(globals(), 'bookmarkutil', 'aspose.words_foss.model.bookmarks', 'bookmarkutil')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')

if TYPE_CHECKING:
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart


class DocumentBuilder_partial_part_6:
    def clear_cell_attrs(self) -> None:
        self.cell_pr.clear()

    def clear_font(self) -> None:
        self._DocumentBuilder__run_pr.clear()

    def clear_para_attrs(self) -> None:
        self.para_pr.clear()

    def clear_run_attrs(self) -> None:
        self._DocumentBuilder__run_pr.clear()

        if self.current_paragraph is None:
            return

        # WORDSNET-10765 MS Word clears paragraph break when cursor is at the end of paragraph or it is empty.
        if self.is_at_end_of_paragraph or self.current_paragraph.is_empty_or_contains_only_cross_annotation:
            self.current_paragraph.paragraph_break_run_pr.clear()

    def end_bookmark(self, bookmarkName: str) -> BookmarkEnd:
        bookmark_end = BookmarkEnd(self._DocumentBuilder__doc, bookmarkName)
        self.insert_node(bookmark_end)
        return bookmark_end

    def end_column_bookmark(self, bookmarkName: str) -> BookmarkEnd:
        cell = self.current_cell
        if cell is None:
            raise InvalidOperationException("A column bookmark can only be ended in a table cell.")

        bookmark = cell.parent_table.range.bookmarks[bookmarkName]
        if bookmark is None:
            raise InvalidOperationException("The corresponding bookmark start must be in the same table.")

        # Get column index as it will be in saved document after converting HorizontalMerge to GridSpan.
        cell_index = cell.get_merged_column_index()
        if bookmark.bookmark_start.first_column > cell_index:
            raise InvalidOperationException(
                "The end column index must be greater than or equal to the start column index.")

        bookmark_end = BookmarkEnd(self._DocumentBuilder__doc, bookmarkName)
        cell.parent_table.insert_after(bookmark_end, cell.parent_row)

        bookmark.bookmark_start.last_column = cell_index

        return bookmark_end

    @overload
    def end_editable_range(self) -> "EditableRangeEnd": ...
    @overload
    def end_editable_range(self, start: "EditableRangeStart", /) -> "EditableRangeEnd": ...
    def end_editable_range(self, start: "EditableRangeStart" = ..., /) -> "EditableRangeEnd":
        from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd

        if start is ...:
            from aspose.words_foss.model.document.documentbuilder import DocumentBuilder

            if self._DocumentBuilder__last_editable_range_id == DocumentBuilder._DocumentBuilder__uninitialized:
                raise InvalidOperationException(
                    "EndEditableRange can not be called before StartEditableRange.")
            editable_range_end = EditableRangeEnd(
                self._DocumentBuilder__doc, self._DocumentBuilder__last_editable_range_id)
        else:
            editable_range_end = EditableRangeEnd(self._DocumentBuilder__doc, start.id)

        self.insert_node(editable_range_end)
        return editable_range_end

    def ensure_at_structured_document_tag_end(self) -> None:
        if self.is_at_end_of_paragraph and \
                self.current_paragraph.parent_node.node_type == NodeType.StructuredDocumentTag:
            self.move_to_structured_document_tag(self.current_paragraph.parent_node, -1)

    def is_strip_formatting(self) -> bool:
        strip_formatting = False

        if self.cursor.parent_node.node_type == NodeType.StructuredDocumentTag:
            tag = self.cursor.parent_node
            sdt_type = tag.sdt_type
            if sdt_type in (SdtType.Date, SdtType.ComboBox, SdtType.PlainText):
                # MS Word strips formatting off the content inserted into these SDT types.
                strip_formatting = True
            elif sdt_type == SdtType.Picture:
                # DD: MS Word converts inserted content into an image and then inserts image into SDT. We will skip this for now
                # until we get customer requests.
                pass
            elif sdt_type in (SdtType.Checkbox, SdtType.DropDownList):
                raise InvalidOperationException("Can not insert text into this StructuredDocumentTag.")

        return strip_formatting

    def move_to_column_bookmark(self, start: BookmarkStart, end: BookmarkEnd, toStart: bool) -> bool:

        if toStart:
            cell = bookmarkutil.get_column_bookmark_first_cell(start, end)
        else:
            cell = bookmarkutil.get_column_bookmark_last_cell(start, end)

        if cell is None:
            return False

        # If the cell contains a sub-table, move to its paragraphs, e.g. like MS Word places bookmark nodes in the
        # similar cases.
        para = cell.get_child(NodeType.Paragraph, 0 if toStart else -1, True)
        if para is None:
            return False

        # Skip annotations at the beginning of the paragraph: see the comment in the method remarks.
        self.move_to(para, para.first_non_annotation_child if toStart else None)

        return True

    @overload
    def move_to_structured_document_tag(self, structuredDocumentTagIndex: int, characterIndex: int, /) -> None: ...
    @overload
    def move_to_structured_document_tag(self, structuredDocumentTag: StructuredDocumentTag, characterIndex: int, /) -> None: ...
    def move_to_structured_document_tag(self, structuredDocumentTagIndex: int | StructuredDocumentTag, characterIndex: int, /) -> None:
        if isinstance(structuredDocumentTagIndex, int):
            sdt = self.current_story.get_child(NodeType.StructuredDocumentTag, structuredDocumentTagIndex, True)
            if sdt is None:
                raise ArgumentOutOfRangeException("structuredDocumentTagIndex")
            self.move_to_structured_document_tag(sdt, characterIndex)
            return

        structured_document_tag = structuredDocumentTagIndex
        if structured_document_tag is None:
            raise ArgumentNullException("structuredDocumentTag")

        if characterIndex >= 0:
            self.move_to_char_index_forward(structured_document_tag, characterIndex)
        else:
            # characterIndex == -1 means 0 characters from the end of the SDT: increase such negative
            # characterIndex by one.
            character_index = characterIndex + 1

            if character_index == 0:
                self.move_to_structured_document_tag_end(structured_document_tag)
            else:
                self.move_to_char_index_backward(structured_document_tag, character_index)

    def set_para_attr(self, key: int, value: object) -> None:
        if self.current_paragraph is not None:
            self.current_paragraph.set_para_attr(key, value)
        else:
            self.para_pr.set_attr(key, value)

    def set_run_attr(self, fontAttr: int, value: object) -> None:
        self._DocumentBuilder__run_pr.set_attr(fontAttr, value)

        if self.current_paragraph is None:
            return

        # andrnosk: WORDSNET-9823 Mimic MS Word behavior, apply run attrs to paragraph break when we at the end of paragraph or it is empty.
        if self.is_at_end_of_paragraph or self.current_paragraph.is_empty_or_contains_only_cross_annotation:
            self.current_paragraph.paragraph_break_run_pr.set_attr(fontAttr, value)

    def start_bookmark(self, bookmarkName: str) -> BookmarkStart:
        bookmark_start = BookmarkStart(self._DocumentBuilder__doc, bookmarkName, 0)
        self.insert_node(bookmark_start)
        return bookmark_start

    def start_column_bookmark(self, bookmarkName: str) -> BookmarkStart:
        cell = self.current_cell
        if cell is None:
            raise InvalidOperationException("A column bookmark can only be started in a table cell.")

        first_cell = cell.parent_row.first_cell
        first_cell.ensure_minimum()

        bookmark_start = BookmarkStart(self._DocumentBuilder__doc, bookmarkName)
        first_cell.first_paragraph.insert_after(bookmark_start, None)

        # Get column index as it will be in saved document after converting HorizontalMerge to GridSpan.
        cell_index = cell.get_merged_column_index()
        bookmark_start.first_column = cell_index

        return bookmark_start

    def start_editable_range(self) -> "EditableRangeStart":
        from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart

        editable_range_start = EditableRangeStart(self._DocumentBuilder__doc)
        self._DocumentBuilder__last_editable_range_id = editable_range_start.id
        self.insert_node(editable_range_start)
        return editable_range_start


from inspect import getattr_static as _static

DocumentBuilder_partial_part_6.end_bookmark = _api.keywords(_static(DocumentBuilder_partial_part_6, 'end_bookmark'), False, [['bookmarkName']])
DocumentBuilder_partial_part_6.end_column_bookmark = _api.keywords(_static(DocumentBuilder_partial_part_6, 'end_column_bookmark'), False, [['bookmarkName']])
DocumentBuilder_partial_part_6.end_editable_range = _api.keywords(_static(DocumentBuilder_partial_part_6, 'end_editable_range'), False, [[], ['start']])
DocumentBuilder_partial_part_6.move_to_structured_document_tag = _api.keywords(_static(DocumentBuilder_partial_part_6, 'move_to_structured_document_tag'), False, [['structuredDocumentTagIndex', 'characterIndex'], ['structuredDocumentTag', 'characterIndex']])
DocumentBuilder_partial_part_6.start_bookmark = _api.keywords(_static(DocumentBuilder_partial_part_6, 'start_bookmark'), False, [['bookmarkName']])
DocumentBuilder_partial_part_6.start_column_bookmark = _api.keywords(_static(DocumentBuilder_partial_part_6, 'start_column_bookmark'), False, [['bookmarkName']])
