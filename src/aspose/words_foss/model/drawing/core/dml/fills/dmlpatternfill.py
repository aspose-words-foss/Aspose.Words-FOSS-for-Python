from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.patterntype import PatternType
else:
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')


class DmlPatternFill(DmlFill):
    def __init__(self) -> None:
        self.__background_color = None
        self.__fill_preset_pattern = PatternType(0)
        self.__foreground_color = None
        super().__init__()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def apply_style_color(self, styleColor: DmlColor) -> None:
        self.foreground_color.apply_style_color(styleColor)
        self.background_color.apply_style_color(styleColor)

    @property
    def background_color(self) -> DmlColor:
        if self.__background_color is None:
            self.__background_color = DmlHexRgbColor()
        return self.__background_color

    @background_color.setter
    def background_color(self, value: DmlColor) -> None:
        self.__background_color = value

    def clone(self) -> DmlFill:
        result = DmlPatternFill()
        result.fill_preset_pattern = self.fill_preset_pattern
        result.background_color = self.background_color.clone()
        result.foreground_color = self.foreground_color.clone()
        return result

    @property
    def dml_color_2_internal(self) -> DmlColor:
        return self.background_color

    @dml_color_2_internal.setter
    def dml_color_2_internal(self, value: DmlColor) -> None:
        self.background_color = value

    @property
    def dml_color_internal(self) -> DmlColor:
        return self.foreground_color

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        self.foreground_color = value

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.PatternFill

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return (value.fill_preset_pattern == self.fill_preset_pattern
                and value.background_color == self.background_color
                and value.foreground_color == self.foreground_color)

    @property
    def fill_preset_pattern(self) -> PatternType:
        return self.__fill_preset_pattern

    @fill_preset_pattern.setter
    def fill_preset_pattern(self, value: PatternType) -> None:
        self.__fill_preset_pattern = value

    @property
    def fill_type(self) -> FillTypeCore:
        return FillTypeCore.Pattern

    @property
    def foreground_color(self) -> DmlColor:
        if self.__foreground_color is None:
            self.__foreground_color = DmlHexRgbColor()
        return self.__foreground_color

    @foreground_color.setter
    def foreground_color(self, value: DmlColor) -> None:
        self.__foreground_color = value

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= int(self.fill_preset_pattern)
        hash_code ^= self.background_color.get_hash_code()
        hash_code ^= self.foreground_color.get_hash_code()
        return hash_code