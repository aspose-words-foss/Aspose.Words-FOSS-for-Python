from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class HtmlNumberFormatPropertyValue(IHtmlModelListLevelPropertyValue):
    def __init__(self, numberFormat: str) -> None:
        self.__number_format: str = numberFormat

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_number_format_set) or (
            self.__number_format == modelListLevel.number_format
        )

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_number_format_set:
            modelListLevel.number_format = self.__number_format