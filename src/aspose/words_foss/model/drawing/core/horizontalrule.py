from __future__ import annotations
import math

from aspose.foundation.drawing.drcolor import DrColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class HorizontalRule:
    DefaultColor: DrColor = DrColor.Gray

    def __init__(self, parent: IShapeAttrSource) -> None:
        self.__parent: IShapeAttrSource = parent

    @property
    def align(self) -> HorizontalRuleAlignment:
        return HorizontalRuleAlignment(self.fetch_attr(shapeattr.HRAlign))

    @align.setter
    def align(self, value: HorizontalRuleAlignment) -> None:
        self.set_attr(shapeattr.HRAlign, value)

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_shape_attr(key)

    @property
    def no_shade(self) -> bool:
        return bool(self.fetch_attr(shapeattr.HRNoShade))

    @no_shade.setter
    def no_shade(self, value: bool) -> None:
        self.set_attr(shapeattr.HRNoShade, value)

    @property
    def on(self) -> bool:
        return bool(self.fetch_attr(shapeattr.HROn))

    @on.setter
    def on(self, value: bool) -> None:
        self.set_attr(shapeattr.HROn, value)

    @property
    def percent(self) -> float:
        return HorizontalRule.tenths_percent_to_percent(
            int(self.fetch_attr(shapeattr.HRPct)))

    @percent.setter
    def percent(self, value: float) -> None:
        self.set_percent_core(value, True)

    @staticmethod
    def percent_to_tenths_percent(value: float) -> int:
        v = value * 10.0
        if v != v:
            return 0
        if v >= 2147483647.0:
            return 2147483647
        if v <= -2147483648.0:
            return -2147483648
        return math.trunc(v)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_shape_attr(key, value)

    def set_percent_core(self, value: float, isThrow: bool) -> None:
        value = argumentutil.validate_range(value, 0, 0, 100, 100, isThrow, "percent")
        self.set_attr(shapeattr.HRPct, HorizontalRule.percent_to_tenths_percent(value))

    def set_percent_safe(self, value: float) -> None:
        self.set_percent_core(value, False)

    @property
    def standard(self) -> bool:
        return bool(self.fetch_attr(shapeattr.HRStandard))

    @standard.setter
    def standard(self, value: bool) -> None:
        self.set_attr(shapeattr.HRStandard, value)

    @staticmethod
    def tenths_percent_to_percent(value: int) -> float:
        return value / 10.0