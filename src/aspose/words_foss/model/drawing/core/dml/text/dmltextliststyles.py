from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties import DmlParagraphProperties
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    DmlParagraphProperties = _lazy_import(globals(), 'DmlParagraphProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties', 'DmlParagraphProperties')


class DmlTextListStyles:
    def __init__(self) -> None:
        self.__list_level_styles: list[DmlParagraphProperties] = [None] * 9
        for i in range(len(self.__list_level_styles)):
            self.__list_level_styles[i] = DmlParagraphProperties()
            # List styles usually does not have explicitly specified list level.
            # That is why specify list level using inherited attr.
            level_properties = DmlParagraphProperties()
            self.__list_level_styles[i].set_parent_properties(level_properties)
            level_properties.level = i
            if i > 0:
                level_properties.set_parent_properties(self.__list_level_styles[i - 1])
                self.__list_level_styles[i].default_run_properties.set_parent_properties(
                    self.__list_level_styles[i - 1].default_run_properties)

        # Create default properties and link properties to them
        self.__default_paragraph_properties: DmlParagraphProperties = DmlParagraphProperties()
        # For first level it is not required to set list level because it is zero by default.
        self.__list_level_styles[0].set_parent_properties(self.__default_paragraph_properties)
        self.__list_level_styles[0].default_run_properties.set_parent_properties(
            self.__default_paragraph_properties.default_run_properties)

    def clone(self) -> DmlTextListStyles:
        lhs = copy.copy(self)

        lhs.__default_paragraph_properties = self.__default_paragraph_properties.clone()

        lhs.__list_level_styles = [None] * len(self.__list_level_styles)
        for i in range(len(self.__list_level_styles)):
            lhs.__list_level_styles[i] = self.__list_level_styles[i].clone()

        return lhs

    @property
    def default_paragraph_properties(self) -> DmlParagraphProperties:
        return self.__default_paragraph_properties

    def get_text_list_style(self, level: int) -> DmlParagraphProperties:
        if not 0 <= level < len(self.__list_level_styles):
            raise IndexOutOfRangeException()
        return self.__list_level_styles[level]

    @property
    def is_empty(self) -> bool:
        for properties in self.__list_level_styles:
            if (properties is not None) and not properties.is_empty:
                return False
        return True

    @property
    def list_level_1_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[0]

    @property
    def list_level_2_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[1]

    @property
    def list_level_3_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[2]

    @property
    def list_level_4_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[3]

    @property
    def list_level_5_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[4]

    @property
    def list_level_6_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[5]

    @property
    def list_level_7_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[6]

    @property
    def list_level_8_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[7]

    @property
    def list_level_9_style(self) -> DmlParagraphProperties:
        return self.__list_level_styles[8]