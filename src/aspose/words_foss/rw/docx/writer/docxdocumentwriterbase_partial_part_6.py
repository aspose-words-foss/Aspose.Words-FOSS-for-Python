from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.nrx import docxdopenum
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.validation.bookmarkvalidatoritem import BookmarkValidatorItem
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
    from aspose.words_foss.model.revisions.moverevision.moverangeend import MoveRangeEnd
    from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    BookmarkValidatorItem = _lazy_import(globals(), 'BookmarkValidatorItem', 'aspose.words_foss.model.validation.bookmarkvalidatoritem', 'BookmarkValidatorItem')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_6:
    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
        bookmark_key = BookmarkValidatorItem.get_key(bookmarkEnd)

        # Use separate dictionary for bookmarks located in fallback.
        is_fallback = bookmarkEnd.get_topmost_ancestor().node_type != NodeType.Document
        dict_ = (self._DocxDocumentWriterBase__bookmark_ids_by_name_fallback
                 if is_fallback else self._DocxDocumentWriterBase__bookmark_ids_by_name)

        id_ = dict_[bookmark_key]
        if StringToIntDictionary.is_null_substitute(id_):
            raise InvalidOperationException()

        self._DocxDocumentWriterBase__builder.start_element("w:bookmarkEnd")
        self._DocxDocumentWriterBase__builder.write_attribute("w:id", id_)

        self.write_displaced_by_custom_xml_attribute(bookmarkEnd)

        self._DocxDocumentWriterBase__builder.end_element("w:bookmarkEnd")

        return VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
        bookmark_key = BookmarkValidatorItem.get_key(bookmarkStart)

        # Use separate dictionary for bookmarks located in fallback.
        is_fallback = bookmarkStart.get_topmost_ancestor().node_type != NodeType.Document
        dict_ = (self._DocxDocumentWriterBase__bookmark_ids_by_name_fallback
                 if is_fallback else self._DocxDocumentWriterBase__bookmark_ids_by_name)

        if dict_.contains_key(bookmark_key):
            id_ = dict_[bookmark_key]
        else:
            id_ = self.get_next_annotation_id()
            dict_.add(bookmark_key, id_)

        self._DocxDocumentWriterBase__builder.start_element("w:bookmarkStart")

        self._DocxDocumentWriterBase__builder.write_attribute("w:id", id_)
        # TestBookmarkEmptyName - Name should be written even if it is an empty string.
        self._DocxDocumentWriterBase__builder.write_attribute_string("w:name", bookmarkStart.name)

        if bookmarkStart.is_column:
            self._DocxDocumentWriterBase__builder.write_attribute("w:colFirst", bookmarkStart.first_column)
            self._DocxDocumentWriterBase__builder.write_attribute("w:colLast", bookmarkStart.last_column)

        self.write_displaced_by_custom_xml_attribute(bookmarkStart)

        self._DocxDocumentWriterBase__builder.end_element("w:bookmarkStart")

        return VisitorAction.Continue

    def visit_comment_range_end(self, commentRangeEnd: CommentRangeEnd) -> VisitorAction:
        self.write_annotation(commentRangeEnd, "w:commentRangeEnd")
        return VisitorAction.Continue

    def visit_comment_range_start(self, commentRangeStart: CommentRangeStart) -> VisitorAction:
        self.write_annotation(commentRangeStart, "w:commentRangeStart")
        return VisitorAction.Continue

    def visit_editable_range_end(self, editableRangeEnd: EditableRangeEnd) -> VisitorAction:
        self.write_annotation(editableRangeEnd, "w:permEnd")
        return VisitorAction.Continue

    def visit_editable_range_start(self, editableRangeStart: EditableRangeStart) -> VisitorAction:
        self._DocxDocumentWriterBase__builder.start_element("w:permStart")

        self._DocxDocumentWriterBase__builder.write_attribute(
            "w:id", self.id_to_annotation_id(editableRangeStart.id))

        self.write_displaced_by_custom_xml_attribute(editableRangeStart)

        if editableRangeStart.is_column:
            self._DocxDocumentWriterBase__builder.write_attribute("w:colFirst", editableRangeStart.first_column)
            self._DocxDocumentWriterBase__builder.write_attribute("w:colLast", editableRangeStart.last_column)

        self._DocxDocumentWriterBase__builder.write_attribute("w:ed", editableRangeStart.single_user)
        self._DocxDocumentWriterBase__builder.write_attribute(
            "w:edGrp", docxdopenum.editor_type_to_docx(editableRangeStart.editor_group))

        self._DocxDocumentWriterBase__builder.end_element("w:permStart")

        return VisitorAction.Continue

    def visit_move_from_range_end(self, moveFromRangeEnd: MoveRangeEnd) -> VisitorAction:
        self.write_annotation(moveFromRangeEnd, "w:moveFromRangeEnd")
        return VisitorAction.Continue

    def visit_move_from_range_start(self, moveFromRangeStart: MoveRangeStart) -> VisitorAction:
        self._DocxDocumentWriterBase__builder.start_element("w:moveFromRangeStart")
        self.write_move_range_start_core(moveFromRangeStart)
        self._DocxDocumentWriterBase__builder.end_element("w:moveFromRangeStart")

        return VisitorAction.Continue

    def visit_move_to_range_end(self, moveToRangeEnd: MoveRangeEnd) -> VisitorAction:
        self.write_annotation(moveToRangeEnd, "w:moveToRangeEnd")
        return VisitorAction.Continue

    def visit_move_to_range_start(self, moveToRangeStart: MoveRangeStart) -> VisitorAction:
        self._DocxDocumentWriterBase__builder.start_element("w:moveToRangeStart")
        self.write_move_range_start_core(moveToRangeStart)
        self._DocxDocumentWriterBase__builder.end_element("w:moveToRangeStart")

        return VisitorAction.Continue

    def write_annotation(self, node: Node, elementName: str) -> None:
        self._DocxDocumentWriterBase__builder.start_element(elementName)
        self._DocxDocumentWriterBase__builder.write_attribute(
            "w:id", self.id_to_annotation_id(node.id_internal))
        self.write_displaced_by_custom_xml_attribute(node)
        self._DocxDocumentWriterBase__builder.end_element(elementName)

    def write_displaced_by_custom_xml_attribute(self, node: IDisplaceableByCustomXml) -> None:
        if node.displaced_by_custom_xml != DisplacedByType.Unspecified:
            self._DocxDocumentWriterBase__builder.write_attribute(
                "w:displacedByCustomXml",
                docxdopenum.displaced_by_type_to_docx(node.displaced_by_custom_xml))

    def write_move_range_start_core(self, moveRangeStart: MoveRangeStart) -> None:
        self._DocxDocumentWriterBase__builder.write_attribute(
            "w:id", self.id_to_annotation_id(moveRangeStart.id))
        self._DocxDocumentWriterBase__builder.write_attribute("w:author", moveRangeStart.author)
        # MS Word writes range start date as is, without conversion to UTC.
        self._DocxDocumentWriterBase__builder.write_attribute(
            "w:date", moveRangeStart.date, 0)  # DateTimeKind.Unspecified
        self._DocxDocumentWriterBase__builder.write_attribute("w:name", moveRangeStart.name)

        self.write_displaced_by_custom_xml_attribute(moveRangeStart)

        if moveRangeStart.is_column:
            self._DocxDocumentWriterBase__builder.write_attribute("w:colFirst", moveRangeStart.first_column)
            self._DocxDocumentWriterBase__builder.write_attribute("w:colLast", moveRangeStart.last_column)