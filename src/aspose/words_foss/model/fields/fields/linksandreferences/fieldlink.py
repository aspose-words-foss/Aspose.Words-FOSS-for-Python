from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldLink(Field, IFieldCodeTokenInfoProvider):
    ProgIdArgumentIndex: int = 0
    SourceFullNameArgumentIndex: int = 1
    SourceItemArgumentIndex: int = 2
    AutoUpdateSwitch: str = "\\a"
    InsertAsBitmapSwitch: str = "\\b"
    IsLinkedSwitch: str = "\\d"
    FormatUpdateTypeSwitch: str = "\\f"
    InsertAsHtmlSwitch: str = "\\h"
    InsertAsPictureSwitch: str = "\\p"
    InsertAsRtfSwitch: str = "\\r"
    InsertAsTextSwitch: str = "\\t"
    InsertAsUnicodeSwitch: str = "\\u"

    @property
    def auto_update(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.AutoUpdateSwitch)

    @auto_update.setter
    def auto_update(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.AutoUpdateSwitch, value)

    @property
    def format_update_type(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldLink.FormatUpdateTypeSwitch)

    @format_update_type.setter
    def format_update_type(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(FieldLink.FormatUpdateTypeSwitch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            FieldLink.AutoUpdateSwitch,
            FieldLink.InsertAsBitmapSwitch,
            FieldLink.IsLinkedSwitch,
            FieldLink.InsertAsHtmlSwitch,
            FieldLink.InsertAsPictureSwitch,
            FieldLink.InsertAsRtfSwitch,
            FieldLink.InsertAsTextSwitch,
            FieldLink.InsertAsUnicodeSwitch,
        ):
            return FieldSwitchType.Flag
        if switchName == FieldLink.FormatUpdateTypeSwitch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def insert_as_bitmap(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsBitmapSwitch)

    @insert_as_bitmap.setter
    def insert_as_bitmap(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsBitmapSwitch, value)

    @property
    def insert_as_html(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsHtmlSwitch)

    @insert_as_html.setter
    def insert_as_html(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsHtmlSwitch, value)

    @property
    def insert_as_picture(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsPictureSwitch)

    @insert_as_picture.setter
    def insert_as_picture(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsPictureSwitch, value)

    @property
    def insert_as_rtf(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsRtfSwitch)

    @insert_as_rtf.setter
    def insert_as_rtf(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsRtfSwitch, value)

    @property
    def insert_as_text(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsTextSwitch)

    @insert_as_text.setter
    def insert_as_text(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsTextSwitch, value)

    @property
    def insert_as_unicode(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.InsertAsUnicodeSwitch)

    @insert_as_unicode.setter
    def insert_as_unicode(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.InsertAsUnicodeSwitch, value)

    @property
    def is_linked(self) -> bool:
        return self.field_code_cache.has_switch(FieldLink.IsLinkedSwitch)

    @is_linked.setter
    def is_linked(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldLink.IsLinkedSwitch, value)

    @property
    def prog_id(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldLink.ProgIdArgumentIndex)

    @prog_id.setter
    def prog_id(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldLink.ProgIdArgumentIndex, value)

    @property
    def source_full_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldLink.SourceFullNameArgumentIndex)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldLink.SourceFullNameArgumentIndex, value)

    @property
    def source_item(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldLink.SourceItemArgumentIndex)

    @source_item.setter
    def source_item(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldLink.SourceItemArgumentIndex, value)