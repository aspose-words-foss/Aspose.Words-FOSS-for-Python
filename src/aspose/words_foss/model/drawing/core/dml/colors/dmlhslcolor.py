from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlHslColor(DmlColor):
    def __init__(self) -> None:
        super().__init__()
        self.__hue: DmlAngle = DmlAngle()
        self.__luminance: float = 0.0
        self.__saturation: float = 0.0

    def clone(self) -> DmlColor:
        result = DmlHslColor()
        result.saturation = self.saturation
        result.luminance = self.luminance
        result.hue = self.hue
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.HslColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        hsl = HSLColor(self.hue.value_in_degrees / 360.0, self.saturation, self.luminance)
        return hsl.to_dr_color()

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return (
            value.hue == self.hue
            and mathutil.are_equal(value.luminance, self.luminance)
            and mathutil.are_equal(value.saturation, self.saturation)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= hash(self.hue.value)
        hash_code ^= hash(self.luminance)
        hash_code ^= hash(self.saturation)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def hue(self) -> DmlAngle:
        return self.__hue

    @hue.setter
    def hue(self, value: DmlAngle) -> None:
        self.__hue = value

    @property
    def luminance(self) -> float:
        return self.__luminance

    @luminance.setter
    def luminance(self, value: float) -> None:
        self.__luminance = value

    @property
    def saturation(self) -> float:
        return self.__saturation

    @saturation.setter
    def saturation(self, value: float) -> None:
        self.__saturation = value