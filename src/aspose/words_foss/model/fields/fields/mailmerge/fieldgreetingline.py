from __future__ import annotations
from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.mailmerge import mergefieldutil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    mergefieldutil = _lazy_import(globals(), 'mergefieldutil', 'aspose.words_foss.model.fields.fields.mailmerge', 'mergefieldutil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldGreetingLine(Field, IFieldCodeTokenInfoProvider):
    __placeholders_to_fields_map: StringToObjDictionary[str] = StringToObjDictionary(False)
    __valid_formats: list[str] = [
    '<<_TITLE0_>><<_LAST0_>>', '<<_TITLE0_>><<and _TITLE1_>><<_LAST0_>>',
    '<<_TITLE0_>><<_FIRST0_>><<_LAST0_>><<_SUFFIX0_>>',
    '<<_TITLE0_>><<_NICK0_>><<_LAST0_>><<_SUFFIX0_>>',
    '<<_FIRST0_>><<_LAST0_>><<_SUFFIX0_>>', '<<_NICK0_>><<_LAST0_>><<_SUFFIX0_>>',
    '<<_FIRST0_>><<and _FIRST1_>><<_LAST0_>>', '<<_NICK0_>><<and _FIRST1_>><<_LAST0_>>',
    '<<_FIRST0_>>', '<<_NICK0_>>', '<<_FIRST0_>><<and _FIRST1_>>', '<<_NICK0_>><<and _FIRST1_>>',
    '<<Mr. and Mrs. _LAST0_>>',
]
    __alternate_text_switch: str = "\\e"
    __name_format_switch: str = "\\f"
    __language_id_switch: str = "\\l"

    @classmethod
    def _static_init(cls) -> None:
        # Found at http://msdn.microsoft.com/en-us/library/ff532312(v=office.12).aspx.
        cls.__placeholders_to_fields_map.add("TITLE0", "Courtesy Title")
        cls.__placeholders_to_fields_map.add("NICK0", "Nickname")
        cls.__placeholders_to_fields_map.add("FIRST0", "First Name")
        cls.__placeholders_to_fields_map.add("LAST0", "Last Name")
        cls.__placeholders_to_fields_map.add("SUFFIX0", "Suffix")
        cls.__placeholders_to_fields_map.add("TITLE1", "Spouse Courtesy Title")
        cls.__placeholders_to_fields_map.add("NICK1", "Spouse Nickname")
        cls.__placeholders_to_fields_map.add("FIRST1", "Spouse First Name")
        cls.__placeholders_to_fields_map.add("LAST1", "Spouse Last Name")

    @property
    def alternate_text(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__alternate_text_switch)

    @alternate_text.setter
    def alternate_text(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__alternate_text_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (self.__alternate_text_switch, self.__name_format_switch, self.__language_id_switch):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__language_id_switch)

    @language_id.setter
    def language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__language_id_switch, value)

    @property
    def name_format(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__name_format_switch)

    @name_format.setter
    def name_format(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__name_format_switch, value)

    def update_core(self) -> FieldUpdateAction:
        return mergefieldutil.process_unused_field(self, "«GreetingLine»")


FieldGreetingLine._static_init()