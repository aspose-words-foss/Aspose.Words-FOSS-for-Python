from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.ttglyphpoint import TTGlyphPoint
else:
    TTGlyphPoint = _lazy_import(globals(), 'TTGlyphPoint', 'aspose.foundation.fonts.truetype.ttglyphpoint', 'TTGlyphPoint')


class TTGlyphPointCollection:
    def __init__(self) -> None:
        self.__points: list[TTGlyphPoint] = []
        self.__x_min: int = 2147483647
        self.__x_max: int = -2147483648
        self.__y_min: int = 2147483647
        self.__y_max: int = -2147483648

    def add(self, x: int, y: int, isOnCurve: bool, isEndOfContour: bool) -> None:
        point = TTGlyphPoint(x, y, isOnCurve, isEndOfContour)
        # WORDSNET-25135 There should not be two end of contour points. If such case occurs just ignore the second end of contour point.
        last = self.last_point
        if last is not None and last.is_end_of_contour and point.is_end_of_contour:
            return

        self.__points.append(point)
        self.__x_min = min(x, self.__x_min)
        self.__x_max = max(x, self.__x_max)
        self.__y_min = min(y, self.__y_min)
        self.__y_max = max(y, self.__y_max)

    @property
    def count(self) -> int:
        return len(self.__points)

    @property
    def last_point(self) -> TTGlyphPoint:
        return self[len(self.__points) - 1]

    def translate_points(self, xOffset: int, yOffset: int) -> None:
        for point in self.__points:
            point.translate(xOffset, yOffset)

    @property
    def x_max(self) -> int:
        return self.__x_max

    @x_max.setter
    def x_max(self, value: int) -> None:
        self.__x_max = value

    @property
    def x_min(self) -> int:
        return self.__x_min

    @x_min.setter
    def x_min(self, value: int) -> None:
        self.__x_min = value

    @property
    def y_max(self) -> int:
        return self.__y_max

    @y_max.setter
    def y_max(self, value: int) -> None:
        self.__y_max = value

    @property
    def y_min(self) -> int:
        return self.__y_min

    @y_min.setter
    def y_min(self, value: int) -> None:
        self.__y_min = value

    def __getitem__(self, index: int) -> TTGlyphPoint:
        if 0 <= index < len(self.__points):
            return self.__points[index]
        return None