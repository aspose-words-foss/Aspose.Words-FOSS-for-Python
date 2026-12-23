from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssLengthValue(CssValue):
    def __init__(self, value: float, unit: CssUnit) -> None:
        super().__init__(CssValueType.Length, value)
        self.__value: float = value
        self.__unit: CssUnit = unit

    @staticmethod
    def css_unit_to_string(unit: CssUnit) -> str:
        if unit == CssUnit.In:
            return "in"
        if unit == CssUnit.Cm:
            return "cm"
        if unit == CssUnit.Mm:
            return "mm"
        if unit == CssUnit.Pt:
            return "pt"
        if unit == CssUnit.Pc:
            return "pc"
        if unit == CssUnit.Px:
            return "px"
        if unit == CssUnit.Em:
            return "em"
        if unit == CssUnit.Ex:
            return "ex"
        if unit == CssUnit.Rem:
            return "rem"
        return ""

    def do_equals(self, other: CssValue) -> bool:
        if not isinstance(other, CssLengthValue):
            return False

        tolerance = 0.005  # This accuracy is enough in HTML.
        length = other
        return mathutil.are_equal(self.__value, length.__value, tolerance) and (self.unit == length.unit)

    @property
    def double_value(self) -> float:
        return self.__value

    def get_hash_code(self) -> int:
        # C# unchecked: the int32 product wraps around.
        result = CssValue.get_hash_code(self)
        result = ((result * 397 + 2**31) & 0xFFFFFFFF) - 2**31
        result = result ^ int(self.unit)
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_length(self, unit: CssUnit) -> float:
        length = 0.0
        if unit in (CssUnit.None_, CssUnit.In, CssUnit.Cm, CssUnit.Mm, CssUnit.Pt, CssUnit.Pc, CssUnit.Px):
            length = self.points_to_length(unit)
        elif unit in (CssUnit.Em, CssUnit.Ex, CssUnit.Rem):
            pass
        else:
            pass
        return length

    def get_length_in_points(self) -> float:
        unit = self.unit
        if unit == CssUnit.None_:
            length_in_pt = self.__value
        elif unit == CssUnit.In:
            length_in_pt = convertutilcore.inch_to_point(self.__value)
        elif unit == CssUnit.Cm:
            length_in_pt = convertutilcore.cm_to_point(self.__value)
        elif unit == CssUnit.Mm:
            length_in_pt = convertutilcore.mm_to_point(self.__value)
        elif unit == CssUnit.Pt:
            length_in_pt = self.__value
        elif unit == CssUnit.Pc:
            length_in_pt = self.__value * 12  # 1pc = 12pt.
        elif unit == CssUnit.Px:
            length_in_pt = convertutilcore.pixel_to_point(self.__value)
        elif unit in (CssUnit.Em, CssUnit.Ex, CssUnit.Rem):
            length_in_pt = self.__value
        else:
            length_in_pt = self.__value
        return length_in_pt

    @property
    def is_relative(self) -> bool:
        return (self.unit == CssUnit.Em) or (self.unit == CssUnit.Ex) or (self.unit == CssUnit.Rem)

    def points_to_length(self, unit: CssUnit) -> float:
        length_in_points = self.get_length_in_points()
        if unit == CssUnit.None_:
            length = length_in_points
        elif unit == CssUnit.In:
            length = convertutilcore.point_to_inch(length_in_points)
        elif unit == CssUnit.Cm:
            length = length_in_points / convertutilcore.PointsPerCm
        elif unit == CssUnit.Mm:
            length = length_in_points / convertutilcore.PointsPerMm
        elif unit == CssUnit.Pt:
            length = length_in_points
        elif unit == CssUnit.Pc:
            length = length_in_points / 12  # 1pc = 12pt.
        elif unit == CssUnit.Px:
            length = convertutilcore.point_to_pixel(length_in_points)
        elif unit in (CssUnit.Em, CssUnit.Ex, CssUnit.Rem):
            length = length_in_points
        else:
            length = length_in_points
        return length

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        if sb is Ellipsis:
            builder = StringBuilder()
            self.to_css(builder)
            return builder.to_string()
        sb.append(formatterpal.double_to_str_2_decimals(self.__value))
        sb.append(self.css_unit_to_string(self.unit))
        return None

    @property
    def unit(self) -> CssUnit:
        return self.__unit