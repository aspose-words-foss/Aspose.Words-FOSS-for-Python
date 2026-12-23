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


class FieldIncludeText(Field, IFieldCodeTokenInfoProvider, IFieldIncludeTextCode):
    __bookmark_name_index: int = 1
    __lock_fields_switch: str = "\\!"
    __text_converter_switch: str = "\\c"
    __encoding_switch: str = "\\e"
    __mime_type_switch: str = "\\m"
    __namespace_mappings_switch: str = "\\n"
    __xsl_transformation_switch: str = "\\t"
    __x_path_switch: str = "\\x"
    __source_full_name_argument_index: int = 0

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_index, value)

    @property
    def encoding(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__encoding_switch)

    @encoding.setter
    def encoding(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__encoding_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        # DV It is interesting that ECMA has two more switches specified, \e and \m, but they seem to be not recognized
        # in Word and are never mentioned anywhere else.
        if switchName == self.__lock_fields_switch:
            return FieldSwitchType.Flag
        if switchName in (
            self.__text_converter_switch,
            self.__encoding_switch,
            self.__mime_type_switch,
            self.__namespace_mappings_switch,
            self.__xsl_transformation_switch,
            self.__x_path_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def lock_fields(self) -> bool:
        return self.field_code_cache.has_switch(self.__lock_fields_switch)

    @lock_fields.setter
    def lock_fields(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__lock_fields_switch, value)

    @property
    def mime_type(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__mime_type_switch)

    @mime_type.setter
    def mime_type(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__mime_type_switch, value)

    @property
    def namespace_mappings(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__namespace_mappings_switch)

    @namespace_mappings.setter
    def namespace_mappings(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__namespace_mappings_switch, value)

    @property
    def source_full_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__source_full_name_argument_index)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__source_full_name_argument_index, value)

    @property
    def source_full_name_argument_index(self) -> int:
        return self.__source_full_name_argument_index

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
        return self.field_code_cache.get_switch_argument_as_string(self.__x_path_switch)

    @x_path.setter
    def x_path(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__x_path_switch, value)

    @property
    def xsl_transformation(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__xsl_transformation_switch)

    @xsl_transformation.setter
    def xsl_transformation(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__xsl_transformation_switch, value)

    xpath = x_path
