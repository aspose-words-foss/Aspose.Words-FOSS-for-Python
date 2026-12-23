from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists import listlevel
else:
    listlevel = _lazy_import(globals(), 'listlevel', 'aspose.words_foss.model.lists', 'listlevel')


class HtmlListLevelId:
    def __init__(self, htmlListLevelNumber: int) -> None:

        magnitude = abs(htmlListLevelNumber)
        divisor = abs(listlevel.ListLevel.MaxLevels)
        sign = -1 if htmlListLevelNumber < 0 else 1
        divisor_sign = -1 if listlevel.ListLevel.MaxLevels < 0 else 1

        self.__list_level_number = sign * (magnitude % divisor)
        self.__html_list_level_number = htmlListLevelNumber
        self.__list_nested_level = sign * divisor_sign * (magnitude // divisor)

    @property
    def html_list_level_number(self) -> int:
        return self.__html_list_level_number

    @property
    def list_level_number(self) -> int:
        return self.__list_level_number

    @property
    def list_nested_level(self) -> int:
        return self.__list_nested_level