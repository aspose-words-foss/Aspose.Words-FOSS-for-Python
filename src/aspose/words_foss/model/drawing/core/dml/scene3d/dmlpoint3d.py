class DmlPoint3D:
    """Value type of three doubles; the default value is (0, 0, 0)."""

    def __init__(self) -> None:
        self.__x: float = 0.0
        self.__y: float = 0.0
        self.__z: float = 0.0

    @property
    def x(self) -> float:
        return self.__x

    @x.setter
    def x(self, value: float) -> None:
        self.__x = value

    @property
    def y(self) -> float:
        return self.__y

    @y.setter
    def y(self, value: float) -> None:
        self.__y = value

    @property
    def z(self) -> float:
        return self.__z

    @z.setter
    def z(self, value: float) -> None:
        self.__z = value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DmlPoint3D):
            return NotImplemented
        return (self.__x == other.__x
                and self.__y == other.__y
                and self.__z == other.__z)

    def __hash__(self) -> int:
        return hash((self.__x, self.__y, self.__z))