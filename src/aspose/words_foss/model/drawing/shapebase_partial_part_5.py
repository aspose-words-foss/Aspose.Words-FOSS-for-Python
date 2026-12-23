from __future__ import annotations
import math

from aspose.foundation.base import debug
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.images import imageutil
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from dotnet.drawing import Point
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapesizevalidationhelper
    from aspose.words_foss.model.drawing.wrapside import WrapSide
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapesizevalidationhelper = _lazy_import(globals(), 'shapesizevalidationhelper', 'aspose.words_foss.model.drawing', 'shapesizevalidationhelper')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')


def _divide(numerator: float, denominator: float) -> float:
    # C# double division: a zero divisor gives an infinity or NaN, not an error.
    if denominator != 0.0:
        return numerator / denominator
    if numerator == 0.0 or numerator != numerator:
        return float("nan")
    negative = (numerator < 0.0) != (math.copysign(1.0, denominator) < 0.0)
    return float("-inf") if negative else float("inf")


class ShapeBase_partial_part_5:
    @property
    def aspect_ratio_locked(self) -> bool:
        return self.graphic_data.aspect_ratio_locked

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        self.graphic_data.aspect_ratio_locked = value

    def calculate_not_zero_size(self) -> SizeF:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase

        width = self.width
        height = self.height

        if mathutil.is_zero(width) or mathutil.is_zero(height):
            image_size_core = self.get_shape_image_size()
            if image_size_core is not None and (mathutil.is_zero(width) and mathutil.is_zero(height)):
                width = float(image_size_core.width)
                height = float(image_size_core.height)
            else:
                # This seems to be the value that MS Word uses when image shape size is zero.
                width = ShapeBase.DefaultShapeSize
                height = ShapeBase.DefaultShapeSize

        return SizeF(float(width), float(height))

    @property
    def coord_origin(self) -> Point:
        return Point(self.coord_origin_x, self.coord_origin_y)

    @coord_origin.setter
    def coord_origin(self, value: Point) -> None:
        self.coord_origin_x = value.x
        self.coord_origin_y = value.y

    @property
    def coord_origin_x(self) -> int:
        return self.graphic_data.coord_origin_x

    @coord_origin_x.setter
    def coord_origin_x(self, value: int) -> None:
        self.graphic_data.coord_origin_x = value

    @property
    def coord_origin_y(self) -> int:
        return self.graphic_data.coord_origin_y

    @coord_origin_y.setter
    def coord_origin_y(self, value: int) -> None:
        self.graphic_data.coord_origin_y = value

    def get_shape_image_size(self) -> ImageSizeCore:
        from aspose.words_foss.model.drawing.shape import Shape

        shape = self if isinstance(self, Shape) else None
        if shape is not None and shape.has_image:
            image_data = shape.image_data

            # If an image is linked, but not stored in the document, try to load ImageBytes which will be used to get size.
            image_bytes = image_data.image_bytes if shape.has_image_bytes else image_data.load_image_bytes()

            if image_bytes is not None:
                return imageutil.get_image_size(image_bytes)

        return None

    @property
    def height(self) -> float:
        return float(self.fetch_shape_attr_internal(shapeattr.Height))

    @height.setter
    def height(self, value: float) -> None:
        self.set_height_lock_aspect_ratio_sensitive(value, True)
        # WORDSNET-16362 MSW automation resets relative height while absolute height value changing.
        self.reset_rel_size_value(shapeattr.HeightPercent)

    @property
    def hidden(self) -> bool:
        return self.graphic_data.hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.graphic_data.hidden = value

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self.fetch_shape_attr_internal(shapeattr.HorizontalAlignment))

    @horizontal_alignment.setter
    def horizontal_alignment(self, value: HorizontalAlignment) -> None:
        self.set_shape_attr_internal(shapeattr.HorizontalAlignment, value)

    @property
    def is_layout_in_cell(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.AllowInCell))

    @is_layout_in_cell.setter
    def is_layout_in_cell(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.AllowInCell, value)

    @property
    def is_picture_bullet(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.PictureBullet))

    @is_picture_bullet.setter
    def is_picture_bullet(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.PictureBullet, value)

    @property
    def is_standard_horizontal_rule(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.HRStandard))

    def reset_rel_size_value(self, key: int) -> None:

        if self.shape_pr[key] is not None:
            self.set_shape_attr_internal(key, 0)

    def set_height_core(self, value: float, isThrow: bool) -> None:
        self.graphic_data.set_height_core(value, isThrow)

    def set_height_lock_aspect_ratio_sensitive(self, value: float, isThrow: bool) -> None:
        valid_height = shapesizevalidationhelper.validate_dimension(self, value, isThrow, "height")

        # If LockAspectRatio is set, we have to set width and height proportionally.
        if self.aspect_ratio_locked:
            calc_size = self.calculate_not_zero_size()
            ratio = _divide(valid_height, calc_size.height)
            self.set_width_core(
                shapesizevalidationhelper.validate_dimension(self, calc_size.width * ratio, isThrow, "width"),
                isThrow,
            )

        self.set_height_core(valid_height, isThrow)

    def set_width_core(self, value: float, isThrow: bool) -> None:
        self.graphic_data.set_width_core(value, isThrow)

    def set_width_lock_aspect_ratio_sensitive(self, value: float, isThrow: bool) -> None:
        valid_width = shapesizevalidationhelper.validate_dimension(self, value, isThrow, "width")

        # If LockAspectRatio is set, we have to set width and height proportionally.
        if self.aspect_ratio_locked:
            calc_size = self.calculate_not_zero_size()
            ratio = _divide(valid_width, calc_size.width)
            self.set_height_core(
                shapesizevalidationhelper.validate_dimension(self, calc_size.height * ratio, isThrow, "height"),
                isThrow,
            )

        self.set_width_core(valid_width, isThrow)

    @property
    def size(self) -> SizeF:
        return SizeF(float(self.width), float(self.height))

    @property
    def vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self.fetch_shape_attr_internal(shapeattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: VerticalAlignment) -> None:
        self.set_shape_attr_internal(shapeattr.VerticalAlignment, value)

    @property
    def width(self) -> float:
        return float(self.fetch_shape_attr_internal(shapeattr.Width))

    @width.setter
    def width(self, value: float) -> None:
        self.set_width_lock_aspect_ratio_sensitive(value, True)
        self.reset_rel_size_value(shapeattr.WidthPercent)

    @property
    def wrap_side(self) -> WrapSide:
        return WrapSide(self.fetch_shape_attr_internal(shapeattr.WrapSide))

    @wrap_side.setter
    def wrap_side(self, value: WrapSide) -> None:
        self.set_shape_attr_internal(shapeattr.WrapSide, value)