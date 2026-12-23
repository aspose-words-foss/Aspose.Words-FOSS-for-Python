from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class HtmlNextNumberValuePropertyValue(IHtmlModelListLevelPropertyValue):

    def __init__(self, nextNumberValue: int) -> None:
        self.__next_number_value: int = nextNumberValue

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_number_value_set) or (
            self.__next_number_value == modelListLevel.number_value + 1
        )

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_number_value_set:
            modelListLevel.number_value = self.__next_number_value