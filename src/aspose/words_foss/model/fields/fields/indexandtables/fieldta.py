from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldTA(Field, IFieldCodeTokenInfoProvider):
    __is_bold_switch: str = "\\b"
    __entry_category_switch: str = "\\c"
    __is_italic_switch: str = "\\i"
    LongCitationSwitch: str = "\\l"
    __page_range_bookmark_name_switch: str = "\\r"
    __short_citation_switch: str = "\\s"

    @property
    def entry_category(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__entry_category_switch)

    @entry_category.setter
    def entry_category(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__entry_category_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (self.__is_bold_switch, self.__is_italic_switch):
            return FieldSwitchType.Flag
        if switchName in (
            self.__entry_category_switch,
            self.LongCitationSwitch,
            self.__page_range_bookmark_name_switch,
            self.__short_citation_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def has_page_range_bookmark_name_switch(self) -> bool:
        return self.field_code_cache.has_switch(self.__page_range_bookmark_name_switch)

    @property
    def is_bold(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_bold_switch)

    @is_bold.setter
    def is_bold(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_bold_switch, value)

    @property
    def is_italic(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_italic_switch)

    @is_italic.setter
    def is_italic(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_italic_switch, value)

    @property
    def long_citation(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.LongCitationSwitch)

    @long_citation.setter
    def long_citation(self, value: str) -> None:
        self.field_code_cache.set_switch(self.LongCitationSwitch, value)

    @property
    def long_citation_range(self) -> NodeRange:
        return self.field_code_cache.get_switch_argument_range(self.LongCitationSwitch)

    @property
    def page_range_bookmark_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_range_bookmark_name_switch)

    @page_range_bookmark_name.setter
    def page_range_bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_range_bookmark_name_switch, value)

    @property
    def short_citation(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__short_citation_switch)

    @short_citation.setter
    def short_citation(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__short_citation_switch, value)