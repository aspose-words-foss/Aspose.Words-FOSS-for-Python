from __future__ import annotations

import copy

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.settings.odsofieldmappingtype import OdsoFieldMappingType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    OdsoFieldMappingType = _lazy_import(globals(), 'OdsoFieldMappingType', 'aspose.words_foss.model.settings.odsofieldmappingtype', 'OdsoFieldMappingType')


class OdsoFieldMapData:
    def __init__(self) -> None:
        self.__column: int = 0
        self.__dynamic_address: bool = False
        self.__language: Language = Language.EnglishUS
        self.__mapped_name: str = ""
        self.__name: str = ""
        self.__type: OdsoFieldMappingType = OdsoFieldMappingType.Default

    def clone(self) -> OdsoFieldMapData:
        return copy.copy(self)

    @property
    def column(self) -> int:
        return self.__column

    @column.setter
    def column(self, value: int) -> None:
        if not OdsoFieldMapData.is_column_valid(value):
            raise ArgumentOutOfRangeException("value")
        self.__column = value

    @property
    def dynamic_address(self) -> bool:
        return self.__dynamic_address

    @dynamic_address.setter
    def dynamic_address(self, value: bool) -> None:
        self.__dynamic_address = value

    @staticmethod
    def is_column_valid(value: int) -> bool:
        return value >= 0

    @property
    def language(self) -> Language:
        return self.__language

    @language.setter
    def language(self, value: Language) -> None:
        self.__language = value

    @property
    def mapped_name(self) -> str:
        return self.__mapped_name

    @mapped_name.setter
    def mapped_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__mapped_name = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__name = value

    def set_column_safe(self, value: int) -> None:
        if OdsoFieldMapData.is_column_valid(value):
            self.__column = value

    @property
    def type_(self) -> OdsoFieldMappingType:
        return self.__type

    @type_.setter
    def type_(self, value: OdsoFieldMappingType) -> None:
        self.__type = value

    type = type_
