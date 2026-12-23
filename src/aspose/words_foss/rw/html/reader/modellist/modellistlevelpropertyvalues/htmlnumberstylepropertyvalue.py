from __future__ import annotations
from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle


class HtmlNumberStylePropertyValue(IHtmlModelListLevelPropertyValue):
    def __init__(self, numberStyle: NumberStyle) -> None:
        self.__number_style: NumberStyle = numberStyle

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_number_style_set) or (self.__number_style == modelListLevel.number_style)

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_number_style_set:
            modelListLevel.number_style = self.__number_style