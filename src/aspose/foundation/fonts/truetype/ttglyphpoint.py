class TTGlyphPoint:
    def __init__(self, absoluteX: int, absoluteY: int, isOnCurve: bool, isEndOfContour: bool) -> None:
        self.__x = absoluteX
        self.__y = absoluteY
        self.__is_on_curve = isOnCurve
        self.__is_end_of_contour = isEndOfContour
        self.__is_ref_point = False

    @property
    def is_end_of_contour(self) -> bool:
        return self.__is_end_of_contour

    @property
    def is_on_curve(self) -> bool:
        return self.__is_on_curve

    @property
    def is_ref_point(self) -> bool:
        return self.__is_ref_point

    @is_ref_point.setter
    def is_ref_point(self, value: bool) -> None:
        self.__is_ref_point = value

    def translate(self, dx: int, dy: int) -> None:
        self.__x += dx
        self.__y += dy

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, value: int) -> None:
        self.__x = value

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, value: int) -> None:
        self.__y = value