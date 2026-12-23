from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlPercentageRgbColor(DmlColor):
    def __init__(self) -> None:
        super().__init__()
        self.__r: float = 0.0
        self.__g: float = 0.0
        self.__b: float = 0.0

    @property
    def b(self) -> float:
        return self.__b

    @b.setter
    def b(self, value: float) -> None:
        self.__b = value

    def clone(self) -> DmlColor:
        result: DmlPercentageRgbColor = DmlPercentageRgbColor()
        result.r = self.r
        result.g = self.g
        result.b = self.b
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.PercentageRgbColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        r = mathutil.double_to_int(self.r * 255.0)
        g = mathutil.double_to_int(self.g * 255.0)
        b = mathutil.double_to_int(self.b * 255.0)
        return DrColor(r, g, b)

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlPercentageRgbColor = obj

        return (mathutil.are_equal(value.r, self.r)
                and mathutil.are_equal(value.g, self.g)
                and mathutil.are_equal(value.b, self.b))

    @property
    def g(self) -> float:
        return self.__g

    @g.setter
    def g(self, value: float) -> None:
        self.__g = value

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        hash_value ^= hash(self.r)
        hash_value ^= hash(self.g)
        hash_value ^= hash(self.b)
        return hash_value

    @property
    def r(self) -> float:
        return self.__r

    @r.setter
    def r(self, value: float) -> None:
        self.__r = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()