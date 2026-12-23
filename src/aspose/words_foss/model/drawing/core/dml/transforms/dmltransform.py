from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drmatrix import DrMatrix
    from aspose.foundation.skia.system.drawing.drawing2d.matrixorder import MatrixOrder
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrMatrix = _lazy_import(globals(), 'DrMatrix', 'aspose.foundation.drawing.drmatrix', 'DrMatrix')
    MatrixOrder = _lazy_import(globals(), 'MatrixOrder', 'aspose.foundation.skia.system.drawing.drawing2d.matrixorder', 'MatrixOrder')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')


class DmlTransform:
    __lazy_empty: DmlTransform = None

    def __init__(self) -> None:
        self.__original_center_point: PointF = PointF.empty
        self.__flip: FlipOrientation = FlipOrientation.None_
        self.__rotation: DmlAngle = DmlAngle()
        self.__vertical_flip: bool = False
        self.__width: float = 0.0
        self.__height: float = 0.0
        self.__x: float = 0.0
        self.__y: float = 0.0

    @property
    def bounding_box(self) -> RectangleF:
        return RectangleF(self.x, self.y, self.width, self.height)

    @property
    def center_point(self) -> PointF:
        return PointF(self.x + self.width / 2.0, self.y + self.height / 2.0)

    def clone(self) -> DmlTransform:
        result = DmlTransform()
        self.copy_to(result)
        return result

    def copy_to(self, target: DmlTransform) -> None:
        target.__flip = self.__flip
        target.__height = self.__height
        target.__rotation = self.__rotation
        target.__vertical_flip = self.__vertical_flip
        target.__width = self.__width
        target.__x = self.__x
        target.__y = self.__y

    def create_fit_transformation(self) -> DrMatrix:
        scale_translate_transform = DrMatrix(1.0, 0.0, 0.0, 1.0, self.x, self.y)
        return scale_translate_transform

    def create_render_transform(self) -> DrMatrix:
        scale_translate_transform = self.create_fit_transformation()
        rotate_flip_transformation = self.create_rotate_flip_transformation()
        scale_translate_transform.multiply(rotate_flip_transformation, MatrixOrder.Append)
        return scale_translate_transform

    def create_rotate_flip_transformation(self) -> DrMatrix:
        rot = DrMatrix()
        transform_point = self.center_point
        rot.translate(-transform_point.x, -transform_point.y, MatrixOrder.Append)

        is_horizontal = (self.flip_orientation == FlipOrientation.Horizontal) or (
            self.flip_orientation == FlipOrientation.Both
        )
        is_vertical = (self.flip_orientation == FlipOrientation.Vertical) or (
            self.flip_orientation == FlipOrientation.Both
        )

        flip_h = -1.0 if is_horizontal else 1.0
        flip_v = -1.0 if is_vertical else 1.0

        rot.scale(flip_h, flip_v, MatrixOrder.Append)
        rot.rotate(self.rotation.value_in_degrees, MatrixOrder.Append)
        rot.translate(transform_point.x, transform_point.y, MatrixOrder.Append)
        return rot

    def equals(self, transform: DmlTransform) -> bool:
        return (
            (transform.__flip == self.__flip)
            and (transform.__vertical_flip == self.__vertical_flip)
            and mathutil.are_equal(transform.__height, self.__height)
            and mathutil.are_equal(transform.__rotation.value, self.__rotation.value)
            and mathutil.are_equal(transform.__width, self.__width)
            and mathutil.are_equal(transform.__x, self.__x)
            and mathutil.are_equal(transform.__y, self.__y)
        )


    @property
    def flip_orientation(self) -> FlipOrientation:
        return self.__flip

    @flip_orientation.setter
    def flip_orientation(self, value: FlipOrientation) -> None:
        self.__flip = value

    def get_extents(self) -> SizeF:
        return SizeF(self.width, self.height)

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = value

    @property
    def is_empty(self) -> bool:
        return self.equals(DmlTransform.g_empty())

    def offset(self, dx: float, dy: float) -> None:
        self.__x += dx
        self.__y += dy

    @property
    def original_center_point(self) -> PointF:
        if self.__original_center_point.is_empty:
            return PointF(self.width / 2.0, self.height / 2.0)
        return self.__original_center_point

    @original_center_point.setter
    def original_center_point(self, value: PointF) -> None:
        self.__original_center_point = value

    @property
    def rotation(self) -> DmlAngle:
        return self.__rotation

    @rotation.setter
    def rotation(self, value: DmlAngle) -> None:
        self.__rotation = value

    def scale(self, xscale: float, yscale: float) -> None:
        self.__width *= xscale
        self.__height *= yscale

    @property
    def top_left(self) -> PointF:
        return PointF(self.x, self.y)

    @top_left.setter
    def top_left(self, value: PointF) -> None:
        self.x = value.x
        self.y = value.y

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value

    @property
    def x(self) -> float:
        return self.__x

    @x.setter
    def x(self, value: float) -> None:
        self.__x = value

    @property
    def x_offset(self) -> float:
        return self.x

    @property
    def x_scale(self) -> float:
        return 1.0

    @property
    def y(self) -> float:
        return self.__y

    @y.setter
    def y(self, value: float) -> None:
        self.__y = value

    @property
    def y_offset(self) -> float:
        return self.y

    @property
    def y_scale(self) -> float:
        return 1.0

    @staticmethod
    def g_empty() -> DmlTransform:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform

        if DmlTransform.__lazy_empty is None:
            DmlTransform.__lazy_empty = DmlGroupTransform()
        return DmlTransform.__lazy_empty