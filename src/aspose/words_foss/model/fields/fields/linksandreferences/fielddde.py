from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldDde(Field, IFieldCodeTokenInfoProvider):
    __prog_id_argument_index: int = 0
    __source_full_name_argument_index: int = 1
    __source_item_argument_index: int = 2
    __auto_update_switch: str = "\\a"
    __insert_as_bitmap_switch: str = "\\b"
    __is_linked_switch: str = "\\d"
    __insert_as_html_switch: str = "\\h"
    __insert_as_picture_switch: str = "\\p"
    __insert_as_rtf_switch: str = "\\r"
    __insert_as_text_switch: str = "\\t"
    __insert_as_unicode_switch: str = "\\u"

    @property
    def auto_update(self) -> bool:
        return self.field_code_cache.has_switch(self.__auto_update_switch)

    @auto_update.setter
    def auto_update(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__auto_update_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__auto_update_switch,
            self.__insert_as_bitmap_switch,
            self.__is_linked_switch,
            self.__insert_as_html_switch,
            self.__insert_as_picture_switch,
            self.__insert_as_rtf_switch,
            self.__insert_as_text_switch,
            self.__insert_as_unicode_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def insert_as_bitmap(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_bitmap_switch)

    @insert_as_bitmap.setter
    def insert_as_bitmap(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_bitmap_switch, value)

    @property
    def insert_as_html(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_html_switch)

    @insert_as_html.setter
    def insert_as_html(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_html_switch, value)

    @property
    def insert_as_picture(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_picture_switch)

    @insert_as_picture.setter
    def insert_as_picture(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_picture_switch, value)

    @property
    def insert_as_rtf(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_rtf_switch)

    @insert_as_rtf.setter
    def insert_as_rtf(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_rtf_switch, value)

    @property
    def insert_as_text(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_text_switch)

    @insert_as_text.setter
    def insert_as_text(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_text_switch, value)

    @property
    def insert_as_unicode(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_as_unicode_switch)

    @insert_as_unicode.setter
    def insert_as_unicode(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_as_unicode_switch, value)

    @property
    def is_linked(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_linked_switch)

    @is_linked.setter
    def is_linked(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_linked_switch, value)

    @property
    def prog_id(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__prog_id_argument_index)

    @prog_id.setter
    def prog_id(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__prog_id_argument_index, value)

    @property
    def source_full_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__source_full_name_argument_index)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__source_full_name_argument_index, value)

    @property
    def source_item(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__source_item_argument_index)

    @source_item.setter
    def source_item(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__source_item_argument_index, value)