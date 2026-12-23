from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.pathtype import PathType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    PathType = _lazy_import(globals(), 'PathType', 'aspose.words_foss.model.drawing.core.pathtype', 'PathType')


class PathInfo:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, pathType: PathType, segmentCount: int, /) -> None: ...
    def __init__(self, pathType: PathType = ..., segmentCount: int = ..., /) -> None:
        if pathType is ...:
            pathType = PathType.Unknown
        if segmentCount is ...:
            segmentCount = 0
        self.__path_type: PathType = pathType
        self.__segment_count: int = segmentCount

    def get_point_count(self) -> int:
        return self.get_points_always() + self.get_points_per_segment() * self.segment_count

    def get_points_always(self) -> int:
        if self.path_type == PathType.MoveTo:
            # This command uses 1 point, but the segment count is 0.
            return 1
        return 0

    def get_points_per_segment(self) -> int:
        path_type = self.path_type
        if path_type == PathType.LineTo:
            return 1
        if path_type == PathType.CurveTo:
            return 3
        if path_type in (PathType.MoveTo, PathType.Close, PathType.End):
            return 0
        if path_type in (
            PathType.AngleEllipseTo,
            PathType.AngleEllipse,
            PathType.ArcTo,
            PathType.Arc,
            PathType.ClockwiseArcTo,
            PathType.ClockwiseArc,
            PathType.EllipticalQuadrantX,
            PathType.EllipticalQuadrantY,
            PathType.QuadraticBezier,
        ):
            # Although some of these commands require 3 or 4 points, they always have segment count
            # equal to the number of points because for escape commands it is the point count.
            return 1
        if path_type in (
            PathType.NoFill,
            PathType.NoLine,
            PathType.EscapeAutoLine,
            PathType.EscapeAutoCurve,
            PathType.EscapeCornerLine,
            PathType.EscapeCornerCurve,
            PathType.EscapeSmoothLine,
            PathType.EscapeSmoothCurve,
            PathType.EscapeSymmetricLine,
            PathType.EscapeSymmetricCurve,
            PathType.EscapeFreeForm,
        ):
            return 0
        if path_type in (PathType.FillColor, PathType.LineColor):
            # My guess.
            return 1
        raise InvalidOperationException("Unrecognized command in geometry path.")

    @property
    def path_type(self) -> PathType:
        return self.__path_type

    @property
    def segment_count(self) -> int:
        return self.__segment_count

    def to_string(self) -> str:
        return f"PathType: {self.path_type.name}, Count: {self.segment_count}"

    def __str__(self) -> str:
        return self.to_string()