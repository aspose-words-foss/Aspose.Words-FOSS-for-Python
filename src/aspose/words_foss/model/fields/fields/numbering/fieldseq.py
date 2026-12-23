from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')

if TYPE_CHECKING:
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction


class FieldSeq(Field, IFieldCodeTokenInfoProvider):
    __sequence_identifier_argument_index: int = 0
    __bookmark_name_argument_index: int = 1
    __insert_closest_preceding_number_switch: str = "\\c"
    __hide_field_result_switch: str = "\\h"
    __insert_next_number_switch: str = "\\n"
    __reset_number_switch: str = "\\r"
    __reset_heading_level_switch: str = "\\s"

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_argument_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_argument_index, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__insert_closest_preceding_number_switch,
            self.__hide_field_result_switch,
            self.__insert_next_number_switch,
        ):
            return FieldSwitchType.Flag
        if switchName in (
            self.__reset_number_switch,
            self.__reset_heading_level_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def has_bookmark_name(self) -> bool:
        return stringutil.has_chars(self.bookmark_name)

    @property
    def has_reset_heading_level_switch(self) -> bool:
        return self.field_code_cache.has_switch(self.__reset_heading_level_switch)

    @property
    def has_reset_number_switch(self) -> bool:
        return self.field_code_cache.has_switch(self.__reset_number_switch)

    @property
    def hide_field_result(self) -> bool:
        return self.field_code_cache.has_switch(self.__hide_field_result_switch)

    @hide_field_result.setter
    def hide_field_result(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__hide_field_result_switch, value)

    @property
    def insert_closest_preceding_number(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_closest_preceding_number_switch)

    @insert_closest_preceding_number.setter
    def insert_closest_preceding_number(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_closest_preceding_number_switch, value)

    @property
    def insert_next_number(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_next_number_switch)

    @insert_next_number.setter
    def insert_next_number(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_next_number_switch, value)

    def is_bookmark_missing(self, bookmarkCache: "BookmarkCache") -> bool:
        # SPEED Get a bookmark from a cache.
        return self.has_bookmark_name and (bookmarkCache[self.bookmark_name] is None)

    def is_error(self, bookmarkCache: "BookmarkCache") -> bool:
        return (
            self.is_out_of_main_text_and_not_valid
            or self.is_sequence_identifier_missing
            or self.is_bookmark_missing(bookmarkCache)
        )

    @property
    def is_out_of_main_text_and_not_valid(self) -> bool:
        # According to Word's behaviour and MS MVP's statements on the internet, a SEQ located outside
        # of the main document only works if the \c switch is present.
        return (self.start.get_ancestor(NodeType.Body) is None) and not self.insert_closest_preceding_number

    @property
    def is_sequence_identifier_missing(self) -> bool:
        return not stringutil.has_chars(self.sequence_identifier)

    @property
    def reset_heading_level(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__reset_heading_level_switch)

    @reset_heading_level.setter
    def reset_heading_level(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__reset_heading_level_switch, value)

    @property
    def reset_heading_level_as_int_32(self) -> "NullableInt32":
        return self.field_code_cache.get_switch_argument_as_int_32(self.__reset_heading_level_switch)

    @property
    def reset_number(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__reset_number_switch)

    @reset_number.setter
    def reset_number(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__reset_number_switch, value)

    @property
    def reset_number_as_int_32(self) -> "NullableInt32":
        return self.field_code_cache.get_switch_argument_as_int_32(self.__reset_number_switch)

    @property
    def sequence_identifier(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__sequence_identifier_argument_index)

    @sequence_identifier.setter
    def sequence_identifier(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__sequence_identifier_argument_index, value)

    def update_core(self) -> "FieldUpdateAction":
        from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider

        if self.is_out_of_main_text_and_not_valid:
            return FieldUpdateActionInsertErrorMessage(self, "Error! Main Document Only.")

        if self.is_sequence_identifier_missing:
            return FieldUpdateActionInsertErrorMessage(self, "Error! No sequence specified.")

        if self.is_bookmark_missing(self.updater.bookmark_cache):
            return FieldUpdateActionInsertErrorMessage(self, Bookmark.ErrorBookmarkNotDefined)

        # All numeric formatting switches prevents field result from being hidden.
        if self.hide_field_result and self.format.general_formats.get_numeric_format() == GeneralFormat.None_:
            return FieldUpdateActionApplyResult(self, "")

        self.updater.data_providers.ensure(FieldSeqDataProvider(self.updater))

        value = self.updater.data_providers.get_value(self)

        return FieldUpdateActionApplyResult(self, value)