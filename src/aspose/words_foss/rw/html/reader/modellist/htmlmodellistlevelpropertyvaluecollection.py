from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class HtmlModelListLevelPropertyValueCollection(IHtmlModelListLevelPropertyValue):
    def __init__(self) -> None:
        self.__property_values: list[IHtmlModelListLevelPropertyValue] = []

    def add(self, propertyValue: IHtmlModelListLevelPropertyValue) -> None:
        self.__property_values.append(propertyValue)

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        for property_value in self.__property_values:
            if not property_value.can_modify_list_level(modelListLevel):
                return False

        return True

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        for property_value in self.__property_values:
            property_value.modify_list_level(modelListLevel)