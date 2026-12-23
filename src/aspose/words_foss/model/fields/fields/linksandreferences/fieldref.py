from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    FieldRefUtil = _lazy_import(globals(), 'FieldRefUtil', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil', 'FieldRefUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class FieldRef(Field, IFieldCodeTokenInfoProvider, IMergeFieldSurrogate):
    __bookmark_name_argument_index = 0
    __number_separator_switch = "\\d"
    __include_note_or_comment_switch = "\\f"
    InsertHyperlinkSwitch = "\\h"
    __insert_paragraph_number_switch = "\\n"
    __insert_relative_position_switch = "\\p"
    __insert_paragraph_number_in_relative_context_switch = "\\r"
    __suppress_non_delimiters_switch = "\\t"
    __insert_paragraph_number_in_full_context_switch = "\\w"
    __no_bookmark_name_given_error_message = "Error! No bookmark name given."
    __reference_source_not_found_error_message = "Error! Reference source not found."

    def adjust_bookmark_range_if_needed(self, bookmarkRange: NodeRange) -> NodeRange:
        if self.insert_paragraph_number_or_relative_position:
            return bookmarkRange

        # MS Word copies whole field result even if bookmark range does not include whole field.
        return FieldRef.include_incomplete_fields(bookmarkRange)

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_argument_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_argument_index, value)

    def can_work_as_merge_field(self) -> bool:
        return True

    def get_merge_field_name(self) -> str:
        return self.bookmark_name

    def get_paragraph_number_or_relative_position(self, bookmark: Bookmark, bookmarkParagraph: Paragraph) -> str:
        # It seems like the trailing dot is the only thing that does not go to the REF field. That is, "11."
        # becomes "11", but "11.2" stays "11.2" and "11*" stays "11*". Maybe need to investigate more.
        if self.insert_paragraph_number:
            return FieldRefUtil.get_paragraph_number(
                self,
                bookmark,
                bookmarkParagraph,
                self.suppress_non_delimiters,
                self.insert_relative_position)

        if self.insert_paragraph_number_in_relative_context:
            return FieldRefUtil.get_paragraph_number_in_relative_context(
                self,
                bookmark,
                bookmarkParagraph,
                self.start.parent_paragraph,
                self.suppress_non_delimiters,
                self.number_separator,
                self.insert_relative_position)

        if self.insert_paragraph_number_in_full_context:
            return FieldRefUtil.get_paragraph_number_in_full_context(
                self,
                bookmark,
                bookmarkParagraph,
                self.suppress_non_delimiters,
                self.number_separator,
                self.insert_relative_position)

        if self.insert_relative_position:
            return FieldRefUtil.get_relative_bookmark_position(self, bookmark)

        return None

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__include_note_or_comment_switch,
            self.InsertHyperlinkSwitch,
            self.__insert_paragraph_number_switch,
            self.__insert_relative_position_switch,
            self.__insert_paragraph_number_in_relative_context_switch,
            self.__suppress_non_delimiters_switch,
            self.__insert_paragraph_number_in_full_context_switch,
        ):
            return FieldSwitchType.Flag

        if switchName == self.__number_separator_switch:
            return FieldSwitchType.HasArgument

        return FieldSwitchType.Unknown

    def get_update_stage(self) -> FieldUpdateStage:
        is_paragraph_number_in_any_context = self.insert_paragraph_number_in_any_context
        if not is_paragraph_number_in_any_context and self.insert_relative_position:
            return FieldUpdateStage.MainLoop

        return FieldRefUtil.get_field_update_stage(self, self.bookmark_name, is_paragraph_number_in_any_context)

    @staticmethod
    def include_incomplete_fields(range: NodeRange) -> NodeRange:
        depth = 0
        field_start = None
        field_end = None

        for node in range:
            node_type = node.node_type
            if node_type == NodeType.FieldStart:
                if depth == 0:
                    field_start = node
                depth += 1
            elif node_type == NodeType.FieldEnd:
                if depth != 0:
                    depth -= 1
                else:
                    field_end = node

                if depth == 0:
                    field_start = None

        if field_start is None and field_end is None:
            return range

        range_start = field_end.get_field().start if field_end is not None else None

        range_end = field_start.get_field().end if field_start is not None else None

        return NodeRange(
            range_start if range_start is not None else range.start.node,
            range_start is not None or range.is_start_included,
            range_end if range_end is not None else range.end.node,
            range_end is not None or range.is_end_included,
        )

    @property
    def include_note_or_comment(self) -> bool:
        return self.field_code_cache.has_switch(self.__include_note_or_comment_switch)

    @include_note_or_comment.setter
    def include_note_or_comment(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__include_note_or_comment_switch, value)

    @property
    def insert_hyperlink(self) -> bool:
        return self.field_code_cache.has_switch(self.InsertHyperlinkSwitch)

    @insert_hyperlink.setter
    def insert_hyperlink(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.InsertHyperlinkSwitch, value)

    @property
    def insert_paragraph_number(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_switch)

    @insert_paragraph_number.setter
    def insert_paragraph_number(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_switch, value)

    @property
    def insert_paragraph_number_in_any_context(self) -> bool:
        return (
            self.insert_paragraph_number
            or self.insert_paragraph_number_in_relative_context
            or self.insert_paragraph_number_in_full_context
        )

    @property
    def insert_paragraph_number_in_full_context(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_in_full_context_switch)

    @insert_paragraph_number_in_full_context.setter
    def insert_paragraph_number_in_full_context(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_in_full_context_switch, value)

    @property
    def insert_paragraph_number_in_relative_context(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_in_relative_context_switch)

    @insert_paragraph_number_in_relative_context.setter
    def insert_paragraph_number_in_relative_context(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_in_relative_context_switch, value)

    @property
    def insert_paragraph_number_or_relative_position(self) -> bool:
        return self.insert_paragraph_number_in_any_context or self.insert_relative_position

    @property
    def insert_relative_position(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_relative_position_switch)

    @insert_relative_position.setter
    def insert_relative_position(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_relative_position_switch, value)

    def is_merge_value_required(self) -> bool:
        return True

    @property
    def number_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__number_separator_switch)

    @number_separator.setter
    def number_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__number_separator_switch, value)

    @property
    def suppress_non_delimiters(self) -> bool:
        return self.field_code_cache.has_switch(self.__suppress_non_delimiters_switch)

    @suppress_non_delimiters.setter
    def suppress_non_delimiters(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__suppress_non_delimiters_switch, value)

    def update_core(self) -> FieldUpdateAction:
        # WORDSNET-6330 Exception is thrown on bookmark seek if name of bookmark is not specified.
        if not stringutil.has_chars(self.bookmark_name):
            return FieldUpdateActionInsertErrorMessage(self, self.__no_bookmark_name_given_error_message)

        # SPEED Get a bookmark from a cache.
        bookmark = fieldutil.get_cached_bookmark(self, self.bookmark_name)
        if bookmark is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__reference_source_not_found_error_message)

        # WORDSNET-22358 Get bookmark node range before old field result is removed because bookmark may be inside.
        bookmark_range = bookmark.get_node_range()
        if bookmark_range.is_void:
            return FieldUpdateActionInsertErrorMessage(self, self.__reference_source_not_found_error_message)

        bookmark_range = self.adjust_bookmark_range_if_needed(bookmark_range)

        bookmark_paragraph, has_bookmark_in_result = FieldRefUtil.begin_field_update(
            self, bookmark, self.insert_paragraph_number_in_any_context)

        result = self.get_paragraph_number_or_relative_position(bookmark, bookmark_paragraph)
        if result is not None:
            return FieldUpdateActionApplyResult(self, result)


        return FieldRefUtil.end_field_update(
            self,
            bookmark,
            bookmark_range,
            bookmark_paragraph,
            has_bookmark_in_result,
            self.include_note_or_comment)