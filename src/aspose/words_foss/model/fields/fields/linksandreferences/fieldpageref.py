from __future__ import annotations


from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
    from aspose.words_foss.model.nodes.node import Node
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')


class FieldPageRef(Field, IFieldCodeTokenInfoProvider):
    __bookmark_node: Node = None
    __bookmark_name_argument_index: int = 0
    InsertHyperlinkSwitch: str = "\\h"
    __insert_relative_position_switch: str = "\\p"

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_argument_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_argument_index, value)

    @property
    def bookmark_name_has_chars(self) -> bool:
        return stringutil.has_chars(self.bookmark_name)

    @property
    def bookmark_node(self) -> Node:
        if self.__bookmark_node is None or self.__bookmark_node.parent_node is None:
            if not self.bookmark_name_has_chars:
                return None

            # SPEED Get a bookmark from a cache.
            bookmark = fieldutil.get_cached_bookmark(self, self.bookmark_name)
            if bookmark is None:
                return None

            self.__bookmark_node = bookmark.bookmark_start

        return self.__bookmark_node

    @bookmark_node.setter
    def bookmark_node(self, value: Node) -> None:
        self.__bookmark_node = value

    def get_chapter_title_node(self) -> Node:
        bookmark = fieldutil.get_cached_bookmark(self, self.bookmark_name)

        bookmark_start = bookmark.bookmark_start
        bookmark_end = bookmark.bookmark_end

        if bookmark_start.parent_node is bookmark_end.parent_node:
            return bookmark_start

        for node in bookmark.get_node_range():
            if isinstance(node, Inline):
                return node

        return bookmark_start

    @staticmethod
    def get_on_page_n_string(pageNumber: int) -> str:
        return "on page " + str(pageNumber)

    def get_page_number_format_section(self) -> Section:
        node = self.bookmark_node
        return node.get_ancestor(NodeType.Section) if node is not None else None

    def get_relative_position(self, bookmarkPage: Int32Constant) -> str:
        # (int) cast of a double: truncates toward zero and saturates, NaN gives 0.
        double_value = bookmarkPage.value_double
        if double_value != double_value:
            bookmark_page_value = 0
        elif double_value >= 2147483647:
            bookmark_page_value = 2147483647
        elif double_value <= -2147483648:
            bookmark_page_value = -2147483648
        else:
            bookmark_page_value = int(double_value)

        # FOSS: the relative position ("above"/"below") requires the layout engine to know on which page
        # this field is rendered relative to the bookmark. Without layout, fall back to the absolute
        # "on page N" wording, consistent with the unavailable-relative-position path above.
        return FieldPageRef.get_on_page_n_string(bookmark_page_value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.InsertHyperlinkSwitch or switchName == self.__insert_relative_position_switch:
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def insert_hyperlink(self) -> bool:
        return self.field_code_cache.has_switch(self.InsertHyperlinkSwitch)

    @insert_hyperlink.setter
    def insert_hyperlink(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.InsertHyperlinkSwitch, value)

    @property
    def insert_relative_position(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_relative_position_switch)

    @insert_relative_position.setter
    def insert_relative_position(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_relative_position_switch, value)

    def update_core(self) -> FieldUpdateAction:
        if not self.bookmark_name_has_chars:
            return FieldUpdateActionInsertErrorMessage(self, "Error! No bookmark name given.")

        value = self.updater.data_providers.get_value(self)
        if value is None:
            if self.bookmark_node is None:
                return FieldUpdateActionInsertErrorMessage(self, "Error! Bookmark not defined.")
            return None

        if self.insert_relative_position:
            # Specifying some number format makes the field ignore relative position.
            is_format_specified = (
                self.format.general_formats.get_numeric_format() != GeneralFormat.None_
            ) or self.field_code_cache.has_switch("\\#")
            if not is_format_specified:
                return FieldUpdateActionApplyResult(self, self.get_relative_position(value))

        return FieldUpdateActionApplyResult(self, value)