from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.linksandreferences.ifieldincludetextcode import IFieldIncludeTextCode
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater import FieldIncludeTextUpdater
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    FieldIncludeTextUpdater = _lazy_import(globals(), 'FieldIncludeTextUpdater', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater', 'FieldIncludeTextUpdater')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldInclude(Field, IFieldCodeTokenInfoProvider, IFieldIncludeTextCode):
    __bookmark_name_index: int = 1
    __lock_fields_switch: str = "\\!"
    __text_converter_switch: str = "\\c"

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_index, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__lock_fields_switch:
            return FieldSwitchType.Flag
        if switchName == self.__text_converter_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def lock_fields(self) -> bool:
        return self.field_code_cache.has_switch(self.__lock_fields_switch)

    @lock_fields.setter
    def lock_fields(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__lock_fields_switch, value)

    @property
    def namespace_mappings(self) -> str:
        return None

    @property
    def source_full_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.source_full_name_argument_index)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.source_full_name_argument_index, value)

    @property
    def source_full_name_argument_index(self) -> int:
        return 0

    @property
    def text_converter(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__text_converter_switch)

    @text_converter.setter
    def text_converter(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__text_converter_switch, value)

    def update_core(self) -> FieldUpdateAction:
        return FieldIncludeTextUpdater.update(self)

    @property
    def x_path(self) -> str:
        return None

    @property
    def xsl_transformation(self) -> str:
        return None