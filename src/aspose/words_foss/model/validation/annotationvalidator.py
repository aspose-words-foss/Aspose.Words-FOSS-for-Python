from __future__ import annotations
from aspose.words_foss.model.text.comment import Comment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class AnnotationValidator:
    def __init__(self, doc: DocumentBase, saveInfo: SaveInfo, warningCallback: IWarningCallback) -> None:
        self.__comment_id_to_validator_item: "IntToObjDictionary[CommentValidatorItem]" = IntToObjDictionary()
        self.__editable_range_validator_items: "list[EditableRangeValidatorItem]" = []
        self.__doc: DocumentBase = doc
        self.__save_info: SaveInfo = saveInfo
        self.__doc.reset_next_annotation_id()
        self.__warning_callback: IWarningCallback = warningCallback

    def get_or_create_comment_validator_item(self, id: int) -> "CommentValidatorItem":
        from aspose.words_foss.model.validation.commentvalidatoritem import CommentValidatorItem

        item = self.__comment_id_to_validator_item[id]
        if item is None:
            item = CommentValidatorItem()

            # Generate a new id now, this will result in "nice" ids that increase
            # with the order the comments occur in the document.
            item.NewId = self.__doc.get_next_annotation_id()
            self.__comment_id_to_validator_item[id] = item
        return item

    def get_or_create_editable_range_validator_item(self, id: int) -> "EditableRangeValidatorItem":
        from aspose.words_foss.model.validation.editablerangevalidatoritem import EditableRangeValidatorItem

        result_item = None

        for item in self.__editable_range_validator_items:
            if item.has_start and item.EditableRangeStart.id == id and not item.has_end:
                result_item = item
                break

        if result_item is None:
            result_item = EditableRangeValidatorItem()

            # Generate a new id now, this will result in "nice" ids that increase
            # with the order the editable range occur in the document.
            result_item.NewId = self.__doc.get_next_annotation_id()
            self.__editable_range_validator_items.append(result_item)

        return result_item

    def update_parent_comment_ids(self) -> None:
        enumerator = self.__comment_id_to_validator_item.get_enumerator()

        while enumerator.move_next():
            item = enumerator.current_value

            if item.Comment is None:
                continue

            new_parent_id = Comment.NoParent

            if item.Comment.parent_id != Comment.NoParent:
                parent_id = item.Comment.parent_id
                parent_item = self.__comment_id_to_validator_item[parent_id]
                # WORDSNET-14055 When the comment does not have parent item, the special (NoParent) value
                # have to be set as parent identifier.
                new_parent_id = parent_item.NewId if parent_item is not None else Comment.NoParent

            item.Comment.parent_id = new_parent_id

    def validate_comments(self) -> None:
        for item in self.__comment_id_to_validator_item.values:
            if item.has_start and not item.has_end:
                self.warn_unexpected(warningstrings.CommentValidatorNoEnd)
                item.remove_comment_range()

            if not item.has_start and item.has_end:
                self.warn_unexpected(warningstrings.CommentValidatorNoStart)
                item.remove_comment_range()

            if item.Comment is None and item.has_start and item.has_end:
                self.warn_unexpected(warningstrings.CommentValidatorNoContent)
                item.remove_comment_range()

            if item.is_empty_range:
                self.warn_unexpected(warningstrings.CommentValidatorEmptyRange)
                item.remove_comment_range()
            elif item.Comment is not None and item.has_start and item.Comment.is_above(item.CommentRangeStart):
                self.warn_unexpected(warningstrings.CommentAboveCommentRange)
                item.remove_comment_range()

            if item.Comment is not None:
                if self.__save_info is not None and (item.has_start and item.has_end):
                    self.__save_info.set_has_range(item.Comment)

            # Now ready to apply the newly generated ids.
            item.set_new_id()

    def validate_editable_ranges(self) -> None:
        for item in self.__editable_range_validator_items:
            if item.has_start and not item.has_end:
                self.warn_unexpected(warningstrings.EditableRangeValidatorNoEnd)
                item.remove_editable_range()

            if not item.has_start and item.has_end:
                self.warn_unexpected(warningstrings.EditableRangeValidatorNoStart)
                item.remove_editable_range()

            # Now ready to apply the newly generated ids.
            item.set_new_id()

    def visit_comment(self, comment: Comment) -> VisitorAction:
        comment.ensure_minimum()

        item = self.get_or_create_comment_validator_item(comment.id)
        if item.Comment is not None:
            # Got a comment with a duplicate id so generate a new id for it.
            # Such comment will lose its range (if it had it), but that's the best we can do.
            comment.id_internal = self.__doc.get_next_annotation_id()
        else:
            item.Comment = comment

        return VisitorAction.Continue

    def visit_comment_range_end(self, commentRangeEnd: CommentRangeEnd) -> VisitorAction:
        item = self.get_or_create_comment_validator_item(commentRangeEnd.id)
        if item.has_end or not item.has_start:
            # Got a duplicate end or got and end without a start, remove.
            commentRangeEnd.remove()
            return VisitorAction.SkipThisNode

        item.CommentRangeEnd = commentRangeEnd
        return VisitorAction.Continue

    def visit_comment_range_start(self, commentRangeStart: CommentRangeStart) -> VisitorAction:
        item = self.get_or_create_comment_validator_item(commentRangeStart.id)
        if item.has_start:
            # Get a duplicate start, remove.
            commentRangeStart.remove()
            return VisitorAction.SkipThisNode

        item.CommentRangeStart = commentRangeStart
        return VisitorAction.Continue

    def visit_document_end(self) -> None:
        self.validate_comments()
        self.update_parent_comment_ids()
        self.validate_editable_ranges()

    def visit_editable_range_end(self, editableRangeEnd: EditableRangeEnd) -> VisitorAction:
        item = self.get_or_create_editable_range_validator_item(editableRangeEnd.id)
        if item.has_end or not item.has_start:
            # Got a duplicate end or got and end without a start, remove.
            editableRangeEnd.remove()
            return VisitorAction.SkipThisNode

        item.EditableRangeEnd = editableRangeEnd
        return VisitorAction.Continue

    def visit_editable_range_start(self, editableRangeStart: EditableRangeStart) -> VisitorAction:
        item = self.get_or_create_editable_range_validator_item(editableRangeStart.id)
        if item.has_start:
            # Get a duplicate start, remove.
            editableRangeStart.remove()
            return VisitorAction.SkipThisNode

        item.EditableRangeStart = editableRangeStart
        return VisitorAction.Continue

    def warn_unexpected(self, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(
                WarningInfo(WarningType.UnexpectedContent, WarningSource.Unknown, description)
            )