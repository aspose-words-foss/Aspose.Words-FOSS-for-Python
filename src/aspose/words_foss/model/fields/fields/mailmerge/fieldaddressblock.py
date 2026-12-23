from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fields.mailmerge.mergefieldutil import process_unused_field
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    process_unused_field = _lazy_import(globals(), 'process_unused_field', 'aspose.words_foss.model.fields.fields.mailmerge.mergefieldutil', 'process_unused_field')


class FieldAddressBlock(Field, IFieldCodeTokenInfoProvider):
    __static_init_arg_1: list[str] = [
    'Courtesy Title', 'Nickname', 'First Name', 'Middle Name', 'Last Name', 'Suffix',
    'Spouse Courtesy Title', 'Spouse Nickname', 'Spouse First Name', 'Spouse Middle Name',
    'Spouse Last Name', 'Spouse Suffix', 'Company', 'Address 1', 'Address 2', 'City', 'State',
    'Postal Code', 'Country or Region',
]
    __static_init_arg_0: list[str] = [
    'TITLE0', 'NICK0', 'FIRST0', 'MIDDLE0', 'LAST0', 'SUFFIX0', 'TITLE1', 'NICK1', 'FIRST1',
    'MIDDLE1', 'LAST1', 'SUFFIX1', 'COMPANY', 'STREET1', 'STREET2', 'CITY', 'STATE', 'POSTAL',
    'COUNTRY',
]
    __format_address_on_country_or_region_switch: str = "\\d"
    __include_country_or_region_name_switch: str = "\\c"
    __excluded_country_or_region_name_switch: str = "\\e"
    __name_and_address_format_switch: str = "\\f"
    __language_id_switch: str = "\\l"
    __placeholders_to_fields_map: StringToObjDictionary[str] = StringToObjDictionary[str](False)

    @classmethod
    def _static_init(cls) -> None:
        # Found at http://msdn.microsoft.com/en-us/library/ff531301(office.12).aspx.
        for table_index in range(len(cls.__static_init_arg_0)):
            cls.__placeholders_to_fields_map.add(
                cls.__static_init_arg_0[table_index],
                cls.__static_init_arg_1[table_index],
            )

    @property
    def excluded_country_or_region_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(
            self.__excluded_country_or_region_name_switch)

    @excluded_country_or_region_name.setter
    def excluded_country_or_region_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__excluded_country_or_region_name_switch, value)

    @property
    def format_address_on_country_or_region(self) -> bool:
        return self.field_code_cache.has_switch(self.__format_address_on_country_or_region_switch)

    @format_address_on_country_or_region.setter
    def format_address_on_country_or_region(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__format_address_on_country_or_region_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__format_address_on_country_or_region_switch:
            return FieldSwitchType.Flag
        if switchName in (
            self.__include_country_or_region_name_switch,
            self.__excluded_country_or_region_name_switch,
            self.__name_and_address_format_switch,
            self.__language_id_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def include_country_or_region_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(
            self.__include_country_or_region_name_switch)

    @include_country_or_region_name.setter
    def include_country_or_region_name(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__include_country_or_region_name_switch, value)

    @property
    def language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__language_id_switch)

    @language_id.setter
    def language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__language_id_switch, value)

    @property
    def name_and_address_format(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__name_and_address_format_switch)

    @name_and_address_format.setter
    def name_and_address_format(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__name_and_address_format_switch, value)

    def update_core(self) -> FieldUpdateAction:
        return process_unused_field(self, "«AddressBlock»")


FieldAddressBlock._static_init()