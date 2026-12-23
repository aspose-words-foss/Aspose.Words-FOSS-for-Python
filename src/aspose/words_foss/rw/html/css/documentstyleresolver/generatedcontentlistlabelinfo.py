from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary


class GeneratedContentListLabelInfo:
    def __init__(self, numberFormat: str, levelNumberToNumberValueMap: IntToIntDictionary, levelNumberToNumberStyleMap: IntToIntDictionary) -> None:

        self.__number_format = numberFormat
        self.__level_number_to_number_value_map = levelNumberToNumberValueMap
        self.__level_number_to_number_style_map = levelNumberToNumberStyleMap

    @property
    def level_number_to_number_style_map(self) -> IntToIntDictionary:
        return self.__level_number_to_number_style_map

    @property
    def level_number_to_number_value_map(self) -> IntToIntDictionary:
        return self.__level_number_to_number_value_map

    @property
    def number_format(self) -> str:
        return self.__number_format