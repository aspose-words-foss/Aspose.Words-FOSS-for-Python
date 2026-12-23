from __future__ import annotations
import ctypes
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')


def _to_float32(value: float) -> float:
    return ctypes.c_float(value).value


def _to_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


class ShapeBase_partial_part_6:

    @property
    def bounds(self) -> RectangleF:
        return RectangleF(float(self.left), float(self.top), float(self.width), float(self.height))

    @bounds.setter
    def bounds(self, value: RectangleF) -> None:
        self.left = value.left
        self.top = value.top
        self.set_width_core(value.width, False)
        self.set_height_core(value.height, False)

    @property
    def has_drawing_extensions(self) -> bool:
        return (self.shape_pr.contains(shapeattr.RelativeWidth)
                or self.shape_pr.contains(shapeattr.RelativeHeight))

    @property
    def height_percent(self) -> object:
        return self.get_direct_shape_attr_internal(shapeattr.HeightPercent)

    @property
    def height_relative(self) -> float:
        if self.shape_pr[shapeattr.HeightPercent] is None:
            return 0.0
        return _to_float32(int(self.height_percent) / 10)

    @height_relative.setter
    def height_relative(self, value: float) -> None:
        value = _to_float32(value)
        if value < 0:
            raise InvalidOperationException("HeightRelative cannot be set to a negative value.")
        if value == 0:
            self.shape_pr.remove(shapeattr.RelativeHeight)
            self.shape_pr.remove(shapeattr.HeightPercent)
        else:
            self.set_shape_attr_internal(
                shapeattr.HeightPercent,
                _to_int32(_to_float32(value * 10)))
            if self.shape_pr[shapeattr.RelativeHeight] is None:
                self.relative_vertical_size = RelativeVerticalSize.Margin

    @property
    def left(self) -> float:
        return float(self.fetch_shape_attr_internal(shapeattr.Left))

    @left.setter
    def left(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.Left, value)

    @property
    def left_percent(self) -> object:
        return self.get_direct_shape_attr_internal(shapeattr.LeftPercent)

    @property
    def left_relative(self) -> float:
        if self.shape_pr[shapeattr.LeftPercent] is None:
            return 0.0
        return _to_float32(int(self.left_percent) / 10)

    @left_relative.setter
    def left_relative(self, value: float) -> None:
        value = _to_float32(value)
        if value == 0:
            self.shape_pr.remove(shapeattr.LeftPercent)
        else:
            self.set_shape_attr_internal(
                shapeattr.LeftPercent,
                _to_int32(_to_float32(value * 10)))

    def local_to_parent(self, value: PointF) -> PointF:
        x = _to_float32(value.x - self.coord_origin.x)
        y = _to_float32(value.y - self.coord_origin.y)

        if not mathutil.is_zero(self.coord_size.width):
            width_factor = _to_float32(self.width / self.coord_size.width)
        else:
            width_factor = 1.0
        if not mathutil.is_zero(self.coord_size.height):
            height_factor = _to_float32(self.height / self.coord_size.height)
        else:
            height_factor = 1.0

        x = _to_float32(x * width_factor)
        y = _to_float32(y * height_factor)

        x = _to_float32(x + _to_float32(self.left))
        y = _to_float32(y + _to_float32(self.top))

        return PointF(x, y)

    @property
    def relative_horizontal_size(self) -> RelativeHorizontalSize:
        return RelativeHorizontalSize(self.fetch_shape_attr_internal(shapeattr.RelativeWidth))

    @relative_horizontal_size.setter
    def relative_horizontal_size(self, value: RelativeHorizontalSize) -> None:
        self.set_shape_attr_internal(shapeattr.RelativeWidth, value)

    @property
    def relative_vertical_size(self) -> RelativeVerticalSize:
        return RelativeVerticalSize(self.fetch_shape_attr_internal(shapeattr.RelativeHeight))

    @relative_vertical_size.setter
    def relative_vertical_size(self, value: RelativeVerticalSize) -> None:
        self.set_shape_attr_internal(shapeattr.RelativeHeight, value)

    @property
    def top(self) -> float:
        return float(self.fetch_shape_attr_internal(shapeattr.Top))

    @top.setter
    def top(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.Top, value)

    @property
    def top_percent(self) -> object:
        return self.get_direct_shape_attr_internal(shapeattr.TopPercent)

    @property
    def top_relative(self) -> float:
        if self.shape_pr[shapeattr.TopPercent] is None:
            return 0.0
        return _to_float32(int(self.top_percent) / 10)

    @top_relative.setter
    def top_relative(self, value: float) -> None:
        value = _to_float32(value)
        if value == 0:
            self.shape_pr.remove(shapeattr.TopPercent)
        else:
            self.set_shape_attr_internal(
                shapeattr.TopPercent,
                _to_int32(_to_float32(value * 10)))

    @property
    def width_percent(self) -> object:
        return self.get_direct_shape_attr_internal(shapeattr.WidthPercent)

    @property
    def width_relative(self) -> float:
        if self.shape_pr[shapeattr.WidthPercent] is None:
            return 0.0
        return _to_float32(int(self.width_percent) / 10)

    @width_relative.setter
    def width_relative(self, value: float) -> None:
        value = _to_float32(value)
        if value < 0:
            raise InvalidOperationException("WidthRelative cannot be set to a negative value.")
        if value == 0:
            self.shape_pr.remove(shapeattr.RelativeWidth)
            self.shape_pr.remove(shapeattr.WidthPercent)
        else:
            self.set_shape_attr_internal(
                shapeattr.WidthPercent,
                _to_int32(_to_float32(value * 10)))
            if self.shape_pr[shapeattr.RelativeWidth] is None:
                self.relative_horizontal_size = RelativeHorizontalSize.Margin