from typing import overload


class SimpleGlyfPoint:
    @overload
    def __init__(self, dx: int, dy: int, isOnCurve: bool, isEndOfContour: bool, /) -> None: ...
    @overload
    def __init__(self, dx: int, dy: int, isOnCurve: bool, isEndOfContour: bool, isOverlap: bool, /) -> None: ...
    def __init__(self, dx: int, dy: int, isOnCurve: bool, isEndOfContour: bool, isOverlap: bool = ..., /) -> None:
        if isOverlap is ...:
            isOverlap = False
        self.__DX = dx
        self.__DY = dy
        self.__is_on_curve = isOnCurve
        self.__is_end_of_contour = isEndOfContour
        self.__is_overlap = isOverlap

    @property
    def DX(self) -> int:
        return self.__DX

    @DX.setter
    def DX(self, value: int) -> None:
        self.__DX = value

    @property
    def DY(self) -> int:
        return self.__DY

    @DY.setter
    def DY(self, value: int) -> None:
        self.__DY = value

    @property
    def is_end_of_contour(self) -> bool:
        return self.__is_end_of_contour

    @property
    def is_on_curve(self) -> bool:
        return self.__is_on_curve

    @property
    def is_overlap(self) -> bool:
        return self.__is_overlap