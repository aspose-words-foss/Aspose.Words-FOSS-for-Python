import math
from typing import overload

from aspose.foundation.drawing import drmatrix
from aspose.foundation.skia.system.drawing.drawing2d import matrixorder
from dotnet.drawing import PointF, RectangleF, SizeF
from aspose.foundation.collections.auto.pointflist import PointFList

Tolerance: float = 0.001


def equals_paper_size(size1: SizeF, size2: SizeF, isLandscape: bool, tolerance: float) -> bool:
    if isLandscape:
        if (abs(size1.width - size2.height) <= tolerance) and (abs(size1.height - size2.width) <= tolerance):
            return True
    else:
        if (abs(size1.width - size2.width) <= tolerance) and (abs(size1.height - size2.height) <= tolerance):
            return True
    return False


@overload
def get_bounds(rectPoints: list[PointF], /) -> RectangleF: ...
@overload
def get_bounds(list: PointFList, array: list[PointF], /) -> RectangleF: ...
def get_bounds(rectPoints: list[PointF] | PointFList, array: list[PointF] = ..., /) -> RectangleF:
    # A call with one argument is GetBounds(null, rectPoints) in the C#.
    if array is ...:
        points_list = None
        points_array = rectPoints
    else:
        points_list = rectPoints
        points_array = array
    # WORDSNET-7424.
    # Return RectangleF.Empty as bound for empty rectangle.
    if points_list is None and points_array is None:
        return RectangleF.empty
    point_count = points_list.count if points_list is not None else len(points_array)
    if point_count == 0:
        return RectangleF.empty
    point0 = points_list[0] if points_list is not None else points_array[0]
    max_x = point0.x
    min_x = max_x
    max_y = point0.y
    min_y = max_y
    for i in range(1, point_count):
        point = points_list[i] if points_list is not None else points_array[i]
        if point.x > max_x:
            max_x = point.x
        elif point.x < min_x:
            min_x = point.x
        if point.y > max_y:
            max_y = point.y
        elif point.y < min_y:
            min_y = point.y
    return RectangleF(min_x, min_y, max_x - min_x, max_y - min_y)


def get_center_point(rect: RectangleF) -> PointF:
    return PointF(rect.x + (rect.width / 2.0), rect.y + (rect.height / 2.0))


def get_distance_between_points(point1: PointF, point2: PointF) -> float:
    d_x = point1.x - point2.x
    d_y = point1.y - point2.y
    return math.sqrt((d_x * d_x) + (d_y * d_y))


def get_rect_points(rect: RectangleF) -> list[PointF]:
    return [
        PointF(rect.left, rect.top),
        PointF(rect.right, rect.top),
        PointF(rect.right, rect.bottom),
        PointF(rect.left, rect.bottom),
    ]


def get_rotated_rectangle_bounds(rect: RectangleF, angle: float) -> RectangleF:
    return get_bounds(get_rotated_rectangle_points(rect, angle))


def get_rotated_rectangle_points(rect: RectangleF, angle: float) -> list[PointF]:
    # Prepare the transformation matrix.
    transformer = drmatrix.DrMatrix()
    transformer.rotate_at(angle, get_center_point(rect), matrixorder.MatrixOrder.Prepend)

    # Convert the rectangle into points array.
    rect_points = get_rect_points(rect)

    # Rotate the rectangle.
    transformer.transform_points(rect_points)

    return rect_points