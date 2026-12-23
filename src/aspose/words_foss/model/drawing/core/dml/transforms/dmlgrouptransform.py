from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drmatrix import DrMatrix
    from aspose.foundation.skia.system.drawing.drawing2d.matrixorder import MatrixOrder
    from dotnet.drawing import PointF
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrMatrix = _lazy_import(globals(), 'DrMatrix', 'aspose.foundation.drawing.drmatrix', 'DrMatrix')
    MatrixOrder = _lazy_import(globals(), 'MatrixOrder', 'aspose.foundation.skia.system.drawing.drawing2d.matrixorder', 'MatrixOrder')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')


class DmlGroupTransform(DmlTransform):

    def __init__(self) -> None:
        super().__init__()
        self.__child_height: float = 0.0
        self.__child_width: float = 0.0
        self.__child_x: float = 0.0
        self.__child_y: float = 0.0

    @property
    def child_height(self) -> float:
        return self.__child_height

    @child_height.setter
    def child_height(self, value: float) -> None:
        self.__child_height = value

    @property
    def child_top_left(self) -> PointF:
        return PointF(float(self.child_x), float(self.child_y))

    @child_top_left.setter
    def child_top_left(self, value: PointF) -> None:
        self.child_x = value.x
        self.child_y = value.y

    @property
    def child_width(self) -> float:
        return self.__child_width

    @child_width.setter
    def child_width(self, value: float) -> None:
        self.__child_width = value

    @property
    def child_x(self) -> float:
        return self.__child_x

    @child_x.setter
    def child_x(self, value: float) -> None:
        self.__child_x = value

    @property
    def child_y(self) -> float:
        return self.__child_y

    @child_y.setter
    def child_y(self, value: float) -> None:
        self.__child_y = value

    @property
    def children_center_point(self) -> PointF:
        # WORDSNET-16025 If child width or length is zero, parent size should be used for calculation center point.
        width = self.width if self.child_width == 0 else self.child_width
        length = self.height if self.child_height == 0 else self.child_height
        return PointF(float(self.child_x + width / 2.0), float(self.child_y + length / 2.0))

    def clone(self) -> DmlTransform:
        result = DmlGroupTransform()
        self.copy_to(result)
        return result

    @overload
    def copy_to(self, target: DmlGroupTransform, /) -> None: ...

    @overload
    def copy_to(self, target: DmlTransform, /) -> None: ...

    def copy_to(self, target: DmlGroupTransform | DmlTransform, /) -> None:
        DmlTransform.copy_to(self, target)
        if not isinstance(target, DmlGroupTransform):
            return
        target.__child_height = self.__child_height
        target.__child_width = self.__child_width
        target.__child_x = self.__child_x
        target.__child_y = self.__child_y

    def create_children_fit_matrix(self, scaleX: float, scaleY: float) -> DrMatrix:
        scale_matrix = DrMatrix()
        child_center = self.children_center_point
        group_center = self.center_point

        # We should translate around center of child area.
        scale_matrix.translate(-child_center.x, -child_center.y, MatrixOrder.Append)
        scale_matrix.scale(float(scaleX), float(scaleY), MatrixOrder.Append)

        # Do offset to fill group by child area
        scale_matrix.translate(group_center.x, group_center.y, MatrixOrder.Append)
        return scale_matrix

    def create_fit_transformation(self) -> DrMatrix:
        length_ratio = self.get_length_ratio()
        width_ratio = self.get_width_ratio()

        translate_x = float(self.x - width_ratio * self.child_x)
        translate_y = float(self.y - length_ratio * self.child_y)

        return DrMatrix(
            width_ratio, 0.0,
            0.0, length_ratio,
            translate_x, translate_y)

    def create_render_transform(self) -> DrMatrix:
        matrix = self.create_fit_transformation()
        rotate_flip_transform = self.create_rotate_flip_transformation()
        matrix.multiply(rotate_flip_transform, MatrixOrder.Append)
        return matrix

    def fit_children_area(self) -> None:
        self.child_width = self.width
        self.child_height = self.height

        self.child_x = self.x
        self.child_y = self.y

    def get_length_ratio(self) -> float:
        # If the starting shape has zero width (e.g., it is a vertical line),
        # then the cx attribute of a:ext is ignored and the horizontal scaling is skipped.
        # Similarly, if the starting shape has zero height, then the cy attribute
        # of a:ext is ignored and the vertical scaling is skipped.
        if mathutil.is_zero(self.height) or mathutil.is_zero(self.child_height):
            return 1.0
        else:
            return float(self.height / self.child_height)

    def get_width_ratio(self) -> float:
        # If the starting shape has zero width (e.g., it is a vertical line),
        # then the cx attribute of a:ext is ignored and the horizontal scaling is skipped.
        # Similarly, if the starting shape has zero height, then the cy attribute
        # of a:ext is ignored and the vertical scaling is skipped.
        if mathutil.is_zero(self.width) or mathutil.is_zero(self.child_width):
            return 1.0
        else:
            return float(self.width / self.child_width)

    def offset(self, dx: float, dy: float) -> None:
        DmlTransform.offset(self, dx, dy)
        self.__child_x += dx
        self.__child_y += dy

    def scale(self, xscale: float, yscale: float) -> None:
        if xscale == 1.0 and yscale == 1.0:
            return

        DmlTransform.scale(self, xscale, yscale)

        self.__child_width *= xscale
        self.__child_height *= yscale

    @property
    def x_offset(self) -> float:
        return self.x - self.child_x

    @property
    def x_scale(self) -> float:
        return self.get_width_ratio()

    @property
    def y_offset(self) -> float:
        return self.y - self.child_y

    @property
    def y_scale(self) -> float:
        return self.get_length_ratio()