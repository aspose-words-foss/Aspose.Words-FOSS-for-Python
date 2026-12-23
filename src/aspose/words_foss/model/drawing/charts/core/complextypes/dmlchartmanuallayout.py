from __future__ import annotations

import copy
import math

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode import LayoutMode
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget import LayoutTarget
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    LayoutMode = _lazy_import(globals(), 'LayoutMode', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode', 'LayoutMode')
    LayoutTarget = _lazy_import(globals(), 'LayoutTarget', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget', 'LayoutTarget')


class DmlChartManualLayout(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__height: float = math.nan
        self.__height_mode: LayoutMode = LayoutMode.Factor
        self.__layout_target: LayoutTarget = LayoutTarget.Outer
        self.__width: float = math.nan
        self.__width_mode: LayoutMode = LayoutMode.Factor
        self.__left: float = math.nan
        self.__left_mode: LayoutMode = LayoutMode.Factor
        self.__top: float = math.nan
        self.__top_mode: LayoutMode = LayoutMode.Factor

    def clone(self) -> DmlChartManualLayout:
        lhs: DmlChartManualLayout = copy.copy(self)
        lhs.extensions = self.clone_extensions()
        return lhs

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (
            mathutil.are_equal(self.height, value.height)
            and self.height_mode == value.height_mode
            and self.layout_target == value.layout_target
            and mathutil.are_equal(self.width, value.width)
            and self.width_mode == value.width_mode
            and mathutil.are_equal(self.left, value.left)
            and self.left_mode == value.left_mode
            and mathutil.are_equal(self.top, value.top)
            and self.top_mode == value.top_mode
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = 0
        hash_code ^= self.get_hash_of_double(self.height)
        hash_code ^= hash(self.height_mode)
        hash_code ^= hash(self.layout_target)
        hash_code ^= self.get_hash_of_double(self.width)
        hash_code ^= hash(self.width_mode)
        hash_code ^= self.get_hash_of_double(self.left)
        hash_code ^= hash(self.left_mode)
        hash_code ^= self.get_hash_of_double(self.top)
        hash_code ^= hash(self.top_mode)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def get_hash_of_double(value: float) -> int:
        precision = 10
        if math.isnan(value):
            # Python hashes each NaN object apart; .NET gives every NaN one hash.
            return 0
        return hash(round(value, precision))

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = value

    @property
    def height_mode(self) -> LayoutMode:
        return self.__height_mode

    @height_mode.setter
    def height_mode(self, value: LayoutMode) -> None:
        self.__height_mode = value

    @property
    def is_empty(self) -> bool:
        return not (self.is_x_set or self.is_y_set or self.is_width_set or self.is_height_set)

    @property
    def is_height_set(self) -> bool:
        return not math.isnan(self.__height)

    @property
    def is_width_set(self) -> bool:
        return not math.isnan(self.__width)

    @property
    def is_x_set(self) -> bool:
        return not math.isnan(self.__left)

    @property
    def is_y_set(self) -> bool:
        return not math.isnan(self.__top)

    @property
    def layout_target(self) -> LayoutTarget:
        return self.__layout_target

    @layout_target.setter
    def layout_target(self, value: LayoutTarget) -> None:
        self.__layout_target = value

    @property
    def left(self) -> float:
        return self.__left

    @left.setter
    def left(self, value: float) -> None:
        self.__left = value

    @property
    def left_mode(self) -> LayoutMode:
        return self.__left_mode

    @left_mode.setter
    def left_mode(self, value: LayoutMode) -> None:
        self.__left_mode = value

    @property
    def top(self) -> float:
        return self.__top

    @top.setter
    def top(self, value: float) -> None:
        self.__top = value

    @property
    def top_mode(self) -> LayoutMode:
        return self.__top_mode

    @top_mode.setter
    def top_mode(self, value: LayoutMode) -> None:
        self.__top_mode = value

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value

    @property
    def width_mode(self) -> LayoutMode:
        return self.__width_mode

    @width_mode.setter
    def width_mode(self, value: LayoutMode) -> None:
        self.__width_mode = value