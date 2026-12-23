from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class HtmlCurrentNumberValuePropertyValue(IHtmlModelListLevelPropertyValue):

    def __init__(self, currentNumberValue: int) -> None:
        self.__current_number_value: int = currentNumberValue

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_number_value_set) or (
            self.__current_number_value == modelListLevel.number_value
        )

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_number_value_set:
            modelListLevel.number_value = self.__current_number_value