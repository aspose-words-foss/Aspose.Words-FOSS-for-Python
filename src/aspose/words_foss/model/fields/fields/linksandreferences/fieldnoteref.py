from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fieldutil import get_cached_bookmark
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldresult.noderangefieldresult import NodeRangeFieldResult
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldRefUtil = _lazy_import(globals(), 'FieldRefUtil', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil', 'FieldRefUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    get_cached_bookmark = _lazy_import(globals(), 'get_cached_bookmark', 'aspose.words_foss.model.fields.fieldutil', 'get_cached_bookmark')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRangeFieldResult = _lazy_import(globals(), 'NodeRangeFieldResult', 'aspose.words_foss.model.fields.fieldresult.noderangefieldresult', 'NodeRangeFieldResult')


class FieldNoteRef(Field, IFieldCodeTokenInfoProvider):
    __bookmark_name_argument_index: int = 0
    __insert_reference_mark_switch: str = "\\f"
    __insert_hyperlink_switch: str = "\\h"
    __insert_relative_position_switch: str = "\\p"
    __no_bookmark_name_given_error_message: str = "Error! No bookmark name given."
    __bookmark_not_defined_error_message: str = "Error! Bookmark not defined."

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_argument_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_argument_index, value)

    def get_reference_mark_run(self, footnote: Footnote) -> Run:
        # FOSS
        return None

    def get_relative_position_run(self, bookmark: Bookmark) -> Run:
        if self.insert_relative_position and not self.is_in_header_footer:
            position = " " + FieldRefUtil.get_relative_bookmark_position(self, bookmark)
            return Run(self.document, position)

        return None

    def get_result_range(self, bookmark: Bookmark, footnote: Footnote) -> NodeRange:
        para = Paragraph(self.document)

        start = self.get_reference_mark_run(footnote)
        if start is None:
            return None

        para.append_child(start)

        end = self.get_relative_position_run(bookmark)
        if end is not None:
            para.append_child(end)
        else:
            end = start

        return NodeRange(start, end)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__insert_reference_mark_switch,
            self.__insert_hyperlink_switch,
            self.__insert_relative_position_switch,
        ):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def insert_hyperlink(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_hyperlink_switch)

    @insert_hyperlink.setter
    def insert_hyperlink(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_hyperlink_switch, value)

    @property
    def insert_reference_mark(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_reference_mark_switch)

    @insert_reference_mark.setter
    def insert_reference_mark(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_reference_mark_switch, value)

    @property
    def insert_relative_position(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_relative_position_switch)

    @insert_relative_position.setter
    def insert_relative_position(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_relative_position_switch, value)

    def update_core(self) -> FieldUpdateAction:
        if not stringutil.has_chars(self.bookmark_name):
            return FieldUpdateActionInsertErrorMessage(self, self.__no_bookmark_name_given_error_message)

        bookmark = get_cached_bookmark(self, self.bookmark_name)
        if bookmark is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__bookmark_not_defined_error_message)

        footnotes = NodeFinder.find_nodes(bookmark.get_node_range(), NodeType.Footnote)
        if len(footnotes) == 0:
            return FieldUpdateActionInsertErrorMessage(self, self.__bookmark_not_defined_error_message)

        footnote = footnotes[0]

        node_range = self.get_result_range(bookmark, footnote)
        if node_range is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__bookmark_not_defined_error_message)

        return FieldUpdateActionApplyResult(self, NodeRangeFieldResult(node_range))