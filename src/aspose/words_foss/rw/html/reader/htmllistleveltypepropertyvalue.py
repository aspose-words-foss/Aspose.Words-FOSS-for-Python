from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType


class HtmlListLevelTypePropertyValue(IHtmlModelListLevelPropertyValue):
    def __init__(self, listLevelType: HtmlModelListLevelType) -> None:
        self.__list_level_type: HtmlModelListLevelType = listLevelType

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_list_level_type_set) or (
            self.__list_level_type == modelListLevel.list_level_type
        )

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_list_level_type_set:
            modelListLevel.list_level_type = self.__list_level_type