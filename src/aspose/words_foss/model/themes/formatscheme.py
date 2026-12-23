from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.themes.effectstyle import EffectStyle
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill


def _checked_index(count: int, index: int) -> int:
    # An index past the end gives the last element; a negative one raises, as the List indexer does.
    if index >= count:
        index = count - 1
    if index < 0:
        from dotnet.exceptions import ArgumentOutOfRangeException

        raise ArgumentOutOfRangeException(
            "index",
            "Index was out of range. Must be non-negative and less than the size of the collection.",
        )
    return index


class FormatScheme:
    def __init__(self) -> None:
        self.__background_fill_styles: list[DmlFill] = []
        self.__fill_styles: list[DmlFill] = []
        self.__line_styles: list["DmlOutline"] = []
        self.__effect_styles: list[EffectStyle] = []
        self.__name: str = None

    def add_background_fill_style(self, fillStyle: DmlFill) -> int:
        self.__background_fill_styles.append(fillStyle)
        return len(self.__background_fill_styles) - 1

    def add_effect_style(self, effectStyle: EffectStyle) -> int:
        self.__effect_styles.append(effectStyle)
        return len(self.__effect_styles) - 1

    def add_fill_style(self, fillStyle: DmlFill) -> int:
        self.__fill_styles.append(fillStyle)
        return len(self.__fill_styles) - 1

    def add_line_style(self, lineStyle: "DmlOutline") -> int:
        self.__line_styles.append(lineStyle)
        return len(self.__line_styles) - 1

    @property
    def background_fill_style_count(self) -> int:
        return len(self.__background_fill_styles)

    def clone(self) -> "FormatScheme":
        lhs = copy.copy(self)

        lhs.__background_fill_styles = [fill.clone() for fill in self.__background_fill_styles]
        lhs.__fill_styles = [fill.clone() for fill in self.__fill_styles]
        lhs.__line_styles = [outline.clone() for outline in self.__line_styles]
        lhs.__effect_styles = list(self.__effect_styles)

        return lhs

    @property
    def effect_style_count(self) -> int:
        return len(self.__effect_styles)

    @property
    def fill_style_count(self) -> int:
        return len(self.__fill_styles)

    def get_background_fill_style(self, index: int) -> DmlFill:
        count = len(self.__background_fill_styles)
        if count == 0:
            return DmlNoFill()
        return self.__background_fill_styles[_checked_index(count, index)]

    def get_effect_style(self, index: int) -> EffectStyle:
        count = len(self.__effect_styles)
        if count == 0:
            return EffectStyle()
        return self.__effect_styles[_checked_index(count, index)]

    def get_fill_style(self, index: int) -> DmlFill:
        count = len(self.__fill_styles)
        if count == 0:
            return DmlNoFill()
        return self.__fill_styles[_checked_index(count, index)]

    def get_line_style(self, index: int) -> "DmlOutline":
        count = len(self.__line_styles)
        if count == 0:
            from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline

            return DmlOutline()  # Return outline with no fill.
        return self.__line_styles[_checked_index(count, index)]

    @property
    def line_style_count(self) -> int:
        return len(self.__line_styles)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value