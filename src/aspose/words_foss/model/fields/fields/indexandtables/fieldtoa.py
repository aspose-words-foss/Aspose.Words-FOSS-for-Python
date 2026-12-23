from __future__ import annotations
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoa_partial_part_1 import FieldToa_partial_part_1

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark


class FieldToa(FieldToa_partial_part_1, Field, IFieldCodeTokenInfoProvider):
    __bookmark_name_switch: str = "\\b"
    __entry_category_switch: str = "\\c"
    __sequence_separator_switch: str = "\\d"
    __entry_separator_switch: str = "\\e"
    __remove_entry_formatting_switch: str = "\\f"
    __page_range_separator_switch: str = "\\g"
    __heading_switch: str = "\\h"
    __page_number_list_separator_switch: str = "\\l"
    __use_passim_switch: str = "\\p"
    __sequence_name_switch: str = "\\s"
    __category_number_not_found_error: str = "Error! Category number not found."
    __no_table_of_authorities_entries_found_error: str = "No table of authorities entries found."
    __no_bookmark_name_given_error: str = "Error! No bookmark name given."
    __bookmark_not_defined_error: str = "Error! Bookmark not defined."

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__bookmark_name_switch)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__bookmark_name_switch, value)

    @property
    def entry_category(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__entry_category_switch)

    @entry_category.setter
    def entry_category(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(FieldToa.__entry_category_switch, value)

    @property
    def entry_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__entry_separator_switch)

    @entry_separator.setter
    def entry_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__entry_separator_switch, value)

    def fetch_bookmark(self, bookmarkName: str) -> 'Bookmark':
        if bookmarkName == "":
            return None

        document = self.fetch_document()
        bookmark = document.range.bookmarks[bookmarkName]

        if bookmark is None:
            return None

        if bookmark.bookmark_start.get_ancestor(NodeType.Body) is None:
            return None

        return bookmark

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if (
            switchName == FieldToa.__remove_entry_formatting_switch
            or switchName == FieldToa.__use_passim_switch
            or switchName == FieldToa.__heading_switch
        ):
            return FieldSwitchType.Flag
        elif (
            switchName == FieldToa.__bookmark_name_switch
            or switchName == FieldToa.__entry_category_switch
            or switchName == FieldToa.__sequence_separator_switch
            or switchName == FieldToa.__entry_separator_switch
            or switchName == FieldToa.__page_range_separator_switch
            or switchName == FieldToa.__page_number_list_separator_switch
            or switchName == FieldToa.__sequence_name_switch
        ):
            return FieldSwitchType.HasArgument
        else:
            return FieldSwitchType.Unknown

    @property
    def has_bookmark_name_switch(self) -> bool:
        return self.field_code_cache.has_switch(FieldToa.__bookmark_name_switch)

    @property
    def page_number_list_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__page_number_list_separator_switch)

    @page_number_list_separator.setter
    def page_number_list_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__page_number_list_separator_switch, value)

    @property
    def page_range_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__page_range_separator_switch)

    @page_range_separator.setter
    def page_range_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__page_range_separator_switch, value)

    @property
    def remove_entry_formatting(self) -> bool:
        return self.field_code_cache.has_switch(FieldToa.__remove_entry_formatting_switch)

    @remove_entry_formatting.setter
    def remove_entry_formatting(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldToa.__remove_entry_formatting_switch, value)

    @property
    def sequence_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__sequence_name_switch)

    @sequence_name.setter
    def sequence_name(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__sequence_name_switch, value)

    @property
    def sequence_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldToa.__sequence_separator_switch)

    @sequence_separator.setter
    def sequence_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldToa.__sequence_separator_switch, value)

    @property
    def use_heading(self) -> bool:
        return self.field_code_cache.has_switch(FieldToa.__heading_switch)

    @use_heading.setter
    def use_heading(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldToa.__heading_switch, value)

    @property
    def use_passim(self) -> bool:
        return self.field_code_cache.has_switch(FieldToa.__use_passim_switch)

    @use_passim.setter
    def use_passim(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldToa.__use_passim_switch, value)