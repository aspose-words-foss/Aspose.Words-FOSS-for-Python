"""Port of the C# struct DsaParameters: the DSA parameters P, Q, G, X and Y, each a byte[] (list[int])."""


class DsaParameters:
    """A value type. Where the C# copies a struct, the copy is made explicitly with copy.copy;
    the lists inside are shared, as the C# arrays are. default(DsaParameters) has every field zero,
    so every field is None (a null byte[]).
    """

    def __init__(self) -> None:
        self.__g = None
        self.__p = None
        self.__q = None
        self.__x = None
        self.__y = None

    def __eq__(self, other: object) -> bool:
        # ValueType.Equals compares the fields; a byte[] field compares by reference, as Object.Equals does.
        if not isinstance(other, DsaParameters):
            return False
        return (
            self.__g is other.__g
            and self.__p is other.__p
            and self.__q is other.__q
            and self.__x is other.__x
            and self.__y is other.__y
        )

    def __hash__(self) -> int:
        # Consistent with __eq__: the fields are compared by identity.
        return hash((id(self.__g), id(self.__p), id(self.__q), id(self.__x), id(self.__y)))

    @property
    def g(self) -> list[int]:
        return self.__g

    @g.setter
    def g(self, value: list[int]) -> None:
        self.__g = value

    @property
    def p(self) -> list[int]:
        return self.__p

    @p.setter
    def p(self, value: list[int]) -> None:
        self.__p = value

    @property
    def q(self) -> list[int]:
        return self.__q

    @q.setter
    def q(self, value: list[int]) -> None:
        self.__q = value

    @property
    def x(self) -> list[int]:
        return self.__x

    @x.setter
    def x(self, value: list[int]) -> None:
        self.__x = value

    @property
    def y(self) -> list[int]:
        return self.__y

    @y.setter
    def y(self, value: list[int]) -> None:
        self.__y = value