from __future__ import annotations
from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel
    from aspose.words_foss.model.lists.listlevel import ListLevel
else:
    HtmlModelListLevel = _lazy_import(globals(), 'HtmlModelListLevel', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel', 'HtmlModelListLevel')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


class HtmlModelList:
    def __init__(self, list: List, startedAtListLevelNumber: int) -> None:

        self.__list: List = list
        self.__started_at_list_level_number: int = startedAtListLevelNumber

        self.__model_list_levels: list[HtmlModelListLevel] = [None] * ListLevel.MaxLevels

        for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
            model_list_level = HtmlModelListLevel(list.list_levels[i])
            self.__model_list_levels[i] = model_list_level

    def add_list_item(self, listLevelNumber: int) -> None:

        for i in range(ListLevel.MinLevel, listLevelNumber):
            model_list_level = self.get_list_level(i)
            if not model_list_level.has_list_items:
                model_list_level.add_list_item()

        current_model_list_level = self.get_list_level(listLevelNumber)
        current_model_list_level.add_list_item()

        for i in range(listLevelNumber + 1, ListLevel.MaxLevels):
            model_list_level = self.get_list_level(i)
            model_list_level.delete_all_list_items()

    def get_list_level(self, listLevelNumber: int) -> HtmlModelListLevel:

        return self.__model_list_levels[listLevelNumber]

    @property
    def list(self) -> List:
        return self.__list

    @property
    def started_at_list_level_number(self) -> int:
        return self.__started_at_list_level_number