from __future__ import annotations

from typing import overload


def _hash_code_of(value: object) -> int:
    # C# GetHashCode is defined for every object. A value Python cannot hash
    # (a list, a dict) takes its identity, the default hash of a reference type.
    try:
        return hash(value)
    except TypeError:
        return id(value)


class Pair:
    def __init__(self, first: object, second: object) -> None:
        self.__first: object = first
        self.__second: object = second

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, rhs: Pair, /) -> bool: ...
    def equals(self, obj: object | Pair, /) -> bool:
        # Equals(object) and Equals(Pair) as one: an argument that is not a Pair is not equal.
        if not isinstance(obj, Pair):
            return False
        return self.__first is obj.__first and self.__second is obj.__second

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def first(self) -> object:
        return self.__first

    def get_hash_code(self) -> int:
        return _hash_code_of(self.__first) ^ _hash_code_of(self.__second)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def second(self) -> object:
        return self.__second